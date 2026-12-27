#!/usr/bin/env python3
"""Read-only model trial summary. Missing historic durations remain unknown.

python3 scripts/model_trial_report.py --runs ~/_desk/state/chief/runs.jsonl --queue jobs/queue.json [--as-of ...]
Reopened/corrected counts are observed history signals, not inferred quality verdicts.
runs.jsonl records Mini relay runs only (chief_relay.py); MacBook worker runs are not in it.
"""
import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import queue_store  # noqa: E402

WINDOW = dt.timedelta(days=2)
# J7200: structured events only. jobs.py reopen writes "reopened" or "reopened: <note>"; a correction note leads
# with the word. Relay auto-releases of a date hold, pin-outage walk-ons, progress and done: notes do not count.
REOPEN = re.compile(r"reopened(:|$)")
CORRECTION = re.compile(r"(correct|corrected|correction)\b", re.I)
AUTO_REOPEN = "(release-at-time hold)"


def stamp(value):
    return dt.datetime.fromisoformat(value.replace('Z', '+00:00'))


def minute_precision(value):
    """jobs.py history stamps are YYYY-MM-DDTHH:MMZ (no seconds)."""
    return len(value.replace('Z', '').replace('+00:00', '')) <= 16


def follow_up_event(h):
    what = str(h.get('what') or '').strip()
    if REOPEN.match(what):
        return AUTO_REOPEN not in what
    return bool(CORRECTION.match(what))


def in_window(at, start):
    when = stamp(at)
    base = start.replace(second=0, microsecond=0) if minute_precision(at) else start
    return dt.timedelta(0) <= when - base <= WINDOW


def summarize(runs, jobs, as_of=None):
    as_of = as_of or dt.datetime.now(dt.timezone.utc)
    by_id = {j['id']: j for j in jobs}
    groups = defaultdict(lambda: {'runs': 0, 'minutes': 0, 'unknown_minutes': 0, 'mature_48h_runs': 0,
                                  'immature_48h_runs': 0, 'jobs_reopened_or_corrected_48h': set()})
    for run in runs:
        model = run.get('cli_model') or run.get('model') or 'unknown'
        row = groups[model]
        row['runs'] += 1
        if run.get('minutes') is None:
            row['unknown_minutes'] += 1
        else:
            row['minutes'] += run['minutes']
        start = stamp(run.get('finished_at') or run['at'])
        row['mature_48h_runs' if as_of - start >= WINDOW else 'immature_48h_runs'] += 1
        for h in by_id.get(run.get('job'), {}).get('history', []):
            if h.get('at') and follow_up_event(h) and in_window(h['at'], start) and stamp(h['at']) <= as_of:
                row['jobs_reopened_or_corrected_48h'].add(run['job'])
    for row in groups.values():
        row['jobs_reopened_or_corrected_48h'] = len(row['jobs_reopened_or_corrected_48h'])
        row['minutes'] = round(row['minutes'], 2)
    return {'as_of': as_of.strftime('%Y-%m-%dT%H:%M:%SZ'), 'models': dict(groups)}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--runs', required=True, type=Path)
    p.add_argument('--queue', required=True, type=Path)
    p.add_argument("--since", default="2026-12-27T00:00:00Z")
    p.add_argument("--until", default="2027-01-11T00:00:00Z")
    p.add_argument("--as-of", default="", help="UTC time the 48 h follow-up is read at (default now)")
    a = p.parse_args()
    queue = queue_store.load(a.queue)  # active queue plus jobs/archive/queue_YYYY-MM.json
    runs = [r for l in a.runs.read_text().splitlines() if l.strip() for r in [json.loads(l)]
            if stamp(a.since) <= stamp(r['at']) < stamp(a.until)]
    print(json.dumps(summarize(runs, queue['jobs'], stamp(a.as_of) if a.as_of else None), indent=2))
