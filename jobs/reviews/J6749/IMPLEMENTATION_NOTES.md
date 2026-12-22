# J6749 implementation checkpoint

Inspection only; no implementation or API measurements yet.

- The canonical scorecard is in Orbit `05_Analytics/scorecard/scores.json`, not the WW2 checkout. Its root has `items`, keyed by IDs such as `WW2:024`; preserve unrelated fields and append dated lane checks.
- `scripts/market_track.py` provides `YouTubeDataClient`, `videos_by_ids`, `channels_by_ids`, and `_get`. Its OAuth loader can locate the studio environment file from another checkout. Never print credentials or raw request errors containing URLs with API keys.
- Its QuotaGuard is unsuitable unchanged: capped at 1,500, search disabled by default, state saved explicitly, no interprocess reservation. The new tool needs a persistent, locked daily reservation before requests, including failed requests, shared across worktrees. Keep topic research strictly below 3,000 units/day; do not increase the market tracker's budget.
- Search relevance language is a preference, not proof of English audio. Unknown language and hidden subscriber counts must remain unknown, not become English or small channels. Record coverage and pagination limits; exhausted budget must not produce a passing lane or write incomplete scores.
- Wave and rival searches need different order/window choices; deduplicate video IDs across phrases. Fetch exact durations, dates, views and channel counts through metadata endpoints. Four minutes inclusive is the brief's wave threshold, unlike market_track's strictly-over-four-minute definition.
- Page-one gap is a union of old/small/off-topic flags, not their sum. Preserve ranking and let a person exclude IDs; do not drop off-topic results before calculating gap. API relevance results must not be described as signed-out browser page one.
- WW2 `05_Analytics/search_research/2026-12-22.md` contains aggregate counts but no video IDs. Exact set reconciliation is therefore impossible from that file alone. Differences can arise from API ranking, precise rather than rounded date boundaries, current view counts, language uncertainty and different query coverage. Do not invent matching results.

Remaining: implement CLI and quota guard, fixture tests, bounded official-API comparison, scorecard writes, weekly/lane workflow integration, PR and Chief review. No video played, no YouTube page read, no quota consumed by this checkpoint.
