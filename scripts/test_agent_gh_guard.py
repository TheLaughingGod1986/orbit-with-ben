import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from agent_gh_guard import blocked, guarded_env, shell_blocked
from install_agent_merge_guard import install
import json
import sys


class MergeGuardTests(unittest.TestCase):
    def test_refuses_merge_forms(self):
        cases = [
            ["pr", "merge", "123", "--squash"],
            ["-R", "owner/repo", "pr", "merge", "123"],
            ["pr", "--repo=owner/repo", "merge", "123"],
            ["api", "repos/o/r/pulls/1/merge", "-X", "PUT"],
            ["api", "--method=PUT", "repos/o/r/pulls/1/merge"],
            ["api", "https://api.github.com/repos/o/r/pulls/1/merge/?x=1"],
            ["api", "/repos/o/r/pulls/1%2fmerge"],
        ]
        for args in cases:
            with self.subTest(args=args):
                self.assertTrue(blocked(args))

    def test_preserves_reads_and_other_commands(self):
        for args in [["api", "repos/o/r/pulls/1"], ["pr", "view", "1"],
                     ["api", "repos/o/r/pulls/1/reviews"], ["pr", "create"]]:
            self.assertFalse(blocked(args))

    def test_shell_hook_detection(self):
        self.assertTrue(shell_blocked("cd /tmp && /opt/homebrew/bin/gh api -X PUT repos/o/r/pulls/1/merge"))
        self.assertFalse(shell_blocked("gh api repos/o/r/pulls/1 --jq .number"))

    def test_shell_separators_and_redirections(self):
        endpoint = "/opt/homebrew/bin/gh api repos/o/r/pulls/1/merge"
        for suffix in ["; echo done", "\n echo done", "&& echo done", "|| true",
                       "| cat", ">/dev/null", " 2>/dev/null", "&", ")"]:
            with self.subTest(suffix=suffix):
                self.assertTrue(shell_blocked(endpoint + suffix))
        for command in ["echo before; " + endpoint, "( " + endpoint + " )",
                        "gh pr >/dev/null merge 1", "gh 2>/dev/null pr merge 1",
                        "gh pr merge 1; echo done", "gh pr merge 1\ntrue"]:
            self.assertTrue(shell_blocked(command), command)
        for command in ["gh api repos/o/r/pulls/1; echo done",
                        "gh pr view 1 >/dev/null", "gh pr view 1\necho merge",
                        "gh api 'repos/o/r/pulls/1/merge;literal'",
                        "echo safe # gh pr merge 1"]:
            self.assertFalse(shell_blocked(command), command)

    def test_install_preserves_settings_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d)
            settings = home / ".claude/settings.json"
            settings.parent.mkdir()
            settings.write_text(json.dumps({"permissions": {"allow": ["Bash(ls:*)"]}, "theme": "dark"}))
            install(home, True)
            result = install(home, True)
            self.assertEqual(result["changed"], [])
            data = json.loads(settings.read_text())
            self.assertEqual(data["theme"], "dark")
            self.assertEqual(data["permissions"]["allow"], ["Bash(ls:*)"])
            self.assertIn("PreToolUse", data["hooks"])

    def test_existing_client_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d)
            client = home / ".local/bin/gh"
            client.parent.mkdir(parents=True)
            client.write_text("existing client")
            with self.assertRaises(RuntimeError):
                install(home, True)
            self.assertFalse((home / ".claude").exists())

    def test_hook_refuses_without_authorizing_other_commands(self):
        guard = Path(__file__).with_name("agent_gh_guard.py")
        for flavor in ["cursor", "claude"]:
            for command, refused in [("gh pr merge 1", True), ("gh api repos/o/r/pulls/1", False)]:
                r = subprocess.run([sys.executable, str(guard), "--hook", flavor], input=json.dumps({"tool_input": {"command": command}}), capture_output=True, text=True)
                self.assertEqual(r.returncode, 0)
                data = json.loads(r.stdout)
                self.assertEqual(bool(data), refused)

    def test_gemini_native_hook_contract(self):
        guard = Path(__file__).with_name("agent_gh_guard.py")
        for command, refused in [("/dummy/gh pr merge 0", True),
                                 ("/dummy/gh api repos/o/r/pulls/0/merge; true", True),
                                 ("/dummy/gh api repos/o/r/pulls/0", False)]:
            r = subprocess.run([sys.executable, str(guard), "--hook", "gemini"],
                               input=json.dumps({"toolCall": {"name": "run_command",
                                                             "args": {"CommandLine": command}}}),
                               capture_output=True, text=True, check=True)
            result = json.loads(r.stdout)
            self.assertEqual(result.get("decision"), "deny" if refused else None)

    def test_gemini_install_preserves_other_named_hooks(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d)
            path = home / ".gemini/config/hooks.json"
            path.parent.mkdir(parents=True)
            other = {"enabled": False, "Stop": [{"command": "true"}]}
            path.write_text(json.dumps({"other": other}))
            install(home, True)
            data = json.loads(path.read_text())
            self.assertEqual(data["other"], other)
            self.assertEqual(data["studio-no-server-merge"]["PreToolUse"][0]["matcher"], "run_command")
            self.assertEqual(install(home, True)["changed"], [])

    def test_wrapper_refusal_and_passthrough(self):
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / "gh"
            fake.write_text("#!/bin/sh\nprintf '%s\\n' \"$@\"\nexit 7\n")
            fake.chmod(0o755)
            installed = Path(d) / "installed"
            installed.mkdir()
            (installed / "gh").symlink_to(Path(__file__).with_name("agent_gh_guard.py").resolve())
            env = guarded_env(dict(os.environ, PATH=str(installed) + os.pathsep + d + os.pathsep + os.environ["PATH"]))
            r = subprocess.run(["gh", "pr", "merge", "1"], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 64)
            self.assertIn("safe_pr_merge.py", r.stderr)
            r = subprocess.run(["gh", "api", "repos/o/r/pulls/1"], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 7)
            self.assertIn("repos/o/r/pulls/1", r.stdout)


if __name__ == "__main__":
    unittest.main()
