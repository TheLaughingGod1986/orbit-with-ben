#!/usr/bin/env python3
"""Get the Mac mini working again when its disk is full or its checkouts can't pull (Ben, 14 Oct 2026: "we had it
working perfectly the other day. It just seems to have ground to a halt").

What stopped it (13-14 Oct): the Data volume had about 110 MB free, so every `git pull`, worktree and claim failed;
and local files in the shared checkouts (OWB qa_compilation_v04 records, HOS standalone-Shorts edits and VO concat
files) blocked the pull even when there was space. Every relay wake then stopped at step 1, so no job finished for a
day, the 06:40 analytics snapshot didn't run, and the relay itself (run from the shared checkout) never got its fixes.

Safe by design. It only:
  1. clears caches that rebuild themselves (Homebrew, npm, pip, uv) and prunes stale git worktree records;
     deletes Gemini's own session records once nothing in them has changed for 7 days (Ben, 3 Dec 2026: "Yes, add
     it"): the saved conversation, and the transcript and copies of viewed files Gemini keeps in .system_generated.
     What Gemini made or was given (scratch/, uploads, generated pictures) stays, and so does every session that a
     tracked file in a channel checkout names (reviews cite them as evidence);
     and removes finished git worktrees under ~/_desk (J6987, 24 Dec 2026) only when the worktree's job is done,
     its tree is clean, its branch is merged or pushed, nothing in it is open or git-ignored apart from known
     caches, and nothing in it has changed for 48 hours (otherwise lists it; never uses --force);
  2. removes temporary worktrees under /tmp or /private/tmp that are clean and hold nothing that isn't pushed;
  3. unblocks each shared checkout's pull: untracked files that main also has move to ~/_desk/rescue/<date>/<repo>/
     (same paths, kept); edits to tracked files go into a named `git stash` (kept, not dropped); local commits that
     aren't on origin are pushed to a `rescue/mini-<date>-<repo>` branch first, and the checkout is reset to
     origin/main only after that push succeeded;
  4. lists the biggest folders, so render scratch can be moved to the NAS by the usual rule (AGENTS.md "Render
     scratch" and "NAS archive": rsync, sha256 on both sides, delete locally only on a full match). It never moves
     or deletes film media or render scratch itself (Gemini's .system_generated copies above are the only media it
     deletes) and never touches the NAS.

  python3 scripts/mini_repair.py                 # dry run: what it would do
  python3 scripts/mini_repair.py --caches-only   # dry run of weekly clean (caches, sessions, ~/_desk worktrees)
  python3 scripts/mini_repair.py --apply         # do it
  # with the checkout itself stuck, fetch it without git:
  curl -fsSL https://raw.githubusercontent.com/TheLaughingGod1986/orbit-with-ben/main/scripts/mini_repair.py | python3 - --apply

scripts/chief_relay.py runs the same steps by itself (at most every 30 min) when the disk is low or its pull fails.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import channels  # noqa: E402
import queue_store  # noqa: E402

HOME = pathlib.Path.home()
# Every channel's shared checkout, in channel order (the registry decides which; a third channel is covered too).
REPOS = tuple(channels.repo_path(s, HOME) for s in channels.slugs())
TMP_ROOTS = ("/tmp/", "/private/tmp/")
DESK_WORKTREE_KEEP_HOURS = 48
JOB_ID = re.compile(r"(?<![A-Za-z0-9])J(\d{4,})(?!\d)", re.I)
# Only rebuildable tool caches and OS Finder metadata may be discarded with a finished ~/_desk worktree.
# Logs, screenshots, crops, media, .env files, databases, and nested repos are never known caches.
KNOWN_CACHE_DIRS = frozenset({
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    ".next",
    ".wrangler",
    ".turbo",
    ".vite",
})
KNOWN_CACHE_FILES = frozenset({".DS_Store"})
KNOWN_CACHE_SUFFIXES = (".pyc", ".pyo")
MEDIA_SUFFIXES = frozenset({
    ".mp4", ".mov", ".m4v", ".webm",
    ".wav", ".mp3", ".m4a", ".aac", ".aif", ".aiff", ".flac",
})


def free_mb(path: pathlib.Path = HOME) -> int:
    return shutil.disk_usage(str(path)).free // (1024 * 1024)


MINIWORK = pathlib.Path(os.environ.get("MINIWORK", "/Volumes/MiniWork"))


def miniwork_warning(path: pathlib.Path | None = None, floor_mb: int = 20 * 1024) -> str:
    """One report line when the Mini's working SSD is mounted and under 20 GB free (J7879: it reached 1.7 GB)."""
    path = MINIWORK if path is None else path
    try:
        if not path.is_dir():
            return ""
        free = free_mb(path)
    except OSError:
        return ""
    return (f"MiniWork under {floor_mb // 1024} GB free ({free:,} MB at {path}): remove finished worktrees and "
            f"move finished build scratch to the NAS (AGENTS.md 'Keep the Mini's disk free')") if free < floor_mb else ""


