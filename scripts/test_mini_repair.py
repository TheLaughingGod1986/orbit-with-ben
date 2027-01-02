#!/usr/bin/env python3
"""Tests for scripts/mini_repair.py on throwaway git repos: a stuck shared checkout gets back to origin/main and
nothing local is lost (Ben, 14 Oct 2026)."""
import io
import json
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


class DeskWorktrees(unittest.TestCase):
    """J6987 (24 Dec 2026): weekly --caches-only also removes finished, clean, merged/pushed, unused, >48 h
    ~/_desk worktrees (apart from known caches) and lists every refused one; dry run by default."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        t = pathlib.Path(self.tmp.name)
        self.home = t / "home"
        self.desk = self.home / "_desk"
        self.desk.mkdir(parents=True)
        home_patch = patch.object(mr, "HOME", self.home)
        home_patch.start()
        self.addCleanup(home_patch.stop)
        env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        identity_env = patch.dict(os.environ, env)
        identity_env.start()
        self.addCleanup(identity_env.stop)

        self.origin = t / "origin.git"
        sh(t, "init", "-q", "--bare", "-b", "main", str(self.origin))
        seed = t / "seed"
        sh(t, "clone", "-q", str(self.origin), str(seed))
        (seed / ".gitignore").write_text(
            "__pycache__/\n*.pyc\n.pytest_cache/\nnode_modules/\n.next/\n.DS_Store\n"
            "*.png\n*.jpg\n*.log\n*.mp4\n*.wav\n.env\nout/\n"
        )
        (seed / "a.txt").write_text("one\n")
        sh(seed, "add", "-A")
        sh(seed, "commit", "-qm", "init")
        sh(seed, "push", "-q", "origin", "HEAD:main")
        self.seed = seed

        self.repo = t / "repo"
        sh(t, "clone", "-q", str(self.origin), str(self.repo))
        self.queue_path = self.repo / "jobs" / "queue.json"
        self._write_queue([
            {"id": "J6001", "status": "done"},
            {"id": "J6002", "status": "open"},
            {"id": "J6003", "status": "claimed"},
            {"id": "J6004", "status": "blocked"},
            {"id": "J6005", "status": "cancelled"},
        ], archived=[
            {"id": "J5001", "status": "done"},
        ])

    def _write_queue(self, active, archived=()):
        self.queue_path.parent.mkdir(parents=True, exist_ok=True)
        self.queue_path.write_text(json.dumps({"next_id": 7000, "jobs": active}, indent=2) + "\n")
        if archived:
            arch = self.queue_path.parent / "archive" / "queue_2026-11.json"
            arch.parent.mkdir(parents=True, exist_ok=True)
            arch.write_text(json.dumps({"version": 1, "jobs": list(archived)}, indent=2) + "\n")

    def _age(self, wt: pathlib.Path, hours: float):
        at = mr.time.time() - hours * 3600
        roots = [wt]
        gd = mr._worktree_gitdir(self.repo, wt)
        if gd is not None:
            roots.append(gd)
        for root in roots:
            paths = sorted(root.rglob("*"), reverse=True)
            for p in [*paths, root]:
                os.utime(p, (at, at), follow_symlinks=False)

    def _make_wt(self, rel: str, *, branch: str | None = None, commit_msg: str | None = None,
                 push: bool = True, merge: bool = False, age_hours: float = 72) -> pathlib.Path:
        wt = self.desk / rel
        wt.parent.mkdir(parents=True, exist_ok=True)
        if branch:
            sh(self.repo, "worktree", "add", "-q", "-b", branch, str(wt), "origin/main")
        else:
            sh(self.repo, "worktree", "add", "-q", "--detach", str(wt), "origin/main")
        if commit_msg:
            fname = f"work_{abs(hash((rel, commit_msg))) % 100000}.txt"
            (wt / fname).write_text(commit_msg + "\n")
            sh(wt, "add", "-A")
            sh(wt, "commit", "-qm", commit_msg)
            if push and branch:
                sh(wt, "push", "-q", "origin", f"HEAD:refs/heads/{branch}")
                sh(self.repo, "fetch", "-q", "origin")
            elif push:
                sh(wt, "push", "-q", "origin", "HEAD:refs/heads/pushed-detached")
                sh(self.repo, "fetch", "-q", "origin")
            if merge:
                head = sh(wt, "rev-parse", "HEAD")
                sh(self.repo, "merge", "-q", "--no-ff", head, "-m", f"merge {commit_msg}")
        self._age(wt, age_hours)
        return wt

    def _wt_entry(self, wt: pathlib.Path) -> dict:
        target = str(wt.resolve())
        for w in mr.worktrees(self.repo):
            if str(pathlib.Path(w["path"]).resolve()) == target:
                return w
        raise AssertionError(f"worktree {wt} not registered")

    def _run_caches_only(self, apply: bool = False):
        with patch.object(mr, "cache_steps", return_value=[]), \
                patch.object(mr, "prune_sessions", return_value=[]), \
                patch.object(mr, "unblock", side_effect=AssertionError("checkout touched")):
            return mr.repair(apply=apply, repos=[self.repo], do_caches=True, scan=False,
                             do_checkouts=False, queue_path=self.queue_path)

    # ---- happy paths & CLI ----

    def test_dry_run_by_default_and_apply_removes_eligible_pushed_worktree(self):
        wt = self._make_wt("J6001cc/wt", branch="codex/J6001-fix", commit_msg="pushed work", push=True, age_hours=72)
        # Dry run via main(["--caches-only", "--json"]) touches nothing
        buf = io.StringIO()
        with patch.object(mr, "REPOS", (self.repo,)), \
                patch.object(mr, "cache_steps", return_value=[]), \
                patch.object(mr, "prune_sessions", return_value=[]), \
                patch.object(mr, "unblock", side_effect=AssertionError("checkout touched")), \
                patch("sys.stdout", buf):
            rc = mr.main(["--caches-only", "--json"])
        self.assertEqual(rc, 0)
        dry = json.loads(buf.getvalue())
        self.assertEqual(dry["checkouts"], [])
        self.assertEqual(len(dry["worktrees"]), 1)
        self.assertIn(": would remove (J6001 done, clean, pushed, older than 48 h)", dry["worktrees"][0])
        self.assertTrue(wt.exists())

        # Verify dry run did not bump index mtime (thanks to --no-optional-locks)
        gd = mr._worktree_gitdir(self.repo, wt)
        self.assertLess(mr._newest([wt, gd]), mr.time.time() - 48 * 3600)

        # Apply removes the worktree cleanly (without --force), keeps the branch, leaves shared checkout untouched
        real_git = mr.git
        seen_cmds = []

        def spy_git(repo, *args, **kw):
            seen_cmds.append(args)
            return real_git(repo, *args, **kw)

        with patch.object(mr, "git", side_effect=spy_git):
            applied = self._run_caches_only(apply=True)
        self.assertIn(": remove (J6001 done, clean, pushed, older than 48 h)", applied["worktrees"][0])
        self.assertFalse(wt.exists())
        remove_cmds = [a for a in seen_cmds if a[:2] == ("worktree", "remove")]
        self.assertEqual(len(remove_cmds), 1)
        self.assertNotIn("--force", remove_cmds[0])
        # Branch ref is preserved
        self.assertTrue(sh(self.repo, "branch", "--list", "codex/J6001-fix"))

    def test_merged_branch_without_remote_ref_is_removed(self):
        wt = self._make_wt("J6001-merged", branch="codex/J6001-merged", commit_msg="merged work",
                           push=False, merge=True, age_hours=60)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": remove (J6001 done, clean, merged, older than 48 h)", rep["worktrees"][0])
        self.assertFalse(wt.exists())

    def test_archived_done_job_and_branch_only_job_id_are_removed(self):
        wt = self._make_wt("wt-archived-fix", branch="macbook/J5001", commit_msg="archived job",
                           push=True, age_hours=72)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": remove (J5001 done, clean, pushed, older than 48 h)", rep["worktrees"][0])
        self.assertFalse(wt.exists())

    def test_known_caches_inside_worktree_are_allowed(self):
        wt = self._make_wt("J6001-caches", branch="codex/J6001-caches", commit_msg="cache test",
                           push=True, age_hours=72)
        (wt / "__pycache__").mkdir()
        (wt / "__pycache__" / "mod.pyc").write_text("x")
        (wt / ".pytest_cache" / "v" / "cache").mkdir(parents=True)
        (wt / ".pytest_cache" / "v" / "cache" / "stepwise").write_text("[]")
        (wt / "sub" / "node_modules" / "pkg").mkdir(parents=True)
        (wt / "sub" / "node_modules" / "pkg" / "index.js").write_text("1")
        (wt / ".next" / "cache").mkdir(parents=True)
        (wt / ".next" / "cache" / "a.json").write_text("{}")
        (wt / ".DS_Store").write_text("x")
        self._age(wt, 72)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": remove (", rep["worktrees"][0])
        self.assertFalse(wt.exists())

    def test_caches_only_ignores_tmp_worktrees_and_full_repair_avoids_duplicates(self):
        desk_wt = self._make_wt("J6001-desk", branch="codex/J6001-desk", commit_msg="desk", push=True, age_hours=72)
        tmp_dir = pathlib.Path(tempfile.mkdtemp(dir="/tmp"))
        self.addCleanup(lambda: subprocess.run(["rm", "-rf", str(tmp_dir)]))
        tmp_wt = tmp_dir / "tmp-clean"
        sh(self.repo, "worktree", "add", "-q", "--detach", str(tmp_wt), "origin/main")

        # --caches-only handles only ~/_desk worktrees (leaves /tmp worktree alone)
        rep_caches = self._run_caches_only(apply=False)
        self.assertEqual(len(rep_caches["worktrees"]), 1)
        self.assertIn("J6001-desk", rep_caches["worktrees"][0])
        self.assertTrue(tmp_wt.exists())

        # Full repair handles both /tmp and ~/_desk once each, no duplicates
        with patch.object(mr, "cache_steps", return_value=[]), \
                patch.object(mr, "prune_sessions", return_value=[]):
            rep_full = mr.repair(apply=False, repos=[self.repo], do_caches=False, scan=False,
                                 do_checkouts=True, queue_path=self.queue_path)
        self.assertEqual(len(rep_full["worktrees"]), 2)
        joined = "\n".join(rep_full["worktrees"])
        self.assertIn("J6001-desk: would remove (", joined)
        self.assertIn("tmp-clean: would remove (", joined)

    # ---- refusals: job status & queue ----

    def test_refuses_non_done_jobs(self):
        cases = [
            ("J6002", "open"),
            ("J6003", "claimed"),
            ("J6004", "blocked"),
            ("J6005", "cancelled"),
        ]
        wts = [self._make_wt(f"{jid}-wt", branch=f"codex/{jid}", commit_msg=jid, push=True, age_hours=72)
               for jid, _ in cases]
        rep = self._run_caches_only(apply=True)
        by_name = {pathlib.Path(line.split(": ", 1)[0]).name: line for line in rep["worktrees"]}
        for (jid, status), wt in zip(cases, wts):
            self.assertIn(f": keep (job {jid} is {status}, not done)", by_name[wt.name])
            self.assertTrue(wt.exists())

    def test_refuses_unknown_job_id(self):
        wt = self._make_wt("J9999-missing", branch="codex/J9999", commit_msg="x", push=True, age_hours=72)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (job J9999 not found in queue)", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    def test_refuses_missing_job_id_such_as_board_worktree(self):
        wt = self._make_wt("scratch/chief/board-wt/owb", age_hours=120)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (no job id in path or branch)", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    def test_refuses_ambiguous_job_ids(self):
        wt = self._make_wt("J6001-path", branch="codex/J5001-branch", commit_msg="x", push=True, age_hours=72)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (ambiguous job ids: J5001, J6001)", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    def test_refuses_when_queue_unreadable_or_missing(self):
        wt = self._make_wt("J6001-noq", branch="codex/J6001-noq", commit_msg="x", push=True, age_hours=72)
        self.queue_path.write_text("{not json")
        rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (cannot read job queue)", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    # ---- refusals: age (< 48 h) ----

    def test_refuses_worktree_newer_than_48_hours(self):
        wt = self._make_wt("J6001-fresh", branch="codex/J6001-fresh", commit_msg="fresh", push=True, age_hours=12)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (newer than 48 h", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    def test_refuses_old_worktree_with_recently_touched_file_or_gitdir(self):
        wt_file = self._make_wt("J6001-touched-file", branch="codex/J6001-tf", commit_msg="tf", push=True, age_hours=72)
        now_ts = mr.time.time() - 3600
        os.utime(wt_file / "a.txt", (now_ts, now_ts))

        wt_gd = self._make_wt("J6001-touched-gd", branch="codex/J6001-tg", commit_msg="tg", push=True, age_hours=72)
        gd = mr._worktree_gitdir(self.repo, wt_gd)
        os.utime(gd / "HEAD", (now_ts, now_ts))

        rep = self._run_caches_only(apply=True)
        self.assertEqual(len(rep["worktrees"]), 2)
        for line in rep["worktrees"]:
            self.assertIn(": keep (newer than 48 h", line)
        self.assertTrue(wt_file.exists() and wt_gd.exists())

    # ---- refusals: dirty tree ----

    def test_refuses_dirty_staged_or_untracked_tree(self):
        wt_mod = self._make_wt("J6001-mod", branch="codex/J6001-mod", commit_msg="m", push=True, age_hours=72)
        (wt_mod / "a.txt").write_text("edited\n")
        self._age(wt_mod, 72)

        wt_staged = self._make_wt("J6001-staged", branch="codex/J6001-staged", commit_msg="s", push=True, age_hours=72)
        (wt_staged / "staged.txt").write_text("staged\n")
        sh(wt_staged, "add", "staged.txt")
        self._age(wt_staged, 72)

        wt_untracked = self._make_wt("J6001-untracked", branch="codex/J6001-u", commit_msg="u", push=True, age_hours=72)
        (wt_untracked / "notes.txt").write_text("wip\n")
        self._age(wt_untracked, 72)

        rep = self._run_caches_only(apply=True)
        self.assertEqual(len(rep["worktrees"]), 3)
        for line in rep["worktrees"]:
            self.assertIn(": keep (has uncommitted changes)", line)
        self.assertTrue(wt_mod.exists() and wt_staged.exists() and wt_untracked.exists())

    # ---- refusals: unmerged and unpushed branch ----

    def test_refuses_branch_not_merged_or_pushed(self):
        wt_branch = self._make_wt("J6001-unpushed", branch="codex/J6001-unpushed", commit_msg="local only",
                                  push=False, merge=False, age_hours=72)
        wt_det = self._make_wt("J6001-det-unpushed", branch=None, commit_msg="detached local only",
                               push=False, merge=False, age_hours=72)
        rep = self._run_caches_only(apply=True)
        self.assertEqual(len(rep["worktrees"]), 2)
        for line in rep["worktrees"]:
            self.assertIn(": keep (branch is not merged or pushed)", line)
        self.assertTrue(wt_branch.exists() and wt_det.exists())

    # ---- refusals: git-ignored files outside known caches & media ----

    def test_refuses_non_cache_gitignored_files_and_media(self):
        samples = [
            ("J6001-png", "evidence.png"),
            ("J6001-log", "v06_submit.log"),
            ("J6001-env", ".env"),
            ("J6001-media", "out/clip.mp4"),
            ("J6001-media-in-cache", "node_modules/pkg/audio.wav"),
        ]
        wts = []
        for name, relfile in samples:
            wt = self._make_wt(name, branch=f"codex/{name}", commit_msg=name, push=True, age_hours=72)
            p = wt / relfile
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("keep me\n")
            self._age(wt, 72)
            wts.append((wt, relfile))

        # Also a nested git repo inside a gitignored directory
        wt_nested = self._make_wt("J6001-nested", branch="codex/J6001-nested", commit_msg="nested", push=True, age_hours=72)
        (wt_nested / "out" / "subrepo").mkdir(parents=True)
        sh(wt_nested / "out", "init", "-q", "subrepo")
        self._age(wt_nested, 72)
        wts.append((wt_nested, "out/subrepo/"))

        rep = self._run_caches_only(apply=True)
        by_name = {pathlib.Path(line.split(": ", 1)[0]).name: line for line in rep["worktrees"]}
        for wt, expected in wts:
            self.assertIn(": keep (has git-ignored file(s) outside known caches:", by_name[wt.name])
            self.assertIn(expected, by_name[wt.name])
            self.assertTrue(wt.exists())

    # ---- refusals: open files, open cwd, and open-check failure ----

    def test_refuses_when_file_or_cwd_is_open_in_worktree(self):
        wt_file = self._make_wt("J6001-open-file", branch="codex/J6001-of", commit_msg="of", push=True, age_hours=72)
        wt_cwd = self._make_wt("J6001-open-cwd", branch="codex/J6001-oc", commit_msg="oc", push=True, age_hours=72)
        proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"], cwd=str(wt_cwd))
        self.addCleanup(lambda: (proc.terminate(), proc.wait()))
        with open(wt_file / "a.txt", "r"):
            rep = self._run_caches_only(apply=True)
        self.assertEqual(len(rep["worktrees"]), 2)
        for line in rep["worktrees"]:
            self.assertIn(": keep (has open files or processes", line)
        self.assertTrue(wt_file.exists() and wt_cwd.exists())

    def test_refuses_fail_closed_when_open_check_fails(self):
        wt = self._make_wt("J6001-lsof-fail", branch="codex/J6001-lf", commit_msg="lf", push=True, age_hours=72)
        with patch.object(mr, "open_in", return_value=(None, "lsof unavailable")):
            rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (cannot check open files (lsof unavailable))", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    # ---- refusals: locked worktree & symlinks ----

    def test_refuses_locked_worktree(self):
        wt = self._make_wt("J6001-locked", branch="codex/J6001-locked", commit_msg="locked", push=True, age_hours=72)
        sh(self.repo, "worktree", "lock", str(wt))
        self._age(wt, 72)
        rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (worktree is locked)", rep["worktrees"][0])
        self.assertTrue(wt.exists())

    def test_refuses_symlinked_desk_or_worktree_path(self):
        outside = pathlib.Path(self.tmp.name) / "outside_target"
        outside.mkdir()
        (outside / "important.mp4").write_text("keep")

        # 1. Symlink component inside ~/_desk
        link_parent = self.desk / "linked"
        link_parent.symlink_to(outside)
        wt_dict = {"path": str(link_parent / "J6001"), "head": "", "branch": "", "locked": False}
        ok, why = mr.desk_removable(self.repo, wt_dict, {"J6001": "done"}, desk=self.desk)
        self.assertFalse(ok)
        self.assertIn("symlink", why)
        self.assertTrue((outside / "important.mp4").exists())

        # 2. ~/_desk itself is a symlink
        alt_home = pathlib.Path(self.tmp.name) / "alt_home"
        alt_home.mkdir()
        (alt_home / "_desk").symlink_to(outside)
        with patch.object(mr, "HOME", alt_home):
            rep = self._run_caches_only(apply=True)
        self.assertIn("~/_desk is a symlink: left alone", rep["worktrees"][0])
        self.assertTrue((outside / "important.mp4").exists())

    def test_refuses_when_touched_between_scan_and_remove(self):
        wt = self._make_wt("J6001-race", branch="codex/J6001-race", commit_msg="race", push=True, age_hours=72)
        real_remove = mr._remove_desk_worktree

        def touch_then_remove(repo, wt_path, keep_hours=mr.DESK_WORKTREE_KEEP_HOURS):
            os.utime(wt_path / "a.txt", None)
            return real_remove(repo, wt_path, keep_hours=keep_hours)

        with patch.object(mr, "_remove_desk_worktree", side_effect=touch_then_remove):
            rep = self._run_caches_only(apply=True)
        self.assertIn(": keep (touched again within 48 h)", rep["worktrees"][0])
        self.assertTrue(wt.exists())


class MiniWorkWarning(unittest.TestCase):
    """J7879: the report warns when the Mini's working SSD is mounted and under 20 GB free."""

    def test_warns_under_20_gb_and_is_quiet_above_or_unmounted(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)
            with patch.object(mr, "free_mb", return_value=1_747):
                line = mr.miniwork_warning(p)
            self.assertIn("MiniWork under 20 GB free (1,747 MB", line)
            with patch.object(mr, "free_mb", return_value=25 * 1024):
                self.assertEqual(mr.miniwork_warning(p), "")
        self.assertEqual(mr.miniwork_warning(pathlib.Path(d) / "gone"), "")

    def test_repair_report_carries_the_line(self):
        with patch.object(mr, "miniwork_warning", return_value="MiniWork under 20 GB free (1 MB at x)"), \
                patch.object(mr, "prune_worktrees", return_value=[]):
            rep = mr.repair(False, repos=[], do_caches=False, scan=False, do_checkouts=False)
        self.assertEqual(rep["miniwork"], "MiniWork under 20 GB free (1 MB at x)")


if __name__ == "__main__":
    unittest.main()
