# J5160: Field Order History 7d Studio Analytics Read — `54sAav3iMQw` (`2026-12-08`)

Gemini covering (elected acting Chief for Field Order History; Claude and Codex down). Strictly read-only, £0, no YouTube saves/edits/account switching/sign-in.

## 1. Channel, Tab, and Reporting Period Verification (Read-Only)

- **Browser & channel lock:** Reused the existing single open YouTube Studio tab (`A1D6CC6650B4B932350CD4E3CEC10CEC`) on CDP port `9222` (the Field Order History Studio tab; verified port `9224` is signed into History of Science `UCXp7HkBIl1LgaznXuZHJyRg` and left it untouched). Connected read-only over direct page CDP WebSocket with zero new tabs opened and Chrome untouched. Verified `ytcfg.get('CHANNEL_ID') === 'UCu94mInMFosxu3W0H6jlI6Q'` (Field Order History) before every page read. No saves, account switching, publishing, title or thumbnail changes, spend, or sign-in occurred.
- **Video & strict Pacific reporting window:** `54sAav3iMQw` (*WW2 Submarine Torpedoes: Why Perfect Hits Failed*, `WW2:004`, published `2026-11-30T17:00:28Z`; launched as *Mark 14 Torpedo: Why Perfect Hits Failed*, retitled `2026-12-07T12:37Z` in `J5071`), 7d Pacific calendar window **`2026-11-30` through `2026-12-06` inclusive** (`time_period=1796025600000,1796630400000` = `2026-11-30T00:00:00-08:00` through `2026-12-07T00:00:00-08:00` PT; Studio Advanced mode date picker verified as `30 Nov – 6 Dec 2026 Custom`, matching `channels/ww2/05_Analytics/detail.json` `takenAt: "2026-12-08T06:40:33.686Z"`, `through: "2026-12-06"`). Lifetime ("Since published") was **not** substituted for the dated window.
- **Collection timestamp:** `2026-12-08T06:45:48Z` (first daily dispatch after the 168-hour elapsed deadline; not an exact live elapsed-hour capture).

## 2. Verified Scoped Studio Tables (`30 Nov – 6 Dec 2026 Custom`, Pacific)

Sanitized cropped screenshots (Controls/date picker + chart + full table; top 76 px Studio header bar excluded so zero account identity, email, or avatar appears) are stored alongside this file:
- `jobs/reviews/J5160/studio_2026-11-30_12-06_traffic_source.png`
- `jobs/reviews/J5160/studio_2026-11-30_12-06_by_day.png`
- `jobs/reviews/J5160/studio_2026-11-30_12-06_new_returning.png`

### 2a. Traffic Source Breakdown (`dimension=TRAFFIC_SOURCE_TYPE`, `30 Nov – 6 Dec 2026 Custom`)

| Traffic source | Thumbnail impressions | Thumbnail click-through rate | Views | Watch time (hours) | Average view duration | Average percentage viewed |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **14** | **0%** | **—** | **—** | **—** | **—** |
| YouTube search | 7 | 0% | — | — | — | — |
| Suggested videos | 6 | 0% | — | — | — | — |
| Browse features | 1 | 0% | — | — | — | — |

- Impression mix across the 7 Pacific days: `7/14` (`50.0%`) YouTube search, `6/14` (`42.9%`) Suggested videos, and `1/14` (`7.1%`) Browse features.
- Zero clicks and zero views occurred inside the strict `30 Nov – 6 Dec 2026` Pacific window (`0%` CTR across every source).

### 2b. Daily Breakdown (`dimension=DAY`, `30 Nov – 6 Dec 2026 Custom`)

| Date (Pacific) | Thumbnail impressions | Thumbnail click-through rate | Views | Watch time (hours) | Average view duration | Average percentage viewed |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | **14** | **0%** | **—** | **—** | **—** | **—** |
| 30 Nov 2026 | 2 | 0% | — | — | — | — |
| 1 Dec 2026 | 4 | 0% | — | — | — | — |
| 2 Dec 2026 *(0 on chart)* | 0 | — | — | — | — | — |
| 3 Dec 2026 | 1 | 0% | — | — | — | — |
| 4 Dec 2026 *(0 on chart)* | 0 | — | — | — | — | — |
| 5 Dec 2026 | 2 | 0% | — | — | — | — |
| 6 Dec 2026 | 5 | 0% | — | — | — | — |

- Daily impressions sum to `2 + 4 + 0 + 1 + 0 + 2 + 5 = 14` (`30 Nov – 1 Dec = 6`, matching the prior 48h read). Suggested impressions began on `5 Dec` (`2` Suggested) and `6 Dec` (`4` Suggested + `1` Browse).
- **API comparison (preserved untouched in `channels/ww2/05_Analytics/detail.json`):** The lagged Analytics API 7d window (`2026-11-30`..`2026-12-06`) reports `views: 0`, `estimatedMinutesWatched: 0` (`0` watch hours), `averageViewDuration: 0`, `averageViewPercentage: 0`, `subscribersGained: 0`, `sources: []`, `suggested: []`, `retention: []`, and all chapter checkpoints `null`. API fields are preserved verbatim.
- **Since published context (not substituted for 30 Nov – 6 Dec):** Studio Reach (`30 Nov 2026, 17:00` – `8 Dec 2026, 06:46`, which includes partial post-`6 Dec` activity after the `7 Dec 12:37Z` `J5071` retitle and `J5070`/`J5072` cross-linking) shows `18` thumbnail impressions (`14` in the impressions funnel at `0.0%` CTR / `0` engaged views from impressions, plus `4` impressions after `6 Dec`), `1` view (`100.0%` Suggested videos; `5.6%` since-published CTR; `100.0%` Tablet watch time), `0` unique viewers reported yet due to lag, and `0` subscribers. That post-`6 Dec` activity is strictly excluded from the `30 Nov – 6 Dec` 7d window.

