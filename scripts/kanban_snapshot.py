#!/usr/bin/env python3
"""Build the board's store documents from every channel's film state and the studio's job queue.

  python3 scripts/kanban_snapshot.py --<slug> <that channel's checkout on main> ... --db-out <dir>

One `--<slug>` per channel in the registry (scripts/channels.py). The channel this checkout belongs to needs none.
Each channel is read the way it keeps its film state (channels.pipeline), never by which channel it is:
  - film_status:   every 02_Video-Projects/*/status.json in its checkout
  - pipeline_json: 00_Brand/Channel-Setup/PIPELINE.json in its checkout

It writes, into --db-out, for scripts/board_publish.py to publish:
  - <slug>.json      one per channel: {updatedAt, pipeline} or {updatedAt, films}. The channel named by
                     channels.queue_key() also carries the studio's job queue (jobs, lanes, focus, done and so on).
  - briefs.json      Claude's plain note per film from 05_Analytics/kanban/film_briefs.json, the watch links and
                     what waits on Ben (Ben, 8 Oct: "what's the holdup, what is it waiting for, and when does that
                     happen?"). Every stage in hand gets a `since` (when it took its current state, from the file's
                     git history) so the page can say "in this stage 2 days".
  - credits.json     the AI spend month, the credit checks and the Mini's work
  - tracker.json     the per-video tracker

Until 11 Nov 2026 this script could also rewrite two `const … = …;` snapshot lines inside the old claude.ai board
page. That page is retired (the board is the site under 05_Analytics/kanban/board_site), nothing called that mode,
and it is gone.
"""
from __future__ import annotations

import queue_store

from board_site import site_url

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import channels  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


# How a channel keeps its film state decides how it is read here, never which channel it is (channels.pipeline):
#   film_status    one status file per film folder; the document is a list of them
#   pipeline_json  one pipeline file for the whole channel; the document is that file ({"films": [...]})
# Where those files are inside the channel's checkout is the channel's own setting too (`path`).
def one_file(slug: str) -> bool:
    """True for a channel that keeps every film's state in one pipeline file."""
    return channels.pipeline(slug).get("kind") == "pipeline_json"


def kept_at(slug: str) -> str:
    """Where the channel keeps its film state, inside its checkout: one file, or a pattern with one `*` for the film
    folder ('' when the channel has not said)."""
    return channels.pipeline(slug).get("path") or ""


def slug_of(label: str) -> str:
    """The channel a film key's label belongs to ('' if none)."""
    return next((c for c in channels.slugs() if channels.label(c) == label), "")


def film_rows(slug: str, doc) -> list[tuple[str, dict]]:
    """(film number, the film's own record) for every film in a channel's document."""
    if one_file(slug):
        return [(str(f.get("id", "")), f) for f in (doc or {}).get("films", [])]
    return [(str(f.get("film", "")), f) for f in doc or []]


# ---- "At a glance" (Ben, 8 Oct): how long each queued job takes, and when the Mini last did anything ----
# Minutes from "ready" to "done", from the queue's own history (8 Oct: median 49, recent 024 jobs 14-41). Keyword
# estimates keep it simple; the page turns them into start/finish times from the job's place in its lane.
EST = [(("reading", "readings"), 15), (("assemble", "rough", "full rough", "final picture", "render"), 45),
       (("omni", "veo", "flow", "mint"), 60), (("vo take", "voiceover", "vo "), 25), (("thumb", "cover"), 30),
       (("package", "upload", "trailer"), 20), (("harvest", "pool", "licence", "commit "), 15)]


LEARNED: dict = {}  # kind -> median minutes from history (set by learn_estimates)


def _plain(j: dict) -> str:
    """The job's one plain-English line for the board (jobs.plain_summary); never fails the snapshot."""
    try:
        import jobs
        return jobs.plain_summary(j)
    except Exception:  # noqa: BLE001
        return ""


def kind_of(j: dict) -> int:
    t = (j.get("title") or "").lower()
    return next((i for i, (words, _) in enumerate(EST) if any(w in t for w in words)), -1)


def _t(s: str):
    from datetime import datetime, timezone
    s = (s or "").replace("Z", "")
    for f in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            return datetime.strptime(s[:19] if len(s) > 16 else s, f).replace(tzinfo=timezone.utc)
        except ValueError:
            pass
    return None


def learn_estimates(alljobs: list[dict]) -> None:
    """Median minutes from 'ready' (added, or its --after job done) to done, per kind of job, once a kind has 3+ done
    jobs. Mini jobs only, so a Gemini or Claude job doesn't skew the Mini's line-up."""
    import statistics
    done_at = {j["id"]: _t(next((h["at"] for h in reversed(j.get("history") or []) if h["what"].startswith("done")), ""))
               for j in alljobs}
    per: dict = {}
    for j in alljobs:
        h = j.get("history") or []
        if j.get("needs") != "mini" or not h or not done_at.get(j["id"]):
            continue
        ready = _t(h[0]["at"])
        if j.get("after") and done_at.get(j["after"]):
            ready = max(ready, done_at[j["after"]])
        mins = (done_at[j["id"]] - ready).total_seconds() / 60 if ready else None
        if mins is not None and 0 < mins < 8 * 60:  # a job that sat overnight on a sleeping Mini says nothing about its length
            per.setdefault(kind_of(j), []).append(mins)
    LEARNED.clear()
    LEARNED.update({k: round(statistics.median(v)) for k, v in per.items() if len(v) >= 3})


# Ben, 12 Oct 15:49: job board numbers. All from the queue's own history; nothing estimated or made up.
def _done_at(j: dict) -> str:
    return next((h["at"] for h in reversed(j.get("history") or []) if str(h.get("what", "")).startswith("done")), "")


def job_state_records(alljobs):
    """Stable ID lookup for live and archived job links, outside the runnable list."""
    fields = ("id", "title", "plain", "status", "by", "needs", "repo", "film", "stage",
              "taskKeys", "ref")
    return {j["id"]: {**{k: j.get(k, "") for k in fields},
                       "plain": _plain(j),
                       "at": (j.get("history") or [{}])[-1].get("at", "")} for j in alljobs}


def completed_jobs(alljobs: list[dict], at=None) -> list[dict]:
    """Recent activity plus the last result per video/stage, so busy channels don't erase it."""
    from datetime import datetime, timezone, timedelta
    at = at or datetime.now(timezone.utc)
    rows = sorted((dict({k: j.get(k, "") for k in
                         ("id", "title", "film", "by", "repo", "stage", "model", "ref", "result")},
                        taskKeys=j.get("taskKeys", []), at=_done_at(j))
                   for j in alljobs if j.get("status") == "done" and _t(_done_at(j))),
                  key=lambda j: _t(j["at"]), reverse=True)
    kept, seen = [], set()
    for i, j in enumerate(rows):
        keys = set(j["taskKeys"] or [])
        if not keys:
            keys.update(m[0].upper() + ":" + m[1] for m in
                        channels.key_re().findall(j["title"]))
            film = str(j["film"])
            if channels.strict_key_re().fullmatch(film):
                keys.add(film)
            elif not keys:
                no = film if re.fullmatch(r"\d{3}", film) else (re.match(r"^\s*(\d{3})\b", j["title"]) or [""])[0].strip()
                if no:
                    ch = channels.label_of_job(j)
                    keys.add(ch + ":" + no)
            keys.update(m[0].upper() + ":" + m[1] for m in
                        channels.key_re().findall(j["result"]))
        targets = {(key, j["stage"]) for key in keys if channels.strict_key_re().fullmatch(key)}
        if i < 60 or _t(j["at"]) >= at - timedelta(days=1) or targets - seen:
            kept.append(j)
        seen.update(targets)
    return kept


def kind_key(j: dict) -> str:
    """A job's kind for typical durations: its queue kind if set, else the title keyword family."""
    k = kind_of(j)
    return (j.get("kind") or "") or (EST[k][0][0] if k >= 0 else "other")


def typical_minutes(alljobs: list[dict], default: int = 30) -> dict:
    """Median claimed->done minutes per kind_key (3+ done jobs, floor 15 min so quick jobs do not alarm), runs over 8 h ignored; others fall back to `default`."""
    import statistics
    per: dict = {}
    for j in alljobs:
        if j.get("status") != "done":
            continue
        claimed = next((h["at"] for h in reversed(j.get("history") or []) if str(h.get("what", "")).startswith("claimed")), "")
        a, b = _t(claimed), _t(_done_at(j))
        if a and b and 0 < (b - a).total_seconds() < 8 * 3600:
            per.setdefault(kind_key(j), []).append((b - a).total_seconds() / 60)
    out = {k: max(15, round(statistics.median(v))) for k, v in per.items() if len(v) >= 3}
    out["_default"] = default
    # Chief reviews: from "parked for Chief" to the next step on that job (done/reopened/claimed), floor 60 min, default 4 h.
    rev = []
    for j in alljobs:
        a = None
        for h in j.get("history") or []:
            what, at = str(h.get("what", "")).lower(), _t(h.get("at", ""))
            if what.startswith("blocked") and "chief" in what:
                a = at
            elif a and at and what.split(":")[0] in ("done", "reopened", "claimed", "open", "unblocked"):
                if 0 < (at - a).total_seconds() < 3 * 86400:
                    rev.append((at - a).total_seconds() / 60)
                a = None
    out["_review"] = max(60, round(statistics.median(rev))) if len(rev) >= 3 else 240
    return out


