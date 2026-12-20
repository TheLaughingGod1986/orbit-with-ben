# J6485: Field Order History 006 Mosquito (`9YeKm3e2xto`) 7d Studio Read (12–18 Dec 2026 Pacific)

Gemini covering (specialist worker; Codex is Chief for Field Order History). Read-only on YouTube Studio, £0 spend, no saves, account switching, publishing, packaging changes, or sign-in.

## Collection & Verification
- Reused existing FOH YouTube Studio tab via `scripts/cdp_tabs.py` (`reuse_page`) on CDP port `9222` (video never played). Note: `ww2/studio/channel.json` lists `9224`, which currently hosts History of Science (`UCXp7HkBIl1LgaznXuZHJyRg`); port `9222` hosts Field Order History (`UCu94mInMFosxu3W0H6jlI6Q`), asserted via `ytcfg.get('CHANNEL_ID')` before every read.
- Strict dated Pacific period: `2026-12-12` through `2026-12-18` inclusive (`time_period=1797062400000,1797667200000`; Studio displayed `12 – 18 Dec 2026 Custom`), matching the 20 Dec `detail.json` (`through: 2026-12-18`, `takenAt: 2026-12-20T06:40:35.591Z`) `7d` window.
- Fresh reads captured `2026-12-20T06:45:19Z`–`06:46:25Z` (superseding the earlier 19 Dec `J5226` read that lacked audience/Test & Compare fields and waited on the 20 Dec `detail.json` snapshot).

## Sanitization (J6491, Chief FIX on PR #2156)
- The three raw Studio page-text exports (`studio_traffic_source_12-18.txt`, `studio_audience_date_12-18.txt`, `studio_search_terms_12-18.txt`) are removed from this merge: the brief forbids persisting raw browser responses. They remain in the PR branch's earlier commit `b4057833`; history was not rewritten.
- Replaced by `studio_summary_12-18.json`: an allowlisted summary holding only the dated table values (period, channel and video IDs, per-source and per-day metrics, search terms) and each table's collection timestamp. No page chrome, URLs, account names or other page text.

## Source discrepancy (unresolved)
- **API** `detail.json` (12–18 Dec PT): **23 views, 2.75 watch hours**.
- **Studio** Advanced mode (12–18 Dec PT): **45 views, 7.4 watch hours**.
- The two sources disagree over the same dated window. This is **unresolved**: no cause is inferred, the figures are not blended or averaged, and each source's numbers below are reported only under its own label.

## Traffic Source (Studio Advanced Mode, `12–18 Dec 2026` PT, read `06:45:19Z`)
| Source | Impressions | CTR | Studio Views | Studio Watch Hours | Studio AVD | Studio Avg % |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **453** | **1.1%** | **45** | **7.4** | **11:54** | **50.3%** |
| Suggested videos | 332 | 1.2% | 31 (68.9%) | 7.2 (97.5%) | 14:18 | 60.5% |
| YouTube search | 66 | 1.5% | 7 (15.6%) | 0.0 (0.1%) | 0:07 | 0.5% |
| Browse features | 53 | 0% | 2 (4.4%) | 0.0 (0.0%) | — | — |
| Channel pages | 2 | 0% | — | — | — | — |
| Direct or unknown | — | — | 5 (11.1%) | 0.2 (2.4%) | 2:10 | 9.2% |

- `external` and `other`: no rows in the dated table; stored `null` with missing reasons. Channel pages (2 impr, 0% CTR) and Direct or unknown (dashes, 5 views) are noted and not mapped to `other`.
- API `detail.json` (`2026-12-12..2026-12-18`, preserved intact): `23` views (`12` RELATED_VIDEO, `7` YT_SEARCH, `4` NO_LINK_OTHER), `165` min (`2.75` watch hours), `551 s` (`9:11`) AVD, **`38.89%`** avg viewed, `0` subscribers gained; 100-point retention curve (`n = 18` sessions, `0:30` = `66.67%`, `1:00` = `55.56%`, `1:00+` through end `16.67%`).

## YouTube Search Terms (`12–18 Dec 2026` PT, read `06:46:25Z`)
- `7` YouTube search views; Studio itemizes `3` terms (`1` view each): `"carpenters reaction"`, `"cl 415"`, `"the carpenters reaction"`. `4` search views are not itemized; no terms inferred. None is a Mosquito query.
- Rule 8 vidIQ title-phrase rank (US top 50): not queried in this job because `J6485` is strictly £0 / zero-spend and vidIQ search API consumes credits.

## Audience & Test & Compare (`06:45:27Z`–`06:45:56Z`)
- **New viewers:** `null` — Advanced mode `12–18 Dec 2026` Date breakdown shows `—` on Total and all day rows; Audience tab Watch behaviour (Since published) says `Not enough data` (`35` unique viewers).
- **Returning viewers:** `null` — Advanced mode `12–18 Dec 2026` Date breakdown shows Total `0` (`0` on 12, 13, 16, 17 Dec) but `—` on `18 Dec` (`22` views, `48.9%` of window) and `14 Dec` (`1` view); Audience tab Watch behaviour says `Not enough data`. Stored `null`, not a settled zero.
- **Test & Compare:** `status: "unavailable"`, `variants: []` — Studio Details (`06:45:56Z`) shows single thumbnail with no running A/B test (`A/B testing` setup link only; launched single Design A on 12 Dec, swapped post-window on 19 Dec `08:09Z` by `J6348` to single Design C `NO GUNS`), and Reach tab (`06:45:35Z`) has no A/B card.

## Triggers & Recommendations (No Packaging Changes Made Here)
- **Playbook / automated `triggers()`:** `impressions` (`453`) is under the `1,000`-impressions threshold and API `averageViewPercentage` (`38.89%`) exceeds `25%` (with `0:30` retention at `66.67%`, above `60%`), so automated `READS.md` flags are clear.
- **Rule 8 (`2.0%` CTR bar at 48 h / 7 d):** Stranger CTR across the 7-day window was **`1.1%`** on `453` impressions (`1.2%` Suggested on `332` impr, `1.5%` Search on `66`, `0.0%` Browse on `53`), below Rule 8's `2.0%` bar — while strangers who clicked from Suggested stayed for **`14:18` (`60.5%`)** on Studio and `38.89%` overall on API.
- **Reading:** the `453` impressions / `1.1%` CTR is the **pre-change control** for Design A (the whole 12–18 Dec window predates the swap). It is not evidence to change the current thumbnail. Post-window, **`J6348`** already swapped the single thumbnail `A -> C` (`TR 1090` wartime colour `NO GUNS`) + `DESCRIPTION_v04.txt` on `19 Dec 08:09Z` (00:09 PST), leaving the title intact until the `24 Dec` Breakout readout `J5436`.
- **`J6402`** (`21 Dec 17:10Z`) is the scheduled post-change read. Its `19 Dec` Pacific day contains **nine pre-change minutes** (00:00–00:09 PST) and must be labelled as such, not called entirely post-change.
- No packaging change is recommended or authorized by this read. Do not change packaging before `J6402` and `J5436`; `J6486` (7d rules review) waits on J6485 approval.
