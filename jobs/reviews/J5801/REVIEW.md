# J5801 — GPT-6.3-Astra evaluation (in progress)

Mini CLI: `codex-cli 0.177.4`. The refreshed CLI catalogue identifies `gpt-6.3-astra`; text/image/audio are advertised modalities. Both MacBook slot checks remain owned by existing J5832; neither is asserted complete here.

## Smoke test

Identical tiny prompt, isolated scratch directory, ephemeral sessions, user config ignored, read-only sandbox. Both return exactly `SMOKE-OK`. GPT-6.3-Astra: 3.81 seconds; GPT-6.1-Sol: 4.33 seconds. One sample with different model system prompts/cache sizes is not a performance conclusion. CLI turn usage reports 13,200 input / 9,472 cached / 8 output tokens versus 18,359 / 10,240 / 8. These are token counts, not plan usage multipliers. A later CLI account/rateLimits/read observation found the plan meter at 88% used. No pre-smoke reading was captured and the benchmark was running concurrently, so relative plan burn is UNKNOWN. No API key, payment or plan change requested.

## Blind media tests

The exec help exposes images only, but the CLI-generated app-server schema accepts `audio` and `localAudio`. Two fresh ephemeral threads received only a generic question plus a localAudio WAV attachment. The model was instructed to use no tools; all server tool requests would be refused. The completed event stream contains two user messages, two reasoning items, two agent messages and zero tool requests. Sealed answers were written before media submission and were outside the media working directory. Local synthetic files and sealed answers remain in scratch; hashes, expected and actual results are in AUDIO_RESULTS.json.

Trial 1 passes exact words and all event times. Trial 2 says “cross” for “crossed”; all event times are exact. Overall strict audio proof FAIL. No audio capability is recorded. No video variant exists in the generated UserInput schema; two synthetic video stimuli were prepared but cannot be submitted through that interface. Moving-video capability remains unverified. Image sequences or ASR would not prove it.

The reusable audio probe is evidence code, not a production tool. Its answer sentences are now public in this receipt, so any later blind test must use fresh answers. The original probe's shell and file tools were not available to the tested model.

## Code comparison

Running detached in `J5801-benchmark`, using the original J5709 brief at pre-merge HOS commit `077571d6` (first parent of merge `b2446fec`). New-model worktree is throwaway, no push and no commit permitted. It must not read the merged solution or later commits. Completed with exit 0 in 270.52 seconds. Independently reran 9 endpoint tests and 10 VO word tests: all 19 PASS. Diff including new files: 440 additions / 70 deletions across 7 files, versus merged baseline 1,261 / 8 across 5. Original J5709 history records 13 minutes claim-to-PR, which is not an equivalent timed run. New code is smaller but adjusts mono threshold policy (1 census warning rather than the merged 4) and edits historical evidence scripts. These differences prevent claiming equivalent behavior or superior quality. No benchmark code is proposed for production. Detailed counts and limitations: CODE_COMPARISON.json.

## Routing

Only MODELS and RUNS_ON gain the verified exact identifier. No chain, CLI default, capability, AGENTS.md rule or test expectation switches. All 16 routing tests pass. Recommendation: keep existing default chains. Allow the verified identifier for explicitly selected, bounded code tasks on the Mini. Consider a future assembly-primary pilot only after MacBook verification and a controlled plan-usage comparison; keep gpt-6.1-sol as first fallback if later adopted. Do not replace Chief/reasoning lanes on the evidence of one code task, and assign no audio/video reviews. Proposed future AGENTS.md/test_routing.py edits belong only in the PR description, not in this patch. J5801 cannot close until J5832 supplies both MacBook slot receipts; this is a dependency, not a Ben approval request.

The Mini reported about 16 GB free. The standing NAS offload was invoked and reported another offload already running; no duplicate was started.