def _mini_numbers(alljobs: list[dict], start, end) -> tuple[int, int]:
    """Jobs done in [start, end), and minutes of that window in which no Mac mini job was claimed (the Mini idle)."""
    done = sum(1 for j in alljobs for h in j.get("history") or []
               if str(h.get("what", "")).startswith("done") and _t(h.get("at", "")) and start <= _t(h.get("at", "")) < end)
    spans = []
    for j in alljobs:
        if j.get("needs") != "mini":
            continue
        a = None
        for h in j.get("history") or []:
            what, at = str(h.get("what", "")), _t(h.get("at", ""))
            if what.startswith("claimed"):
                a = at
            elif a and at and what.split(":")[0] in ("released", "done", "blocked", "block", "reopened"):
                spans.append((a, at)); a = None
        if a and j.get("status") == "claimed":
            spans.append((a, end))
    busy, cur = 0.0, None
    for a, b in sorted((max(a, start), min(b, end)) for a, b in spans if b > start and a < end):
        if cur and a <= cur[1]:
            cur = (cur[0], max(cur[1], b))
        else:
            if cur:
                busy += (cur[1] - cur[0]).total_seconds()
            cur = (a, b)
    if cur:
        busy += (cur[1] - cur[0]).total_seconds()
    return done, max(0, round(((end - start).total_seconds() - busy) / 60))


def _london_midnight(t):
    from datetime import timezone
    from zoneinfo import ZoneInfo
    return t.astimezone(ZoneInfo("Europe/London")).replace(hour=0, minute=0, second=0, microsecond=0).astimezone(timezone.utc)


def day_numbers(alljobs: list[dict], now=None) -> dict:
    """Jobs done since London midnight, and minutes since then that no Mac mini job was claimed (the Mini idle)."""
    from datetime import datetime, timezone
    now = now or datetime.now(timezone.utc)
    start = _london_midnight(now)
    done, idle = _mini_numbers(alljobs, start, now)
    return {"since": start.strftime("%Y-%m-%dT%H:%MZ"), "doneToday": done, "idleMin": idle}


def week_numbers(alljobs: list[dict], now=None, days: int = 7) -> list[dict]:
    """The same two numbers for each of the last `days` London days, oldest first, today (so far) last. The board's
    tiles draw them as small bars (Ben, 14 Oct: "make it more dynamic"), so a quiet day stands out next to a busy one."""
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    now = now or datetime.now(timezone.utc)
    out, start = [], _london_midnight(now)
    for _ in range(days):
        end = min(now, _london_midnight(start + timedelta(hours=36)))  # next London midnight (DST-safe)
        done, idle = _mini_numbers(alljobs, start, end)
        out.append({"date": start.astimezone(ZoneInfo("Europe/London")).strftime("%Y-%m-%d"), "done": done, "idleMin": idle,
                    "min": round((end - start).total_seconds() / 60)})
        start = _london_midnight(start - timedelta(hours=12))
    return out[::-1]


def est_minutes(j: dict) -> int:
    k = kind_of(j)
    if k in LEARNED:
        return max(5, LEARNED[k])
    return EST[k][1] if k >= 0 else 25


def makes_video(j: dict) -> bool:
    """A job whose result Ben can watch in OWB UAT (a cut), as opposed to sheets, packages or text."""
    t = (j.get("title") or "").lower()
    return j.get("stage") == "edit" and any(w in t for w in ("rough", "cut", "picture", "assemble"))


# ---- Plain progress (Ben, 11 Oct 22:09: "we're currently working on X, 20% done, finished in 30 minutes") ----
STEP_RE = re.compile(r"\bsteps?\s+(\d{1,3})\s*(?:/|of)\s*(\d{1,3})\b", re.I)


def job_progress(j: dict) -> dict | None:
    """Real step progress for a job, or None: `jobs.py progress` (job["progress"]: step k of n finished) if the worker
    reported it, else the newest "step k of n" in the job's own history notes since it was last added or reopened
    (a release note like "stopping point; step 3 of 8 done"). The page turns it into % done; without it the page uses
    the time since work started against the estimate, capped at 95%."""
    p = j.get("progress")
    if isinstance(p, dict) and isinstance(p.get("step"), int) and isinstance(p.get("of"), int) and 0 <= p["step"] <= p["of"] and p["of"] >= 1:
        return {"step": p["step"], "of": p["of"], "at": p.get("at", ""), **({"note": p["note"]} if p.get("note") else {})}
    found = None
    for h in j.get("history") or []:
        what = str(h.get("what", ""))
        if what.startswith(("added", "reopened")):
            found = None
            continue
        m = STEP_RE.search(what)
        if m and 0 <= int(m.group(1)) <= int(m.group(2)) and int(m.group(2)) >= 1:
            found = {"step": int(m.group(1)), "of": int(m.group(2)), "at": h.get("at", "")}
    return found


def work_start(j: dict) -> str:
    """When work on this job began: its first claim since it was added or last reopened (released-and-reclaimed
    stretches count as one piece of work), so % done by time covers the whole job, not just the latest run."""
    start = ""
    for h in j.get("history") or []:
        what = str(h.get("what", ""))
        if what.startswith(("added", "reopened")):
            start = ""
        elif what.startswith("claimed") and not start:
            start = h.get("at", "")
    return start


def mini_heartbeat() -> dict | None:
    """The Mini's relay heartbeat (scripts/chief_relay.py push_heartbeat) from the mini-heartbeat branch, if any."""
    import subprocess
    try:
        subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "mini-heartbeat"], capture_output=True, timeout=60, check=True)
        out = subprocess.run(["git", "-C", str(ROOT), "show", "FETCH_HEAD:heartbeat.json"], capture_output=True, text=True,
                             timeout=30, check=True).stdout
        return json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def mini_work(alljobs: list[dict], since: str) -> dict:
    """What the Mac mini's agents (Cursor, Grok, Codex) actually did since a date, from the queue history: each claim
    to its release/done/block is one stretch of work (capped at 8 h, so a claim left open overnight doesn't count as
    work). Ben, 8 Oct: at the check-in, would Claude Max cover what Cursor does?"""
    jobs, minutes, by_film, by_agent = set(), 0.0, {}, {}
    for j in alljobs:
        if j.get("needs") != "mini":
            continue
        start = None
        for h in j.get("history") or []:
            what, at = h.get("what", ""), _t(h.get("at", ""))
            if what.startswith("claimed"):
                start = (at, h.get("by", ""))
            elif start and at and start[0] and what.split(":")[0] in ("released", "done", "blocked", "block"):
                if h.get("at", "") >= since:
                    m = min(8 * 60, max(0.0, (at - start[0]).total_seconds() / 60))
                    jobs.add(j["id"])
                    minutes += m
                    film = str(j.get("film") or "")  # a bare number, or already a whole key ("<LABEL>:…")
                    key = "admin" if not film else film if slug_of(film.split(":", 1)[0]) else f"{channels.label_of_job(j)}:{film}"
                    by_film[key] = by_film.get(key, 0) + m
                    who = start[1] or "?"
                    by_agent[who] = by_agent.get(who, 0) + m
                start = None
    return {"since": since, "jobs": len(jobs), "minutes": round(minutes),
            "byFilm": {k: round(v) for k, v in sorted(by_film.items())}, "byAgent": {k: round(v) for k, v in by_agent.items()}}


def lanes_info(alljobs: list[dict]) -> dict:
    out = {}
    for lane in ("mini", "gemini", "cloud", "ben"):
        acts = [(h["at"], h.get("by", ""), h["what"]) for j in alljobs if j.get("needs") == lane
                for h in j.get("history") or [] if h.get("by") and h.get("by") != "claude" or lane == "cloud"]
        if acts:
            at, by, what = max(acts)
            out[lane] = {"lastAt": at, "lastBy": by, "lastWhat": what[:160]}
    return out


# ---- Film by film (Ben, 8 Oct): how long each stage has been where it is, and Claude's plain note per film ----
BRIEFS = ROOT / "05_Analytics" / "kanban" / "film_briefs.json"


def since_from_history(snaps: list[tuple[str, dict]], truncated: bool) -> dict:
    """snaps: [(iso time, {key: state})], oldest first. When each key took the state it has now. A key that already
    had that state in the oldest snapshot of a cut-short history gets no time (we can't see when it started)."""
    if not snaps:
        return {}
    cur = snaps[-1][1]
    out = {}
    for key, state in cur.items():
        at = None
        for when, states in reversed(snaps):
            if states.get(key) != state:
                break
            at = when
        if at and not (truncated and at == snaps[0][0]):
            out[key] = at
    return out


def file_history(repo: Path, rel: str, states, limit: int = 80) -> dict:
    """since_from_history over the git history of one JSON file. states(doc) -> {key: state}."""
    import subprocess
    try:
        log = subprocess.run(["git", "-C", str(repo), "log", f"-n{limit}", "--format=%H %cI", "--", rel],
                             capture_output=True, text=True, timeout=60, check=True).stdout.split("\n")
        shallow = subprocess.run(["git", "-C", str(repo), "rev-parse", "--is-shallow-repository"],
                                 capture_output=True, text=True, timeout=30).stdout.strip() == "true"
    except (OSError, subprocess.SubprocessError):
        return {}
    commits = [line.split(" ", 1) for line in log if " " in line][::-1]
    snaps = []
    for h, at in commits:
        try:
            doc = json.loads(subprocess.run(["git", "-C", str(repo), "show", f"{h}:{rel}"], capture_output=True,
                                            text=True, timeout=30, check=True).stdout)
            snaps.append((at, states(doc)))
        except (OSError, subprocess.SubprocessError, ValueError, AttributeError, TypeError, KeyError):
            continue
    return since_from_history(snaps, truncated=shallow or len(commits) >= limit)


