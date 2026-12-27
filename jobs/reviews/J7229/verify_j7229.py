#!/usr/bin/env python3
"""Independent disposable-fixture verification of PR #2333 head a14ab15df4131ca9b333bb20e6c2b1e5ff2bc5e8 (J7229).

Tests ONLY made-up archive-fixture-* directories under tempfile.gettempdir().
Never touches real scratch, NAS, live queue, installed ~/bin script, or LaunchAgents.
"""
import ast
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

CANDIDATE = Path(sys.argv[1]).resolve()
OLD = time.time() - 10 * 86400
VERY_OLD = time.time() - 365 * 86400


class Sandbox:
    def __init__(self, move=True, extra_args=(), root_suffix=""):
        self._tmp = tempfile.TemporaryDirectory(prefix="archive-fixture-")
        self.base = Path(self._tmp.name).resolve()
        (self.base / ".archive-disposable-fixture").touch()
        self.src = self.base / "src"
        self.src.mkdir()
        self.root = self.base / "dest"
        self.root.mkdir()
        self.queue = self.base / "queue.json"
        self.set_jobs([])
        self.move = move
        self.extra_args = list(extra_args)
        self.root_suffix = root_suffix
        self.said = []
        self._mods = []
        self.m = self.load()
        self.dest = self.root / "test-src" / self.m.TODAY

    def cleanup(self):
        for m in self._mods:
            try:
                m.LOG.close()
            except Exception:
                pass
        self._tmp.cleanup()

    def load(self, extra=()):
        spec = importlib.util.spec_from_file_location("arch_j7229", CANDIDATE)
        m = importlib.util.module_from_spec(spec)
        args = [
            "archive",
            "--fixture-mode",
            "--src",
            str(self.src),
            "--root",
            str(self.root) + self.root_suffix,
            "--queue",
            str(self.queue),
            "--log",
            str(self.base / "log"),
        ]
        if self.move:
            args.append("--move")
        args += self.extra_args + list(extra)
        with patch.object(sys, "argv", args):
            spec.loader.exec_module(m)
        self._mods.append(m)
        self.said = []
        m.say = lambda msg: self.said.append(msg)
        return m

    def set_jobs(self, jobs):
        self.queue.write_text(json.dumps({"next_id": 1, "jobs": jobs}))

    def old(self, rel="folder/a.txt", data=b"original", ts=OLD):
        p = self.src / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        self.age(ts=ts)
        return p

    def age(self, ts=OLD):
        for dp, dns, fns in os.walk(self.src, topdown=False):
            for n in dns + fns:
                os.utime(os.path.join(dp, n), (ts, ts), follow_symlinks=False)

    def manifest(self, name="folder"):
        return json.loads((self.dest / f"{name}.tar.manifest.json").read_text())

    def kept(self, name="folder"):
        return (self.src / name).is_dir() and not (self.src / name / "MOVED_TO_NAS.txt").exists()

    def after_readback(self, fn):
        real = self.m.tar_read

        def wrapped(tar):
            got = real(tar)
            fn()
            return got

        self.m.tar_read = wrapped


results = []


def run_check(name, fn):
    try:
        status, detail = fn()
        results.append((name, status, detail))
    except Exception as e:
        results.append((name, "ERROR", f"{type(e).__name__}: {e}"))


def c1a_happy_copy_and_move():
    sb = Sandbox(move=False)
    try:
        sb.old("folder/a.txt", b"hello")
        sb.old("folder/sub/empty.dat", b"")
        sb.old("folder/sub/bin.dat", os.urandom(8192))
        os.symlink("a.txt", sb.src / "folder/good_link")
        os.symlink("does_not_exist", sb.src / "folder/broken_link")
        os.symlink("sub", sb.src / "folder/dir_link")
        sb.age()
        rc = sb.m.main()
        assert rc == 0, f"copy rc={rc}"
        assert sb.kept("folder")
        man = sb.manifest("folder")
        assert man["source_removed"] is False
        assert man["entries"]["folder/good_link"] == ["link", "a.txt"]
        assert man["entries"]["folder/broken_link"] == ["link", "does_not_exist"]
        assert man["entries"]["folder/dir_link"] == ["link", "sub"]
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"hello")
        sb.old("folder/sub/empty.dat", b"")
        os.symlink("does_not_exist", sb.src / "folder/broken_link")
        sb.age()
        rc = sb.m.main()
        assert rc == 0, f"move rc={rc}"
        assert os.listdir(sb.src / "folder") == ["MOVED_TO_NAS.txt"]
        assert sb.manifest("folder")["source_removed"] is True
        return "PASS", "copy-only and move verified with nested dirs, empty/binary files, good/broken/dir symlinks"
    finally:
        sb.cleanup()