def run(cmd: list, cwd=None, timeout: int = 600) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError) as e:
        return subprocess.CompletedProcess(cmd, 127, "", str(e))


def git(repo: pathlib.Path, *args: str, timeout: int = 300, no_locks: bool = False) -> subprocess.CompletedProcess:
    cmd = ["git", *(["--no-optional-locks"] if no_locks else []), "-C", str(repo), *args]
    return run(cmd, timeout=timeout)


# ---- 1. caches ----

def cache_steps() -> list:
    """(name, command) for caches that rebuild themselves; only tools that are installed."""
    steps = []
    if shutil.which("brew"):
        steps.append(("Homebrew cache", ["brew", "cleanup", "-s", "--prune=all"]))
    if shutil.which("npm"):
        steps.append(("npm cache", ["npm", "cache", "clean", "--force"]))
    steps.append(("pip cache", [sys.executable, "-m", "pip", "cache", "purge"]))
    if shutil.which("uv"):
        steps.append(("uv cache", ["uv", "cache", "clean"]))
    return steps


# ---- 1b. Gemini's old session records ----

SESSION_KEEP_DAYS = 7
SESSION_ID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
SESSION_DB = re.compile(rf"({SESSION_ID.pattern})\.db(-wal|-shm)?")


def _real_dir(p: pathlib.Path) -> bool:
    return p.is_dir() and not p.is_symlink()


def _newest(paths) -> float:
    """The latest change anywhere in these files and folders, links not followed. An unreadable one counts as now."""
    newest = 0.0
    try:
        for p in paths:
            st = os.lstat(p)
            newest = max(newest, st.st_mtime)
            if stat.S_ISDIR(st.st_mode):
                newest = max(newest, _newest([e.path for e in os.scandir(p)]))
    except OSError:
        return time.time()
    return newest


def _mb(paths) -> float:
    total = 0
    for p in paths:
        files = [p] if not p.is_dir() else [pathlib.Path(d, f) for d, _, fs in os.walk(p) for f in fs]
        for f in files:
            try:
                total += os.lstat(f).st_size
            except OSError:
                pass
    return total / 1024 ** 2


def sessions(base: pathlib.Path) -> dict:
    """{session id: (what may be deleted, everything that counts towards its age)}."""
    out = {}
    conv, brain = base / "conversations", base / "brain"
    if _real_dir(conv):
        for p in conv.iterdir():
            m = SESSION_DB.fullmatch(p.name)
            if m and p.is_file() and not p.is_symlink():
                drop, seen = out.setdefault(m.group(1), ([], []))
                drop.append(p)
                seen.append(p)
    if _real_dir(brain):
        for p in brain.iterdir():
            if SESSION_ID.fullmatch(p.name) and _real_dir(p):
                drop, seen = out.setdefault(p.name, ([], []))
                seen.append(p)
                if _real_dir(p / ".system_generated"):
                    drop.append(p / ".system_generated")
    return {k: v for k, v in out.items() if v[0]}


