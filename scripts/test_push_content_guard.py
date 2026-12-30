"""J7434: the push guard refuses email and private network addresses in what a push adds (orbit-with-ben and
history-of-science), and commits adding over 100 new files unless STUDIO_BULK_OK names a job. Both hooks
(git_identity.py pre-push and git_identity_pre_push.sh) print file names and counts only, and fail closed."""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import git_identity

ROLE = git_identity.ROLE
MAIL = "someone" + "@" + "gmail.com"          # built, so no literal address sits in the repo
NET = ".".join(["192", "168", "1", "20"])
SCRIPT = pathlib.Path(git_identity.__file__)


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True).stdout.strip()


class PushContent(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = pathlib.Path(self.tmp.name)
        self.remote, self.work = root / "orbit-with-ben.git", root / "work"
        subprocess.run(["git", "init", "--bare", "-q", str(self.remote)], check=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.work)], check=True)
        git(self.work, "config", "user.name", "Ben")
        git(self.work, "config", "user.email", ROLE)
        (self.work / "README.md").write_text("base\n")
        git(self.work, "add", ".")
        git(self.work, "commit", "-qm", "base")
        git(self.work, "remote", "add", "origin", str(self.remote))
        git(self.work, "push", "-q", "origin", "main")
        self.base = git(self.work, "rev-parse", "HEAD")
        self.env = {**os.environ, "STUDIO_IDENTITY_GUARD": "1"}
        self.env.pop("STUDIO_BULK_OK", None)
        p = patch.dict(os.environ, {"STUDIO_IDENTITY_GUARD": "1"})
        p.start()
        self.addCleanup(p.stop)

    def commit(self, files, msg="c"):
        for name, text in files.items():
            p = self.work / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        git(self.work, "add", *files)
        git(self.work, "commit", "-qm", msg)
        return git(self.work, "rev-parse", "HEAD")

    def hooks(self, tip, base=None, dest=None, **env):
        stdin = f"refs/heads/main {tip} refs/heads/main {base or self.base}\n"
        dest = str(self.remote) if dest is None else dest
        e = {**self.env, **env}
        out = []
        for runner in (["sh", str(git_identity.HOOK)], [sys.executable, str(SCRIPT), "pre-push"]):
            out.append(subprocess.run([*runner, "origin", dest], input=stdin, capture_output=True, text=True,
                                      cwd=self.work, env=e))
        return out

    def assertRefused(self, results, *needles):
        for r in results:
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertIn("J7434", r.stderr)
            for n in needles:
                self.assertIn(n, r.stderr)
            self.assertNotIn(MAIL, r.stderr)
            self.assertNotIn(NET, r.stderr)

    def assertPassed(self, results):
        for r in results:
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_email_address_refused_with_file_name_only(self):
        tip = self.commit({"notes/contact.md": f"write to {MAIL}\n"})
        self.assertRefused(self.hooks(tip), "notes/contact.md", "1 line(s) with an email address")

    def test_private_network_address_refused(self):
        tip = self.commit({"nas.txt": f"moved to smb://{NET}/media\n"})
        self.assertRefused(self.hooks(tip), "nas.txt", "private network address")
        for net in (".".join(q) for q in (("10", "0", "0", "7"), ("172", "20", "1", "1"), ("100", "101", "5", "6"))):
            self.assertTrue(git_identity.line_flags(f"at {net} now")[1], net)

    def test_allowed_addresses_and_lookalikes_pass(self):
        tip = self.commit({"ok.md": f"{ROLE} noreply@anthropic.com git@github.com 1+x@users.noreply.github.com "
                                    "noreply@github.com actions/checkout@v4 @types/node 8.8.8.8 v10.2.3.4.5 "
                                    "172.32.1.1\n"})
        self.assertPassed(self.hooks(tip))

    def test_other_repos_skip_the_address_scan(self):
        tip = self.commit({"nas.txt": f"{NET}\n"})
        self.assertPassed(self.hooks(tip, dest="https://github.com/x/ww2-channel.git"))
        self.assertRefused(self.hooks(tip, dest="https://github.com/x/history-of-science.git"), "nas.txt")

    def test_lines_already_at_destination_are_not_rescanned(self):
        old = self.commit({"nas.txt": f"{NET}\n"})
        git(self.work, "update-ref", "refs/heads/main", old)
        subprocess.run(["git", "-C", str(self.work), "push", "-q", "--no-verify", "origin", "main"], check=True)
        tip = self.commit({"other.md": "clean\n"})
        self.assertPassed(self.hooks(tip, base=old))

    def _many(self, n, folder="bulk"):
        return {f"{folder}/f{i:03d}.txt": f"{i}\n" for i in range(n)}

    def test_101_new_files_refused(self):
        tip = self.commit(self._many(101))
        self.assertRefused(self.hooks(tip), "adds 101 new files", "STUDIO_BULK_OK")
        self.assertPassed(self.hooks(self.commit(self._many(100, "hundred"), "hundred"), base=tip, STUDIO_BULK_OK=""))

    def test_101_new_files_with_job_named_pass(self):
        tip = self.commit(self._many(101))
        self.assertPassed(self.hooks(tip, STUDIO_BULK_OK="J1234"))
        self.assertRefused(self.hooks(tip, STUDIO_BULK_OK="yes"), "adds 101 new files")

    def test_bulk_applies_to_any_studio_repo(self):
        tip = self.commit(self._many(101))
        self.assertRefused(self.hooks(tip, dest="https://github.com/x/ww2-channel.git"), "adds 101 new files")

    def test_merging_main_in_does_not_trip(self):
        # main gains a bulk commit and an address line (already at the destination); the topic merges main in
        git(self.work, "checkout", "-qb", "topic", self.base)
        topic = self.commit({"topic.md": "work\n"}, "topic")
        git(self.work, "checkout", "-q", "main")
        main_tip = self.commit({**self._many(150), "nas.txt": f"{NET}\n"}, "on main")
        subprocess.run(["git", "-C", str(self.work), "push", "-q", "--no-verify", "origin", "main"], check=True)
        git(self.work, "checkout", "-q", "topic")
        git(self.work, "merge", "-q", "--no-edit", "main")
        merged = git(self.work, "rev-parse", "HEAD")
        self.assertNotEqual(merged, topic)
        self.assertPassed(self.hooks(merged, base=main_tip))
        # a new branch push excludes what the destination has (ls-remote tips) too
        stdin = f"refs/heads/topic {merged} refs/heads/topic {'0' * 40}\n"
        for runner in (["sh", str(git_identity.HOOK)], [sys.executable, str(SCRIPT), "pre-push"]):
            r = subprocess.run([*runner, "origin", str(self.remote)], input=stdin, capture_output=True, text=True,
                               cwd=self.work, env=self.env)
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_unreadable_range_refused(self):
        tip = self.commit({"a.md": "clean\n"})
        blob = git(self.work, "rev-parse", "HEAD:a.md")
        obj = self.work / ".git" / "objects" / blob[:2] / blob[2:]
        os.chmod(obj, 0o600)
        obj.write_bytes(b"garbage")
        for r in self.hooks(tip):
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertIn("fail closed", r.stderr)
        with self.assertRaises(git_identity.ReadFailed):
            git_identity.content_problems(self.work, [f"refs/heads/main {tip} refs/heads/main {self.base}"],
                                          str(self.remote), env={})

    def test_unknown_destination_refuses_new_branch(self):
        tip = self.commit({"a.md": "clean\n"})
        stdin = f"refs/heads/x {tip} refs/heads/x {'0' * 40}\n"
        with self.assertRaises(git_identity.ReadFailed):
            git_identity.content_problems(self.work, stdin.splitlines(), None, env={})

    def test_installed_hook_blocks_real_push(self):
        sys.path.insert(0, str(SCRIPT.parent))
        import install_git_identity
        install_git_identity.install(self.work)
        self.commit({"nas.txt": f"{NET}\n"})
        r = subprocess.run(["git", "-C", str(self.work), "push", "origin", "main"], capture_output=True, text=True,
                           env=self.env)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("J7434", r.stderr)
        self.assertNotIn(NET, r.stderr)
        self.assertEqual(git(self.remote, "rev-parse", "main"), self.base)


if __name__ == "__main__":
    unittest.main()
