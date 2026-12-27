#!/usr/bin/env python3
"""Read-only model trial summary. Missing historic durations remain unknown.

python3 scripts/model_trial_report.py --runs ~/_desk/state/chief/runs.jsonl --queue jobs/queue.json
Reopened/corrected counts are observed history signals, not inferred quality verdicts.
"""
import argparse
import datetime as dt
import json
from collections import defaultdict
from pathlib import Path


def stamp(value):
    return dt.datetime.fromisoformat(value.replace('Z', '+00:00'))


def summarize(runs, jobs):
    by_id = {j['id']: j for j in jobs}
    groups = defaultdict(lambda: {'runs': 0, 'minutes': 0, 'unknown_minutes': 0, 'jobs_reopened_or_corrected_48h': set()})
    for run in runs:
        model = run.get('cli_model') or run.get('model') or 'unknown'
        row = groups[model]
        row['runs'] += 1
        if run.get('minutes') is None:
            row['unknown_minutes'] += 1
        else:
            row['minutes'] += run['minutes']
        start = stamp(run.get('finished_at') or run['at'])
        for h in by_id.get(run.get('job'), {}).get('history', []):
            if any(word in h.get('what', '').lower() for word in ('reopened', 'corrected')) and dt.timedelta(0) <= stamp(h['at']) - start <= dt.timedelta(days=2):
                row['jobs_reopened_or_corrected_48h'].add(run['job'])
    for row in groups.values():
        row['jobs_reopened_or_corrected_48h'] = len(row['jobs_reopened_or_corrected_48h'])
        row['minutes'] = round(row['minutes'], 2)
    return dict(groups)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--runs', required=True, type=Path)
    p.add_argument('--queue', required=True, type=Path)
    p.add_argument("--since", default="2026-12-27T00:00:00Z")
    p.add_argument("--until", default="2027-01-11T00:00:00Z")
    a = p.parse_args()
    queue = json.loads(a.queue.read_text())
    print(json.dumps(summarize([r for l in a.runs.read_text().splitlines() if l.strip() for r in [json.loads(l)] if stamp(a.since) <= stamp(r['at']) < stamp(a.until)], queue['jobs']), indent=2))
