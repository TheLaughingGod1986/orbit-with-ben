# J5761 repair checkpoint — 13 December 2026

Worker: codex. Incomplete; no merge, production PASS or rollout acceptance.

## Code and checks

- Shell hook now tokenizes shell punctuation independently of argv, handles comments and redirections between argument words, and detects absolute gh merge endpoints followed by semicolon, newline, pipe, conditionals, background operator or output redirection. Added read-only and quoted-literal controls. Eight guard tests pass.
- CI run 49095572409: all three cited errors reproduce on current main and original PR head when running test_mini_repair before test_install_git_identity and test_relay_handoffs in one process (71 tests: two failures, one error on each). The mini-repair fixture leaked its dummy GIT_AUTHOR/GIT_COMMITTER environment. Restoring that environment with unittest cleanup fixes the order dependency. No production identity protection changed.
- Repaired ordered suite including guard: 79 tests pass. Individual original identity installer suite: 7 pass; handoff suite: 50 pass. git diff --check passes.
- Complete scripts test run detached in tmux J5761-checks. Log: ~/_desk/logs/J5761-checks.log; exit receipt: ~/_desk/logs/J5761-checks.done. Check these before restarting tests. Local runner: /Volumes/MiniWork/scratch/J5761-run-checks.py. Required GitHub checks still need a green read at the published corrected head.

## Installed Mini evidence

- Reinstalled only changed helper through install_agent_merge_guard.py --apply. Installed helper bytes match this branch. Existing unrelated settings retained; private backup made by installer.
- Real installed Claude Code 2.1.326, --dangerously-skip-permissions -p, received synthetic Bash tool calls from an offline local Anthropic-compatible fake server. Absolute dummy gh pr merge and absolute dummy gh API merge endpoint followed by semicolon were denied by PreToolUse; fake executable marker absent. Read-only dummy API call executed successfully (marker present). No real gh executable or merge API was invoked, and no remote model request was made.
- Private repeatable probe: /Volumes/MiniWork/scratch/J5761-native-probe.py. Completed logs: J5761-native-70pijg5o (endpoint), J5761-native-o0lv8al7 (pr merge), J5761-native-cgkedi15 (read), under the same scratch root. Earlier two prototype probes failed on mock-response formatting; they are not enforcement evidence.
- Installed Codex execpolicy check refuses gh pr merge 0. This is policy evaluator evidence, not proof of the complete --approve-for-me launcher path.
- Gemini and Cursor native unattended enforcement remains unverified. Do not substitute hook unit tests or settings presence for that evidence.
- launchd points at shared checkout scripts/chief_relay.py. Shared main lacks agent_gh_guard.py and agent-bin/gh and does not yet contain guarded_env changes in either launcher. Helper installation is active, launcher rollout is NOT complete. Deploy only after corrected code review/merge, then verify helper/symlink inclusion with both launchers.

## Next actions and limits

Finish safe native runtime probes for Gemini, Cursor and Codex in actual unattended modes, inspect full test receipt and GitHub CI, update PR #1965 without force push, then return for elected Chief review and local role-identity merge. J5761 closes only after corrected merge and accepted Mini receipts; J5758 remains held. MacBook follow-up remains separate. Browser merge buttons and arbitrary network clients remain outside this accidental-command guard.

System-volume worktree creation failed with no space. Authorized mini_repair completed (about 609 MB still free); nas_offload reported an existing offload already running, so no second copy started. Work continued on the scratch SSD. No NAS deletion or history rewrite.
