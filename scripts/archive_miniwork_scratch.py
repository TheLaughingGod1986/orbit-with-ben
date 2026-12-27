#!/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13
"""Mac Mini keep-clean job (launchd: com.local.archive-miniwork-scratch, twice a day).

J7208 replacement for ~/bin/archive_miniwork_scratch.py (18 Dec rewrite), which removed a folder after
comparing only the number of entries in its tar. AGENTS.md ("Film folders on the NAS") allows removal only
after SHA-256 matches on both sides, so this version:

  1. hashes every regular file in the folder (symlinks: their target text),
  2. writes the tar to the NAS, then reads the SAME tar back off the NAS and hashes each member,
  3. removes the local folder only when every path, type, link target and SHA-256 matches;
     any mismatch, unreadable tar or error keeps the folder and logs it. The tar is never deleted
     (nothing on the NAS is deleted); a failed tar is renamed <name>.tar.FAILED-<time> for a person to look at.
  4. never touches a folder that holds a film master (a video file with "master" in its name) or one that an
     open, claimed or blocked job in jobs/queue.json names (by job id prefix or by folder name in its text).

A <name>.tar.sha256 manifest is written next to each verified tar.

Folders archived (one .tar each):
  - /Volumes/MiniWork/scratch/*   untouched for 3 days (first positional arg overrides)
  - ~/_desk/J####*                untouched for 7 days (job folders only)
Loose files at the top of scratch older than the window go in one tar, removed only on the same hash match.
Then tidies regenerable caches (Homebrew downloads, npm cache).

Options (tests): --dry-run, --root DIR (NAS archive root), --src DIR (only this source, scratch rules),
--queue FILE, --log FILE, --no-tidy. Runs under this Python because macOS only lets it (not zsh) read the
external SSD and NAS from launchd.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import time

OWB = "/Users/benjaminoats/YouTube/orbit-with-ben"
VIDEO_EXT = (".mp4", ".mov", ".mkv", ".m4v", ".mxf", ".webm", ".avi", ".prores")
LIVE = ("open", "claimed", "blocked")


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("days", nargs="?", type=float, default=3)
    ap.add_argument("--root", default="/Volumes/nas-staging/mac-mini-archive")
    ap.add_argument("--src", help="test: archive only this folder's children (scratch rules)")
    ap.add_argument("--queue", default=os.path.join(OWB, "jobs/queue.json"))
    ap.add_argument("--log", default=os.path.expanduser("~/Library/Logs/archive-miniwork-scratch.log"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-tidy", action="store_true")
    return ap.parse_args()


A = parse()
TODAY = datetime.date.today().isoformat()
log = open(A.log, "a", buffering=1)


def say(msg):
    log.write(msg + "\n")
    if A.dry_run or A.src:
        print(msg)


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha_stream(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)
    return h.hexdigest()


# ---------- guards ----------

def live_job_text(queue):
    """(set of live job ids, joined text of live jobs). Unreadable queue -> None: archive nothing."""
    try:
        q = json.load(open(queue))
    except Exception as e:
        say(f"cannot read job queue {queue}: {e!r}; archiving nothing")
        return None
    jobs = q.get("jobs", q) if isinstance(q, dict) else q
    jobs = jobs.values() if isinstance(jobs, dict) else jobs
    ids, text = set(), []
    for j in jobs:
        if j.get("status") in LIVE:
            ids.add(str(j.get("id", "")).upper())
            text.append(json.dumps(j, ensure_ascii=False))
    return ids, "\n".join(text)


def named_by_live_job(name, live):
    ids, text = live
    m = re.match(r"^([Jj]\d+)", name)
    if m and m.group(1).upper() in ids:
        return m.group(1).upper()
    # folder name appearing as a path part in a live job's text
    if re.search(r"(?<![\w.-])" + re.escape(name) + r"(?![\w-])", text):
        return "named in a live job"
    return None


def scan(path, cutoff):
    """Walk a folder. Returns (recent, master, manifest) where manifest maps tar path -> (kind, value)."""
    base = os.path.dirname(path)
    man, master = {}, None
    if os.lstat(path).st_mtime > cutoff:
        return True, None, None
    man[os.path.relpath(path, base)] = ("dir", None)
    for dp, dns, fns in os.walk(path):
        for d in list(dns):
            p = os.path.join(dp, d)
            st = os.lstat(p)
            if st.st_mtime > cutoff:
                return True, None, None
            rel = os.path.relpath(p, base)
            if os.path.islink(p):
                man[rel] = ("link", os.readlink(p))
                dns.remove(d)  # os.walk does not follow; keep it out of the dir list
            else:
                man[rel] = ("dir", None)
        for f in fns:
            p = os.path.join(dp, f)
            st = os.lstat(p)
            if st.st_mtime > cutoff:
                return True, None, None
            rel = os.path.relpath(p, base)
            if os.path.islink(p):
                man[rel] = ("link", os.readlink(p))
            elif os.path.isfile(p):
                low = f.lower()
                if "master" in low and low.endswith(VIDEO_EXT):
                    master = rel
                man[rel] = ("file", None)  # hashed after the guards pass
            else:
                man[rel] = ("other", None)
    return False, master, man


def hash_manifest(base, man):
    for rel, (kind, _) in list(man.items()):
        if kind == "file":
            man[rel] = ("file", sha_file(os.path.join(base, rel)))


def tar_manifest(tar):
    """Read the tar back and hash every member."""
    out = {}
    with tarfile.open(tar, "r:") as t:
        for m in t:
            name = m.name.rstrip("/")
            if m.isdir():
                out[name] = ("dir", None)
            elif m.issym():
                out[name] = ("link", m.linkname)
            elif m.isfile():
                f = t.extractfile(m)
                out[name] = ("file", sha_stream(f))
            else:
                out[name] = ("other", None)
    return out


def compare(want, got):
    bad = []
    for rel, v in want.items():
        g = got.get(rel)
        if g is None:
            bad.append(f"missing {rel}")
        elif g != v:
            bad.append(f"differs {rel}")
    for rel in got.keys() - want.keys():
        # macOS tar stores each entry's extended attributes as an AppleDouble "._<name>" member; that is
        # metadata for a path already checked above, not an extra file
        head, tail = os.path.split(rel)
        if tail.startswith("._") and os.path.join(head, tail[2:]) in want:
            continue
        bad.append(f"extra {rel}")
    return bad


def keep_failed(tar, why):
    """Never delete on the NAS: set a failed tar aside so it is not mistaken for a good copy."""
    say(f"FAILED (folder kept): {os.path.basename(tar)}: {why}")
    if os.path.exists(tar):
        try:
            os.rename(tar, f"{tar}.FAILED-{time.strftime('%H%M%S')}")
        except OSError as e:
            say(f"  could not rename failed tar: {e!r}")


def write_and_verify(tar, src, members, want):
    """Create tar of members (relative to src), read it back, compare. Returns list of problems."""
    if os.path.exists(tar):
        return [f"{tar} already exists; not overwriting"]
    r = subprocess.run(["/usr/bin/tar", "-cf", tar, "-C", src, *members], capture_output=True)
    if r.returncode != 0:
        return [f"tar exit {r.returncode}: {r.stderr.decode(errors='replace')[:200]}"]
    try:
        got = tar_manifest(tar)
    except Exception as e:
        return [f"tar unreadable on read-back: {e!r}"]
    bad = compare(want, got)
    if not bad:
        with open(tar + ".sha256", "w") as f:
            for rel, (kind, v) in sorted(want.items()):
                if kind == "file":
                    f.write(f"{v}  {rel}\n")
    return bad


def archive(src, days, label, pattern, loose_files, live):
    cutoff = time.time() - days * 86400
    dest = os.path.join(A.root, label, TODAY)
    say(f"=== {time.ctime()} {label}: start (older than {days:g} days){' DRY RUN' if A.dry_run else ''}")
    try:
        names = sorted(os.listdir(src))
    except Exception as e:
        say(f"cannot read {src}: {e!r}")
        return
    if not A.dry_run:
        os.makedirs(dest, exist_ok=True)
    moved = skipped = failed = guarded = 0
    loose = []
    for name in names:
        if pattern and not pattern.match(name):
            continue
        p = os.path.join(src, name)
        if os.path.islink(p):
            continue
        if os.path.isfile(p):
            if loose_files and os.lstat(p).st_mtime < cutoff and not name.startswith("._"):
                loose.append(name)
            continue
        why = named_by_live_job(name, live)
        if why:
            guarded += 1
            say(f"  kept {name}: {why}")
            continue
        recent, master, man = scan(p, cutoff)
        if recent:
            skipped += 1
            continue
        if master:
            guarded += 1
            say(f"  kept {name}: holds film master {master}")
            continue
        if A.dry_run:
            say(f"  would archive {name} ({len(man)} entries)")
            moved += 1
            continue
        try:
            hash_manifest(src, man)
        except Exception as e:
            failed += 1
            say(f"FAILED (folder kept): {name}: cannot hash source: {e!r}")
            continue
        tar = os.path.join(dest, name + ".tar")
        bad = write_and_verify(tar, src, [name], man)
        if bad:
            failed += 1
            keep_failed(tar, "; ".join(bad[:5]) + (f" (+{len(bad) - 5} more)" if len(bad) > 5 else ""))
        else:
            shutil.rmtree(p)
            moved += 1
        if (moved + failed) % 250 == 0 and moved + failed:
            say(f"  progress moved={moved} failed={failed} {time.strftime('%H:%M')}")
    if loose:
        want = {}
        try:
            for f in loose:
                want[f] = ("file", sha_file(os.path.join(src, f)))
        except Exception as e:
            say(f"FAILED loose files kept: cannot hash: {e!r}")
            want = None
        if want and A.dry_run:
            say(f"  would archive {len(loose)} loose files")
        elif want:
            t = os.path.join(dest, f"_loose-files-{time.strftime('%H%M%S')}.tar")
            bad = write_and_verify(t, src, loose, want)
            if bad:
                keep_failed(t, "; ".join(bad[:5]))
            else:
                for f in loose:
                    os.remove(os.path.join(src, f))
                say(f"archived {len(loose)} loose files")
    say(f"=== {time.ctime()} {label}: done moved={moved} skipped={skipped} guarded={guarded} failed={failed}")


def tidy_caches():
    """Remove regenerable caches only."""
    env = dict(os.environ, PATH="/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin")
    for cmd in (["brew", "cleanup", "-s", "--prune=7"], ["npm", "cache", "clean", "--force"]):
        try:
            subprocess.run(cmd, env=env, capture_output=True, timeout=600)
        except Exception as e:
            say(f"  {cmd[0]} tidy skipped: {e!r}")
    say("  tidied Homebrew and npm caches")


def main():
    live = live_job_text(A.queue)
    if live is None:
        return 1
    if A.src:
        jobs = [(A.src, A.days, "test-src", None, True)]
    else:
        jobs = [
            ("/Volumes/MiniWork/scratch", A.days, "miniwork-scratch", None, True),
            (os.path.expanduser("~/_desk"), 7, "desk-jobs", re.compile(r"^[Jj]\d+"), False),
        ]
    if not A.dry_run and not os.access(A.root, os.W_OK):
        say(f"=== {time.ctime()} NAS staging not writable, skipping archive")
    else:
        for job in jobs:
            archive(*job, live)
    if not (A.dry_run or A.src or A.no_tidy):
        tidy_caches()
        for vol in ("/Volumes/MiniWork", "/"):
            try:
                say(f"    free on {vol}: {shutil.disk_usage(vol).free / 2**30:.0f} GB")
            except OSError:
                pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