def c1b_change_between_hash_and_tar():
    sb = Sandbox(move=True)
    try:
        p = sb.old("folder/a.txt", b"before-tar")
        real_hashes = sb.m.hashes

        def mutate_after_hash(src, listing):
            want = real_hashes(src, listing)
            p.write_bytes(b"after-hash")
            os.utime(p, (OLD, OLD))
            return want

        sb.m.hashes = mutate_after_hash
        rc = sb.m.main()
        assert sb.kept("folder"), "source was not kept"
        assert p.read_bytes() == b"after-hash"
        assert not (sb.dest / "folder.tar.manifest.json").exists()
        assert any("FAILED" in s for s in sb.said), sb.said
        return "PASS", f"mismatch caught; source kept; main rc={rc}; log={sb.said[-1]!r}"
    finally:
        sb.cleanup()


def c1c_corrupt_tar_after_write():
    sb = Sandbox(move=True)
    try:
        p = sb.old("folder/a.txt", b"original")
        real_run = sb.m.subprocess.run

        def corrupt_tar(cmd, **kw):
            r = real_run(cmd, **kw)
            out = kw.get("stdout")
            if out is not None:
                out.seek(0)
                out.truncate(0)
                out.write(b"NOT A VALID TAR FILE" * 20)
            return r

        with patch.object(sb.m.subprocess, "run", corrupt_tar):
            try:
                rc = sb.m.main()
                crashed = None
            except Exception as e:
                rc = None
                crashed = f"{type(e).__name__}: {e}"
        assert sb.kept("folder") and p.read_bytes() == b"original"
        if crashed:
            return "OBSERVATION", f"source kept safely, but main() raised uncaught {crashed} (TarError not in line 259 except)"
        return "PASS", f"source kept, rc={rc}"
    finally:
        sb.cleanup()


def c1d_macos_xattr_appledouble():
    sb = Sandbox(move=True)
    try:
        p = sb.old("folder/a.txt", b"with-xattr")
        subprocess.run(["/usr/bin/xattr", "-w", "com.j7229.test", "hello", str(p)], check=True)
        sb.age()
        rc = sb.m.main()
        assert rc == 0, f"rc={rc} said={sb.said}"
        assert os.listdir(sb.src / "folder") == ["MOVED_TO_NAS.txt"], sb.said
        assert sb.manifest("folder")["source_removed"] is True
        return "PASS", "real macOS xattr -> AppleDouble ._ member skipped cleanly on read-back; move succeeded"
    finally:
        sb.cleanup()


def c1e_real_dot_underscore_file():
    sb = Sandbox(move=True)
    try:
        p = sb.old("folder/._real_file.txt", b"important")
        sb.m.main()
        assert sb.kept("folder") and p.read_bytes() == b"important"
        assert not (sb.dest / "folder.tar.manifest.json").exists()
        return "PASS", f"real ._ file fails closed (source kept, no manifest); log={sb.said[-1]!r}"
    finally:
        sb.cleanup()


def c1f_unreadable_subdir_with_master():
    sb = Sandbox(move=True)
    locked = sb.src / "folder/locked"
    try:
        sb.old("folder/a.txt", b"ok")
        sb.old("folder/locked/028_VO_MASTER.wav", b"RIFF")
        os.chmod(locked, 0o000)
        m_dry = sb.load(["--dry-run"])
        m_dry.main()
        dry_said = list(sb.said)
        m_mv = sb.load()
        rc_mv = m_mv.main()
        mv_said = list(sb.said)
        os.chmod(locked, 0o755)
        assert sb.kept("folder") and (locked / "028_VO_MASTER.wav").is_file()
        return "OBSERVATION", f"--move safely kept folder (tar failed, rc={rc_mv}, {mv_said[-1]!r}); --dry-run said {dry_said[-1]!r} (os.walk has no onerror)"
    finally:
        if locked.exists():
            os.chmod(locked, 0o755)
        sb.cleanup()


