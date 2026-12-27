#!/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13
"""Archive old scratch folders to the NAS staging share; remove a source only with --move.

Scope set by the Chief ruling on J7209 (27 Dec 2026, jobs/reviews/J7211): the bar is the one
scripts/nas_offload.py meets. A folder is a candidate only if nothing in it changed for `days`,
it holds no video / .wav/.flac/.aif master / anything named 'master', no MOVED_TO_NAS.txt, and
no path in it is named by a live job. Every file is hashed and read back out of the tar. Before
removal, in order: queue re-read, mount + tar re-checked, source re-listed (path, size, mtime).
Same-user races of a few milliseconds are accepted risk (no quarantine, no lsof). Loose files and
caches are never touched. --src/--root overrides need --fixture-mode and a disposable marker.
"""
import argparse, datetime, fcntl, hashlib, json, os, re, shutil, subprocess, sys, tarfile, time



def studio_queue():
    """The studio's job queue, by the registry (channels.studio_checkout()). Run from a checkout's scripts/, that
    checkout's channels.py answers; installed elsewhere (~/bin), the one registry found under ~/YouTube answers.
    Two registries that disagree (a rehearsal copy of the studio): the queue written most recently, the live one.
    None found: None, and live_jobs() then archives nothing."""
    here = os.path.dirname(os.path.realpath(__file__))
    yt = os.path.expanduser("~/YouTube")
    if os.path.isfile(os.path.join(here, "channels.py")):
        homes = [here]
    else:
        homes = [os.path.join(yt, d, "scripts") for d in sorted(os.listdir(yt) if os.path.isdir(yt) else [])
                 if os.path.isfile(os.path.join(yt, d, "channels", "channels.json"))]
    found = set()
    for d in homes:
        out = subprocess.run([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import channels;"
                              " print(channels.studio_checkout())", d], capture_output=True, text=True, timeout=60)
        if out.returncode == 0 and out.stdout.strip():
            found.add(os.path.realpath(out.stdout.strip()))
    queues = [q for q in (os.path.join(c, "jobs", "queue.json") for c in found) if os.path.isfile(q)]
    return max(queues, key=os.path.getmtime) if queues else None

MOUNT, ROOT = "/Volumes/nas-staging", "/Volumes/nas-staging/mac-mini-archive"
MEDIA = (".mp4", ".mov", ".mkv", ".m4v", ".mxf", ".webm", ".avi", ".prores",
         ".wav", ".flac", ".aif", ".aiff")
NET_FS = {"smbfs", "nfs"}
LIVE = ("open", "claimed", "blocked")

ap = argparse.ArgumentParser()
ap.add_argument("days", nargs="?", type=float, default=3)
ap.add_argument("--root", default=ROOT)
ap.add_argument("--src", help="fixture only: archive this folder's children")
ap.add_argument("--fixture-mode", action="store_true")
ap.add_argument("--queue", help="job queue (default: the studio's, from the channel registry)")
ap.add_argument("--log", default=os.path.expanduser("~/Library/Logs/archive-miniwork-scratch.log"))
ap.add_argument("--dry-run", action="store_true")
ap.add_argument("--move", action="store_true", help="remove a verified source and leave MOVED_TO_NAS.txt")
A = ap.parse_args()
A.queue = A.queue or studio_queue()
TODAY = datetime.date.today().isoformat()
LOG = open(A.log, "a", buffering=1)


def say(msg):
    LOG.write(msg + "\n")
    print(msg)


def sha(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)
    return h.hexdigest()


def live_jobs():
    """(ids, text) of live jobs; any doubt about the queue -> None (archive nothing)."""
    try:
        with open(A.queue) as f:
            jobs = json.load(f)["jobs"]
        jobs = list(jobs.values() if isinstance(jobs, dict) else jobs)
        if any(not isinstance(j, dict) or not isinstance(j.get("id"), str) for j in jobs):
            return None
        live = [j for j in jobs if j.get("status") in LIVE]
    except Exception:
        return None
    return {j["id"].upper() for j in live}, "\n".join(json.dumps(j, ensure_ascii=False) for j in live)


def job_names(rel, live):
    """True if a live job names this path or any component of it (guard 5)."""
    ids, text = live
    for part in [rel] + rel.split(os.sep):
        m = re.match(r"^(J\d+)", part, re.I)
        if m and m.group(1).upper() in ids:
            return True
        if re.search(r"(?<![\w.-])" + re.escape(part) + r"(?![\w-])", text):
            return True
    return False


