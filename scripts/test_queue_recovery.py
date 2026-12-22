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