def c2a_guard2_exact_order():
    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"hello")
        trace = []
        in_guard2 = {"on": False}
        real_tar_read = sb.m.tar_read
        real_live = sb.m.live_jobs
        real_mount = sb.m.mount_dev
        real_stat = sb.m.os.stat
        real_scan = sb.m.scan

        def w_tar_read(t):
            r = real_tar_read(t)
            in_guard2["on"] = True
            return r

        def w_live():
            if in_guard2["on"]:
                trace.append("live_jobs")
            return real_live()

        def w_mount():
            if in_guard2["on"]:
                trace.append("mount_dev")
            return real_mount()

        def w_stat(p, *a, **k):
            if in_guard2["on"] and str(p).endswith("folder.tar"):
                trace.append("stat_tar")
            return real_stat(p, *a, **k)

        def w_scan(*a, **k):
            if in_guard2["on"]:
                trace.append("scan")
            return real_scan(*a, **k)

        sb.m.tar_read = w_tar_read
        sb.m.live_jobs = w_live
        sb.m.mount_dev = w_mount
        sb.m.scan = w_scan
        with patch.object(sb.m.os, "stat", w_stat):
            rc = sb.m.main()
        assert rc == 0
        expected = ["live_jobs", "scan", "mount_dev", "stat_tar", "stat_tar", "scan"]
        assert trace == expected, f"got {trace}, want {expected}"
        return "PASS", f"exact pre-removal order verified (L215-225): {trace}"
    finally:
        sb.cleanup()


def c2b_changes_between_hash_and_removal():
    cases = []
    sb = Sandbox(move=True)
    try:
        p = sb.old("folder/a.txt", b"orig")
        sb.after_readback(lambda: (p.write_bytes(b"longer-data"), os.utime(p, (OLD, OLD))))
        sb.m.main()
        assert sb.kept() and p.read_bytes() == b"longer-data" and sb.manifest()["source_removed"] is False
        cases.append("size-change")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        p = sb.old("folder/a.txt", b"orig")
        sb.after_readback(lambda: os.utime(p, (OLD + 1, OLD + 1)))
        sb.m.main()
        assert sb.kept() and sb.manifest()["source_removed"] is False
        cases.append("mtime-change")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"orig")
        q = sb.old("folder/b.txt", b"second")
        sb.after_readback(lambda: (q.unlink(), os.utime(sb.src / "folder", (OLD, OLD))))
        sb.m.main()
        assert sb.kept() and (sb.src / "folder/a.txt").exists() and sb.manifest()["source_removed"] is False
        cases.append("file-deleted")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"orig")

        def add():
            n = sb.src / "folder/extra.txt"
            n.write_bytes(b"new")
            os.utime(n, (OLD, OLD))
            os.utime(sb.src / "folder", (OLD, OLD))

        sb.after_readback(add)
        sb.m.main()
        assert sb.kept() and (sb.src / "folder/extra.txt").exists() and sb.manifest()["source_removed"] is False
        cases.append("file-added")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"orig")
        lnk = sb.src / "folder/l"
        os.symlink("a.txt", lnk)
        sb.age()

        def retarget():
            lnk.unlink()
            os.symlink("other.txt", lnk)
            os.utime(lnk, (OLD, OLD), follow_symlinks=False)
            os.utime(sb.src / "folder", (OLD, OLD))

        sb.after_readback(retarget)
        sb.m.main()
        assert sb.kept() and os.readlink(lnk) == "other.txt" and sb.manifest()["source_removed"] is False
        cases.append("symlink-retarget")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"orig")
        sb.after_readback(lambda: os.utime(sb.src / "folder", (OLD + 2, OLD + 2)))
        sb.m.main()
        assert sb.kept() and sb.manifest()["source_removed"] is False
        cases.append("dir-mtime-only")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old("folder/deep/stem_777.bin", b"orig")
        sb.after_readback(lambda: sb.set_jobs([{"id": "J9888", "status": "open", "body": "use deep/stem_777.bin"}]))
        sb.m.main()
        assert sb.kept() and sb.manifest()["source_removed"] is False
        cases.append("nested-live-job-added")
    finally:
        sb.cleanup()

    return "PASS", f"all 7 post-hash/pre-removal change variants kept source & set source_removed=False: {', '.join(cases)}"


