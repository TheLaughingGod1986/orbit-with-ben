"""Write-time privacy checks: fail before touching records or GitHub."""
import copy
import datetime as dt
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jobs
import launch_check
import studio_thread
from personal_email import ADDRESS, REFUSAL, refuse_personal_email

BAD = 'someone' + '@' + 'gmail.com'
GOOD = ('acct-role@example.invalid', 'noreply' + '@' + 'anthropic.com')
AT = dt.datetime(2026, 12, 13, tzinfo=dt.timezone.utc)


class Privacy(unittest.TestCase):
    def test_shared_pattern_and_allowed_addresses(self):
        import test_email_ratchet
        self.assertIs(ADDRESS, test_email_ratchet.ADDRESS)
        for text in GOOD:
            refuse_personal_email({'text': [text]})
            self.assertIsNone(studio_thread.unsafe_post(text, from_file=True))

    def test_launch_commands_refuse_every_text_field_before_read_or_write(self):
        cases = [ ['note', BAD, 'safe'], ['note', 'video', BAD],
                  ['note', 'video', 'safe', '--by', BAD],
                  ['record', 'video', '--hours', '6', '--views', '1', '--fault', BAD],
                  ['record', 'video', '--hours', '6', '--views', '1', '--by', BAD],
                  ['record', 'video', '--hours', '6', '--views', '1', '--read-at', BAD] ]
        for args in cases:
            with self.subTest(args=args), mock.patch.object(launch_check, 'lookup') as lookup, \
                    mock.patch.object(launch_check, '_commit') as commit, \
                    mock.patch('sys.stderr'):
                with self.assertRaises(SystemExit) as exc:
                    launch_check.main(args)
                self.assertNotEqual(exc.exception.code, 0)
                lookup.assert_not_called()
                commit.assert_not_called()

    def test_launch_nested_record_refuses_before_creating_a_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / 'new-folder' / 'reading.json'
            with mock.patch.object(launch_check, 'record_path', return_value=path):
                with self.assertRaisesRegex(ValueError, 'Personal email'):
                    launch_check.save_record('owb', {'id': 'video', 'readings': [{'by': BAD}]})
                self.assertFalse(path.parent.exists())
                for text in GOOD:
                    launch_check.save_record('owb', {'id': 'video', 'notes': [{'text': text}]})
                    self.assertIn(text, path.read_text())

    def test_launch_allowed_text_reaches_writer(self):
        for text in GOOD:
            for args in (['note', 'video', text],
                         ['record', 'video', '--hours', '6', '--views', '1', '--fault', text]):
                with mock.patch.object(launch_check, 'lookup', return_value=('owb', {})), \
                        mock.patch.object(launch_check, '_commit', return_value='test stopped at writer') as commit, \
                        mock.patch('sys.stderr'):
                    self.assertEqual(launch_check.main(args), 1)
                    commit.assert_called_once()

    def test_thread_refuses_inline_and_file_before_github(self):
        for tool in ('studio_thread', 'owb_thread'):
            module = __import__(tool)
            with tempfile.TemporaryDirectory() as tmp:
                path = pathlib.Path(tmp) / 'report.md'
                path.write_text(BAD)
                for args in ([tool, 'post', BAD], [tool, 'post', '-f', str(path)]):
                    with mock.patch.object(sys, 'argv', args), mock.patch.object(module, 'api') as api, \
                            mock.patch.object(module, 'comments') as comments:
                        with self.assertRaises(SystemExit) as exc:
                            module.main()
                        self.assertIn(REFUSAL, str(exc.exception))
                        self.assertNotIn(BAD, str(exc.exception))
                        api.assert_not_called()
                        comments.assert_not_called()

    def test_job_cli_refuses_before_queue_or_heartbeat(self):
        cases = [['add', '--needs', 'any', '--title', 'tool', flag, BAD]
                 for flag in ('--body', '--plain', '--action')]
        cases += [[cmd, 'J0001', '--agent', 'macbook-2', flag, BAD]
                  for cmd, flag in (('block', '--reason'), ('release', '--note'), ('done', '--result'))]
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / 'brief.md'
            path.write_text(BAD)
            cases.append(['add', '--needs', 'any', '--title', 'tool', '--body-file', str(path)])
            for args in cases:
                with self.subTest(args=args), mock.patch.object(jobs, 'load') as load, \
                        mock.patch.object(jobs, 'save') as save, mock.patch.object(jobs, 'heartbeat') as beat, \
                        mock.patch('sys.stderr'):
                    with self.assertRaises(SystemExit) as exc:
                        jobs.main(args)
                    self.assertNotEqual(exc.exception.code, 0)
                    load.assert_not_called()
                    save.assert_not_called()
                    beat.assert_not_called()

    def test_job_internal_writers_refuse_without_mutation_and_allow_role_text(self):
        for text in (BAD,) + GOOD:
            data = {'next_id': 1, 'jobs': []}
            before = copy.deepcopy(data)
            if text == BAD:
                with self.assertRaisesRegex(ValueError, 'Personal email'):
                    jobs.do_add(data, title='tool', needs='any', body=text, by='macbook-2', at=AT)
                self.assertEqual(data, before)
            else:
                self.assertEqual(jobs.do_add(data, title='tool', needs='any', body=text,
                                            by='macbook-2', at=AT)['body'], text)
            for fn in (jobs.do_block, jobs.do_release, jobs.do_done):
                job = {'id': 'J0001', 'status': 'claimed', 'by': 'macbook-2', 'history': [], 'kind': 'assembly'}
                before = copy.deepcopy(job)
                with mock.patch.object(jobs, 'require_chief'), mock.patch.object(jobs, 'swap_readback_problem', return_value=''):
                    if text == BAD:
                        with self.assertRaisesRegex(ValueError, 'Personal email'):
                            fn(job, 'macbook-2', text, AT)
                        self.assertEqual(job, before)
                    else:
                        fn(job, 'macbook-2', text, AT)
                        self.assertTrue(job['history'])


if __name__ == '__main__':
    unittest.main()