LIVE = ("doing", "review", "blocked")  # only stages in hand get a "since"; done and to-do stages don't need one


def add_since_status(films: list[dict], root: Path, pattern: str) -> None:
    """One status file per film: when each stage in hand took its state, from that file's own history. `pattern` is
    the channel's own (channels.pipeline 'path'): its `*` is the film folder, which opens with the film number."""
    for f in films:
        d = next(iter(sorted(root.glob(pattern.replace("*", f"{f.get('film')}_*", 1)))), None)
        if not d:
            continue
        since = file_history(root, str(d.relative_to(root)),
                             lambda doc: {k: v.get("state") for k, v in (doc.get("stages") or {}).items()})
        for k, st in (f.get("stages") or {}).items():
            if st.get("state") in LIVE and since.get(k) and not st.get("since"):
                st["since"] = since[k]


def add_since_pipeline(repo: Path, pipeline: dict, path: str) -> None:
    """One pipeline file for the channel: the same, from that one file's history."""
    since = file_history(repo, path,
                         lambda doc: {f"{f['id']}/{k}": v.get("status") for f in doc["films"] for k, v in f["stages"].items()})
    for f in pipeline.get("films", []):
        for k, st in (f.get("stages") or {}).items():
            if st.get("status") in LIVE and since.get(f"{f['id']}/{k}") and not st.get("since"):
                st["since"] = since[f"{f['id']}/{k}"]


def load_briefs() -> dict:
    if not BRIEFS.exists():
        return {}
    films = json.loads(BRIEFS.read_text()).get("films", {})
    bad = [k for k in films if not channels.strict_key_re().fullmatch(k)]
    urls = [u for u in [json.loads(BRIEFS.read_text()).get("uatFolderUrl", "")] + [b.get("uatUrl", "") for b in films.values()] if u]
    if any(not u.startswith("https://www.icloud.com/") for u in urls):
        raise SystemExit("film_briefs.json: UAT links must be https://www.icloud.com/ share links")
    if bad:
        raise SystemExit(f"film_briefs.json: keys must be {' or '.join(f'{c}:NNN' for c in sorted(channels.labels()))}, not {bad}")
    return films


# ---- Order of work (Ben, 10 Oct: "the order of work seems to be gone") ----
# The board shows each live job's place in line, the same order scripts/jobs.py's `next` uses: what a worker holds
# first, then jobs.order() (addressed to the agent, urgent in the order named, focus film, other films, quick jobs, id),
# skipping a job until the job it waits for (`after`) is done. Two lines: the Mac mini's workers (Cursor/Codex take
# mini, gemini and any) and the Chief (jobs addressed `for: chief`, and cloud). A job held up by a blocked job or one in
# the other line has no number; it says what it waits for.
WORKER_NEEDS = {"mini", "gemini", "any"}


def _job_order():
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        import jobs as _jobs  # the queue's own sort key, so the board can't drift from it
        return _jobs.order
    except Exception:  # noqa: BLE001  (fallback copy of jobs.order, 9 Oct)
        def order(job, focus=()):
            u = job.get("urgent")
            rank = u if isinstance(u, int) and not isinstance(u, bool) else 0
            return (0 if job.get("for") else 1, 0 if u else 1, rank if u else 0,
                    0 if job.get("film") and job["film"] in focus else 1, 0 if job.get("film") else 1,
                    0 if (job.get("eta_min") or 120) <= 60 else 1, job["id"])
        return order


def line_of(j: dict) -> str:
    if j.get("needs") == "ben":
        return "ben"
    if j.get("for") == "chief" or j.get("needs") == "cloud":
        return "chief"
    return "mini" if j.get("needs") in WORKER_NEEDS else "other"


# ---- Date gates (Ben, 11 Oct: "No eta" on a job that can't start before an air date) ----
# A job's not-before time: its own `not_before` field if it has one, else a date written next to gate words in its title
# or the top of its body ("mark done on/after Sun 8 Nov 18:00Z", "once ... is public (Sun 8 Nov 18:00Z)"). A trailing Z
# is UTC; otherwise London time. A job waiting (`after`) on a gated job inherits the gate.
GATE_WORDS = re.compile(r"date gate|on/after|on or after|not before|only on|go(?:es)?[- ]public|is public|shows as public", re.I)
GATE_DATE = re.compile(r"\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*\s+(\d{1,2})\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*"
                       r"(?:\s+(\d{4}))?\s+(\d{1,2}):(\d{2})\s*(Z|UTC)?")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def gate_of(j: dict, today=None) -> str:
    """Ben, 12 Oct 2026 14:37: no fixed start times on the board. A job waiting on an input is blocked/after, not
    clocked, so there is no start gate to show."""
    return ""


