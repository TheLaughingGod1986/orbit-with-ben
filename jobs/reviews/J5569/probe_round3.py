"""Isolated J5569 review probes; local bare remotes only; prints no identities."""
import os
import pathlib
import shutil
import subprocess
import sys
from unittest.mock import patch
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / 'scripts'))
import chief_relay as cr
import git_identity as gi
from test_git_identity import Fixture, git, commit_as

def hook_failed_batch():
    fx = Fixture(); fx.setUp()
    try:
        sha = git(fx.work, 'rev-parse', 'HEAD')
        bindir = pathlib.Path(fx.tmp.name) / 'bin'; bindir.mkdir()
        real = shutil.which('git')
        wrapper = bindir / 'git'
        wrapper.write_text('#!/bin/sh\ncase "$*" in *"cat-file --batch-check="*) exit 71;; esac\nexec ' + real + ' "$@"\n')
        wrapper.chmod(0o755)
        env = dict(os.environ, PATH=str(bindir)+os.pathsep+os.environ['PATH'])
        line = f'refs/heads/new {sha} refs/heads/new {gi.ZERO}\n'
        with patch.dict(os.environ, env):
            try:
                gi.personal_in_push(fx.work, [line], str(fx.remote))
                py_refused = False
            except gi.ReadFailed:
                py_refused = True
            shell = subprocess.run(['sh', str(gi.HOOK), 'origin', str(fx.remote)], cwd=fx.work,
                                   input=line, text=True, capture_output=True)
        print('failed destination object read:', 'python_refused=', py_refused, 'shell_exit=', shell.returncode)
        assert py_refused
        assert shell.returncode == 0, 'observed defect no longer reproduced'
    finally:
        fx.doCleanups(); fx.tmp.cleanup()

def advanced_main_after_success():
    fx = Fixture(); fx.setUp()
    try:
        git(fx.work, 'checkout', '-qb', 'feat')
        head = commit_as(fx.work, 'feature')
        git(fx.work, 'push', '-q', 'origin', f'{head}:refs/pull/7/head')
        git(fx.work, 'checkout', '-q', 'main')
        pending = {}; observed = {}
        def save(base, sha):
            pending.update(base=base, sha=sha); observed.update(sha=sha)
            return ''
        def runner(args, **kwargs):
            result = subprocess.run(args, **kwargs)
            if args[3:6] == ['push', '-q', 'origin'] and result.returncode == 0:
                sha = args[6].split(':')[0]
                tree = git(fx.remote, 'rev-parse', sha+'^{tree}')
                nxt = git(fx.work, 'commit-tree', tree, '-p', sha, '-m', 'concurrent main advance')
                git(fx.work, 'push', '-q', 'origin', f'{nxt}:refs/heads/main')
                return subprocess.CompletedProcess(args, 1, '', 'simulated lost acknowledgement')
            return result
        sha, why = cr.local_merge('x/y', 7, head, checkout=fx.work, run=runner,
                                 before_push=save, not_pushed=pending.clear)
        ancestor = subprocess.run(['git', '-C', str(fx.remote), 'merge-base', '--is-ancestor', observed['sha'], 'main']).returncode == 0
        print('lost push acknowledgement plus concurrent advance:', 'merge_on_main=', ancestor, 'pending_retained=', bool(pending))
        assert ancestor and not pending and not sha, 'observed defect no longer reproduced'
    finally:
        fx.doCleanups(); fx.tmp.cleanup()

if __name__ == '__main__':
    hook_failed_batch()
    advanced_main_after_success()