def cited_sessions(repos) -> set | None:
    """Every session-like id in the checkouts' tracked files, or None when one can't be read (then nothing goes)."""
    found = set()
    for repo in repos:
        if not (repo / ".git").exists():
            continue
        r = git(repo, "grep", "-ohIE", SESSION_ID.pattern)
        if r.returncode not in (0, 1):  # 1 = no match
            return None
        found.update(r.stdout.split())
    return found


def prune_sessions(apply: bool, base: pathlib.Path | None = None, repos=None) -> list:
    base = base or HOME / ".gemini" / "antigravity-cli"
    if base.is_symlink():
        return ["Gemini sessions: folder is a link: left alone"]
    cutoff = time.time() - SESSION_KEEP_DAYS * 86400
    old = {k: v for k, v in sessions(base).items() if _newest(v[1]) < cutoff}
    if not old:
        return []
    cited = cited_sessions(REPOS if repos is None else repos)
    if cited is None:
        return ["Gemini sessions: couldn't read which ones the records cite: left alone"]
    kept = sorted(set(old) & cited)
    gone, mb, failed = 0, 0.0, 0
    for sid in sorted(set(old) - cited):
        drop, seen = old[sid]
        if _newest(seen) >= cutoff:  # picked up again since the scan
            continue
        size = _mb(drop)
        if apply:
            try:
                for p in drop:
                    shutil.rmtree(p) if p.is_dir() else p.unlink()
            except OSError:
                failed += 1
                continue
        gone, mb = gone + 1, mb + size
    return [f"Gemini sessions older than {SESSION_KEEP_DAYS} days: {'deleted' if apply else 'would delete'} {gone} "
            f"({mb:,.0f} MB), kept {len(kept)} that the records cite" + (f", {failed} failed" if failed else "")]


# ---- 2. temporary and ~/_desk worktrees ----

def worktrees(repo: pathlib.Path) -> list:
    """[{path, head, branch, locked}] from `git worktree list --porcelain`, the main checkout excluded."""
    r = git(repo, "worktree", "list", "--porcelain", no_locks=True)
    if r.returncode != 0:
        return []
    out, cur = [], {}
    for line in r.stdout.splitlines() + [""]:
        if not line.strip():
            if cur:
                out.append(cur)
            cur = {}
            continue
        k, _, v = line.partition(" ")
        cur[k] = v or True
    main = str(repo.resolve())
    return [{"path": w["worktree"], "head": w.get("HEAD", ""), "branch": w.get("branch", ""),
             "locked": bool(w.get("locked"))}
            for w in out if w.get("worktree") and str(pathlib.Path(w["worktree"]).resolve()) != main]


def removable(repo: pathlib.Path, wt: dict) -> tuple:
    """(ok, why): a temp worktree can go if it is clean and its HEAD is on some remote branch (nothing unpushed)."""
    path = wt["path"]
    if not any(path.startswith(r) for r in TMP_ROOTS):
        return False, "not under /tmp"
    if not pathlib.Path(path).exists():
        return True, "folder already gone (stale record)"
    st = git(pathlib.Path(path), "status", "--porcelain")
    if st.returncode != 0:
        return False, "git status failed (broken checkout: left for a person)"
    if st.stdout.strip():
        return False, "has uncommitted changes"
    if wt["head"]:
        on_remote = git(repo, "branch", "-r", "--contains", wt["head"])
        if on_remote.returncode != 0 or not on_remote.stdout.strip():
            return False, "has commits that aren't on origin"
    return True, "clean, everything pushed"


def _desk_relative(raw: pathlib.Path, desk: pathlib.Path) -> tuple[pathlib.Path | None, str | None]:
    """Return (relative path under desk, None) if `raw` sits inside `desk` without traversing a symlink,
    (None, reason) if `desk` or a component inside it is a symlink, or (None, None) if outside `desk`."""
    if desk.is_symlink():
        return None, "~/_desk is a symlink: left alone"
    desk_real = desk.resolve()
    base = None
    if raw.is_relative_to(desk_real):
        base, rel = desk_real, raw.relative_to(desk_real)
    elif raw.is_relative_to(desk):
        base, rel = desk, raw.relative_to(desk)
    else:
        return None, None
    if not rel.parts:
        return None, None
    cur = base
    for part in rel.parts:
        cur = cur / part
        if cur.is_symlink():
            return None, "worktree path is a symlink"
    return rel, None


