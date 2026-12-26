#!/usr/bin/env python3
"""Publish the Studio Kanban's data so the board updates itself (Ben, 9 Oct: "the board should just update whenever a
task is done or something progressed").

The board page (05_Analytics/kanban/board_site, hosted on Cloudflare Pages) reads one file at runtime and re-reads it every 60 s:
  board.json on the branch `board-data` of this repo (a single parentless commit, force-pushed, like mini-heartbeat).

It also carries the Channel Tracker's data (Ben, 10 Oct: the tracker as a phone web app at /tracker on the same site):
  tracker.json on the same branch is 05_Analytics/dashboard/data.json from main, with machine home-folder identities removed. The 06:40 snapshot job
  (07_Content-Ops/launchd/analytics-snapshot.sh) pushes that file to main and then kicks this script, so the tracker page
  has the new snapshot within a minute; the every-minute run below would pick it up anyway.

This script builds board.json from main with scripts/kanban_snapshot.py (the same documents Claude used to write into the
claude.ai artifact store: board/hos, board/owb, board/briefs, board/credits) and pushes it only when something changed.

Triggers (all on the Mini):
  - scripts/jobs.py runs it in the background after every queue change (add, claim, progress, done, block, release, ...)
  - launchd com.owb.board-publish every minute (Ben, 11 Oct 22:09: "let's update this board a bit more often"; was
    5 min). It picks up cloud pushes to main, HOS PIPELINE.json, the Mini heartbeat and Ben's board buttons. A run
    where nothing moved is cheap: three `git ls-remote` calls and the CDN-cached checks stamp, compared with the last
    run (quick_key); the full rebuild (fetch, worktrees, kanban_snapshot) runs only when one of them moved, or every
    FULL_EVERY_S anyway (local-only inputs such as the UAT folder's watch links).
Ben's buttons (Approve / Request changes / Undo, stored by the site's /api/checks): every run reads the store's small
change stamp from the CDN and re-reads the ticks only when it moved (and hourly regardless), so a tap is on the board
within one run, about a minute. Running every minute doesn't add Blob operations: the stamp is a CDN hit, and the
list call stays hourly plus once per real tap (at most once a minute). This script never posts anywhere; the [Ben] comments on OWB #264 / HOS #180 come from the site.
It never blocks or fails a job: the hook is fire-and-forget and every error here is logged and swallowed.

Each section keeps the time its content last changed (`changedAt`), so the page header shows the real last change,
not the last run.

  python3 scripts/board_publish.py              # build, push if changed
  python3 scripts/board_publish.py --dry-run    # build and print a summary; push nothing
  python3 scripts/board_publish.py --force      # push even if unchanged

State (never in git): ~/_desk/state/board/ (last.json, board.json, publish.log). Read-only sparse worktrees of both
repos at origin/main: ~/_desk/scratch/chief/board-wt/{owb,hos} (small; they share the main checkouts' .git).
"""
from __future__ import annotations

from board_site import read_url

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import workflow_state as workflow
import channels
import re
import pathlib
import subprocess
import sys
import time
import urllib.request
from zoneinfo import ZoneInfo

HOME = pathlib.Path.home()
# No channel is named here (J2615): the registry says which channels are plugged in and where each is checked out.
STUDIO = channels.studio_slug()   # the channel whose repo carries the studio's own code, queue and board branch;
#                                   None once the studio has a repo of its own (then every channel is beside it)
QUEUE = channels.queue_key()      # the section of board.json that carries the job queue
REPOS = {s: channels.repo_path(s, HOME) for s in channels.slugs()}
STUDIO_REPO = REPOS[STUDIO] if STUDIO else channels.studio_checkout(HOME)
STATE = pathlib.Path(os.environ.get("BOARD_STATE", str(HOME / "_desk" / "state" / "board")))
WT = pathlib.Path(os.environ.get("BOARD_WT", str(HOME / "_desk" / "scratch" / "chief" / "board-wt")))
BRANCH = os.environ.get("BOARD_BRANCH", "board-data")
SITE = read_url()
CHECKS_EVERY_S = 60 * 60  # Ben's OK/change ticks: a full re-read (one Blob list call) at least hourly, as a safety net
CHECKS_MIN_GAP_S = 60     # ...and a stamp-triggered re-read at most once a minute (the stamp can lag a write by 60 s)
CHECKS_STALE_S = 10 * 60  # J2856: flag on the board and alert once when /api/checks reads fail for 10 min
UA_HEADERS = {"User-Agent": "studio-kanban board_publish"}
LONDON = ZoneInfo("Europe/London")
CHECK_FIELDS = ("checks", "checksAt", "checksVersion", "stampUrl")
FULL_EVERY_S = 2 * 60     # a full rebuild at least this often even when no ref moved (local-only inputs, date gates)

# CHANNEL_SPARSE: what channel_check.py looks at to say what housekeeping a channel has left (the Channels section).
CHANNEL_SPARSE = ["/STATUS.md", "/00_Brand/Channel-Setup/kanban/index.html", "/studio-core/CORE_FILES.json"]
# STUDIO_SPARSE: the studio's own files, read from the repo that carries them.
STUDIO_SPARSE = ["/scripts/", "/channels/", "/jobs/", "/05_Analytics/kanban/", "/05_Analytics/ai_spend/",
                 "/05_Analytics/dashboard/data.json", "/05_Analytics/market/board.json", "/05_Analytics/scorecard/",
                 "/05_Analytics/*/studio_read.json", "/05_Analytics/*/snapshots/",  # Score tab: 48-hour reads, 28-day views
                 "/00_Brand/Channel-Setup/social/*/UPLOADS.json",  # tracker, market intel & social uploads registries
                 "/00_Brand/Channel-Setup/social/SOCIAL_ONLY.json",      # Shorts taken off YouTube on purpose:
                 "/00_Brand/Channel-Setup/social/*/SOCIAL_ONLY.json"]    # ben_alerts raises no alarm for them
# A channel that keeps one status file per film also has its upload results beside them (actual schedules,
# excluding dry runs).
FILM_STATUS_SPARSE = ["/02_Video-Projects/*/11_Upload-Package/PACKAGE_UPLOAD_RESULT*.json",
                      "/02_Video-Projects/*/10_Shorts/*/11_Upload-Package/PACKAGE_UPLOAD_RESULT*.json"]
UPLOADS_SPARSE = "/00_Brand/Channel-Setup/social/UPLOADS.json"  # watch links and each long's YouTube read-back


def sparse(slug: str) -> list[str]:
    """What this run's read-only copy of a channel's main branch holds: its settings, its film state (where its
    studio/channel.json `pipeline` says that is kept), its uploads register and what channel_check.py reads; plus
    the studio's own files for the channel whose repo carries them."""
    # The studio's own repo (no channel) has no film state of its own: only a channel has a pipeline setting.
    kept = channels.pipeline(slug) if slug else {}
    films = ["/" + kept["path"]] if kept.get("path") else []
    if kept.get("kind") == "film_status":
        films += FILM_STATUS_SPARSE
    return [*(STUDIO_SPARSE if slug == STUDIO else []), "/studio/", *films, UPLOADS_SPARSE, *CHANNEL_SPARSE]


def wt(slug: str | None = None) -> pathlib.Path:
    """This run's copy of a channel's main branch (the studio's own repo when no channel is given)."""
    local = channels.get(slug).get("local") if slug else None
    if local:
        return wt() / local
    return WT / (slug or channels.studio_key())


# One section per channel (sorted, so the order in board.json does not depend on the registry's), then the studio's.
def sections() -> tuple:
    return (*sorted(channels.slugs()), "briefs", "credits", "tracker")


