# J6269: Field Order History 014 Dambusters (`-wX7mzNM4DY`) 48h Studio Read (19–20 Dec 2026 Pacific)

Gemini covering (specialist worker; Codex is Chief for Field Order History). Strictly read-only on YouTube Studio, £0 spend, no saves, account switching, publishing, packaging changes, or sign-in.

## Collection & Verification
- Reused existing FOH YouTube Studio tab via `scripts/cdp_tabs.py` (`reuse_page`) on CDP port `9222` under `desk-lock studio` (video never played). Verified `ytcfg.get('CHANNEL_ID') == UCu94mInMFosxu3W0H6jlI6Q` before every read.
- Strict dated Pacific periods matching YouTube Analytics daily boundaries (`Pacific midnight = 08:00Z`):
  - **Combined 48h:** `2026-12-19` through `2026-12-20` inclusive (`time_period=1797667200000,1797840000000`; Studio displayed `19 – 20 Dec 2026 Custom`).
  - **Day 1 (straddling swap):** `2026-12-19` PT (`1797667200000,1797753600000`; launched `09:00:13 PT` on single Option A `IT BOUNCED`; swapped `14:57:54 PT` in `J6456` to single Option E1 `60 FEET HIGH`).
  - **Day 2 (first complete post-swap E1 day):** `2026-12-20` PT (`1797753600000,1797840000000`; 100% single Option E1 `60 FEET HIGH`).
- Sanitized allowlisted summary saved in `studio_summary_19-20.json`; no raw browser responses, page chrome, URLs, credentials, or account identity persisted.

