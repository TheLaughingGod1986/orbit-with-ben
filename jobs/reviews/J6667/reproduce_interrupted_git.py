"""Review probe: use the candidate scripts path; touches only a disposable repo."""
import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, sys.argv[1])
import queue_store
import studio

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    def git(*args):
        return subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)
    git('init', '-q', '-b', 'main')
    queue = root / 'jobs/queue.json'
    queue.parent.mkdir()
    original = {'next_id': 2, 'jobs': [{'id': 'J0001', 'status': 'done',
                 'created_at': '2026-10-01T00:00Z', 'history': []}]}
    queue.write_text(json.dumps(original))
    git('add', 'jobs/queue.json')
    # Synthetic role identity, no personal address.
    ident = 'acct-review' + '@' + 'example.invalid'
    assert git('-c', 'user.name=Studio review', '-c', 'user.email=' + ident,
               'commit', '-qm', 'fixture').returncode == 0
    def interrupt():
        raise RuntimeError('simulated stop after durable archive')
    try:
        queue_store.compact(queue, dt.datetime(2026, 12, 22, tzinfo=dt.timezone.utc),
                            apply=True, after_archive=interrupt)
    except RuntimeError:
        pass
    assert queue_store.load(queue) == original
    print('Logical records intact after interruption: yes')
    print('Git status:', git('status', '--porcelain').stdout.strip())
    with patch.object(studio, 'ROOT', root), patch.object(studio, 'git', side_effect=git), \
         patch('engine_guard.require_active'):
        with patch.object(studio, '_metadata_attempt') as attempt:
            result = studio.git_transaction(lambda: None, 'retry archive')
            print('Next metadata transaction:', result)
            print('Archive retry callback reached:', attempt.called)
            assert result == (None, 'metadata --git requires a clean working tree and index')
            assert not attempt.called
