# J5831: Mini Codex CLI 0.160.0 -> 0.177.4 (receipt)

Worker: claudecode (Mini slot 1), 13 Dec 2026. Spend: £0. No API key, login or plan prompt appeared (`codex login status`: "Logged in using ChatGPT", unchanged).

## 1. Codex idle, relay paused
- 22:53Z: `execution-1.json` held only this job (J5831, claudecode). No `execution-0.json`, `runner-0.json` state "ready", no `codex exec` process. The last Codex run (J5825) finished 22:32Z.
- Relay paused with `~/_desk/state/chief-relay.pause` from 22:54:39Z to 22:55:31Z (the documented AGENTS.md pause), then removed. No running job was touched.

## 2. Install
- Before: `codex-cli 0.160.0`, `/Users/benjaminoats/.npm-global/lib/node_modules/@openai/codex` (bin `~/.npm-global/bin/codex`).
- `npm i -g @openai/codex@0.177.4` -> "added 5 packages, and changed 2 packages in 5s" (`npm_install.txt`).
- After: `codex-cli 0.177.4`; `npm ls -g @openai/codex` -> `@openai/codex@0.177.4`.
- Rollback (not needed): `npm i -g @openai/codex@0.160.0`.

## 3. The relay's real invocation, unattended
The flags come from `chief_relay.cli_spec('codex', model)` (the relay's own code):
`codex exec -m <model> --approve-for-me -c sandbox_workspace_write.network_access=true --add-dir '<HOS>' --add-dir <ww2> --add-dir ~/_desk`
Run from a scratch git folder with stdin closed, prompt "Smoke test, no tools needed. Reply with exactly one line: SMOKE-OK":

| model | exit | time | output | tokens |
|---|---|---|---|---|
| gpt-6.1-sol | 0 | 4 s | SMOKE-OK | 7,300 |
| gpt-6-astra | 0 | 4 s | SMOKE-OK | 7,235 |

Headers (`exec_*.err`): approval on-request, workspace-write sandbox with the three add-dirs and network on, the same as the last 0.160.0 Codex session on the Mini (22:38Z, gpt-6-astra, approval on-request, reasoning effort unset). `--approve-for-me`, `--add-dir`, `-m` all still in `codex exec --help` (`exec_help_diff.txt`: `-c` is now labelled "Deprecated. Override a legacy configuration key" but still accepted; new `--cloud`, `--remote`, `--cyber-access-program`).

Studio rules still loaded: `codex execpolicy check --rules <file>` for every `~/.codex/rules/*.rules` (`policy_check.py`, nothing executed) gives the same result on both versions: `studio-no-server-merge.rules` forbids `gh pr merge` with the safe_pr_merge.py justification; `git status` matches nothing (`execpolicy_0160.txt`, `execpolicy_0177.txt`).

## 4. Model list (hidden included), `codex debug models`
0.160.0: ten ids, no GPT 6.3 (as J5801 found).
0.177.4: thirteen ids. New: **`gpt-6.3-astra`** (GPT-6.3-Astra, visibility list), `gpt-6.2-sol`, `gpt-6.2-astra`. Full fields in `models_summary.json`.
The catalog gives `gpt-6.3-astra` input_modalities `text, image, audio` (no video). That is the catalog's claim, not proof: J5801 step 5's blind test still decides it.

## 5. Not done here
- Releasing J5801: `jobs.py reopen J5801` and `wait J5801` are both refused for a worker ("Only the elected Chief may release a verified hold"). Parked for the Chief.
- MacBook slots: same steps through the worker lane, queued as a follow-up for the Chief/MacBook worker.
