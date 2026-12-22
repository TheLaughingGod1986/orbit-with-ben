"""Rehearse compaction and measure local write+git commit latency on disposable copies.

No network, relay, board publication, live queue changes, or history rewrite.
"""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import statistics
import subprocess
import tempfile
import time
from unittest.mock import patch

import git_identity
import jobs
import kanban_snapshot as board
import queue_store


def command(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], check=True, capture_output=True, text=True).stdout.strip()


def board_view(data, at):
    rows = data['jobs']
    with patch.object(jobs.chief_relay, 'current_execution', return_value={}):
        return {'markdown': jobs.render(data, at),
                'states': board.job_state_records(rows),
                'done': board.completed_jobs(rows, at), 'day': board.day_numbers(rows, at),
                'week': board.week_numbers(rows, at),
                'live': [j for j in rows if j['status'] in queue_store.LIVE]}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--queue', type=pathlib.Path, default=jobs.QUEUE)
    ap.add_argument('--out', type=pathlib.Path, required=True)
    args = ap.parse_args()
    at = dt.datetime.now(dt.timezone.utc)
    raw = args.queue.read_bytes()
    before = json.loads(raw)
    result = {'measured_at': at.isoformat(), 'input_sha256': hashlib.sha256(raw).hexdigest(),
              'jobs_before': len(before['jobs']), 'queue_bytes_before': len(raw), 'samples': 3}
    with tempfile.TemporaryDirectory(prefix='J6667-measure-') as scratch:
        root = pathlib.Path(scratch)
        base = root / 'before/jobs/queue.json'
        after = root / 'after/jobs/queue.json'
        for path in (base, after):
            path.parent.mkdir(parents=True)
            path.write_bytes(raw)
        result['archive'] = queue_store.compact(after, at, True)
        # Do not retain local paths or raw job contents in evidence.
        result['archive']['files'] = [pathlib.Path(p).name for p in result['archive']['files']]
        merged = queue_store.load(after)
        assert merged == before, 'complete queue records changed'
        assert board_view(before, at) == board_view(merged, at), 'board changed'
        result['all_records_identical'] = result['board_view_identical'] = True
        result['jobs_active_after'] = len(json.loads(after.read_text())['jobs'])
        result['queue_bytes_after'] = after.stat().st_size
        for label, path in [('before', base), ('after', after)]:
            repo = path.parents[1]
            command(repo, 'init', '-q')
            command(repo, 'config', 'user.name', 'Studio')
            command(repo, 'config', 'user.email', git_identity.ROLE)
            command(repo, 'add', '.')
            command(repo, 'commit', '-qm', 'baseline')
            writes, transactions = [], []
            for n in range(result['samples']):
                # Same real job progress edit; includes full load, archive validation,
                # JSON writing and a local commit, but excludes network variability.
                start = time.perf_counter()
                data = jobs.load(path)
                target = next(j for j in data['jobs'] if j['status'] in queue_store.LIVE)
                target.setdefault('history', []).append({'at': at.isoformat(), 'by': 'codex', 'what': f'benchmark {n}'})
                data_before = time.perf_counter()
                jobs.save(data, path)
                writes.append(time.perf_counter()-data_before)
                command(repo, 'add', 'jobs/queue.json')
                command(repo, 'commit', '-qm', 'queue update')
                transactions.append(time.perf_counter()-start)
            result[label] = {'write_seconds': writes, 'load_write_local_commit_seconds': transactions,
                             'median_write_seconds': statistics.median(writes),
                             'median_load_write_local_commit_seconds': statistics.median(transactions)}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