SECTIONS = sections()
NAMES = {"chief": "Grok", "cursor": "Cursor", "codex": "Codex", "claude": "Claude", "gemini": "Gemini"}
CHIEF_STATE = pathlib.Path(os.environ.get("CHIEF_STATE", str(HOME / "_desk" / "state" / "chief")))
# The board's Models row (Ben, 24 Oct 2026 23:40): a traffic light per worker plus voice and picture services.
MODEL_ROWS = (("claude", "Claude"), ("codex", "Codex"), ("cursor", "Cursor"), ("gemini", "Gemini"),
              ("elevenlabs", "ElevenLabs"), ("vertex", "Vertex/Flow"))
MODEL_STALE_MIN = 60    # the relay re-checks its chain every 10-20 min; older than this reads amber (unknown)


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(t: dt.datetime) -> str:
    return t.isoformat().replace("+00:00", "Z")


def log(msg: str) -> None:
    try:
        STATE.mkdir(parents=True, exist_ok=True)
        with open(STATE / "publish.log", "a") as f:
            f.write(f"{iso(now())} {msg}\n")
    except OSError:
        pass


HOMEBREW_BIN = pathlib.Path("/opt/homebrew/bin")


def git_env(base: dict | None = None, brew: pathlib.Path = HOMEBREW_BIN) -> dict:
    """The caller's environment with Homebrew's bin on PATH (when it exists), so the repos' git-lfs post-checkout hook
    finds git-lfs instead of logging a warning on every board refresh (J5293). Hooks and git config stay untouched."""
    env = dict(os.environ if base is None else base)
    parts = [p for p in env.get("PATH", "").split(os.pathsep) if p]
    if brew.is_dir() and str(brew) not in parts:
        env["PATH"] = os.pathsep.join([*parts, str(brew)])
    return env


def git(repo: pathlib.Path, *args: str, inp: str | None = None, timeout: int = 120) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], input=inp, capture_output=True, text=True,
                          timeout=timeout, check=True, env=git_env()).stdout.strip()