def _old_gate_of(j: dict, today=None) -> str:  # kept for reference; unused
    import datetime as _dt
    from zoneinfo import ZoneInfo
    if j.get("not_before"):
        return str(j["not_before"])
    for text in (j.get("title") or "", (j.get("body") or "")[:400]):
        if not GATE_WORDS.search(text):
            continue
        m = GATE_DATE.search(text)
        if not m:
            continue
        d, mon, yr, hh, mm, z = m.groups()
        today = today or _dt.datetime.now(_dt.timezone.utc)
        year = int(yr) if yr else today.year
        tz = _dt.timezone.utc if z else ZoneInfo("Europe/London")
        t = _dt.datetime(year, MONTHS.index(mon[:3]) + 1, int(d), int(hh), int(mm), tzinfo=tz)
        if not yr and t < today - _dt.timedelta(days=60):
            t = t.replace(year=year + 1)
        return t.astimezone(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    return ""


def gates(alljobs: list[dict]) -> dict:
    """{id: not-before ISO} for live jobs, own gate or inherited along `after`."""
    byid = {j["id"]: j for j in alljobs}
    out = {}

    def g(j, seen=()):
        if j["id"] in out:
            return out[j["id"]]
        own = gate_of(j)
        dep = byid.get(j.get("after") or "")
        inh = g(dep, seen + (j["id"],)) if dep and dep["id"] not in seen and dep.get("status") != "done" else ""
        out[j["id"]] = max(own, inh)
        return out[j["id"]]
    for j in alljobs:
        if j.get("status") in ("open", "claimed", "blocked"):
            g(j)
    return {k: v for k, v in out.items() if v}


def _queue_key(alljobs: list[dict], focus=()):
    """The scheduler's own sort key over the whole queue (jobs.ordered): a job inherits the earliest deadline of the
    work waiting on it, and the film that airs soonest goes first. 24 Nov 2026: the board sorted each job alone, so the
    film 3 graphic (no due of its own, blocking film 3's Thursday watch) showed 24th behind next week's Shorts."""
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        import datetime as _dt
        import jobs as _jobs
        flow = _jobs.workflow
        due = flow.deadlines(alljobs)
        try:
            from workflow_board import load_tracker
            tracker = load_tracker()
            nearest, air = flow.near_watch(tracker), flow.air_dates(tracker)
        except Exception:  # noqa: BLE001  (no tracker: deadlines alone)
            nearest, air = (), None
        at = _dt.datetime.now(_dt.timezone.utc)
        return lambda j: flow.order(j, due, tuple(focus), at, nearest, air, alljobs)
    except Exception:  # noqa: BLE001
        order = _job_order()
        return lambda j: order(j, tuple(focus))


def run_order(alljobs: list[dict], focus=()) -> dict:
    """{"lines": {"mini": [ids in run order], "chief": [...]}, "pos": {id: {line, pos, waitsFor}}}. pos 0 = in hand now."""
    key = _queue_key(alljobs, focus)
    live = {j["id"]: j for j in alljobs if j.get("status") in ("open", "claimed", "blocked")}
    out, lines = {}, {}
    for ln in ("mini", "chief"):
        mine = [j for j in live.values() if line_of(j) == ln]
        seq = [j["id"] for j in sorted((j for j in mine if j["status"] == "claimed"), key=lambda j: j["id"])]
        for i in seq:
            out[i] = {"line": ln, "pos": 0}
        done, n = set(seq), 0
        todo = [j for j in mine if j["status"] == "open"]
        while True:
            ready = [j for j in todo if j["id"] not in done and (not j.get("after") or j["after"] not in live or j["after"] in done)]
            if not ready:
                break
            j = min(ready, key=key)
            done.add(j["id"]); seq.append(j["id"]); n += 1
            out[j["id"]] = {"line": ln, "pos": n}
        for j in mine:
            if j["id"] not in out:
                out[j["id"]] = {"line": ln, "pos": None,
                                "waitsFor": "" if j["status"] == "blocked" else j.get("after", "")}
        lines[ln] = seq
    return {"lines": lines, "pos": out}


# ---- Who reviews (Ben's studio, 9 Oct): reviews, PASSes, music checks and final OKs are the Chief's, not Claude's ----
# The film notes and status files were written while Claude was Chief. The board says "Chief" for every review step
# still to come; done steps keep who really did them. Claude's own making work (drawing, graphics) keeps its name.
REVIEW_WORDS = re.compile(r"\b(check|checks|review|reviews|pass|passes|PASS|listen|final OK|OK|approve|launch check|look at|sees stills|frame by frame)\b", re.I)
REVIEW_TEXT = [(re.compile(r"\bClaude's final OK\b"), "the Chief's final OK"),
               (re.compile(r"\bClaude launch check\b"), "Chief launch check"),
               (re.compile(r"\bClaude sees stills\b"), "The Chief sees stills"),
               (re.compile(r"\bClaude (checks|reviews|passes|listens|OKs)\b"), r"The Chief \1")]


def chief_text(s):
    if not isinstance(s, str) or "Claude" not in s:
        return s
    for rx, rep in REVIEW_TEXT:
        s = rx.sub(rep, s)
    return re.sub(r"(^|[.!?]\s+)the Chief", r"\1The Chief", s)


# ---- Who does each step still to do (Ben, 12 Oct: "Is Gemini not used at all?") ----
# From 11 Oct, scripts/routing.py decides who does each kind of job (AGENTS.md "Who does what"). Past steps keep their
# true doer (a done stage's owner, or the agent that claimed/finished the job). A step still to do shows the routed
# worker for its kind: a film-note step with `kind`, or with a `job` whose queue entry has a kind. A job that is claimed
# shows whoever holds it. Queue jobs titled with a channel's label and a film number ("<LABEL> 006 ...") that the
# note doesn't name are added to the note, as the page itself does for the channel whose document carries the queue,
# so every channel's card moves with the queue.
PIPELINE_STAGE_KIND = {"topic": "review", "script": "script", "facts": "facts", "package": "listing", "vo": "vo",
                       "shorts_scripts": "script", "shorts_vo": "vo", "picture": "video", "edit": "assembly",
                       "thumbnails": "chart", "scheduled": "studio"}


def titled(label: str) -> re.Pattern:
    """A queue job's title that opens with this channel's label and a film number."""
    return re.compile(rf"^{re.escape(label)}\s+(\d{{3}})\b")
# A step with no kind still routes when its words say plainly what it is: a facts check (Gemini) or code graphics (Codex).
KIND_WORDS = [("facts", re.compile(r"\bfact[- ]?checks?\b|\bsources\b|\bcheck (?:every|the|all) (?:numbers?|dates?|claims?|facts?)", re.I)),
              ("chart", re.compile(r"\bcharts?\b|\bgraphs?\b|people cards?|code graphics|\boverlays?\b|date stamps?|\bWHO cards?", re.I))]


def kind_of_step(what: str) -> str:
    return next((k for k, rx in KIND_WORDS if rx.search(what or "")), "")


def worker_name(agent: str, model: str = "") -> str:
    """Board name for a routing lane: the model's maker for model-led lanes, else the worker."""
    if model == "grok" or agent == "chief":
        return "Chief"
    if model == "cursor-claude-opus-5-5":
        return "Claude (in Cursor)"
    if model.startswith("claude"):
        return "Claude"
    if model == "gemini-agy":
        return "Gemini"
    if model.startswith("gpt-"):
        return "Codex"
    return {"cursor": "Cursor", "codex": "Codex", "gemini": "Gemini", "claude": "Claude"}.get(agent, agent.title())


def _routing():
    sys.path.insert(0, str(ROOT / "scripts"))
    import routing
    return routing


def routing_doc() -> dict:
    """{kind: {what, who, chain}} for the page: who does each kind first, then the stand-ins in order."""
    r = _routing()
    return {k: {"what": what, "who": worker_name(*ch[0]), "chain": [worker_name(a, m) for a, m in ch]}
            for k, (what, ch, _how) in r.CHAINS.items()}


def routed_who(kind: str = "", model: str = "") -> str:
    r = _routing()
    if model and model in r.RUNS_ON and not kind:
        return worker_name(r.RUNS_ON[model], model)
    if kind == "chief" and not model:
        return "Chief"  # a Chief job goes to whoever is elected (Claude first since 9 Nov 2026), so name the role
    ch = r.job_chain({"kind": kind, "model": model})
    if not ch:
        return ""
    if model and model in r.RUNS_ON:  # a job pinned to a model runs on that model's worker
        return worker_name(r.RUNS_ON[model], model)
    return worker_name(*ch[0])


def job_doer(j: dict) -> str:
    """The agent that holds or finished a job ("chief/gemini" is Gemini run by the Chief; "chief" alone is Grok)."""
    b = str(j.get("by") or "").lower()
    last = b.split("/")[-1]
    if last in ("gemini", "agy"):
        return "Gemini"
    if b == "chief" or b.startswith("chief/"):
        return "Grok"
    return last.title() if last else ""


def job_who(j: dict) -> str:
    """Who a queue job shows on a card: whoever holds or did it, else the routed worker for its kind."""
    if j.get("status") in ("claimed", "done") and j.get("by"):
        return job_doer(j)
    return routed_who(j.get("kind") or "", j.get("model") or "")


def queue_job_steps(briefs: dict, alljobs: list[dict]) -> dict:
    """Add live queue jobs a note doesn't name yet (before Ben's own steps), each with its job id and kind. For every
    channel but the one whose document carries the queue: the page adds that one's jobs itself."""
    out = {}
    live = [j for j in alljobs if j.get("status") in ("open", "claimed", "blocked")]
    own = channels.label(channels.queue_key())
    for k, b in briefs.items():
        label = k.split(":", 1)[0]
        if label == own or not slug_of(label):
            out[k] = b
            continue
        title = titled(label)
        steps = list(b.get("steps") or [])
        named = {x for st in steps for x in (st.get("job"), st.get("afterJob")) if x}
        extra = []
        for j in live:
            m = title.match(j.get("title") or "")
            if (j.get("film") == k or (m and f"{label}:" + m.group(1) == k)) and j["id"] not in named:
                what = re.sub(r"\s*\([^)]*\)", "", title.sub("", j.get("title") or "")).strip(" :·")
                extra.append({"who": job_who(j), "what": what[:90], "job": j["id"], **({"kind": j["kind"]} if j.get("kind") else {})})
        if extra:
            at = next((i for i, st in enumerate(steps) if st.get("who") == "Ben" and not st.get("done")), len(steps))
            steps[at:at] = extra
            b = dict(b, steps=steps)
        out[k] = b
    return out


def route_steps(briefs: dict, alljobs: list[dict]) -> dict:
    """A step still to do shows the routed worker for its kind (or whoever holds its job); Ben's steps and done steps
    keep their name."""
    byid = {j["id"]: j for j in alljobs}
    out = {}
    for k, b in briefs.items():
        steps = []
        for st in b.get("steps") or []:
            if not st.get("done") and st.get("who") != "Ben":
                j = byid.get(st.get("job") or "")
                kind = st.get("kind") or (j or {}).get("kind") or kind_of_step(st.get("what", ""))
                who = job_who(j) if j and (j.get("status") in ("claimed", "done") or j.get("kind")) else routed_who(kind) if kind else ""
                if who:
                    st = dict(st, who=who, **({"kind": kind} if kind else {}))
            steps.append(st)
        out[k] = dict(b, steps=steps) if "steps" in b else b
    return out


def route_stages(films: list, kinds: dict) -> None:
    """A film's stages still to do with no owner: the routed worker for the stage's kind (done stages keep their
    doer). `kinds` is {stage: the kind of job it is}, the channel's own (channels.stage_kinds); a stage whose kind
    is not named is left alone. It reads either shape of stage record: `status` (one pipeline file for the channel)
    or `state` (one status file per film)."""
    for f in films or []:
        for key, st in (f.get("stages") or {}).items():
            if isinstance(st, dict) and (st.get("status") or st.get("state")) == "todo" and not st.get("owner") and key in kinds:
                st["owner"] = routed_who(kinds[key])


def route_pipeline_stages(pipeline: dict, kinds: dict | None = None) -> None:
    """The same for a channel's one pipeline file. Until that channel names its stages' kinds in its own settings,
    the kinds are the ones this file has always used for it (PIPELINE_STAGE_KIND)."""
    route_stages(pipeline.get("films", []), kinds or PIPELINE_STAGE_KIND)


# ---- Ben's handoffs (Ben, 10 Oct: the card said "Waiting for you" while the For-you box said nothing to check) ----
# "Waiting for you" only when the cut really is in Ben's For-you box: the note has `you` set and the board has a Watch
# link for it. Any other step of Ben's still to come is a future handoff and reads "Ready for you" with its date.
READY = "Ready for you"


def ben_handoffs(briefs: dict, watch: dict) -> dict:
    out = {}
    for k, b in briefs.items():
        ready_now = bool(b.get("you")) and k in watch
        if not ready_now and any(st.get("who") == "Ben" and not st.get("done") for st in b.get("steps") or []):
            b = dict(b, steps=[dict(st, who=READY) if st.get("who") == "Ben" and not st.get("done") else st
                               for st in b["steps"]])
        out[k] = b
    return out


def chief_reviews(briefs: dict) -> dict:
    out = {}
    for k, b in briefs.items():
        b = {f: (chief_text(v) if f in ("line", "holdup", "limit", "timing", "you", "youShort") else v) for f, v in b.items()}
        steps = []
        for st in b.get("steps") or []:
            if st.get("who") == "Claude" and not st.get("done") and REVIEW_WORDS.search(st.get("what", "")):
                st = dict(st, who="Chief")
            steps.append(st)
        if "steps" in b:
            b["steps"] = steps
        out[k] = b
    return out


# ---- Watch links (Ben, 9 Oct 22:51): every cut waiting for Ben gets a button that opens it on his phone ----
# One link per film, best first:
#   1. an explicit `watch` {url, version, label} on the film: OWB status.json (top level), HOS PIPELINE.json (film),
#      or film_briefs.json (film note). Set it when the link is something the board can't find by itself.
#   2. the film's long upload in 00_Brand/Channel-Setup/social/UPLOADS.json (private/scheduled YouTube video), unless a
#      newer cut sits in the UAT folder (Ben has to watch the newest one).
#   3. the newest cut in iCloud Drive (OWB UAT/NNN_*.mp4; HOS UAT/NNN_*/... ), the *_PHONE.mp4 copy when there is one,
#      as a Files-app link (shareddocuments://...): the file is already in Ben's iCloud Drive, nothing is shared.
# Read where the files are (the Mini); elsewhere step 3 finds nothing and the board falls back to the folder note.
UPLOADS: dict = {}  # {slug: a register to read instead of the channel's own}; tests set it
ICLOUD = Path.home() / "Library" / "Mobile Documents" / "com~apple~CloudDocs"
UAT_DIRS: dict = {}  # {label: a watch folder to read instead of the channel's own}; tests set it


def uat_dir(label: str) -> Path:
    """The channel's watch folder (channel.json `uat_dir`): what its env var names, else its folder in iCloud Drive."""
    if label in UAT_DIRS:
        return UAT_DIRS[label]
    kept = (channels.get(slug_of(label)).get("uat_dir") or {}) if slug_of(label) else {}
    return Path(os.environ.get(kept.get("env") or "", "") or ICLOUD / (kept.get("icloud") or f"{label} UAT"))


def uploads_path(slug: str) -> Path | None:
    return UPLOADS.get(slug) or channels.uploads_file(slug)
PHONE_ROOT = "/private/var/mobile/Library/Mobile Documents/com~apple~CloudDocs"
# Only explicit hand-set watch links pass this allowlist; generated stream links use SITE_URL below.
WATCH_OK = (site_url() + "/api/watch?", "https://youtu.be/", "https://www.youtube.com/", "https://studio.youtube.com/", "https://www.icloud.com/")
VIDEO_EXT = (".mp4", ".mov", ".m4v")


def version_of(name: str) -> str:
    m = re.findall(r"_v(\d+[a-z]*)(?=[_.]|$)", Path(name).stem, flags=re.I)
    return "v" + m[-1].lower() if m else ""


def version_key(v: str) -> tuple:
    m = re.fullmatch(r"v(\d+)([a-z]*)", v or "")
    return (int(m.group(1)), m.group(2)) if m else (-1, "")


def explicit_watch(w) -> dict | None:
    if not isinstance(w, dict) or not str(w.get("url", "")).startswith(WATCH_OK):
        return None
    kind = "icloud" if "icloud.com" in w["url"] else "stream" if "/api/watch?" in w["url"] else "youtube"
    return {"url": w["url"], "version": str(w.get("version", "")), "label": str(w.get("label", "")), "kind": kind,
            "source": "set by hand"}


def newest_uat(ch: str, film: str) -> dict | None:
    root = uat_dir(ch)
    if not root.is_dir():
        return None
    pat = re.compile(rf"^({re.escape(slug_of(ch))}_)?{film}[_\-]", re.I)  # a cut's name may open with its channel
    files = []
    try:
        for p in root.iterdir():
            if p.is_file() and pat.match(p.name) and p.suffix.lower() in VIDEO_EXT:
                files.append(p)
            elif p.is_dir() and pat.match(p.name):
                files += [q for q in p.rglob("*") if q.is_file() and q.suffix.lower() in VIDEO_EXT
                          and not any(w in part.lower() for part in q.relative_to(p).parts[:-1] for w in ("short", "stills"))]
    except OSError:
        return None
    files = [p for p in files if version_of(p.name)]
    if not files:
        return None
    top = max(version_key(version_of(p.name)) for p in files)
    same = [p for p in files if version_key(version_of(p.name)) == top]
    phone = [p for p in same if "_phone" in p.stem.lower()]
    pick = max(phone or same, key=lambda p: p.stat().st_mtime)
    rel = pick.relative_to(ICLOUD) if ICLOUD in pick.parents else pick.relative_to(root.parent)
    streamed = stream_link(ch, film, pick, rel.as_posix())
    if streamed:
        return streamed
    from urllib.parse import quote
    return {"url": "shareddocuments://" + quote(f"{PHONE_ROOT}/{rel.as_posix()}"), "version": version_of(pick.name),
            "label": "", "kind": "files", "file": rel.as_posix(), "source": "iCloud Drive"}


# Streamed watch links (Ben, 15 Oct: "Clicking watch does not play the film"). Safari can't play a Files-app link, so a
# cut is uploaded once to the Cloudflare R2 bucket (the Vercel Blob store until 23 Oct; no Blob fallback since 29 Oct)
# and the button opens /api/watch?v=<id> (plays in the browser;
# needs Ben's board code, never public in board.json). The register maps the cut's iCloud path (relative to CloudDocs) to
# its id: WATCH_REGISTER in the repo (committed by whoever uploads by hand) plus WATCH_LOCAL_REGISTER on the Mini (written
# by the auto-upload below). Auto-upload runs only when the four R2 keys are set (r2_ready) and the file is at most
# WATCH_AUTO_MAX bytes (bigger cuts need a phone proxy first, e.g. 720p
# ~1.3 Mbit/s, uploaded with scripts/watch_upload.mjs and added to the register). Otherwise the Files link stays.
SITE_URL = site_url()
WATCH_REGISTER = ROOT / "05_Analytics" / "kanban" / "watch_uploads.json"
WATCH_LOCAL_REGISTER = Path(os.environ.get("WATCH_LOCAL_REGISTER", str(Path.home() / ".config" / "studio-kanban" / "watch_uploads.json")))
WATCH_AUTO_MAX = int(os.environ.get("WATCH_AUTO_MAX", str(120 * 1024 * 1024)))


def watch_id(ch: str, film: str, version: str, filename: str) -> str:
    """Include the exact cut name: a film/version can contain several different Shorts.

    Hash the basename before slugging so punctuation/case cannot collapse distinct names.
    Top-level and nested aliases of the same named cut intentionally share an ID.
    Existing register entries retain their IDs until explicitly repaired.
    """
    import hashlib
    name = Path(filename).name
    digest = hashlib.sha256(name.encode()).hexdigest()[:20]
    prefix = re.sub(r"[^a-z0-9_-]", "-", f"{ch}-{film}-{version or 'cut'}".lower())[:42]
    return f"{prefix}-{digest}"


def watch_register() -> dict:
    reg = {}
    for p in (WATCH_REGISTER, WATCH_LOCAL_REGISTER):
        try:
            reg.update((json.loads(p.read_text()) or {}).get("files", {}))
        except (OSError, ValueError, AttributeError):
            pass
    return reg


def watch_retired() -> dict:
    """{wid: {link, ...}} for copies scripts/watch_retire.py deleted (J6794): never uploaded again; the card links out."""
    out = {}
    for p in (WATCH_REGISTER, WATCH_LOCAL_REGISTER):
        try:
            out.update((json.loads(p.read_text()) or {}).get("retired", {}))
        except (OSError, ValueError, AttributeError):
            pass
    return out


def retired_link(wid: str, rel: str, version: str) -> dict:
    """The card for a retired copy: its YouTube link when known, else the cut in iCloud Drive (not a dead player)."""
    from urllib.parse import quote
    link = str((watch_retired().get(wid) or {}).get("link") or "")
    if link.startswith(("https://youtu.be/", "https://www.youtube.com/")):
        return {"url": link, "version": version, "label": "", "kind": "youtube", "file": rel,
                "source": "YouTube (watch copy retired)"}
    if rel.startswith("/"):   # a NAS (or other absolute) path: no phone link can reach it, so name where the cut is (J6797)
        return {"url": "", "version": version, "label": "", "kind": "files", "file": rel,
                "source": "NAS (watch copy retired)"}
    return {"url": "shareddocuments://" + quote(f"{PHONE_ROOT}/{rel}"), "version": version, "label": "", "kind": "files",
            "file": rel, "source": "iCloud Drive (watch copy retired)"}


R2_KEYS = ("R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY", "R2_PUBLIC_URL")
WATCH_RETRY_S = 6 * 3600   # a failed upload isn't tried again for this long (not a 90 MB upload every minute)


def env_files() -> list[Path]:
    """Where 07_Content-Ops/.env may be. board_publish.py runs this from a sparse worktree with no .env of its own
    (J0888, 23 Oct 2026), so the main checkout's is tried too: $ORBIT_REPO, then ~/YouTube/orbit-with-ben.
    scripts/watch_upload.mjs looks in the same places, in the same order."""
    roots = [ROOT, Path(os.environ["ORBIT_REPO"]) if os.environ.get("ORBIT_REPO") else None,
             channels.studio_checkout()]
    return [r / "07_Content-Ops" / ".env" for r in roots if r]


def materialise(path: Path, wait_s: int = 300) -> bool:
    """macOS evicts iCloud Drive files when the disk is low (J0888: the _PHONE copies were 'dataless' and Node's read
    failed with error -11). Ask iCloud for the file and wait until its bytes are on disk. True when readable."""
    import shutil, subprocess, time as _t
    def local() -> bool:
        try:
            st = path.stat()
        except OSError:
            return False
        return st.st_size > 0 and getattr(st, "st_blocks", 1) * 512 >= st.st_size * 0.9
    if local():
        return True
    if not shutil.which("brctl"):
        return False
    subprocess.run(["brctl", "download", str(path)], capture_output=True, timeout=60)
    end = _t.time() + wait_s
    while _t.time() < end:
        if local():
            return True
        _t.sleep(5)
    return False


def r2_ready(env_file: Path | None = None) -> bool:
    """The R2 keys watch_upload.mjs needs, from the environment or 07_Content-Ops/.env (23 Oct 2026: Blob suspended)."""
    if all(os.environ.get(k) for k in R2_KEYS):
        return True
    text = None
    for f in ([env_file] if env_file else env_files()):
        try:
            text = f.read_text()
            break
        except OSError:
            continue
    if text is None:
        return False
    found = {m.group(1) for m in re.finditer(r"^\s*(?:export\s+)?(R2_[A-Z_]+)\s*=\s*\S", text, flags=re.M)}
    return all(k in found or os.environ.get(k) for k in R2_KEYS)


def start_phone_copy(wid: str, path: Path, rel: str) -> bool:
    """Start scripts/watch_phone_copy.py for a cut too big to send as it is (Ben, 22 Dec 2026). True when one was started."""
    import subprocess
    import watch_phone_copy
    if watch_phone_copy.busy():
        return False
    log = WATCH_LOCAL_REGISTER.parent / "watch_phone_copy.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "a") as out:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve().parent / "watch_phone_copy.py"), wid, str(path), rel],
                         stdin=subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True)
    return True


