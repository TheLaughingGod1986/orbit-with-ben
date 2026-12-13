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


## Second repair checkpoint — 13 December 2026, 11:30Z

No merge or rollout acceptance. Native proofs used only local fake model servers,
dummy credentials and harmless fake gh executables. No real merge attempted.

- GitHub required check at 0e49282501 passed (49099243376).
- Detached full scripts suite finished: 2,062 tests, 2 failures / 1 error,
  14 skipped. All three were WorktreeLocks tests because sandbox denied ps,
  so the fail-closed lock guard retained locks. Re-ran all 9 tests in that class
  with process inspection available: PASS. No production weakening or unrelated
  test edit; no claim that the complete local suite passed.
- Re-ran guard/mini-repair/identity/handoff/MacBook suites together: 165 PASS.
- Codex actual installed exec --approve-for-me, offline Responses fake server:
  dummy absolute gh pr merge and method-first API merge both rejected before
  execution with role-merge policy reason. Dummy absolute API read executed.
- Gemini actual installed agy --dangerously-skip-permissions, offline Gemini API
  fake server: initial valid absolute dummy pr merge EXECUTED. Existing settings
  denies were insufficient. Added native PreToolUse hook in shared
  ~/.gemini/config/hooks.json, using installed CLI embedded hook documentation:
  named top-level hooks; toolCall.args.CommandLine input; decision/reason output.
  Reinstalled helper and this hook with private backups and unrelated settings
  retained. Both merge forms now denied before execution; read control executes.
- Updated guard suite: 10 PASS, including Gemini input/output contract and
  preserving unrelated named hooks. Repeatable offline probes are probe_codex.py
  and probe_gemini.py here. Set J5761_PROBE_ARGS for the three command cases.
  JSON receipt records private scratch folder names and log hashes without logs,
  keys, settings dumps or private network details.
- System volume below 20 GB: nas_offload --apply confirmed another offload is
  already running; did not start another copy or delete any NAS content.

Next: finish Cursor native unattended proof, rerun relevant checks / CI at the
new head, return corrected PR for elected-Chief review, local role-identity
merge, then verify shared Mini launcher/helper rollout. J5758 remains held.

Cursor investigation: local fake endpoint reached authentication and startup RPCs
with dummy credentials, but the mock did not implement Cursor's protobuf model
catalogue / streaming protocol and the CLI exited with Protocol error before a
tool call. This is NOT a deny test and does not prove installed Cursor protection.
Private harness: scratch/J5761-cursor-probe.py; latest private log folder
J5761-cursor-caz0odfu. Continue the offline mock protocol rather than invoking
paid models. No model usage/down flag should be inferred from this synthetic
protocol error. Do not repeat the incomplete probe as acceptance evidence.

## Third repair checkpoint — 13 December 2026, 12:20Z

Completed Cursor native evidence using installed unmodified CLI in `-p --force`
mode and a local TLS HTTP/2 Connect fake service. Earlier protocol failures were
caused by an HTTP/1 server and waiting for bidirectional request EOF. The final
harness loads only protobuf definitions from the installed bundle in a private
probe process; it never rewrites installed CLI code. Both absolute fake `gh pr
merge` and API merge followed by semicolon return native shell `rejected` with
the installed hook's role-merge reason and no fake marker. A valid parsed-command
read control returns `success` and writes the marker. A preliminary read lacking
parsing metadata returned spawnError and is excluded. CLI termination 143 is
intentional after capturing the tool result, not a claimed successful turn.

Repeatable harness: `probe_cursor.cjs`; sanitized receipt: CURSOR_NATIVE_RECEIPT.json.
Existing Claude, Codex and Gemini native evidence remains as previously recorded.
Next: complete corrected-head Chief review/local role merge and verify shared
launcher/helper deployment. J5758 remains held for the separate MacBook follow-up.
