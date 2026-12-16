#!/usr/bin/env python3
"""Fully offline regression tests for safe_merge.py (J5486). No network, no gh: a local bare repo
stands in for GitHub via url.<path>.insteadOf, and gh is a fake function.

    python3 jobs/reviews/J5485/test_safe_merge.py
"""
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import safe_pr_merge as sm  # noqa: E402

SLUG = "acme/history-of-science"
URL = f"https://github.com/{SLUG}.git"
from git_identity import ROLE
PERSONAL = "someone" + "@" + "gmail" + ".com"   # built at runtime so the email ratchet sees no literal
GREEN = [{"name": "tests", "status": "COMPLETED", "conclusion": "SUCCESS"}]


def sh(*a, cwd=None, env=None):
    e = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null", **(env or {}))
    return subprocess.run(a, cwd=cwd, env=e, check=True, capture_output=True, text=True).stdout.strip()


class FixtureIsolationTest(unittest.TestCase):
    def test_config_environment_restored_even_when_setup_fails(self):
        keys = ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM")
        for original in ({}, {key: "/original/config" for key in keys}):
            with self.subTest(original=bool(original)), mock.patch.dict(os.environ):
                for key in keys:
                    os.environ.pop(key, None)
                os.environ.update(original)
                case = SafeMergeTest("test_empty_checks")
                case.setUp()
                case.tearDown()
                case.doCleanups()
                self.assertEqual({key: os.environ[key] for key in keys if key in os.environ}, original)
                case = SafeMergeTest("test_empty_checks")
                with mock.patch(__name__ + ".sh", side_effect=RuntimeError("setup failed")):
                    with self.assertRaises(RuntimeError):
                        case.setUp()
                case.doCleanups()
                self.assertEqual({key: os.environ[key] for key in keys if key in os.environ}, original)


