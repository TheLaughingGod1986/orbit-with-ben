# J7302: WW2:026 captured-Zero research configuration repair (offline)

Worker: claudecode (relay fallback). Parked for Chief reviewed merge. No API calls, quota, score writes, media or live actions.

## Row history
- 22-24 Dec: row phrase `japanese zero`; topicResearch drafted by gemini, reviewed by claude 24 Dec with phrases [japanese zero], gapPhrase japanese zero.
- 25 Dec (c455ef75cc, Chief claude vidIQ score): row phrase changed to `akutan zero`; topicResearch was not updated, so `check_reviewed` refused the row (J6749 close_2026-12-28 REPORT).

## Change (05_Analytics/scorecard/scores.json, WW2:026 topicResearch only)
- phrases: [japanese zero] -> [akutan zero, japanese zero]
- gapPhrase: japanese zero -> akutan zero
- reviewedBy/reviewedAt: claude 2026-12-24 -> claudecode 2026-12-28 (same pattern as J7300's WW2:028 fix)
- Unchanged: row phrase `akutan zero`, pattern (already has `\bakutan\b` and `japanese ... zero`; matches both phrases), exclude [], draftedBy/At, score (incl. score.gap 'japanese zero' 7/10 from 22 Dec), laneChecks, wave, every other row.

## Checks
- validate_config + check_reviewed on the new config: OK; pattern matches both phrases.
- scripts/test_topic_wave.py: 73 passed. test_scorecard/channel_scorecard/film_score: 89 passed.
- bind_demo.py / bind_demo.out: every retained read is refused by bind_evidence, migrate_evidence, and a gapPhrase-relabel attempt ("saved search phrases do not match reviewed configuration; fresh read required"). Old japanese-zero evidence can't be bound as akutan-zero coverage or as its relevance gap.

## What each retained read actually searched
| file | readAt | searched | notes |
|---|---|---|---|
| api_runs/WW2-026.json | 22 Dec (no stamp) | `japanese zero` only | legacy, no raw rows; rivals one 50-result page each (count may be low) |
| api_runs_2026-12-23/WW2-026.json | 2026-12-23T08:10Z | `japanese zero` only | wave bounded; rivals one page; coverageComplete false |
| api_runs_2026-12-23/WW2-026-pages2.json | 2026-12-23T08:12Z | `japanese zero` only: viewCount medium p1-2 (more), viewCount long p1-2 (more), date medium p1-2 (end), date long p1-2 (end), relevance any p1 (gap) | coverageComplete false |

## Reusable components (no invented coverage)
- Wave: none. Only japanese-zero viewCount searches, still truncated (hasMore true); akutan zero never searched.
- Rivals: none as coverage. The japanese-zero 7-day date searches ran to the end on 23 Dec, but they're 5 days old and akutan zero wasn't searched. Context only.
- Gap: none for akutan zero. The japanese-zero relevance page is already recorded as score.gap (phrase japanese zero, 22 Dec) and stays unchanged.
- Any write for WW2:026 needs a fresh akutan-zero read inside J6749's remaining allowance (at most 591 units today, 23:59Z stop) or must be recorded as a limitation.

## Proposed, not done
- None needed for the pattern. The Chief may want to drop `japanese zero` from phrases to save units on a fresh read (two phrases cost about twice as much). I kept it because the brief names it.
