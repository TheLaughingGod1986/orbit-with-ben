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
    # Include earlier durable files recovered after an interrupted invocation.
    report['files'] = [str(p) for p in sorted(path.parent.glob('archive/queue_????-??.json'))]
    report['queue_bytes_after'] = path.stat().st_size
    return report


def recovery_paths(root, git, at=None, ignore=()):
    """Prove an interrupted archive-only edit against HEAD, under metadata lock.

    No journal or untrusted payload is authoritative: every complete record must
    equal the committed logical queue. Unrelated/staged-conflicting edits fail
    closed. Returns all paths needed by the next verified metadata commit.
    """
    root = pathlib.Path(root)
    status = git('status', '--porcelain', '-uall')
    if status.returncode:
        raise ValueError('cannot inspect archive recovery state')
    # ignore: dirty paths another settler owns (the spend ledger, J6687 F4).
    entries = [line for line in status.stdout.splitlines() if line[3:] not in set(ignore)]
    if not entries:
        return []
    names = [line[3:] for line in entries]
    pattern = re.compile(r'jobs/archive/queue_\d{4}-\d{2}\.json')
    if any(name != 'jobs/queue.json' and not pattern.fullmatch(name) for name in names):
        raise ValueError('archive recovery refuses unrelated edits')
    if any((root / name).is_symlink() or not (root / name).is_file() for name in names):
        raise ValueError('archive recovery refuses missing or linked files')
    # A partially staged payload must not hide a different index version.
    for line, name in zip(entries, names):
        if line[:2] != '??' and line[0] != ' ' and git('diff', '--quiet', '--', name).returncode:
            raise ValueError('archive recovery refuses conflicting index edits')
    with tempfile.TemporaryDirectory() as tmp:
        baseline = pathlib.Path(tmp) / 'jobs/queue.json'
        tracked = git('ls-tree', '-r', '--name-only', 'HEAD', '--', 'jobs/queue.json', 'jobs/archive')
        if tracked.returncode:
            raise ValueError('cannot inspect committed queue')
        for name in tracked.stdout.splitlines():
            if name != 'jobs/queue.json' and not pattern.fullmatch(name):
                continue
            blob = git('show', 'HEAD:' + name)
            if blob.returncode:
                raise ValueError('cannot read committed archive')
            dest = pathlib.Path(tmp) / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(blob.stdout)
        before = load(baseline)
        current = load(root / 'jobs/queue.json')
        # Equality after parsing alone would accept hidden duplicate JSON keys
        # or other uncommitted bytes. Recover only the exact writer format.
        for name in names:
            text = (root / name).read_text()
            doc = json.loads(text)
            if text != json.dumps(doc, indent=2, ensure_ascii=False) + '\n':
                raise ValueError('archive recovery refuses noncanonical payloads')
        # Readers sort once archives exist; compare in canonical ID order.
        canonical = lambda doc: {**doc, 'jobs': sorted(doc['jobs'], key=lambda j: int(j['id'][1:]))}
        if canonical(before) != canonical(current):
            raise ValueError('archive recovery would change logical queue records')
        old = archives(baseline)
        recovered = archives(root / 'jobs/queue.json')
        allowed = {j['id']: j for j in candidates(before, at or dt.datetime.now(dt.timezone.utc))}
        added = set(recovered) - set(old)
        dirty_archives = [name for name in names if pattern.fullmatch(name)]
        # A dirty queue.json alone (no new archive) is a pure re-serialization of
        # HEAD, e.g. an interrupted de-duplication; it is restored, never committed.
        if (dirty_archives and not added) or any(recovered.get(jid) != row for jid, row in old.items()):
            raise ValueError('archive recovery requires unchanged existing archives and new eligible rows')
        for name in dirty_archives:
            doc = json.loads((root / name).read_text())
            if set(doc) != {'version', 'jobs'} or doc['version'] != 1:
                raise ValueError('invalid archive document')
            # J6687 F5: every dirty archive file must carry at least one newly archived row.
            if not doc['jobs'] or not any(row['id'] in added for row in doc['jobs']):
                raise ValueError('archive recovery refuses empty or row-less archive files')
            for row in doc['jobs']:
                if row['id'] in added:
                    changed = last_change(row)
                    if allowed.get(row['id']) != row or changed is None or changed.astimezone(dt.timezone.utc).strftime('%Y-%m') != name[-12:-5]:
                        raise ValueError('archive recovery refuses ineligible or misplaced records')
        # Existing monthly records keep their position and contents, not just
        # their ID-level meaning across the combined reader.
        for committed in baseline.parent.glob('archive/queue_????-??.json'):
            relative = committed.relative_to(pathlib.Path(tmp))
            old_rows = json.loads(committed.read_text())['jobs']
            new_rows = json.loads((root / relative).read_text())['jobs']
            if new_rows[:len(old_rows)] != old_rows:
                raise ValueError('archive recovery refuses rewritten monthly records')
        return [root / name for name in names]