### 2c. New & Returning Viewers (`dimension=DAY`, `30 Nov – 6 Dec 2026 Custom`)

| Date (Pacific) | Returning viewers | New viewers | Views |
|---|---:|---:|---:|
| **Total** | **0** *(provisional)* | **—** | **—** |

- The `Returning viewers` header carries Studio's processing-lag clock indicator and the chart shows `0` through `3 Dec` with a greyed processing-lag band across `3–6 Dec 2026` (no daily view rows exist because views were zero across the window; Total **`0` provisional**).
- `New viewers` displays **`—`** for Total. Studio Audience tab *Audience by watch behaviour (Unique viewers • Since published)* displays **`Not enough data`** (`Unique viewers = 0`, `Subscribers = 0`).
- Recorded as `returningViewers: 0` (provisional) and `newViewers: null` with explicit `missing.newViewers` reason.

### 2d. Test & Compare State (`2026-12-08T06:46Z`)

- Studio Reach tab (`/video/54sAav3iMQw/analytics/hub_reach`) *A/B test* card shows **`Watch time share • Running`** (`1 views since test start`) across all 3 thumbnail variants (identical live title *WW2 Submarine Torpedoes: Why Perfect Hits Failed*, thumbnails `PERFECT HIT` / `NO EXPLOSION` / `FAILED WEAPON`), with no watch-time share percentages or winner reported yet.
- Studio Video Details (`/video/54sAav3iMQw/edit`) thumbnail editor confirms **`Running…`** across the 3-arm Thumbnail-only test, intact and untouched.
- Recorded as `testCompare: { "status": "running", "variants": [] }` with explicit `missing.testCompare` reason.

## 3. Import, Merge & API Preservation

- Imported `jobs/reviews/J5160/studio_read_54sAav3iMQw_7d_2026-12-08.json` via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/studio_read.json`, automatically rebuilding `channels/ww2/05_Analytics/board.json` and `channels/ww2/05_Analytics/READS.md`.
- Preserved all prior channel-level reads (`eligibleWatchHours: 6`, `eligibleWatchHoursReadAt: 2026-12-07T06:45:40Z`, `channelTotals: { subscribers: 2, watchHours: 12.6 }`, `channelTotalsReadAt: 2026-12-07T06:56:21Z`, `whenViewersTimezone`, channel `missing`) and all earlier video windows (`ek9F61FVYqY` 48h/7d, `qfc6EBStOfo` 48h/7d, `RqYjADxvJy8` 48h/7d, `54sAav3iMQw` 48h, `aW1cF9DPcY8` 48h), plus untouched API data in `channels/ww2/05_Analytics/detail.json`.
- Zero raw browser responses, credentials, tokens, or account identity persisted.

## 4. Triggers & Recommendations (Read-Only; No Packaging Changes Made)

1. **Exposure, CTR & Stalled >7d Test (`14` impressions, `0%` CTR; 3-arm T&C still shareless past day 7):** `14` impressions (`7` Search, `6` Suggested, `1` Browse) is far below the `~1,000`-impression measurable-CTR bar (`field-order.ts` emits no CTR trigger at `14 <= 1,000`), confirming distribution starvation rather than a proven CTR failure. Under `studio/RULES.md` Rule 8, the 3-arm Thumbnail Test & Compare has now exceeded 7 days (`30 Nov` -> `8 Dec`) while remaining shareless (`Running`, `1 views since test start`, no watch-time shares or winner). Because `J5071` already retitled the video on `7 Dec 12:37Z` and `J5070`/`J5072` cross-linked it with `qfc6EBStOfo`, keep the post-retitle window clean through queued `J5075` (7d post-retitle read), then follow rule-order priority: **thumbnail first** (queued `J5080` to end the stalled shareless 3-arm test and deploy the Chief-PASSed single close-crop archive challenger E `12 HITS` so low volume is not split across three arms), **then title** only if a clean post-change dated read at measurable volume falls under 2% CTR. No packaging change was made in this read job.
2. **Retention (`0%` API APV / `—` Studio 7d APV at `0` views — unmeasured):** `field-order.ts` emits `"Tighten the next script's first two minutes."` because API `averageViewPercentage: 0 < 25%` (`retention: []` suppressed). At `0` views in `30 Nov – 6 Dec`, stranger retention is unmeasured rather than a demonstrated retention drop; maintain Rule 1/Rule 3 opening discipline on upcoming scripts.
3. **Downstream:** Once merged to `main`, queued 7d rules review `J5161` (currently waiting on `J5160` to import `54sAav3iMQw` `7d` into `READS.md` and `board.json`) can proceed on these merged numbers.
