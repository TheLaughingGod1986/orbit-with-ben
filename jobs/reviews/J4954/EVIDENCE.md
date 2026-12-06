# J4954: Field Order History 7d Studio Analytics Read — `RqYjADxvJy8` (`2026-12-06`)

Gemini covering (specialist worker; Codex is Chief for Field Order History). Strictly read-only, £0, no YouTube saves/edits/account switching/sign-in, no merge.

## 1. Channel, Tab, and Reporting Period Verification (Read-Only)

- **Browser & channel lock:** Reused the existing single open YouTube Studio tab (`032A2F1F622DB9EC21AB5F61AB18B738`) on CDP port `9222` (the Field Order History Studio tab; verified port `9224` is signed into History of Science `UCXp7HkBIl1LgaznXuZHJyRg` and left it untouched). Connected read-only over direct page CDP WebSocket with zero new tabs opened and Chrome untouched. Verified `ytcfg.get('CHANNEL_ID') === 'UCu94mInMFosxu3W0H6jlI6Q'` (Field Order History) before every page read. No saves, account switching, publishing, title or thumbnail changes, spend, or sign-in occurred.
- **Video & strict Pacific reporting window:** `RqYjADxvJy8` (*B-29: Why It Cost More Than the Atomic Bomb*, `WW2:003`, published `2026-11-28T17:00:16Z`), 7d Pacific calendar window **`2026-11-28` through `2026-12-04` inclusive** (`time_period=1795852800000,1796457600000` = `2026-11-28T00:00:00-08:00` through `2026-12-05T00:00:00-08:00` PT; Studio Advanced mode date picker verified as `28 Nov – 4 Dec 2026 Custom`, matching `channels/ww2/05_Analytics/detail.json` `takenAt: "2026-12-06T06:40:28.186Z"`, `through: "2026-12-04"`). Lifetime ("Since published") was **not** substituted for the dated window.
- **Collection timestamp:** `2026-12-06T06:48:03Z` (first daily dispatch after the 168-hour elapsed deadline; not an exact live elapsed-hour capture).

## 2. Verified Scoped Studio Tables (`28 Nov – 4 Dec 2026 Custom`, Pacific)

Sanitized cropped screenshots (Controls/date picker + chart + full table; top 72 px Studio header bar excluded so zero account identity, email, or avatar appears) are stored alongside this file:
- `jobs/reviews/J4954/studio_2026-11-28_12-04_traffic_source.png`
- `jobs/reviews/J4954/studio_2026-11-28_12-04_by_day.png`
- `jobs/reviews/J4954/studio_2026-11-28_12-04_new_returning.png`

### 2a. Traffic Source Breakdown (`dimension=TRAFFIC_SOURCE_TYPE`, `28 Nov – 4 Dec 2026 Custom`)

| Traffic source | Thumbnail impressions | Thumbnail click-through rate | Views | Engaged views | Watch time (hours) | Average view duration | Average percentage viewed | `Engaged views × AVD` (check only) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **49** | **4.1%** | **5** | **4** | **0.1** | **2:11** | **9.2%** | `0.146 h` (`524 s`) |
| Suggested videos | 18 | 0% | 2 (40%) | 2 (50%) | 0.1 (58.3%) | 2:35 | 10.9% | `0.086 h` (`310 s`) |
| YouTube search | 17 | 0% | — | — | — | — | — | — |
| Browse features | 14 | 14.3% | 3 (60%) | 2 (50%) | 0.1 (41.7%) | 1:47 | 7.5% | `0.059 h` (`214 s`) |
| Direct or unknown | — | — | 0 (0%) | 0 (0%) | 0.0 (0.0%) | — | — | — |

