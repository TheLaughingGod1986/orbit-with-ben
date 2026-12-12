import io
import os
import pathlib
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import git_identity as guard
import safe_pr_merge


class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = pathlib.Path(self.tmp.name)
        self.env = patch.dict(os.environ, {k: '' for k in ('GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_EMAIL', 'EMAIL')})
        # Explicit test identities override any caller environment without exposing real config.
        self.env.start()
        self.addCleanup(self.env.stop)
        for key in ('GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_EMAIL', 'EMAIL'):
            os.environ.pop(key, None)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Studio')
        self.git('config', 'user.email', guard.ROLE)

    def git(self, *args):
        return guard.git(self.repo, *args)

    def test_effective_author_and_committer(self):
        guard.require_identity(self.repo)
        for key in ('GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_EMAIL'):
            with patch.dict(os.environ, {key: 'wrong' + '@' + 'example.invalid'}):
                with self.assertRaises(RuntimeError):
                    guard.require_identity(self.repo)
        with patch.dict(os.environ, {'GIT_AUTHOR_EMAIL': guard.CLOUD}):
            guard.require_identity(self.repo)

    def test_outgoing_personal_commit_is_refused(self):
        self.git('commit', '--allow-empty', '-qm', 'role')
        base = self.git('rev-parse', 'HEAD')
        with patch.dict(os.environ, {'GIT_AUTHOR_EMAIL': 'test' + '@' + 'gmail.com'}):
            self.git('commit', '--allow-empty', '-qm', 'bad')
        head = self.git('rev-parse', 'HEAD')
        with self.assertRaises(RuntimeError):
            guard.pre_push(self.repo, [f'refs/heads/main {head} refs/heads/main {base}'])
        # Deleting a branch introduces no identities.
        guard.pre_push(self.repo, [f'refs/heads/main {"0" * 40} refs/heads/main {base}'])

    def test_merge_approved_identities_are_exact(self):
        self.assertTrue(safe_pr_merge.approved(guard.ROLE))
        self.assertTrue(safe_pr_merge.approved(guard.CLOUD))
        self.assertFalse(safe_pr_merge.approved('other' + '@' + 'example.invalid'))

    def test_studio_refuses_before_git_exec(self):
        import studio
        with patch.object(studio, 'ROOT', self.repo), patch.dict(os.environ, {'GIT_COMMITTER_EMAIL': 'wrong' + '@' + 'example.invalid'}):
            for command in ('commit', 'push', 'commit-tree'):
                with self.assertRaises(RuntimeError):
                    studio.git(command)

    def test_installer_chains_existing_hook_and_refuses_new_bad_branch(self):
        import install_git_identity
        hook = self.repo / '.git/hooks/pre-push'
        hook.write_text('#!/bin/sh\nexit 23\n')
        hook.chmod(0o755)
        install_git_identity.install(self.repo)
        install_git_identity.install(self.repo)  # repeat is safe
        self.git('commit', '--allow-empty', '-qm', 'role')
        sha = self.git('rev-parse', 'HEAD')
        payload = f'refs/heads/main {sha} refs/heads/main {"0" * 40}\n'
        run = subprocess.run([str(hook)], cwd=self.repo, input=payload, capture_output=True, text=True)
        self.assertEqual(run.returncode, 23)  # original hook still runs
        with patch.dict(os.environ, {'GIT_COMMITTER_EMAIL': 'test' + '@' + 'icloud.com'}):
            self.git('commit', '--allow-empty', '-qm', 'bad')
        sha = self.git('rev-parse', 'HEAD')
        payload = f'refs/heads/main {sha} refs/heads/main {"0" * 40}\n'
        run = subprocess.run([str(hook)], cwd=self.repo, input=payload, capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertNotEqual(run.returncode, 23)  # stopped before the old hook

    def test_writers_use_shared_guard(self):
        root = pathlib.Path(__file__).parent
        self.assertIn('require_identity(ROOT)', (root / 'studio.py').read_text())
        self.assertNotIn('["gh", "pr", "merge",', (root / 'chief_relay.py').read_text())
        self.assertIn('--expect-head', (root / 'chief_relay.py').read_text())


if __name__ == '__main__':
    unittest.main()
