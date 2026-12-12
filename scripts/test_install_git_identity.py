"""Installer regressions: preserve Cursor routing and repository hooks without live deployment."""
import json
import os
import pathlib
import subprocess
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import install_git_identity as installer
from test_git_identity import Fixture, git, ROLE, PERSONAL, commit_as

# Cursor's routing contract: name from $0, path relative to Git's hook cwd,
# stdin buffered once and replayed to each pre-push consumer.
DISPATCHER = '''#!/bin/bash
# @cursor-managed
set -e
HOOKS_DIR="$(cd "$(dirname "$0")" && pwd)"
HOOK_NAME="$(basename "$0")"
HOOK_STDIN=""
if [ "$HOOK_NAME" = "pre-push" ]; then HOOK_STDIN="$(cat)"; fi
run_hook() {
    if [ "$HOOK_NAME" = "pre-push" ]; then
        printf '%s\\n' "$HOOK_STDIN" | "$@"
    else
        "$@"
    fi
}
ORIGINAL_HOOKS_PATH="$(cat "$HOOKS_DIR/.cursor-original-hooks-path")"
if [ -x "$ORIGINAL_HOOKS_PATH/$HOOK_NAME" ]; then
    run_hook "$ORIGINAL_HOOKS_PATH/$HOOK_NAME" "$@"
fi
for cursor_hook in "$HOOKS_DIR"/$HOOK_NAME.cursor*; do
    if [ -x "$cursor_hook" ]; then run_hook "$cursor_hook" "$@"; fi
done
'''