def c2c_missing_mount_or_tar():
    checked = []
    sb = Sandbox(move=True)
    try:
        sb.old()
        real_dev = sb.m.mount_dev
        calls = [0]

        def diff_dev():
            calls[0] += 1
            return real_dev() if calls[0] == 1 else real_dev() + 99

        sb.m.mount_dev = diff_dev
        sb.m.main()
        assert sb.kept() and sb.manifest()["source_removed"] is False
        checked.append("mount-dev-changed")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old()
        sb.after_readback(lambda: os.unlink(sb.dest / "folder.tar"))
        sb.m.main()
        assert sb.kept() and sb.manifest()["source_removed"] is False
        checked.append("tar-unlinked")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old()

        def swap():
            t = sb.dest / "folder.tar"
            b = t.read_bytes()
            t.unlink()
            (sb.dest / "pad").write_bytes(b"1")
            t.write_bytes(b)

        sb.after_readback(swap)
        sb.m.main()
        assert sb.kept() and sb.manifest()["source_removed"] is False
        checked.append("tar-replaced")
    finally:
        sb.cleanup()

    return "PASS", f"all checked ({', '.join(checked)}) kept source & logged"


def c2d_tar_truncated_in_place_same_inode():
    sb = Sandbox(move=True)
    try:
        sb.old("folder/a.txt", b"original")
        sb.after_readback(lambda: os.truncate(sb.dest / "folder.tar", 0))
        sb.m.main()
        kept = sb.kept()
        tar_sz = (sb.dest / "folder.tar").stat().st_size
        if not kept:
            return "OBSERVATION", f"in-place truncate (same st_dev/st_ino, size->0) was NOT caught by tar_id=(st_dev, st_ino): tar_size={tar_sz}, source_removed={sb.manifest()['source_removed']}"
        return "PASS", "caught in-place truncate"
    finally:
        sb.cleanup()


def c3_symlinked_destinations_and_mount():
    checked = []
    sb = Sandbox(move=True)
    try:
        sb.old()
        outside = sb.base / "outside"
        outside.mkdir()
        sb.root.rmdir()
        os.symlink(outside, sb.root)
        rc = sb.m.main()
        assert rc == 1 and sb.kept() and os.listdir(outside) == []
        checked.append("symlink-root")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True, root_suffix="/")
    try:
        sb.old()
        outside = sb.base / "outside"
        outside.mkdir()
        sb.root.rmdir()
        os.symlink(outside, sb.root)
        sb.m.main()
        trail_kept = sb.kept()
        checked.append(f"symlink-root-trailing-slash(fixture-only:kept={trail_kept})")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        sb.old()
        (sb.root / "test-src").mkdir()
        os.symlink(sb.base / "nonexistent", sb.dest)
        rc = sb.m.main()
        assert rc == 1 and sb.kept()
        checked.append("broken-symlink-date")
    finally:
        sb.cleanup()

    sb = Sandbox(move=True)
    try:
        m = sb.m
        m.A.fixture_mode, m.A.src, m.A.root = False, None, m.ROOT
        real_stat = os.stat

        def run_mount(out_text, islink=False, ismount=True):
            with patch.object(m.os.path, "ismount", lambda p: ismount), \
                 patch.object(m.os.path, "islink", lambda p: islink), \
                 patch.object(m.subprocess, "check_output", lambda *a, **k: out_text), \
                 patch.object(m.os, "stat", lambda p, *a, **k: real_stat("/") if p == m.MOUNT else real_stat(p, *a, **k)):
                return m.mount_dev()

        assert run_mount("nas:/export/staging on /Volumes/nas-staging (nfs)\n") == real_stat("/").st_dev
        assert run_mount("//u@nas/staging on /Volumes/nas-staging (smbfs, nodev, nosuid, mounted by u)\n") == real_stat("/").st_dev
        for bad, islink, ismount in [
            ("smbfs-fake on /Volumes/nas-staging (apfs, local)\n", False, True),
            ("/dev/disk9 on /Volumes/nas-staging (apfs, smbfs)\n", False, True),
            ("/dev/disk9 on /Volumes/nas-staging2 (smbfs)\n", False, True),
            ("a on /Volumes/nas-staging (nfs)\nb on /Volumes/nas-staging (nfs)\n", False, True),
            ("nas:/export on /Volumes/nas-staging (nfs)\n", True, True),
            ("nas:/export on /Volumes/nas-staging (nfs)\n", False, False),
        ]:
            raised = False
            try:
                run_mount(bad, islink=islink, ismount=ismount)
            except ValueError:
                raised = True
            assert raised, f"should have rejected {bad!r} islink={islink} ismount={ismount}"
        checked.append("mount-brackets-and-spoofs")
    finally:
        sb.cleanup()

    return "PASS", ", ".join(checked)


