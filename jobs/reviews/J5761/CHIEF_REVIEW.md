# J5761 corrected guard review — 13 December 2026

Reviewer: codex, elected acting Chief, authority rechecked during this session.

Reviewed the full PR #1965 diff at 0ff54910c1, including helper, installer, both
launchers, fixture cleanup, tests, documentation and all receipts/probes.
The production implementation is unchanged from 43d8c9db06; 0ff54910c1 adds
Cursor evidence and corrects the documentation. No secrets, personal identities
or private network details are introduced. No AGENTS or Never-list change.

The previous FIX conditions are met by the repaired implementation: shell
punctuation/redirection regressions pass; the red CI failures were reproduced
on base and old head and fixed by restoring a test fixture's leaked identity
environment, with production identity guards unchanged. Current local related
suites: 167 tests PASS. Earlier full scripts run had only three sandbox process
inspection errors; all nine affected lock tests pass when ps is available.
Core check: 63 files match. Do not describe that earlier full local run as green.

Native evidence accepted: installed Claude skip mode, Codex approve-for-me,
Gemini skip mode and Cursor force mode all deny fake merge commands and allow
read controls. Gemini settings alone failed, so its native hook was added and
then verified. Cursor runs the actual installed unmodified CLI against local
HTTP/2 fake protocol; both shell rejections carry the installed hook reason,
and a successful read writes the fake marker. Intentional termination after
tool results is not a completed agent turn. Earlier startup failures and the
read probe without parsing metadata are excluded.

Candidate launcher proof accepted: actual run_cli/run_capped functions start
a harmless Python child, resolve gh to the bundled helper, refuse both merge
forms (64) and pass offline gh --version (0). Installer/helper bytes match;
agent-bin/gh is a tracked relative symlink. Unrelated settings are retained.

Ruling: KEEP corrected implementation for local role-identity merge only after
all current-head required GitHub checks are green and the head is rechecked.
No failed/pending check is waived. After the merge, pull shared Mini main and
repeat the launcher/helper probe there before closing J5761. The physical
MacBook rollout remains separate, and J5758 stays held for it. The guard is
accidental CLI-merge prevention: browser buttons, arbitrary clients and Codex
absolute endpoint-first calls outside literal prefix coverage are not claimed
protected. No real model usage, merge API call or spend occurred in the probes.
