# J5758 — Mini installation receipt, 13 Dec 2026

Worker: codex. No merge, PASS, history rewrite or spend.

Installed user-level settings with the installer in this branch. Private backups
are under the local `_desk/rescue/J5758-*` folders; no settings contents or private
addresses were copied into this receipt.

- Codex: `~/.codex/rules/studio-no-server-merge.rules`; execpolicy check returned `forbidden` for `gh pr merge 0`.
- Claude Code: added deny rules and a PreToolUse shell hook to user settings.
- Gemini agy: added command deny rules to CLI settings.
- Cursor: added Shell deny entries and a preToolUse hook to user hooks.
- `~/.local/bin/gh` points to `~/_desk/bin/agent_gh_guard.py`, ahead of Homebrew in relay PATH.
- Wrapper `gh pr merge 0`: exit 64, local-merge guidance returned, no GitHub call.
- Wrapper `gh api -X PUT repos/example/example/pulls/0/merge`: exit 64, no GitHub call.
- Wrapper read `gh api repos/TheLaughingGod1986/orbit-with-ben/pulls/1957 --jq .number`: exit 0, returned 1957.
- Seven guard/installer/hook tests, 86 MacBook-worker regression tests and 130 Chief-relay regression tests passed.

Native Claude, Gemini and Cursor rule parsing has not been exercised by waking
those agents; no claim of end-to-end native enforcement. The wrapper is the tested
common control. New native rules require fresh CLI sessions. Current relay runs
are not interrupted. Launcher changes await Chief review and deployment.

Disk: the initial system-volume worktree failed for lack of space. Prescribed
mini_repair completed; nas_offload reported an existing offload already running.
Work continued in the writable SSD scratch worktree. No NAS file was deleted.
