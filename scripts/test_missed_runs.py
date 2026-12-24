#!/usr/bin/env python3
"""Tests for missed_runs.py (pure logic; no git or network)."""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import missed_runs as m
from unittest.mock import patch
import engine_guard

UTC = dt.timezone.utc
NOW = dt.datetime(2026, 11, 4, 12, 0, tzinfo=UTC)


def fresh():
    return {"tracker": NOW - dt.timedelta(hours=5), "buffer": NOW - dt.timedelta(hours=5),
            "claude": NOW - dt.timedelta(minutes=20), "mini": NOW - dt.timedelta(minutes=2)}


class Retirement(unittest.TestCase):
    def test_retired_monitor_refuses_before_fetch_read_or_post(self):
        with patch.object(engine_guard, 'refusal', return_value='retired'), \
                patch.object(m, 'last_seen') as seen, \
                patch.object(m.subprocess, 'run') as run:
            with self.assertRaisesRegex(SystemExit, 'retired'):
                m.main(['--post'])
            seen.assert_not_called()
            run.assert_not_called()


class Misses(unittest.TestCase):
    def test_all_fresh(self):
        self.assertEqual(m.misses(NOW, fresh()), [])

    def test_buffer_silent_two_days(self):
        s = fresh(); s["buffer"] = NOW - dt.timedelta(hours=50)
        self.assertEqual([x[0] for x in m.misses(NOW, s)], ["buffer"])

    def test_claude_down_three_days(self):
        s = fresh(); s["claude"] = NOW - dt.timedelta(days=3)
        self.assertEqual([x[0] for x in m.misses(NOW, s)], ["claude"])

    def test_claude_one_missed_hour_is_fine(self):
        s = fresh(); s["claude"] = NOW - dt.timedelta(minutes=80)
        self.assertEqual(m.misses(NOW, s), [])

    def test_no_record(self):
        s = fresh(); s["tracker"] = None
        miss = m.misses(NOW, s)
        self.assertEqual(miss[0][0], "tracker")
        self.assertIn("no record", m.line(*miss[0]))

    def test_line_has_marker_and_fix(self):
        l = m.line("buffer", 50.0, 26)
        self.assertTrue(l.startswith("[alarm buffer]"))
        self.assertIn("50.0 h", l)
        self.assertIn("dev.orbit.buffer-check", l)

    def test_dedupe(self):
        self.assertTrue(m.already_posted("buffer", NOW, ["x", "[alarm buffer] buffer missed: ..."]))
        self.assertFalse(m.already_posted("claude", NOW, ["[alarm buffer] buffer missed"]))

    def test_recent_comments_paginates_past_100_items_for_dedupe(self):
        pages = {
            1: [{"body": f"note {i}", "trusted": True} for i in range(100)],
            2: [{"body": "[alarm buffer] untrusted", "trusted": False},
                {"body": "[alarm buffer] buffer missed: last 30.0 h ago", "trusted": True}],
        }
        calls = []

        class FakeThread:
            PR = 264

            @staticmethod
            def api(method, path):
                calls.append((method, path))
                page = int(path.split("&page=")[1].split("&")[0])
                return pages.get(page, [])

            @staticmethod
            def trusted(comment):
                return bool(comment.get("trusted"))

        bodies = m.recent_comments(FakeThread, "2026-12-17T17:00:00Z")
        self.assertEqual(len(calls), 2)
        self.assertIn("page=1&since=2026-12-17T17:00:00Z", calls[0][1])
        self.assertIn("page=2&since=2026-12-17T17:00:00Z", calls[1][1])
        self.assertTrue(m.already_posted("buffer", NOW, bodies))
        self.assertFalse(any("untrusted" in b for b in bodies))

    def test_buffer_check_matches_clean_empty_commit(self):
        import subprocess, tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(*args):
                return subprocess.run(['git', '-C', str(root), *args], check=True,
                                      capture_output=True, text=True).stdout.strip()
            git('init', '-q')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                'commit', '--allow-empty', '-qm', 'Buffer check 2026-12-18: clean (no changes)')
            git('update-ref', 'refs/remotes/origin/main', 'HEAD')
            check = dict(m.CHECKS["buffer"], root=root)
            self.assertIsNotNone(m.last_seen(check, fetch=False))


class TheRelaysFixLine(unittest.TestCase):
    def test_it_names_the_launchd_job_that_is_on_the_mini(self):
        # J2620, 11 Nov 2026: the label's prefix comes from the registry; the line reads as it always did.
        self.assertEqual(m.CHECKS["mini"]["fix"],
                         "the Mini relay is not beating: check com.owb.chief-relay and scripts/mini_repair.py")



