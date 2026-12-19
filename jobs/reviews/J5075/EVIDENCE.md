# J5075: FOH 004 Torpedoes (54sAav3iMQw), 7 days after the J5080 packaging reset

Claude Code covering (worker). Read-only, £0. No saves, packaging change, upload or merge.

## Collection
- Existing FOH Studio tab on CDP 9222 reused (video never played); ytcfg CHANNEL_ID = UCu94mInMFosxu3W0H6jlI6Q asserted on each read.
- Advanced mode, `time_period=1797062400000,1797667200000` (12 Dec 08:00Z to 19 Dec 08:00Z, Pacific midnights). Studio shows "12 – 18 Dec 2026 Custom". 11 Dec (reset day) excluded.
- Read 19 Dec 2026 19:08:53Z (traffic source), 19:09:19Z (by day), 19:10:10Z and 19:10:44Z (YouTube search drill-down). Text dumps in this folder.

## Traffic source (12-18 Dec Pacific)
| Source | Impr | CTR | Views |
|---|---:|---:|---:|
| **Total** | **61** | **1.6%** | **1** |
| Suggested videos | 56 | 1.8% | 1 |
| Browse features | 3 | 0% | — |
| YouTube search | 2 | 0% | — |

AVD 2:14 (10.4%) on the single view. No External or Other rows (null with reasons).

## By day
12 Dec 19, 13 Dec 12, 14 Dec 10, 15 Dec 11 (1 click, 9.1%), 16 Dec 4, 17 Dec 5; no 18 Dec row yet (no impressions, or still processing; Studio can revise recent days).

## Search terms
2 search impressions, 0 search views: the YT_SEARCH drill-down lists no terms. Left out with a missing reason.

## Breakout test 7: FAIL
Pass needs 300+ impressions and 3%+ CTR in the 7 days. Got 61 and 1.6%.
Before (J5080 readback, since publish 30 Nov to 11 Dec, ~11 days): 46 impressions, 2.2% CTR, 1 view.
So the reset roughly doubled the daily impression rate (about 4/day to about 9/day, nearly all Suggested), fading after 15 Dec, but clicks and views did not move. Search, the phrase the reset targeted, showed it twice.

## Import
Not imported: `field-order-studio-import.ts` accepts only the launch `48h`/`7d` windows from detail.json (004: 30 Nov-1 Dec and 30 Nov-6 Dec). A post-reset week has no window key there, so the JSON here is evidence only. If the Chief wants it on the Score tab, the importer needs a new window type (code change, Chief's call).
