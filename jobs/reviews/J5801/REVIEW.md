# J5801 — GPT 6.3 Astra evaluation (14 December 2026)

Codex covering. The Mini live `model/list` offers **`gpt-6.3-astra`**, display name GPT-6.3-Astra, on **Codex CLI 0.177.4**. Its advertised inputs are text, image and audio. No model name was guessed. `MODEL.json` records the live entry.

## Results

| Check | Result |
|---|---|
| Mini model discovery | Verified by app-server `model/list`; same ID in the CLI model cache |
| Both MacBook slots | Not verified: the connected MacBook refused SSH connections; no remote CLI or slot configuration was read |
| Tiny smoke prompt | Both exit 0; Astra 4.33 s, Sol 9.35 s; both returned the requested smoke marker (punctuation differed) |
| Plan usage cost | Unknown: rounded shared meter was 96% before and after; concurrent sessions and integer precision prevent attribution |
| Real code task | Original J5709 brief rerun at its pre-fix parent in a throwaway HOS worktree; exit 0 after 311.5 s |
| Code tests | Candidate 18 voice-over tests pass, including 7 new endpoint tests; reference endpoint suite 15 tests passes |
| Diff | Candidate 446 additions / 48 deletions; reference 1261 / 8. Counts include candidate new files |
| Blind native audio | Two fresh 20 s files, two isolated native-input trials: exact words and all timestamps within 0.5 s; no tool calls |
| Moving video | Not supported by this CLI input schema; `localVideo` rejected with JSON-RPC -32600. No video perception claim |

## Audio transport and blindness

There is no audio flag in `codex exec --help`. The CLI's **app-server** accepts `turn/start` input `{"type":"localAudio","path":"<absolute WAV path>"}`. Each ephemeral thread used `gpt-6.3-astra`, no approval, read-only sandbox, and explicit instructions to use only attached native audio, never tools, files or ASR. Answers were written to separate mode-0600 files before fixture generation and not included in model input. `AUDIO_SCORES.json` contains expected/observed answers and media hashes; `audio-results.json` contains the protocol evidence. Final trial durations were 4.30 and 3.95 seconds. A first harness used a buffered reader incorrectly; it was replaced with a queue reader and the final pair was recorded separately.

Both random sentences happened to match; independently generated files had different beep times and different hashes. The native-audio finding is specific to this model and app-server transport. It does not prove the current exec-based relay can hear, or that any other Codex model can hear. Agent-wide capabilities remain empty because the current recorder cannot scope a grant by model/interface. Do not use the evidence to give Sol or ordinary exec runs listening jobs.

Two 20 s video fixtures were generated with a flash, number and cut. Neither was scored: the CLI advertises no video input type, and a protocol probe rejected `localVideo`. Extracting stills would not establish moving-video perception. No moving-video capability was recorded.

Synthetic media and sealed answers remain in MiniWork scratch; no studio media was used or committed. Reproduction scripts are included. Initial fixture rendering used unavailable ffmpeg drawtext; the corrected generator draws number frames with Pillow and encodes them with ffmpeg.

## Code comparison limits

`CODE_COMPARISON.json` records the exact base and reference commits, time, tokens and diff counts. The new model saw the original brief and existing pre-fix evidence, not the finished implementation. Its implementation is retained here as benchmark evidence only; it was not installed in HOS. Its tests and the reference tests exercise different interfaces and are not equivalent coverage. The reference's elapsed time is unavailable. Smaller code and one faster smoke prompt cannot establish model superiority or quota efficiency.

Review issue: the candidate makes a stereo-equivalent -25 dB threshold blocking, whereas the original brief calls for a review flag. No candidate endpoint rule is approved by this evaluation.

## Proposed use — no lane switch

Register the verified ID in MODELS and RUNS_ON so explicitly selected, supervised code jobs may use it. Keep all existing CHAINS, Chief succession, default models and AGENTS.md unchanged. Defer a primary assembly or Chief/reasoning switch until MacBook installation is verified and another representative comparison supports it. Keep Sol as the current assembly primary.

A future model-and-transport-scoped native-audio worker could take independent VO listening checks, including the HOS 011 join, after integration and input verification. It could not take combined listen-and-watch checks without a separate video capability, or review media it produced. This PR does not authorize those jobs or replace Ben's finished-film watch.

## Remaining work

Verify the CLI version and exact offered ID in each MacBook slot through its local worker or restored existing SSH access. No sign-in, service change, API key, purchase or plan change was attempted. The registration-only PR is reviewable while that check remains open. No routing switch, production code change, media spend or YouTube change.

## Validation

29 routing and privacy tests passed (`scripts.test_routing`, `scripts.test_no_private_network`, `scripts.test_email_ratchet`); `git diff --check` passed. Candidate voice-over tests were separately rerun: 18 passed. Reference endpoint tests were rerun: 15 passed.
