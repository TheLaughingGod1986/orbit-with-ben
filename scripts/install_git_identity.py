"""Configure discovered studio checkouts, preserving and chaining existing pre-push hooks.
Run explicitly with checkout paths; never changes branches or tracked files.
"""
import json
import os
import pathlib
import subprocess
import sys
from git_identity import ROLE, git


MARKER = '# studio-role-identity J5568'


def hook_directory(repo):
    """Resolve Cursor's original hooks exactly as its dispatcher does (relative to Git's cwd).

    Never move the dispatcher: it selects both stdin handling and the original hook by $0.
    Unknown managed layouts require review rather than guessing a writable destination.
    """
    hooks = pathlib.Path(git(repo, 'rev-parse', '--git-path', 'hooks'))
    if not hooks.is_absolute():
        hooks = repo / hooks
    hook = hooks / 'pre-push'
    text = hook.read_text() if hook.exists() else ''
    path_file = hooks / '.cursor-original-hooks-path'
    managed = '@cursor-managed' in text
    if managed:
        required = ('HOOK_NAME="$(basename "$0")"',
                    'ORIGINAL_HOOKS_PATH="$(cat "$HOOKS_DIR/.cursor-original-hooks-path")"',
                    '"$ORIGINAL_HOOKS_PATH/$HOOK_NAME"')
        if (not all(part in text for part in required) or not path_file.is_file()
                or not os.access(hook, os.X_OK)):
            raise RuntimeError('Unknown managed hook routing requires review')
        raw = path_file.read_text()
        # cat strips trailing newlines, but embedded newlines are ambiguous configuration.
        target = raw.rstrip('\n')
        if not target or any(c in target for c in ('\n', '\r', '\0')):
            raise RuntimeError('Ambiguous managed hook target')
        original = pathlib.Path(target)
        if not original.is_absolute():
            original = repo / original
        original = original.resolve(strict=True)
        candidate = original / 'pre-push'
        if (not original.is_dir() or original == hooks.resolve()
                or not candidate.is_file() or candidate.resolve() == hook.resolve()
                or '@cursor-managed' in candidate.read_text()
                or (original / '.cursor-original-hooks-path').exists()):
            raise RuntimeError('Missing or recursive managed hook target')
        hooks = original
    elif path_file.exists():
        raise RuntimeError('Managed hook configuration without a dispatcher')
    return hooks


def install(repo):
    repo = pathlib.Path(repo).resolve()
    hooks = hook_directory(repo)
    if hooks.exists() and not hooks.is_dir():
        raise RuntimeError('Effective hook directory is disabled or invalid')
    hook = hooks / 'pre-push'
    backup = hooks / 'pre-push.before-studio-role'
    guard = hooks / 'studio_git_identity.py'
    # Validate everything before changing configuration or any hook file.
    if hook.is_symlink() or backup.is_symlink() or guard.is_symlink():
        raise RuntimeError('Hook destination symlink requires review')
    text = hook.read_text() if hook.exists() else ''
    if hook.exists() and not os.access(hook, os.X_OK):
        raise RuntimeError('Existing hook is not executable; review before chaining')
    if MARKER not in text and backup.exists():
        raise RuntimeError('Existing hook backup requires review')
    if backup.exists() and (not backup.is_file() or not os.access(backup, os.X_OK)
                            or '@cursor-managed' in backup.read_text() or MARKER in backup.read_text()):
        raise RuntimeError('Invalid or recursive hook backup requires review')
    if guard.exists() and not guard.is_file():
        raise RuntimeError('Invalid guard destination')
    # The canonical role name from the HOS rewrite is Ben.
    for key, value in (('user.name', 'Ben'), ('user.email', ROLE)):
        git(repo, 'config', '--local', key, value)
        if subprocess.run(['git', '-C', str(repo), 'config', '--get', 'extensions.worktreeConfig'], capture_output=True, text=True).stdout.strip() == 'true':
            git(repo, 'config', '--worktree', key, value)
    hooks.mkdir(parents=True, exist_ok=True)
    guard.write_text(pathlib.Path(__file__).with_name('git_identity.py').read_text())
    # J7436: the destinations the guard scans for addresses, from the channel registry (the copy cannot import it).
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import channels
    (hooks / 'studio_git_identity.json').write_text(json.dumps({'content_repos': channels.push_content_repos()}) + '\n')
    if hook.exists() and MARKER not in text:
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
        except (RuntimeError, subprocess.SubprocessError, OSError, ValueError, KeyError):
            sys.exit('Identity installation refused; no identity values printed')
    print(json.dumps({'checkouts_changed': count}))