def _worktree_gitdir(repo: pathlib.Path, wt_path: pathlib.Path) -> pathlib.Path | None:
    """Private gitdir inside `<repo>/.git/worktrees/`, or None if `.git` is missing, linked, or points elsewhere."""
    dotgit = wt_path / ".git"
    if dotgit.is_symlink() or not dotgit.is_file():
        return None
    try:
        text = dotgit.read_text().strip()
    except OSError:
        return None
    if not text.startswith("gitdir:"):
        return None
    raw_target = pathlib.Path(text.split(":", 1)[1].strip())
    target = raw_target.resolve() if raw_target.is_absolute() else (wt_path / raw_target).resolve()
    expected_parent = (repo / ".git" / "worktrees").resolve()
    if not target.is_dir() or target.parent != expected_parent:
        return None
    return target


def _default_queue_path(repos) -> pathlib.Path | None:
    for r in repos:
        p = pathlib.Path(r) / "jobs" / "queue.json"
        if p.is_file():
            return p
    if tuple(repos) == REPOS:
        p = channels.ROOT / "jobs" / "queue.json"
        if p.is_file():
            return p
    return None


def load_job_statuses(queue_path: pathlib.Path | None) -> dict[str, str] | None:
    """{JOB_ID: status} across active and archived queue records, or None on any error (fail closed)."""
    if queue_path is None or not queue_path.is_file():
        return None
    try:
        data = queue_store.load(queue_path)
        return {str(j["id"]).upper(): str(j.get("status") or "")
                for j in data.get("jobs", []) if isinstance(j, dict) and j.get("id")}
    except (OSError, ValueError, KeyError, TypeError):
        return None


def job_ids_for_worktree(rel: pathlib.Path, branch: str) -> list[str]:
    """Distinct `JNNNN` ids named in the worktree's path under ~/_desk or its checked-out branch."""
    branch_short = branch.removeprefix("refs/heads/") if isinstance(branch, str) else ""
    found = set()
    for text in (rel.as_posix(), branch_short):
        if text:
            for m in JOB_ID.finditer(text):
                found.add(f"J{m.group(1)}")
    return sorted(found)


def is_known_cache(rel_posix: str) -> bool:
    """True only for rebuildable tool caches and `.DS_Store`; never media, logs, evidence, secrets, or nested repos."""
    if not rel_posix or rel_posix.endswith("/"):
        return False
    parts = pathlib.PurePosixPath(rel_posix).parts
    if not parts:
        return False
    name = parts[-1]
    if pathlib.PurePosixPath(name).suffix.lower() in MEDIA_SUFFIXES:
        return False
    if any(p in KNOWN_CACHE_DIRS for p in parts[:-1]):
        return True
    if name in KNOWN_CACHE_FILES or name.lower().endswith(KNOWN_CACHE_SUFFIXES):
        return True
    return False


def open_in(path: pathlib.Path) -> tuple[bool | None, str]:
    """(False, '') when nothing holds an open file or cwd inside `path`; (True, who) if open; (None, why) if unknown."""
    target = path.resolve()
    if shutil.which("lsof"):
        r = run(["lsof", "-w", "-F", "pcn", "+D", str(target)], timeout=60)
        if r.returncode not in (0, 1):
            return None, f"lsof failed (exit {r.returncode})"
        pid = cmd = ""
        for line in r.stdout.splitlines():
            if line.startswith("p") and not pid:
                pid = line[1:]
            elif line.startswith("c") and not cmd:
                cmd = line[1:]
        if pid:
            who = f"{cmd} pid {pid}".strip() if cmd else f"pid {pid}"
            return True, who
        if r.stderr.strip():
            return None, "lsof error: " + r.stderr.strip().splitlines()[0][:120]
        return False, ""
    if pathlib.Path("/proc").is_dir():
        target_s = str(target)
        prefix = target_s + os.sep
        try:
            entries = list(os.scandir("/proc"))
        except OSError as e:
            return None, f"cannot scan /proc ({e})"
        for ent in entries:
            if not ent.name.isdigit():
                continue
            pid = ent.name
            candidates = [pathlib.Path(ent.path) / "cwd"]
            fd_dir = pathlib.Path(ent.path) / "fd"
            try:
                candidates.extend(pathlib.Path(f.path) for f in os.scandir(fd_dir))
            except (PermissionError, FileNotFoundError, ProcessLookupError, NotADirectoryError):
                pass
            except OSError as e:
                return None, f"cannot inspect /proc/{pid}/fd ({e})"
            for link in candidates:
                try:
                    dest = os.readlink(link)
                except OSError:
                    continue
                if dest == target_s or dest.startswith(prefix):
                    return True, f"pid {pid}"
        return False, ""
    return None, "lsof unavailable"


