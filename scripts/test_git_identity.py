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

ROLE = git_identity.ROLE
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
        p = patch("chief_relay.final_merge_problem", return_value="")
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


class Installation(Fixture):
    def test_idempotent_installer_preserves_chained_hook(self):
        import install_git_identity
        hooks = self.work / '.git' / 'hooks'
        old = hooks / 'pre-push'
        old.write_text('#!/bin/sh\ncat >/dev/null\necho chained >&2\nexit 0\n')
        old.chmod(0o755)
        install_git_identity.install(self.work)
        install_git_identity.install(self.work)
        head = git(self.work, 'rev-parse', 'HEAD')
        payload = f'refs/heads/main {head} refs/heads/main {head}\n'
        result = subprocess.run([str(old), 'origin', str(self.remote)], cwd=self.work,
                                input=payload, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('chained', result.stderr)
        bad = commit_as(self.work, 'foreign', 'foreign@example.invalid')
        result = subprocess.run([str(old), 'origin', str(self.remote)], cwd=self.work,
                                input=f'refs/heads/main {bad} refs/heads/main {head}\n', capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn('chained', result.stderr)


class FinalMergeRead(unittest.TestCase):
    def test_base_source_and_failed_checks_refuse(self):
        import chief_relay
        pr = dict(headRefOid='a'*40, state='OPEN', baseRefName='main',
                  author={'login':'x', 'is_bot':False}, headRepository={'name':'y'},
                  headRepositoryOwner={'login':'x'}, isCrossRepository=False,
                  statusCheckRollup=[{'name':'tests', 'conclusion':'SUCCESS'}])
        with patch.object(chief_relay, '_pr_meta', return_value=pr):
            self.assertEqual(chief_relay.final_merge_problem('x/y', 1, 'a'*40), '')
        for delta in ({'baseRefName':'other'}, {'isCrossRepository':True},
                      {'headRepositoryOwner':{'login':'foreign'}},
                      {'statusCheckRollup':[{'conclusion':'FAILURE'}]}, {'statusCheckRollup':[]}):
            with patch.object(chief_relay, '_pr_meta', return_value={**pr, **delta}):
                self.assertTrue(chief_relay.final_merge_problem('x/y', 1, 'a'*40))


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


def commit_as(root, name, email=None, committer=None):
    (root / name).write_text(name)
    git(root, "add", name)
    env = dict(os.environ)
    if email:
        env["GIT_AUTHOR_EMAIL"] = email
    if committer:
        env["GIT_COMMITTER_EMAIL"] = committer
    git(root, "commit", "-qm", name, env=env)
    return git(root, "rev-parse", "HEAD")


class J5569(Fixture):
    """Acting-Chief FIX ruling on J5567: whole new range, fail closed, GitHub readback, built commits."""

    def test_range_checks_topic_side_commits(self):
        base = git(self.work, "rev-parse", "HEAD")
        git(self.work, "checkout", "-qb", "feat")
        commit_as(self.work, "t1", PERSONAL)
        commit_as(self.work, "t2")
        git(self.work, "checkout", "-q", "main")
        git(self.work, "merge", "--no-ff", "-qm", "m", "feat")
        tip = git(self.work, "rev-parse", "HEAD")
        why = git_identity.range_problems(self.work, base, tip)
        self.assertIn("not by the studio role identity", why)
        self.assertNotIn(PERSONAL, why)
        # the merge commit and the first-parent line alone are fine: the old first-parent check passed this
        self.assertIsNone(git_identity.commit_problem(self.work, tip))

    def test_range_fails_closed_on_unreadable_commit(self):
        tip = git(self.work, "rev-parse", "HEAD")
        self.assertIn("could not read", git_identity.range_problems(self.work, "f" * 40, tip))
        self.assertIn("could not read", git_identity.range_problems(self.work, tip, "e" * 40))

    def test_local_merge_refuses_personal_topic_commit_main_unchanged(self):
        import chief_relay
        before = git(self.remote, "rev-parse", "main")
        git(self.work, "checkout", "-qb", "feat")
        commit_as(self.work, "t1", PERSONAL)
        head = commit_as(self.work, "t2")                     # role-identity tip over a personal topic commit
        git(self.work, "push", "-q", "origin", f"{head}:refs/pull/8/head")
        git(self.work, "checkout", "-q", "main")
        sha, why = chief_relay.local_merge("x/y", 8, head, "feat", checkout=self.work)
        self.assertEqual(sha, "")
        self.assertIn("not by the studio role identity", why)
        self.assertNotIn(PERSONAL, why)
        self.assertEqual(git(self.remote, "rev-parse", "main"), before)

    def test_sweep_refuses_personal_topic_commit_main_unchanged(self):
        import channel_pr_sweep
        before = git(self.remote, "rev-parse", "main")
        git(self.work, "checkout", "-qb", "feat")
        commit_as(self.work, "t1.txt", PERSONAL)
        commit_as(self.work, "t2.txt")
        git(self.work, "push", "-q", "origin", "feat")
        git(self.work, "checkout", "-q", "main")
        with self.assertRaises(RuntimeError) as cm:
            channel_pr_sweep.sweep(self.work, [(9, "feat")], push=True, log=lambda *_: None)
        self.assertIn("not by the studio role identity", str(cm.exception))
        self.assertNotIn(PERSONAL, str(cm.exception))
        self.assertEqual(git(self.remote, "rev-parse", "main"), before)

    def test_sweep_pushes_clean_topic(self):
        import channel_pr_sweep
        git(self.work, "checkout", "-qb", "feat")
        head = commit_as(self.work, "t3.txt")
        git(self.work, "push", "-q", "origin", "feat")
        git(self.work, "checkout", "-q", "main")
        with patch.object(channel_pr_sweep, "canonical_slug", return_value="x/y"):
            out = channel_pr_sweep.sweep(self.work, [(9, "feat")], push=True, log=lambda *_: None)
        self.assertTrue(out.get("pushed"), out)
        self.assertEqual(git(self.remote, "rev-parse", "main^2"), head)

    def _hook(self, stdin, runner, dest=None):
        dest = [] if dest == "" else ["origin", str(dest or self.remote)]
        return subprocess.run(runner + dest, cwd=self.work, input=stdin, capture_output=True, text=True)

    def _runners(self):
        return (["sh", str(git_identity.HOOK)], [sys.executable, str(pathlib.Path(git_identity.__file__)), "pre-push"])

    def test_push_scanner_and_hooks_fail_closed(self):
        base = git(self.work, "rev-parse", "HEAD")
        missing = "d" * 40
        script = pathlib.Path(git_identity.__file__)
        hooks = (["sh", str(git_identity.HOOK)], [sys.executable, str(script), "pre-push"])
        cases = {
            "missing local object": f"refs/heads/main {missing} refs/heads/main {base}\n",
            "short line": f"refs/heads/main {base}\n",
        }
        for name, stdin in cases.items():
            with self.assertRaises(git_identity.ReadFailed, msg=name):
                git_identity.personal_in_push(self.work, stdin.splitlines())
            for runner in hooks:
                r = self._hook(stdin, runner)
                self.assertNotEqual(r.returncode, 0, (name, runner[-1]))
                self.assertIn("fail closed", r.stderr, (name, runner[-1]))
                self.assertNotIn("@", r.stderr)
        # a failed log read (corrupt object store) is refused too, by both
        bad = commit_as(self.work, "c1")
        obj = self.work / ".git" / "objects" / bad[:2] / bad[2:]
        os.chmod(obj, 0o600)
        obj.write_bytes(b"garbage")
        stdin = f"refs/heads/main {bad} refs/heads/main {base}\n"
        with self.assertRaises(git_identity.ReadFailed):
            git_identity.personal_in_push(self.work, stdin.splitlines())
        for runner in hooks:
            self.assertNotEqual(self._hook(stdin, runner).returncode, 0, runner[-1])

    def test_hooks_pass_clean_and_refuse_personal_without_address(self):
        base = git(self.work, "rev-parse", "HEAD")
        good = commit_as(self.work, "g1")
        for runner in (["sh", str(git_identity.HOOK)], [sys.executable, str(pathlib.Path(git_identity.__file__)), "pre-push"]):
            self.assertEqual(self._hook(f"refs/heads/main {good} refs/heads/main {base}\n", runner).returncode, 0, runner)
            # a deletion sends no commits
            self.assertEqual(self._hook(f"(delete) {'0' * 40} refs/heads/x {base}\n", runner).returncode, 0, runner)
        bad = commit_as(self.work, "p1", PERSONAL)
        for runner in (["sh", str(git_identity.HOOK)], [sys.executable, str(pathlib.Path(git_identity.__file__)), "pre-push"]):
            r = self._hook(f"refs/heads/main {bad} refs/heads/main {base}\n", runner)
            self.assertEqual(r.returncode, 1, runner)
            self.assertNotIn("@", r.stderr)

    # J5569 Chief FIX (152b73f28d): only history verified at the push destination is skipped.
    def _both_refuse(self, stdin, dest=None, lines_dest="__remote__", msg=""):
        d = str(self.remote) if lines_dest == "__remote__" else lines_dest
        try:
            got = git_identity.personal_in_push(self.work, stdin.splitlines(), d)
            self.assertNotEqual(got, [], msg)
        except git_identity.ReadFailed:
            pass
        for runner in self._runners():
            r = self._hook(stdin, runner, dest)
            self.assertEqual(r.returncode, 1, (msg, runner[-1], r.stderr))
            self.assertNotIn("@", r.stderr, msg)

    def test_other_remote_cannot_hide_unsafe_author_or_committer(self):
        git(self.work, "checkout", "-qb", "topic")
        for who in ("author", "committer"):
            unsafe = commit_as(self.work, f"o-{who}", **({"email": PERSONAL} if who == "author" else {"committer": PERSONAL}))
            git(self.work, "update-ref", "refs/remotes/other/topic", unsafe)     # another remote "has" it locally
            git(self.work, "update-ref", f"refs/remotes/origin/{who}", unsafe)   # a stale tracking ref of the destination too
            new_branch = f"refs/heads/topic {unsafe} refs/heads/topic {'0' * 40}\n"
            self.assertIn(unsafe, git_identity.personal_in_push(self.work, new_branch.splitlines(), str(self.remote)))
            self._both_refuse(new_branch, msg=f"new branch, {who}")
            self._both_refuse(f"refs/heads/topic {unsafe} refs/heads/topic {'c' * 40}\n", msg=f"unknown tip, {who}")

    def test_unknown_destination_tip_and_failed_reads_refuse(self):
        good = commit_as(self.work, "u1")
        unknown_tip = f"refs/heads/main {good} refs/heads/main {'c' * 40}\n"
        with self.assertRaises(git_identity.ReadFailed):
            git_identity.personal_in_push(self.work, unknown_tip.splitlines(), str(self.remote))
        self._both_refuse(unknown_tip, msg="destination tip this clone lacks")
        new_branch = f"refs/heads/n {good} refs/heads/n {'0' * 40}\n"
        gone = str(pathlib.Path(self.tmp.name) / "no-such-remote.git")
        for dest, why in (("", "no destination given"), (gone, "destination refs unreadable")):
            with self.assertRaises(git_identity.ReadFailed, msg=why):
                git_identity.personal_in_push(self.work, new_branch.splitlines(), dest or None)
            for runner in self._runners():
                r = self._hook(new_branch, runner, dest)
                self.assertEqual(r.returncode, 1, (why, runner[-1]))
                self.assertIn("fail closed", r.stderr, why)
                self.assertNotIn("@", r.stderr)

    def test_legitimate_old_destination_history_is_not_rescanned(self):
        old = commit_as(self.work, "legacy", PERSONAL)          # already at the destination before the guard
        git(self.work, "push", "-q", "origin", "main")          # fixture has no hook installed
        git(self.work, "update-ref", "-d", "refs/remotes/origin/main")  # no local tracking ref needed
        good = commit_as(self.work, "new1")
        for stdin in (f"refs/heads/main {good} refs/heads/main {old}\n",        # update: tip git reports
                      f"refs/heads/feat {good} refs/heads/feat {'0' * 40}\n"):  # new branch: ls-remote tips
            self.assertEqual(git_identity.personal_in_push(self.work, stdin.splitlines(), str(self.remote)), [], stdin)
            for runner in self._runners():
                r = self._hook(stdin, runner)
                self.assertEqual(r.returncode, 0, (stdin, runner[-1], r.stderr))
        # the same history is NOT skipped when the destination does not have it (an empty repo)
        empty = pathlib.Path(self.tmp.name) / "empty.git"
        subprocess.run(["git", "init", "--bare", "-q", str(empty)], check=True)
        stdin = f"refs/heads/main {good} refs/heads/main {'0' * 40}\n"
        self.assertEqual(git_identity.personal_in_push(self.work, stdin.splitlines(), str(empty)), [old])
        for runner in self._runners():
            self.assertEqual(self._hook(stdin, runner, empty).returncode, 1, runner[-1])

    def test_failed_destination_batch_read_refuses_clean_push(self):
        import shutil
        bindir = pathlib.Path(self.tmp.name) / "bin"
        bindir.mkdir()
        wrapper = bindir / "git"
        wrapper.write_text("#!/bin/sh\ncase \"$*\" in *\"cat-file --batch-check=\"*) exit 71;; esac\nexec " + shutil.which("git") + " \"$@\"\n")
        wrapper.chmod(0o755)
        head = git(self.work, "rev-parse", "HEAD")
        line = f"refs/heads/new {head} refs/heads/new {git_identity.ZERO}\n"
        with patch.dict(os.environ, {"PATH": str(bindir) + os.pathsep + os.environ["PATH"]}):
            with self.assertRaises(git_identity.ReadFailed):
                git_identity.personal_in_push(self.work, [line], str(self.remote))
            for runner in self._runners():
                result = self._hook(line, runner)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("fail closed", result.stderr)
                self.assertNotIn("@", result.stderr)

    def test_installed_hook_blocks_real_push_to_new_branch(self):
        hook = self.work / ".git" / "hooks" / "pre-push"
        hook.write_text(git_identity.HOOK.read_text())
        hook.chmod(0o755)
        git(self.work, "checkout", "-qb", "leak")
        unsafe = commit_as(self.work, "leak1", committer=PERSONAL)
        git(self.work, "update-ref", "refs/remotes/other/leak", unsafe)
        r = subprocess.run(["git", "-C", str(self.work), "push", "origin", "leak"], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertNotIn(PERSONAL, r.stderr)
        self.assertEqual(subprocess.run(["git", "-C", str(self.remote), "rev-parse", "-q", "--verify", "leak"],
                                        capture_output=True, text=True).stdout, "")
        git(self.work, "checkout", "-q", "main")
        git(self.work, "checkout", "-qb", "ok")
        commit_as(self.work, "ok1")
        r = subprocess.run(["git", "-C", str(self.work), "push", "-q", "origin", "ok"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_heartbeat_refuses_disallowed_built_commit(self):
        import chief_relay
        before = subprocess.run(["git", "-C", str(self.remote), "rev-parse", "-q", "--verify", "mini-heartbeat"],
                                capture_output=True, text=True).stdout
        logs = []
        with patch.object(chief_relay, "STUDIO", self.work), patch.object(chief_relay, "log", logs.append), \
                patch.object(git_identity, "refuse_reason", lambda *_: None), \
                patch.object(chief_relay, "d", lambda *parts: self.work.joinpath(".hb", *parts)), \
                patch.object(chief_relay, "heartbeat_doc", lambda *a: {"state": a[1]}), \
                patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": PERSONAL, "CHIEF_HEARTBEAT": "1"}):
            import datetime as dt
            chief_relay.push_heartbeat(dt.datetime(2026, 12, 12, tzinfo=dt.timezone.utc), "stopped")
        self.assertTrue(any("not the studio role identity" in m for m in logs), logs)
        self.assertEqual(subprocess.run(["git", "-C", str(self.remote), "rev-parse", "-q", "--verify", "mini-heartbeat"],
                                        capture_output=True, text=True).stdout, before)

    def test_settle_spend_rows_refuses_disallowed_built_commit(self):
        ledger = self.work / studio.SPEND_LEDGER
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text('{"id": "a"}\n')
        git(self.work, "add", ".")
        git(self.work, "commit", "-qm", "ledger")
        git(self.work, "push", "-q", "origin", "main")
        before = git(self.remote, "rev-parse", "main")
        ledger.write_text('{"id": "a"}\n{"id": "b"}\n')
        with patch.object(git_identity, "refuse_reason", lambda *_: None), \
                patch.dict(os.environ, {"GIT_AUTHOR_EMAIL": PERSONAL}):
            why = studio.settle_spend_rows()
        self.assertIn("not by the studio role identity", why or "")
        self.assertEqual(git(self.remote, "rev-parse", "main"), before)
        self.assertEqual(git(self.work, "rev-parse", "HEAD"), before)          # local commit undone
        self.assertIn('"b"', ledger.read_text())                               # rows kept in the file

    def test_ai_spend_refuses_unpushed_disallowed_commit(self):
        import ai_spend
        before = git(self.remote, "rev-parse", "main")
        commit_as(self.work, "p2", PERSONAL)                   # an earlier local commit HEAD:main would carry
        led = self.work / "ai_spend" / "ledger.jsonl"
        with patch.object(ai_spend, "ROOT", self.work), patch.object(ai_spend, "LEDGER", led), \
                patch("engine_guard.require_active", lambda *a, **k: None):
            with self.assertRaises(SystemExit) as cm:
                ai_spend.append({"kind": "use", "pool": "x", "by": "t", "at": "2026-12-12T00:00:00Z"}, True)
        self.assertIn("not by the studio role identity", str(cm.exception))
        self.assertEqual(git(self.remote, "rev-parse", "main"), before)


class Readback(unittest.TestCase):
    H, M = "a" * 40, "b" * 40

    def run_rb(self, *prs):
        import chief_relay
        seq = list(prs)
        meta = lambda *_: seq.pop(0) if len(seq) > 1 else seq[0]
        return chief_relay.merge_readback("x/y", 1, self.H, self.M, tries=3, meta=meta, sleep=lambda *_: None)

    def pr(self, **kw):
        base = {"state": "MERGED", "headRefOid": self.H, "baseRefName": "main", "mergeCommit": {"oid": self.M}}
        base.update(kw)
        return base

    def test_confirmed(self):
        self.assertEqual(self.run_rb(self.pr()), "")
        self.assertEqual(self.run_rb(self.pr(state="OPEN"), self.pr()), "")      # GitHub catches up

    def test_held_cases(self):
        self.assertIn("could not be read", self.run_rb(None))
        self.assertIn("not the reviewed head", self.run_rb(self.pr(headRefOid="c" * 40)))
        self.assertIn("not main", self.run_rb(self.pr(baseRefName="dev")))
        self.assertIn("not yet report", self.run_rb(self.pr(state="OPEN")))
        self.assertIn("does not match", self.run_rb(self.pr(mergeCommit={"oid": "c" * 40})))

    def test_records_merge_stays_parked_without_readback(self):
        import chief_relay
        job = {"id": "J1"}
        pr = {"state": "OPEN", "headRefOid": self.H, "headRefName": "b"}
        out = []
        with patch.object(chief_relay, "read_json", lambda *_: {"jobs": [job]}), \
                patch.object(chief_relay, "records_delegate", lambda *_: "codex"), \
                patch.object(chief_relay, "records_gate", lambda *_: ({}, {("x/y", 1): pr}, "")), \
                patch.object(chief_relay, "local_merge", lambda *a, **k: (self.M, "")), \
                patch.object(chief_relay, "merge_readback", lambda *a, **k: "GitHub could not be read to confirm the merge"), \
                patch.object(chief_relay, "jobs_py", lambda *a, **k: out.append(a)):
            self.assertEqual(chief_relay.records_merge(chief_relay.RECORDS_AGENT, "J1", None), 1)
        self.assertEqual(out, [])                                                 # records-merged never called


if __name__ == "__main__":
    unittest.main()
