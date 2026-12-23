# J5227 — Stuka seven-day Studio read

Codex covering. Read-only, £0. Reused the existing Studio tab through `cdp_tabs.reuse_page` on the job's prescribed browser. Confirmed Field Order History channel `UCu94mInMFosxu3W0H6jlI6Q` before and after navigation. No video playback or live changes.

Studio Advanced mode displayed **15–21 Dec 2026, Custom** for `YR4Hbvg5-iw`. Navigation endpoints were midnight Pacific (15 Dec 08:00 UTC through 22 Dec 08:00 UTC, exclusive). Only allowlisted metrics and terms are saved; no raw page text, browser responses, credentials or account details.

| Source | Impressions | CTR | Studio views | Studio AVD | Studio average viewed |
|---|---:|---:|---:|---:|---:|
| Total | 1,749 | 1.9% | 445 | 13:26 | 54.5% |
| Suggested videos | 1,177 | 2.6% | 357 | 13:55 | 56.5% |
| Browse features | 425 | 0.2% | 58 | 5:55 | 24.0% |
| YouTube search | 138 | 1.5% | 7 | 0:14 | 1.0% |

Playlists: 8 impressions, 0% CTR; Channel pages: 1 impression, 0% CTR. Direct or unknown: dashes for impressions/CTR, 22 views. Other YouTube features: dashes for impressions/CTR, 1 view. External has no row. Missing values are null with reasons, never inferred zeros; Direct or unknown is not mapped to other.

Search terms: Studio lists **hermann prey — 3 views**, of 7 Search views. Four search views have no itemized term. No additional terms are inferred.

## Interpretation and remaining work

Suggested supplies most impressions and views; its 2.6% CTR and 56.5% average viewed exceed this channel's 2% / 25% bars. Overall CTR is 1.9%; Browse is weak at 0.2%. This window alone does not establish why distribution changed or that Search led to Suggested. The only visible search term is off-topic. Keep the current breakout plan through its 24 Dec readout; no packaging change is authorized or made here. The window exceeds the plan's 100-views-in-seven-days bar on Studio; the matching API window is not available, so final paired-source assessment remains open.

The 22 Dec API snapshot (`takenAt: 2026-12-22T06:40:38.961Z`) ends **20 Dec**, with no Stuka `7d` window. The required importer was actually run against the saved dated JSON and rejected it: `Studio reporting period does not match API detail; nothing written`. No generated analytics files were edited by hand or importer guard bypassed.

Next: after the scheduled snapshot includes 21 Dec and Stuka's exact 15–21 Dec `7d` window, import the dated JSON with `07_Content-Ops/scripts/field-order-studio-import.ts`, verify the Score card, compare the API and Studio metrics without blending discrepancies, and finish this job. Re-read Studio if a newer global Studio read makes this collection stale. J5227 remains an input wait, not done. Rule-12 review follows the complete paired read.

## Completion — 23 December 2026

The API window is now present in the 23 Dec 06:40:38Z snapshot. Because the global Studio collection was newer than the saved read, Codex re-read the same Custom 15–21 Dec Pacific window at 08:03:53Z using the existing Studio tab. The previous section records the earlier collection and its then-valid import hold; this completion supersedes that hold. No playback, live edit or credit spend.

| Source | Impressions | CTR | Studio views | Studio AVD | Studio average viewed |
|---|---:|---:|---:|---:|---:|
| Total | 1,744 | 2.0% | 445 | 13:26 | 54.5% |
| Suggested videos | 1,175 | 2.6% | 362 | 13:51 | 56.2% |
| Browse features | 422 | 0.2% | 58 | 5:55 | 24.0% |
| YouTube search | 138 | 1.5% | 7 | 0:14 | 1.0% |

Other YouTube features: 1 view, dashes for impressions/CTR. External: no row. Both remain null with missing reasons. Direct or unknown: 17 views, dashes for impressions/CTR, not mapped to Other. Playlists: 8 impressions at 0%; Channel pages: 1 at 0%. The visible term remains **hermann prey — 3 views**, of 7 Search views; four views have no itemized term.

The matching API 7d window has **328 views, 3,664 minutes (61.07 hours), 787 s AVD and 53.18% average viewed**. API source views: Suggested 259, Browse/SUBSCRIBER 50, Search 7, Direct/unknown 11, Other YouTube page 1. Studio and API totals differ (445 vs 328 views); these are separate dated source readings, never blended or treated as the same measurement. The discrepancy is unresolved. No exact 0:30 retention is inferred from nearby curve samples.

Imported the refreshed dated JSON with the required `field-order-studio-import.ts`; its date/channel guards passed and rebuilt `studio_read.json`, `board.json` and `READS.md`. The Score card's real `scorecard.reach` function returns **1,597 Suggested + Browse impressions**, `picked: yes`, and the seven-day search term. Its search chip deliberately retains the existing first-48h Search reading (105 impressions, 0%); the seven-day Search reading (138, 1.5%) is retained in the dated window.

Validation: all **18 existing field-order tests passed**; exact-window board assertions and Score card mapping passed; diff checked for unrelated changes and private data. Only the sanitized channel metrics and this evidence are saved, never raw Studio exports.

Suggested dominates distribution and exceeds the channel's 2% CTR / 25% average-viewed bars; Browse remains weak. The 445 Studio views exceed the breakout test's 100-view seven-day bar, as do the separate API 328 views. This does not prove that Search caused Suggested distribution. The generated report's generic under-3% thumbnail flag is advice, not authority to overwrite the current test: Rule 8's channel threshold is 2%, and J6553 started a three-arm test on 22 Dec, after this window. Preserve that test and leave the complete breakout/rules decision to the 24 Dec readout and the queued Rule-12 review. No title, thumbnail, scheduling or privacy changes are part of this job.
