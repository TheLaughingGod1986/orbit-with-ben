# J6300 — Studio Arm & Hard-Reload Readback Report (020 Jupiter `T060`, 019 Andromeda `T061`)

Date: 17 December 2026  
Worker: `gemini` (Mac mini)  
Authorization:
- Exact v02 B KEEP PASS: Chief PASS 17 Dec 2026 (`J6109`, PRs #2069/#2070).
- Standing finished-test exception (`AGENTS.md`, Ben 11 Nov 2026): explicitly authorised for finished `T030` (exp 4) and finished `T031` (exp 2) in J6300 reopen (`f230b40347`) after PR #2071 (`a994b3976b`) landed their fresh Studio readbacks and NAS finished-report screenshots on `main`.

Browser: Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) on CDP `9223` via `cdp_tabs.reuse_page` (`tabs_before=2`, `tabs_after=2`, zero new tabs).  
Spend: **£0**.

## Summary

| Ledger ID | Film | Video | Prior Test | Mode | Arm 1 (A, house — unchanged live) | Arm 2 (B, gemini — J6109 exact v02) | Armed UTC (expId) | Readback |
|---|---|---|---|---|---|---|---|---|
| `T060` | `020` Jupiter | `-jmMROGoZCM` | `T030` (exp 4, FINISHED) | Thumbnail only, 2 arms | `NO FLOOR?` (`b2240551`) | `GALILEO'S LAST MINUTES` (`ec5c7a25`) | `2026-12-17T20:21:45Z` (exp 5) | `J6302` (`2026-12-31`) |
| `T061` | `019` Andromeda | `ojk-dfOpAmw` | `T031` (exp 2, FINISHED) | Thumbnail only, 2 arms | `THIS IS ANDROMEDA` (`0235611a`) | `NIGHT SKY REWRITES` (`fee26c5f`) | `2026-12-17T20:22:46Z` (exp 3) | `J6302` (`2026-12-31`) |

## Pre-write Verification (Lesson 8 & Standing Finished-Test Exception)

1. Re-hashed all four NAS image files before any Studio click; all matched `THUMB_LEDGER.json` and `J6109`:
   - `T060` live A (`maxresdefault.jpg` live fetch & NAS copy): `b224055115892542042c0faf39a399bef5d7e9a790393c8d31836d95c4f5b816`
   - `T060` v02 B (`020_jupiter_B_J6108_v02.jpg`): `ec5c7a256b6aa0614207e5fde757534be11947a58bc6eb6a66653c83c376ecde`
   - `T061` live A (`maxresdefault.jpg` live fetch & NAS copy): `0235611ad8245af815b0e777c01069a188530793c22e3ed5cb2ad3600fd60b90`
   - `T061` v02 B (`019_andromeda_B_J6108_v02.jpg`): `fee26c5fd4f6fce69cc899a13c0ce6ac05616a2ab6076a1580bad1e06af52aad`
2. Reloaded each video's Studio edit page on CDP `9223` (`UC_esArsDKd3GJvOkeO0DUog`) before any write and confirmed:
   - Exact live titles (`Why You Can't Stand On Jupiter`, `What Happens During the Milky Way Andromeda Collision?`), description lengths (`1251`, `731`), `VIDEO_PRIVACY_PUBLIC`, and `not Made for Kids` matched records with zero hand edits.
   - Prior experiments `T030` (exp 4) and `T031` (exp 2) both read `CREATOR_EXPERIMENT_STATE_FINISHED` (not running), with their preserved report screenshots and API JSONs already merged in PR #2071.

## Post-Reload Verification

For each video: clicked `View test report` → `New test` → `Continue` under the standing finished-test exception, confirmed prior experiment cleared (`CREATOR_EXPERIMENT_STATE_DELETED`), opened `Options` → `Experiments` → `A/B test`, confirmed **Thumbnail only** mode, left live A untouched in Slot 1, uploaded the exact J6109-PASSed v02 JPEG into Slot 2 (Slot 3 empty), clicked `Set test` and `Save`, then hard-reloaded the edit page and verified via `get_creator_videos` API JSON, DOM, and visual inspection of the `View test report` modal screenshot:

- **`T060` (`-jmMROGoZCM`, OWB:020 Jupiter):**
  - `experimentId: 5`, `state: CREATOR_EXPERIMENT_STATE_STARTED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `experimentConfiguration: {"hasThumbnails": true, "hasTitles": false}`, `experimentStartTime: 2026-12-17T20:21:45Z`.
  - Reloaded at `2026-12-17T20:21:51Z`; modal verified visually and in text: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (Arm 1 live A `NO FLOOR?` vs Arm 2 v02 B `GALILEO'S LAST MINUTES`).
  - Title (`Why You Can't Stand On Jupiter`), description (`1251` chars), visibility (`Public`), and `not Made for Kids` unchanged.
- **`T061` (`ojk-dfOpAmw`, OWB:019 Andromeda):**
  - `experimentId: 3`, `state: CREATOR_EXPERIMENT_STATE_STARTED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `experimentConfiguration: {"hasThumbnails": true, "hasTitles": false}`, `experimentStartTime: 2026-12-17T20:22:46Z`.
  - Reloaded at `2026-12-17T20:22:51Z`; modal verified visually and in text: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (Arm 1 live A `THIS IS ANDROMEDA` vs Arm 2 v02 B `NIGHT SKY REWRITES`).
  - Title (`What Happens During the Milky Way Andromeda Collision?`), description (`731` chars), visibility (`Public`), and `not Made for Kids` unchanged.

## Ledger, Status & Follow-up

- Ran `scripts/thumb_ledger.py start T060 --date 2026-12-17` and `start T061 --date 2026-12-17` and recorded armed experiment metadata on `T060` and `T061` only (zero existing rows `T001`–`T059` modified).
- Updated `02_Video-Projects/019_Andromeda-Milky-Way-Collision/status.json`, `02_Video-Projects/020_What-Would-You-See-If-You-Fell-Into-Jupiter/status.json`, and `STATUS.md`.
- Queued 14-day readback job **`J6302`** (`check_at: 2026-12-31T22:00:00Z`, `release-at-time`).
- NAS screenshot archive (6 PNGs hashed in `ARM_EVIDENCE.json`; zero media in git): `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/020_What-Would-You-See-If-You-Fell-Into-Jupiter/08_Thumbnails/repackage_2026-12/J6300_armed_evidence/`.
