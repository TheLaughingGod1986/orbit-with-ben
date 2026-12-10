# J5228 — Round-1 Studio Arm Report (T055, T056, T057)

Date: 9 December 2026  
Worker: `gemini` (Mac mini)  
Authorization: Chief `J5217` (`jobs/reviews/J5217/CHIEF_DECISION.md`, PR #1745 merged) and `AGENTS.md` standing finished-test exception (Ben, 11 Nov 2026).  
Spend: £0. Browser: Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) on CDP `9223` via `cdp_tabs.reuse_page` (`studio_tabs_before=1`, `studio_tabs_after=1`).  
Untouched running tests: `F-jImX5h7ws` (`T054`) and all other running tests were never opened or touched.

## Summary

| Ledger ID | Film | Video | Prior Test | Mode | Arm 1 (A, house — unchanged live) | Arm 2 (B, house — J5217 exact v02) | Armed UTC (expId) | Readback |
|---|---|---|---|---|---|---|---|---|
| `T055` | `004` | `ziKBPJ6FY0U` | `T039` (exp 2, FINISHED) | Thumbnail only, 2 arms | `TOO EARLY?` (`a25ab957`) | `BORN TOO EARLY` (`046e4b80`) | `2026-12-09T00:51:11Z` (exp 3) | `J5229` (2026-12-23) |
| `T056` | compilation (`005` thumbs dir) | `m09jUdwC5hk` | `T037` (exp 2, FINISHED) | Thumbnail only, 2 arms | `THE LAST LIGHT` (`d86457f3`) | `10 TRILLION YEARS` (`840b6d0d`) | `2026-12-09T00:52:06Z` (exp 3) | `J5229` (2026-12-23) |
| `T057` | `007` | `Yk1tLh23rko` | `T025` (exp 2, FINISHED) | Thumbnail only, 2 arms | `CRUSHED FLAT` (`557d2e88`) | `1 SUN, 20 KM` (`1f4d1e4a`) | `2026-12-09T00:52:58Z` (exp 3) | `J5229` (2026-12-23) |

## Pre-write verification (Lesson 8 & finished-test exception)

1. Independently re-hashed all three exact v02 JPEGs on the NAS before upload; all three matched `jobs/reviews/J5217/CHIEF_DECISION.md`:
   - `ziKBPJ6FY0U_B_v02.jpg`: `046e4b803fa72663eff14cb37bd41c83cd938fd5378786a3a3880534e0634f87`
   - `m09jUdwC5hk_B_v02.jpg`: `840b6d0d3089e68b30fdf916a980ccdb4e7c5976ab8fd81cc3ddfbc115dc37a6`
   - `Yk1tLh23rko_B_v02.jpg`: `1f4d1e4afd1c910a9c708af807c0f9b5fc821a77810a2941308f6562ebd83513`
2. Independently verified live `maxresdefault.jpg` SHA-256 on all three videos matched prior live A baselines (`a25ab957...`, `d86457f3...`, `557d2e88...`).
3. Reloaded each video's Studio edit page on CDP `9223` (`UC_esArsDKd3GJvOkeO0DUog`) before any write and confirmed:
   - Exact titles matched records (`JWST Found Galaxies That Shouldn't Exist Yet`, `How Long Will Anything in Space Last?`, `What Happens If You Get Near a Neutron Star or Pulsar?`) with zero hand edits.
   - All three videos were `VIDEO_PRIVACY_PUBLIC` and `not 'Made for Kids'`.
   - Prior tests `T039`, `T037`, and `T025` all read `CREATOR_EXPERIMENT_STATE_FINISHED` (`experimentId: 2`, `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA`, `CREATOR_EXPERIMENT_ARM_1`), with results and report screenshots already recorded in `THUMB_LEDGER.json` (and fresh pre-Continue report text/API/screenshots preserved in `jobs/reviews/J5228/` and NAS `J5228_armed_evidence/`).

## Post-reload verification

After clicking `New test` → `Continue` (under `AGENTS.md`'s standing finished-test exception), selecting **Thumbnail only**, keeping live A in Slot 1, uploading the exact v02 JPEG into Slot 2 (leaving Slot 3 empty), clicking `Set test` and `Save`, each video's Studio edit page was hard-reloaded and verified via `get_creator_videos` API JSON + DOM + `View test report` modal:

- **`T055` (`ziKBPJ6FY0U`, OWB:004):**
  - `experimentId: 3`, `state: CREATOR_EXPERIMENT_STATE_STARTED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `experimentConfiguration: {"hasThumbnails": true, "hasTitles": false}`, `experimentStartTime: 2026-12-09T00:51:11Z`.
  - Modal report verified visually and in text: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (live A `TOO EARLY?` vs B_v02 `BORN TOO EARLY`).
  - Title (`JWST Found Galaxies That Shouldn't Exist Yet`), description (`951` chars), visibility (`Public`), and `not 'Made for Kids'` unchanged.
- **`T056` (`m09jUdwC5hk`, compilation):**
  - `experimentId: 3`, `state: CREATOR_EXPERIMENT_STATE_STARTED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `experimentConfiguration: {"hasThumbnails": true, "hasTitles": false}`, `experimentStartTime: 2026-12-09T00:52:06Z`.
  - Modal report verified visually and in text: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (live A `THE LAST LIGHT` vs B_v02 `10 TRILLION YEARS`).
  - Title (`How Long Will Anything in Space Last?`), description (`3452` chars), visibility (`Public`), and `not 'Made for Kids'` unchanged. (`005_The-Last-Star-In-The-Universe/status.json` tracks `REXYxuLOBoI` / `T043` and was left untouched.)
- **`T057` (`Yk1tLh23rko`, OWB:007):**
  - `experimentId: 3`, `state: CREATOR_EXPERIMENT_STATE_STARTED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `experimentConfiguration: {"hasThumbnails": true, "hasTitles": false}`, `experimentStartTime: 2026-12-09T00:52:58Z`.
  - Modal report verified visually and in text: `Thumbnail only / A/B test report / Test running… / Estimated time remaining: 13 days 23 hours…` (live A `CRUSHED FLAT` vs B_v02 `1 SUN, 20 KM`).
  - Title (`What Happens If You Get Near a Neutron Star or Pulsar?`), description (`901` chars), visibility (`Public`), and `not 'Made for Kids'` unchanged.

## Ledger, readback & next steps

- Recorded via `scripts/thumb_ledger.py add` + `scripts/thumb_ledger.py start` (auto-assigned `T055`, `T056`, `T057`, maker `house`, zero existing rows `T001`–`T054` modified or removed).
- 14-day readback queued as **`J5229`** (check after `2026-12-23T02:00:00Z`), carrying `J5217`'s watch point: if Round 1 also ends `NOT_ENOUGH_DATA`, park for Chief to decide on a direct single-thumbnail swap instead of a fourth test.
- Round 2 (title-only `DECISION.md` titles) remains parked until Round 1 has a result.
- NAS screenshot archive: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-12/J5228_armed_evidence/` (9 PNGs hashed in `EVIDENCE.json`; zero media in git).