def desk_removable(repo: pathlib.Path, wt: dict, jobs: dict[str, str] | None, *,
                   desk: pathlib.Path | None = None, now: float | None = None,
                   keep_hours: float = DESK_WORKTREE_KEEP_HOURS) -> tuple[bool, str]:
    """(ok, why): a worktree under ~/_desk goes only when its job is done, its tree is clean, its branch is merged
    or pushed, nothing in it is open or git-ignored apart from known caches, and it is older than 48 h."""
    desk = desk or (HOME / "_desk")
    raw = pathlib.Path(wt["path"])
    rel, link_err = _desk_relative(raw, desk)
    if link_err:
        return False, link_err
    if rel is None:
        return False, "not under ~/_desk"
    if not raw.exists():
        return False, "folder missing (stale record)"
    if not raw.is_dir():
        return False, "not a directory"
    if wt.get("locked"):
        return False, "worktree is locked"
    if wt.get("branch") == "refs/heads/main":
        return False, "checked out on main"
    gitdir = _worktree_gitdir(repo, raw)
    if gitdir is None:
        return False, "invalid worktree gitdir"
    ids = job_ids_for_worktree(rel, wt.get("branch", ""))
    if not ids:
        return False, "no job id in path or branch"
    if len(ids) > 1:
        return False, f"ambiguous job ids: {', '.join(ids)}"
    jid = ids[0]
    if jobs is None:
        return False, "cannot read job queue"
    status = jobs.get(jid)
    if status is None:
        return False, f"job {jid} not found in queue"
    if status != "done":
        return False, f"job {jid} is {status}, not done"
    ts_now = time.time() if now is None else now
    cutoff = ts_now - keep_hours * 3600
    newest = _newest([raw, gitdir])
    if newest >= cutoff:
        age_h = max(0.0, (ts_now - newest) / 3600)
        return False, f"newer than {int(keep_hours)} h (touched {age_h:.1f} h ago)"
    st = git(raw, "status", "--porcelain", "--untracked-files=all", no_locks=True)
    if st.returncode != 0:
        return False, "git status failed (broken checkout: left for a person)"
    if st.stdout.strip():
        return False, "has uncommitted changes"
    head_r = git(raw, "rev-parse", "--verify", "HEAD", no_locks=True)
    if head_r.returncode != 0 or not head_r.stdout.strip():
        return False, "no HEAD commit"
    head = head_r.stdout.strip()
    on_remote = git(repo, "branch", "-r", "--contains", head, no_locks=True)
    if on_remote.returncode != 0:
        return False, "cannot check remote branches"
    pushed = bool(on_remote.stdout.strip())
    merged = False
    if not pushed:
        for ref in ("main", "origin/main"):
            if git(repo, "rev-parse", "--verify", "--quiet", ref, no_locks=True).returncode == 0:
                if git(repo, "merge-base", "--is-ancestor", head, ref, no_locks=True).returncode == 0:
                    merged = True
                    break
    if not pushed and not merged:
        return False, "branch is not merged or pushed"
    ign = git(raw, "ls-files", "--others", "--ignored", "--exclude-standard", "-z", no_locks=True)
    if ign.returncode != 0:
        return False, "cannot list git-ignored files"
    extra = [p for p in ign.stdout.split("\0") if p and not is_known_cache(p)]
    if extra:
        sample = ", ".join(extra[:3]) + (f" (+{len(extra) - 3} more)" if len(extra) > 3 else "")
        return False, f"has git-ignored file(s) outside known caches: {sample}"
    is_open, detail = open_in(raw)
    if is_open is None:
        return False, f"cannot check open files ({detail})"
    if is_open:
        return False, f"has open files or processes ({detail})"
    via = "pushed" if pushed else "merged"
    return True, f"{jid} done, clean, {via}, older than {int(keep_hours)} h"


