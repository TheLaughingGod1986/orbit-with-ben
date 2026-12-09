# J5231: Field Order History 7d Studio read, aW1cF9DPcY8 (2026-12-09)

Claude Code covering (worker). Read-only, £0. No saves, account switching, sign-in, packaging change or merge.

## Collection
- Browser: the one Studio tab already open on CDP 9222 (reused, no new tab). `ytcfg CHANNEL_ID` = `UCu94mInMFosxu3W0H6jlI6Q` on every page read.
- Window: Advanced mode `1 – 7 Dec 2026 Custom` (`time_period=1796112000000,1796716800000`, Pacific midnights), matching `detail.json` 7d `2026-12-01..2026-12-07`. Lifetime not substituted.
- Read 2026-12-09 06:46:53Z to 06:48:13Z. Screenshots below are cropped under the Studio header (no account identity).

## Traffic source (1-7 Dec)
| Source | Impr | CTR | Views | Watch h | AVD | Avg % |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **86** | **1.2%** | **10** | **0.4** | **3:19** | **22.5%** |
| YouTube search | 43 | 0% | 2 | 0.0 | — | — |
| Browse features | 22 | 0% | 2 | 0.0 | 0:28 | 3.2% |
| Suggested videos | 21 | 4.8% | 1 | 0.2 | 14:46 | 99.9% |
| Direct or unknown | — | — | 1 | 0.1 | 3:08 | 21.3% |
| External | — | — | 4 | 0.1 | 1:13 | 8.3% |

## By day (impr / CTR / views)
1 Dec 15/0%/1 · 2 Dec 15/0%/1 · 3 Dec 2/0%/2 · 4 Dec 9/0%/1 · 5 Dec 10/0%/3 · 6 Dec 24/4.2%/1 · 7 Dec 11/0%/1. Sum 86. The 1-2 Dec rows (30 impr) now include 2 more impressions than the 48h read's 28 (late settling).

## New and returning
Returning viewers total 1 (1 Dec 0, 2 Dec 1, 3 Dec 1, 4-7 Dec "—" processing lag): stored as 1 with a provisional note. New viewers "—" on every row: stored null with a reason.

## Test & Compare
The 3-arm thumbnail test was stopped 8 Dec 17:19Z by J5114 (NOT_ENOUGH_DATA, arm 1 kept); the Reach tab no longer shows an A/B card. Stored `complete`, no shares. Challenger E '4 TONS' went live 8 Dec 17:32Z (J5082), after this window ends, so 1-7 Dec is all launch packaging.

## API (detail.json, untouched)
7d: views 9, 22 min, AVD 228 s, 25.71%, 0 subs; sources EXT_URL 4, YT_SEARCH 2, NO_LINK_OTHER 1, SUBSCRIBER 1, RELATED_VIDEO 1. Studio shows 10 views (one-view lag).

## Not collected
Search terms: Studio's card is Since published only (`st nazaire raid` 50.0%); no dated table was reachable read-only, so `searchTerms` is left out with a missing reason.

## Import
`07_Content-Ops/scripts/field-order-studio-import.ts jobs/reviews/J5231/studio_read_aW1cF9DPcY8_7d_2026-12-09.json`, which merged with earlier windows and rebuilt READS.md and board.json. No flags fired (`flags: []`). Vitest: 351/351 passed. No raw responses, credentials or account identity stored.

## Reading (no change made)
86 impressions is far under the ~1,000 needed to judge CTR. Search gave half the impressions and no clicks. Suggested gave the only impression click (4.8%), and that viewer watched 99.9%. If the Chief wants a lever, the order stays thumbnail first (already swapped to E on 8 Dec; judge it on a clean post-swap window), then title.
