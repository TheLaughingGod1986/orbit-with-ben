# J7216: Field Order History 014 Dambusters (`-wX7mzNM4DY`) 7d Studio Read (19–25 Dec 2026 Pacific)

Gemini covering (specialist worker; Codex is Chief for Field Order History). Strictly read-only on YouTube Studio, £0 spend, no saves, account switching, publishing, packaging changes, or sign-in.

## Collection & Verification
- Reused existing FOH YouTube Studio tab via `scripts/cdp_tabs.py` (`reuse_page`) on CDP port `9222` (video never played). Verified `ytcfg.get('CHANNEL_ID') == UCu94mInMFosxu3W0H6jlI6Q` before every read. *(Note: port `9224` currently holds HOS `UCXp7HkBIl1LgaznXuZHJyRg`; verifying `CHANNEL_ID` first prevented any cross-channel read and used the active FOH Studio session on `9222`, matching `J6269` and `J7062`.)*
- Strict dated Pacific period matching YouTube Analytics daily boundaries (`Pacific midnight = 08:00Z`):
  - **7d window:** `2026-12-19` through `2026-12-25` inclusive (`time_period=1797667200000,1798272000000`; Studio displayed `19 – 25 Dec 2026 Custom`). Zero processing-lag clocks or banners; all 7 Pacific calendar days populated.
- Sanitized allowlisted JSON written to `jobs/reviews/J7216/studio_read_-wX7mzNM4DY_7d_2026-12-27.json` and imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/{studio_read.json,board.json,READS.md}`, preserving all earlier windows and channel totals. No raw browser responses, credentials, or account identity persisted.

## Live Packaging & Test & Compare Verification (`2026-12-27T06:46:29Z`–`06:46:40Z`)
- **Live title (Studio Details):** `"The Engineer Who Tested a Dam-Busting Bomb With His Children's Marbles"` (Breakout Test 2 person-led hook title set in `J6282`).
- **Visibility:** `Public` (published `2026-12-19T17:00:13Z`, `22:29`).
- **Live thumbnail:** Single custom thumbnail **Option E1 (`60 FEET HIGH`, `IWM FLM 2340`, `v=6b270bf1`)** set in `J6456` on `19 Dec 22:57:54Z`.
- **Test & Compare:** None running (`status: "unavailable"`, `variants: []`; Details shows `View all A/B Tests` only with no active test, Reach tab has no A/B card or watch-time shares).

## 7d Traffic-Source Breakdown (`19–25 Dec 2026` PT, Studio Advanced Mode, read `2026-12-27T06:45:57Z`)
| Source | Impressions | CTR | Studio Views | Studio Engaged Views | Studio Watch Hours | Studio AVD | Studio Avg % |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **242** | **2.1%** | **30** | **16** | **2.5** | **8:33** | **38.0%** |
| Suggested videos | 107 | 2.8% | 14 (46.7%) | 12 (75.0%) | 2.1 (83.8%) | 9:24 | 41.9% |
| YouTube search | 91 | 1.1% | 6 (20.0%) | 1 (6.3%) | 0.0 (0.7%) | 0:54 | 4.0% |
| Browse features | 43 | 2.3% | 8 (26.7%) | 1 (6.3%) | 0.3 (13.0%) | 19:06 | 85.0% |
| Channel pages | 1 | 0% | — | — | — | — | — |
| External | — | — | 1 (3.3%) | 1 (6.3%) | 0.0 (0.1%) | 0:11 | 0.8% |
| End screens | — | — | 1 (3.3%) | 1 (6.3%) | 0.1 (2.5%) | 3:42 | 16.5% |
| Direct or unknown | — | — | 0 (0.0%) | 0 (0.0%) | 0.0 (0.0%) | — | — |

- **J7219 denominator verification (Codex, 27 Dec 2026 07:10–07:11Z):** Fresh read of the same video and exact `19–25 Dec 2026` Custom window, reusing the Studio tab on port 9222 and verifying channel ID `UCu94mInMFosxu3W0H6jlI6Q`. Added the separately selectable **Engaged views** column above. All original displayed source values were confirmed; no numerical transcription correction was required. Sanitized table screenshot and interpretation: [J7219 verification](../J7219/VERIFICATION.md).
- **Denominator limitation:** Views and Engaged views are distinct displayed metrics. Studio defines engaged views as viewers staying beyond the initial seconds, excluding co-views. Its Average view duration tooltip describes an estimated average per view for the selected filters, without explicitly identifying which view count it divides by. The precise AVD denominator is therefore **unavailable from this read**; do not infer it, or recompute displayed AVD/watch hours, from rounded values. Browse has 8 views / 1 engaged view / 19:06 AVD / 0.3h; Search has 6 views / 1 engaged view / 0:54 / 0.0h.
- **Import unchanged:** The allowlisted importer stores impressions, CTR, audience, test status and search terms, not source AVD, watch hours or engaged counts. Those stored fields match the fresh table. No schema expansion, import rewrite, prior-window changes or API changes are needed.

- **Stranger subtotal (Suggested + Search + Browse):** `241` impressions (`242` total incl. `1` Channel pages), `2.1%` CTR (`5` engaged views from impressions per Reach tab).
- `external` and `other`: Studio shows dashes (`—`) for External impressions/CTR and no `Other YouTube features` row; stored `null` with missing reasons. Channel pages (`1` impr, `0%` CTR), End screens (`1` view), and Direct or unknown (`0` views) are noted and not mapped to `other`.
- **Since-published context only (not substituted for dated import; read `06:46:29Z`–`06:46:37Z`):** `273` impressions, `2.2%` CTR, `34` views, `2.9` watch hours, `8:02` overall AVD (`8:33` / `38%` on Key moments retention graph), `15` unique viewers, `0` subscribers, `0` likes, `1` comment; Device watch time TV `61.5%`, Computer `23.7%`, Tablet `13.0%`, Mobile `1.8%`; Top suggesting videos include `Rare Footage of 1960s Paratrooper Jump Training (1966)` (`14.3%`), `Operation Chastise: Why Britain Made Bouncing Bombs to Break Germany's Dams` (`14.3%`), `Operation Chastise - The Dam Busters Air Raid 16th May 1943.` (`7.1%`), `Kerch Bridge Hit Again` (`7.1%`), and FOH's own `Higgins Boat` (`7.1%`).