def scan(src, name, cutoff, live):
    """Return (listing, why_kept). listing maps rel -> (kind, size, mtime_ns, link)."""
    out = {}
    for dp, dns, fns in os.walk(os.path.join(src, name)):
        for n in sorted(dns) + sorted(fns) + ([] if out else [""]):
            p = os.path.join(dp, n) if n else dp
            rel, st = os.path.relpath(p, src), os.lstat(p)
            low = os.path.basename(rel).lower()
            if st.st_mtime > cutoff:
                return None, "touched recently"
            if low == "moved_to_nas.txt":
                return None, "holds MOVED_TO_NAS.txt"
            if low.endswith(MEDIA) or "master" in low:
                return None, f"holds a master/video: {rel}"
            if job_names(rel, live):
                return None, f"named by a live job: {rel}"
            if os.path.islink(p):
                out[rel] = ("link", 0, st.st_mtime_ns, os.readlink(p))
                if n in dns:
                    dns.remove(n)
            elif os.path.isdir(p):
                out[rel] = ("dir", 0, st.st_mtime_ns, None)
            elif os.path.isfile(p) and st.st_nlink == 1:
                out[rel] = ("file", st.st_size, st.st_mtime_ns, None)
            else:
                return None, f"unsupported entry: {rel}"
    return out, None


def hashes(src, listing):
    got = {}
    for rel, (kind, _, _, link) in listing.items():
        if kind == "file":
            with open(os.path.join(src, rel), "rb") as f:
                got[rel] = ("file", sha(f))
        else:
            got[rel] = (kind, link)
    return got


def tar_read(tar):
    got = {}
    with tarfile.open(tar, "r:") as t:
        for m in t:
            n = m.name.rstrip("/")
            head, tail = os.path.split(n)
            if tail.startswith("._"):  # macOS AppleDouble xattr member, checked below
                continue
            if n in got or n.startswith("/") or ".." in n.split("/"):
                raise ValueError("duplicate or unsafe tar path")
            got[n] = (("file", sha(t.extractfile(m))) if m.isfile() else
                      ("dir", None) if m.isdir() else ("link", m.linkname) if m.issym() else ("other", None))
    return got


def mount_dev():
    """st_dev of the mounted destination share; raises if not the expected mount (guard 3)."""
    if A.fixture_mode:
        fx = os.path.dirname(os.path.realpath(A.src or "/"))
        if not (os.path.isfile(os.path.join(fx, ".archive-disposable-fixture"))
                and os.path.basename(fx).startswith("archive-fixture-")
                and os.path.realpath(A.root).startswith(fx + os.sep)):
            raise ValueError("fixture mode needs a disposable archive-fixture-* root")
        return os.stat(A.root).st_dev
    if A.src or A.root != ROOT or not os.path.ismount(MOUNT) or os.path.islink(MOUNT):
        raise ValueError("expected NAS staging share is not mounted")
    lines = [l for l in subprocess.check_output(["/sbin/mount"], text=True).splitlines()
             if f" on {MOUNT} (" in l]
    fs = lines[0].rsplit(" (", 1)[1].split(",")[0].strip(" )") if len(lines) == 1 else ""
    if fs not in NET_FS:
        raise ValueError(f"{MOUNT} is not a network share ({fs or 'no mount line'})")
    return os.stat(MOUNT).st_dev


def dest_dir(label, dev):
    """Create <root>/<label>/<TODAY>; no symlinked folder anywhere; all on the share's device."""
    path = A.root
    if not os.path.isdir(path):
        raise ValueError(f"archive root missing: {path}")
    for part in ("", label, TODAY):
        path = os.path.join(path, part) if part else path
        if part and not os.path.lexists(path) and not A.dry_run:
            os.mkdir(path)
        if os.path.islink(path) or (os.path.exists(path) and os.stat(path).st_dev != dev):
            raise ValueError(f"destination folder is a symlink or off the share: {path}")
    return path


