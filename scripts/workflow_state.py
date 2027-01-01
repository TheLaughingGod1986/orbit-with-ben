"""Pure studio activity, dependency and dispatch calculations. No disk/network access."""
from __future__ import annotations
import datetime as dt
import re
from zoneinfo import ZoneInfo

import channels

LIVE = {"open", "claimed", "blocked"}
MINI = {"mini", "gemini", "any"}
STALL_GRACE = dt.timedelta(minutes=45)

def capability_names(value):
    if not value:
        return []
    names = value.split(",") if isinstance(value, str) else value or []
    if not isinstance(names, list) or any(not isinstance(n, str) or not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", n.strip()) for n in names):
        raise ValueError("Capabilities must be identifiers such as audio_input")
    return sorted({n.strip() for n in names})

def capability_problem(j, agent, at, capabilities=None):
    """Online is not proof of media input. Explicit requirements fail closed.

    Reports are local, per worker and short lived; neither a model name nor a
    heartbeat supplies a capability. Jobs without requirements keep their rules.
    """
    required = j.get("required_capabilities") or []
    if not required:
        return ""
    report = (capabilities or {}).get(agent) or {}
    checked, expires = timestamp(report.get("at")), timestamp(report.get("expiresAt"))
    fresh = checked and expires and checked <= at < expires and expires-checked <= dt.timedelta(hours=1) and report.get("evidence")
    available = (report.get("available") or []) if fresh else []
    missing = sorted(set(required) - set(available))
    return "Waiting for verified capability: " + ", ".join(missing) if missing else ""

def capability_last_shown(cap, capabilities=None):
    """Latest timestamp at which any worker actually demonstrated `cap`, or None."""
    stamps = []
    for rep in (capabilities or {}).values():
        if not isinstance(rep, dict):
            continue
        shown = timestamp((rep.get("last_shown") or {}).get(cap))
        if shown:
            stamps.append(shown)
        if cap in (rep.get("available") or []) and rep.get("evidence") and timestamp(rep.get("at")):
            stamps.append(timestamp(rep.get("at")))
    return max(stamps) if stamps else None

def timestamp(value):
    if not value:
        return None
    try:
        t = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return t.replace(tzinfo=ZoneInfo("Europe/London")) if t.tzinfo is None else t
    except (ValueError, TypeError):
        return None

def normalize_due(value):
    if not str(value or "").strip():
        return ""
    t = timestamp(value)
    if t is None:
        raise ValueError("--due must be an ISO date/time or YYYY-MM-DD HH:MM London")
    return t.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

def role_job(j):
    return j.get("kind") == "chief" or j.get("for") == "chief"

CHIEF_PARK = re.compile(r"parked for (?:the )?chief|await(?:s|ing)? (?:the )?chief|needs? (?:the )?chief", re.I)

def chief_reopened_review(j, agent):
    """J6154: `agent` reopened this job from a parked-for-Chief block to review it, and did not produce it.

    The blocked entry must name the Chief park and come from another agent (never the producer)."""
    if not agent:
        return False
    history = j.get("history") or []
    for i in range(len(history) - 1, -1, -1):
        what = str(history[i].get("what") or "")
        if what.startswith("reopened"):
            if history[i].get("by") != agent:
                return False
            block = next((h for h in reversed(history[:i]) if str(h.get("what") or "").startswith("blocked")), None)
            return bool(block and CHIEF_PARK.search(str(block.get("what") or ""))
                        and block.get("by") != agent
                        and not any(h.get("by") == agent and str(h.get("what") or "").startswith("claimed")
                                    for h in history[:i]))
        if what.startswith(("blocked", "done", "cancel")):
            return False
    return False

def chief_duty(j, agent, chief):
    """Role work, or a reopened Chief review, taken by the elected Chief itself (J6154)."""
    return bool(chief and agent == chief and (role_job(j) or chief_reopened_review(j, agent)))

def dependency_problem(j, by_id):
    path, cur = [j["id"]], j
    while cur.get("after"):
        parent = cur["after"]
        if parent in path:
            return {"kind": "cycle", "ids": sorted(path[path.index(parent):])}
        path.append(parent)
        if parent not in by_id:
            return {"kind": "missing", "ids": [parent]}
        cur = by_id[parent]
        if cur.get("status") == "done":
            return None
        if cur.get("status") == "cancelled":
            return {"kind": "cancelled", "ids": [parent]}
    return None

def is_review(j):
    return j.get("status") == "blocked" and bool(re.search(
        r"parked for (?:the )?chief|await(?:s|ing)? (?:the )?chief|needs? (?:the )?chief",
        j.get("result") or "", re.I))

def external_hold(j, at):
    if j.get("needs") == "ben" or j.get("awaits_ben"):
        return "Waiting for Ben"
    hold = j.get("hold") or {}
    if hold:
        return hold.get("condition") or "Waiting for condition verification"
    nb = timestamp(j.get("not_before") or j.get("notBefore"))
    if nb and nb > at:
        return "Waiting for recorded date/reset: " + nb.isoformat()
    if j.get("status") == "blocked" and re.search(
        r"wait(?:s|ing)? .*?(?:public|reset|renewal)|date gate|reopen (?:when|on|after)|test.*(?:running|ends?)",
        j.get("result") or "", re.I):
        return j.get("result") or "Waiting for external input"
    return ""

def leases(execution):
    """One lease dict, a list of them (one per relay slot), or nothing."""
    if not execution:
        return []
    if isinstance(execution, list):
        return [e for e in execution if isinstance(e, dict)]
    return [execution]

def claim_is_stalled(j, at, execution=None):
    if j.get("status") != "claimed":
        return False
    for e in leases(execution):
        if e.get("job") == j.get("id"):
            until = timestamp(e.get("expiresAt"))
            if until and until > at:
                return False
    stamps = [timestamp(j.get("eta")), timestamp((j.get("progress") or {}).get("at"))]
    latest = max((t for t in stamps if t), default=None)
    return bool(latest and at > latest + STALL_GRACE)

# A browser sign-in is Ben's to do but a machine's to check: whether a Studio or Flow window is signed in can be read
# without him. 27 Nov 2026: nine jobs sat a day on "Ben sign-in required on :9223" after he had signed back in on 26 Nov.
SIGNIN_RE = re.compile(r"sign(?:ed)?[- ]?(?:back )?(?:in(?:to)?|out)\b", re.I)


# A ben hold for Ben's own money or sign-in has no cut to watch, so an empty awaits_ben is normal for it.
BEN_OWN_RE = re.compile(r"signs?[- ]?(?:back )?in|signed[- ]?in|logs?[- ]?in|password|2fa|two-factor|top-?up|\bbuy\b|purchase|subscri|£\s*[1-9]", re.I)


def answered_ben_hold(j):
    """True when a job is still blocked on a `ben` hold although Ben has nothing left to answer: its awaits_ben is
    empty (cleared when he OK'd the cut) and the hold is not one for his own money or sign-in. J4109: J3853 sat
    blocked "awaiting Ben" for two days after his OK; hold_due never checks a ben hold, so nothing surfaced it."""
    hold = j.get("hold") or {}
    if j.get("status") != "blocked" or hold.get("type") != "ben" or j.get("awaits_ben") or j.get("needs") == "ben":
        return False
    return bool(j.get("awaits_was")) or not BEN_OWN_RE.search(str(hold.get("condition") or ""))


def hold_due(j, by_id, at):
    """A due hold requests verification; it never grants permission to release the work."""
    hold = j.get("hold") or {}
    if j.get("status") != "blocked" or j.get("needs") == "ben" or j.get("awaits_ben"):
        return False
    if hold.get("type") == "ben" and not SIGNIN_RE.search(str(hold.get("condition") or "")):
        return False
    check = timestamp(hold.get("check_at"))
    if hold.get("type") == "dependency" and not hold.get("last_recheck"):
        if j.get("after") and by_id.get(j["after"],{}).get("status") == "done":
            return True
        # Legacy holds may name their predecessor only in prose. Their recorded check must still run.
        # Verification can repair the graph; it never releases the held production job automatically.
    if check:
        return check <= at
    # A completed predecessor does not turn pending Chief acceptance into an input hold.
    # Recorded holds above still request verification, including on a review job.
    return bool(not is_review(j) and j.get("after") and by_id.get(j["after"], {}).get("status") == "done" and not external_hold(j, at))

def starting_execution(j, at, execution=None):
    """Caller supplies a process-validated execution lease, not a heartbeat.

    A list is every live slot. The job is starting when any slot's lease names it."""
    if j.get("status") != "open":
        return False
    for e in leases(execution):
        if e.get("job") != j.get("id"):
            continue
        start, end = timestamp(e.get("startedAt")), timestamp(e.get("expiresAt"))
        if e.get("worker") and start and end and start <= at < end:
            return True
    return False

def state(j, by_id, at, active_review=None, execution=None):
    if j.get("status") not in LIVE:
        return j.get("status") or "unknown"
    if active_review and active_review.get("job") == j.get("id") and timestamp(active_review.get("expiresAt")) and timestamp(active_review["expiresAt"]) > at:
        return "running"
    if external_hold(j,at) or dependency_problem(j,by_id):
        return "waiting"
    if j.get("status") == "open" and starting_execution(j, at, execution):
        if j.get("after") and by_id.get(j["after"], {}).get("status") != "done":
            return "waiting"
        return "starting"
    if j.get("status") == "claimed":
        return "stalled" if claim_is_stalled(j, at, execution) else "running"
    if external_hold(j, at) or dependency_problem(j, by_id):
        return "waiting"
    if is_review(j):
        return "waiting" if j.get("after") and by_id.get(j["after"], {}).get("status") != "done" else "review"
    if j.get("status") == "blocked":
        return "waiting"
    if j.get("after") and by_id.get(j["after"], {}).get("status") != "done":
        return "waiting"
    return "queued"

def reason(j, by_id, at):
    problem = dependency_problem(j, by_id)
    if problem:
        return "Dependency " + problem["kind"] + ": " + ", ".join(problem["ids"]) + "; awaiting Chief resolution"
    if j.get("status") == "blocked":
        return j.get("result") or "Waiting for input"
    held = external_hold(j, at)
    if held:
        return held
    if j.get("after") and by_id.get(j["after"], {}).get("status") != "done":
        return "Waiting for " + j["after"]
    return ""

def deadlines(rows):
    out = {}
    for j in rows:
        if j.get("status") not in LIVE:
            continue
        records = []
        for field in ("approved_from", "awaits_was"):
            value = j.get(field) or {}
            records.extend(value if isinstance(value, list) else [value])
        stamps = [timestamp(j.get("due"))]
        for rec in records:
            if isinstance(rec, dict):
                stamps.extend([timestamp(rec.get("due")), timestamp(rec.get("airs"))])
        valid = [t for t in stamps if t]
        if valid:
            out[j["id"]] = min(valid)
    # A prerequisite inherits the earliest deadline it unblocks. Bounded even for cycles.
    for _ in range(len(rows)):
        changed = False
        for j in rows:
            parent, due = j.get("after"), out.get(j["id"])
            if j.get("status") not in LIVE:
                continue
            if parent and due and (parent not in out or due < out[parent]):
                out[parent] = due
                changed = True
        if not changed:
            break
    return out

def recently_released(j, at):
    last = (j.get("history") or [])[-1:]
    stamp = timestamp(last[0].get("at")) if last else None
    return bool(last and str(last[0].get("what", "")).startswith("released") and stamp
                and at - stamp < dt.timedelta(minutes=30))

def air_dates(tracker):
    """{channel key: air timestamp} for every unfinished long with an air date (Ben, 8 Nov 2026, option B: keep the
    WIP limit, but agents finish the oldest film's work before touching a newer one; oldest = airs first)."""
    out = {}
    videos = tracker.get("videos", []) if isinstance(tracker, dict) else []
    for video in videos if isinstance(videos, list) else []:
        if not isinstance(video, dict) or video.get("type") != "long" or video.get("lane") in {"done", "live"}:
            continue
        key, air = video.get("key", ""), timestamp(((video.get("youtube") or {}).get("publishAt")) or video.get("air"))
        if isinstance(key, str) and channels.strict_key_re().fullmatch(key) and air:
            out[key] = min(out.get(key, air), air)
    return out


def near_watch(tracker):
    """Three unfinished longs with the most completed production milestones.

    Channel-qualified keys prevent HOS/OWB number collisions. UAT and later
    lanes already have their handoff and must not absorb production priority.
    """
    candidates = {}
    videos = tracker.get("videos", []) if isinstance(tracker, dict) else []
    for video in videos if isinstance(videos, list) else []:
        if not isinstance(video, dict) or video.get("type") != "long" or video.get("lane") not in {"upcoming", "progress", "changes"}:
            continue
        key = video.get("key", "")
        if not isinstance(key, str) or not channels.strict_key_re().fullmatch(key):
            continue
        production = video.get("production")
        milestones = production.get("milestones") if isinstance(production, dict) else []
        if not isinstance(milestones, list):
            continue
        completed = sum(m.get("state") == "done" for m in milestones if isinstance(m, dict))
        if completed:
            candidates[key] = max(candidates.get(key, 0), completed)
    return tuple(sorted(candidates, key=lambda key: (-candidates[key], key))[:3])


def order(j, due, focus=(), at=None, nearest=(), air=None, rows=None):
    at = at or dt.datetime.now(dt.timezone.utc)
    film = j.get("film") or (j.get("handoff") or {}).get("film")
    # Shared/cohort jobs use recorded taskKeys instead of a single film/stage
    # claim. They still represent production work (e.g. J1471); do not rank
    # them as unlinked administration behind every single-film draft.
    keys = j.get("taskKeys")
    production_keys = {key for key in keys if isinstance(key, str) and channels.strict_key_re().fullmatch(key)} if isinstance(keys, list) else set()
    if isinstance(film, str) and film.strip():
        production_keys.add(film)
        if re.fullmatch(r"\d{3}", film):
            production_keys.add(channels.label(j.get("repo") if j.get("repo") in channels.slugs() else channels.default()) + ":" + film)
    urgent = j.get("urgent")
    rank = urgent if isinstance(urgent, int) and not isinstance(urgent, bool) else 0
    created = timestamp(j.get("created_at") or j.get("addedAt") or next((h.get("at") for h in j.get("history", []) if h.get("at")), None))
    inf = float("inf")
    # Synthetic one-hour verification deadlines must not outrank actual work.
    # A check for a parent with a real production deadline retains that deadline.
    verification = j.get("recheck_of") if j.get("due_kind") == "condition-verification" else ""
    background = bool(verification and verification not in due)
    deadline = due.get(verification) if verification else due.get(j["id"])
    backlog = bool(j.get("backlog") or re.search(r"^Backlog|weekly .*audit|QA sweep|listing check.*live", j.get("title", ""), re.I))
    # Oldest film first: the film that airs soonest gets every free agent before a newer film's work (Ben, 8 Nov 2026).
    airs = [air[k] for k in production_keys if air and k in air] if not backlog else []
    # Flat-plan pacing (J3266): approved ready work on a plan heading under 90% moves up
    # within this band. Deadlines, air dates and urgent work stay ahead of it. No pace
    # file (and every test process) leaves the key at 1, so existing order is unchanged.
    pace = 1
    try:
        import plan_pace
        by_id = plan_pace.index(rows)
        if plan_pace.is_raised(j, at, due, air, by_id):
            pace = 0
    except Exception:
        pace = 1
    return (1 if recently_released(j, at) else 0, 1 if background else 0,
            deadline.timestamp() if deadline else inf,
            min(airs).timestamp() if airs else inf,
            0 if production_keys.intersection(nearest) else 1,
            0 if urgent else 1, rank if urgent else 0, pace,
            1 if backlog else 0,
            0 if production_keys.intersection(focus) else 1,
            0 if production_keys else 1, 0 if (j.get("eta_min") or 120) <= 60 else 1,
            created.timestamp() if created else inf, j["id"])

def claimable(j, rows, at, agent, chief, can=MINI, execution=None, capabilities=None):
    if not str(agent or "").strip():
        return False
    # Capacity reservations precede launch. Ordinary `next` cannot consume one:
    # the future launcher must verify its token/host/inputs inside the same queue
    # transaction before handing it to the existing claim and stage machinery.
    def reserved(row):
        value = row.get("dispatch_reservation") or {}
        start, end = timestamp(value.get("at")), timestamp(value.get("expiresAt"))
        if value.get("phase") == "serial":
            return True  # occupied until explicit observed-exit reconciliation
        if row.get("status") == "claimed" and value.get("phase") == "claimed":
            return True  # remote capacity requires explicit canonical reconciliation
        return bool(start and end and start <= at < end)
    # J7628: an independent review never goes to the agent that produced the work (J7626: Gemini recorded the take).
    if agent in (j.get("excluded_agents") or ()):
        return False
    if reserved(j) and not ((j.get("dispatch_reservation") or {}).get("phase") == "serial"
            and j["dispatch_reservation"].get("claimant") == agent):
        return False
    stage = (j.get("repo") or channels.default(), j.get("film"), j.get("stage"))
    if stage[1] and stage[2] and any(
            r.get("id") != j.get("id") and reserved(r)
            and (r.get("repo") or channels.default(), r.get("film"), r.get("stage")) == stage for r in rows):
        return False
    by_id = {r["id"]: r for r in rows}
    if external_hold(j, at) or dependency_problem(j, by_id) or capability_problem(j, agent, at, capabilities):
        return False
    if role_job(j):
        if not chief or agent != chief:
            return False
    elif j.get("needs") not in can or (j.get("for") and j.get("for") != agent):
        return False
    if j.get("status") not in ("open", "claimed"):
        return False
    if starting_execution(j, at, execution) and not any(
            e.get("job") == j.get("id") and e.get("worker") == agent for e in leases(execution)):
        return False
    if j.get("status") == "claimed" and state(j, by_id, at, execution=execution) != "stalled":
        return False
    try:
        import plan_pace
        # An explicitly assigned reviewer cannot silently walk to a healthy
        # fallback pool. Honour that assignment over the soft usage forecast
        # (J6101); holds, capabilities and worker availability still gate it.
        # The same for any job on a film (J7702, 1 Jan 2027): a repair assigned to
        # Codex was paced out and sat eight hours on an idle Mini, with no other
        # worker allowed to take it.
        assigned = j.get("for") == agent and (j.get("kind") == "review" or bool(j.get("film")))
        # J6154: the elected Chief's own duties (role jobs, and a parked review it
        # reopened to decide) are not low-priority work for that Chief. Pacing
        # them left reviews waiting hours on an idle Mini.
        if not assigned and not chief_duty(j, agent, chief) and plan_pace.blocks(j, agent, at, rows):
            return False
    except Exception:
        pass
    return not j.get("after") or by_id.get(j["after"], {}).get("status") == "done"

def yieldable_monthly_claim(j):
    return (j.get("status") == "claimed" and j.get("needs") == "mini" and j.get("kind") == "review"
            and str(j.get("backlog", "")).startswith("monthly-improvement-") and not j.get("film") and not j.get("stage")
            and not j.get("hold") and not j.get("awaits_ben"))

def immediate_dispatch(rows, at, chief, workers, actors, choose_worker, exclude=(), execution=None, focus=(), capabilities=None):
    """Honor explicit user claim requests at a safe dispatch boundary.

    Never interrupt an execution lease or give a worker a second claimed job.
    A green worker is eligible here only through the existing routing/claim gates.
    """
    # A live lease blocks yielding the job it is actually running. Another slot's lease
    # does not freeze every other worker (parallel slots, 20 Nov 2026).
    live_jobs = {e.get("job") for e in leases(execution)
                 if e.get("job") and timestamp(e.get("expiresAt")) and timestamp(e["expiresAt"]) > at}
    owned = [j for j in rows if j.get("status") == "claimed" and j.get("by") in actors]
    if any(j["id"] in live_jobs for j in owned):
        return None
    # Only unmapped monthly analysis can yield automatically; media/stage claims keep ownership.
    if any(not yieldable_monthly_claim(j) for j in owned):
        return None
    occupied = {j.get("by") for j in rows if j.get("status") == "claimed"}
    free = set(actors) - occupied
    by_id, due = {j["id"]: j for j in rows}, deadlines(rows)
    picks = []
    for j in rows:
        requested = timestamp(j.get("due"))
        if (j["id"] in exclude or j.get("status") != "open" or not j.get("urgent")
                or j.get("due_kind") != "user-immediate-claim" or not requested or requested > at):
            continue
        if external_hold(j, at) or dependency_problem(j, by_id):
            continue
        if role_job(j):
            worker = chief if chief in free and claimable(j, rows, at, chief, chief, execution=execution, capabilities=capabilities) else None
        else:
            eligible = {a for a in free & set(workers) if claimable(j, rows, at, a, chief, execution=execution, capabilities=capabilities)}
            worker = choose_worker(j, eligible) if eligible else None
            if worker not in eligible:
                worker = None
        if worker:
            mode = "chief-inbox" if worker == chief and chief not in workers else "job"
            picks.append((order(j, due, focus, at, rows=rows), {"job":j, "worker":worker, "mode":mode,
                "yield_monthly":[{"id":old["id"], "by":old.get("by")} for old in owned]}))
    return min(picks, key=lambda x:x[0])[1] if picks else None

def select_dispatch(data, at, chief, workers, choose_worker, review_ids=None, exclude=(), execution=None, include_chief=False, capabilities=None, delegate=None):
    actors = set(workers) | ({chief} if chief and include_chief else set())
    rows = data.get("jobs", [])
    by_id, due = {j["id"]: j for j in rows}, deadlines(rows)
    candidates = []
    requested = immediate_dispatch(rows, at, chief, workers, actors, choose_worker, exclude, execution, data.get("focus") or (), capabilities)
    if requested:
        return requested
    # Ordinary deadlines retain resume-first behavior; explicit user requests above only use free workers.
    for j in rows:
        if j["id"] not in exclude and j.get("by") in actors and j.get("status") == "claimed" and state(j, by_id, at, execution=execution) in {"running","stalled"} and (not role_job(j) or j.get("by") == chief) and not external_hold(j,at) and not dependency_problem(j,by_id) and not capability_problem(j,j.get("by"),at,capabilities):
            return {"job": j, "worker": j["by"], "mode": "job"}
    occupied = {j.get("by") for j in rows if j.get("status") == "claimed"}
    free = set(workers) - occupied
    for j in rows:
        if j["id"] in exclude or external_hold(j, at) or dependency_problem(j, by_id):
            continue
        review = is_review(j)
        if review and state(j, by_id, at) != "review":
            continue
        override = delegate(j) if delegate else None
        job_chief = chief if override is None else override
        if review:
            if job_chief not in actors or job_chief in occupied or (job_chief == chief and review_ids is not None and j["id"] not in review_ids):
                continue
            worker = job_chief
            if not j.get("capability_escalated") and capability_problem(j, worker, at, capabilities):
                continue
        else:
            if role_job(j):
                worker = job_chief if job_chief in actors and job_chief not in occupied else None
            elif j.get("for"):
                worker = j["for"] if j["for"] in free else None
            else:
                eligible = {a for a in free if claimable(j, rows, at, a, chief, execution=execution, capabilities=capabilities)}
                worker = choose_worker(j, eligible) if eligible else None
                if worker not in eligible:
                    worker = None
            if not worker or not claimable(j, rows, at, worker, job_chief, execution=execution, capabilities=capabilities):
                continue
        candidates.append((order(j, due, data.get("focus") or (), at, near_watch(data.get("tracker")), air_dates(data.get("tracker")), rows), {"job": j, "worker": worker, "mode": "chief-inbox" if worker == chief and chief not in workers else "review" if review else "job"}))
    return min(candidates, key=lambda p: p[0])[1] if candidates else None

def snapshot(data, at, chief, workers, choose_worker, active_review=None, review_ids=None, execution=None, include_chief=False, capabilities=None, delegate=None):
    actors = set(workers) | ({chief} if chief and include_chief else set())
    rows = data.get("jobs", [])
    by_id = {j["id"]: j for j in rows}
    states = {j["id"]: {"state": state(j, by_id, at, active_review, execution), "reason": reason(j, by_id, at)} for j in rows if j.get("status") in LIVE}
    active = [{"id": j["id"], "title": j.get("title", ""), "worker": j.get("by"), "mode": "job", "progress": j.get("progress")} for j in rows if j.get("status") == "claimed" and states.get(j["id"], {}).get("state") == "running"]
    for j in rows:
        if states.get(j["id"], {}).get("state") == "starting":
            e = next((x for x in leases(execution) if x.get("job") == j.get("id")), None)
            if not e:
                continue
            states[j["id"]]["reason"] = "Worker launched; task claim pending"
            active.append({"id":j["id"], "title":j.get("title", ""), "worker":e.get("worker"),
                           "mode":"starting", "phase":"starting", "startedAt":e.get("startedAt"),
                           "expiresAt":e.get("expiresAt")})
    if active_review and states.get(active_review.get("job"), {}).get("state") == "running":
        active = [a for a in active if a["id"] != active_review["job"]]
        active.append({**active_review, "id": active_review["job"], "worker": active_review.get("agent"), "mode": "review"})
    pick = select_dispatch(data, at, chief, workers, choose_worker, review_ids, exclude=[a["id"] for a in active], execution=execution, include_chief=include_chief, capabilities=capabilities, delegate=delegate)
    counts = {k: sum(s["state"] == k for s in states.values()) for k in ("running", "starting", "queued", "review", "waiting", "stalled")}
    # Unavailable workers are waiting, not ready to run.
    for j in rows:
        if states.get(j["id"], {}).get("state") == "queued":
            eligible = {a for a in actors if claimable(j, rows, at, a, chief, execution=execution, capabilities=capabilities)}
            if not eligible:
                required = j.get("required_capabilities") or []
                why = "Waiting for an available eligible worker"
                if required:
                    why += " with verified capability: " + ", ".join(required)
                states[j["id"]] = {"state": "waiting", "reason": why}
                counts["queued"] -= 1
                counts["waiting"] += 1
    return {"version": 1, "at": at.isoformat(), "active": active,
            "next": ({**pick["job"], "worker": pick["worker"], "mode": pick["mode"]} if pick else None),
            "states": states, "counts": counts}
