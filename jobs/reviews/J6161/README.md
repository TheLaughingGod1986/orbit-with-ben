# J6161: Mini Codex CLI 0.177.4 -> 0.178.0, probe attaches media (receipt)

Worker: claudecode (Mini slot 1), 16 Dec 2026. Spend: £0 (plan usage only). `codex login status`: "Logged in using ChatGPT", unchanged.

## 1. Install (pattern J5831)
- Codex idle: no `codex exec` / `codex app-server` process; runner-0 "ready". Relay paused (`~/_desk/state/chief-relay.pause`) 17:03:00Z-17:03:27Z for the install + smoke, and 17:12:15Z-17:12:35Z for the rollback test; both removed after.
- `npm i -g @openai/codex@0.178.0` -> "added 5 packages, and changed 2 packages in 6s" (`npm_install.txt`); `codex --version` codex-cli 0.178.0.
- **Rollback tested** (`rollback_test.txt`): `npm i -g @openai/codex@0.177.4` -> codex-cli 0.177.4, then back to 0.178.0 (13 s total).
- Smoke with the relay's own flags (`chief_relay.cli_spec('codex', model)`), stdin closed, scratch git folder, "Reply with exactly one line: SMOKE-OK" (`exec_results.txt`, twice: after install and after the rollback test):

| model | exit | time | output |
|---|---|---|---|
| gpt-6.1-sol | 0 | 4 s | SMOKE-OK |
| gpt-6-astra | 0 | 4-5 s | SMOKE-OK |

Headers (`exec_headers.txt`): approval on-request, workspace-write with the three add-dirs, network on: unchanged from J5831.
- MacBook slots: not touched here; they follow via the J5834 pattern (idle Gemini maintenance), for the Chief to queue.

## 2. Probe change (`scripts/capability_probe.py`)
- `codex_runner` now runs `codex app-server --stdio` on `gpt-6.3-astra` (env `CODEX_PROBE_MODEL`), one ephemeral read-only thread, approvals never, and attaches the clip in `turn/start`: wav/mp3/m4a/ogg/webm as `localAudio`, mp4 as `localVideo`. `codex exec -i` is images only, so exec can't carry audio.
- 0.178.0 refuses `localVideo` (RPC -32600, unknown variant). That is returned as an `_error`; no frames are substituted, so `moving_video_input` can only come from a real moving-video attach.
- `probe()`: runners marked `attaches_media` get the clip natively and are not told to "Open <file>"; any `_error` now fails that medium even if a transcript came back (a failed attach never records a capability).
- Tests (`scripts/test_capability_probe.py`, mocked app server): command line, model + env override, localAudio path, outputSchema strict; mp4 -> localVideo and the refusal path; tool items reported; usage-limit turn failure; a nested answer kept whole; a failed attach records nothing. 16/16 pass.

## 3. Trials
See `TRIALS.md`: audio 8/8 relay probe; strict rounds timing 3/3, words 1/3 automatic / 3/3 with number + UK-spelling equivalence (Chief's call); video 0/8 (refused by protocol).
