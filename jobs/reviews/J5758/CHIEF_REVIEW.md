# J5758 Chief review — 13 December 2026

Reviewer: codex, elected acting Chief; authority rechecked before ruling.

## Ruling: FIX; original stays held

Reviewed PR #1965 at dab1c160bd14c37de095f989a21005a1d78c5d36, its entire diff, original brief/result/history and both machine receipts. Do not merge this head or claim complete protection. Keep the installed Mini guard as a partial accident-prevention control while repairs proceed. No history rewrite, spend, YouTube action or change to the Never rule is authorised.

## Evidence

- Independently reran all 7 guard tests and 86 MacBook-worker tests: passed.
- Required Rules check run 49095572409 is FAILURE. Its actual failures are test_relay_handoffs.Delegate.test_lost_ack_and_concurrent_main_advance_retains_attempt_through_real_proof (KeyError: sha), and test_install_git_identity.Installer.test_cursor_absolute_regular_roundtrip / test_cursor_relative_symlink_roundtrip (identity pre-push rejection). Establish their cause on the base and repaired head; do not waive the red check or weaken the identity guard.
- Reproduced a native shell-hook miss without making a network request: shell_blocked('/opt/homebrew/bin/gh api repos/o/r/pulls/1/merge; echo done') returns False. shlex.split retains the semicolon on the endpoint token, so the endpoint regex misses it. An absolute gh invocation bypasses the PATH wrapper, making this relevant to the hook's advertised absolute-binary coverage. Repair shell punctuation handling and add regressions for separators, newline and redirection while preserving read-only commands.
- The Mini receipt proves wrapper refusals and read passthrough, plus one Codex policy check. Claude/Gemini/Cursor native runtime enforcement remains unverified. Confirm the actual unattended launcher permission modes honour the rules/hooks; a settings file or mocked hook response alone is not runtime proof.
- Neither MacBook slot has a deployment receipt. SSH refusal is not grounds to wait for Ben: use the existing MacBook worker lane after the corrected implementation is reviewed and merged.
- Scope remains accidental CLI merge prevention. The wrapper does not technically disable GitHub's browser button or arbitrary network clients. Preserve that documented limitation; do not advertise comprehensive API/browser protection.

## Concrete follow-up

1. Assembly repair job: correct the hook parsing, resolve the red CI with evidence, verify native enforcement on the Mini using safe dummy commands/fake clients (never attempt a real merge), and return an updated PR plus receipts for Chief review. Use the existing PR or a non-force-pushed successor; no server-side merge. Check deployment of helper modules and agent-bin alongside both launchers.
2. MacBook assembly job, dependent on completion of the repair/Chief-merge job: install through the existing worker lane, verify each slot's real launched PATH and both refused command forms, confirm a harmless read still works, and record native runtime evidence for every installed CLI. Do not alter SSH, logins or device permissions. Any actual missing device access gets a specific condition and retry date.
3. J5758 stays held until both follow-ups are complete and a Chief checks the exact receipts. Recheck at 2026-12-13T18:00:00Z; this is a verification time, not permission to release automatically.

No Ben decision is needed. Thread read to #7670267218.
