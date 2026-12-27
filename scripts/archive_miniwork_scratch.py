#!/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13
"""Verified scratch archive copies, with an opt-in guarded move (--move).

Default: copy-only. Every source is retained; a verified copy writes complete
path/type/link/SHA-256 evidence (.sha256 + .manifest.json) beside the tar.

--move (J7209): writers on scratch share no lock, so check-then-unlink is unsafe.
A verified folder is instead atomically renamed into a fresh private quarantine
directory, so no path-based writer can reach it; it is then removed only if no
process holds anything open inside it (lsof +D), its identity and content still
equal the verified copy, no live job protects it, the NAS mount is unchanged and
the archive re-reads identically. Otherwise it is renamed back (or left intact in
quarantine if its path reappeared). After removal MOVED_TO_NAS.txt is left at the
original path (or beside it, if a writer recreated the path). Loose files and
caches are never removed. No installation is authorized by this candidate.
--src/--root overrides require --fixture-mode and a disposable fixture marker.
"""
import argparse
import contextlib
import fcntl
from pathlib import Path
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import stat
import shutil
import tarfile
import time

OWB = "/Users/benjaminoats/YouTube/orbit-with-ben"
VIDEO_EXT = (".mp4", ".mov", ".mkv", ".m4v", ".mxf", ".webm", ".avi", ".prores")
LIVE = ("open", "claimed", "blocked")
VERIFIED_IDENTITY = {}


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture-mode", action="store_true")
    ap.add_argument("days", nargs="?", type=float, default=3)
    ap.add_argument("--root", default="/Volumes/nas-staging/mac-mini-archive")
    ap.add_argument("--src", help="test: archive only this folder's children (scratch rules)")
    ap.add_argument("--queue", default=os.path.join(OWB, "jobs/queue.json"))
    ap.add_argument("--log", default=os.path.expanduser("~/Library/Logs/archive-miniwork-scratch.log"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-tidy", action="store_true")
    ap.add_argument("--move", action="store_true",
                    help="after a verified copy, quarantine-rename, re-verify and remove the source folder")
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
        with open(queue) as handle:
            q = json.load(handle)
    except Exception as e:
        say(f"cannot read job queue {queue}: {e!r}; archiving nothing")
        return None
    jobs = q.get("jobs", q) if isinstance(q, dict) else q
    jobs = jobs.values() if isinstance(jobs, dict) else jobs
    if not isinstance(jobs, (list, tuple, type({}.values()))):
        return None
    jobs = list(jobs)
    if any(not isinstance(j, dict) or not isinstance(j.get("status"), str) or not isinstance(j.get("id"), str) for j in jobs):
        return None
    ids, text = set(), []
    for j in jobs:
        if j.get("status") not in (*LIVE, "done", "cancelled"):
            return None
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
    if os.path.islink(path):
        raise ValueError("symlink candidate")
    man[os.path.relpath(path, base)] = ("dir", None)
    def fail(error):
        raise error
    for dp, dns, fns in os.walk(path, onerror=fail):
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
                if low.endswith(VIDEO_EXT):
                    master = rel
                if st.st_nlink != 1:
                    raise ValueError("hard-linked source is unsupported: " + rel)
                man[rel] = ("file", None)  # hashed after the guards pass
            else:
                raise ValueError("unsupported source entry: " + rel)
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
            if name in out or name.startswith("/") or ".." in Path(name).parts:
                raise ValueError("duplicate or unsafe tar path")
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
    # Never rename an archive: it may predate this run. Failed new copies remain
    # in place without a verification sidecar and block automatic retries.
    say(f"FAILED (source kept): {os.path.basename(tar)}: {why}")


def source_evidence(src, members):
    """Snapshot path identities and metadata, without following symbolic links.

    Content hashes are checked separately. Hard links and special entries fail
    closed until their restoration fidelity is implemented and independently tested.
    This is copy-validation evidence, never permission to unlink a source.
    """
    out = {}
    def visit(path):
        st = os.lstat(path)
        rel = os.path.relpath(path, src)
        if stat.S_ISLNK(st.st_mode):
            kind, link = "link", os.readlink(path)
        elif stat.S_ISDIR(st.st_mode):
            kind, link = "dir", None
        elif stat.S_ISREG(st.st_mode) and st.st_nlink == 1:
            kind, link = "file", None
        else:
            raise ValueError("unsupported source type/link: " + rel)
        out[rel] = {"kind": kind, "link": link, "device": st.st_dev,
                    "inode": st.st_ino, "mode": st.st_mode, "size": st.st_size,
                    "mtime_ns": st.st_mtime_ns, "ctime_ns": st.st_ctime_ns,
                    "uid": st.st_uid, "gid": st.st_gid}
        if kind == "dir":
            for child in sorted(Path(path).iterdir()):
                visit(child)
    for member in members:
        visit(os.path.join(src, member))
    return out


def write_and_verify(tar, src, members, want):
    """Exclusive creation; never overwrite or rename any existing artifact."""
    paths = [tar, tar + ".sha256", tar + ".manifest.json"]
    if any(os.path.lexists(p) for p in paths):
        return ["archive or sidecar already exists; preserved"]
    try:
        initial_mount = destination_identity()
        initial_queue = sha_file(A.queue)
        before = source_evidence(src, members)
        current = {rel: (entry["kind"], entry["link"]) for rel, entry in before.items()}
        hash_manifest(src, current)
        if compare(want, current):
            return ["source changed before archive creation"]
        live = live_job_text(A.queue)
        if live is None or any(named_by_live_job(member, live) for member in members):
            return ["source became job-protected before creation"]
        # x mode closes the check/create race, including dangling symlinks.
        with open(tar, "xb") as output:
            result = subprocess.run(["/usr/bin/tar", "-cf", "-", "-C", src, *members],
                                    stdout=output, stderr=subprocess.PIPE)
            output.flush()
            os.fsync(output.fileno())
        if result.returncode:
            return [f"tar exit {result.returncode}"]
        got = tar_manifest(tar)
        bad = compare(want, got)
        if bad:
            return bad
        after = source_evidence(src, members)
        current = {rel: (entry["kind"], entry["link"]) for rel, entry in after.items()}
        hash_manifest(src, current)
        if before != after or compare(want, current):
            return ["source changed during archive verification; source retained"]
        if sha_file(A.queue) != initial_queue or live_job_text(A.queue) is None:
            return ["queue changed during archive verification; source retained"]
        if destination_identity() != initial_mount:
            return ["destination changed during archive verification; source retained"]
        with open(tar + ".sha256", "x") as f:
            for rel, (kind, value) in sorted(want.items()):
                if kind == "file":
                    f.write(f"{value}  {rel}\n")
        with open(tar + ".manifest.json", "x") as f:
            json.dump({"source_retained": True, "entries": want,
                       "source_identity": before, "queue_sha256": initial_queue}, f, indent=2)
        VERIFIED_IDENTITY[tar] = before
        return []
    except Exception as e:
        return [f"archive failed: {type(e).__name__}: {e}"]


# ---------- J7209 guarded move (opt-in with --move) ----------
# Writers on scratch do not share a lock, so a check-then-unlink is unsafe. Instead the
# folder is first renamed (same filesystem, atomic) into a fresh private quarantine dir.
# After the rename no path-based writer can reach it by its old name. Then, under the
# archiver lock: no process may hold any file or cwd open inside it (lsof), its full
# identity/content must equal the verified copy, the queue must still not protect it,
# the destination mount must be unchanged and the archive must re-read identically.
# Any failure renames it back (never over a path that reappeared; then it stays in the
# quarantine dir and is reported). Only then is it removed and MOVED_TO_NAS.txt left.

def open_handles(path):
    """True if any process holds a file, dir or cwd open under path; unknown -> True."""
    try:
        r = subprocess.run(["/usr/sbin/lsof", "-n", "-P", "+D", path],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=600)
    except Exception:
        return True
    if r.returncode == 1 and not r.stdout.strip():
        return False  # lsof exits 1 when nothing is open
    return True


def stable_identity(ev):
    # rename updates ctime of the moved root only; compare everything else exactly
    return {rel: {k: v for k, v in e.items() if k != "ctime_ns"} for rel, e in ev.items()}


def restore(qdir, name, orig):
    held = os.path.join(qdir, name)
    if os.path.lexists(orig):
        say(f"RESTORE BLOCKED: {orig} reappeared; source left intact at {held}")
        return
    os.rename(held, orig)
    os.rmdir(qdir)


def write_receipt(src, name, tar, want):
    orig = os.path.join(src, name)
    body = (f"{name} moved to NAS on {datetime.datetime.now().isoformat(timespec='seconds')}\n"
            f"archive: {tar}\nmanifest: {tar}.manifest.json\n"
            f"entries: {len(want)} (path/type/link/SHA-256 verified before removal)\n")
    try:
        os.mkdir(orig)
        target = os.path.join(orig, "MOVED_TO_NAS.txt")
    except FileExistsError:
        # a writer recreated the path: never touch it, receipt goes beside it
        target = os.path.join(src, name + ".MOVED_TO_NAS.txt")
    try:
        with open(target, "x") as f:
            f.write(body)
    except FileExistsError:
        say(f"receipt path already exists; left untouched: {target}")


def quarantine_and_remove(src, name, tar, want, identity, initial_mount):
    """Return [] after removal + receipt, else reasons (source restored/retained)."""
    orig = os.path.join(src, name)
    qdir = os.path.join(src, f".archive-quarantine-{os.getpid()}-{time.time_ns()}")
    os.mkdir(qdir, 0o700)  # fails if it exists: fresh, private
    held = os.path.join(qdir, name)
    try:
        os.rename(orig, held)
    except OSError as e:
        os.rmdir(qdir)
        return [f"quarantine rename failed: {type(e).__name__}"]
    try:
        bad = []
        if open_handles(qdir):
            bad.append("a process holds files open inside the source")
        if not bad:
            now = source_evidence(qdir, [name])
            if stable_identity(now) != stable_identity(identity):
                bad.append("source identity changed before removal")
            cur = {rel: (e["kind"], e["link"]) for rel, e in now.items()}
            hash_manifest(qdir, cur)
            if compare(want, cur):
                bad.append("source content changed before removal")
        if not bad:
            live = live_job_text(A.queue)
            if live is None or named_by_live_job(name, live):
                bad.append("source job-protected before removal")
        if not bad and destination_identity() != initial_mount:
            bad.append("destination changed before removal")
        if not bad and compare(want, tar_manifest(tar)):
            bad.append("archive no longer matches before removal")
        if not bad and open_handles(qdir):
            bad.append("a process opened files inside the source")
    except Exception as e:
        bad = [f"pre-removal check failed: {type(e).__name__}: {e}"]
    if bad:
        restore(qdir, name, orig)
        return bad
    shutil.rmtree(held)
    os.rmdir(qdir)
    write_receipt(src, name, tar, want)
    return []


def destination_identity():
    root = Path(A.root)
    if A.fixture_mode:
        if not A.src:
            raise ValueError("fixture mode requires --src")
        parent = Path(A.src).resolve().parent
        if not (parent / ".archive-disposable-fixture").is_file():
            raise ValueError("missing disposable fixture marker")
        if parent not in root.resolve().parents or not parent.name.startswith("archive-fixture-"):
            raise ValueError("fixture destination must be inside disposable local root")
        return ("fixture", root.stat().st_dev, root.stat().st_ino)
    if A.src or root != Path("/Volumes/nas-staging/mac-mini-archive"):
        raise ValueError("source/root overrides require fixture mode")
    mount = Path("/Volumes/nas-staging")
    if mount.is_symlink() or root.is_symlink() or not os.path.ismount(mount):
        raise ValueError("expected NAS staging share is not mounted")
    # Require a network filesystem at the exact expected mount, not a local disk.
    entries = subprocess.check_output(["/sbin/mount"], text=True).splitlines()
    matching = [line for line in entries if " on /Volumes/nas-staging (" in line]
    if len(matching) != 1 or not any(k in matching[0] for k in ("smbfs", "nfs")):
        raise ValueError("expected network mount missing")
    st = mount.stat()
    return (st.st_dev, st.st_ino, matching[0])


@contextlib.contextmanager
def archive_lock():
    # One global lock, independent of source selection. Cooperating archivers
    # serialize here. Uncoordinated writers are why sources are NEVER deleted.
    path = (Path(A.src).resolve().parent / ".archive.lock" if A.fixture_mode
            else Path.home() / "_desk/locks/archive-miniwork-scratch.lock")
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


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
    copied = skipped = failed = guarded = 0
    loose = []
    initial_mount = destination_identity()
    for name in names:
        if pattern and not pattern.match(name):
            continue
        if name.startswith(".archive-quarantine-") or name.endswith(".MOVED_TO_NAS.txt"):
            continue
        p = os.path.join(src, name)
        if os.path.islink(p):
            continue
        live = live_job_text(A.queue)
        if live is None:
            say("queue unavailable; stop")
            return
        if named_by_live_job(name, live):
            guarded += 1
            continue
        if os.path.isfile(p):
            if name.lower().endswith(VIDEO_EXT):
                guarded += 1
                continue
            if loose_files and os.lstat(p).st_mtime < cutoff and not name.startswith("._"):
                loose.append(name)
            continue
        why = named_by_live_job(name, live)
        if why:
            guarded += 1
            say(f"  kept {name}: {why}")
            continue
        try:
            recent, master, man = scan(p, cutoff)
        except (OSError, ValueError) as e:
            say(f"source scan failed; kept {name}: {type(e).__name__}")
            continue
        if recent:
            skipped += 1
            continue
        if master:
            guarded += 1
            say(f"  kept {name}: holds film master {master}")
            continue
        if A.dry_run:
            say(f"  would archive {name} ({len(man)} entries)")
            copied += 1
            continue
        try:
            hash_manifest(src, man)
        except Exception as e:
            failed += 1
            say(f"FAILED (folder kept): {name}: cannot hash source: {e!r}")
            continue
        tar = os.path.join(dest, name + ".tar")
        if destination_identity() != initial_mount:
            raise ValueError("NAS mount identity changed")
        bad = write_and_verify(tar, src, [name], man)
        if bad:
            failed += 1
            keep_failed(tar, "; ".join(bad[:5]) + (f" (+{len(bad) - 5} more)" if len(bad) > 5 else ""))
        elif A.move:
            why = quarantine_and_remove(src, name, tar, man, VERIFIED_IDENTITY[tar], initial_mount)
            if why:
                failed += 1
                say(f"verified copy; NOT removed, source retained: {name}: {'; '.join(why)}")
            else:
                say(f"moved {name}: removed after re-verification; MOVED_TO_NAS.txt left")
                copied += 1
        else:
            say(f"verified copy; source retained (no --move): {name}")
            copied += 1
        if (copied + failed) % 250 == 0 and copied + failed:
            say(f"  progress copied={copied} failed={failed} {time.strftime('%H:%M')}")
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
            if destination_identity() != initial_mount:
                raise ValueError("NAS mount identity changed")
            bad = write_and_verify(t, src, loose, want)
            if bad:
                keep_failed(t, "; ".join(bad[:5]))
            else:
                say(f"verified {len(loose)} loose files; all sources retained")
    say(f"=== {time.ctime()} {label}: done copied={copied} skipped={skipped} guarded={guarded} failed={failed}")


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
    try:
        destination_identity()
        with archive_lock():
            for job in jobs:
                archive(*job, live)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        say(f"archive admission failed; all sources retained: {type(e).__name__}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
