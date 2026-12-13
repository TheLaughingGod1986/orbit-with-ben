# J5801 — GPT 6.3 availability check

Codex covering, acting Chief, 13 December 2026.

## Outcome

HOLD: the Mini’s installed Codex CLI 0.160.0 does not offer any GPT 6.3 model. No model has been added to routing and no routing chain has changed.

## Evidence

Queried the installed CLI through its generated app-server protocol: initialize, then `model/list` with `includeHidden=true` and `limit=100`. The result returned ten models and `nextCursor=null`; none contained `6.3`. The CLI refreshed its model cache at 2026-12-13T16:30:05.249408Z, confirming this was not merely a pre-session cache inspection. Sanitized offered model identifiers are in MODEL_AVAILABILITY.json. The reproducible read-only probe is probe_models.py; it prints no account identity, credential, balance or usage amount.

`account/rateLimits/read` succeeds, so the CLI has a usage-report endpoint available for the eventual matched smoke tests. No before/after usage comparison was performed because the target model was unavailable. Token counts alone would not establish plan usage cost.

Official OpenAI documentation fetched this session identifies `gpt-6.3-astra`: https://developers.openai.com/api/docs/models/gpt-6.3-astra . This is documentation evidence only, not evidence that this account’s installed CLI offers that id. The brief explicitly requires the offered CLI id; no undocumented or unlisted id was invoked.

## Work remaining

1. Recheck the Mini’s offered models and inspect both MacBook slots’ own CLI versions and model lists. Neither MacBook slot was reached in this session; no successful remote connection is claimed.
2. Once GPT 6.3 is actually offered, run the same tiny prompt on it and gpt-6.1-sol at matched settings. Read the CLI usage reports before and after; state any measurement-resolution limit and interference from concurrent sessions.
3. Re-run the J5709 endpoint brief in an isolated throwaway HOS worktree, compare tests, diff size and elapsed time against merged PR #1051.
4. Only after successful evidence, propose the verified id in MODELS/RUNS_ON and open the requested routing proposal. Chain and AGENTS.md changes remain proposals for Chief review.

## Hold

Observable release condition: the Mini CLI’s own model list offers GPT 6.3, allowing its exact id to be recorded without guessing. Recheck at 2026-12-13T22:30:00Z. This is an input-availability hold, not a request for Ben’s approval, sign-in, payment or upgrade. No TTS, media generation, live service or paid API call was made. No audio or moving-video perception is claimed.

## Session prerequisites

Pulled OWB, HOS and FOH. FOH has no AGENTS.md in this checkout; read studio/RULES.md. Read the shared board and studio thread, and the HOS inbox. Channel balance selected HOS; old desk instructions were already tied to queue work or shipped films, so claimed the next eligible queue job, J5801. Chief status confirmed Codex elected. The disk had approximately 19 GB free; authorized nas_offload.py --apply reported another offload already running, so no duplicate offload was started.

Thread read to #7675817443.