- Impression mix across the 7 Pacific days: `18/49` (`36.7%`) Suggested videos, `17/49` (`34.7%`) YouTube search, and `14/49` (`28.6%`) Browse features.
- Both impression-attributed engaged clicks came from Browse features (`2/14 = 14.3%` Browse CTR; `2/49 = 4.1%` overall CTR, matching Studio's Reach funnel `49` impressions / `4.1%` CTR / `2` engaged views from impressions / `1:47` AVD). The `2` Suggested views (`2:35` AVD, `10.9%`) were non-impression plays (`0%` Suggested CTR).
- Engaged-view duration reconciles to the exact second: `2 × 155 s + 2 × 107 s = 524 s` (`0.146 h`, rounding to `0.1 h`), matching `4 × 131 s = 524 s`.

### 2b. Daily Breakdown (`dimension=DAY`, `28 Nov – 4 Dec 2026 Custom`)

| Date (Pacific) | Thumbnail impressions | Thumbnail click-through rate | Views | Engaged views | Watch time (hours) | Average view duration | Average percentage viewed | `Engaged views × AVD` (check only) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **49** | **4.1%** | **5** | **4** | **0.1** | **2:11** | **9.2%** | `0.146 h` (`524 s`) |
| 28 Nov 2026 | 2 | 0% | 0 (0%) | 0 (0%) | 0.0 (0.0%) | — | — | — |
| 29 Nov 2026 | 9 | 0% | — | — | — | — | — | — |
| 30 Nov 2026 | 3 | 0% | — | — | — | — | — | — |
| 1 Dec 2026 | 3 | 0% | — | — | — | — | — | — |
| 2 Dec 2026 | 15 | 0% | 2 (40%) | 1 (25%) | 0.1 (40.6%) | 3:29 | 14.7% | `0.058 h` (`209 s`) |
| 3 Dec 2026 | 5 | 0% | 1 (20%) | 1 (25%) | 0.0 (19.0%) | 1:40 | 7.1% | `0.028 h` (`100 s`) |
| 4 Dec 2026 | 12 | 16.7% | 2 (40%) | 2 (50%) | 0.1 (40.5%) | 1:47 | 7.5% | `0.059 h` (`214 s`) |

- Daily impressions sum to `2 + 9 + 3 + 3 + 15 + 5 + 12 = 49` (`28–29 Nov = 11`, matching the prior 48h read in `J4260`). All `5` views (`4` engaged) landed on `2–4 Dec` once Suggested and Browse impressions began.
- **API comparison (preserved untouched in `channels/ww2/05_Analytics/detail.json`):** The lagged Analytics API 7d window (`2026-11-28`..`2026-12-04`) reports `views: 3`, `estimatedMinutesWatched: 5` (`0.0833...` watch hours), `averageViewDuration: 155` s (`2:35`), `averageViewPercentage: 10.85%`, `subscribersGained: 0`, `sources: [NO_LINK_OTHER: 0, SUBSCRIBER: 1, RELATED_VIDEO: 2]`, `suggested: [1m5NZEMsgW8: 1, lgOIlOCCxZs: 1]`, `retention: []`, and all chapter checkpoints `null`. API fields are preserved verbatim.
- **Since published context (not substituted for 28 Nov – 4 Dec):** Studio Reach (`28 Nov 2026, 17:00` – `6 Dec 2026, 06:44`) shows `58` thumbnail impressions (`49` in funnel), `3.4%` CTR (`4.1%` in funnel, `2` engaged views from impressions, `1:47` AVD, `0.1` watch hours from impressions), `7` views (`57.1%` Browse features, `42.9%` Suggested videos, `0.0%` Direct or unknown), `3` unique viewers, and `0` subscribers.

### 2c. New & Returning Viewers (`dimension=DAY`, `28 Nov – 4 Dec 2026 Custom`)

| Date (Pacific) | Returning viewers | New viewers | Views | Engaged views |
|---|---:|---:|---:|---:|
| **Total** | **0** *(provisional)* | **—** | **5** | **4** |
| 28 Nov 2026 | — | — | 0 (0%) | 0 (0%) |
| 2 Dec 2026 | 0 | — | 2 (40%) | 1 (25%) |
| 3 Dec 2026 | — *(processing lag)* | — | 1 (20%) | 1 (25%) |
| 4 Dec 2026 | — *(processing lag)* | — | 2 (40%) | 2 (50%) |

- The `Returning viewers` header carries Studio's processing-lag clock indicator and the chart shades `2–4 Dec 2026` as processing lag (`0` on `2 Dec`, `—` on `28 Nov`, `3 Dec`, and `4 Dec`; `29 Nov–1 Dec` have zero views and are omitted by Studio in this view; Total **`0` provisional**).
- `New viewers` displays **`—`** for Total and all rows. Studio Audience tab *Audience by watch behaviour (Unique viewers • Since published)* displays **`Not enough data`** (`Unique viewers = 3`, `Subscribers = 0`; Device watch-time share since published: Tablet `39.1%`, TV `38.0%`, Mobile phone `20.0%`, Computer `2.9%`).
- Recorded as `returningViewers: 0` (provisional) and `newViewers: null` with explicit `missing.newViewers` reason.

### 2d. Test & Compare State (`2026-12-06T06:48Z`)

- Studio Reach tab (`/video/RqYjADxvJy8/analytics/hub_reach`) *A/B test* card shows **`Watch time share • Running`** across all 3 variants (identical title *B-29: Why It Cost More Than the Atomic Bomb*, thumbnails `$3 BILLION` / Wichita B-29 no-text / `ENGINE FIRES`), with no watch-time share percentages or winner reported yet.
- Studio Video Details (`/video/RqYjADxvJy8/edit`) thumbnail editor confirms **`Running…`** across the 3-arm Thumbnail-only test, intact and untouched.
- Recorded as `testCompare: { "status": "running", "variants": [] }` with explicit `missing.testCompare` reason.

## 3. Import, Merge & API Preservation

- Imported `jobs/reviews/J4954/studio_read_RqYjADxvJy8_7d_2026-12-06.json` via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/studio_read.json`, automatically rebuilding `channels/ww2/05_Analytics/board.json` and `channels/ww2/05_Analytics/READS.md`.
- Preserved all prior channel-level reads (`eligibleWatchHours`, `eligibleWatchHoursReadAt`, `channelTotals`, `channelTotalsReadAt`, `whenViewersTimezone`, channel `missing`) and all earlier video windows (`ek9F61FVYqY` 48h/7d, `qfc6EBStOfo` 48h/7d, `RqYjADxvJy8` 48h, `54sAav3iMQw` 48h, `aW1cF9DPcY8` 48h), plus untouched API data in `channels/ww2/05_Analytics/detail.json`.
- Zero raw browser responses, credentials, tokens, or account identity persisted.

## 4. Triggers & Recommendations (Read-Only; No Packaging Changes Made)

1. **Exposure, CTR & Stalled >7d Test (`49` impressions, `4.1%` CTR; 3-arm T&C still shareless after 7 days):** `49` impressions (`18` Suggested, `17` Search, `14` Browse) is far below the `~1,000`-impression measurable-CTR bar (`field-order.ts` emits no CTR trigger at `49 <= 1,000` and `4.1% >= 3%`), and `2` Browse clicks on `14` impressions is too small a sample to prove CTR. However, under `studio/RULES.md` Rule 8, the 3-arm Thumbnail Test & Compare has now exceeded 7 days (`28 Nov` -> `6 Dec`) while remaining shareless (`Running`, no watch-time shares or winner). Recommend Chief decide under Rule 8 whether to end the stalled shareless 3-arm test and swap **thumbnail first** directly to the single strongest close-crop archive option (avoiding starving low volume across three arms per Rule 2/8), **then title** only if a clean post-change dated read at measurable volume falls under 2% CTR. No packaging change was made in this read job.
2. **Retention (`10.85%` API APV / `9.2%` Studio 7d APV — low-volume sample):** `field-order.ts` emits `"Tighten the next script's first two minutes."` because API `averageViewPercentage: 10.85 < 25%` (`retention: []` suppressed). With only `3` API views / `4` Studio engaged views (`2` Suggested at `2:35` / `10.9%`, `2` Browse at `1:47` / `7.5%`), stranger retention is still low-volume, though directionally consistent with `J4884`'s 7d autopsy finding (22 s opening chart + 81.5 s diagram wall at `2:44–4:05`). Recommend keeping Rule 1/Rule 3 opening discipline on upcoming scripts (full-bleed archive photos in the first 60 s, `≤8 s` opening schematics, `≤12 s` static holds).
3. **Downstream:** Once Chief reviews and merges this PR, queued 7d rules review `J4955` (currently on typed dependency wait for `RqYjADxvJy8` `7d` in `READS.md` on `main`) can proceed on these merged numbers.