def archive_one(src, name, dest, dev, cutoff):
    live = live_jobs()
    if live is None:
        raise ValueError("job queue unreadable")
    listing, why = scan(src, name, cutoff, live)
    if why:
        return f"kept {name}: {why}"
    if A.dry_run:
        return f"would archive {name} ({len(listing)} entries)"
    tar = os.path.join(dest, name + ".tar")
    if any(os.path.lexists(tar + s) for s in ("", ".sha256", ".manifest.json")):
        return f"kept {name}: archive already exists at {tar}"
    want = hashes(src, listing)  # guard 1: hash every source file
    with open(tar, "xb") as out:
        if os.fstat(out.fileno()).st_dev != dev:
            return f"FAILED {name}: tar is not on the mounted share; source kept"
        r = subprocess.run(["/usr/bin/tar", "-cf", "-", "-C", src, "--", name],  # guard 4
                           stdout=out, stderr=subprocess.PIPE)
        out.flush(); os.fsync(out.fileno())
        tar_id = (os.fstat(out.fileno()).st_dev, os.fstat(out.fileno()).st_ino)  # pinned at creation
    if r.returncode or tar_read(tar) != want:
        return f"FAILED {name}: tar exit {r.returncode} or read-back mismatch; source kept"
    with open(tar + ".sha256", "x") as f:
        f.writelines(f"{v}  {k}\n" for k, (t, v) in sorted(want.items()) if t == "file")
    manifest = {"source": os.path.join(src, name), "archive": tar, "entries": want,
                "listing": listing, "source_removed": False}
    with open(tar + ".manifest.json", "x") as f:
        json.dump(manifest, f, indent=1)
    if not A.move:
        return f"verified copy of {name}; source kept (no --move)"
    # guard 2, in this order: queue, mount + tar, source listing
    live = live_jobs()
    if live is None or scan(src, name, cutoff, live)[1]:
        return f"verified copy of {name}; NOT removed: queue unreadable or folder now protected"
    try:
        same = mount_dev() == dev and (os.stat(tar).st_dev, os.stat(tar).st_ino) == tar_id
    except (OSError, ValueError):
        same = False
    if not same:
        return f"verified copy of {name}; NOT removed: mount or tar changed"
    if scan(src, name, cutoff, live)[0] != listing:
        return f"verified copy of {name}; NOT removed: source changed"
    shutil.rmtree(os.path.join(src, name))
    os.mkdir(os.path.join(src, name))
    with open(os.path.join(src, name, "MOVED_TO_NAS.txt"), "x") as f:
        f.write(f"{name} moved to NAS {datetime.datetime.now().isoformat(timespec='seconds')}\n"
                f"archive: {tar}\nsha256: {tar}.sha256\nmanifest: {tar}.manifest.json\n")
    manifest["source_removed"] = True
    with open(tar + ".manifest.tmp", "x") as f:
        json.dump(manifest, f, indent=1)
    os.replace(tar + ".manifest.tmp", tar + ".manifest.json")
    return f"moved {name}; MOVED_TO_NAS.txt left"


def main():
    if A.src and not A.fixture_mode:
        say("--src needs --fixture-mode"); return 1
    jobs = [(A.src, A.days, "test-src", None)] if A.src else [
        ("/Volumes/MiniWork/scratch", A.days, "miniwork-scratch", None),
        (os.path.expanduser("~/_desk"), 7, "desk-jobs", re.compile(r"^J\d+", re.I))]
    lock = os.path.join(os.path.dirname(os.path.realpath(A.src)) if A.src
                        else os.path.expanduser("~/_desk/locks"), ".archive-scratch.lock")
    os.makedirs(os.path.dirname(lock), exist_ok=True)
    try:
        with open(lock, "a") as lf:
            fcntl.flock(lf, fcntl.LOCK_EX | fcntl.LOCK_NB)  # one run at a time
            dev = mount_dev()
            for src, days, label, pattern in jobs:
                dest, cutoff = dest_dir(label, dev), time.time() - days * 86400
                say(f"=== {time.ctime()} {label}: older than {days:g} days{' DRY RUN' if A.dry_run else ''}")
                for name in sorted(os.listdir(src)):
                    p = os.path.join(src, name)
                    if (pattern and not pattern.match(name)) or os.path.islink(p) or not os.path.isdir(p):
                        continue  # loose files and symlinks are never touched
                    say("  " + archive_one(src, name, dest, dev, cutoff))
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        say(f"stopped, remaining sources kept: {type(e).__name__}: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
