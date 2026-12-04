# J4714: Field Order History 48h Studio Analytics Read — `aW1cF9DPcY8` (`2026-12-04`)

Gemini covering (specialist worker; Codex is Chief for Field Order History). Strictly read-only, £0, no YouTube saves/edits/account switching/sign-in, no merge.

## 1. Channel, Tab, and Reporting Period Verification (Read-Only)

- **Browser & channel lock:** Reused the existing single open YouTube Studio tab (`ACAEAB372C7FC52B87B20C2997532407`) on CDP port `9222` (the exact tab `scripts/cdp_tabs.py` `reuse_page(ctx, "studio.youtube.com")` selects; Playwright's browser-level `connect_over_cdp` timed out on Chrome 158's `browser_ui`/`glic` targets, so collection ran read-only over direct page CDP WebSocket with zero new tabs opened and Chrome untouched). Verified `ytcfg.get('CHANNEL_ID') === 'UCu94mInMFosxu3W0H6jlI6Q'` (Field Order History) before every page read. No saves, account switching, publishing, title or thumbnail changes, spend or sign-in occurred.
- **Video & strict Pacific reporting window:** `aW1cF9DPcY8` (*St Nazaire Raid: Disguised as a German Warship*, `WW2:005`, published `2026-12-01T17:00:01Z`), 48h Pacific calendar window **`2026-12-01` through `2026-12-02` inclusive** (`time_period=1796112000000,1796284800000` = `2026-12-01T00:00:00-08:00` through `2026-12-03T00:00:00-08:00` PT; Studio Advanced mode date picker verified as `1 – 2 Dec 2026 Custom`, matching `channels/ww2/05_Analytics/detail.json` `through: "2026-12-02"`). Lifetime ("Since published") was **not** substituted for the dated window.
- **Collection timestamp:** `2026-12-04T06:48:02Z` (first daily dispatch after the 48-hour elapsed deadline; not an exact live 48-hour capture).

## 2. Verified Scoped Studio Tables (`1 – 2 Dec 2026 Custom`, Pacific)

Sanitized cropped screenshots (Controls/date picker + chart + table; top 64 px header bar excluded so zero account identity, email, or avatar appears) are stored alongside this file:
- `jobs/reviews/J4714/studio_2026-12-01_12-02_traffic_source.png`
- `jobs/reviews/J4714/studio_2026-12-01_12-02_by_day.png`
- `jobs/reviews/J4714/studio_2026-12-01_12-02_new_returning.png`

### 2a. Traffic Source Breakdown (`dimension=TRAFFIC_SOURCE_TYPE`, `1 – 2 Dec 2026 Custom`)

| Traffic source | Thumbnail impressions | Thumbnail click-through rate | Views | Engaged views | Watch time (hours) | Average view duration | Average percentage viewed |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **28** | **0%** | **2** | **2** | **0.1** | **2:37** | **17.8%** |
| YouTube search | 27 | 0% | — | — | — | — | — |
| Browse features | 1 | 0% | — | — | — | — | — |
| Direct or unknown | — | — | 1 (50%) | 1 (50%) | 0.1 (59.8%) | 3:08 | 21.3% |
| External | — | — | 1 (50%) | 1 (50%) | 0.0 (40.2%) | 2:06 | 14.3% |

- `27/28` (`96.4%`) impressions came from YouTube search, `1/28` (`3.6%`) from Browse features, and `0` from Suggested videos; `0` views came from thumbnail impressions (`0%` CTR). Both views in the 1–2 Dec window were non-impression views (`1` External, `1` Direct or unknown).

### 2b. Daily Breakdown (`dimension=DAY`, `1 – 2 Dec 2026 Custom`)

| Date (Pacific) | Thumbnail impressions | Thumbnail click-through rate | Views | Engaged views | Watch time (hours) | Average view duration | Average percentage viewed |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **28** | **0%** | **2** | **2** | **0.1** | **2:37** | **17.8%** |
| 1 Dec 2026 | 15 | 0% | 1 (50%) | 1 (50%) | 0.0 (40.2%) | 2:06 | 14.3% |
| 2 Dec 2026 | 13 | 0% | 1 (50%) | 1 (50%) | 0.1 (59.8%) | 3:08 | 21.3% |

- **API comparison (preserved untouched in `channels/ww2/05_Analytics/detail.json`):** The lagged Analytics API 48h window (`2026-12-01`..`2026-12-02`) reports `views: 1`, `estimatedMinutesWatched: 2` (`0.0333...` watch hours), `averageViewDuration: 126` (`2:06`), `averageViewPercentage: 14.31%`, `subscribersGained: 0`, `sources: [NO_LINK_OTHER: 0, EXT_URL: 1]`, `suggested: []`, `retention: []`, and all chapter checkpoints `null`. The 1-view difference vs Studio's `2` views is the 2 Dec `Direct or unknown` view (`3:08`) not yet settled in the daily API snapshot; API fields are preserved verbatim.
- **Since published context (not substituted for 1–2 Dec):** Studio Reach (`1 Dec 2026, 17:00` – `4 Dec 2026, 06:48`) shows `30` impressions (`28` in funnel), `0.0%` CTR (`0` engaged views from impressions), `4` views (`50.0%` External [Yahoo Search], `25.0%` Direct or unknown, `25.0%` YouTube search), `2` unique viewers, and `0` subscribers.