def _remove_desk_worktree(repo: pathlib.Path, wt_path: pathlib.Path,
                          keep_hours: float = DESK_WORKTREE_KEEP_HOURS) -> tuple[bool, str | None]:
    """Re-verify age and open handles right before removing, without --force so git also refuses dirty trees."""
    gitdir = _worktree_gitdir(repo, wt_path)
    if gitdir is None:
        return False, "invalid worktree gitdir"
    if _newest([wt_path, gitdir]) >= time.time() - keep_hours * 3600:
        return False, f"touched again within {int(keep_hours)} h"
    is_open, detail = open_in(wt_path)
    if is_open is not False:
        return False, f"has open files or processes ({detail})" if is_open else f"cannot check open files ({detail})"
    r = git(repo, "worktree", "remove", str(wt_path))
    if r.returncode != 0:
        err = (r.stderr.strip().splitlines() or ["?"])[-1][:120]
        return False, f"remove failed: {err}"
    return True, None


# ---- 3. unblock the shared checkout's pull ----

def unblock(repo: pathlib.Path, apply: bool, today: str) -> dict:
    """Bring a shared checkout to origin/main without losing anything. Returns what it did (or would do)."""
    name = repo.name.lower().replace(" ", "-")
    res = {"repo": str(repo), "actions": [], "ok": False}
    if not (repo / ".git").exists():
        res["actions"].append("not a git checkout: skipped")
        return res
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if branch != "main":
        res["actions"].append(f"on branch {branch!r}, not main: left alone")
        return res
    f = git(repo, "fetch", "-q", "origin", "main")
    if f.returncode != 0:
        res["actions"].append("fetch failed: " + (f.stderr.strip().splitlines() or ["?"])[-1][:160])
        return res
    if git(repo, "merge-base", "--is-ancestor", "origin/main", "HEAD").returncode == 0 and \
            git(repo, "merge-base", "--is-ancestor", "HEAD", "origin/main").returncode == 0:
        res["ok"] = True
        res["actions"].append("already at origin/main")
        return res
    changed = git(repo, "status", "--porcelain", "--untracked-files=no").stdout.strip()
    # Untracked files only block a pull when main has a file at the same path. Those move (same volume: no extra
    # space, unlike a stash of big VO wavs) to ~/_desk/rescue/<date>/<repo>/<same path>; other untracked files stay.
    on_main = set(git(repo, "ls-tree", "-r", "--name-only", "origin/main").stdout.splitlines())
    blocking = [p for p in git(repo, "ls-files", "--others", "--exclude-standard").stdout.splitlines() if p in on_main]
    ahead = git(repo, "rev-list", "--count", "origin/main..HEAD").stdout.strip()
    ahead = int(ahead) if ahead.isdigit() else 0
    if not changed and not blocking and not ahead:
        if apply:
            m = git(repo, "merge", "-q", "--ff-only", "origin/main")
            res["ok"] = m.returncode == 0
            res["actions"].append("fast-forwarded to origin/main" if res["ok"] else "fast-forward failed")
        else:
            res["actions"].append("would fast-forward to origin/main")
        return res
    if blocking:
        dest = HOME / "_desk" / "rescue" / today / name
        if apply:
            for p in blocking:
                (dest / p).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(repo / p), str(dest / p))
        res["actions"].append(f"{'moved' if apply else 'would move'} {len(blocking)} untracked file(s) that main also has "
                              f"to {dest} (kept, not deleted)")
    if changed:
        msg = f"mini_repair {today}: local edits that blocked the pull"
        if apply:
            s = git(repo, "stash", "push", "-m", msg)
            if s.returncode != 0:
                res["actions"].append("stash failed: " + (s.stderr.strip().splitlines() or ["?"])[-1][:160])
                return res
            res["actions"].append(f"stashed local edits as {msg!r} (git stash list)")
        else:
            res["actions"].append(f"would stash {len(changed.splitlines())} local edit(s) as {msg!r}")
    if ahead and git(repo, "merge-base", "HEAD", "origin/main").returncode != 0:
        # 10 Dec 2026 (J3532/J5305): origin's history was rewritten, so HEAD shares no commit with origin/main. A
        # rescue push would put the whole old history back on GitHub. Push and reset nothing: needs a fresh clone.
        res["actions"].append(f"{ahead} local commit(s) share no history with origin/main (history rewritten?): "
                              f"nothing pushed or reset; this checkout needs a fresh clone")
        return res
    if ahead:
        rescue = f"rescue/mini-{today}-{name}"
        if apply:
            p = git(repo, "push", "-q", "origin", f"HEAD:refs/heads/{rescue}")
            if p.returncode != 0:
                res["actions"].append(f"{ahead} local commit(s) not on origin and the rescue push failed: left as is")
                return res
            git(repo, "reset", "-q", "--hard", "origin/main")
            res["actions"].append(f"pushed {ahead} local commit(s) to {rescue}, then reset to origin/main")
        else:
            res["actions"].append(f"would push {ahead} local commit(s) to {rescue}, then reset to origin/main")
    elif apply:
        m = git(repo, "merge", "-q", "--ff-only", "origin/main")
        res["actions"].append("fast-forwarded to origin/main" if m.returncode == 0 else "fast-forward failed")
    if apply:
        res["ok"] = git(repo, "merge-base", "--is-ancestor", "origin/main", "HEAD").returncode == 0
    return res


