"""Archive invariants, dependency/link compatibility, interruption and board parity."""
import copy
import datetime as dt
import json
import pathlib
import tempfile
import unittest
from unittest.mock import patch

import jobs
import queue_store as store
import kanban_snapshot as board
import workflow_state as workflow

AT = dt.datetime(2026, 12, 22, tzinfo=dt.timezone.utc)


def record(n, status='done', stamp='2026-10-01T00:00Z', **extra):
    return dict(id=f'J{n:04}', title='Archive test', needs='mini', status=status,
                history=[{'at': stamp, 'by': 'codex', 'what': status}], created_at=stamp, **extra)


class Archive(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = pathlib.Path(self.tmp.name) / 'jobs/queue.json'
        self.path.parent.mkdir()

    def write(self, rows):
        data = {'next_id': max(int(j['id'][1:]) for j in rows)+1, 'focus': ['034'], 'jobs': rows}
        self.path.write_text(json.dumps(data, indent=2)+'\n')
        return data

    def test_only_old_closed_unreferenced_jobs_move_with_complete_records(self):
        fields = ['after', 'ref', 'recheck_of', 'review_of', 'taskKeys', 'awaits_ben', 'body']
        rows = [record(1, nested={'preserve': ['everything', 123]})]
        rows += [record(n) for n in range(2, 9)]
        live = record(9, 'blocked')
        for n, field in enumerate(fields, 2):
            live[field] = {'nested': [f'link J{n:04}']}
        rows += [live, record(10, 'open'), record(11, 'claimed'), record(12, 'cancelled'),
                 record(13, stamp='2026-12-01T00:00Z'), record(14, stamp='2026-12-10T00:00Z'),
                 record(15, stamp='bad'), record(16, 'unknown')]
        before = self.write(rows)
        raw = self.path.read_bytes()
        self.assertEqual(store.compact(self.path, AT)['eligible'], 2)
        self.assertEqual(raw, self.path.read_bytes())
        store.compact(self.path, AT, apply=True)
        active = json.loads(self.path.read_text())
        self.assertEqual({j['id'] for j in store.archives(self.path).values()}, {'J0001', 'J0012'})
        self.assertEqual(active['next_id'], before['next_id'])
        self.assertEqual(store.load(self.path), before)
        self.assertEqual(jobs.find(store.load(self.path), 'j0001'), rows[0])
        self.assertEqual(jobs.show(rows[0]), jobs.show(jobs.find(store.load(self.path), 'J0001')))
        self.assertEqual(board.day_numbers(rows, AT), board.day_numbers(store.load(self.path)['jobs'], AT))
        self.assertEqual(board.week_numbers(rows, AT), board.week_numbers(store.load(self.path)['jobs'], AT))
        self.assertEqual(board.completed_jobs(rows, AT), board.completed_jobs(store.load(self.path)['jobs'], AT))

    def test_interruption_after_durable_archive_is_readable_and_retry_is_idempotent(self):
        before = self.write([record(1), record(2, 'open')])
        def interrupt():
            raise RuntimeError('simulated power loss')
        with self.assertRaises(RuntimeError):
            store.compact(self.path, AT, True, interrupt)
        self.assertEqual(store.load(self.path), before)
        archive = next(self.path.parent.glob('archive/*.json'))
        archive_bytes = archive.read_bytes()
        store.compact(self.path, AT, True)
        self.assertEqual(archive.read_bytes(), archive_bytes)
        self.assertEqual(len(json.loads(self.path.read_text())['jobs']), 1)
        self.assertEqual(store.load(self.path), before)

    def test_archived_state_dependency_and_read_only_enforced(self):
        self.write([record(1), record(2, 'cancelled'), record(3, 'open')])
        store.compact(self.path, AT, True)
        data = store.load(self.path)
        self.assertEqual(jobs.find(data, 'J0002')['status'], 'cancelled')
        for mutation in ('edit', 'remove', 'reopen'):
            changed = copy.deepcopy(data)
            if mutation == 'edit': changed['jobs'][0]['title'] = 'edited'
            if mutation == 'remove': changed['jobs'].pop(0)
            if mutation == 'reopen': changed['jobs'][0]['status'] = 'open'
            with self.assertRaisesRegex(ValueError, 'immutable'):
                store.save(changed, self.path)
        # Adding new links to old closed work still resolves through normal lookup.
        child = record(4, 'open', after='J0001')
        data['jobs'].append(child)
        data['next_id'] = 5
        store.save(data, self.path)
        loaded = store.load(self.path)
        self.assertIsNone(workflow.dependency_problem(child, {j['id']: j for j in loaded['jobs']}))

    def test_append_preserves_old_records_and_refuses_conflicts_and_id_reuse(self):
        self.write([record(1), record(2, stamp='2026-12-10T00:00Z')])
        store.compact(self.path, AT, True)
        old = copy.deepcopy(store.archives(self.path)['J0001'])
        store.compact(self.path, AT+dt.timedelta(days=30), True)
        self.assertEqual(store.archives(self.path)['J0001'], old)
        data = json.loads(self.path.read_text())
        data['jobs'].append(record(1, title_override='conflict'))
        self.path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'conflicting'):
            store.load(self.path)
        data['jobs'] = []
        data['next_id'] = 1
        self.path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'reuse'):
            store.load(self.path)

    def test_durable_atomic_write_failure_leaves_original(self):
        self.write([record(1)])
        raw = self.path.read_bytes()
        with patch.object(store.os, 'replace', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                store.compact(self.path, AT, True)
        self.assertEqual(self.path.read_bytes(), raw)
        self.assertEqual(len(store.load(self.path)['jobs']), 1)

class InterruptedMonths(unittest.TestCase):
    def test_failure_during_second_month_loses_nothing_and_retry_finishes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp)/'jobs/queue.json'
            path.parent.mkdir()
            before = {'next_id':3,'jobs':[record(1),record(2,stamp='2026-11-01T00:00Z')]}
            path.write_text(json.dumps(before))
            real = store.atomic_write
            def fail_second(dest, text):
                if pathlib.Path(dest).name == 'queue_2026-11.json':
                    raise OSError('interrupted second month')
                real(dest, text)
            with patch.object(store,'atomic_write',side_effect=fail_second):
                with self.assertRaises(OSError):
                    store.compact(path,AT,True)
            self.assertEqual(store.load(path),before)
            store.compact(path,AT,True)
            self.assertEqual(store.load(path),before)
            self.assertEqual(json.loads(path.read_text())['jobs'],[])

    def test_recent_change_fields_keep_old_closed_job_active(self):
        for field in ('updated_at','modified_at','escalated_at','since'):
            self.assertEqual(store.candidates({'jobs':[record(1,**{field:'2026-12-21T00:00Z'})]},AT),[])
        self.assertEqual(store.candidates({'jobs':[record(1,progress={'at':'2026-12-21T00:00Z'})]},AT),[])