### 2c. New & Returning Viewers (`dimension=DAY`, `1 – 2 Dec 2026 Custom`)

| Date (Pacific) | Returning viewers | New viewers | Views | Engaged views |
|---|---:|---:|---:|---:|
| **Total** | **0** *(provisional)* | **—** | **2** | **2** |
| 1 Dec 2026 | 0 | — | 1 (50%) | 1 (50%) |
| 2 Dec 2026 | — *(processing lag)* | — | 1 (50%) | 1 (50%) |

- The `Returning viewers` column carries Studio's processing-lag clock indicator (`0` on `1 Dec 2026`, `—` on `2 Dec 2026`, Total **`0` provisional** — not proof of complete audience reporting).
- `New viewers` displays **`—`** for Total and both days; Studio Audience tab *Audience by watch behaviour (Unique viewers • Since published)* displays `"Not enough data"` (`Unique viewers = 2`, with processing-lag shading on the latest days).
- Recorded as `returningViewers: 0` (provisional) and `newViewers: null` with explicit `missing.newViewers` reason.

### 2d. Test & Compare State (`2026-12-04T06:48Z`)

- Studio Reach tab (`/video/aW1cF9DPcY8/analytics/hub_reach`) *A/B test* card shows **`Watch time share • Running`** (`4 views since test start`) across all 3 thumbnail variants (`FLOATING BOMB`, `4 TONS INSIDE`, `ONE TARGET`, all sharing identical title *St Nazaire Raid: Disguised as a German Warship*), with no watch-time share percentages or winner reported yet.
- Studio Video Details (`/video/aW1cF9DPcY8/edit`) confirms `A/B testing • 4 views since test start` (3-arm Thumbnail-only test intact and untouched).
- Recorded as `testCompare: { "status": "running", "variants": [] }` with explicit `missing.testCompare` reason.

## 3. Import, Merge & API Preservation

- Imported `jobs/reviews/J4714/studio_read_aW1cF9DPcY8_48h_2026-12-04.json` via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/studio_read.json`, automatically rebuilding `channels/ww2/05_Analytics/board.json` and `channels/ww2/05_Analytics/READS.md`.
- Preserved all prior channel-level reads (`eligibleWatchHours`, `eligibleWatchHoursReadAt`, `channelTotals`, `channelTotalsReadAt`, `whenViewersTimezone`, channel `missing`) and all earlier video windows (`ek9F61FVYqY` 48h/7d, `qfc6EBStOfo` 48h/7d, `RqYjADxvJy8` 48h, `54sAav3iMQw` 48h), plus untouched API data in `channels/ww2/05_Analytics/detail.json`.
- Zero raw browser responses, credentials, tokens, or account identity persisted.

## 4. Triggers & Recommendations (Read-Only; No Packaging Changes Made)

1. **Exposure / CTR (`28` impressions, `0%` CTR — Rule 8 48h assessment: insufficient data, NO automatic packaging swap):** Under `studio/RULES.md` rule 8, the 48-hour mark triggers assessment even below 1,000 impressions; here `28` impressions (`27` Search, `1` Browse, `0` Suggested; `0` views from impressions) is far below the ~1,000-impression measurable-CTR bar and cannot establish packaging failure. Note also that `J4632` (3 Dec 20:59Z, per Chief ruling on `J4594`) updated line 1 of the description *after* this `1–2 Dec` Pacific window, so this read is strictly pre-`J4632` baseline. Under Rule 8, too little data calls for a **typed data wait** rather than an automatic packaging swap: keep the 3-arm Thumbnail Test & Compare running untouched and revisit on a fresh post-`J4632` dated read / 7d read. If exposure reaches measurable volume under 2% CTR (or stays shareless at day 7 / after a post-retitle 48h read under 2% CTR), recommend ending the test and swapping **thumbnail first** (to the single strongest close-crop archive option per Rule 2/8), **then title** only if still under 2% CTR on a fresh dated read.
2. **Retention (`14.31%` API APV / `17.8%` Studio 1–2 Dec APV — unmeasured stranger retention):** `field-order.ts` emits `"Tighten the next script's first two minutes."` because API `averageViewPercentage: 14.31 < 25%`, and `retention: []` (`Not enough data`). With only `1` External view in API (`2` non-impression views in Studio) and `0` views from impressions, stranger retention is not yet reliably measured; keep enforcing Rule 1/Rule 3 opening discipline on upcoming scripts rather than treating 1–2 non-impression views as a retention verdict on this film.
3. **Downstream:** Once Chief reviews and merges this PR, queued 48h rules review `J4715` (currently on typed wait for `J4714` import on `main`) can proceed on these merged numbers.