class DetachedRecords(unittest.TestCase):
    def checks(self, root):
        with patch.object(m.channels, 'studio_slug', return_value=None), \
                patch.object(m.channels, 'slugs', return_value=['science', 'history']), \
                patch.object(m.channels, 'checkout', side_effect=lambda slug: root / slug):
            return m.configured_checks()

    def test_resident_preserves_existing_alarms(self):
        with patch.object(m.channels, 'studio_slug', return_value='resident'):
            self.assertEqual(m.configured_checks(), m.CHECKS)

    def test_each_channel_has_independent_alarm_and_snapshot_scope(self):
        from pathlib import Path
        checks = self.checks(Path('/scratch'))
        seen = {key: NOW for key in checks}
        seen['tracker-history'] = NOW - dt.timedelta(hours=27)
        missed = m.misses(NOW, seen, checks)
        self.assertEqual([x[0] for x in missed], ['tracker-history'])
        self.assertIn('[alarm tracker-history]', m.line(*missed[0], checks=checks))
        self.assertEqual(checks['tracker-history']['paths'], ('05_Analytics/history/snapshots',))
        self.assertEqual(checks['tracker']['paths'], ('05_Analytics/dashboard',))

    def test_missing_checkout_never_falls_back_to_engine(self):
        with patch.object(m, 'git') as git:
            self.assertIsNone(m.last_seen({'kind': 'commit', 'root': None}))
            git.assert_not_called()

    def test_failed_fetch_does_not_use_stale_remote_tracking_ref(self):
        with patch.object(m, 'git', return_value=None) as git, patch.object(m, 'RETRY_PAUSE_S', 0):
            self.assertIs(m.last_seen({'kind': 'commit', 'grep': '^Channel tracker'}), m.UNCHECKED)
            self.assertEqual(git.call_count, 2)  # one fetch, one retry; never a log of the stale ref

    def test_failed_read_retries_once_and_uses_the_second_read(self):
        """J7042: 19:24Z on 24 Dec 2026 said "tracker missed" although that day's snapshot was on main."""
        stamp = "2026-12-24T06:41:00+00:00"
        with patch.object(m, 'git', side_effect=[None, "", stamp]) as git, patch.object(m, 'RETRY_PAUSE_S', 0):
            self.assertEqual(m.last_seen({'kind': 'commit', 'grep': '^Channel tracker'}), m.parse(stamp))
            self.assertEqual(git.call_count, 3)

    def test_failed_log_read_is_could_not_check_not_missed(self):
        with patch.object(m, 'git', side_effect=["", None, "", None]), patch.object(m, 'RETRY_PAUSE_S', 0):
            seen = m.last_seen({'kind': 'commit', 'grep': '^Channel tracker'})
        self.assertIs(seen, m.UNCHECKED)
        s = fresh(); s["tracker"] = seen
        miss = m.misses(NOW, s)
        self.assertEqual([x[0] for x in miss], ["tracker"])
        text = m.line(*miss[0])
        self.assertTrue(text.startswith("[alarm tracker] tracker could not check"))
        self.assertNotIn("missed", text)

    def test_a_clean_read_with_no_mark_is_still_missed_without_retry(self):
        with patch.object(m, 'git', side_effect=["", ""]) as git, patch.object(m, 'RETRY_PAUSE_S', 0):
            self.assertIsNone(m.last_seen({'kind': 'commit', 'grep': '^Channel tracker'}))
            self.assertEqual(git.call_count, 2)
        s = fresh(); s["tracker"] = None
        self.assertIn("tracker missed: no record available in 14 days.", m.line(*m.misses(NOW, s)[0]))

    def test_exit_code_two_when_only_could_not_check(self):
        with patch.object(engine_guard, 'refusal', return_value=None), \
                patch.object(m, 'configured_checks', return_value={"tracker": dict(m.CHECKS["tracker"])}), \
                patch.object(m, 'last_seen', return_value=m.UNCHECKED):
            self.assertEqual(m.main(['--no-fetch']), 2)

    def test_git_timeout_and_nonzero_are_unavailable_without_diagnostics(self):
        import subprocess
        with patch.object(m.subprocess, 'run', side_effect=subprocess.TimeoutExpired('git', 30)):
            self.assertIsNone(m.git('fetch'))
        with patch.object(m.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, 'sensitive', 'sensitive')):
            self.assertIsNone(m.git('fetch'))

    def test_real_git_subject_and_scope_do_not_count_reports_as_snapshots(self):
        import subprocess, tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(*args):
                return subprocess.run(['git', '-C', str(root), *args], check=True,
                                      capture_output=True, text=True).stdout.strip()
            git('init', '-q')
            def commit(path, subject):
                file = root / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(subject)
                git('add', '.')
                git('-c', 'user.name=Test', '-c', 'user.email=test', 'commit', '-qm', subject)
                git('update-ref', 'refs/remotes/origin/main', 'HEAD')
            check = dict(self.checks(root)['tracker-science'], root=root)
            commit('05_Analytics/science/REPORT.md', 'Channel tracker: daily analytics records')
            self.assertIsNone(m.last_seen(check, fetch=False))
            commit('05_Analytics/science/snapshots/today.json', 'unrelated manual change')
            self.assertIsNone(m.last_seen(check, fetch=False))
            commit('05_Analytics/science/snapshots/today.json', 'Channel tracker: daily analytics records')
            self.assertIsNotNone(m.last_seen(check, fetch=False))
            other = dict(self.checks(root)['tracker-history'], root=root)
            self.assertIsNone(m.last_seen(other, fetch=False))
            commit('05_Analytics/history/snapshots/today.json', 'Channel tracker 2026-11-20')
            self.assertIsNotNone(m.last_seen(other, fetch=False))