class DailyRelay(unittest.TestCase):
    def test_opt_in_only_slot_zero_success_once_a_day_and_failure_retries(self):
        import chief_relay as relay
        import os
        import subprocess
        with tempfile.TemporaryDirectory() as tmp, patch.object(relay, 'STATE', pathlib.Path(tmp)), \
             patch.object(relay.subprocess, 'run') as run, patch.dict(os.environ, {}, clear=True):
            relay.archive_queue_daily(AT)
            run.assert_not_called()
            os.environ['STUDIO_QUEUE_ARCHIVE'] = '1'
            relay.archive_queue_daily(AT, slot=1)
            run.assert_not_called()
            run.return_value = subprocess.CompletedProcess([], 1, '', 'failed')
            relay.archive_queue_daily(AT)
            self.assertFalse((pathlib.Path(tmp)/'chief/queue-archive.json').exists())
            run.return_value = subprocess.CompletedProcess([], 0, '{}', '')
            relay.archive_queue_daily(AT)
            self.assertTrue((pathlib.Path(tmp)/'chief/queue-archive.json').exists())
            relay.archive_queue_daily(AT)
            self.assertEqual(run.call_count, 2)
            self.assertIn('--git', run.call_args.args[0])

class Command(unittest.TestCase):
    def test_archive_cli_dry_run_and_show_then_reject_reopening(self):
        import studio
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            path = root/'jobs/queue.json'
            path.parent.mkdir()
            path.write_text(json.dumps({'next_id': 2, 'jobs': [record(1)]}))
            subprocess = __import__('subprocess')
            subprocess.run(['git','init','-q',str(root)], check=True)
            def git(*args):
                return subprocess.run(['git','-C',str(root),*args],capture_output=True,text=True)
            with patch.object(jobs,'ROOT',root), patch.object(jobs,'QUEUE',path), \
                 patch.object(jobs,'JOBS_MD',root/'JOBS.md'), patch.object(jobs,'now',return_value=AT), \
                 patch.object(jobs,'heartbeat'), patch.object(studio,'git',side_effect=git), \
                 patch.object(jobs,'publish_board'), patch('builtins.print'):
                raw = path.read_bytes()
                self.assertEqual(jobs.main(['archive']),0)
                self.assertEqual(raw,path.read_bytes())
                self.assertEqual(jobs.main(['archive','--apply']),0)
                with patch.object(jobs,'load',side_effect=lambda *a: store.load(path)):
                    self.assertEqual(jobs.main(['show','J0001']),0)
                    self.assertEqual(jobs.main(['reopen','J0001','--agent','codex']),1)
                state = board.job_state_records(store.load(path)['jobs'])
                self.assertEqual(state['J0001']['status'],'done')


if __name__ == '__main__':
    unittest.main()
