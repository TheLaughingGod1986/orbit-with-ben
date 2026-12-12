"""Configure discovered studio checkouts, preserving and chaining existing pre-push hooks.
Run explicitly with checkout paths; never changes branches or tracked files.
"""
import json
import os
import pathlib
import subprocess
import sys
from git_identity import ROLE, git


def install(repo):
    # The canonical role name from the HOS rewrite is Ben; do not inherit an arbitrary commit name.
    name = 'Ben'
    for key, value in (('user.name', name), ('user.email', ROLE)):
        git(repo, 'config', '--local', key, value)
        if subprocess.run(['git', '-C', str(repo), 'config', '--get', 'extensions.worktreeConfig'], capture_output=True, text=True).stdout.strip() == 'true':
            git(repo, 'config', '--worktree', key, value)
    hooks = pathlib.Path(git(repo, 'rev-parse', '--git-path', 'hooks'))
    if not hooks.is_absolute():
        hooks = repo / hooks
    if hooks.exists() and not hooks.is_dir():
        raise RuntimeError('Effective hook directory is disabled or invalid')
    hooks.mkdir(parents=True, exist_ok=True)
    guard = hooks / 'studio_git_identity.py'
    guard.write_text(pathlib.Path(__file__).with_name('git_identity.py').read_text())
    hook = hooks / 'pre-push'
    marker = '# studio-role-identity J5568'
    if hook.exists() and marker not in hook.read_text():
        backup = hooks / 'pre-push.before-studio-role'
        if backup.exists():
            raise RuntimeError('Existing hook backup requires review')
        if not os.access(hook, os.X_OK):
            raise RuntimeError('Existing hook is not executable; review before chaining')
        hook.rename(backup)
    # Save stdin once so both guards receive exactly the same ref updates.
    hook.write_text('''#!/usr/bin/env python3
# studio-role-identity J5568
import pathlib, subprocess, sys
folder = pathlib.Path(__file__).resolve().parent
payload = sys.stdin.buffer.read()
r = subprocess.run([sys.executable, str(folder / 'studio_git_identity.py'), 'pre-push', *sys.argv[1:]], input=payload)
if r.returncode:
    sys.exit(r.returncode)
old = folder / 'pre-push.before-studio-role'
if old.exists():
    sys.exit(subprocess.run([str(old), *sys.argv[1:]], input=payload).returncode)
''')
    hook.chmod(0o755)
    return 1


if __name__ == '__main__':
    count = 0
    for arg in sys.argv[1:]:
        try:
            count += install(pathlib.Path(arg).resolve())
        except (RuntimeError, subprocess.SubprocessError, OSError):
            sys.exit('Identity installation refused; no identity values printed')
    print(json.dumps({'checkouts_changed': count}))