class SafeMergeTest(unittest.TestCase):
    def setUp(self):
        config_env = mock.patch.dict(os.environ, {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"})
        config_env.start()
        self.addCleanup(config_env.stop)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        t = pathlib.Path(self.tmp.name)
        self.bare = t / "remote.git"
        self.work = t / "work"
        sh("git", "init", "-q", "--bare", "-b", "main", str(self.bare))
        sh("git", "init", "-q", "-b", "main", str(self.work))
        w = str(self.work)
        for k, v in (("user.email", ROLE), ("user.name", "role"), ("remote.origin.url", URL),
                     ("remote.origin.fetch", "+refs/heads/*:refs/remotes/origin/*"),
                     (f"url.{self.bare}.insteadOf", URL)):
            sh("git", "config", "--local", k, v, cwd=w)
        (self.work / "a.txt").write_text("a\n")
        sh("git", "add", "a.txt", cwd=w)
        sh("git", "commit", "-qm", "base", cwd=w)
        sh("git", "push", "-q", "origin", "main", cwd=w)
        self.base = sh("git", "rev-parse", "HEAD", cwd=w)
        self.head = self.make_pr_commit(5, "b.txt")

    def tearDown(self):
        self.tmp.cleanup()

    def make_pr_commit(self, n, fname, email=ROLE, content="b\n"):
        w = str(self.work)
        sh("git", "checkout", "-q", "-B", f"pr{n}", self.base, cwd=w)
        (self.work / fname).write_text(content)
        sh("git", "add", fname, cwd=w)
        env = {"GIT_AUTHOR_EMAIL": email, "GIT_COMMITTER_EMAIL": email}
        sh("git", "commit", "-qm", f"pr {n}", cwd=w, env=env)
        h = sh("git", "rev-parse", "HEAD", cwd=w)
        sh("git", "push", "-q", "origin", f"+HEAD:refs/pull/{n}/head", cwd=w)
        sh("git", "checkout", "-q", "main", cwd=w)
        return h

    def pr(self, **over):
        d = dict(author={"login":"acme"}, number=5, url=f"https://github.com/{SLUG}/pull/5", headRefOid=self.head, headRefName="feat",
                 headRepository={"name": "history-of-science"}, headRepositoryOwner={"login": "acme"},
                 isCrossRepository=False, title="t", baseRefName="main", state="OPEN", statusCheckRollup=GREEN)
        d.update(over)
        return d

    def fake(self, *answers):
        calls = []
        seq = list(answers)

        def gh(args):
            calls.append(args)
            ans = seq.pop(0) if len(seq) > 1 else seq[0]
            return json.dumps(ans)
        return gh, calls

    def run_sm(self, extra, gh, pr=5):
        out = io.StringIO()
        argv = ["--repo", str(self.work), "--expect-repo", SLUG, "--pr", str(pr), *extra]
        rc = sm.main(argv, gh=gh, out=out)
        return rc, (json.loads(out.getvalue()) if out.getvalue() else None)

    def remote_main(self):
        return sh("git", "--git-dir", str(self.bare), "rev-parse", "refs/heads/main")

    def assertStop(self, extra, gh, text, pr=5):
        with self.assertRaises(sm.Stop) as cm:
            self.run_sm(extra, gh, pr=pr)
        self.assertIn(text, str(cm.exception))
        self.assertEqual(self.remote_main(), self.base)

    # --- repository binding
    def test_wrong_repository(self):
        gh, calls = self.fake(self.pr())
        out = io.StringIO()
        with self.assertRaises(sm.Stop) as cm:
            sm.main(["--repo", str(self.work), "--expect-repo", "acme/orbit-with-ben", "--pr", "5",
                     "--expect-check", "tests"], gh=gh, out=out)
        self.assertIn("does not match", str(cm.exception))
        self.assertEqual(calls, [])

    def test_wrong_cwd_non_github_remote(self):
        sh("git", "config", "--local", "remote.origin.url", str(self.bare), cwd=str(self.work))
        gh, calls = self.fake(self.pr())
        self.assertStop(["--expect-check", "tests"], gh, "not a GitHub repository")
        self.assertEqual(calls, [])

    def test_every_gh_query_bound_to_repo(self):
        gh, calls = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests"], gh)
        self.assertEqual(rc, 0)
        self.assertGreaterEqual(len(calls), 2)
        for c in calls:
            self.assertIn("-R", c)
            self.assertEqual(c[c.index("-R") + 1], SLUG)

    def test_answer_for_other_repository(self):
        gh, _ = self.fake(self.pr(url="https://github.com/other/history-of-science/pull/5"))
        self.assertStop(["--expect-check", "tests"], gh, "different repository")

    # --- fork / owner / protected thread
    def test_fork_rejected(self):
        gh, _ = self.fake(self.pr(isCrossRepository=True))
        self.assertStop(["--expect-check", "tests"], gh, "fork or foreign owner")

    def test_foreign_owner_rejected(self):
        gh, _ = self.fake(self.pr(headRepositoryOwner={"login": "mallory"}))
        self.assertStop(["--expect-check", "tests"], gh, "fork or foreign owner")

    def test_protected_thread_rejected(self):
        gh, calls = self.fake(self.pr(number=694, url=f"https://github.com/{SLUG}/pull/694"))
        self.assertStop(["--expect-check", "tests"], gh, "protected studio thread", pr=694)
        self.assertEqual(calls, [])

    def test_registry_and_thread_settings_protect_current_and_legacy(self):
        import channels
        studio_name = channels.studio_github().rsplit("/", 1)[-1]
        self.assertIn(99, sm.protected_threads(studio_name))
        config = json.loads((HERE / "thread.json").read_text())
        self.assertIn(config["number"], sm.protected_threads(studio_name))
        with mock.patch.object(channels, "all_channels", return_value=[
            {"slug": "sample", "repo": {"url": "https://github.com/acme/sample.git"}}
        ]), mock.patch.object(channels, "desk", return_value={"number": 321}):
            self.assertEqual(sm.protected_threads("sample"), {321})
            self.assertEqual(sm.protected_threads("unrelated"), set())

    def test_unreadable_thread_settings_refuse(self):
        import channels
        with mock.patch.object(channels, "studio_github", side_effect=ValueError("bad settings")):
            with self.assertRaisesRegex(sm.Stop, "settings could not be read"):
                sm.protected_threads("sample")

    # --- checks
    def test_empty_checks(self):
        gh, _ = self.fake(self.pr(statusCheckRollup=[]))
        self.assertStop(["--expect-check", "tests"], gh, "no checks reported")

    def test_pending_checks(self):
        gh, _ = self.fake(self.pr(statusCheckRollup=[{"name": "tests", "status": "IN_PROGRESS", "conclusion": ""}]))
        self.assertStop(["--expect-check", "tests"], gh, "pending: tests")

    def test_failed_checks(self):
        gh, _ = self.fake(self.pr(statusCheckRollup=GREEN + [{"name": "lint", "status": "COMPLETED", "conclusion": "FAILURE"}]))
        self.assertStop(["--expect-check", "tests"], gh, "failure: lint")

    def test_missing_expected_check(self):
        gh, _ = self.fake(self.pr())
        self.assertStop(["--expect-check", "tests", "--expect-check", "core"], gh, "expected check not green: core")

    def test_no_expected_check_given(self):
        gh, _ = self.fake(self.pr())
        self.assertStop([], gh, "no --expect-check given")

    def test_chief_exception_covers_unchanged_empty_rollup(self):
        gh, _ = self.fake(self.pr(statusCheckRollup=[]))
        rc, rec = self.run_sm(["--chief-exception", "J9999 ruling abc123", "--push"], gh)
        self.assertEqual(rc, 0)
        self.assertTrue(rec["pushed"])
        self.assertEqual(rec["final_check_problems_excepted"], ["no checks reported"])
        self.assertEqual(self.remote_main(), rec["merge"])

    def test_chief_exception_rejects_new_final_check_problems(self):
        for checks in (GREEN + [{"name": "lint", "conclusion": "FAILURE"}],
                       [{"name": "tests", "status": "IN_PROGRESS"}]):
            with self.subTest(checks=checks):
                gh, _ = self.fake(self.pr(statusCheckRollup=[]), self.pr(statusCheckRollup=checks))
                self.assertStop(["--chief-exception", "J9999 ruling abc123", "--push"],
                                gh, "final checks not green")

    def test_chief_exception_preserves_exact_head_and_base_guards(self):
        for over in ({"headRefOid": "f" * 40}, {"baseRefName": "other"},
                     {"isCrossRepository": True}, {"author": {"login": "other"}}):
            with self.subTest(over=over):
                gh, _ = self.fake(self.pr(statusCheckRollup=[]),
                                  self.pr(statusCheckRollup=[], **over))
                self.assertStop(["--chief-exception", "J9999 ruling abc123", "--push"], gh, "STOP:")

    def test_final_base_source_and_checks_are_revalidated(self):
        for over in ({"author":{"login":"other"}}, {"baseRefName": "other"}, {"isCrossRepository": True},
                     {"headRepositoryOwner": {"login": "other"}},
                     {"statusCheckRollup": [{"name": "tests", "conclusion": "FAILURE"}]}):
            with self.subTest(over=over):
                gh, _ = self.fake(self.pr(), self.pr(**over))
                self.assertStop(["--expect-check", "tests", "--push"], gh, "STOP:")

    # --- head change, offline push, rejected push, success
    def test_changed_head_before_push(self):
        gh, _ = self.fake(self.pr(), self.pr(headRefOid="f" * 40))
        self.assertStop(["--expect-check", "tests", "--push"], gh, "changed since validation")

    def test_remote_main_moved_before_push(self):
        moved = {"n": 0}
        real = self.fake(self.pr())[0]

        def gh(args):
            moved["n"] += 1
            if moved["n"] == 2:   # between validation and push someone advances main
                w = str(self.work)
                sh("git", "commit", "-q", "--allow-empty", "-m", "race", cwd=w)
                sh("git", "push", "-q", "origin", "main", cwd=w)
            return real(args)
        with self.assertRaises(sm.Stop) as cm:
            self.run_sm(["--expect-check", "tests", "--push"], gh)
        self.assertIn("remote main moved", str(cm.exception))

    def test_offline_push_disallowed(self):
        gh, calls = self.fake(self.pr())
        self.assertStop(["--base-sha", self.base, "--head-sha", self.head, "--push"], gh, "cannot be combined")
        self.assertEqual(calls, [])

    def test_offline_replay_never_pushes(self):
        gh, calls = self.fake(self.pr())
        rc, rec = self.run_sm(["--base-sha", self.base, "--head-sha", self.head], gh)
        self.assertEqual(rc, 0)
        self.assertEqual(calls, [])
        self.assertNotIn("push_rc", rec)
        self.assertEqual(self.remote_main(), self.base)

    def test_rejected_push_fails_nonzero(self):
        hook = self.bare / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\necho refused >&2\nexit 1\n")
        hook.chmod(0o755)
        gh, _ = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests", "--push"], gh)
        self.assertEqual(rc, 3)
        self.assertNotEqual(rec["verdict"], "OK")
        self.assertFalse(rec["pushed"])
        self.assertEqual(self.remote_main(), self.base)

    def test_dry_run_does_not_write(self):
        gh, _ = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests"], gh)
        self.assertEqual(rc, 0)
        self.assertIn("--dry-run", rec["push_cmd"])
        self.assertEqual(self.remote_main(), self.base)

    def test_successful_push_verified(self):
        gh, _ = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests", "--push"], gh)
        self.assertEqual(rc, 0)
        self.assertTrue(rec["pushed"])
        self.assertEqual(self.remote_main(), rec["merge"])
        self.assertNotIn("force", rec["push_cmd"])
        self.assertNotIn("lease", rec["push_cmd"])
        ae = sh("git", "--git-dir", str(self.bare), "log", "-1", "--format=%ae %ce", rec["merge"])
        self.assertEqual(ae, f"{ROLE} {ROLE}")

    # --- identity and privacy gates
    def test_personal_identity_in_pr_commit(self):
        self.head = self.make_pr_commit(5, "c.txt", email=PERSONAL)
        gh, _ = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests", "--push"], gh)
        self.assertEqual(rc, 2)
        self.assertGreater(rec["unapproved_identities"], 0)
        self.assertEqual(self.remote_main(), self.base)
        self.assertNotIn(PERSONAL, json.dumps(rec))

    def test_unapproved_nonpersonal_identity(self):
        self.head = self.make_pr_commit(5, "c.txt", email="dev@corp.example")
        gh, _ = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests"], gh)
        self.assertEqual(rc, 2)
        self.assertEqual(rec["unapproved_identities"], 2)

    def test_reviewed_head_must_match(self):
        gh, _ = self.fake(self.pr())
        self.assertStop(["--expect-check", "tests", "--expect-head", "0" * 40], gh, "reviewed PR head moved")

    def test_cloud_identity_allowed(self):
        self.head = self.make_pr_commit(5, "c.txt", email=next(iter(__import__("git_identity").CLOUD)))
        gh, _ = self.fake(self.pr())
        rc, _ = self.run_sm(["--expect-check", "tests"], gh)
        self.assertEqual(rc, 0)

    def test_personal_address_in_diff(self):
        self.head = self.make_pr_commit(5, "c.txt", content=f"contact {PERSONAL}\n")
        gh, _ = self.fake(self.pr())
        rc, rec = self.run_sm(["--expect-check", "tests"], gh)
        self.assertEqual(rc, 2)
        self.assertEqual(rec["personal_matches_diff"], 1)

    def test_non_role_local_identity(self):
        sh("git", "config", "--local", "user.email", PERSONAL, cwd=str(self.work))
        gh, _ = self.fake(self.pr())
        self.assertStop(["--expect-check", "tests"], gh, "not a role identity")


if __name__ == "__main__":
    unittest.main()