def c4_leading_dash_names():
    sb = Sandbox(move=True)
    try:
        moved_names = ["-flagdir", "--exclude=a.txt", "normal"]
        sb.old("-flagdir/a.txt", b"d1")
        sb.old("--exclude=a.txt/a.txt", b"d2")
        sb.old("-C/a.txt", b"d3")
        sb.old("normal/-nested-dash.txt", b"d4")
        sb.old("-jobdash/a.txt", b"d5")
        sb.set_jobs([{"id": "J9555", "status": "open", "body": "keep -jobdash"}])
        rc = sb.m.main()
        assert rc == 0, f"rc={rc} said={sb.said}"
        for n in moved_names:
            assert os.listdir(sb.src / n) == ["MOVED_TO_NAS.txt"], f"{n}: {os.listdir(sb.src / n)}"
            assert sb.manifest(n)["source_removed"] is True
            with tarfile.open(sb.dest / f"{n}.tar") as t:
                members = t.getnames()
                assert any(m.endswith(".txt") for m in members), members
        assert sb.kept("-jobdash"), "-jobdash named by live job should be kept"
        assert sb.kept("-C") and (sb.src / "-C/a.txt").read_bytes() == b"d3"
        return "PASS", "leading-dash dirs (-flagdir, --exclude=a.txt), nested -file, and job-protected -jobdash handled; literal '-C' (bsdtar quirk) fails closed keeping source"
    finally:
        sb.cleanup()


def c5_masters_videos_and_live_jobs():
    sb = Sandbox(move=True)
    try:
        protected = {
            "d_wav": "d_wav/a/b/c/vo.wav",
            "d_WAV": "d_WAV/a/b/VO.WAV",
            "d_flac": "d_flac/x/stem.flac",
            "d_aif": "d_aif/x/stem.aif",
            "d_aiff": "d_aiff/x/stem.AIFF",
            "d_mp4": "d_mp4/deep/clip.mp4",
            "d_mov": "d_mov/deep/clip.mov",
            "d_mkv": "d_mkv/deep/clip.mkv",
            "d_m4v": "d_m4v/deep/clip.m4v",
            "d_mxf": "d_mxf/deep/clip.mxf",
            "d_webm": "d_webm/deep/clip.webm",
            "d_avi": "d_avi/deep/clip.avi",
            "d_prores": "d_prores/deep/clip.prores",
            "d_master_file": "d_master_file/a/b/028_Master_notes.txt",
            "d_master_dir": "d_master_dir/a/MasterCut/notes.txt",
            "d_job_open": "d_job_open/a/b/unique_open_asset.bin",
            "d_job_claimed": "d_job_claimed/a/b/J9111_render.bin",
            "d_job_blocked": "d_job_blocked/a/b/unique_blocked_asset.bin",
        }
        for rel in protected.values():
            sb.old(rel, b"data")
        sb.old("d_wav_symlink/ok.txt", b"ok")
        os.symlink("ok.txt", sb.src / "d_wav_symlink/clip.wav")
        sb.old("d_job_done/old.bin", b"done")
        sb.old("d_job_cancelled/old.bin", b"cancelled")
        sb.old("wt-J9111/a.txt", b"worktree")
        sb.age()

        sb.set_jobs([
            {"id": "J9110", "status": "open", "body": "uses unique_open_asset.bin"},
            {"id": "J9111", "status": "claimed", "body": "active work"},
            {"id": "J9112", "status": "blocked", "body": "holds a/b/unique_blocked_asset.bin"},
            {"id": "J9113", "status": "done", "body": "d_job_done"},
            {"id": "J9114", "status": "cancelled", "body": "d_job_cancelled"},
        ])
        rc = sb.m.main()
        assert rc == 0, f"rc={rc} said={sb.said}"
        for k in list(protected.keys()) + ["d_wav_symlink"]:
            assert sb.kept(k), f"{k} should have been kept!"
        assert os.listdir(sb.src / "d_job_done") == ["MOVED_TO_NAS.txt"]
        assert os.listdir(sb.src / "d_job_cancelled") == ["MOVED_TO_NAS.txt"]
        wt_kept = sb.kept("wt-J9111")
        return "PASS", f"all 19 master/video/deep-job folders kept; done/cancelled moved; note: non-prefix embedded job id 'wt-J9111' kept={wt_kept} (line 88 uses ^(J\\d+))"
    finally:
        sb.cleanup()