## Daily Breakdown (`19–25 Dec 2026` PT, Studio Advanced Mode, read `2026-12-27T06:47:18Z`)
| Pacific Day | Impressions | CTR | Studio Views | Watch Hours | Returning Viewers |
|---|---:|---:|---:|---:|---:|
| **Total (19–25 Dec PT)** | **242** | **2.1%** | **30** | **2.5** | **5** |
| 19 Dec 2026 *(straddles A→E1 swap at 14:58 PT)* | 35 | 2.9% | 5 (16.7%) | 1.0 (40.3%) | 3 |
| 20 Dec 2026 *(first complete E1 day)* | 57 | 3.5% | 12 (40.0%) | 0.4 (16.5%) | 2 |
| 21 Dec 2026 | 9 | 0% | — | — | — |
| 22 Dec 2026 | 27 | 0% | 2 (6.7%) | 0.0 (0.2%) | — |
| 23 Dec 2026 | 64 | 0% | 6 (20.0%) | 0.9 (36.5%) | 0 |
| 24 Dec 2026 | 31 | 3.2% | 4 (13.3%) | 0.1 (3.1%) | 0 |
| 25 Dec 2026 | 19 | 5.3% | 1 (3.3%) | 0.1 (3.4%) | — |

- Sum of daily impressions `35 + 57 + 9 + 27 + 64 + 31 + 19 = 242`; sum of daily views `5 + 12 + 0 + 2 + 6 + 4 + 1 = 30`.
- Last three complete Studio days (`23–25 Dec PT`): `64 + 31 + 19 = 114` impressions (`38.0/day`).

