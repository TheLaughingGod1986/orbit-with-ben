"""J5567: studio commits and pushes refuse any identity but the role one; the relay never uses GitHub's merge API."""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import git_identity
import jobs
import studio

ROLE = "acct-0123456789ab@example.invalid"
PERSONAL = "someone@" + "gmail.com"          # built, so no literal personal address sits in the repo


def git(root, *args, env=None):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True, env=env).stdout.strip()


class Fixture(unittest.TestCase):
    def runTest(self):
        pass

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = pathlib.Path(self.tmp.name)
        self.remote, self.work = root / "remote.git", root / "work"
        subprocess.run(["git", "init", "--bare", "-q", str(self.remote)], check=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.work)], check=True)
        git(self.work, "config", "user.name", "Ben")
        git(self.work, "config", "user.email", ROLE)
        self.films = self.work / "02_Video-Projects"
        (self.films / "001_Test").mkdir(parents=True)
        studio.save(self.films / "001_Test" / "status.json", {"film": "001", "title": "T", "stages": {}, "claims": [], "next": ""})
        studio.write_status(self.films)
        self.queue = self.work / "jobs" / "queue.json"
        jobs.save({"next_id": 1, "jobs": []}, self.queue)
        (self.work / "JOBS.md").write_text("queue\n")
        git(self.work, "add", ".")
        git(self.work, "commit", "-qm", "base")
        git(self.work, "remote", "add", "origin", str(self.remote))
        git(self.work, "push", "-q", "origin", "main")
        for mod, pairs in ((studio, [("ROOT", self.work), ("FILMS", self.films)]),
                           (jobs, [("ROOT", self.work), ("QUEUE", self.queue), ("JOBS_MD", self.work / "JOBS.md")])):
            for name, value in pairs:
                p = patch.object(mod, name, value)
                p.start()
                self.addCleanup(p.stop)
        p = patch.dict(os.environ, {"STUDIO_IDENTITY_GUARD": "1"})
        p.start()
        self.addCleanup(p.stop)
        p = patch("engine_guard.require_active", lambda *a, **k: None)
        p.start()
        self.addCleanup(p.stop)

    def write(self):
        def apply(data):
            data["note"] = "x"
            return "ok", None, []
        return jobs.with_git(apply, "metadata")


class Identity(Fixture):
    def test_allowed_forms(self):
        self.assertTrue(git_identity.allowed(ROLE))
        self.assertTrue(git_identity.allowed("noreply@anthropic.com"))
        for bad in (PERSONAL, "", "t@t", "acct-xyz@example.invalid", "acct-0123456789ab@example.com"):
            self.assertFalse(git_identity.allowed(bad), bad)

    def test_role_identity_commits_and_pushes(self):
        self.assertEqual(self.write(), ("ok", None))
        self.assertEqual(git(self.remote, "log", "-1", "--format=%ae %ce", "main"), f"{ROLE} {ROLE}")

    def test_personal_config_refused_nothing_pushed(self):
        before = git(self.remote, "rev-parse", "main")
        git(self.work, "config", "user.email", PERSONAL)
        out, err = self.write()
        self.assertIsNone(out)
        self.assertIn("not the studio role identity", err)
        self.assertNotIn(PERSONAL, err)
        self.assertEqual(git(self.remote, "rev-parse", "main"), before)

    def test_personal_committer_env_refused(self):
        with patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": PERSONAL}):
            self.assertIn("committer", self.write()[1])

    def test_unguarded_local_repo_untouched(self):
        with patch.dict(os.environ, {"STUDIO_IDENTITY_GUARD": ""}):
            git(self.work, "config", "user.email", "t@t")
            self.assertIsNone(git_identity.refuse_reason(self.work))

    def test_github_remote_is_guarded_even_without_env(self):
        with patch.dict(os.environ, {"STUDIO_IDENTITY_GUARD": ""}):
            git(self.work, "remote", "set-url", "origin", "https://github.com/x/y.git")
            git(self.work, "config", "user.email", "t@t")
            self.assertIsNotNone(git_identity.refuse_reason(self.work))

    def test_pre_push_flags_personal_commits_only(self):
        base = git(self.work, "rev-parse", "HEAD")
        (self.work / "a").write_text("a")
        git(self.work, "add", "a")
        env = dict(os.environ, GIT_AUTHOR_EMAIL=PERSONAL)
        git(self.work, "commit", "-qm", "personal", env=env)
        bad = git(self.work, "rev-parse", "HEAD")
        lines = [f"refs/heads/main {bad} refs/heads/main {base}"]
        self.assertEqual(git_identity.personal_in_push(self.work, lines), [bad])
        self.assertEqual(git_identity.personal_in_push(self.work, [f"refs/heads/main {base} refs/heads/main {base}"]), [])


class NoMergeApi(unittest.TestCase):
    def test_relay_has_no_github_merge_call(self):
        src = (pathlib.Path(__file__).resolve().parent / "chief_relay.py").read_text()
        self.assertNotIn('"gh", "pr", "merge"', src)
        self.assertNotRegex(src, r"pulls/[^\"']*/merge")

    def test_local_merge_builds_role_merge_and_pushes(self):
        import chief_relay
        fx = Fixture()
        fx.setUp()
        try:
            git(fx.work, "checkout", "-qb", "feat")
            (fx.work / "f").write_text("f")
            git(fx.work, "add", "f")
            git(fx.work, "commit", "-qm", "feat")
            head = git(fx.work, "rev-parse", "HEAD")
            git(fx.work, "push", "-q", "origin", f"{head}:refs/pull/7/head")
            git(fx.work, "checkout", "-q", "main")
            sha, why = chief_relay.local_merge("x/y", 7, head, "feat", checkout=fx.work)
            self.assertEqual(why, "")
            self.assertEqual(git(fx.remote, "rev-parse", "main"), sha)
            self.assertEqual(git(fx.remote, "log", "-1", "--format=%P %ae %ce", sha).split()[1:], [head, ROLE, ROLE])
            self.assertEqual(chief_relay.local_merge("x/y", 7, "0" * 40, checkout=fx.work)[0], "")
        finally:
            fx.doCleanups()
            fx.tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
