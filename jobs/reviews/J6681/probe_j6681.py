"""Independent adversarial regression probes for PR #2191 (0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55).

All probes run exclusively on disposable temporary repositories and never modify live data.
Usage:
  python3 jobs/reviews/J6681/probe_j6681.py --candidate <detached-pr2191-worktree> \
      --content-ops 07_Content-Ops --live-queue jobs/queue.json
"""
import argparse
import json
import pathlib
import subprocess
import sys
import tempfile
from unittest.mock import patch


def make_env(metadata):
    case = metadata.MetadataGit()
    case.setUp()
    return case


def seed_repo(case, studio, git_identity, record, rows=None, spend_ledger=False):
    if rows is None:
        rows = [
            record(1, status="done", stamp="2026-10-01T00:00Z"),
            record(2, status="done", stamp="2026-11-01T00:00Z"),
            record(3, status="open", stamp="2026-12-20T00:00Z"),
        ]
    before = {"next_id": max(int(r["id"][1:]) for r in rows) + 1, "jobs": rows}
    case.queue.write_text(json.dumps(before, indent=2, ensure_ascii=False) + "\n")
    if spend_ledger:
        p = case.work / studio.SPEND_LEDGER
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('{"at": "2026-12-21T00:00:00Z", "kind": "record", "pool": "flow", "left": 100}\n')
    case.git(case.work, "add", ".")
    case.git(case.work, "commit", "-qm", "seed fixture")
    case.git(case.work, "push", "-q", "origin", "main")
    return before


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate", type=pathlib.Path, required=True, help="Detached checkout of PR #2191 head")
    ap.add_argument("--content-ops", type=pathlib.Path, default=pathlib.Path("07_Content-Ops"),
                    help="Path to 07_Content-Ops with node_modules for tsx probe")
    ap.add_argument("--live-queue", type=pathlib.Path, default=pathlib.Path("jobs/queue.json"),
                    help="Read-only queue file for board jobStates size & scrub parity check")
    args = ap.parse_args()

    candidate = args.candidate.resolve()
    content_ops = args.content_ops.resolve()
    live_queue = args.live_queue.resolve()
    sys.path.insert(0, str(candidate / "scripts"))

    import git_identity
    import jobs
    import kanban_snapshot as board
    import queue_store as store
    import studio
    import test_metadata_git as metadata
    from test_queue_store import AT, record

    results = []

    # Probe 1 (F1): Non-queue recovery at all_archives -> dedup commit failure -> deadlock
    case = make_env(metadata)
    try:
        seed_repo(case, studio, git_identity, record)
        orig = store.atomic_write

        def stop_before_queue(path, text):
            if pathlib.Path(path) == case.queue:
                raise RuntimeError("interrupted after archives")
            orig(path, text)

        with patch.object(store, "atomic_write", side_effect=stop_before_queue):
            try:
                store.compact(case.queue, AT, True)
            except RuntimeError:
                pass
        err1 = case.run_metadata("studio")
        remote_queue = json.loads(case.git(case.remote, "show", "main:jobs/queue.json"))
        remote_tree = case.git(case.remote, "ls-tree", "-r", "--name-only", "main").splitlines()
        dup_ids = [j["id"] for j in remote_queue["jobs"] if j["id"] in ("J0001", "J0002")]

        def archive_write():
            before_bytes = case.queue.read_bytes()
            rep = store.compact(case.queue, AT, apply=True)
            paths = ([case.queue] if case.queue.read_bytes() != before_bytes else [])
            paths += [pathlib.Path(p) for p in rep["files"]]
            return rep, None, paths

        real_git = studio.git

        def fail_commit(*a):
            if a[0] == "commit":
                return subprocess.CompletedProcess(a, 1, "", "injected commit fail")
            return real_git(*a)

        with patch.object(studio, "git", side_effect=fail_commit):
            _, err2 = studio.git_transaction(archive_write, "jobs: archive old closed jobs")
        status_after = case.git(case.work, "status", "--porcelain")
        err3_jobs = case.run_metadata("jobs")
        _, err3_archive = studio.git_transaction(archive_write, "jobs: archive retry")
        results.append({
            "probe": "1_non_queue_recovery_then_dedup_commit_fail",
            "studio_recovery_err": err1,
            "remote_has_archives": any("jobs/archive/" in f for f in remote_tree),
            "dup_ids_still_in_remote_active_queue": dup_ids,
            "dedup_commit_fail_err": err2,
            "status_after_fail": status_after,
            "subsequent_jobs_write_err": err3_jobs,
            "subsequent_archive_retry_err": err3_archive,
            "deadlocked": (err3_jobs is not None and err3_archive is not None),
        })
    finally:
        case.doCleanups()

    # Probe 2 (F2): Pending archive recovery on stale HEAD + remote adds J0004
    case = make_env(metadata)
    try:
        seed_repo(case, studio, git_identity, record)
        store.compact(case.queue, AT, True)
        other = case.work.parent / "other_clone"
        subprocess.run(["git", "clone", "-q", "-b", "main", str(case.remote), str(other)], check=True)
        case.git(other, "config", "user.email", git_identity.ROLE)
        case.git(other, "config", "user.name", "Other")
        oq = other / "jobs" / "queue.json"
        od = json.loads(oq.read_text())
        od["jobs"].append(record(4, status="open", stamp="2026-12-22T01:00Z"))
        od["next_id"] = 5
        oq.write_text(json.dumps(od, indent=2, ensure_ascii=False) + "\n")
        case.git(other, "add", "jobs/queue.json")
        case.git(other, "commit", "-qm", "other adds J0004")
        case.git(other, "push", "-q", "origin", "main")

        def touch_j0004(data):
            j = jobs.find(data, "J0004")
            if not j:
                return None, "no J0004", []
            j["status"] = "done"
            return j, None, []

        _, err = jobs.with_git(touch_j0004, "jobs: done J0004 by codex")
        results.append({
            "probe": "2_stale_head_recovery_remote_new_job",
            "err": err,
            "still_dirty": bool(case.git(case.work, "status", "--porcelain")),
            "failed_without_retry": err == "no J0004",
        })
    finally:
        case.doCleanups()

    # Probe 3 (F4): Pending archive recovery + modified ai_spend/ledger.jsonl
    case = make_env(metadata)
    try:
        seed_repo(case, studio, git_identity, record, spend_ledger=True)
        store.compact(case.queue, AT, True)
        with (case.work / studio.SPEND_LEDGER).open("a") as fh:
            fh.write('{"at": "2026-12-22T01:00:00Z", "kind": "spend", "pool": "flow", "amount": 5}\n')
        err = case.run_metadata("jobs")
        results.append({
            "probe": "3_spend_ledger_plus_interrupted_archive",
            "err": err,
            "deadlocked": err is not None,
        })
    finally:
        case.doCleanups()

    # Probe 4 (F5): Spurious empty archive file accepted and committed
    case = make_env(metadata)
    try:
        seed_repo(case, studio, git_identity, record)
        store.compact(case.queue, AT, True)
        spurious = case.work / "jobs/archive/queue_2026-09.json"
        spurious.write_text(json.dumps({"version": 1, "jobs": []}, indent=2, ensure_ascii=False) + "\n")
        err = case.run_metadata("jobs")
        remote_tree = case.git(case.remote, "ls-tree", "-r", "--name-only", "main").splitlines()
        results.append({
            "probe": "4_empty_spurious_archive_accepted",
            "err": err,
            "spurious_empty_archive_committed_to_main": "jobs/archive/queue_2026-09.json" in remote_tree,
        })
    finally:
        case.doCleanups()

    # Probe 5 (F1 variant): No-op jobs.with_git commits archive without rewriting queue.json
    case = make_env(metadata)
    try:
        seed_repo(case, studio, git_identity, record)
        orig = store.atomic_write

        def stop_after_first(path, text):
            if pathlib.Path(path).name == "queue_2026-11.json":
                raise RuntimeError("interrupted after first month")
            orig(path, text)

        with patch.object(store, "atomic_write", side_effect=stop_after_first):
            try:
                store.compact(case.queue, AT, True)
            except RuntimeError:
                pass
        _, err = jobs.with_git(lambda d: ("no changes", None, []), "jobs: reconcile by relay")
        remote_queue = json.loads(case.git(case.remote, "show", "main:jobs/queue.json"))
        remote_tree = case.git(case.remote, "ls-tree", "-r", "--name-only", "main").splitlines()
        results.append({
            "probe": "5_jobs_noop_recovery_commits_duplicates",
            "err": err,
            "remote_archives": [f for f in remote_tree if f.startswith("jobs/archive/")],
            "j0001_still_in_remote_active_queue": any(j["id"] == "J0001" for j in remote_queue["jobs"]),
        })
    finally:
        case.doCleanups()

    # Probe 6 (positive control): Appending to an already-committed monthly archive recovers cleanly
    case = make_env(metadata)
    try:
        rows = [
            record(1, status="done", stamp="2026-10-01T00:00Z"),
            record(2, status="done", stamp="2026-10-15T00:00Z"),
            record(3, status="open", stamp="2026-12-20T00:00Z", ref="J0002"),
        ]
        seed_repo(case, studio, git_identity, record, rows=rows)

        def archive_write():
            before_bytes = case.queue.read_bytes()
            rep = store.compact(case.queue, AT, apply=True)
            paths = ([case.queue] if case.queue.read_bytes() != before_bytes else [])
            paths += [pathlib.Path(p) for p in rep["files"]]
            return rep, None, paths

        _, err1 = studio.git_transaction(archive_write, "jobs: archive 1")

        def close_j3(d):
            j = jobs.find(d, "J0003")
            j["status"] = "done"
            j["history"].append({"at": "2026-12-22T00:00Z", "by": "codex", "what": "done"})
            return j, None, []

        _, err2 = jobs.with_git(close_j3, "jobs: done J0003")
        orig = store.atomic_write

        def stop_before_queue(path, text):
            if pathlib.Path(path) == case.queue:
                raise RuntimeError("interrupted after appending to existing month")
            orig(path, text)

        with patch.object(store, "atomic_write", side_effect=stop_before_queue):
            try:
                store.compact(case.queue, AT, True)
            except RuntimeError:
                pass
        err3 = case.run_metadata("jobs")
        dest = case.work.parent / "fresh_clone_p6"
        subprocess.run(["git", "clone", "-qb", "main", str(case.remote), str(dest)], check=True)
        loaded = store.load(dest / "jobs/queue.json")
        arch_rows = json.loads((dest / "jobs/archive/queue_2026-10.json").read_text())["jobs"]
        results.append({
            "probe": "6_existing_archive_append_recovery",
            "err1": err1,
            "err2": err2,
            "err3": err3,
            "oct_archive_ids": [r["id"] for r in arch_rows],
            "total_loaded": len(loaded["jobs"]),
        })
    finally:
        case.doCleanups()

    # Probe 7 (F3): field-order-dispatch.ts re-queues archived completed reads
    with tempfile.TemporaryDirectory(prefix="J6681-ww2-") as tmp:
        root = pathlib.Path(tmp)
        qpath = root / "jobs/queue.json"
        qpath.parent.mkdir(parents=True)
        rows = [
            {**record(3680, status="done", stamp="2026-11-25T07:02Z"),
             "title": "Field Order History analytics read ek9F61FVYqY 48h"},
            {**record(3681, status="done", stamp="2026-11-25T09:04Z"),
             "title": "Field Order History rules review ek9F61FVYqY 48h"},
            {**record(4179, status="done", stamp="2026-11-30T09:47Z"),
             "title": "Field Order History analytics read ek9F61FVYqY 7d"},
            {**record(4180, status="done", stamp="2026-11-30T07:00Z"),
             "title": "Field Order History rules review ek9F61FVYqY 7d"},
        ]
        qpath.write_text(json.dumps({"next_id": 4181, "jobs": rows}, indent=2) + "\n")
        script = f"""
import {{ dispatchReads }} from '{candidate}/07_Content-Ops/scripts/field-order-dispatch';
const snap = {{
  channel: 'ww2',
  channelId: 'UC1234567890123456789012',
  takenAt: '2026-12-22T06:00:00Z',
  videos: [{{ id: 'ek9F61FVYqY', title: 'Test WW2 Film', privacy: 'public', format: 'long', publishedAt: '2026-11-23T00:00:00Z' }}],
}};
const now = new Date('2026-12-22T12:00:00Z');
const created = dispatchReads(snap as any, {json.dumps(str(root))}, now, () => Buffer.from(''));
console.log(JSON.stringify(created));
"""

        def run_ts():
            p = subprocess.run(
                ["npx", "tsx", "-e", script],
                cwd=str(content_ops),
                capture_output=True, text=True, check=True,
            )
            return json.loads(p.stdout.strip())

        before_created = run_ts()
        rep = store.compact(qpath, AT, apply=True)
        after_created = run_ts()
        results.append({
            "probe": "7_field_order_dispatch_after_archive",
            "eligible_archived": rep["eligible"],
            "created_before_archive": before_created,
            "created_after_archive": after_created,
            "requeued_completed_reads": [t for t in after_created if t not in before_created],
        })

    # Probe 8 (F6): Read-only jobStates size growth and scrub parity
    if live_queue.is_file():
        raw = live_queue.read_text()
        data = json.loads(raw)
        old_states = {j["id"]: {"status": j.get("status", ""), "by": j.get("by", ""),
                                "at": (j.get("history") or [{}])[-1].get("at", "")} for j in data["jobs"]}
        new_states = board.job_state_records(data["jobs"])
        old_bytes = len(json.dumps(old_states, ensure_ascii=False).encode())
        new_bytes = len(json.dumps(new_states, ensure_ascii=False).encode())
        results.append({
            "probe": "8_real_queue_board_size_and_scrub",
            "job_count": len(data["jobs"]),
            "old_jobStates_bytes": old_bytes,
            "new_jobStates_bytes": new_bytes,
            "jobStates_delta_bytes": new_bytes - old_bytes,
            "live_queue_changed_by_scrub": (jobs.scrub(raw) != raw),
        })

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