def c6_old_moved_to_nas_and_manifest():
    sb = Sandbox(move=True)
    try:
        r1 = b"moved long ago\narchive: /Volumes/nas-staging/old.tar\n"
        sb.old("old_receipt/MOVED_TO_NAS.txt", r1, ts=VERY_OLD)
        sb.old("old_nested/a/b/MOVED_TO_NAS.txt", r1, ts=VERY_OLD)
        sb.old("old_lower/moved_to_nas.txt", r1, ts=VERY_OLD)
        rc = sb.m.main()
        assert rc == 0
        assert (sb.src / "old_receipt/MOVED_TO_NAS.txt").read_bytes() == r1
        assert (sb.src / "old_nested/a/b/MOVED_TO_NAS.txt").read_bytes() == r1
        assert (sb.src / "old_lower/moved_to_nas.txt").read_bytes() == r1
        assert not (sb.dest.exists() and os.listdir(sb.dest))
        return "PASS", "365-day-old top-level, nested, and lowercase MOVED_TO_NAS.txt folders untouched; 0 archives created"
    finally:
        sb.cleanup()


def c7_studio_queue_and_scope():
    src_text = CANDIDATE.read_text()
    lines = src_text.splitlines()
    tree = ast.parse(src_text)
    doc_end = tree.body[0].end_lineno if (tree.body and isinstance(tree.body[0], ast.Expr)) else 0
    code_only = "\n".join(lines[doc_end:]).lower()
    for banned in ("quarantine", "lsof", "def restore"):
        assert banned not in code_only, f"found banned term {banned!r} in code"
    tests_text = CANDIDATE.with_name("test_archive_miniwork_scratch.py").read_text().lower()
    for banned in ("quarantine", "lsof", "restore"):
        assert banned not in tests_text, f"found banned term {banned!r} in tests"

    with tempfile.TemporaryDirectory(prefix="archive-fixture-") as td:
        base = Path(td).resolve()
        (base / ".archive-disposable-fixture").touch()
        fake_bin = base / "bin"
        fake_bin.mkdir()
        copy = fake_bin / "archive_miniwork_scratch.py"
        shutil.copy(CANDIDATE, copy)
        (base / "src").mkdir()
        (base / "dest").mkdir()

        spec = importlib.util.spec_from_file_location("arch_bin_probe", copy)
        m = importlib.util.module_from_spec(spec)
        args = [
            "archive",
            "--fixture-mode",
            "--src",
            str(base / "src"),
            "--root",
            str(base / "dest"),
            "--log",
            str(base / "log"),
        ]
        with patch.object(sys, "argv", args):
            spec.loader.exec_module(m)
        try:
            real_q = m.A.queue
        finally:
            m.LOG.close()

    assert real_q and os.path.isfile(real_q) and real_q.endswith(os.path.join("jobs", "queue.json")), f"unexpected queue {real_q!r}"
    return "PASS", f"{len(lines)} lines; no quarantine/lsof/restore in code or tests; simulated ~/bin studio_queue() resolved to live queue.json"


for name, fn in [
    ("1a_happy_copy_and_move", c1a_happy_copy_and_move),
    ("1b_change_between_hash_and_tar", c1b_change_between_hash_and_tar),
    ("1c_corrupt_tar_after_write", c1c_corrupt_tar_after_write),
    ("1d_macos_xattr_appledouble", c1d_macos_xattr_appledouble),
    ("1e_real_dot_underscore_file", c1e_real_dot_underscore_file),
    ("1f_unreadable_subdir_with_master", c1f_unreadable_subdir_with_master),
    ("2a_guard2_exact_order", c2a_guard2_exact_order),
    ("2b_changes_between_hash_and_removal", c2b_changes_between_hash_and_removal),
    ("2c_missing_mount_or_tar", c2c_missing_mount_or_tar),
    ("2d_tar_truncated_in_place_same_inode", c2d_tar_truncated_in_place_same_inode),
    ("3_symlinked_destinations_and_mount", c3_symlinked_destinations_and_mount),
    ("4_leading_dash_names", c4_leading_dash_names),
    ("5_masters_videos_and_live_jobs", c5_masters_videos_and_live_jobs),
    ("6_old_moved_to_nas_and_manifest", c6_old_moved_to_nas_and_manifest),
    ("7_studio_queue_and_scope", c7_studio_queue_and_scope),
]:
    run_check(name, fn)

for name, status, detail in results:
    print(f"[{status}] {name}: {detail}")
errors = [r for r in results if r[1] == "ERROR"]
sys.exit(1 if errors else 0)
