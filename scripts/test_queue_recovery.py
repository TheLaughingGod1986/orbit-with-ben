"""End-to-end archive interruption recovery against disposable bare remotes."""
import datetime as dt
import json
import pathlib
import subprocess
import unittest
from unittest.mock import patch

import queue_store as store
import studio
import test_metadata_git as metadata
from test_queue_store import record, AT


class Recovery(unittest.TestCase):
    setUp = metadata.MetadataGit.setUp
    git = metadata.MetadataGit.git
    remote_head = metadata.MetadataGit.remote_head
    run_metadata = metadata.MetadataGit.run_metadata
    advance_remote = metadata.MetadataGit.advance_remote

    def seed(self):
        before = {'next_id': 4, 'jobs': [record(1), record(2, stamp='2026-11-01T00:00Z'), record(3, 'open')]}
        self.queue.write_text(json.dumps(before))
        self.git(self.work, 'add', '.')
        self.git(self.work, 'commit', '-qm', 'queue fixture')
        self.git(self.work, 'push', '-q', 'origin', 'main')
        return before

    def interrupt(self, boundary):
        original = store.atomic_write
        def write(path, text):
            if boundary == 'first_month' and pathlib.Path(path).name == 'queue_2026-11.json':
                raise RuntimeError('interrupted')
            if boundary == 'all_archives' and pathlib.Path(path) == self.queue:
                raise RuntimeError('interrupted')
            original(path, text)
        if boundary in ('first_month', 'all_archives'):
            with patch.object(store, 'atomic_write', side_effect=write):
                with self.assertRaises(RuntimeError):
                    store.compact(self.queue, AT, True)
        else:
            store.compact(self.queue, AT, True)
            if boundary == 'before_commit':
                self.git(self.work, 'add', 'jobs')

    def cloned(self):
        dest = self.work.parent / 'readback'
        subprocess.run(['git', 'clone', '-qb', 'main', str(self.remote), str(dest)], check=True)
        return store.load(dest / 'jobs/queue.json')

    def test_each_durable_boundary_recovers_and_next_normal_write_works(self):
        for boundary in ('first_month', 'all_archives', 'queue_replaced', 'before_commit'):
            with self.subTest(boundary=boundary):
                case = Recovery()
                case.setUp()
                try:
                    before = case.seed()
                    case.interrupt(boundary)
                    self.assertEqual(store.load(case.queue), before)
                    # A normal metadata writer, not a special compact-only retry.
                    self.assertIsNone(case.run_metadata('jobs'))
                    self.assertEqual(case.git(case.work, 'status', '--porcelain'), '')
                    expected = {**before, 'next_id': 5}
                    self.assertEqual(case.cloned(), expected)
                    self.assertIsNone(case.run_metadata('jobs'))
                    self.assertEqual(store.load(case.queue)['next_id'], 6)
                finally:
                    case.doCleanups()

    def test_recovery_refuses_unrelated_private_and_conflicting_index_edits(self):
        self.seed()
        self.interrupt('all_archives')
        raw = self.git(self.work, 'status', '--porcelain')
        private = self.work / 'private.txt'
        private.write_text('local unrelated work')
        self.assertIsNotNone(self.run_metadata('jobs'))
        self.assertEqual(private.read_text(), 'local unrelated work')
        private.unlink()
        archive = next((self.work / 'jobs/archive').glob('*.json'))
        original = archive.read_text()
        doc = json.loads(original)
        doc['jobs'][0]['title'] = 'uncommitted payload'
        archive.write_text(json.dumps(doc))
        self.assertIsNotNone(self.run_metadata('jobs'))
        archive.write_text(original)
        self.git(self.work, 'add', str(archive))
        archive.write_text(original + ' ')
        self.assertIsNotNone(self.run_metadata('jobs'))

    def test_recovery_still_checks_role_identity_and_commit_failure_can_retry(self):
        self.seed()
        self.interrupt('queue_replaced')
        self.git(self.work, 'config', 'user.email', 'fixture@example.invalid')
        head = self.remote_head()
        self.assertIn('identity', self.run_metadata('jobs'))
        self.assertEqual(self.remote_head(), head)
        # That failed ordinary write changed next_id: preserve it and refuse to
        # interpret it as archive-only recovery on the next call.
        self.assertIsNotNone(self.run_metadata('jobs'))

    def test_compaction_commit_failure_retries_without_losing_archives(self):
        before = self.seed()
        def archive_write():
            result = store.compact(self.queue, AT, True)
            return result, None, [self.queue, *map(pathlib.Path, result['files'])]
        real = studio.git
        def fail(*args):
            if args[0] == 'commit':
                return subprocess.CompletedProcess(args, 1, '', 'injected commit stop')
            return real(*args)
        with patch.object(studio, 'git', side_effect=fail):
            _, error = studio.git_transaction(archive_write, 'compact')
        self.assertIn('commit failed', error)
        _, error = studio.git_transaction(archive_write, 'compact')
        self.assertIsNone(error)
        _, error = studio.git_transaction(archive_write, 'compact no-op')
        self.assertIsNone(error)
        self.assertEqual(self.cloned(), before)
        self.assertIsNone(self.run_metadata('jobs'))

    def test_rejected_push_and_race_preserve_complete_records(self):
        before = self.seed()
        self.interrupt('all_archives')
        real = studio.git
        raced = False
        def race(*args):
            nonlocal raced
            if args[0] == 'push' and not raced:
                raced = True
                self.advance_remote()
            return real(*args)
        with patch.object(studio, 'git', side_effect=race):
            self.assertIsNone(self.run_metadata('jobs'))
        expected = {**before, 'next_id': 5, 'concurrent_marker': 'other agent'}
        self.assertEqual(self.cloned(), expected)
        self.assertIsNone(self.run_metadata('jobs'))

    def test_persistent_push_rejection_rolls_back_only_own_commit(self):
        before = self.seed()
        self.interrupt('queue_replaced')
        real = studio.git
        def reject(*args):
            if args[0] == 'push':
                return subprocess.CompletedProcess(args, 1, '', 'injected rejection')
            return real(*args)
        with patch.object(studio, 'git', side_effect=reject):
            self.assertIsNotNone(self.run_metadata('jobs'))
        self.assertEqual(store.load(self.queue), before)
        self.assertEqual(self.git(self.work, 'status', '--porcelain'), '')
        self.assertIsNone(self.run_metadata('jobs'))