# ---- 4. what's big ----

def biggest(roots=("/private/tmp", str(HOME)), n: int = 12) -> list:
    """[(MB, path)] for the largest folders one level down in each root (du -sk, 2 min cap each root)."""
    rows = []
    for root in roots:
        p = pathlib.Path(root)
        if not p.is_dir():
            continue
        try:
            kids = [str(c) for c in p.iterdir() if c.is_dir() and not c.is_symlink()]
        except OSError:
            continue
        if not kids:
            continue
        r = run(["du", "-sk", *kids], timeout=120)
        for line in r.stdout.splitlines():
            kb, _, path = line.partition("\t")
            if kb.isdigit():
                rows.append((int(kb) // 1024, path))
    return sorted(rows, reverse=True)[:n]


def prune_worktrees(apply: bool, repos, *, include_tmp: bool = True,
                    queue_path: pathlib.Path | None = None, desk: pathlib.Path | None = None) -> list[str]:
    """Check registered worktrees for `repos`: /tmp ones (when `include_tmp`) and ~/_desk ones (always).
    Never uses --force on ~/_desk worktrees; lists every kept worktree with its refusal reason."""
    if not repos:
        return []
    desk = desk or (HOME / "_desk")
    desk_is_link = desk.is_symlink()
    lines = []
    if desk_is_link:
        lines.append(f"{desk}: keep (~/_desk is a symlink: left alone)")
    jobs_loaded = False
    jobs = None
    for repo in repos:
        if not (repo / ".git").exists():
            continue
        if include_tmp and apply:
            git(repo, "worktree", "prune")
        for wt in worktrees(repo):
            path_str = wt["path"]
            raw = pathlib.Path(path_str)
            # ~/_desk first: a worktree there must never reach the /tmp branch below, which removes with --force.
            rel, link_err = (None, None) if desk_is_link else _desk_relative(raw, desk)
            if rel is not None or link_err is not None:
                if not jobs_loaded:
                    qpath = pathlib.Path(queue_path) if queue_path is not None else _default_queue_path(repos)
                    jobs = load_job_statuses(qpath)
                    jobs_loaded = True
                ok, why = desk_removable(repo, wt, jobs, desk=desk)
                if ok and apply:
                    done, err = _remove_desk_worktree(repo, raw)
                    if not done:
                        ok, why = False, err or "remove failed"
                verb = ("remove" if apply else "would remove") if ok else "keep"
                lines.append(f"{path_str}: {verb} ({why})")
                continue
            if any(path_str.startswith(r) for r in TMP_ROOTS):
                if not include_tmp:
                    continue
                ok, why = removable(repo, wt)
                if ok and apply:
                    r = git(repo, "worktree", "remove", "--force", path_str)
                    if r.returncode != 0:
                        ok, why = False, "remove failed"
                verb = ("remove" if apply else "would remove") if ok else "keep"
                lines.append(f"{path_str}: {verb} ({why})")
            elif include_tmp:
                lines.append(f"{path_str}: keep (not under /tmp or ~/_desk)")
    return lines


def repair(apply: bool, repos=None, do_caches: bool = True, scan: bool = True,
           do_checkouts: bool = True, queue_path: pathlib.Path | None = None) -> dict:
    today = dt.date.today().isoformat()
    report = {"before_mb": free_mb(), "caches": [], "sessions": [], "worktrees": [], "checkouts": [], "biggest": []}
    if do_caches:
        for name, cmd in cache_steps():
            if apply:
                before = free_mb()
                r = run(cmd)
                report["caches"].append(f"{name}: {'ok' if r.returncode == 0 else 'failed'} (+{free_mb() - before} MB)")
            else:
                report["caches"].append(f"{name}: would run {' '.join(cmd)}")
        try:
            report["sessions"] = prune_sessions(apply)
        except Exception as e:  # never let it stop the checkout repair below
            report["sessions"] = [f"Gemini sessions: failed ({e.__class__.__name__}: {e})"]
    repos = REPOS if repos is None else repos
    try:
        report["worktrees"] = prune_worktrees(apply, repos, include_tmp=do_checkouts, queue_path=queue_path)
    except Exception as e:  # never let it stop the checkout repair below
        report["worktrees"] = [f"worktrees: failed ({e.__class__.__name__}: {e})"]
    if do_checkouts:
        for repo in repos:
            if (repo / ".git").exists():
                report["checkouts"].append(unblock(repo, apply, today))
    if scan:
        report["biggest"] = [f"{mb:>8,} MB  {p}" for mb, p in biggest()]
    report["after_mb"] = free_mb()
    report["miniwork"] = miniwork_warning()
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="do it (default: dry run)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--caches-only", action="store_true",
                    help="only clear caches that rebuild themselves, Gemini's old session records, and finished "
                         "pushed worktrees under ~/_desk (the relay's weekly clean); checkouts untouched")
    a = ap.parse_args(argv)
    rep = repair(a.apply, do_checkouts=False, scan=False) if a.caches_only else repair(a.apply)
    if a.json:
        print(json.dumps(rep, indent=1))
        return 0
    print(f"{'Done' if a.apply else 'Dry run'}: {rep['before_mb']:,} MB free before, {rep['after_mb']:,} MB after.")
    for k in ("caches", "sessions", "worktrees"):
        for line in rep[k]:
            print(f"  {k[:-1]}: {line}")
    for c in rep["checkouts"]:
        print(f"  checkout {c['repo']}: {'; '.join(c['actions'])}")
    if rep["biggest"]:
        print("Biggest folders (move old render scratch to the NAS by AGENTS.md 'Render scratch'; never delete on the NAS):")
        print("\n".join("  " + x for x in rep["biggest"]))
    if rep["after_mb"] < 20 * 1024:
        print(f"Still under 20 GB free ({rep['after_mb']:,} MB): move the version-before-last render scratch to the NAS.")
    if rep.get("miniwork"):
        print(rep["miniwork"])
    stuck = [c for c in rep["checkouts"] if not c["ok"]]
    return 1 if a.apply and stuck else 0


if __name__ == "__main__":
    sys.exit(main())
