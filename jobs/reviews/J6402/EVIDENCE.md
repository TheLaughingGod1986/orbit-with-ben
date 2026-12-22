# Historical context only: 19–20 December Pacific

This window straddles the change and cannot establish the Rule 8 48-hour result. All decision language below is superseded by CLEAN_READ.md and the 20–21 December read. The next fix is already assigned to J6555; title held until J5436.

# J6402: Field Order History 006 Mosquito (`9YeKm3e2xto`) Post-Change 48 h Studio Read (19–20 Dec 2026 Pacific, Rule 8 Restart)

Gemini covering (specialist worker; Codex is Chief for Field Order History). Read-only on YouTube Studio, £0 spend, no listing edits, no Test & Compare started, video never played.

## Collection & Verification
- Reused the existing FOH YouTube Studio tab on CDP port `9222` under `~/_desk/locks/studio-9222.lock`, asserting `ytcfg.get('CHANNEL_ID') == 'UCu94mInMFosxu3W0H6jlI6Q'` before every read.
- Dated Pacific period: `2026-12-19` through `2026-12-20` inclusive (`time_period=1797667200000,1797840000000`; Studio displayed `19 – 20 Dec 2026 Custom`).
- **Pre-change overlap caveat (explicitly labelled per J6485/J6491):** `J6348` completed description `v04` at `2026-12-19T08:09:34Z` and thumbnail `A -> C` (`NO GUNS`, IWM TR 1090 colour) at `2026-12-19T08:09:37Z` (ww2 PR #515, `11_Upload-Package/J6348_DESC_THUMB_READBACK.json`). Because `2026-12-19` Pacific starts at `08:00:00Z`, `19 Dec` contains **9 minutes 37 seconds pre-change** (`00:00:00–00:09:37 PST`); `20 Dec` is **100% post-change**. Both individual day rows are shown below.
- **Sanitization (J6491):** Raw Studio page-text dumps are kept off-repo (`~/_desk/J6402/`) and never committed. Only the allowlisted dated-metrics summary (`studio_summary_19-20.json`) and structured read (`studio_read_9YeKm3e2xto_post_change_48h_2026-12-21.json`) are committed here.
- **Importer note (`field-order-studio-import.ts`):** Not run against `channels/ww2/05_Analytics/studio_read.json` because `studioSchema` only accepts `48h` and `7d` windows matching `detail.json` (which locks `9YeKm3e2xto` `48h` to `12–13 Dec` and `7d` to `12–18 Dec` pre-change). Recorded in `jobs/reviews/J6402/` matching the `J5235` post-swap precedent, with the companion `ww2/studio/LEARNINGS.md` row 26 PR.

## Traffic Source (Studio Advanced Mode, `19–20 Dec 2026` PT, read `2026-12-21T19:57:22Z`)
| Source | Impressions | CTR | Studio Views | Studio Watch Hours | Studio AVD | Studio Avg % |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **212** | **0.5%** | **108** | **33.1** | **18:38** | **78.8%** |
| Suggested videos | 177 | 0.6% | 102 (94.4%) | 31.8 (96.2%) | 18:49 | 79.6% |
| Browse features | 19 | 0% | 1 (0.9%) | 0.0 (0.0%) | 0:07 | 0.5% |
| YouTube search | 15 | 0% | 1 (0.9%) | 0.0 (0.0%) | — | — |
| Channel pages | 1 | 0% | — | — | — | — |
| Direct or unknown | — | — | 1 (0.9%) | 0.4 (1.2%) | 23:38 | 100% |
| Other YouTube features | — | — | 3 (2.8%) | 0.9 (2.6%) | 17:10 | 72.6% |

- **Normal stranger cohort (`Suggested + Browse + Search`, excluding `1` Channel pages impr):** **`211` impressions**, `~1` impression-click (**`0.47%` ≈ `0.5%` CTR**), **`104` views**.
- `external`: no row in the dated table (`null`, unavailable, not zero).
- `other`: `Other YouTube features` shows dashes for impressions/CTR and `3` views (`0.9` h, `17:10`, `72.6%`); stored `null`, not zero. `Channel pages` (`1` impr, `0%` CTR) and `Direct or unknown` (`—` impr, `1` view) are reported separately and not mapped to `other`.

## By Day & Audience (`19–20 Dec 2026` PT, read `2026-12-21T19:57:45Z`)
| Date (PT) | Pre-change overlap | Impressions | CTR | Views | Watch Hours | AVD | Avg % | Returning viewers | New viewers |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | `9m37s` on 19 Dec | **212** | **0.5%** | **108** | **33.1** | **18:38** | **78.8%** | `19` (provisional) | `—` |
| `2026-12-19` | `9m37s` (`00:00–00:09:37 PST`) | 94 | 0% | 34 (31.5%) | 11.3 (34.2%) | 19:45 | 83.6% | 19 | — |
| `2026-12-20` | `0s` (100% post-change) | 118 | 0.9% | 74 (68.5%) | 21.8 (65.8%) | 18:07 | 76.6% | — | — |

- `newViewers`: `null` (`—` on Total and both day rows).
- `returningViewers`: `null` (19 Dec shows `19`, but 20 Dec holds `68.5%` of window views and still shows `—` due to processing lag; stored `null`, not settled).
- **API context (separate source, not blended):** `channels/ww2/05_Analytics/detail.json` (`takenAt: 2026-12-21T06:40:38Z`, `through: 2026-12-19`) only covers `48h` (`12–13 Dec`) and `7d` (`12–18 Dec`; note its `7d` total now matches Studio at `45` views / `445` min / `50.34%` avg viewed). Daily UTC `06:40Z` Data API lifetime snapshots (`19 -> 20 -> 21 Dec`) rose `39 -> 65 -> 118` views (and Studio Details at `19:58Z` on 21 Dec shows `163` lifetime views; Reach `172`).

## YouTube Search Terms (`19–20 Dec 2026` PT, read `2026-12-21T20:00:14Z`)
- `15` Search impressions, `0%` CTR, `1` Search view (`0.0` h watch time), **`0` itemized search terms** displayed below Total (`searchTerms: []`). Not proof that no query occurred; no terms inferred.
- Separate `Since published` context (`reach_tab`, `19:59:12Z`, strictly separate from 19–20 Dec): lifetime Search (`4.7%` of `172` views ≈ `8` views) still shows only the three pre-change terms (`carpenters reaction`, `cl 415`, `the carpenters reaction`, `12.5%` each = 1 view each from `12–18 Dec`).

## Suggested Videos Drill-Down (`19–20 Dec 2026` PT, read `20:00:59Z` & `20:01:44Z`)
- **Total Suggested:** `177` impressions, `0.6%` CTR (`1` impression-click), `102` views, `31.8` watch hours, `18:49` AVD (`79.6%`). `98` views are itemized across 22 rows; `4` views are unitemized.
- **Own-channel FOH referring videos (kept inside the 211-impr normal stranger cohort because own-channel referrals do not prove owner/self-views, per J6131):**
  - `The Dive Bomber Built to Pull Out Even If Its Pilot Blacked Out` (FOH 007 Stuka, `YR4Hbvg5-iw`): **`28` impr, `3.6%` CTR (`1` impression-click), `65` views (`63.7%`), `19.9` h (`62.4%`), `18:38` AVD (`78.8%`)**.
  - `Higgins Boat: How 23,000 Plywood Hulls Made D-Day` (FOH 015, `FY9D-R2ORPo`): `0` impr, `—` CTR, `1` view, `0.4` h, `23:38` (`100%`).
- **Supplementary non-FOH-source diagnostic (never a substitute for the 211-impr stranger cohort):**
  - Excluding `28` Stuka impressions (`1` click), the remaining **`183` non-FOH stranger impressions** (`149` non-FOH Suggested + `19` Browse + `15` Search) logged **`0` thumbnail-impression clicks (`0.0%` CTR)** — yet generated `32` itemized non-FOH Suggested views (plus up to `4` unitemized), `1` Browse view, and `1` Search view.
- **Unlogged-impression / `0%`-CTR views:** Approximately `101` of `102` Suggested views (`64` on Stuka, `1` on Higgins Boat, `32` itemized non-FOH, `4` unitemized) arrived without a logged thumbnail-impression click (`0%` CTR or `0` impressions on their rows, many at `23:38` / `100%` AVD). Delivery mechanism is **unknown** (not claimed as autoplay or TV).
- **Placement relevance:** All top Suggested placements are now on-target WW2 aviation/history videos (`James May savagely ranks WWII planes` `29` impr / `2` views, `RAF Museum | James Holland & Al Murray` `10` impr, `Galland` `8` impr, `Beaufighter or Mosquito?` `7` impr / `2` views, `The Wooden Bomber With No Guns` `6` impr / `4` views, `Every Nazi "Wonder Weapon" Was Awful.` `2` impr / `5` views, etc.).

## Listing & Test & Compare Verification (`19:58:55Z` & `19:59:12Z`)
- Title: `De Havilland Mosquito: Why It Was Made of Wood` (unchanged; matches `J6348`).
- Description line 1: `The De Havilland Mosquito was an RAF bomber built from Canadian birch plywood and Ecuadorian balsa wood, in British furniture workshops.` (matches `DESCRIPTION_v04.txt`; no hand edits).
- Test & Compare: **`unavailable`** (`A/B testing` setup link only on Details; no A/B card on Reach; single Thumbnail C `NO GUNS` intact).

## Rule 8 Call — Parked for Chief (No Listing Changes Made Here)
- **Trigger:** At 48 h post-change (`19–20 Dec` Pacific, `211` stranger impressions — above the `100`-impression floor, below `1,000`), **strangers' CTR is `0.5%`** (`0.47%` normal stranger cohort; `0.0%` on `183` non-FOH impressions; `0%` on 19 Dec and `0.9%` on 20 Dec), which is **below Rule 8's `2.0%` bar**.
- **Complicating signals for Chief:**
  1. Watch demand surged to **`108` views / `33.1` watch hours / `18:38` AVD (`78.8%`)**, driven by on-target WW2 aviation Suggested placements and cross-channel watch flow from FOH 007 Stuka (`65` views), mostly via unlogged-impression arrivals (`mechanism: unknown`).
  2. `J6348/CHIEF_RULING.md` and `studio/RULES.md` ("Plan in force") hold Mosquito's **title unchanged until the 24 Dec Breakout readout (`J5436`)**.
  3. Thumbnail fallback **B (`PLYWOOD BOMBER`)** was pre-cleared as the fallback in `J6348/CHIEF_RULING.md` if C fails.
- **Chief decision needed:** Under Rule 8, decide whether to (a) queue a single direct thumbnail swap `C -> B` (`PLYWOOD BOMBER`) today while keeping the title locked for `J5436`, (b) hold C until ~1,000 post-change impressions or the 24 Dec `J5436` readout given the `108`-view / `78.8%`-AVD surge, or (c) authorise a different single fix.
