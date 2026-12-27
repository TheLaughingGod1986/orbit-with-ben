"""Independent disposable-fixture counterexamples for PR #2333 at
88b55fef9ad11cafebcbc6d9650fbc08ddf3b8f7 (J7211 non-producer review).

Usage:
    python3 reproduce_j7211_counterexamples.py /path/to/candidate/scripts

Uses only disposable temporary directories (respecting TMPDIR).
Does not touch the NAS, production sources, installed scripts, or launchd.
Exits 0 when every counterexample reproduces as documented.
"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch


def load_candidate(scripts_dir: Path, base: Path, move: bool = True):
    src = base / "src"
    root = base / "dest"
    src.mkdir(parents=True, exist_ok=True)
    root.mkdir(parents=True, exist_ok=True)
    (base / ".archive-disposable-fixture").touch()
    queue = base / "queue.json"
    queue.write_text('{"jobs": []}')
    args = [
        "archive",
        "--fixture-mode",
        "--src", str(src),
        "--root", str(root),
        "--queue", str(queue),
        "--log", str(base / "log"),
    ]
    if move:
        args.append("--move")
    spec = importlib.util.spec_from_file_location(
        f"candidate_{base.name}", scripts_dir / "archive_miniwork_scratch.py"
    )
    mod = importlib.util.module_from_spec(spec)
    with patch.object(sys, "argv", args):
        spec.loader.exec_module(mod)
    mod.say = lambda msg: None
    dest = root / "test-src" / mod.TODAY
    return mod, src, root, dest, queue


def make_old(src: Path, rel: str = "folder/a", content: bytes = b"original", days: float = 10) -> Path:
    p = src / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(content)
    stamp = time.time() - days * 86400
    cur = p
    while cur != src and cur != cur.parent:
        os.utime(cur, (stamp, stamp))
        cur = cur.parent
    return p


def run_all(scripts_dir: Path) -> list[tuple[str, bool, str]]:
    results = []
    with tempfile.TemporaryDirectory(prefix="archive-fixture-") as td:
        top = Path(td)

        def case_dir(name: str) -> Path:
            # Destination identity requires parent.name.startswith("archive-fixture-")
            d = Path(tempfile.mkdtemp(prefix=f"archive-fixture-{name}-", dir=top))
            return d

        # 1. Final queue race between live_job_text() and shutil.rmtree()
        d = case_dir("queue-race")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"important-work")
            real_tar_manifest = m.tar_manifest
            calls = {"n": 0}
            def inject_job_on_second_tar_read(tar):
                calls["n"] += 1
                got = real_tar_manifest(tar)
                if calls["n"] == 2:
                    # During quarantine_and_remove's tar re-read (after line 346 live_job_text)
                    queue.write_text(json.dumps({
                        "jobs": [{"id": "J9999", "status": "open", "body": f"needs {p.parent}"}]
                    }))
                return got
            m.tar_manifest = inject_job_on_second_tar_read
            rc = m.main()
            repro = (rc == 0) and (not p.exists()) and (src / "folder" / "MOVED_TO_NAS.txt").exists()
            results.append((
                "1_final_queue_race_deletes_job_protected_folder",
                repro,
                f"rc={rc} source_exists={p.exists()} receipt_exists={(src / 'folder' / 'MOVED_TO_NAS.txt').exists()}"
            ))
        finally:
            m.log.close()

        # 2. Same-user write into 0700 quarantine between hash_manifest and second lsof
        d = case_dir("quarantine-write-mid")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            real_tar_manifest = m.tar_manifest
            calls = {"n": 0}
            def same_user_write_into_quarantine(tar):
                calls["n"] += 1
                got = real_tar_manifest(tar)
                if calls["n"] == 2:
                    # Same-user process lists src, traverses 0700 quarantine dir, writes & closes
                    qdirs = [x for x in src.iterdir() if x.name.startswith(".archive-quarantine-")]
                    assert len(qdirs) == 1
                    (qdirs[0] / "folder" / "a").write_bytes(b"unarchived-same-user-update")
                    (qdirs[0] / "folder" / "new_unarchived.bin").write_bytes(b"lost-file")
                return got
            m.tar_manifest = same_user_write_into_quarantine
            rc = m.main()
            tar_entries = real_tar_manifest(str(dest / "folder.tar"))
            repro = (
                rc == 0
                and not p.exists()
                and "folder/new_unarchived.bin" not in tar_entries
                and (src / "folder" / "MOVED_TO_NAS.txt").exists()
            )
            results.append((
                "2_same_user_quarantine_write_between_rehash_and_rmtree",
                repro,
                f"rc={rc} source_exists={p.exists()} new_file_in_tar={'folder/new_unarchived.bin' in tar_entries}"
            ))
        finally:
            m.log.close()

        # 3. Same-user write into 0700 quarantine after second lsof and before rmtree
        d = case_dir("quarantine-write-late")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            real_open_handles = m.open_handles
            calls = {"n": 0}
            def write_right_after_second_lsof(qpath):
                calls["n"] += 1
                res = real_open_handles(qpath)
                if calls["n"] == 2:
                    (Path(qpath) / "folder" / "after_lsof.txt").write_bytes(b"written-after-last-lsof")
                return res
            m.open_handles = write_right_after_second_lsof
            rc = m.main()
            repro = (rc == 0) and (not p.exists()) and (not (src / "folder" / "after_lsof.txt").exists())
            results.append((
                "3_same_user_quarantine_write_after_second_lsof",
                repro,
                f"rc={rc} source_exists={p.exists()} receipt_exists={(src / 'folder' / 'MOVED_TO_NAS.txt').exists()}"
            ))
        finally:
            m.log.close()

        # 4a. Real macOS lsof fail-open on unreadable subdir containing an active open file handle
        d = case_dir("lsof-fail-open-chmod000")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            probe_dir = d / "probe"
            locked = probe_dir / "locked"
            locked.mkdir(parents=True)
            secret = locked / "active.txt"
            secret.write_bytes(b"open-right-now")
            fh = open(secret, "rb")
            os.chmod(locked, 0o000)
            try:
                raw = subprocess.run(
                    ["/usr/sbin/lsof", "-n", "-P", "+D", str(probe_dir)],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
                )
                candidate_says_open = m.open_handles(str(probe_dir))
                missing_says_open = m.open_handles(str(d / "does-not-exist"))
                repro = (
                    raw.returncode == 1
                    and raw.stdout.strip() == ""
                    and "Permission denied" in raw.stderr
                    and candidate_says_open is False
                    and missing_says_open is False
                )
                results.append((
                    "4a_real_lsof_fail_open_on_stderr_and_hidden_open_handle",
                    repro,
                    f"lsof_rc={raw.returncode} stdout_empty={not raw.stdout.strip()} "
                    f"stderr_has_perm_denied={'Permission denied' in raw.stderr} "
                    f"open_handles_locked={candidate_says_open} open_handles_missing={missing_says_open}"
                ))
            finally:
                os.chmod(locked, 0o700)
                fh.close()
        finally:
            m.log.close()

        # 4b. Unprivileged lsof visibility probe (same-UID only; cannot observe root/daemon processes)
        raw_all = subprocess.run(
            ["/usr/sbin/lsof", "-n", "-P"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True
        )
        seen_users = sorted({line.split()[2] for line in raw_all.stdout.splitlines()[1:] if len(line.split()) >= 3})
        ps_users = sorted({
            line.strip()
            for line in subprocess.check_output(["/bin/ps", "-eo", "user="], text=True).splitlines()
            if line.strip()
        })
        unseen_system_users = [u for u in ps_users if u not in seen_users]
        repro_vis = (len(seen_users) == 1) and (len(unseen_system_users) > 0)
        results.append((
            "4b_unprivileged_lsof_partial_visibility_other_uids_invisible",
            repro_vis,
            f"lsof_visible_uid_count={len(seen_users)} ps_other_uid_count={len(unseen_system_users)}"
        ))

        # 5. Mount loss after quarantine_and_remove's destination_identity() check still deletes source
        d = case_dir("mount-loss-late")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            real_dest_id = m.destination_identity
            real_open_handles = m.open_handles
            mount_lost = {"lost": False}
            lsof_calls = {"n": 0}
            def guarded_dest_id():
                if mount_lost["lost"]:
                    raise ValueError("mount vanished")
                return real_dest_id()
            def drop_mount_during_second_lsof(qpath):
                lsof_calls["n"] += 1
                res = real_open_handles(qpath)
                if lsof_calls["n"] == 2:
                    mount_lost["lost"] = True
                return res
            m.destination_identity = guarded_dest_id
            m.open_handles = drop_mount_during_second_lsof
            rc = m.main()
            repro = (rc == 0) and mount_lost["lost"] and (not p.exists())
            results.append((
                "5_mount_loss_after_pre_removal_check_still_deletes",
                repro,
                f"rc={rc} mount_lost={mount_lost['lost']} source_exists={p.exists()}"
            ))
        finally:
            m.log.close()

        # 6. Archive deleted/corrupted after tar_manifest() and before rmtree still deletes source
        d = case_dir("archive-gone-late")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            real_open_handles = m.open_handles
            calls = {"n": 0}
            def unlink_archive_during_second_lsof(qpath):
                calls["n"] += 1
                res = real_open_handles(qpath)
                if calls["n"] == 2:
                    (dest / "folder.tar").unlink()
                return res
            m.open_handles = unlink_archive_during_second_lsof
            rc = m.main()
            repro = (rc == 0) and (not p.exists()) and (not (dest / "folder.tar").exists())
            results.append((
                "6_archive_deleted_after_reread_still_deletes_source",
                repro,
                f"rc={rc} source_exists={p.exists()} archive_exists={(dest / 'folder.tar').exists()}"
            ))
        finally:
            m.log.close()

        # 7. Symlinked subdirectory under destination root writes archive off-mount and deletes source
        d = case_dir("dest-subdir-symlink")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            off_mount = Path(tempfile.mkdtemp(prefix="off-mount-local-", dir=top))
            dest.parent.mkdir(parents=True, exist_ok=True)
            os.symlink(off_mount, dest)
            rc = m.main()
            repro = (
                rc == 0
                and not p.exists()
                and (off_mount / "folder.tar").is_file()
                and (off_mount / "folder.tar.manifest.json").is_file()
            )
            results.append((
                "7_symlinked_dest_subdir_writes_off_mount_and_deletes_source",
                repro,
                f"rc={rc} source_exists={p.exists()} tar_in_off_mount={(off_mount / 'folder.tar').is_file()}"
            ))
        finally:
            m.log.close()

        # 8a. restore() TOCTOU race overwrites a writer's newly created empty directory inode
        d = case_dir("restore-empty-dir-overwrite")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            orig = src / "folder"
            qdir = src / ".archive-quarantine-test-1"
            qdir.mkdir(mode=0o700)
            held = qdir / "folder"
            os.rename(orig, held)
            # Race between os.path.lexists(orig) and os.rename(held, orig):
            # writer creates empty dir at orig and opens a dirfd to it.
            real_lexists = m.os.path.lexists
            writer_info = {}
            def race_lexists(path):
                res = real_lexists(path)
                if path == str(orig) and not res:
                    os.mkdir(orig)
                    writer_info["ino"] = os.stat(orig).st_ino
                    writer_info["fd"] = os.open(orig, os.O_RDONLY)
                return res
            m.os.path.lexists = race_lexists
            try:
                m.restore(str(qdir), "folder", str(orig))
                # Writer's open dirfd was unlinked out from under it when restore() overwrote orig
                writer_create_enoent = False
                try:
                    wfd = os.open("writer_file.txt", os.O_WRONLY | os.O_CREAT, 0o600, dir_fd=writer_info["fd"])
                    os.close(wfd)
                except FileNotFoundError:
                    writer_create_enoent = True
                restored_ino = os.stat(orig).st_ino
                repro = (
                    restored_ino != writer_info["ino"]
                    and writer_create_enoent
                    and not (orig / "writer_file.txt").exists()
                    and (orig / "a").read_bytes() == b"original"
                )
                results.append((
                    "8a_restore_toctou_overwrites_writer_empty_dir_inode",
                    repro,
                    f"writer_ino={writer_info['ino']} restored_ino={restored_ino} "
                    f"writer_dirfd_create_enoent={writer_create_enoent}"
                ))
            finally:
                m.os.path.lexists = real_lexists
                if "fd" in writer_info:
                    os.close(writer_info["fd"])
        finally:
            m.log.close()

        # 8b. restore() TOCTOU race with non-empty recreated dir raises uncaught OSError and aborts run
        d = case_dir("restore-nonempty-crash")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            p = make_old(src, "folder/a", b"original")
            orig = src / "folder"
            # Force pre-removal failure so restore() is invoked, and race orig creation inside lexists
            m.open_handles = lambda qpath: True
            real_lexists = m.os.path.lexists
            def race_nonempty(path):
                res = real_lexists(path)
                if path == str(orig) and not res:
                    orig.mkdir()
                    (orig / "writer.txt").write_bytes(b"active-writer")
                return res
            m.os.path.lexists = race_nonempty
            try:
                rc = m.main()
            finally:
                m.os.path.lexists = real_lexists
            qdirs = [x for x in src.iterdir() if x.name.startswith(".archive-quarantine-")]
            repro = (rc == 1) and len(qdirs) == 1 and (orig / "writer.txt").read_bytes() == b"active-writer"
            results.append((
                "8b_restore_toctou_nonempty_crashes_run_and_orphans_quarantine",
                repro,
                f"rc={rc} orphan_quarantines={len(qdirs)}"
            ))
        finally:
            m.log.close()

        # 9a. Aged MOVED_TO_NAS.txt receipt folder is re-archived and its original receipt overwritten!
        d = case_dir("aged-receipt-clobber")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            make_old(src, "folder/a", b"original-payload")
            rc1 = m.main()
            receipt_path = src / "folder" / "MOVED_TO_NAS.txt"
            orig_receipt = receipt_path.read_text()
            orig_manifest = json.loads((dest / "folder.tar.manifest.json").read_text())
            # Simulate 5 days passing: receipt ages past cutoff and TODAY advances
            old_stamp = time.time() - 5 * 86400
            os.utime(receipt_path, (old_stamp, old_stamp))
            os.utime(receipt_path.parent, (old_stamp, old_stamp))
            m.TODAY = "2099-01-05"
            rc2 = m.main()
            new_receipt = receipt_path.read_text()
            new_tar = root / "test-src" / "2099-01-05" / "folder.tar"
            repro = (
                rc1 == 0
                and rc2 == 0
                and new_tar.is_file()
                and new_receipt != orig_receipt
                and "2099-01-05/folder.tar" in new_receipt
                and orig_manifest.get("source_retained") is True
            )
            results.append((
                "9a_aged_receipt_folder_rearchived_destroying_original_pointer_and_manifest_inaccurate",
                repro,
                f"rc1={rc1} rc2={rc2} second_tar_created={new_tar.is_file()} "
                f"receipt_overwritten={new_receipt != orig_receipt} "
                f"manifest_claims_source_retained={orig_manifest.get('source_retained')}"
            ))
        finally:
            m.log.close()

        # 9b. write_receipt() intermediate symlink race writes receipt outside src
        d = case_dir("receipt-symlink-escape")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            outside = Path(tempfile.mkdtemp(prefix="outside-target-", dir=top))
            orig = src / "folder"
            real_mkdir = m.os.mkdir
            def swap_orig_to_symlink(path, *a, **k):
                real_mkdir(path, *a, **k)
                if path == str(orig):
                    os.rmdir(path)
                    os.symlink(outside, path)
            m.os.mkdir = swap_orig_to_symlink
            try:
                m.write_receipt(str(src), "folder", str(dest / "folder.tar"), {"folder/a": ("file", "0"*64)})
            finally:
                m.os.mkdir = real_mkdir
            escaped = (outside / "MOVED_TO_NAS.txt").is_file()
            results.append((
                "9b_write_receipt_intermediate_symlink_escapes_src",
                escaped,
                f"receipt_written_outside_src={escaped}"
            ))
        finally:
            m.log.close()

        # 10. Static/guard gaps: leading-dash folder name, non-video master, nested job-named file
        d = case_dir("guards-and-dash")
        m, src, root, dest, queue = load_candidate(scripts_dir, d, move=True)
        try:
            dash_p = make_old(src, "-flagdir/a", b"dash-data")
            wav_master = make_old(src, "audio_job/028_VO_MASTER.wav", b"RIFF-audio-master")
            nested_job = make_old(src, "batch_dir/J9999_active_stem.bin", b"active-job-asset")
            queue.write_text(json.dumps({
                "jobs": [{"id": "J9999", "status": "open", "body": "uses J9999_active_stem.bin"}]
            }))
            rc = m.main()
            dash_failed = dash_p.exists() and not (dest / "-flagdir.tar.manifest.json").exists()
            wav_removed = not wav_master.exists()
            nested_removed = not nested_job.exists()
            repro = (rc == 0) and dash_failed and wav_removed and nested_removed
            results.append((
                "10_tar_leading_dash_and_nonvideo_master_and_nested_job_gaps",
                repro,
                f"rc={rc} dash_tar_failed={dash_failed} wav_master_removed={wav_removed} "
                f"nested_job_file_removed={nested_removed}"
            ))
        finally:
            m.log.close()

    return results


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 reproduce_j7211_counterexamples.py /path/to/candidate/scripts")
    scripts = Path(sys.argv[1]).resolve()
    rows = run_all(scripts)
    for name, ok, detail in rows:
        print(f"[{'REPRODUCED' if ok else 'NOT_REPRODUCED'}] {name}: {detail}")
    failed = [name for name, ok, _ in rows if not ok]
    assert not failed, f"Counterexamples did not reproduce: {failed}"
    print(f"\nAll {len(rows)} independent counterexamples reproduced against disposable fixtures only.")
