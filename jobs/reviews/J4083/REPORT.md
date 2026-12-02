# J4083 — Studio Arm Report (T048 on OWB:021 `55AEQwvs36g`)

Date: 29 November 2026  
Worker: `gemini` (Mac mini)  
Authorization: Codex acting Chief `J4028` (`jobs/reviews/J4028/REVIEW.md`, merged via PR #1452).

## Pre-write verification
- `jobs/reviews/J4028/REVIEW.md` verified present on `main`.
- Approved `B` JPEG re-hashed independently:
  - File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/021_What-Happens-When-Saturn-Loses-Its-Rings/08_Thumbnails/repackage_2026-11/J4021_v02/55AEQwvs36g_B_v02.jpg`
  - Format: 1280×720 RGB JPEG, 158,501 bytes
  - SHA-256: `95b994c154a715bae476ede38943de6676cc56d137e97e318f3cab95acf3cd2d`
  - Hook: `RING RAIN`; Maker: `gemini` (J4076 fallback builder).
- Unchanged live `A` baseline verified against 28 Nov `STUDIO_READBACK.json`:
  - `https://i.ytimg.com/vi/55AEQwvs36g/maxresdefault.jpg` (`HOW LONG?`), 119,854 bytes, SHA-256 `a24c0fc2c4aad79ecb6d70292cd918e9a89014387e13303ed9caf2f4d6a933e8`.
- Browser note: CDP 9223 timed out on Playwright `connect_over_cdp` (40 targets including extension/Stripe/hCaptcha iframes). Used the existing clean `studio.youtube.com` tab on CDP 9224 via `cdp_tabs.reuse_page` (no new duplicate tab), verified signed into **Orbit With Ben** (`UC_esArsDKd3GJvOkeO0DUog`) — the same verified port used by J4082.
- Fresh read-only Studio check at `2026-11-29T14:57:23Z` confirmed exact matching FINISHED `T035` report and no running/STARTED/INITIALIZED/intervening test:
  - `experimentId`: `3`
  - `state`: `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
  - `resultState`: `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA`
  - `selectedArm`: `CREATOR_EXPERIMENT_ARM_1` (Option A `HOW LONG?` visible to all viewers)
  - Window: `2026-11-12T00:37:25Z` (`1794443845`) to `2026-11-26T01:10:36Z` (`1795655436`).
- Preserved full T035 report text (`55AEQwvs36g_T035_preserved_report.txt`), API JSON (`55AEQwvs36g_T035_preserved_api.json`), and modal screenshot before clicking `New test` → `Continue`.

## Armed test verification (post-reload)
- Mode: **Thumbnail only** (`hasThumbnails: true`, `hasTitles: false`), **2 arms** (`CREATOR_EXPERIMENT_ARM_COUNT_2`; Slot 3 left empty).
  - Arm 1 (A, house): unchanged live thumbnail `HOW LONG?` (SHA-256 `a24c0fc2c4aad79ecb6d70292cd918e9a89014387e13303ed9caf2f4d6a933e8`).
  - Arm 2 (B, gemini): exact verified `55AEQwvs36g_B_v02.jpg` (`RING RAIN`, SHA-256 `95b994c154a715bae476ede38943de6676cc56d137e97e318f3cab95acf3cd2d`).
- Saved at `2026-11-29T15:00:49Z`; hard-reloaded `https://studio.youtube.com/video/55AEQwvs36g/edit` at `2026-11-29T15:00:51Z`:
  - `experimentId`: `4`
  - `state`: `CREATOR_EXPERIMENT_STATE_STARTED`
  - `experimentStartTime`: `1795964451` (`2026-11-29T15:00:51Z`)
  - Modal report verified: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (`55AEQwvs36g_T048_armed_report.txt`).
- Unchanged metadata verified after reload:
  - Title: `How Long Do Saturn's Rings Have Left?` (Round-2 title proposal remains parked for Chief)
  - Description length: `2726` chars
  - Visibility: `Public` (`VIDEO_PRIVACY_PUBLIC`, no schedule change)
  - Audience: `not 'Made for Kids'` (`VIDEO_TARGETED_AUDIENCE_ALL`)
- Ledger: ran `thumb_ledger.py start T048 --date 2026-11-29` on the existing row (no duplicate row).
- 14-day readback queued: `J4114` (read-only Studio readback after `2026-12-13T16:00:00Z`).
- Spend: £0. No other videos touched.