class PostMissesAndBeatFetch(unittest.TestCase):
    def test_post_misses_posts_once_and_dedupes_within_22_hours(self):
        posted = []
        since_seen = []

        class FakeThread:
            PR = 264

            @staticmethod
            def api(method, path, body=None):
                if method == "GET":
                    since_seen.append(path)
                    return [{"body": b, "trusted": True} for b in posted]
                if method == "POST":
                    posted.append(body["body"])
                    return {"id": len(posted)}
                raise AssertionError(method)

            @staticmethod
            def trusted(comment):
                return bool(comment.get("trusted"))

        found = [("mini", 2.5, 1.25)]
        self.assertEqual(m.post_misses(found, NOW, thread=FakeThread), ["mini"])
        self.assertEqual(len(posted), 1)
        self.assertTrue(posted[0].startswith("[alarm mini]"))
        self.assertIn("since=2026-11-03T14:00:00Z", since_seen[0])  # 22 h before NOW
        # Second call sees the first post in the 22 h window and does not post again.
        self.assertEqual(m.post_misses(found, NOW + dt.timedelta(minutes=20), thread=FakeThread), [])
        self.assertEqual(len(posted), 1)

    def test_beat_last_seen_fetches_into_single_branch_clone_and_rejects_unreadable(self):
        import json, subprocess, tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(cwd, *args):
                return subprocess.run(['git', '-C', str(cwd), *args], check=True,
                                      capture_output=True, text=True).stdout.strip()
            git(root, 'init', '-q', '--bare', '-b', 'main', str(root / 'origin.git'))
            git(root, 'clone', '-q', str(root / 'origin.git'), str(root / 'writer'))
            w = root / 'writer'
            git(w, 'config', 'user.name', 'Test')
            git(w, 'config', 'user.email', 'test@example.invalid')
            git(w, 'commit', '--allow-empty', '-qm', 'init')
            git(w, 'push', '-q', 'origin', 'main')
            # Push a parentless mini-heartbeat branch like the Mini relay does.
            def push_beat(content):
                blob = subprocess.run(['git', '-C', str(w), 'hash-object', '-w', '--stdin'],
                                      input=content, check=True, capture_output=True, text=True).stdout.strip()
                tree = subprocess.run(['git', '-C', str(w), 'mktree'],
                                      input=f"100644 blob {blob}\theartbeat.json\n",
                                      check=True, capture_output=True, text=True).stdout.strip()
                commit = subprocess.run(['git', '-C', str(w), 'commit-tree', tree, '-m', 'beat'],
                                        check=True, capture_output=True, text=True).stdout.strip()
                git(w, 'push', '-q', '-f', 'origin', f'{commit}:refs/heads/mini-heartbeat')

            push_beat(json.dumps({"at": "2026-11-04T11:30:00Z"}) + "\n")
            # Shallow single-branch clone of main only (like the MacBook worker's STUDIO clone).
            git(root, 'clone', '-q', '--depth', '1', '--single-branch', '-b', 'main',
                str(root / 'origin.git'), str(root / 'worker'))
            check = dict(m.CHECKS["mini"], root=root / 'worker')
            self.assertEqual(m.last_seen(check, fetch=True), dt.datetime(2026, 11, 4, 11, 30, tzinfo=UTC))
            # Unreadable JSON returns None.
            push_beat("not-json\n")
            self.assertIsNone(m.last_seen(check, fetch=True))
            # Failed fetch returns None even when an older remote-tracking ref exists.
            push_beat(json.dumps({"at": "2026-11-04T09:00:00Z"}) + "\n")
            self.assertIsNotNone(m.last_seen(check, fetch=True))
            with patch.object(m, 'git', return_value=None) as g, patch.object(m, 'RETRY_PAUSE_S', 0):
                self.assertIs(m.last_seen(check, fetch=True), m.UNCHECKED)
                self.assertEqual(g.call_count, 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