class Installer(Fixture):
    def recorder(self, path, output, code=0):
        path.write_text('#!/usr/bin/env python3\nimport json, pathlib, sys\n'
                        + f'pathlib.Path({str(output)!r}).write_text(json.dumps([sys.argv[1:], sys.stdin.read()]))\n'
                        + f'sys.exit({code})\n')
        path.chmod(0o755)

    def managed(self, relative=False, symlink=True):
        hooks = self.work / 'dispatch'
        hooks.mkdir()
        original = self.work / 'original hooks'
        original.mkdir()
        git(self.work, 'config', 'core.hooksPath', 'dispatch')
        script = hooks / 'dispatcher'
        script.write_text(DISPATCHER)
        script.chmod(0o755)
        hook = hooks / 'pre-push'
        if symlink:
            hook.symlink_to('dispatcher')
        else:
            hook.write_text(DISPATCHER)
            hook.chmod(0o755)
        (hooks / '.cursor-original-hooks-path').write_text(('original hooks' if relative else str(original)) + '\n')
        self.original_log = self.work / 'original.json'
        self.cursor_log = self.work / 'cursor.json'
        self.recorder(original / 'pre-push', self.original_log)
        self.recorder(hooks / 'pre-push.cursor.check', self.cursor_log)
        return hooks, original

    def invoke(self, hook, payload):
        return subprocess.run([str(hook), 'origin', str(self.remote)], cwd=self.work,
                              input=payload, capture_output=True, text=True)

    def snapshot(self):
        return {str(p.relative_to(self.work)): (p.read_bytes(), p.stat().st_mode,
                os.readlink(p) if p.is_symlink() else None)
                for p in self.work.rglob('*') if p.is_file()}

    def test_cursor_relative_symlink_roundtrip(self):
        self.cursor_roundtrip(relative=True, symlink=True)

    def test_cursor_absolute_regular_roundtrip(self):
        self.cursor_roundtrip(relative=False, symlink=False)

    def cursor_roundtrip(self, relative, symlink):
        hooks, original = self.managed(relative, symlink)
        hook = hooks / 'pre-push'
        before = hook.read_bytes()
        base = git(self.work, 'rev-parse', 'HEAD')
        good = commit_as(self.work, 'good')
        payload = f'refs/heads/main {good} refs/heads/main {base}\n'
        result = self.invoke(hook, payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = [json.loads(p.read_text()) for p in (self.original_log, self.cursor_log)]
        installer.install(self.work)
        installed = self.snapshot()
        installer.install(self.work)
        self.assertEqual(self.snapshot(), installed)
        self.assertEqual(hook.read_bytes(), before)
        self.assertEqual(hook.is_symlink(), symlink)
        self.assertFalse((hooks / 'pre-push.before-studio-role').exists())
        self.assertTrue((original / 'pre-push.before-studio-role').is_file())
        result = self.invoke(hook, payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([json.loads(p.read_text()) for p in (self.original_log, self.cursor_log)], expected)
        self.assertEqual(expected[0], [['origin', str(self.remote)], payload])


    def test_disallowed_identity_blocks_real_cursor_push(self):
        hooks, original = self.managed(True)
        installer.install(self.work)
        git(self.work, 'checkout', '-qb', 'blocked')
        commit_as(self.work, 'unsafe', PERSONAL)
        result = subprocess.run(['git', 'push', 'origin', 'blocked'], cwd=self.work, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(PERSONAL, result.stderr)
        self.assertFalse(self.original_log.exists())
        self.assertFalse(self.cursor_log.exists())
        result = subprocess.run(['git', 'rev-parse', '--verify', 'blocked'], cwd=self.remote, capture_output=True)
        self.assertNotEqual(result.returncode, 0)

    def test_ordinary_repository_hook_preserves_input_arguments_and_failure(self):
        hooks = self.work / '.git' / 'hooks'
        hook = hooks / 'pre-push'
        output = self.work / 'hos-hook.json'
        self.recorder(hook, output, 23)
        original = hook.read_bytes()
        installer.install(self.work)
        installer.install(self.work)
        base = git(self.work, 'rev-parse', 'HEAD')
        payload = f'(delete) {"0" * 40} refs/heads/old {base}\n'
        result = self.invoke(hook, payload)
        self.assertEqual(result.returncode, 23)
        self.assertEqual(json.loads(output.read_text()), [['origin', str(self.remote)], payload])
        self.assertEqual((hooks / 'pre-push.before-studio-role').read_bytes(), original)

    def test_fresh_repository_installs_without_original_hook(self):
        installer.install(self.work)
        installer.install(self.work)
        hook = self.work / '.git' / 'hooks' / 'pre-push'
        self.assertFalse((hook.parent / 'pre-push.before-studio-role').exists())
        self.assertEqual(self.invoke(hook, '').returncode, 0)

    def test_invalid_managed_routes_leave_files_and_config_untouched(self):
        hooks, original = self.managed(True)
        route = hooks / '.cursor-original-hooks-path'
        target = original / 'pre-push'
        mutations = {
            'empty': lambda: route.write_text(''),
            'multiline': lambda: route.write_text('original hooks\nother\n'),
            'missing-directory': lambda: route.write_text('missing'),
            'same-directory': lambda: route.write_text('dispatch'),
            'missing-file': lambda: target.unlink(),
            'recursive-dispatcher': lambda: target.write_text(DISPATCHER),
            'alias-dispatcher': lambda: (target.unlink(), target.symlink_to(hooks / 'dispatcher')),
            'unknown-layout': lambda: (hooks / 'dispatcher').write_text('# @cursor-managed\nexit 0\n'),
            'missing-route': lambda: route.unlink(),
            'nonexecutable-original': lambda: target.chmod(0o644),
            'guard-symlink': lambda: (original / 'studio_git_identity.py').symlink_to(target),
            'existing-backup': lambda: (original / 'pre-push.before-studio-role').write_text('old'),
        }
        for name, mutate in mutations.items():
            with self.subTest(name=name):
                if target.is_symlink():
                    target.unlink()
                self.recorder(target, self.original_log)
                (hooks / 'dispatcher').write_text(DISPATCHER)
                route.write_text('original hooks\n')
                (original / 'pre-push.before-studio-role').unlink(missing_ok=True)
                (original / 'studio_git_identity.py').unlink(missing_ok=True)
                mutate()
                before = self.snapshot()
                with self.assertRaises((RuntimeError, OSError)):
                    installer.install(self.work)
                self.assertEqual(self.snapshot(), before)


if __name__ == '__main__':
    unittest.main()