def digest(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def _read_json(path: pathlib.Path):
    try:
        if path.name == "queue.json":
            import queue_store
            return queue_store.load(path)
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def _when(s) -> dt.datetime | None:
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def slot_files(state: pathlib.Path, name: str) -> list:
    """(slot, path) for each parallel slot's own file, lowest slot first. Kept copies such as active-before-j3905.json
    and active-01.json are not slots."""
    found = ((re.fullmatch(name + r"-(0|[1-9][0-9]*)\.json", p.name, re.A), p) for p in state.glob(f"{name}-*.json"))
    return sorted((int(m[1]), p) for m, p in found if m)


def live_review(at: dt.datetime, state: pathlib.Path, agent: str) -> dict | None:
    """This Chief's running review in any parallel slot (J4698), by the same checks as chief_relay.active_review:
    an active file counts only with its own slot's live chief-review lease. active.json is read only when slot 0 has no
    file of its own, as from before slots existed. The relay runs Chief reviews in one slot at a time."""
    import chief_relay as relay
    for slot, path in slot_files(state, "active"):
        record = _read_json(path)
        job = record.get("job") if isinstance(record, dict) else None
        if (job and record.get("slot") == slot and relay._review_live(record, agent, job, at)
                and relay._slot_runs(slot, agent, job, at, state)):
            return record
    record = _read_json(state / "active.json")
    job = record.get("job") if isinstance(record, dict) else None
    if (not job or (state / "active-0.json").exists() or record.get("slot", 0) != 0
            or not relay._review_live(record, agent, job, at)):
        return None
    if (any((state / f).exists() for f in ("execution-0.json", "execution.json"))
            and not relay._slot_runs(0, agent, job, at, state)):
        return None
    try:
        os.kill(int(record.get("pid", 0)), 0)
        return record if int(record.get("pid", 0)) > 0 else None
    except (ValueError, TypeError, ProcessLookupError, PermissionError):
        return None


def chief_work(at: dt.datetime, state: pathlib.Path, agent: str, jobs: list) -> dict:
    active = live_review(at, state, agent)
    inbox = _read_json(state / "inbox.json") or {}
    # A relay started before the visibility upgrade cannot write active.json yet.
    # Observe its actual CLI prompt until that run exits; never infer work from a heartbeat.
    if not active and agent in ("codex", "gemini") and inbox.get("agent") == agent:
        try:
            processes = subprocess.check_output(["ps", "-axo", "pid=,etime=,command="], text=True, timeout=5)
            for line in processes.splitlines():
                fields = line.strip().split(None, 2)
                if len(fields) != 3 or not any(cli in fields[2] for cli in ("codex exec ", "/agy ")):
                    continue
                match = re.search(r"CHIEF REVIEW PRIORITY: before taking an ordinary job, review (J[0-9]+):", fields[2])
                if not match or not any(j.get("id") == match[1] for j in inbox.get("jobs", [])):
                    continue
                elapsed = fields[1].split("-")
                seconds = sum(int(n) * 60**i for i, n in enumerate(reversed(elapsed[-1].split(":"))))
                seconds += int(elapsed[0]) * 86400 if len(elapsed) == 2 else 0
                if seconds > 26 * 60:
                    continue
                title = next(j.get("title", "") for j in inbox["jobs"] if j.get("id") == match[1])
                started = at - dt.timedelta(seconds=seconds)
                active = {"job": match[1], "title": title, "agent": agent, "pid": int(fields[0]),
                          "startedAt": iso(started), "expiresAt": iso(started + dt.timedelta(minutes=26)),
                          "kind": "chief-review"}
                break
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    queued = {j.get("id"): j for j in jobs}
    pending = [j for j in inbox.get("jobs", []) if j.get("id") != (active or {}).get("job")
               and queued.get(j.get("id"), {}).get("status") in ("blocked", "open")]
    return {"active": active, "next": pending, "checkedAt": iso(at)}


def models_status(at: dt.datetime, jobs: list | None = None, state: pathlib.Path | None = None,
                  flags_file: pathlib.Path | None = None) -> dict:
    """Traffic lights for the board's Models row from what the relay already records on the Mini (read-only):
    ~/_desk/state/chief/{chain.json, current.json, down/*.json, heartbeat/*, runs.jsonl}, scripts/credit_flags.json and
    live jobs blocked on a provider's credit. green = available, red = out of usage/credit or not running (the relay
    routes round it), amber = no recent reading."""
    state = state or CHIEF_STATE
    flags_file = flags_file or (wt() / "scripts" / "credit_flags.json")
    chain = _read_json(state / "chain.json") or {}
    rows = {r.get("agent"): r for r in chain.get("rows") or [] if isinstance(r, dict)}
    checked = _when(chain.get("at"))
    fresh = bool(checked and (at - checked) <= dt.timedelta(minutes=MODEL_STALE_MIN))
    flags = {}
    for k, v in ((_read_json(flags_file) or {}).get("flags") or {}).items():
        until = _when((v or {}).get("out_until"))
        if until and until > at:
            flags[k] = {"why": (v or {}).get("reason") or "out of credit", "until": iso(until)}
    runs = {}
    try:
        lines = (state / "runs.jsonl").read_text().splitlines()[-400:]
    except OSError:
        lines = []
    for line in lines:
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("worker"):
            runs[r["worker"]] = r  # newest per worker wins
    out = []
    for key, label in MODEL_ROWS:
        row = {"id": key, "name": label, "status": "amber", "why": "no recent reading", "until": "", "lastSeen": ""}
        seen = None
        try:
            seen = _when((state / "heartbeat" / key).read_text().strip())
        except OSError:
            pass
        row["lastSeen"] = iso(seen) if seen else ""
        down = _read_json(state / "down" / f"{key}.json") or {}
        down_until = _when(down.get("until"))
        last = runs.get(key) or {}
        last_at = _when(last.get("at"))
        if key in flags:
            row.update(status="red", why=flags[key]["why"], until=flags[key]["until"])
        elif down and (down_until is None or down_until > at):
            row.update(status="red", why=down.get("reason") or "marked down", until=iso(down_until) if down_until else "")
        elif key in rows and not rows[key].get("up"):
            row.update(status="red" if fresh else "amber", why=str(rows[key].get("why") or "down"))
        elif key in rows and rows[key].get("up") and fresh:
            row.update(status="green", why=str(rows[key].get("why") or "ready"))
        elif last.get("out_of_usage") and last_at and at - last_at < dt.timedelta(hours=12):
            row.update(status="red", why=f"last run out of usage ({last.get('job', '')})")
        elif key in rows and rows[key].get("up"):
            row.update(status="amber", why=str(rows[key].get("why") or "ready"))
        elif last_at and at - last_at < dt.timedelta(hours=24) and last.get("exit") == 0:
            row.update(status="green", why=f"ran {last.get('job', '')} on {last.get('model') or key}")
        elif seen and at - seen < dt.timedelta(hours=6):
            row.update(status="green", why="active in the last 6 h")
        if key in ("elevenlabs", "vertex"):
            pat = "eleven" if key == "elevenlabs" else ("vertex", "flow", "veo", "omni")
            hit = next((v for k, v in flags.items() if any(t in k.lower() for t in ((pat,) if isinstance(pat, str) else pat))), None)
            blocked = next((j for j in jobs or [] if j.get("status") == "blocked" and key == "elevenlabs" and
                            "elevenlabs" in ((j.get("result") or "") + " " + ((j.get("last") or {}).get("what") or "")).lower()
                            and any(w in ((j.get("result") or "") + ((j.get("last") or {}).get("what") or "")).lower()
                                    for w in ("characters left", "credit", "quota", "reset"))), None)
            if hit:
                row.update(status="red", why=hit["why"], until=hit["until"])
            elif blocked:
                txt = (blocked.get("last") or {}).get("what") or blocked.get("result") or ""
                row.update(status="red", why=f"{blocked.get('id')}: {txt.replace('blocked: ', '')[:120]}")
            else:
                row.update(status="amber", why="not tracked yet")
        out.append(row)
    cur = _read_json(state / "current.json") or {}
    agent = cur.get("agent") or ""
    chief = {"agent": agent, "name": NAMES.get(agent, agent.capitalize() if agent else ""), "acting": bool(agent and agent != "chief"),
             "since": cur.get("since") or ""}
    return {"checkedAt": iso(checked) if checked else "", "fresh": fresh, "chief": chief, "models": out,
            "chiefWork": chief_work(at, state, agent, jobs or []),
            "runner": _read_json(state / "runner.json") or {},
            "chiefChain": [{"agent": r.get("agent"), "name": NAMES.get(r.get("agent"), r.get("agent")),
                            "up": bool(r.get("up")), "why": str(r.get("why") or "")[:120],
                            "until": (flags.get(r.get("agent")) or {}).get("until", "")}
                           for r in chain.get("rows") or [] if isinstance(r, dict)]}


def stable(section: str, doc: dict) -> dict:
    """The part of a section whose change counts as 'the board changed' (run times and the Mini's 10-min heartbeat don't)."""
    d = {k: v for k, v in doc.items() if k != "updatedAt"}
    if section == QUEUE and isinstance(d.get("lanes"), dict):
        d["lanes"] = {k: ({kk: vv for kk, vv in v.items() if kk != "heartbeat"} if isinstance(v, dict) else v)
                      for k, v in d["lanes"].items()}
    return d


# Lock files git leaves in a board worktree's private gitdir when it is killed mid-command (J5290: a timed-out
# `sparse-checkout set` left index.lock + info/sparse-checkout.lock and every run failed with exit 128 for ~3 hours).
WORKTREE_LOCKS = ("index.lock", "info/sparse-checkout.lock", "HEAD.lock")
STALE_LOCK_SEC = 60     # before a refresh, a lock younger than this is left alone (publish.lock already serialises us)


def private_gitdir(repo: pathlib.Path, path: pathlib.Path) -> pathlib.Path | None:
    """The worktree's own gitdir (from `<path>/.git`: `gitdir: ...`), only if it sits directly inside
    `<repo>/.git/worktrees/`. Anything else (the main repo's .git, another layout, a missing file) gives None."""
    try:
        line = (path / ".git").read_text().strip()
    except OSError:
        return None
    if not line.startswith("gitdir:"):
        return None
    gitdir = pathlib.Path(line[len("gitdir:"):].strip())
    if not gitdir.is_absolute():
        gitdir = path / gitdir
    try:
        gitdir = gitdir.resolve()
        worktrees = (repo / ".git" / "worktrees").resolve()
    except OSError:
        return None
    if gitdir.parent != worktrees or not gitdir.is_dir():
        return None
    return gitdir


def live_git(*needles: pathlib.Path) -> list[str]:
    """Running git commands that name this worktree or its gitdir (`ps`); on any ps failure, assume one is live."""
    try:
        out = subprocess.run(["ps", "-axww", "-o", "pid=,command="], capture_output=True, text=True,
                             timeout=10, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return ["ps unavailable"]
    keys = [str(n) for n in needles if n]
    hits = []
    for row in out.splitlines():
        pid, _, cmd = row.strip().partition(" ")
        if pid == str(os.getpid()) or "git" not in cmd:
            continue
        if any(k in cmd for k in keys):
            hits.append(row.strip())
    return hits


def clear_stale_locks(repo: pathlib.Path, path: pathlib.Path, min_age: float = STALE_LOCK_SEC,
                      live=live_git) -> list[pathlib.Path]:
    """Remove orphaned git locks in this board worktree's private gitdir only (never the main repo's .git or another
    worktree's). Called while holding publish.lock, so no other board run can own them; a lock is still kept if it is
    younger than min_age or a live git process names the worktree. Every removal is logged to publish.log."""
    gitdir = private_gitdir(repo, path)
    if gitdir is None:
        return []
    locks = [gitdir / name for name in WORKTREE_LOCKS if (gitdir / name).is_file()]
    if not locks:
        return []
    t = time.time()
    old = [f for f in locks if t - f.stat().st_mtime >= min_age]
    if not old:
        return []
    busy = live(path, path.resolve(), gitdir)
    if busy:
        log(f"stale lock kept, git still running for {path}: {busy[0][:200]}")
        return []
    removed = []
    for f in old:
        try:
            f.unlink()
        except OSError as e:
            log(f"stale lock not removed {f}: {e!r}")
            continue
        removed.append(f)
        log(f"removed stale lock {f}")
    return removed


def sparse_current(repo: pathlib.Path, path: pathlib.Path, sparse: list[str]) -> bool:
    """True when the worktree's info/sparse-checkout already lists exactly these patterns, in order."""
    gitdir = private_gitdir(repo, path)
    if gitdir is None:
        return False
    try:
        have = [ln.strip() for ln in (gitdir / "info" / "sparse-checkout").read_text().splitlines() if ln.strip()]
    except OSError:
        return False
    return have == list(sparse)


def worktree(repo: pathlib.Path, path: pathlib.Path, sparse: list[str]) -> None:
    """A sparse, detached worktree of origin/main, refreshed each run. Read-only use; never committed from."""
    git(repo, "fetch", "-q", "origin", "main")
    try:
        if not (path / ".git").exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            git(repo, "worktree", "prune")
            git(repo, "worktree", "add", "-q", "--detach", "--no-checkout", str(path), "origin/main")
            fresh = True
        else:
            clear_stale_locks(repo, path)
            fresh = False
        # Only when new or the pattern list changed, so a new pattern still reaches old worktrees at once.
        if fresh or not sparse_current(repo, path, sparse):
            git(path, "sparse-checkout", "set", "--no-cone", *sparse)
        git(path, "checkout", "-q", "-f", "--detach", "origin/main")
    except subprocess.TimeoutExpired:
        clear_stale_locks(repo, path, min_age=0)  # the killed git cannot finish; next run starts clean
        raise


def chief_args() -> list[str]:
    try:
        c = json.loads((HOME / "_desk" / "state" / "chief" / "current.json").read_text())
    except (OSError, ValueError):
        return []
    who = c.get("agent") or ""
    return ["--chief", NAMES.get(who, who), "--chief-since", c.get("since", "")] if who else []


def snapshot_command(out: pathlib.Path) -> list[str]:
    """kanban_snapshot.py from the studio's copy, told where every other channel's copy is (`--<slug> <path>`)."""
    others = [arg for s in channels.slugs() if s != STUDIO for arg in (f"--{s}", str(wt(s)))]
    return [sys.executable, str(wt() / "scripts" / "kanban_snapshot.py"), *others, "--db-out", str(out), *chief_args()]


def films_summary(docs: dict) -> str:
    """'12 HOS films, 34 OWB films': each channel's section holds its films under `pipeline` or at the top."""
    def films(doc: dict) -> list:
        return doc["pipeline"]["films"] if "pipeline" in doc else doc["films"]
    return ", ".join(f"{len(films(docs[s]))} {channels.label(s)} films" for s in sorted(channels.slugs()))


def build(out: pathlib.Path, checks: dict | None = None) -> dict:
    for slug in channels.slugs():
        if not channels.get(slug).get("local"):
            worktree(REPOS[slug], wt(slug), sparse(slug))
    if not STUDIO:                    # the studio's own repo: its files only, no channel's
        worktree(STUDIO_REPO, wt(), STUDIO_SPARSE)
    out.mkdir(parents=True, exist_ok=True)
    # Pass this run's live check read to the snapshot before it may start phone copies.
    check_file = out / "watch_checks.json"
    check_file.write_text(json.dumps({"at": time.time(), "checks": checks}) if checks is not None else "{}")
    subprocess.run(snapshot_command(out), capture_output=True, text=True, timeout=300, check=True,
                   env={**os.environ, "WATCH_CHECKS_FILE": str(check_file)})
    docs = {s: json.loads((out / f"{s}.json").read_text()) for s in SECTIONS if (out / f"{s}.json").exists()}
    if "tracker" not in docs:
        docs["tracker"] = {"updatedAt": "", "lanes": [], "videos": []}
    return docs


def refresh_tracker(docs: dict, checks: dict) -> dict:
    """Re-derive the five-lane tracker with Ben's live ticks (snapshot wrote it with checks={})."""
    sys.path.insert(0, str(wt() / "scripts"))
    try:
        from video_tracker import build_from_docs
        docs["tracker"] = build_from_docs(docs, checks=checks or {})
    except Exception as e:  # noqa: BLE001 — a tracker failure must never block the board push
        log(f"tracker not rebuilt: {e}")
        docs.setdefault("tracker", {"updatedAt": "", "lanes": [], "videos": [], "error": str(e)[:200]})
    return docs


TRACKER_SRC = "05_Analytics/dashboard/data.json"


def tracker_text() -> str | None:
    """The tracker's data.json from the origin/main worktree, unchanged, or the last good copy if main's is missing or
    broken (so a bad commit never blanks the page). None only before the first good read."""
    keep = STATE / "tracker.json"
    try:
        text = (wt() / TRACKER_SRC).read_text()
        if isinstance(json.loads(text).get("channels"), list):
            keep.write_text(text)
            return text
        log("tracker data.json has no channels list; kept the last good copy")
    except (OSError, ValueError, AttributeError) as e:
        log(f"tracker data.json not read ({e}); kept the last good copy")
    try:
        return keep.read_text()
    except OSError:
        return None


def stamp_version(url: str) -> str | None:
    """The checks store's change stamp (board/checks/stamp.json or /api/checks?stamp=1). None when it can't be read;
    the caller then keeps the hourly re-read (or starts the J2856 10-minute failure guard)."""
    try:
        req = urllib.request.Request(url, headers=UA_HEADERS)
        with urllib.request.urlopen(req, timeout=10) as r:
            v = json.loads(r.read().decode()).get("version")
        return v if isinstance(v, str) else None
    except Exception as e:  # noqa: BLE001
        log(f"checks stamp not read: {e}")
        return None


def _age(last: str, at: dt.datetime) -> float:
    try:
        return (at - dt.datetime.fromisoformat(last.replace("Z", "+00:00"))).total_seconds()
    except ValueError:
        return float("inf")


def checks_due(prev: dict, at: dt.datetime, force: bool, stamp=stamp_version) -> bool:
    """Should this run re-read Ben's ticks from /api/checks (the one Blob list call)? Every run (scheduled every minute
    and after each queue change) looks at the cheap change stamp, so a button tap reaches board.json on the next run:
      - --force, the first run, or an hour since the last re-read: yes (the safety net)
      - the stamp's URL not known yet (key absent: a state file from before the stamp): yes, once, to learn it
      - the site gave no stamp URL (an older site deploy): only hourly, so the list calls stay as they were
      - the stamp's version moved since the last re-read (a tap, an undo, or the Chief marking one handled): yes,
        but at most once a minute
    """
    last = prev.get("checksAt") or ""
    if force or not last or _age(last, at) >= CHECKS_EVERY_S:
        return True
    if "stampUrl" not in prev:
        return True
    url = prev.get("stampUrl") or ""
    if not url or _age(last, at) < CHECKS_MIN_GAP_S:
        return False
    v = stamp(url)
    if v is None or v == prev.get("checksVersion"):
        return False
    log(f"checks: the board's buttons changed (stamp {v[-24:]}), re-reading")
    return True


def _read_checks_api(at: dt.datetime) -> tuple[dict, str | None, str] | None:
    try:
        req = urllib.request.Request(f"{SITE}/api/checks?t={int(at.timestamp())}", headers=UA_HEADERS)
        with urllib.request.urlopen(req, timeout=15) as r:
            body = json.loads(r.read().decode())
        checks = body.get("checks") if isinstance(body, dict) else None
        if isinstance(checks, dict):
            v, u = body.get("version"), body.get("stampUrl")
            return checks, (v if isinstance(v, str) else None), (u if isinstance(u, str) else "")
    except Exception as e:  # noqa: BLE001 - the site being down must never stop the data
        log(f"checks not read: {e}")
    return None


def fetch_checks(prev: dict, at: dt.datetime, force: bool, stamp=stamp_version, due: bool | None = None) -> tuple[dict, str, dict]:
    """(checks, checksAt, {checksVersion, stampUrl}). Keeps the previous copy when nothing changed or the site is down.
    `due` is checks_due's answer when the caller already asked (so the stamp is read once per run)."""
    keep = (prev.get("checks") or {}, prev.get("checksAt") or "",
            {k: prev[k] for k in ("checksVersion", "stampUrl") if k in prev})
    if not (checks_due(prev, at, force, stamp) if due is None else due):
        return keep
    got = _read_checks_api(at)
    if got is None:
        return keep
    checks, v, u = got
    return checks, iso(at), {"checksVersion": v, "stampUrl": u}


def london_hm(ts: str) -> str:
    parsed = _when(ts)
    return parsed.astimezone(LONDON).strftime("%H:%M") if parsed else ""


def checks_status_doc(health: dict, checks_at: str = "") -> dict:
    """Health block published on board.json (constant when healthy so quiet runs never force a push)."""
    if not health.get("checksStale"):
        return {"ok": True, "stale": False}
    last_ok = health.get("checksOkAt") or checks_at or ""
    failed_since = health.get("checksFailedSince") or ""
    hm = london_hm(last_ok or failed_since)
    msg = f"ticks not read since {hm}" if hm else "ticks not read"
    return {"ok": False, "stale": True, "lastReadAt": last_ok, "failedSince": failed_since,
            "sinceHm": hm, "message": msg}


def poll_checks(prev: dict, at: dt.datetime, force: bool, stamp=stamp_version) -> tuple[dict, str, dict, dict, bool]:
    """Every-minute /api/checks poll with J2856 10-minute failure tracking.
    Returns (checks, checksAt, meta, health, changed)."""
    prev_failed = prev.get("checksFailedSince") or ""
    prev_attempt = prev.get("checksAttemptAt") or ""
    prev_ok = prev.get("checksOkAt") or prev.get("checksAt") or ""
    prev_stale = bool(prev.get("checksStale"))
    alerted_for = prev.get("checksAlertedFor") or ""
    stamp_url = prev.get("stampUrl") or ""
    host_changed = stamp_url.endswith("/api/checks?stamp=1") and not stamp_url.startswith(SITE + "/")
    retry_due = bool(prev_failed) and (force or _age(prev_attempt, at) >= CHECKS_MIN_GAP_S)
    stamp_called = False
    stamp_ok = False

    def tracked_stamp(url: str) -> str | None:
        nonlocal stamp_called, stamp_ok
        stamp_called = True
        v = stamp(url)
        stamp_ok = v is not None
        return v

    if force or retry_due or host_changed:
        due = True
    elif prev_failed:
        due = False
    else:
        due = checks_due(prev, at, False, tracked_stamp)
        if not due and stamp_called and not stamp_ok:
            due = True

    keep_checks = prev.get("checks") or {}
    keep_at = prev.get("checksAt") or ""
    keep_meta = {k: prev[k] for k in ("checksVersion", "stampUrl") if k in prev}

    if not due:
        if stamp_called and stamp_ok:
            health = {"checksOkAt": iso(at), "checksFailedSince": "", "checksAttemptAt": "",
                      "checksStale": False, "checksAlertedFor": ""}
        else:
            stale = bool(prev_failed and _age(prev_failed, at) >= CHECKS_STALE_S)
            health = {"checksOkAt": prev_ok, "checksFailedSince": prev_failed, "checksAttemptAt": prev_attempt,
                      "checksStale": stale, "checksAlertedFor": alerted_for}
        changed = bool(health["checksStale"]) != prev_stale or (
            bool(health["checksStale"]) and alerted_for != health["checksFailedSince"]
        )
        return keep_checks, keep_at, keep_meta, health, changed

    got = _read_checks_api(at)
    if got is not None:
        checks, v, u = got
        now_iso = iso(at)
        meta = {"checksVersion": v, "stampUrl": u}
        health = {"checksOkAt": now_iso, "checksFailedSince": "", "checksAttemptAt": "",
                  "checksStale": False, "checksAlertedFor": ""}
        changed = checks != keep_checks or prev_stale or meta != keep_meta
        return checks, now_iso, meta, health, changed

    failed_since = prev_failed or iso(at)
    stale = _age(failed_since, at) >= CHECKS_STALE_S
    health = {"checksOkAt": prev_ok, "checksFailedSince": failed_since, "checksAttemptAt": iso(at),
              "checksStale": stale, "checksAlertedFor": alerted_for}
    changed = stale != prev_stale or (stale and alerted_for != failed_since)
    return keep_checks, keep_at, keep_meta, health, changed


def alert_checks_stale(status_doc: dict) -> bool:
    """Post one [Chief] alert to the studio thread when /api/checks has failed for >=10 min. Never starts with [Ben]."""
    msg = status_doc.get("message") or "ticks not read"
    failed = status_doc.get("failedSince") or "unknown"
    text = (f"[Chief] board-publish: {msg} (/api/checks reads from {SITE} have failed for 10+ minutes, "
            f"since {failed}; Ben's ticks stay saved in the store until reads recover).\n")
    assert not text.lstrip().startswith("[Ben]")
    alert_file = STATE / "checks_alert.md"
    try:
        STATE.mkdir(parents=True, exist_ok=True)
        alert_file.write_text(text)
        script = pathlib.Path(__file__).resolve().parent / "studio_thread.py"
        r = subprocess.run([sys.executable, str(script), "post", "-f", str(alert_file)],
                           capture_output=True, text=True, timeout=60)
        if r.returncode == 0:
            log(f"alerted studio thread: {msg}")
            return True
        log(f"checks alert not posted: {(r.stderr or r.stdout).strip()[:160]}")
    except Exception as e:  # noqa: BLE001
        log(f"checks alert failed: {e}")
    return False


def assemble(docs: dict, prev: dict, checks: dict, at: dt.datetime) -> tuple[dict, dict]:
    """board.json, plus each section's content hash. A section's updatedAt moves only when its content changed."""
    hashes, changed = {}, dict(prev.get("changedAt") or {})
    for s in SECTIONS:
        hashes[s] = digest(stable(s, docs[s]))
        if hashes[s] != (prev.get("hashes") or {}).get(s) or s not in changed:
            changed[s] = iso(at)
        docs[s]["updatedAt"] = changed[s]
    board = {"schema": 1, "dataChangedAt": max(changed.values()), "changedAt": changed, **docs, "checks": checks}
    return board, hashes


# The repo is git-connected to the Vercel project orbit-content-ops (root 07_Content-Ops), so every push to any branch
# would create a deployment there and eat the account's 100-a-day limit. A vercel.json in this branch's commit, at the
# repo root and at that project root, turns deployments off for it.
NO_DEPLOY = json.dumps({"git": {"deploymentEnabled": False}}) + "\n"


def board_diff(old, new, path=()):
    """Small, deterministic edits; list edits preserve matching job/video identities."""
    import difflib
    if old == new:
        return []
    if isinstance(old, dict) and isinstance(new, dict):
        ops = [["delete", list(path + (k,))] for k in sorted(old.keys() - new.keys())]
        for k, value in new.items():
            ops.extend(board_diff(old[k], value, path + (k,)) if k in old else [["set", list(path + (k,)), value]])
        return ops
    if isinstance(old, list) and isinstance(new, list):
        def identity(v):
            if isinstance(v, dict):
                for key in ("id", "key"):
                    if key in v:
                        return (key, str(v[key]))
            return json.dumps(v, sort_keys=True, separators=(",", ":"))
        ops, offset = [], 0
        for tag, a, b, c, d in difflib.SequenceMatcher(None, list(map(identity, old)), list(map(identity, new)), autojunk=False).get_opcodes():
            if tag == "equal":
                for i, j in zip(range(a, b), range(c, d)):
                    ops.extend(board_diff(old[i], new[j], path + (j,)))
            else:
                ops.append(["splice", list(path), a + offset, b - a, new[c:d]])
                offset += (d - c) - (b - a)
        return ops
    return [["set", list(path), new]]


def compact_edits(ops):
    """Share repeated list-field updates (hundreds of per-film asOf stamps in live snapshots)."""
    compact = []
    pending = None
    def flush():
        nonlocal pending
        if pending:
            prefix, suffix, value, indices = pending
            if len(indices) > 1:
                compact.append(["setMany", prefix, indices, suffix, value])
            else:
                compact.append(["set", prefix + [indices[0]] + suffix, value])
            pending = None
    for op in ops:
        if op[0] == "set" and any(isinstance(k, int) for k in op[1]):
            path, value = op[1:]
            at = next(i for i, k in enumerate(path) if isinstance(k, int))
            prefix, index, suffix = path[:at], path[at], path[at + 1:]
            if pending and pending[:3] == [prefix, suffix, value]:
                pending[3].append(index)
            else:
                flush()
                pending = [prefix, suffix, value, [index]]
        else:
            flush()
            compact.append(op)
    flush()
    return compact


def unpack_updates(history):
    """Publisher-side decoding; the request function still only passes bytes through."""
    if (history or {}).get("schema") == 2:
        import base64
        import gzip
        return json.loads(gzip.decompress(base64.b64decode(history["payload"])))
    return history or {}


def pack_updates(payload):
    import base64
    import gzip
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
    return {"schema": 2, "encoding": "gzip-base64",
            "payload": base64.b64encode(gzip.compress(body, mtime=0)).decode()}


def updates_payload(board, previous, history, tracker):
    """Keep recent edits within 14 KB on the wire, including during frequent publishes."""
    revision = digest(board)
    tracker_hash = hashlib.sha256((tracker or "").encode()).hexdigest()
    decoded = unpack_updates(history)
    # Old encoded edits can contain home paths. Drop that chain rather than change
    # its contents under existing revision hashes; clients can fetch a fresh snapshot.
    edits = list(decoded.get("edits") or []) if public_strings(decoded) == decoded else []
    if previous is not None and digest(previous) != revision:
        previous_bytes = json.dumps(previous, ensure_ascii=False, separators=(",", ":")) + "\n"
        edits.append({"from": digest(previous), "to": revision,
                      "fromEtag": hashlib.sha256(previous_bytes.encode()).hexdigest(),
                      "ops": compact_edits(board_diff(previous, board))})
    snapshot = json.dumps(board, ensure_ascii=False, separators=(",", ":")) + "\n"
    result = {"schema": 1, "revision": revision, "publishedAt": board.get("publishedAt", ""), "snapshotEtag": hashlib.sha256(snapshot.encode()).hexdigest(), "tracker": tracker_hash, "edits": edits[-120:]}
    packed = pack_updates(result)
    while result["edits"] and len(json.dumps(packed, separators=(",", ":")).encode()) > 14000:
        result["edits"].pop(0)
        packed = pack_updates(result)
    return packed


def tree_listing(board_blob: str, nd_blob: str, sub_tree: str, tracker_blob: str | None, updates_blob: str | None = None) -> str:
    """git mktree input for the board-data commit (entries sorted by name, as git wants)."""
    rows = [f"040000 tree {sub_tree}\t07_Content-Ops", f"100644 blob {board_blob}\tboard.json"]
    if tracker_blob:
        rows.append(f"100644 blob {tracker_blob}\ttracker.json")
    if updates_blob:
        rows.append(f"100644 blob {updates_blob}\tupdates.json")
    rows.append(f"100644 blob {nd_blob}\tvercel.json")
    return "\n".join(rows) + "\n"


def push(board: dict, at: dt.datetime, tracker: str | None = None, updates: dict | None = None) -> str:
    body = json.dumps(board, ensure_ascii=False, separators=(",", ":")) + "\n"
    repo = STUDIO_REPO
    blob = git(repo, "hash-object", "-w", "--stdin", inp=body)
    nd = git(repo, "hash-object", "-w", "--stdin", inp=NO_DEPLOY)
    sub = git(repo, "mktree", inp=f"100644 blob {nd}\tvercel.json\n")
    tb = git(repo, "hash-object", "-w", "--stdin", inp=tracker) if tracker else None
    ub = git(repo, "hash-object", "-w", "--stdin", inp=json.dumps(updates, ensure_ascii=False, separators=(",", ":"))) if updates else None
    tree = git(repo, "mktree", inp=tree_listing(blob, nd, sub, tb, ub))
    commit = git(repo, "commit-tree", tree, "-m", f"board data {iso(at)}")
    git(repo, "push", "-q", "-f", "origin", f"{commit}:refs/heads/{BRANCH}")
    return commit


def ls_remote(repo: pathlib.Path, *refs: str) -> str:
    return git(repo, "ls-remote", "origin", *refs, timeout=30)


MACBOOK_SLOT_REFS = ("macbook-heartbeat", "macbook-heartbeat-2")  # one per MacBook slot (two jobs at once, 5 Nov 2026)


def merge_macbook(slots: list) -> dict | None:
    """One MacBook heartbeat for the readers that know one: slot 1's (or the newest), plus `slots` (every slot's own
    report, fresh or not) and `jobs` (what each working slot is on)."""
    have = [s for s in slots if isinstance(s, dict)]
    if not have:
        return None
    first = next((s for s in have if s.get("slot", 1) == 1), None) or max(have, key=lambda s: str(s.get("at") or ""))
    out = dict(first)
    out["slots"] = have
    out["jobs"] = [str(s["job"]) for s in have if s.get("job")]
    if any(s.get("state") == "working" for s in have):
        out["state"] = "working"
        out["job"] = first.get("job") or out["jobs"][0]
    return out


def heartbeats(repo: pathlib.Path | None = None) -> tuple:
    """(Mini heartbeat, MacBook heartbeat) from their branches, or None each when unreadable (machines card). The
    MacBook one merges every slot's branch (merge_macbook)."""
    repo = repo or STUDIO_REPO
    out = {}
    for branch in ("mini-heartbeat", *MACBOOK_SLOT_REFS):
        try:
            git(repo, "fetch", "-q", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}", timeout=30)
            out[branch] = json.loads(git(repo, "show", f"origin/{branch}:heartbeat.json", timeout=15))
        except Exception:  # noqa: BLE001
            out[branch] = None
    return out["mini-heartbeat"], merge_macbook([out[b] for b in MACBOOK_SLOT_REFS])


def quick_key(remote=ls_remote) -> str | None:
    """A cheap fingerprint of everything a rebuild reads that can move between runs: main and mini-heartbeat of
    orbit-with-ben, main of history-of-science (one ls-remote each, no fetch) and the Mini's acting-Chief file.
    None if a remote can't be read; the caller then does the full rebuild."""
    try:
        parts = [remote(STUDIO_REPO, "refs/heads/main", "refs/heads/mini-heartbeat",
                        *(f"refs/heads/{b}" for b in MACBOOK_SLOT_REFS)),
                 *(remote(REPOS[s], "refs/heads/main") for s in channels.slugs() if s != STUDIO and not channels.get(s).get("local"))]
    except Exception as e:  # noqa: BLE001
        log(f"quick check failed, full rebuild: {e!r}"[:300])
        return None
    try:
        parts.append((HOME / "_desk" / "state" / "chief" / "current.json").read_text())
    except OSError:
        parts.append("")
    for name in ("active.json", "inbox.json", "execution.json", "runner.json", "capabilities.json"):
        try:
            parts.append((CHIEF_STATE / name).read_text())
        except OSError:
            parts.append("")
    for name in ("active", "execution"):  # every parallel slot's own file, not just slot 0's alias
        for _, path in slot_files(CHIEF_STATE, name):
            try:
                parts.append([path.name, path.read_text()])
            except OSError:
                parts.append([path.name, ""])
    # Process liveness and lease expiry can change without a queue commit.
    parts.append(chief_work(now(), CHIEF_STATE, (_read_json(CHIEF_STATE / "current.json") or {}).get("agent", ""), [])["active"])
    import chief_relay as relay
    parts.append(relay.current_execution(now()))  # launch, exit and expiry invalidate the quick cache
    parts.append({a: r for a,r in relay.worker_capabilities().items()
                  if workflow.timestamp(r.get("expiresAt")) and workflow.timestamp(r["expiresAt"]) > now()})
    try:
        import ben_alerts
        ap = ben_alerts.state_path()
        parts.append(ap.read_text() if ap.exists() else "")
        parts.append(ben_alerts.has_due_work(now()))
    except Exception:  # noqa: BLE001
        parts.append("")
    return digest(parts)


def skip_quick(prev: dict, key: str | None, at: dt.datetime, checks_wanted: bool) -> bool:
    """True when this run can stop before the rebuild: no ref moved since the last full build, that build is under
    FULL_EVERY_S old, and Ben's ticks don't need a re-read."""
    return bool(key) and key == prev.get("key") and _age(prev.get("built") or "", at) < FULL_EVERY_S and not checks_wanted


def dispatch_snapshot(board: dict, at: dt.datetime, queue_path: pathlib.Path | None = None) -> dict:
    """The same pure selector used by the relay; publish a projection of the exact queue revision."""
    import chief_relay as relay
    import routing
    path = queue_path or wt() / "jobs" / "queue.json"
    data = _read_json(path) or {"jobs": (board.get(QUEUE) or {}).get("jobs") or []}
    rows = (board.get("models") or {}).get("chiefChain") or []
    up = {r.get("agent") for r in rows if r.get("up") and r.get("agent") in routing.MINI_WORKERS}
    # Cursor is a specialist, not in the Chief chain.
    model_rows = (board.get("models") or {}).get("models") or []
    up.update(m.get("id") for m in model_rows if m.get("status") == "green" and m.get("id") in routing.MINI_WORKERS)
    chief = ((board.get("models") or {}).get("chief") or {}).get("agent") or ""
    pending = [j for j in data.get("jobs", []) if workflow.is_review(j)]
    due = relay.due_chief_reviews(pending, chief, at)
    active = ((board.get("models") or {}).get("chiefWork") or {}).get("active")
    chooser = lambda j, workers: routing.preferred_worker(j, workers) or next(iter(sorted(workers)), "")
    data = {**data, "tracker": board.get("tracker") or {}}
    return workflow.snapshot(data, at, chief, up, chooser, active, {j["id"] for j in due}, execution=relay.current_execution(at),
                             include_chief=any(r.get("agent") == chief and r.get("up") for r in rows), capabilities=relay.worker_capabilities(),
                             delegate=lambda j: relay.stale_dispatch_delegate(at, j, data, up))


def run_once(a) -> int:
    at = now()
    prev_path = STATE / "last.json"
    try:
        prev = json.loads(prev_path.read_text())
    except (OSError, ValueError):
        prev = {}
    key = None if a.force else quick_key()
    checks, checks_at, checks_meta, health, checks_changed = poll_checks(prev, at, a.force)
    if not a.force and not a.dry_run and skip_quick(prev, key, at, checks_changed):
        if any(prev.get(k) != v for k, v in health.items()):
            prev_path.write_text(json.dumps({**prev, **checks_meta, **health}, indent=1))
        if not a.quiet:
            print("unchanged (quick check)")
        return 0
    docs = build(STATE / "out", checks if not health.get("checksStale") and health.get("checksOkAt") and _age(health["checksOkAt"], at) <= 600 else None)
    docs = refresh_tracker(docs, checks)
    board, hashes = assemble(docs, prev, checks, at)
    board["checksStatus"] = checks_status_doc(health, checks_at)
    try:  # Models row + acting Chief (Ben, 24 Oct 23:40); never blocks the board push
        board["models"] = models_status(at, (docs.get(QUEUE) or {}).get("jobs") or [])
    except Exception as e:  # noqa: BLE001
        log(f"models not read: {e}")
    board["workflow"] = dispatch_snapshot(board, at)
    add_channels(board)
    try:  # Machines: what each one is on and its jobs in 24 h (Ben, 4 Nov 2026); never blocks the board push
        import machines
        queue = _read_json(wt() / "jobs" / "queue.json") or {"jobs": []}
        import chief_relay as relay
        ex = relay.current_execution(at)
        board["machines"] = machines.section(queue, *heartbeats(), at, [ex] if isinstance(ex, dict) else ex)
    except Exception as e:  # noqa: BLE001
        log(f"machines not built: {e}")
    try:  # Queue forecast: who each job waits for, its place in line, when it starts (Ben, 5 Nov 2026)
        import queue_eta
        queue = _read_json(wt() / "jobs" / "queue.json") or {"jobs": []}
        board["queueForecast"] = queue_eta.section(queue, *heartbeats(), at)
    except Exception as e:  # noqa: BLE001
        log(f"queue forecast not built: {e}")
    try:  # Last 24 hours on the home page (Ben, 4 Nov 2026); never blocks the board push
        import progress24
        board["progress24h"] = progress24.section(STATE / "progress_history.json", board, at)
    except Exception as e:  # noqa: BLE001
        log(f"progress24h not built: {e}")
    add_plan(board, at)
    add_monthly_scorecard(board, at)
    add_field_order(board)
    add_market(board)
    add_scorecard(board)
    add_alerts(board, at, dry_run=a.dry_run)
    return finish(a, at, prev, prev_path, key, docs, board, hashes, checks, checks_at, {**checks_meta, **health})


def add_alerts(board: dict, at: dt.datetime, dry_run: bool = False) -> None:
    """Urgent alerts to Ben (same-day pull/unschedule/replace within 24 h or awaits_ben watch within 12 h; J3292)."""
    try:
        import ben_alerts
        queue = _read_json(wt() / "jobs" / "queue.json") or {}
        jobs = queue.get("jobs") or []
        videos = ((board.get("tracker") or {}).get("videos")) or []
        checks = board.get("checks") or {}
        roots = {s: wt(s) for s in channels.slugs()}
        uploads = ben_alerts.load_channel_uploads(roots, studio_root=wt())
        res = ben_alerts.evaluate(
            at=at, jobs=jobs, checks=checks, videos=videos, uploads=uploads, deliver=not dry_run,
        )
        board["alerts"] = res["board"]
    except Exception as e:  # noqa: BLE001
        log(f"ben alerts not built: {e}")


def add_field_order(board: dict) -> None:
    """Field Order History's analytics card; missing data stays explicitly pending."""
    try:
        source = wt() / "channels/ww2/05_Analytics/board.json"
        board["fieldOrder"] = json.loads(source.read_text()) if source.is_file() else {
            "name": "Field Order History", "through": None, "deadline": "no date set",
            "targets": [], "films": [], "note": "Analytics will start after channel creation and the read-only sign-in."}
    except (OSError, ValueError):
        board["fieldOrder"] = {"name": "Field Order History", "targets": [], "films": [],
                               "note": "Analytics could not be read; progress is unknown."}


def add_market(board: dict) -> None:
    """Market intelligence tab data (`05_Analytics/market/board.json`); missing data stays explicitly pending."""
    fallback = {
        "schemaVersion": 1, "updatedAt": "", "watchlistTotal": 0, "farmFilteredCount": 0,
        "niches": {}, "patterns": {"count": 0, "title_openers": [], "thumbnail_traits": []},
        "breakouts": [],
    }
    try:
        source = wt() / "05_Analytics/market/board.json"
        board["market"] = json.loads(source.read_text()) if source.is_file() else {
            **fallback, "note": "Market tracker has not published a snapshot yet.",
        }
    except (OSError, ValueError):
        board["market"] = {**fallback, "note": "Market intelligence could not be read."}


def add_scorecard(board: dict) -> None:
    """Score tab (Ben, 30 Nov 2026): each video and idea's search, competition and busy score beside its 48-hour result."""
    try:
        import scorecard
        airs = {}
        for v in (board.get("tracker") or {}).get("videos") or []:
            if v.get("type") == "long" and v.get("key") and v["key"] not in airs:
                airs[v["key"]] = v.get("air") or ""
        board["scorecard"] = scorecard.build(wt(), airs=airs)
    except Exception as e:  # noqa: BLE001  the board never waits on the score
        log(f"scorecard not built: {e}")
        board["scorecard"] = {"schemaVersion": 1, "items": [], "note": "The score could not be read."}


def add_plan(board: dict, at: dt.datetime) -> None:
    """board.plan from studio/plan.json, plus each step's jobs, its video and the channel read.

    The page reads only this block. updatedAt stays put when nothing behind the plan changed,
    so a quiet publish stays quiet. Never blocks the board push.
    """
    try:
        import plan_board
        path = wt() / "studio" / "plan.json"
        if not path.is_file():
            return
        plans = json.loads(path.read_text())
        queue = _read_json(wt() / "jobs" / "queue.json") or {}
        videos = ((board.get("tracker") or {}).get("videos")) or []
        analytics = None
        text = tracker_text()
        if text:
            try:
                analytics = json.loads(text)
            except ValueError:
                analytics = None
        try:
            previous = json.loads((STATE / "board.json").read_text()).get("plan") or {}
        except (OSError, ValueError):
            previous = {}
        if not isinstance(previous, dict):
            previous = {}
        board["plan"] = plan_board.section(
            plans, queue.get("jobs") or [], videos, analytics, iso(at), previous, now=at)
    except Exception as e:  # noqa: BLE001
        log(f"plan not built: {e}")


def add_monthly_scorecard(board: dict, at: dt.datetime) -> None:
    """Read-only monthly portfolio scorecard from the fresh main worktree."""
    try:
        import channel_scorecard
        board["monthlyScorecard"] = channel_scorecard.section(wt(), at, (board.get("tracker") or {}).get("videos", []))
    except Exception as exc:  # a bad source never prevents the rest of the board
        board["monthlyScorecard"] = {"channels": [], "note": "U: monthly scorecard sources could not be read"}
        log(f"scorecard not built: {exc}")


def add_channels(board: dict) -> None:
    """board.channels (every channel plugged in) and board.channelRoom. Never blocks the board push."""
    try:  # The channels plugged in (channels/*/channel.json): names, labels and filters on the board come from here
        board["channels"] = [{k: c.get(k) for k in ("slug", "label", "name", "short", "home")}
                             for c in channels.all_channels()]
    except Exception as e:  # noqa: BLE001
        log(f"channels not read: {e}")
    try:  # The Channels section (Ben, 10 Nov 2026): each one's handle, repo, whether the studio can drive it, what
        # is left to do. The names above stay if this fails, so the filters never lose a channel.
        import channel_cards
        # Read each channel from this run's own fresh copy of its main branch (WT/<slug>), never from the working
        # checkout: that one can be on a job's branch or behind, and then a channel reads as "not checked".
        fresh = {s: wt(s) for s in channels.slugs() if (wt(s) / "studio" / "channel.json").is_file()}
        board["channels"] = channel_cards.cards(fresh)
        board["channelRoom"] = channel_cards.room()
    except Exception as e:  # noqa: BLE001
        log(f"channel cards not read: {e}")


def public_strings(value):
    """Remove machine home-folder identities from every published string, including keys."""
    if isinstance(value, str):
        return re.sub(r"/Users/[^/\s\\\"'<>]+", "~", value)
    if isinstance(value, dict):
        return {public_strings(k): public_strings(v) for k, v in value.items()}
    if isinstance(value, list):
        return [public_strings(v) for v in value]
    return value


def finish(a, at, prev, prev_path, key, docs, board, hashes, checks, checks_at, checks_meta) -> int:
    """The end of a run: write the state copy, then push if anything changed."""
    board = public_strings(board)
    tracker = tracker_text()
    if tracker:
        tracker = json.dumps(public_strings(json.loads(tracker)), ensure_ascii=False)
    whole = digest(board)  # includes the heartbeat, so the page's "Mini last seen" stays current
    if tracker:  # a new tracker snapshot is a change too (board.json alone stays as it was)
        whole = digest([whole, hashlib.sha256(tracker.encode()).hexdigest()])
    board["publishedAt"] = iso(at)  # the page's small "Updated HH:MM"; after the digest, so it never forces a push
    try:
        previous = json.loads((STATE / "board.json").read_text())
        history = json.loads((STATE / "updates.json").read_text())
    except (OSError, ValueError):
        previous, history = None, None
    updates = public_strings(updates_payload(board, public_strings(previous), public_strings(history), tracker))
    (STATE / "updates.json").write_text(json.dumps(updates, ensure_ascii=False, separators=(",", ":")))
    (STATE / "board.json").write_text(json.dumps(board, ensure_ascii=False, indent=1))
    summary = (f"{films_summary(docs)}, "
               f"{len(docs[QUEUE].get('jobs') or [])} live jobs, {len(checks)} checks; last change {board['dataChangedAt']}"
               f"; tracker {'generated ' + str(json.loads(tracker).get('generatedAt')) if tracker else 'missing'}")
    if a.dry_run:
        print(f"dry run: {summary}; would {'push' if whole != prev.get('whole') or a.force else 'skip (unchanged)'}")
        return 0
    if checks_meta.get("checksStale") and checks_meta.get("checksAlertedFor") != checks_meta.get("checksFailedSince"):
        if alert_checks_stale(board.get("checksStatus") or {}):
            checks_meta = {**checks_meta, "checksAlertedFor": checks_meta.get("checksFailedSince") or ""}
    built = {"key": key, "built": iso(at)} if key else {"built": iso(at)}
    if whole == prev.get("whole") and not a.force:
        seen = {"checks": checks, "checksAt": checks_at, **checks_meta}
        # remember the re-read and this build's fingerprint; nothing to push
        prev_path.write_text(json.dumps({**prev, **seen, **built}, indent=1))
        if not a.quiet:
            print("unchanged")
        return 0
    commit = push(board, at, tracker, updates)
    prev_path.write_text(json.dumps({"hashes": hashes, "changedAt": board["changedAt"], "whole": whole,
                                     "checks": checks, "checksAt": checks_at, **checks_meta, "pushed": iso(at),
                                     "commit": commit, **built}, indent=1))
    log(f"pushed {commit[:8]} to {BRANCH}: {summary}")
    if not a.quiet:
        print(f"pushed {commit[:8]} to {BRANCH}: {summary}")
    return 0


BOARD_CHECK_EVERY_S = 5 * 60
APPROVED_DELIVER_EVERY_S = 5 * 60


def kick_board_check(at: dt.datetime | None = None) -> bool:
    """Start scripts/board_check.py (from the origin/main worktree) in the background, at most every 5 min: are all
    the jobs waiting on Ben on the published board with a working Play link, and is the site up? Its result is
    ~/_desk/state/board/board_check.json. Fire-and-forget, like everything here."""
    at = at or now()
    script = wt() / "scripts" / "board_check.py"
    result = STATE / "board_check.json"
    try:
        if result.exists() and at.timestamp() - result.stat().st_mtime < BOARD_CHECK_EVERY_S:
            return False
        if not script.exists():
            return False
        subprocess.Popen([sys.executable, str(script), "--quiet"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True, cwd=str(wt()))
        return True
    except OSError as e:
        log(f"board check not started: {e}")
        return False


def kick_approved_deliver(at: dt.datetime | None = None) -> bool:
    """Enqueue/unblock Studio upload (or Buffer social) for Passed films whose listing package is complete.

    Ben, 7 Nov 2026: after UAT OK the cut sits in Passed; once title/thumbnail/description/tags are set, create or
    unblock the upload job (Private + publishAt). Rate-limited like board_check. Never uploads from this process —
    only queue mutations via approved_deliver.py --apply --git. Idempotent; skips swaps and banned reuse ids.
    """
    at = at or now()
    script = wt() / "scripts" / "approved_deliver.py"
    stamp = STATE / "approved_deliver.json"
    try:
        if stamp.exists() and at.timestamp() - stamp.stat().st_mtime < APPROVED_DELIVER_EVERY_S:
            return False
        if not script.exists():
            return False
        stamp.write_text(json.dumps({"kickedAt": iso(at)}, indent=1))
        subprocess.Popen([sys.executable, str(script), "--apply", "--git", "--agent", "relay"],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=True, cwd=str(wt()))
        return True
    except OSError as e:
        log(f"approved_deliver not started: {e}")
        return False


def main(argv: list[str] | None = None) -> int:
    from engine_guard import require_active
    require_active()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    STATE.mkdir(parents=True, exist_ok=True)
    with open(STATE / "publish.lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            (STATE / "again").touch()  # the running publish goes round once more, so this change isn't lost
            return 0
        for _ in range(3):
            (STATE / "again").unlink(missing_ok=True)
            try:
                run_once(a)
            except Exception as e:  # noqa: BLE001 - never fail the caller (jobs.py, launchd)
                log(f"failed: {e!r} {getattr(e, 'stderr', '') or ''}".strip()[:600])
                if not a.quiet:
                    print(f"board_publish: {e}", file=sys.stderr)
                return 0
            if not (STATE / "again").exists():
                break
    if not a.dry_run:
        kick_board_check()
        kick_approved_deliver()
    return 0


if __name__ == "__main__":
    sys.exit(main())