## YouTube Search Terms (`19–25 Dec 2026` PT, read `2026-12-27T06:47:54Z`)
- Studio Advanced Mode drill-down (`TRAFFIC_SOURCE_TYPE=YT_SEARCH`, `6` views, `0:54` AVD, `4.0%`) itemizes `2` terms (`2` of `6` search views; `4` search views unitemized, no terms inferred):
  - **`"tr 1000"`**: `1` view (`16.7%`, `8.9%` of search watch time)
  - **`"tr-1000"`**: `1` view (`16.7%`, `0.0%` of search watch time)
- **Rule 8 vidIQ title-phrase rank (US top 50):** Not queried in this read-only £0 job (vidIQ search API consumes credits, matching `J6269`/`J6485` precedent).

## Audience & Paired API Data
- **New viewers:** `null` — Studio Advanced Mode `19–25 Dec 2026` PT Date breakdown (`06:47:14Z`) shows `—` on Total and all day rows; Audience tab Watch behaviour (`Since published`) says `Not enough data` (`15` unique viewers).
- **Returning viewers:** `5` — Studio Advanced Mode `19–25 Dec 2026` PT Date breakdown (`06:47:46Z`) shows `Total 5` (`19 Dec: 3`, `20 Dec: 2`, `23 Dec: 0`, `24 Dec: 0`, zero lag clocks) with `—` on low-view days `22 Dec` (`2` views) and `25 Dec` (`1` view); Audience tab Watch behaviour says `Not enough data`.
- **Paired API `detail.json` (`through: 2026-12-25`, `takenAt: 2026-12-27T06:40:34.883Z`, kept untouched):** `29` views, `146` min (`2.43` h), `526 s` (`8:46`) AVD, `39.06%` avg viewed, `0` subscribers gained; sources `RELATED_VIDEO: 13`, `SUBSCRIBER: 8`, `YT_SEARCH: 6`, `EXT_URL: 1`, `END_SCREEN: 1`, `NO_LINK_OTHER: 0`; 100-point retention curve populated (`75.0%` at elapsed fraction `0.02` (approximately 27 seconds in 22:29; not an exact 0:30 measurement), `33.3%` end).

## Triggers & Recommendations (No Packaging Changes Made)
- **Automated triggers (`field-order.ts` / Playbook §6):** None fired (`242 <= 1,000` impressions; `39.06% >= 25%` API avg viewed).
- **Rule 8 check:** Overall/stranger CTR is **`2.1%`** (`>= 2.0%` floor; Suggested `2.8%`, Browse `2.3%`, Search `1.1%`) on `242` impressions (`241` stranger) with `39.06%` API / `38.0%` Studio avg viewed (`>= 25%`) and `75.0%` API retention sample at elapsed fraction `0.02` (approximately 27 seconds; exact 0:30 threshold comparison unavailable).
- **Rule 57 / Rule 2 check:** Average impressions across the last three complete Studio days (`23–25 Dec PT`) is **`38.0/day`** — far below Rule 57's `300+/day` bar for any title Test & Compare — and `30` Studio / `29` API views is below Rule 2's `100+` 7d views bar for thumbnail Test & Compare.
- **Breakout Test 2 (7d):** `30` Studio / `29` API views `< 100` (**7d views FAIL**; 48h reach FAIL `89 < 300`, 48h CTR PASS `3.4% >= 3.0%`; per Ben 22 Dec, Test 2 is not a fair test of people-led films because the marbles beat starts after 3:36).
- **Recommendation (zero changes made here):** Keep live single thumbnail E1 (`60 FEET HIGH`) and current packaging untouched today; let Chief's already-ruled **`J6702`** direct single title swap (`"The Bomb Built to Bounce on Water and Break a Dam"`, `49` chars) execute on **3 January 2027** under its guardrails. For upcoming scripts, keep the title promise inside `0:00–0:30` and cut post-hook background detours (`J7131` autopsy). Rule 12 7d rules review is already queued as **`J7217`**.
