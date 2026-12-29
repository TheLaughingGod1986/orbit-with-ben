# J7328 — FOH 012 Liberty Ships (`K3N5lNolnPs`) 48h Studio read (26–27 Dec 2026 PT)

Read-only Studio collection on CDP 9222 (`reuse_page` on `studio.youtube.com`, under `studio-9222.lock`), `CHANNEL_ID == UCu94mInMFosxu3W0H6jlI6Q` verified on every page (`2026-12-29T06:44:11Z`–`06:46:16Z`). Zero saves, edits, account switches, publishing, packaging changes, or spend (£0). No raw browser responses, credentials, or account identity persisted.

## Strict dated window: `2026-12-26` through `2026-12-27` PT (`time_period=1798272000000,1798444800000`)

- **Totals (Studio Advanced mode, pill `26 – 27 Dec 2026 Custom`):** `5,278` impressions, `1.8%` CTR, `562` views, `25.5` watch hours, `6:57` AVD, `37.5%` AVP.
  - `26 Dec 2026` PT: `4,817` impressions, `1.8%` CTR, `513` views (`91.3%`), `22.8` h (`89.6%`), `6:55` AVD, `37.3%` AVP.
  - `27 Dec 2026` PT: `461` impressions, `1.5%` CTR, `49` views (`8.7%`), `2.6` h (`10.4%`), `7:19` AVD, `39.5%` AVP.
- **Traffic sources (`26–27 Dec 2026` PT):**
  - Browse features: `3,381` impr, `1.7%` CTR, `480` views (`85.4%`), `5:10` AVD (`27.9%`), `12.0` h (`47.0%`).
  - Suggested videos: `1,862` impr, `1.9%` CTR, `79` views (`14.1%`), `10:03` AVD (`54.2%`), `13.3` h (`52.1%`).
  - YouTube search: `34` impr, `0%` CTR, `1` view (`0.2%`), `—` AVD, `0.0` h. Drill-down (`TRAFFIC_SOURCE_DETAIL`, `YT_SEARCH`) shows Total only and zero itemized search terms (`searchTerms: []`).
  - Playlists: `1` impr, `0%` CTR (`—` views); Direct or unknown: `—` impr / `—` CTR (`0` views).
  - Other YouTube features: `—` impr, `—` CTR (`2` views, `0.4%`, `7:31` / `40.5%`, `0.3` h) — stored `null`.
  - External: no row in source table — stored `null`.
- **New & returning viewers (`26–27 Dec 2026` PT Date breakdown):**
  - Returning viewers: `1` (`Total: 1`, `26 Dec: 1`, `27 Dec: —`).
  - New viewers: `—` on Total, `26 Dec`, and `27 Dec` — stored `null`, never zero. *(Context only, not substituted: since-published Audience tab shows `177` unique viewers, `99%` new / `0%` casual / `0%` regular.)*
- **Test & Compare (`T068`):**
  - 2-way thumbnail-only test (`experimentId: 1`, `hasThumbnails: true`, `hasTitles: false`, started `2026-12-27T19:18:25Z` in `J7233`) is `Running` (`CREATOR_EXPERIMENT_STATE_STARTED`), `20 views since test start` on Reach and Details, `resultState: CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA`, `resultsDisplayed: false`, `winnerArm: UNSPECIFIED`. Stored as `status: "running"`, `variants: []` with explicit missing reason.
- **Since-published context only (not substituted for dated window):** Reach tab (`26 Dec 17:00 – 29 Dec 06:45 UTC`) displays `5.3k` impr, `1.7%` CTR, `572` views, `177` unique viewers, `+3` subscribers.
- **API `detail.json` preserved as-is:** `channels/ww2/05_Analytics/detail.json` (`48h` `2026-12-26..2026-12-27`) currently reports `513` views, `1,370` min (`22.83` h), `415` s (`6:55`) AVD, `37.26%` AVP, `+2` subscribers, traffic sources (`SUBSCRIBER: 442`, `RELATED_VIDEO: 68`, `YT_OTHER_PAGE: 2`, `YT_SEARCH: 1`), `25` suggested senders, and the full 100-point retention curve (reflecting 26 Dec while 27 Dec lags in API). Kept untouched; nothing inferred.

## Import & Triggers

- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/studio_read.json`, automatically rebuilding `channels/ww2/05_Analytics/board.json` and `channels/ww2/05_Analytics/READS.md`.
- **Trigger fired:** `5,278` impressions (`> 1,000`) and `1.8%` CTR (`< 3%` Playbook §6 / `< 2%` Rule 8). Average percentage viewed (`37.26%` API / `37.5%` Studio; `0:30` checkpoint `> 60%`) passes the `25%` AVP bar (no opening-tightening trigger).
- **Recommendation (no packaging changed in this read job):** **Thumbnail first, then title**; Chief reviews before any change. Because 2-way thumbnail-only Test & Compare `T068` (`J7233`) is already running with `NOT_ENOUGH_DATA`, leave `T068` intact until day 7 (`2027-01-03T19:18Z`) or a Studio winner (`J7317`), and evaluate a Chief-reviewed direct title edit (keeping `T068` intact per Rule 8) if the clean post-`T068` read (`J7316`, `28–29 Dec` PT) shows `≥ 100` stranger impressions under `2%` CTR.
