# J4082 — Studio Arm Report (T047 on OWB:023 `VBaYRPp85Sw`)

Date: 29 November 2026  
Worker: `gemini` (Mac mini)  
Authorization: Codex acting Chief `J4028` (`jobs/reviews/J4028/REVIEW.md`, merged via PR #1452).

## Pre-write verification
- `jobs/reviews/J4028/REVIEW.md` verified present on `main`.
- Approved `B` JPEG re-hashed independently:
  - File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/023_What-Happened-To-Venus/08_Thumbnails/repackage_2026-11/J4021_v02/VBaYRPp85Sw_B_v02.jpg`
  - Format: 1280×720 RGB JPEG, 383,202 bytes
  - SHA-256: `3780b5498266921d59c987223f31a5e9a32fd7dd36b5ccad600a286ffcabaa14`
  - Hook: `VENUS LOST WATER`; Maker: `gemini` (J4076 fallback builder).
- Unchanged live `A` baseline verified against 28 Nov `STUDIO_READBACK.json`:
  - `https://i.ytimg.com/vi/VBaYRPp85Sw/maxresdefault.jpg` (`MELTS LEAD`), 230,844 bytes, SHA-256 `2d0de6a45f8663c1d707aaa0b936d84d4f8c6ef115db29d977b20e565ee9f049`.
- Browser note: CDP 9223 timed out on Playwright `connect_over_cdp` (41 targets including extension/Stripe/hCaptcha iframes). Used the existing clean `studio.youtube.com` tab on CDP 9224 via `cdp_tabs.reuse_page` (no new duplicate tab), verified signed into **Orbit With Ben** (`UC_esArsDKd3GJvOkeO0DUog`) — the same verified port used by J3309 and J3310.
- Fresh read-only Studio check at `2026-11-29T14:30:37Z` confirmed exact matching FINISHED `T034` report and no running/STARTED/INITIALIZED/intervening test:
  - `experimentId`: `2`
  - `state`: `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
  - `resultState`: `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA`
  - `selectedArm`: `CREATOR_EXPERIMENT_ARM_1` (Option A `MELTS LEAD` visible to all viewers)
  - Window: `2026-11-12T00:46:46Z` (`1794444406`) to `2026-11-26T01:46:42Z` (`1795657602`).
- Preserved full T034 report text (`VBaYRPp85Sw_T034_preserved_report.txt`), API JSON (`VBaYRPp85Sw_T034_preserved_api.json`), and modal screenshot before clicking `New test` → `Continue`.

## Armed test verification (post-reload)
- Mode: **Thumbnail only** (`hasThumbnails: true`, `hasTitles: false`), **2 arms** (`CREATOR_EXPERIMENT_ARM_COUNT_2`; Slot 3 left empty).
  - Arm 1 (A, house): unchanged live thumbnail `MELTS LEAD` (SHA-256 `2d0de6a45f8663c1d707aaa0b936d84d4f8c6ef115db29d977b20e565ee9f049`).
  - Arm 2 (B, gemini): exact verified `VBaYRPp85Sw_B_v02.jpg` (`VENUS LOST WATER`, SHA-256 `3780b5498266921d59c987223f31a5e9a32fd7dd36b5ccad600a286ffcabaa14`).
- Saved at `2026-11-29T14:34:04Z`; hard-reloaded `https://studio.youtube.com/video/VBaYRPp85Sw/edit` at `2026-11-29T14:34:12Z`:
  - `experimentId`: `3`
  - `state`: `CREATOR_EXPERIMENT_STATE_STARTED`
  - `experimentStartTime`: `1795962847` (`2026-11-29T14:34:07Z`)
  - Modal report verified: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (`VBaYRPp85Sw_T047_armed_report.txt`).
- Unchanged metadata verified after reload:
  - Title: `What Happened to Venus?` (Round-2 title proposal remains parked for Chief)
  - Description length: `4385` chars
  - Visibility: `Public` (no schedule change)
  - Audience: `not 'Made for Kids'` (`VIDEO_MADE_FOR_KIDS_NOT_MFK` checked)
- Ledger: ran `thumb_ledger.py start T047 --date 2026-11-29` on the existing row (no duplicate row).
- 14-day readback queued: `J4111` (read-only Studio readback after `2026-12-13T15:30:00Z`).
- Spend: £0. No other videos touched.