## Live Packaging Verification (`2026-12-21T19:32:16Z`; re-verified `2026-12-22T10:13:30Z`)
- **Live title (Studio Details):** `"The Engineer Who Tested a Dam-Busting Bomb With His Children's Marbles"` — confirms **`J6282` person-led hook title launch** (set pre-air on 17 Dec, superseding the initial `J6256` Private upload search title `"Dambusters: How the Bouncing Bomb Worked"` referenced in J6269's original `J6256`-era brief). `05_Analytics/tests/BREAKOUT_TESTS_2026-12.md` Test 2 is accurately classified as a **person-led hook title launch**, not a search-title launch.
- **Visibility:** `Public` (published `2026-12-19T17:00:13Z`, `PT22M29S`).
- **Live thumbnail:** Single custom thumbnail **Option E1 (`60 FEET HIGH`, `IWM FLM 2340`)**, Studio `v=6b270bf1`, `i.ytimg.com` `maxresdefault.jpg` (`HTTP 200`, `184,945` bytes, `etag: "1797721073"`, `sha256: f62eb3e8d246e69c6c64c11fc99a6280fa1db686c70d1ff7490cba054ddcc87d`) — **byte-for-byte identical** to `J6456_THUMBNAIL_SWAP_READBACK.json`.
- **Test & Compare:** None running (`status: "unavailable"`, `variants: []`; Details shows A/B testing setup only, Reach tab has no A/B card).

## Combined 48h Window (`19–20 Dec 2026` PT, Studio Advanced Mode, read `2026-12-21T19:30:49Z`, re-verified identical `2026-12-22T10:12:30Z`)
| Source | Impressions | CTR | Studio Views | Studio Watch Hours | Studio AVD | Studio Avg % |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **89** | **3.4%** | **17** | **1.4** | **10:42** | **47.6%** |
| YouTube search | 46 | 2.2% | 5 (29.4%) | 0.0 (1.2%) | 0:54 | 4.0% |
| Browse features | 31 | 3.2% | 6 (35.3%) | 0.3 (22.4%) | 19:06 | 85.0% |
| Suggested videos | 11 | 9.1% | 4 (23.5%) | 1.0 (71.8%) | 15:26 | 68.7% |
| Channel pages | 1 | 0% | — | — | — | — |
| External | — | — | 1 (5.9%) | 0.0 (0.2%) | 0:11 | 0.8% |
| End screens | — | — | 1 (5.9%) | 0.1 (4.3%) | 3:42 | 16.5% |
| Direct or unknown | — | — | 0 (0.0%) | 0.0 (0.0%) | — | — |
| Other YouTube features | — | — | 0 (0.0%) | 0.0 (0.0%) | — | — |

- `external` and `other`: Studio shows dashes (`—`) for impressions and CTR; stored `null` with missing reasons. Channel pages (`1` impr, `0%` CTR), End screens (`1` view), and Direct or unknown (`0` views) are noted and not mapped to `other`.
- **Since-published context only (not substituted for dated import):** TV watch time share is **`78.9%`** (Computer `19.4%`, Mobile `1.7%`). Content suggesting this video (`23.5%` share) includes FOH's own `Higgins Boat: How 23,000 Plywood Hulls Made D-Day` (`25%`), `What happened To Mid-Engined Aircraft?` (`25%`), plus two unrelated war/history titles (`25%` each). External view attributed to `com.facebook.aura`.

## Per-Day Split (for Breakout Test 2 & `J5436` Readout)
| Pacific Day | Packaging | Impressions | CTR | Studio Views | Watch Hours | Studio AVD | Studio Avg % | Top Sources |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **19 Dec 2026 PT** | Straddles swap (A `IT BOUNCED` 09:00–14:58 PT → E1 `60 FEET HIGH` 14:58–24:00 PT) | **35** | **2.9%** | **5** (29.4%) | **1.0** (71.0%) | **15:14** | **67.8%** | Browse 12 impr / 8.3% (2v, 19:06); Suggested 4 / 0% (2v, 19:04); Search 19 / 0% (0v); End screens 1v (3:42) |
| **20 Dec 2026 PT** | **First complete E1 (`60 FEET HIGH`) day** | **54** | **3.7%** | **12** (70.6%) | **0.4** (29.0%) | **6:10** | **27.5%** | Search 27 impr / 3.7% (5v, 0:54); Browse 19 / 0% (4v); Suggested 7 / 14.3% (2v, 0.4h = 94.8% of day watch time, 11:48 / 52.5%); External 1v; Channel pages 1 / 0% |

## YouTube Search Terms (`19–20 Dec 2026` PT, read `19:30:55Z` & `19:31:21Z`)
- All `5` YouTube search views occurred on `20 Dec 2026` PT (`19 Dec` had `19` search impr, `0%` CTR, `0` views).
- Studio itemizes `2` terms (`4` of `5` search views; `1` view not itemized, no terms inferred):
  - **`"derwent"`**: **`3` views** (`60%`, `91.1%` of search watch time, `0:54` AVD, `4.0%`) — **on-target Dambusters query** (Derwent Dam).
  - **`"tr 1000"`**: **`1` view** (`20%`, `8.9%` of search watch time).
- **Rule 8 vidIQ title-phrase rank (US top 50):** Not queried in this job because `J6269` is strictly `£0` / zero-spend and vidIQ search API consumes credits (same as `J6485` precedent).

## Audience & Retention (`2026-12-21` & re-verified `2026-12-22T10:13:19Z`–`10:15:20Z`)
- **New viewers:** `null` — Advanced mode `19–20 Dec 2026` Date breakdown (`2026-12-22T10:15:20Z`) now includes `20 Dec` (`7` total unique viewers: `3` on `19 Dec` + `4` on `20 Dec`), but `New viewers` remains `—` on Total, `19 Dec`, and `20 Dec`; Audience tab Watch behaviour (`Since published`, `10:13:24Z`) says `Not enough data` (`7` unique viewers).
- **Returning viewers:** `null` — Advanced mode `19–20 Dec 2026` Date breakdown (`2026-12-22T10:15:20Z`) shows `3` on Total and `19 Dec`, but `—` on `20 Dec` (`12` of `17` views, `4` of `7` unique viewers); Audience tab Watch behaviour says `Not enough data`. Stored `null`, not a settled 2-day total.
- **Retention (`0:30` & curve/checkpoints):** Unavailable — Studio Engagement tab (`Since published`, re-verified `2026-12-22T10:13:19Z`) still says `Audience retention isn't ready yet. Processing can take up to two days.` API `detail.json` (`through: 2026-12-20`, `takenAt: 2026-12-22T06:40:38.961Z`) has `retention: []`.
- **API `detail.json` paired 48h window (`2026-12-19`–`2026-12-20` PT, `takenAt: 2026-12-22T06:40:38.961Z`):** `5` views, `61` min (`1.02` h), `914` s (`15:14`) AVD, `67.78%` avg viewed, `0` subs gained; sources `SUBSCRIBER: 2`, `RELATED_VIDEO: 2`, `END_SCREEN: 1`, `NO_LINK_OTHER: 0`; `suggested`: `99XmHBmRoTs` (1), `YTNLpf92bEY` (1). *(Note: API totals match `19 Dec PT` while `20 Dec PT`'s `12` Studio views remain inside normal YouTube Analytics API lag.)*

## Rule 8 Triggers & Breakout Test 2 Assessment (No Packaging Changes Made)
- **Rule 8 (`2.0%` CTR / `25%` avg viewed / `~1,000` impr trigger):** **NO PACKAGING FIX TRIGGERED.** Combined 48h CTR is **`3.4%`** (`2.9%` on 19 Dec straddling day; **`3.7%`** on 20 Dec complete E1 day), above both the `2.0%` Rule 8 bar and `3.0%` Breakout CTR pass mark. Studio AVD is **`10:42` (`47.6%`)** overall (Suggested `15:26` / `68.7%`, Browse `19:06` / `85.0%`), well above `25%`, and impressions (`89`) are far below `1,000`.
- **Breakout Test 2 (48h):** Impressions **`89 < 300` (48h reach FAIL)**; CTR **`3.4% >= 3.0%` (48h CTR PASS)**; 7d views pending (`26 Dec`).
- **Recommendation:** Hold live person-led title (`J6282`) and single thumbnail E1 (`60 FEET HIGH`, `J6456`) unchanged through the `24 Dec` Breakout readout (`J5436`) and 7-day read.

## API Import Status & Rule 12 Follow-up (`2026-12-22`)
- After `2026-12-22T06:40Z` daily `analytics:snapshot` populated `channels/ww2/05_Analytics/detail.json` through `2026-12-20` (confirmed by `J6641`) and `J6640` updated `studio_read.json` `readAt` to `2026-12-22T06:45:52Z`, Gemini ran a fresh read-only Studio verification (`2026-12-22T10:12:30Z`–`10:15:57Z`), confirming identical 48h/per-day traffic-source & search-term figures and live E1 packaging, plus `20 Dec` unique viewers (`4`, Total `7`, New/Returning still suppressed).
- Imported `jobs/reviews/J6269/studio_read_-wX7mzNM4DY_48h_2026-12-22.json` via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/{studio_read.json,board.json,READS.md}`, preserving `J6640` channel totals and all prior film windows.
- Rule 12 learnings review is already queued as **`J6639`** (`open`, *"Field Order History rules review -wX7mzNM4DY 48h"*); ready to run once Chief merges PR #2176.
