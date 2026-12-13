#!/usr/bin/env python3
"""Tests for scripts/mini_repair.py on throwaway git repos: a stuck shared checkout gets back to origin/main and
nothing local is lost (Ben, 14 Oct 2026)."""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mini_repair as mr  # noqa: E402


def sh(cwd, *args):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise AssertionError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


class Repos(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = pathlib.Path(self.tmp.name)
        self.home = t / "home"
        self.home.mkdir()
        self._home = mr.HOME
        mr.HOME = self.home
        env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        identity_env = patch.dict(os.environ, env)
        identity_env.start()
        self.addCleanup(identity_env.stop)
        self.origin = t / "origin.git"
        sh(t, "init", "-q", "--bare", "-b", "main", str(self.origin))
        seed = t / "seed"
        sh(t, "clone", "-q", str(self.origin), str(seed))
        (seed / "a.txt").write_text("one\n")
        sh(seed, "add", "-A")
        sh(seed, "commit", "-qm", "one")
        sh(seed, "push", "-q", "origin", "HEAD:main")
        self.mini = t / "mini"
        sh(t, "clone", "-q", str(self.origin), str(self.mini))
        # main moves on: a new QA record (the kind that blocked the Mini's pull) and an edit
        (seed / "qa").mkdir()
        (seed / "qa" / "report_v04.json").write_text('{"upstream": true}\n')
        (seed / "a.txt").write_text("two\n")
        sh(seed, "add", "-A")
        sh(seed, "commit", "-qm", "two")
        sh(seed, "push", "-q", "origin", "HEAD:main")
        self.seed = seed

    def tearDown(self):
        mr.HOME = self._home
        self.tmp.cleanup()

    def test_untracked_file_that_blocks_the_pull_moves_to_rescue(self):
        (self.mini / "qa").mkdir()
        (self.mini / "qa" / "report_v04.json").write_text('{"local": true}\n')
        (self.mini / "notes.txt").write_text("unrelated local file\n")
        self.assertNotEqual(subprocess.run(["git", "pull", "-q", "--ff-only"], cwd=self.mini, capture_output=True).returncode, 0)
        dry = mr.unblock(self.mini, False, "2026-10-14")
        self.assertIn("would move 1 untracked file(s)", " ".join(dry["actions"]))
        self.assertTrue((self.mini / "qa" / "report_v04.json").read_text().startswith('{"local"'))   # dry run touched nothing
        res = mr.unblock(self.mini, True, "2026-10-14")
        self.assertTrue(res["ok"], res)
        self.assertEqual((self.mini / "a.txt").read_text(), "two\n")
        kept = self.home / "_desk" / "rescue" / "2026-10-14" / "mini" / "qa" / "report_v04.json"
        self.assertEqual(kept.read_text(), '{"local": true}\n')
        self.assertTrue((self.mini / "notes.txt").exists())   # untracked files that don't block stay put

    def test_tracked_edit_is_stashed_not_lost(self):
        (self.mini / "a.txt").write_text("local edit\n")
        res = mr.unblock(self.mini, True, "2026-10-14")
        self.assertTrue(res["ok"], res)
        self.assertEqual((self.mini / "a.txt").read_text(), "two\n")
        self.assertIn("mini_repair 2026-10-14", sh(self.mini, "stash", "list"))
        self.assertIn("local edit", sh(self.mini, "stash", "show", "-p"))

    def test_divergent_commits_go_to_a_rescue_branch_first(self):
        (self.mini / "b.txt").write_text("local commit\n")
        sh(self.mini, "add", "-A")
        sh(self.mini, "commit", "-qm", "local only")
        local = sh(self.mini, "rev-parse", "HEAD")
        res = mr.unblock(self.mini, True, "2026-10-14")
        self.assertTrue(res["ok"], res)
        self.assertEqual(sh(self.mini, "rev-parse", "HEAD"), sh(self.mini, "rev-parse", "origin/main"))
        self.assertEqual(sh(self.origin, "rev-parse", "refs/heads/rescue/mini-2026-10-14-mini"), local)

    def test_rewritten_origin_history_is_never_pushed(self):
        # J3532/J5305: origin's history rewritten (no shared commit); a rescue push would bring the old history back
        sh(self.seed, "checkout", "-q", "--orphan", "rewritten")
        sh(self.seed, "commit", "-qm", "rewritten root")
        sh(self.seed, "push", "-q", "-f", "origin", "rewritten:main")
        before = sh(self.mini, "rev-parse", "HEAD")
        res = mr.unblock(self.mini, True, "2026-12-10")
        self.assertFalse(res["ok"], res)
        self.assertIn("fresh clone", " ".join(res["actions"]))
        self.assertEqual(sh(self.mini, "rev-parse", "HEAD"), before)
        self.assertNotIn("rescue", sh(self.origin, "for-each-ref", "--format=%(refname)"))

    def test_clean_checkout_just_fast_forwards(self):
        res = mr.unblock(self.mini, True, "2026-10-14")
        self.assertTrue(res["ok"])
        self.assertIn("fast-forwarded", " ".join(res["actions"]))
        self.assertTrue(mr.unblock(self.mini, True, "2026-10-14")["ok"])

    def test_not_on_main_is_left_alone(self):
        sh(self.mini, "switch", "-qc", "work")
        res = mr.unblock(self.mini, True, "2026-10-14")
        self.assertFalse(res["ok"])
        self.assertIn("left alone", res["actions"][0])

    def test_temp_worktrees_go_only_when_clean_and_pushed(self):
        sh(self.mini, "fetch", "-q", "origin")
        tmp = pathlib.Path(tempfile.mkdtemp(dir="/tmp"))
        clean, dirty, unpushed = tmp / "clean", tmp / "dirty", tmp / "unpushed"
        sh(self.mini, "worktree", "add", "-q", "--detach", str(clean), "origin/main")
        sh(self.mini, "worktree", "add", "-q", "--detach", str(dirty), "origin/main")
        (dirty / "a.txt").write_text("work in progress\n")
        sh(self.mini, "worktree", "add", "-q", "--detach", str(unpushed), "origin/main")
        (unpushed / "c.txt").write_text("c\n")
        sh(unpushed, "add", "-A")
        sh(unpushed, "commit", "-qm", "not pushed")
        try:
            got = {pathlib.Path(w["path"]).name: mr.removable(self.mini, w) for w in mr.worktrees(self.mini)}
            self.assertEqual(got["clean"], (True, "clean, everything pushed"))
            self.assertEqual(got["dirty"][0], False)
            self.assertEqual(got["unpushed"], (False, "has commits that aren't on origin"))
            rep = mr.repair(True, repos=[self.mini], do_caches=False, scan=False)
            self.assertFalse(clean.exists())
            self.assertTrue(dirty.exists() and unpushed.exists())
            self.assertTrue(rep["checkouts"][0]["ok"])
        finally:
            subprocess.run(["rm", "-rf", str(tmp)])


class CachesOnly(unittest.TestCase):
    """The relay's weekly clean (Ben, 9 Nov 2026): caches only, no checkout touched."""
    def test_caches_only_runs_no_checkout_step(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as home, mock.patch.object(mr, "HOME", pathlib.Path(home)), \
                mock.patch.object(mr, "cache_steps", return_value=[("fake cache", ["true"])]), \
                mock.patch.object(mr, "unblock", side_effect=AssertionError("checkout touched")), \
                mock.patch.object(mr, "git", side_effect=AssertionError("git run")):
            rep = mr.repair(apply=True, repos=[], scan=False)
        self.assertEqual(rep["checkouts"], [])
        self.assertTrue(rep["caches"][0].startswith("fake cache: ok"))


class GeminiSessions(unittest.TestCase):
    """Ben, 3 Dec 2026: Gemini's session records go after 7 days; what it made, and what a record cites, stays."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = pathlib.Path(self.tmp.name) / "antigravity-cli"
        self.repo = pathlib.Path(self.tmp.name) / "repo"
        sh(pathlib.Path(self.tmp.name), "init", "-q", "-b", "main", str(self.repo))

    def sid(self, n):
        return f"{n:08x}-0000-4000-8000-000000000000"

    def make(self, n, days, wal_days=None):
        db = self.base / "conversations" / f"{self.sid(n)}.db"
        brain = self.base / "brain" / self.sid(n)
        (brain / ".system_generated" / "logs" / "media").mkdir(parents=True)
        (brain / "scratch").mkdir()
        db.parent.mkdir(exist_ok=True)
        files = [db, brain / ".system_generated" / "logs" / "media" / "step_2_media_0.mp4", brain / "scratch" / "made.wav",
                 brain / "plate_123.jpg"]
        for f in files:
            f.write_text("x")
        if wal_days is not None:
            files.append(db.with_name(db.name + "-wal"))
            files[-1].write_text("x")
        for p in [*files, *[q for q in brain.rglob("*") if q.is_dir()], brain]:
            self.age(p, wal_days if p.name.endswith("-wal") else days)
        return db, brain

    def age(self, p, days):
        at = mr.time.time() - days * 86400
        os.utime(p, (at, at))

    def prune(self, apply=True):
        return mr.prune_sessions(apply, base=self.base, repos=[self.repo])

    def test_old_records_go_and_what_gemini_made_stays(self):
        db, brain = self.make(1, 8)
        new_db, new_brain = self.make(2, 6)
        self.assertIn("would delete 1 ", self.prune(False)[0])
        self.assertTrue(db.exists() and (brain / ".system_generated").exists())   # dry run touched nothing
        self.assertIn("deleted 1 ", self.prune()[0])
        self.assertFalse(db.exists() or (brain / ".system_generated").exists())
        self.assertTrue((brain / "scratch" / "made.wav").exists() and (brain / "plate_123.jpg").exists())
        self.assertTrue(new_db.exists() and (new_brain / ".system_generated").exists())
        self.assertEqual(self.prune(), [])   # nothing left to do

    def test_a_recent_journal_or_note_keeps_the_whole_session(self):
        db, _ = self.make(1, 30, wal_days=0)
        db2, brain2 = self.make(2, 30)
        self.age(brain2 / "scratch" / "made.wav", 1)
        self.assertEqual(self.prune(), [])
        self.assertTrue(db.exists() and db2.exists())

    def test_a_session_a_record_cites_stays(self):
        db, brain = self.make(1, 30)
        (self.repo / "REVIEW.md").write_text(f"evidence: /Users/x/brain/{self.sid(1)}/.system_generated/a.wav\n")
        sh(self.repo, "add", "-A")
        self.assertIn("deleted 0 ", self.prune()[0])
        self.assertIn("kept 1 ", self.prune()[0])
        self.assertTrue(db.exists() and (brain / ".system_generated").exists())

    def test_unreadable_records_delete_nothing(self):
        from unittest import mock
        db, _ = self.make(1, 30)
        with mock.patch.object(mr, "git", return_value=subprocess.CompletedProcess([], 128, "", "broken")):
            self.assertIn("left alone", self.prune()[0])
        self.assertTrue(db.exists())

    def test_links_and_other_names_are_never_followed(self):
        outside = pathlib.Path(self.tmp.name) / "outside"
        outside.mkdir()
        (outside / "master.mp4").write_text("x")
        _, brain = self.make(1, 30)
        link = brain / ".system_generated" / "link"
        link.symlink_to(outside)
        at = mr.time.time() - 30 * 86400
        os.utime(link, (at, at), follow_symlinks=False)
        self.age(brain / ".system_generated", 30)
        (self.base / "brain" / self.sid(9)).symlink_to(outside)
        other = self.base / "conversations" / "notes.db"
        other.write_text("x")
        self.age(other, 30)
        self.assertIn("deleted 1 ", self.prune()[0])
        self.assertTrue((outside / "master.mp4").exists() and other.exists())

    def test_the_clean_up_runs_it_and_survives_its_failure(self):
        from unittest import mock
        with mock.patch.object(mr, "cache_steps", return_value=[]), \
                mock.patch.object(mr, "prune_sessions", return_value=["x"]) as p:
            self.assertEqual(mr.repair(apply=True, repos=[], scan=False)["sessions"], ["x"])
            p.assert_called_once_with(True)
            mr.repair(apply=True, repos=[], do_caches=False, scan=False)
            p.assert_called_once_with(True)   # a pull repair alone doesn't prune
        with mock.patch.object(mr, "cache_steps", return_value=[]), \
                mock.patch.object(mr, "prune_sessions", side_effect=OSError("no")):
            self.assertIn("failed", mr.repair(apply=True, repos=[], scan=False)["sessions"][0])


if __name__ == "__main__":
    unittest.main()
