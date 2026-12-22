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