PHONE_COPY_MAX_GUESS = 300_000_000


def phone_copy_guess(size: int) -> int:
    """Room to ask the video store for before making a phone copy. A 720p copy is about an eighth of a 1080p master
    (Rubber Tanks: 1.44 GB to 180 MB), so a fifth is a safe guess; a near-lossless master is far bigger than its copy,
    hence the ceiling. Only a guess, to save a pointless encode: the real copy is measured under the upload lock."""
    return max(1, min(size // 5, PHONE_COPY_MAX_GUESS))


def auto_upload(wid: str, path: Path, rel: str, big_ok: bool = False) -> bool:
    """Send a cut to the board's player. A cut over WATCH_AUTO_MAX gets a phone copy only with `big_ok`, which ask_watch
    sets for a cut waiting on Ben. Without that limit every old film in the UAT folders was queued for one (22 Dec 2026:
    it began with Orbit 019), and the video store is free only up to 10 GB."""
    from engine_guard import require_active
    require_active(ROOT)
    # R2 only (29 Oct 2026): WATCH_UPLOAD_KEY no longer enables an upload, because the Vercel Blob fallback is gone.
    try:
        if not r2_ready():
            return False
        size = path.stat().st_size
        big = size > WATCH_AUTO_MAX
    except OSError:
        return False
    if big and not big_ok:
        return False
    try:
        cur = json.loads(WATCH_LOCAL_REGISTER.read_text())
    except (OSError, ValueError):
        cur = {}
    from time import time
    if time() - float((cur.get("failed") or {}).get(wid, 0)) < WATCH_RETRY_S:
        return False
    import subprocess
    if big:
        # Probe before expensive encoding; the final proxy is checked again under the upload lock. It asks for the
        # copy's size, never the master's: a 1.4 GB film was refused at 6.2 GB of 7 (28 Dec 2026) for a 180 MB copy.
        try:
            check = subprocess.run(["node", str(ROOT / "scripts" / "watch_upload.mjs"), wid, str(path), "--check-only",
                                    f"--bytes={phone_copy_guess(size)}"],
                                   capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            return False
        if check.returncode:
            return False
    if big:   # a full film: a phone-size copy is made and uploaded in the background, and the player shows once it's there
        start_phone_copy(wid, path, rel)
        return False
    if not materialise(path):
        print(f"watch upload {wid}: {path.name} is still only in iCloud (not downloaded); trying again next run",
              file=sys.stderr)
        return False
    try:
        r = subprocess.run(["node", str(ROOT / "scripts" / "watch_upload.mjs"), wid, str(path)], capture_output=True,
                           text=True, timeout=900, cwd=str(ROOT / "05_Analytics" / "kanban" / "board_site"))
    except (OSError, subprocess.TimeoutExpired):
        return False
    if r.returncode != 0:
        print(f"watch upload {wid} failed: {r.stderr.strip()[-200:]}", file=sys.stderr)
        cur.setdefault("failed", {})[wid] = time()
        WATCH_LOCAL_REGISTER.parent.mkdir(parents=True, exist_ok=True)
        WATCH_LOCAL_REGISTER.write_text(json.dumps(cur, indent=2) + "\n")
        return False
    cur.setdefault("files", {})[rel] = wid
    (cur.get("failed") or {}).pop(wid, None)
    WATCH_LOCAL_REGISTER.parent.mkdir(parents=True, exist_ok=True)
    WATCH_LOCAL_REGISTER.write_text(json.dumps(cur, indent=2) + "\n")
    return True


def stream_link(ch: str, film: str, pick: Path, rel: str) -> dict | None:
    version = version_of(pick.name)
    wid = watch_register().get(rel) or watch_id(ch, film, version, pick.name)
    if wid in watch_retired():
        return retired_link(wid, rel, version)
    if not watch_register().get(rel):
        if not auto_upload(wid, pick, rel):
            return None
    return {"url": f"{SITE_URL}/api/watch?v={wid}", "version": version, "label": "", "kind": "stream", "file": rel,
            "source": "Studio Kanban (plays in the browser)"}


def release_record(film: str, root: Path | None = None) -> dict | None:
    """Read actual upload receipts; a manifest, dry run or due date is not an upload."""
    root = root or ROOT
    records = []
    for path in sorted((root / "02_Video-Projects").glob(f"{film}_*/11_Upload-Package/PACKAGE_UPLOAD_RESULT*.json")):
        try:
            doc = json.loads(path.read_text())
            upload = doc.get("upload") or {}
            if doc.get("ok") is not True or doc.get("dryRun") is not False or not upload.get("platformPostId"):
                continue
            response = upload.get("responseSummary") or {}
            if isinstance(response, str):
                try:
                    response = json.loads(response)
                except ValueError:
                    response = {}
            publish_at = upload.get("scheduledFor") or response.get("publishAt") or ""
            state = "live" if response.get("privacyStatus") == "public" else "scheduled" if upload.get("scheduledOnPlatform") is True and publish_at else "uploaded"
            records.append({"state": state, "videoId": upload["platformPostId"], "publishAt": publish_at,
                            "source": str(path.relative_to(root))})
        except (OSError, ValueError, TypeError, AttributeError):
            continue
    return records[-1] if records else None


def uploaded_long(film: str, slug: str) -> dict | None:
    try:
        vids = json.loads(uploads_path(slug).read_text()).get("videos", {})
    except (OSError, ValueError, AttributeError):
        return None
    hits = [(vid, v) for vid, v in vids.items() if v.get("kind") == "long"
            and re.match(rf"02_Video-Projects/{film}_", str(v.get("packageDir") or v.get("file") or ""))]
    if not hits:
        return None
    vid, v = hits[-1]
    return {"url": f"https://youtu.be/{vid}", "alt": f"https://studio.youtube.com/video/{vid}/edit",
            "version": version_of(str(v.get("file", ""))), "label": "", "kind": "youtube", "source": "YouTube upload (private until it airs)"}


# Signed Play links (Ben, 25 Oct 2026: "Play should just open the video", no board code). Every /api/watch link in
# board.json gets &e=<unix expiry>&s=<HMAC-SHA256(secret, "<id>.<e>") base64url>, checked by api/watch.js against the
# Vercel env WATCH_LINK_SECRET. The Mini keeps the same value in env WATCH_LINK_SECRET or WATCH_LINK_SECRET_FILE (0600,
# never in git). The expiry is the next 3-hour boundary + 12 h, so a link lives 12-15 h and board.json only changes
# when the bucket rolls (a few pushes a day, not one a minute). board-data is public: an expired link opens nothing.
WATCH_LINK_SECRET_FILE = Path(os.environ.get("WATCH_LINK_SECRET_FILE",
                                             str(Path.home() / ".config" / "studio-kanban" / "watch_link_secret")))
WATCH_LINK_BUCKET_S = 3 * 3600
WATCH_LINK_TTL_S = 12 * 3600


def watch_link_secret() -> str:
    env = os.environ.get("WATCH_LINK_SECRET", "").strip()
    if env:
        return env
    try:
        return WATCH_LINK_SECRET_FILE.read_text().strip()
    except OSError:
        return ""


def sign_watch_url(url: str, now: float | None = None, secret: str | None = None) -> str:
    """Add e/s to a /api/watch?v=<id> link. Unchanged when there's no secret or it isn't a watch link."""
    import base64
    import hashlib
    import hmac
    import time
    from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit
    secret = watch_link_secret() if secret is None else secret
    parts = urlsplit(url or "")
    if not secret or not parts.path.endswith("/api/watch"):
        return url
    q = {k: v[0] for k, v in parse_qs(parts.query).items()}
    vid = q.get("v", "")
    if not vid:
        return url
    now = time.time() if now is None else now
    exp = (int(now) // WATCH_LINK_BUCKET_S + 1) * WATCH_LINK_BUCKET_S + WATCH_LINK_TTL_S
    sig = base64.urlsafe_b64encode(hmac.new(secret.encode(), f"{vid}.{exp}".encode(), hashlib.sha256).digest())
    q.pop("k", None)
    q.update({"v": vid, "e": str(exp), "s": sig.decode().rstrip("=")})
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(q), ""))


def watch_links(documents: dict, briefs: dict) -> dict:
    """{"<LABEL>:026": {url, version, label, kind, source[, alt, file]}} for every film with something to watch.
    `documents` is {slug: that channel's film document}; channels are taken in the registry's order."""
    out = {}
    films = [(slug, channels.label(slug), film, f.get("watch"))
             for slug in channels.slugs() if slug in documents for film, f in film_rows(slug, documents[slug])]
    for slug, ch, film, own in films:
        if not re.fullmatch(r"\d{3}", film):
            continue
        key = f"{ch}:{film}"
        w = explicit_watch(own) or explicit_watch((briefs.get(key) or {}).get("watch"))
        if not w:
            # A one-file channel's long is read back onto its film by attach_pipeline_uploads, not from here.
            yt = None if one_file(slug) else uploaded_long(film, slug)
            uat = newest_uat(ch, film)
            if yt and uat and version_key(uat["version"]) > version_key(yt["version"]):
                yt = None  # a newer cut than the upload is waiting: that's the one to watch
            w = yt or uat
        wf = (briefs.get(key) or {}).get("watchFrom")  # e.g. "v05": no link until that version's phone copy exists
        if w and wf and w.get("version") and version_key(w["version"]) < version_key(str(wf)):
            w = None
        if w:
            if not w["label"]:
                w["label"] = f"Watch {w['version']}" if w.get("version") else "Watch it"
            if w.get("url"):
                w["url"] = sign_watch_url(w["url"])
            out[key] = w
    return out


def ask_watch(e: dict, *, pending: bool = False) -> dict | None:
    """The Play link for one awaits_ben entry (video_tracker.ask_entries): its `file` is a path in iCloud Drive
    (relative to CloudDocs, e.g. "OWB UAT/earth_sudden_air_v05/earth_sudden_air_v05.mp4"), an absolute path, or a
    repo path. Registered cuts reuse their id; others are uploaded once (auto_upload) under a per-entry id. Signed."""
    f = (e.get("file") or "").strip()
    if not f:
        return None
    cands = [Path(f)] if f.startswith("/") else [ICLOUD / f, ROOT / f, channels.studio_checkout() / f]
    pick = next((c for c in cands if c.is_file()), None)
    if pick is None:
        return None
    rel = pick.relative_to(ICLOUD).as_posix() if ICLOUD in pick.parents else str(pick)
    wid = watch_register().get(rel)
    if wid and wid in watch_retired():   # a live ask is never retired (rule b); a closed one links out
        return dict(retired_link(wid, rel, e.get("version") or version_of(pick.name)), label=f"Watch {e.get('version') or 'cut'}")
    if not wid:
        wid = watch_id(e.get("channel", channels.default()), e["id"], e.get("version") or version_of(pick.name), pick.name)
        if wid in watch_retired():
            return dict(retired_link(wid, rel, e.get("version") or version_of(pick.name)), label=f"Watch {e.get('version') or 'cut'}")
        if not pending or not auto_upload(wid, pick, rel, big_ok=True):
            return None
    return {"url": sign_watch_url(f"{SITE_URL}/api/watch?v={wid}"), "version": e.get("version") or version_of(pick.name),
            "label": f"Watch {e.get('version') or 'cut'}", "kind": "stream", "file": rel,
            "source": "Studio Kanban (plays in the browser)"}


def pending_watch_ids(alljobs: list[dict], checks: dict, at=None) -> set[str]:
    """Only waiting, undecided, non-superseded asks may create a new copy. Reuse is always allowed."""
    from video_tracker import ask_entries, ask_check_id, ask_waiting, approved_entries
    entries = ask_entries(alljobs)
    approved = {(e.get("askJob"), e.get("version"), e.get("file")) for e in approved_entries(alljobs)}
    out = set()
    for e in entries:
        if not ask_waiting(e, at) or (e.get("job"), e.get("version"), e.get("file")) in approved:
            continue
        cid = ask_check_id(e)
        if any(other["id"] != e["id"] and (cid in ([other["prev"]] if isinstance(other.get("prev"), str) else other.get("prev") or [])
               or e["id"] in (other.get("prev") or [])) for other in entries):
            continue
        c = checks.get(cid) or {}
        if c.get("verdict") and (not c.get("version") or version_key(c["version"]) >= version_key(e.get("version") or "")):
            continue
        def rank(entry):
            return version_key(entry.get("version") or ""), int(entry["job"][1:]), entry["id"]
        if any(other.get("card") and other.get("card") == e.get("card")
               and rank(other) > rank(e) for other in entries):
            continue
        out.add(e["id"])
    return out


def watch_checks() -> dict | None:
    """Fresh checks supplied by the publisher; a missing/old read cannot authorise a new copy."""
    import time
    try:
        doc = json.loads(Path(os.environ["WATCH_CHECKS_FILE"]).read_text())
        if not 0 <= time.time() - float(doc["at"]) <= 600 or not isinstance(doc["checks"], dict):
            return None
        return doc["checks"]
    except (KeyError, OSError, TypeError, ValueError):
        return None


def watch_storage_status() -> dict:
    try:
        doc = json.loads((WATCH_LOCAL_REGISTER.parent / "watch_storage.json").read_text())
        return {k: doc[k] for k in ("held", "message", "bytes", "limit", "at") if k in doc}
    except (OSError, ValueError, TypeError):
        return {}


def asks_doc(alljobs: list[dict]) -> list[dict]:
    from video_tracker import ask_entries
    out = []
    checks = watch_checks()
    eligible = pending_watch_ids(alljobs, checks) if checks is not None else set()
    for e in ask_entries(alljobs):
        try:
            e["watch"] = ask_watch(e, pending=e["id"] in eligible)
        except (OSError, ValueError) as err:  # a missing link is flagged on the card and by board_check.py
            print(f"ask {e['id']}: no Play link ({err})", file=sys.stderr)
            e["watch"] = None
        out.append(e)
    return out


def approved_doc(alljobs: list[dict]) -> list[dict]:
    """Jobs delivering a cut Ben OK'd (approved_from), each with the Play link of the cut he approved (the same file as
    his ask, so the same watch id is reused)."""
    from video_tracker import approved_entries
    out = []
    for e in approved_entries(alljobs):
        try:
            e["watch"] = ask_watch({**e, "id": e.get("askId") or e.get("askJob") or e["id"]})
        except (OSError, ValueError) as err:
            print(f"approved {e['id']}: no Play link ({err})", file=sys.stderr)
            e["watch"] = None
        out.append(e)
    return out


def long_uploads(root: Path) -> dict[str, dict]:
    """{film number: its long's row} from a channel's own UPLOADS.json: the newest registered, scheduled one, never a
    retired copy or a Short. Both ways a channel can keep its films read a film's long from here (J2790)."""
    try:
        vids = json.loads((root / "00_Brand/Channel-Setup/social/UPLOADS.json").read_text()).get("videos", {})
    except (OSError, ValueError, AttributeError):
        return {}
    best: dict[str, dict] = {}
    for vid, meta in vids.items():
        if not isinstance(meta, dict) or meta.get("retired") or (meta.get("kind") or "long") != "long":
            continue
        film = str(meta.get("film") or "")
        if not re.fullmatch(r"\d{3}", film):
            continue
        row = {"videoId": vid, "privacyStatus": meta.get("privacyStatus") or meta.get("privacy") or "",
               "publishAt": meta.get("publishAt") or "", "registeredAt": meta.get("registeredAt") or ""}
        cur = best.get(film)
        if not cur or (bool(row["publishAt"]), row["registeredAt"]) > (bool(cur["publishAt"]), cur["registeredAt"]):
            best[film] = row
    return best


def release_from_upload(row: dict) -> dict:
    """An UPLOADS.json long row in the shape of a receipt's release record, for a film that has no receipt."""
    state = "live" if row.get("privacyStatus") == "public" else "scheduled" if row.get("publishAt") else "uploaded"
    return {"state": state, "videoId": row["videoId"], "publishAt": row.get("publishAt") or "",
            "source": "00_Brand/Channel-Setup/social/UPLOADS.json"}


def attach_pipeline_uploads(root: Path, pipeline: dict) -> None:
    """Give each film of a one-file channel its long's YouTube read-back from that channel's own UPLOADS.json (Ben,
    25 Oct 2026 22:54: "Why is it in progress on the board"). Without it a Private + scheduled long had no YouTube
    state on the board, so a job that only waits for the film to go public kept the card in In progress."""
    best = long_uploads(root)
    for f in pipeline.get("films") or []:
        row = best.get(str(f.get("id") or ""))
        if row:
            f["upload"] = row


def read_documents(roots: dict) -> dict:
    """{slug: that channel's film document}, each read from its checkout the way the channel keeps it."""
    documents = {}
    for slug, root in roots.items():
        if one_file(slug):
            doc = json.loads((root / kept_at(slug)).read_text())
            if not isinstance(doc.get("films"), list):
                raise SystemExit(f"{root / kept_at(slug)} has no films list; nothing written")
            attach_pipeline_uploads(root, doc)
        else:
            doc = [json.loads(p.read_text()) for p in sorted(root.glob(kept_at(slug)))] if kept_at(slug) else []
            longs = long_uploads(root)
            for film in doc:
                # A receipt in the film's own folder first; else the channel's UPLOADS.json, the same long the one-file
                # shape reads, so a channel's file shape never changes what the board shows (J2790: HOS 004).
                receipt = release_record(str(film.get("film", "")), root)
                if not receipt and longs.get(str(film.get("film", ""))):
                    receipt = release_from_upload(longs[str(film.get("film", ""))])
                if receipt:
                    film["release"] = receipt
        documents[slug] = doc
    return documents


def main(argv: list[str] | None = None) -> int:
    from engine_guard import require_active
    require_active(ROOT)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for slug in channels.slugs():
        here = channels.checkout(slug) == ROOT  # the channel this checkout belongs to is read from it
        ap.add_argument(f"--{slug}", dest=slug, type=Path, required=not here, default=ROOT if here else None,
                        help=f"{channels.name(slug)}: its checkout on main" + (" (default: this one)" if here else ""))
    ap.add_argument("--db-out", type=Path, required=True, help="write the store documents here, one <slug>.json per channel")
    ap.add_argument("--chief", default="", help="acting Chief from the relay's last thread line, e.g. Cursor (into the queue's document)")
    ap.add_argument("--chief-since", default="", help="ISO time that agent became Chief")
    ap.add_argument("--chief-next", default="", help="comma list: next in line")
    ap.add_argument("--chief-note", default="", help="one short line, e.g. Grok Bot out of credit")
    a = ap.parse_args(argv)
    roots = {slug: vars(a)[slug] for slug in channels.slugs()}  # {slug: that channel's checkout}
    documents = read_documents(roots)
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    a.db_out.mkdir(parents=True, exist_ok=True)
    store = {}  # {slug: the document written as <slug>.json}
    for slug, doc in documents.items():
        if one_file(slug):
            add_since_pipeline(roots[slug], doc, kept_at(slug))
            route_pipeline_stages(doc, channels.stage_kinds(slug))
            store[slug] = {"updatedAt": now, "pipeline": doc}
        else:
            add_since_status(doc, roots[slug], kept_at(slug))
            route_stages(doc, channels.stage_kinds(slug))     # a channel that names no kinds keeps its cards as they are
            store[slug] = {"updatedAt": now, "films": doc}
    queue_slug = channels.queue_key()  # the document that also carries the studio's queue
    for slug in store:
        if slug != queue_slug:
            (a.db_out / f"{slug}.json").write_text(json.dumps(store[slug], ensure_ascii=False))
    q = ROOT / "jobs" / "queue.json"
    queue = queue_store.load(q) if q.exists() else {}
    alljobs = queue.get("jobs", [])
    learn_estimates(alljobs)
    focus = queue.get("focus", [])
    ro = run_order(alljobs, focus)
    gate = gates(alljobs)
    typ = typical_minutes(alljobs)
    live = [dict({k: j.get(k, "") for k in ("id", "title", "needs", "status", "by", "eta", "eta_min", "repo", "film", "stage", "after", "ref", "result", "urgent", "for", "kind", "model", "due", "created_at", "backlog", "awaits_ben", "approved_from", "dependency_problem", "hold", "remaining_action", "recheck_of")},
                 taskKeys=j.get("taskKeys", []),
                 line=ro["pos"].get(j["id"], {}).get("line", line_of(j)), pos=ro["pos"].get(j["id"], {}).get("pos"),
                 waitsFor=ro["pos"].get(j["id"], {}).get("waitsFor", ""), notBefore=gate.get(j["id"], ""),
                 gateOnly=bool(re.search(r"\bdate gate\b", j.get("title", ""), re.I)),
                 last=(j.get("history") or [{}])[-1],  # who touched it last, when, and their note (the board shows it)
                 claimedAt=next((h["at"] for h in reversed(j.get("history") or []) if h["what"].startswith("claimed")), ""),
                 addedAt=(j.get("history") or [{}])[0].get("at", ""),
                 workStart=work_start(j), progress=job_progress(j),
                 estMin=est_minutes(j), typMin=typ.get(kind_key(j), typ["_default"]), kindKey=kind_key(j),
                 watch=makes_video(j), routedTo=routed_who(j.get("kind") or "", j.get("model") or ""),
                 plain=_plain(j))
            for j in alljobs if j["status"] in ("open", "claimed", "blocked")]
    lanes = lanes_info(alljobs)
    hb = mini_heartbeat()
    if hb:
        lanes.setdefault("mini", {})["heartbeat"] = hb
    for slug, films in documents.items():
        for f in ([] if one_file(slug) else films):
            if isinstance(f.get("next"), str):
                f["next"] = chief_text(f["next"])
    recent = sorted(({"id": j["id"], "title": j.get("title", ""), "film": j.get("film", ""), "by": j.get("by", ""),
                      "at": next((h["at"] for h in reversed(j.get("history") or []) if str(h.get("what", "")).startswith("done")), "")}
                     for j in alljobs if j.get("status") == "done"), key=lambda r: r["at"], reverse=True)[:5]
    import chief_relay
    idle = chief_relay.idle_reason(alljobs, datetime.now(timezone.utc))
    doc = {**store[queue_slug], "jobs": live, "idleReason": idle, "lanes": lanes, "focus": focus, "runOrder": ro["lines"], "recent": recent,
           "jobStates": job_state_records(alljobs),
           "estimates": {(", ".join(EST[k][0][:2]) if k >= 0 else "other"): m for k, m in sorted(LEARNED.items())},
           "routing": routing_doc(), "typical": typ, "day": day_numbers(alljobs), "week": week_numbers(alljobs),
           "done": completed_jobs(alljobs)}
    from video_progress import progress_document_all
    doc["videoProgress"] = progress_document_all(roots, alljobs, a.db_out)
    if a.chief:
        doc["chief"] = {"name": a.chief, "since": a.chief_since, "note": a.chief_note,
                        "next": [x.strip() for x in a.chief_next.split(",") if x.strip()]}
    (a.db_out / f"{queue_slug}.json").write_text(json.dumps(doc, ensure_ascii=False))
    # board/credits (Ben, 8 Oct): the AI spend month from scripts/ai_spend.py, plus the credit checks a one-file
    # channel keeps in its PIPELINE.json (the page reads them under the key it has always had)
    sys.path.insert(0, str(ROOT / "scripts"))
    import ai_spend
    spend_rows = ai_spend.load()
    credits = ai_spend.build_doc(spend_rows)
    try:
        import plan_pace
        credits["pace"] = plan_pace.for_board(spend_rows)
    except Exception:
        credits["pace"] = {"plans": {}, "caps": [], "proposal": ""}
    credits["hosChecks"] = [c for slug, d in documents.items() if one_file(slug) for c in d.get("credits", [])]
    credits["miniWork"] = mini_work(alljobs, (credits.get("pools", {}).get("cursor", {}) or {}).get("since")
                                    or ((credits.get("cycles") or {}).get("cursor") or {}).get("start")
                                    or "2026-10-24")
    (a.db_out / "credits.json").write_text(json.dumps(credits, ensure_ascii=False))
    briefs = load_briefs()
    links = {k: v for k, v in json.loads(BRIEFS.read_text()).items() if k in ("uatFolderUrl", "extraWatch")} if BRIEFS.exists() else {}
    watch = watch_links(documents, briefs)
    briefs = ben_handoffs(chief_reviews(route_steps(queue_job_steps(briefs, alljobs), alljobs)), watch)
    asks = asks_doc(alljobs)  # jobs waiting on Ben (awaits_ben), with their Play links
    approved = approved_doc(alljobs)  # cuts Ben OK'd, on their way (approved_from), with their Play links
    (a.db_out / "briefs.json").write_text(json.dumps({"updatedAt": now, "films": briefs, "watch": watch, "asks": asks,
                                                      "approved": approved, "watchStorage": watch_storage_status(), **links},
                                                     ensure_ascii=False))
    # Per-video five-lane tracker (Ben, 24 Oct 2026). Checks are empty here; board_publish re-derives with live ticks.
    from video_tracker import build_videos
    tracker = build_videos(documents=documents, briefs=briefs, jobs=alljobs, checks={}, watch=watch, asks=asks,
                           approved=approved, alljobs=alljobs)
    (a.db_out / "tracker.json").write_text(json.dumps(tracker, ensure_ascii=False))
    per_channel = ", ".join(f"{a.db_out}/{slug}.json ({len(film_rows(slug, d))} {channels.label(slug)} films)"
                            for slug, d in documents.items())
    print(f"store documents: {a.db_out}/briefs.json ({len(briefs)} film notes, {len(watch)} watch links), {per_channel}, "
          f"{a.db_out}/credits.json ({credits['lines']} in-cycle spend/read lines across {len(credits.get('plans') or [])} plans), "
          f"{a.db_out}/tracker.json ({len(tracker.get('videos') or [])} videos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