class RecoveryJ6687(Recovery):
    """J6681 F1-F5 reproductions, kept as regressions (J6687). An interrupted archive is proven
    logically identical to HEAD and restored, never committed by another writer."""

    def cloned(self):
        self.reads = getattr(self, 'reads', 0) + 1
        dest = self.work.parent / f'readback{self.reads}'
        subprocess.run(['git', 'clone', '-qb', 'main', str(self.remote), str(dest)], check=True)
        return store.load(dest / 'jobs/queue.json')

    def remote_files(self):
        return self.git(self.remote, 'ls-tree', '-r', '--name-only', 'main').splitlines()

    def remote_active_ids(self):
        return [j['id'] for j in json.loads(self.git(self.remote, 'show', 'main:jobs/queue.json'))['jobs']]

    def test_f1_non_queue_and_noop_writers_never_publish_half_an_archive(self):
        for kind in ('studio', 'noop'):
            for boundary in ('first_month', 'all_archives'):
                with self.subTest(kind=kind, boundary=boundary):
                    case = RecoveryJ6687()
                    case.setUp()
                    try:
                        before = case.seed()
                        case.interrupt(boundary)
                        if kind == 'studio':
                            self.assertIsNone(case.run_metadata('studio'))
                        else:
                            _, err = studio.git_transaction(lambda: ('nothing', None, []), 'noop')
                            self.assertIsNone(err)
                        self.assertEqual(case.git(case.work, 'status', '--porcelain'), '')
                        self.assertFalse([f for f in case.remote_files() if f.startswith('jobs/archive/')])
                        self.assertEqual(case.cloned(), before)
                        # The archive itself re-runs atomically afterwards: one commit, no duplicates.
                        def archive_write():
                            result = store.compact(case.queue, AT, True)
                            return result, None, [case.queue, *map(pathlib.Path, result['files'])]
                        _, err = studio.git_transaction(archive_write, 'compact')
                        self.assertIsNone(err)
                        archived = {j['id'] for f in case.remote_files() if f.startswith('jobs/archive/')
                                    for j in json.loads(case.git(case.remote, 'show', 'main:' + f))['jobs']}
                        self.assertTrue(archived)
                        self.assertFalse(archived & set(case.remote_active_ids()))
                        self.assertEqual(case.cloned(), before)
                        self.assertIsNone(case.run_metadata('jobs'))
                    finally:
                        case.doCleanups()

    def test_f1_interrupted_dedup_of_committed_duplicates_does_not_deadlock(self):
        before = self.seed()
        # A main that already holds duplicates (archive committed without its queue rewrite).
        self.interrupt('all_archives')
        self.git(self.work, 'add', 'jobs')
        self.git(self.work, 'commit', '-qm', 'legacy half archive')
        self.git(self.work, 'push', '-q', 'origin', 'main')
        store.save(store.load(self.queue), self.queue)        # de-duplication, then the commit failed
        self.assertEqual(self.git(self.work, 'status', '--porcelain'), 'M jobs/queue.json')
        self.assertIsNone(self.run_metadata('jobs'))
        self.assertEqual(self.git(self.work, 'status', '--porcelain'), '')
        self.assertEqual(self.cloned(), {**before, 'next_id': 5})
        def archive_write():
            result = store.compact(self.queue, AT, True)
            return result, None, [self.queue, *map(pathlib.Path, result['files'])]
        _, err = studio.git_transaction(archive_write, 'compact')
        self.assertIsNone(err)
        self.assertNotIn('J0001', self.remote_active_ids())
        self.assertIsNone(self.run_metadata('jobs'))

    def test_f2_stale_head_recovery_lets_a_write_target_a_new_remote_job(self):
        self.seed()
        self.interrupt('all_archives')
        other = self.work.parent / 'other'
        subprocess.run(['git', 'clone', '-q', '-b', 'main', str(self.remote), str(other)], check=True)
        self.git(other, 'config', 'user.email', __import__('git_identity').ROLE)
        self.git(other, 'config', 'user.name', 'Other')
        queue = other / 'jobs/queue.json'
        data = json.loads(queue.read_text())
        data['jobs'].append(record(4, 'open'))
        data['next_id'] = 5
        queue.write_text(json.dumps(data) + '\n')
        self.git(other, 'commit', '-qam', 'add J0004')
        self.git(other, 'push', '-q', 'origin', 'main')
        def touch():
            d = store.load(self.queue)
            job = next((j for j in d['jobs'] if j['id'] == 'J0004'), None)
            if job is None:
                return None, 'no J0004', []
            job['title'] = 'updated'
            store.save(d, self.queue)
            return 'ok', None, [self.queue]
        _, err = studio.git_transaction(touch, 'touch J0004')
        self.assertIsNone(err)
        self.assertEqual(self.git(self.work, 'status', '--porcelain'), '')
        self.assertEqual(next(j for j in self.cloned()['jobs'] if j['id'] == 'J0004')['title'], 'updated')

    def test_f4_spend_row_alongside_interrupted_archive_settles(self):
        ledger = self.work / studio.SPEND_LEDGER
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(json.dumps({'id': 'flow:spend:a', 'kind': 'spend', 'pool': 'flow', 'amount': 1}) + '\n')
        before = self.seed()
        self.interrupt('all_archives')
        with ledger.open('a') as handle:
            handle.write(json.dumps({'id': 'flow:spend:b', 'kind': 'spend', 'pool': 'flow', 'amount': 2}) + '\n')
        self.assertIsNone(self.run_metadata('jobs'))
        self.assertEqual(self.git(self.work, 'status', '--porcelain'), '')
        self.assertIn('flow:spend:b', self.git(self.remote, 'show', 'main:' + studio.SPEND_LEDGER))
        self.assertEqual(self.cloned(), {**before, 'next_id': 5})

    def test_f5_spurious_empty_archive_is_refused_and_never_committed(self):
        self.seed()
        self.interrupt('all_archives')
        empty = self.work / 'jobs/archive/queue_2026-09.json'
        empty.write_text(json.dumps({'version': 1, 'jobs': []}, indent=2) + '\n')
        head = self.remote_head()
        self.assertIsNotNone(self.run_metadata('jobs'))
        self.assertEqual(self.remote_head(), head)
        self.assertTrue(empty.exists())
        with self.assertRaises(ValueError):
            store.recovery_paths(self.work, lambda *a: studio.git(*a))
