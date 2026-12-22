"""Complete queue reads, immutable archived records, crash-safe archive-first compaction.

Monthly JSON files are append-only at the record level. Queue removal happens only
once the complete archive is durable. Equal duplicates after interruption are safe;
conflicting records fail closed. Callers must hold the studio metadata lock to write.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import tempfile

CLOSED = {'done', 'cancelled'}
LIVE = {'open', 'claimed', 'blocked'}
ID = re.compile(r'\bJ\d{4,}\b', re.I)


def atomic_write(path, text):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.' + path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as out:
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
        os.replace(name, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def archives(path):
    rows = {}
    for file in sorted(pathlib.Path(path).parent.glob('archive/queue_????-??.json')):
        doc = json.loads(file.read_text())
        for job in doc['jobs']:
            jid = job['id']
            if job.get('status') not in CLOSED or jid in rows:
                raise ValueError(f'invalid or duplicate archived job {jid}')
            rows[jid] = job
    return rows


def load(path):
    path = pathlib.Path(path)
    data = json.loads(path.read_text()) if path.exists() else {'next_id': 1, 'jobs': []}
    old = archives(path)
    seen = {}
    for job in data['jobs']:
        jid = job['id']
        if jid in seen or (jid in old and old[jid] != job):
            raise ValueError(f'duplicate or conflicting queue job {jid}')
        seen[jid] = job
    data['jobs'] = sorted({**old, **seen}.values(), key=lambda job: int(job['id'][1:])) if old else data['jobs']
    if data['jobs'] and 'next_id' in data and data['next_id'] <= max(int(j['id'][1:]) for j in data['jobs']):
        raise ValueError('next_id would reuse an existing job ID')
    return data


def active_document(data, path):
    old = archives(path)
    by_id = {j['id']: j for j in data['jobs']}
    if len(by_id) != len(data['jobs']):
        raise ValueError('duplicate job ID')
    for jid, record in old.items():
        if by_id.get(jid) != record:
            raise ValueError(f'archived job {jid} is immutable; create a follow-up job')
    return {**data, 'jobs': [j for j in data['jobs'] if j['id'] not in old]}


def save(data, path, scrub=lambda text: text):
    active = active_document(data, path)
    atomic_write(path, scrub(json.dumps(active, indent=2, ensure_ascii=False)) + '\n')


def last_change(job):
    # Only recorded changes, never future due/air/check dates. Unknown or malformed
    # change stamps keep a job active rather than guessing it is old enough.
    values = [job.get(k) for k in ('created_at', 'updated_at', 'modified_at', 'escalated_at', 'since')]
    values += [(job.get('progress') or {}).get('at')]
    values += [h.get('at') for h in job.get('history', [])]
    times = []
    for value in values:
        if not value:
            continue
        try:
            stamp = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
            if stamp.tzinfo is None:
                return None
            times.append(stamp)
        except (ValueError, TypeError, AttributeError):
            return None
    return max(times) if times else None


def candidates(data, at):
    # Search every field, nested structures and prose included: conservative means
    # no live dependency, review, task key, approval or body link gets stranded.
    protected = set()
    for job in data['jobs']:
        if job.get('status') not in CLOSED:
            protected.update(x.upper() for x in ID.findall(json.dumps(job)))
    cutoff = at - dt.timedelta(days=21)
    return [j for j in data['jobs'] if j.get('status') in CLOSED and j['id'] not in protected
            and (changed := last_change(j)) is not None and changed < cutoff]


def compact(path, at, apply=False, after_archive=None):
    """Archive-first, idempotent under interruption; caller serializes queue writers.

    after_archive is a fault-injection hook for the durable-archive/queue boundary.
    No git history is rewritten. Existing records must compare equal in full.
    """
    path = pathlib.Path(path)
    data = load(path)
    old = archives(path)
    selected = [j for j in candidates(data, at) if j['id'] not in old]
    report = {'eligible': len(selected), 'queue_bytes_before': path.stat().st_size,
              'next_id': data['next_id'], 'files': []}
    if not apply:
        return report
    groups = {}
    for job in selected:
        month = last_change(job).astimezone(dt.timezone.utc).strftime('%Y-%m')
        groups.setdefault(month, []).append(job)
    for month, rows in sorted(groups.items()):
        dest = path.parent / 'archive' / f'queue_{month}.json'
        doc = json.loads(dest.read_text()) if dest.exists() else {'version': 1, 'jobs': []}
        doc['jobs'].extend(rows)
        atomic_write(dest, json.dumps(doc, indent=2, ensure_ascii=False) + '\n')
        report['files'].append(str(dest))
    if after_archive:
        after_archive()
    save(data, path)
    report['queue_bytes_after'] = path.stat().st_size
    return report
