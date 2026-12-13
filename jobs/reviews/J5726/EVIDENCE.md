# J5726: Field Order History 7d Studio read, FY9D-R2ORPo (2026-12-13)

Gemini covering (worker). Read-only, £0. No saves, account switching, sign-in, packaging change, or merge.

## Collection
- Browser: existing YouTube Studio tab on CDP 9222 (`reuse_page`, no new tab opened). `ytcfg CHANNEL_ID` = `UCu94mInMFosxu3W0H6jlI6Q` verified on every page read.
- Video: `FY9D-R2ORPo` — *Higgins Boat: How 23,000 Plywood Hulls Made D-Day* (film `WW2:015`, published `2026-12-05T17:00:06Z`).
- Window: Advanced mode `5 – 11 Dec 2026 Custom` (`time_period=1796457600000,1797062400000`, Pacific midnights), matching `detail.json` 7d `2026-12-05..2026-12-11` (`through: 2026-12-11`). Lifetime not substituted.
- Read `2026-12-13T06:44:45Z` to `2026-12-13T06:47:21Z`. Screenshots are cropped below the Studio Advanced mode top bar (no account identity).

## Traffic source (5–11 Dec 2026 Pacific)
| Source | Impr | CTR | Views | Watch h | AVD | Avg % |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **117** | **0%** | **6** | **0.0** | — | — |
| YouTube search | 81 | 0% | 6 (100%) | 0.0 | — | — |
| Suggested videos | 35 | 0% | — | — | — | — |
| Browse features | 1 | 0% | — | — | — | — |
| Direct or unknown | — | — | 0 (0%) | 0.0 | — | — |

No External or Other rows appeared in the 5–11 Dec Traffic source table. `reachBySource` records `search`, `suggested`, and `browse`; Chief correction records absent External and Other fields as null with explicit missing reasons.

## By day (impr / CTR / views)
- 5 Dec: 31 / 0% / 3
- 6 Dec: 23 / 0% / —
- 7 Dec: 15 / 0% / 2
- 8 Dec: 9 / 0% / 1
- 9 Dec: 5 / 0% / —
- 10 Dec: 22 / 0% / —
- 11 Dec: 12 / 0% / —
- **Sum:** 117 impressions (zero processing-lag band on impressions across all 7 days). Note: 5–6 Dec settled at 54 impressions (+2 vs the 48h read's 52).

## YouTube search terms (5–11 Dec 2026 Pacific)
Advanced mode `Traffic source > YouTube search` (`TRAFFIC_SOURCE_DETAIL`, sorted by Views, `5–11 Dec 2026 Custom`):
- Total YouTube search views: **6**
- `amphibious boat`: **1** view (16.7%)
- `trap lore ross`: **1** view (16.7%)
- Remaining 4 search views are not itemized by YouTube privacy thresholds. (The Since-published Reach card also lists the same two terms at 16.7% each.)

## New and returning viewers
- Audience tab (`Since published`): `Unique viewers: 0`, `Audience by watch behaviour: Not enough data`.
- Advanced mode (`5–11 Dec 2026 Custom`, `Returning viewers by: Date`): Total Returning viewers **0** (provisional lag clock; chart line at 0 on 5–10 Dec, processing-lag band on 10–11 Dec, and `—` on the 5, 7, and 8 Dec day rows). Worker initially stored `returningViewers: 0`; Chief correction on 13 Dec stores null because all dated day rows are suppressed and the total remains provisional. The screenshot is preserved unchanged.
- `newViewers` stored `null` with missing reason.

## Retention and Test & Compare
- Engagement tab (`Key moments for audience retention`): *"Audience retention isn't ready yet. Processing can take up to two days."* Overview shows `Audience retention: Not enough data`. API `detail.json` retention array is empty (`0` points) at 6 views / 0 min watched.
- Details page (`/edit`) & Reach tab: single `ONE RAMP` launch thumbnail intact; `A/B testing` / `View all A/B Tests` shows setup only with no active Test & Compare and no Reach A/B card or watch-time shares. Stored `testCompare: { status: "unavailable", variants: [] }`.

## API (`detail.json`, untouched)
- 7d (`2026-12-05..2026-12-11`, `through: 2026-12-11`): 6 views, 0 min watched, AVD 0 s, Avg % 0%, 0 subscribers gained; sources `YT_SEARCH`: 6, `NO_LINK_OTHER`: 0.
- Note for context only (not imported into the 7d window): Studio Since-published Overview on 13 Dec shows 10 views / 0.4 watch hours / 7:44 AVD (34%), reflecting 4 post-window views on 12–13 Dec (3 Suggested, 1 Search in last 48 h).

## Import & verification
- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts jobs/reviews/J5726/studio_read_FY9D-R2ORPo_7d_2026-12-13.json`, merging with all prior windows and rebuilding `channels/ww2/05_Analytics/READS.md` and `channels/ww2/05_Analytics/board.json`.
- Vitest: **352/352 passed** across 27 test files (including `field-order.test.ts` 17/17 and `field-order-paths.test.ts` 5/5).
- No raw browser responses, credentials, or account identity stored.

## Reading & triggers (no packaging change made)
- **Triggers:** `field-order.ts` triggers `"Tighten the next script's first two minutes."` because API 7d `averageViewPercentage` is `0` (<25%, on 6 views / 0 min watched with retention unavailable). Rule 8 requires assessment at 48 hours OR about 1,000 impressions; 117 impressions does not waive the time trigger. The assessment is due; sparse, off-target traffic supports a dated data wait, not a causal packaging conclusion.
- **Recommendation for Chief / J5727 rules review:** Chief ruling: keep the live packaging for now under Rule 8's too-little-data provision; collect completed Pacific days 12-13 Dec after the 15 Dec daily snapshot. Do not pool Since-published AVD into the 7d window or infer an opening defect from API zeroes with no retention curve. The rules review J5727 evaluates predictions on the exact seven-day window; any live change needs its own scoped job.
