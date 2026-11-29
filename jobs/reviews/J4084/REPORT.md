# J4084 — Studio Arm Report (T049 on OWB:022 `h8HGfyShEHI`)

Date: 29 November 2026  
Worker: `gemini` (Mac mini)  
Authorization: Codex acting Chief `J4028` (`jobs/reviews/J4028/REVIEW.md`, merged via PR #1452).

## Pre-write verification
- `jobs/reviews/J4028/REVIEW.md` verified present on `main`.
- Approved `B` JPEG re-hashed independently:
  - File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/022_Is-the-Sun-Getting-Brighter/08_Thumbnails/repackage_2026-11/J4021_v02/h8HGfyShEHI_B_v02.jpg`
  - Format: 1280×720 RGB JPEG, 222,137 bytes
  - SHA-256: `93102b507fd6becb694a2750d24c8feb3ffa65878fdae60e5020c436371ca83b`
  - Hook: `LESS FUEL, HOTTER`; Maker: `gemini` (J4076 fallback builder).
- Unchanged live `A` baseline verified against 28 Nov `STUDIO_READBACK.json`:
  - `https://i.ytimg.com/vi/h8HGfyShEHI/maxresdefault.jpg` (`BURNING HARDER`), 129,039 bytes, SHA-256 `bfe57f174500b201ca8cc6159807998c1d4490310ee5e2ae22b48eae626c5893`.
- Browser note: CDP 9223 timed out on Playwright `connect_over_cdp` (40 targets including extension/Stripe/hCaptcha iframes). Used the existing clean `studio.youtube.com` tab on CDP 9224 via `cdp_tabs.reuse_page` (no new duplicate tab), verified signed into **Orbit With Ben** (`UC_esArsDKd3GJvOkeO0DUog`) — the same verified port used by J4082 and J4083.
- Fresh read-only Studio check at `2026-11-29T15:10:33Z` confirmed exact matching FINISHED `T019` report and no running/STARTED/INITIALIZED/intervening test:
  - `experimentId`: `2`
  - `state`: `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
  - `resultState`: `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA`
  - `selectedArm`: `CREATOR_EXPERIMENT_ARM_1` (Option A `BURNING HARDER` visible to all viewers)
  - Window: `2026-11-01T18:50:38Z` (`1793559038`) to `2026-11-15T19:04:11Z` (`1794769451`).
- Preserved full T019 report text (`h8HGfyShEHI_T019_preserved_report.txt`), API JSON (`h8HGfyShEHI_T019_preserved_api.json`), and modal screenshot before clicking `New test` → `Continue`.

## Armed test verification (post-reload)
- Mode: **Thumbnail only** (`hasThumbnails: true`, `hasTitles: false`), **2 arms** (`CREATOR_EXPERIMENT_ARM_COUNT_2`; Slot 3 left empty).
  - Arm 1 (A, house): unchanged live thumbnail `BURNING HARDER` (SHA-256 `bfe57f174500b201ca8cc6159807998c1d4490310ee5e2ae22b48eae626c5893`).
  - Arm 2 (B, gemini): exact verified `h8HGfyShEHI_B_v02.jpg` (`LESS FUEL, HOTTER`, SHA-256 `93102b507fd6becb694a2750d24c8feb3ffa65878fdae60e5020c436371ca83b`).
- Saved and hard-reloaded `https://studio.youtube.com/video/h8HGfyShEHI/edit` at `2026-11-29T15:13:57Z`:
  - `experimentId`: `3`
  - `state`: `CREATOR_EXPERIMENT_STATE_STARTED`
  - `experimentStartTime`: `1795965236` (`2026-11-29T15:13:56Z`)
  - Modal report verified: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (`h8HGfyShEHI_T049_armed_report.txt`).
- Unchanged metadata verified after reload:
  - Title: `Is the Sun Getting Brighter?` (Round-2 title proposal remains parked for Chief)
  - Description length: `3958` chars (SHA-256 `79b42ae393f54129ed735fc836210b54b09415441b9ee1d0d814439a4a767780`)
  - Visibility: `Public` (`VIDEO_PRIVACY_PUBLIC`, no schedule change)
  - Audience: `not 'Made for Kids'` (`VIDEO_TARGETED_AUDIENCE_ALL`)
- Ledger: ran `thumb_ledger.py start T049 --date 2026-11-29` on the existing row (no duplicate row).
- 14-day readback queued: `J4115` (read-only Studio readback after `2026-12-13T16:00:00Z`).
- Spend: £0. No other videos touched.
