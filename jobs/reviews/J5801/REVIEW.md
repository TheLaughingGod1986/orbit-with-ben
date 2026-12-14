# J5801 — GPT 6.3 evaluation, 14 December 2026

Status: evaluation complete on all three machines/slots (Mini here; both MacBook slots via J5867, merged in PR #1994/#1995, see `MACBOOK_VERIFICATION.md`). Catalog registration only, no automatic routing or Chief-role change. No audio or moving-video capability granted. Final proposal parked for the Chief.

## Installed model and smoke test

The Mini's authenticated Codex CLI 0.177.4 `model/list` returns **gpt-6.3-astra**, display name GPT-6.3-Astra, with text/image/audio input modalities. This is a live CLI result, not a guessed model identifier. `MODELS.json` and `MINI_INVENTORY.json` contain sanitized results. Both MacBook slot heartbeats were fresh, but no existing MacBook SSH service was discovered; heartbeats cannot substitute for the actual model picker. J5867 runs that check on the device itself, in both worker contexts.

Each smoke prompt used `codex exec --ephemeral --skip-git-repo-check --ignore-user-config -C <scratch> -s read-only -m <exact-id> --json` and requested exactly `STUDIO_SMOKE_OK`, without tools. Both returned exactly that with exit 0:

| Model | Wall time | Input tokens | Cached input | Output tokens |
|---|---:|---:|---:|---:|
| gpt-6.3-astra | 4.669 s | 17,437 | 0 | 9 |
| gpt-6.1-sol | 3.417 s | 14,131 | 10,240 | 9 |

The shared plan meter read 96% before and 96% at the next read after the smoke/media probes. This whole-percent reading and different system-prompt/caching sizes cannot establish relative plan consumption. No API credential, payment, plan change, top-up or extra credit purchase was used. Raw account objects and account identifiers remain outside git.

## Blind media test

Two fresh 20-second WAV/MP4 pairs were generated in scratch. Before creating each pair, expected answers were written to a sealed file. The audio combines a macOS `say` sentence, continuous background tone, a 250 ms 1 kHz beep and two seconds of complete silence. The video has a red flash, a one-second number and a hard cut from navy to a green field with yellow circle. Pillow rendered the video frames into ffmpeg because the installed ffmpeg lacks `drawtext`.

Although `codex exec --help` has only `--image`, the installed CLI app server supports native audio. Exact route: `codex app-server --stdio`, then `turn/start` with `input: [{type: "text", text: <question>}, {type: "localAudio", path: <wav>}]`. Each round used a new ephemeral thread, with tools forbidden; no answer file, generator, transcript or timing hints were supplied. The model was asked for the exact sentence and beep/silence timings. `BLIND_MEDIA.json` records sealed expectations, model answers, file hashes and scoring.

| Round | Exact words | Beep error | Silence-start error | Silence-duration error | Result |
|---|---|---:|---:|---:|---|
| 1 | yes | 0.0 s | 0.0 s | 0.0 s | meets protocol |
| 2 | yes | 0.3 s | **0.6 s** | 0.5 s | fails 0.5 s maximum |

Therefore **audio_input is not approved** under this job's two-round protocol. This shows native audio acceptance and accurate transcription on these two synthetic files, not validated studio listening or endpoint judgment. Do not route HOS 011's final-word check, Short listening or any other audio QA to it on this evidence.

Both native `localVideo` requests were rejected before model inference with RPC error -32600: unknown variant; accepted input types are text, image, localImage, audio, localAudio, skill and mention. The generated `UserInput` schema is retained in `USER_INPUT_SCHEMA.json`. **moving_video_input is unavailable through this tested CLI route.** No still extraction, ASR or ffmpeg measurement was represented as watching or hearing. No media QA or production PASS was issued.

## Finished-code comparison

The model reimplemented J5709 from its original brief in a detached throwaway HOS worktree at `db6a3b12`, before merged PR #1051. It was forbidden to inspect later commits, other worktrees or the original implementation, and made no production commits or pushes. It completed in **195.341 seconds**, exit 0. Its changes stayed in that scratch worktree.

Independent local rerun: **16/16 tests pass** (six new endpoint tests and ten existing VO-check tests), including the five original anaesthesia chapters from J5705, a native-MP3/stereo-WAV comparison and truncation rejection. `git diff --check` passes. Diff including both new files: six files, **319 additions / 40 deletions**.

The merged implementation at `8307524c` changed five files, **1,261 additions / 8 deletions**. Its fifteen endpoint tests and ten existing VO-check tests were independently rerun: **25/25 pass**. Its recorded claim-to-done time was thirteen minutes, which is not a controlled model runtime comparison.

The new solution is concise, but its tests cover less, it rewrites historical measurement scripts, and it normalizes the mono review threshold to the stereo reference, unlike the merged implementation's explicit native-level warning band. It does not implement/test the assembly micro-fade helper to the same extent. These scope differences prevent interpreting diff size or the unequal test counts as a quality win. The merged fix remains in force.

## Proposal for a later Chief decision

Register the verified model in MODELS and RUNS_ON only. Leave CHAINS, KINDS, default models, AGENTS.md and test_routing.py unchanged in this PR. Once both MacBook inventories return, consider a bounded trial of gpt-6.3-astra for complex assembly/tool work, with gpt-6.1-sol first fallback; retain Sol for routine code until comparable usage evidence exists. Do not replace the Chief/reasoning lanes from this single code task. No audio or video QA lane is proposed.

The PR description carries proposed row/test edits for that future decision, rather than applying them. This report is not approval to switch routing.

Validation: sixteen existing routing tests pass with catalog registration. The inventory helper was exercised successfully against the live Mini CLI. The benchmark and reference tests above passed. All tracked evidence was reviewed to exclude account IDs, credentials, network addresses, payment information, raw Studio exports and media.

## Cross-machine result (added 14 Dec 2026 by claudecode, after J5887 reopen)

| Machine / slot | CLI | `gpt-6.3-astra` listed | Input modalities | Receipt |
|---|---|---|---|---|
| Mac mini | codex-cli 0.177.4 | yes | text, image, audio | `MINI_INVENTORY.json` (this PR) |
| MacBook slot 1 | codex-cli 0.177.4 | yes (catalog default) | text, image, audio | `MACBOOK_SLOT_1.json` (PR #1994, Chief ACCEPT J5867) |
| MacBook slot 2 | codex-cli 0.177.4 | yes (catalog default) | text, image, audio | `MACBOOK_SLOT_2.json` (PR #1994, Chief ACCEPT J5867) |

The exact id is `gpt-6.3-astra` everywhere. The MacBook worker still passes the job model explicitly (default `gpt-6.1-sol`), so the new catalog default changes nothing in routing. Smoke execution was run on the Mini only; the MacBook receipts are listing evidence.

## Reconciling the three evaluation sessions

Codex ran the evaluation three times (draft PR #1979 at CLI 0.160.0, PR #1986 at 23:1xZ 13 Dec, and this PR at 08:3x-08:5xZ 14 Dec). Their figures differ, and all are recorded honestly here rather than picking the best:

- **Smoke**: all runs exit 0 with the exact token. Wall times (single samples) were 3.81/4.33 s, 4.33/9.35 s and 4.669/3.417 s (astra/sol). No speed or plan-burn conclusion is supported; the shared meter is whole-percent only.
- **Blind audio (localAudio)**: across the sessions, rounds reported were PR #1986 1 pass + 1 fail ("crossed" heard as "cross"), an 08:41Z pair both passing, and this PR's 1 pass + 1 fail (silence start 0.6 s off). Any failure fails the brief's strict protocol, and two independent failures in about six rounds is not a borderline result. **audio_input: not proven.**
- **Video**: every session found no video input; `localVideo` is rejected by the protocol (RPC -32600). **moving_video_input: unavailable**, images only.
- **Code rerun of J5709**: three reruns, 270.5 s / 440+70-, 311.5 s / 446+48-, 195.3 s / 319+40- (tests 19, 18, 16 passing), against the merged 1,261+8- with 25 passing. All three are smaller and narrower than the merged fix and differ on the mono threshold policy. Consistent picture: fast and runs cleanly, but no evidence of better quality than the current lane.

PR #1979 (CLI 0.160.0, "model not listed") is superseded by the CLI upgrade (J5831). PR #1986 carries the earlier session's figures, which are summarised above; this PR is the single one to review. Both are closed as superseded, with their branches left in place.

## Final proposal for the Chief (proposal only, nothing switched)

1. Merge this PR: `gpt-6.3-astra` in MODELS and RUNS_ON (codex) only; CHAINS, KINDS, defaults, test_routing.py and AGENTS.md unchanged.
2. Optional bounded trial (Chief's call): a few named complex code/tool `assembly` jobs with `codex / gpt-6.3-astra`, first fallback `codex / gpt-6.1-sol`, then the existing chain. Keep Sol as the routine assembly primary and keep the Chief and reasoning-fallback lanes on their current models until a trial shows a real quality gain.
3. No audio or video QA lane for Codex. Short listen-and-watch checks, VO listening (including HOS 011's 'earlier' at ~1:13) stay with workers that have demonstrated capability.
4. Re-test audio only if a later CLI changes the audio path; video only if the protocol gains a video input type.
