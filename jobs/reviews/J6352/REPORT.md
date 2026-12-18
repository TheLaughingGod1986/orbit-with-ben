# J6352 — Studio Thumbnail Test Readbacks (T021, T054, T010)

- **Date:** 18 December 2026
- **Worker:** `gemini` (specialist worker on Mac mini; read-only on YouTube; £0 / 0 credits; no thumbnail, title, description, or privacy changes; no new test started)
- **Channel verified:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) via `cdp_tabs.reuse_page` on CDP `9223` (reused single `studio.youtube.com` tab; no duplicate tabs opened)

## Summary

| Test ID | Film | Video | Studio State | Run Window (UTC) | Result | Retained / Active Arm | Ledger Action |
|---|---|---|---|---|---|---|---|
| **T021** | OWB:031 | `G5uMANXHtNU` | `FINISHED` (`COMPLETED`) | `2026-12-02T18:00:13Z` → `2026-12-16T18:01:13Z` | `NOT_ENOUGH_DATA` (`"Not enough impressions to declare a winner"`, 14 views during test period; watch-time shares `—` / `null` across all 3 arms) | Arm 1 (`COMPASS REVERSED`, `"Now visible to all viewers"`) | Marked `done`, `winner: "draw"` |
| **T054** | OWB:028 | `F-jImX5h7ws` | `FINISHED` (`COMPLETED`) | `2026-11-29T18:00:18Z` → `2026-12-13T18:14:42Z` | `NOT_ENOUGH_DATA` (`"Not enough impressions to declare a winner"`, 7 views during test period; watch-time shares `—` / `null` across all 3 arms) | Arm 1 (`STAR VISITOR`, `"Now visible to all viewers"`) | Marked `done`, `winner: "draw"` |
| **T010** | OWB:029 | `vP1BbqZ_dnM` | `INITIALIZED` (`NOT_PUBLIC`) | Not started yet (video Private, scheduled `2026-12-30T18:00:00Z`) | `"Test hasn't started yet"` / `"Your test will start once your video is eligible"` | Armed 3-arm test untouched | Left `running` (`result: null`, `readBack: "2027-01-13"`) |

---

## 1. T021 — OWB:031 *What Happens When Earth's Magnetic Field Flips? (183 Times So Far)* (`G5uMANXHtNU`)

- **Experiment:** `experimentId: 1`, thumbnail-only (`hasThumbnails: true`, `hasTitles: false`), 3 arms (`CREATOR_EXPERIMENT_ARM_COUNT_3`)
- **State:** `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
- **Window:** `2026-12-02T18:00:13Z` (`1796234413`) to `2026-12-16T18:01:13Z` (`1797444073`)
  - Studio modal: `Test finished. Ran from 2 December 2026 at 18:00 to 16 December 2026 at 18:01.`
  - vidIQ badge in modal header: `14 views during test period`
- **Result:** `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA` — `"Not enough impressions to declare a winner"` (`winnerArm: CREATOR_EXPERIMENT_ARM_UNSPECIFIED`, recorded as `winner: "draw"`)
- **Selected / Retained Arm:** `CREATOR_EXPERIMENT_ARM_1` — Arm 1 (`COMPASS REVERSED`, `031_A_compass_v03.jpg`, `codex`, `"Now visible to all viewers"`)
- **Watch-time shares / CTR / impressions:**
  - Arm 1 (`a`, `codex`, `COMPASS REVERSED`): `—` (`wt_a: null`)
  - Arm 2 (`b`, `codex`, aurora no-text `031_B_real_v04.jpg`): `—` (`wt_b: null`)
  - Arm 3 (`c`, `codex`, `GLOBAL AURORAS` `031_C_bright_v03.jpg`): `—` (`wt_c: null`)
  - Studio showed no variant CTR or experiment impressions.
- **Unchanged live metadata:**
  - Title: `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`
  - Privacy: `VIDEO_PRIVACY_PUBLIC`; Audience: `VIDEO_TARGETED_AUDIENCE_ALL`
  - Description length: `4711` chars, SHA-256 `fe33f611bacbc84f788ceb4cdd7c924607c2076a96539ae2a8ed19568259c61e`
  - Live `maxresdefault.jpg`: `348,201` bytes, SHA-256 `872a87361522793a25ff985af7a5178c5dfcfb695cb358807d628d3e7822bb22`
  - `Save` button confirmed disabled (`save_button_disabled: true`). Note: opening the finished A/B test report modal for the first time causes Studio itself to acknowledge `resultsDisplayed: true`; modal dismissed with `Done` (never pressed `New test` or `Set this option`).

## 2. T054 — OWB:028 *What Happens When a Star Enters Our Solar System?* (`F-jImX5h7ws`)

- **Experiment:** `experimentId: 1`, thumbnail-only (`hasThumbnails: true`, `hasTitles: false`), 3 arms (`CREATOR_EXPERIMENT_ARM_COUNT_3`)
- **State:** `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
- **Window:** `2026-11-29T18:00:18Z` (`1795975218`) to `2026-12-13T18:14:42Z` (`1797185682`)
  - Studio modal: `Test finished. Ran from 29 November 2026 at 18:00 to 13 December 2026 at 18:14.`
  - vidIQ badge in modal header: `7 views during test period`
- **Result:** `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA` — `"Not enough impressions to declare a winner"` (`winnerArm: CREATOR_EXPERIMENT_ARM_UNSPECIFIED`, recorded as `winner: "draw"`)
- **Selected / Retained Arm:** `CREATOR_EXPERIMENT_ARM_1` — Arm 1 (`STAR VISITOR`, `gliese_thumb_A.jpg`, `house`, `"Now visible to all viewers"`)
- **Watch-time shares / CTR / impressions:**
  - Arm 1 (`a`, `house`, `STAR VISITOR`): `—` (`wt_a: null`)
  - Arm 2 (`b`, `house`, `COMET NUDGE`): `—` (`wt_b: null`)
  - Arm 3 (`c`, `house`, `SUN'S NEIGHBOUR`): `—` (`wt_c: null`)
  - Studio showed no variant CTR or experiment impressions.
- **Unchanged live metadata:**
  - Title: `What Happens When a Star Enters Our Solar System?`
  - Privacy: `VIDEO_PRIVACY_PUBLIC`; Audience: `VIDEO_TARGETED_AUDIENCE_ALL`
  - Description length: `2161` chars, SHA-256 `bc48a380efc98452f4577af700de066f608ee768cb8023d1a82129884893f549`
  - Live `maxresdefault.jpg`: `226,452` bytes, SHA-256 `a2f332195f94da6f2b0ee5fbcdbc5af778215f63cc1080482372d200b9035a04`
  - `Save` button confirmed disabled (`save_button_disabled: true`); modal dismissed with `Done` (never pressed `New test` or `Set this option`).

## 3. T010 — OWB:029 *Betelgeuse Supernova: How Long Does It Have Left?* (`vP1BbqZ_dnM`)

- **Experiment:** `experimentId: 1`, thumbnail-only (`hasThumbnails: true`, `hasTitles: false`), 3 arms (`CREATOR_EXPERIMENT_ARM_COUNT_3`)
- **State:** `CREATOR_EXPERIMENT_STATE_INITIALIZED` (`CREATOR_EXPERIMENT_FINISHED_REASON_UNSPECIFIED`, `selectedArm: CREATOR_EXPERIMENT_ARM_UNSPECIFIED`)
- **Ineligibility reason:** `CREATOR_EXPERIMENT_INELIGIBILITY_REASON_TYPE_NOT_PUBLIC`
  - Thumbnail tile shows `Ineligible (?)`.
  - Studio modal: `Test hasn't started yet` / `Your test will start once your video is eligible`.
  - Arms verified armed: Arm 1 `BRIGHT AS MOON` (`betelgeuse_thumb_A.jpg`), Arm 2 `PAST MARS` (`betelgeuse_thumb_B.jpg`), Arm 3 `IT WAS DUST` (`betelgeuse_thumb_C.jpg`), all watch-time share `—`.
- **Why not finished:** `vP1BbqZ_dnM` is `VIDEO_PRIVACY_PRIVATE`, scheduled for `2026-12-30T18:00:00Z` (`scheduledTimeSeconds: 1798653600`, moved from 23 Dec in `J6155`). The test will start automatically when the video goes public on 30 Dec 2026 and finish ~14 days later around `2027-01-13`.
- **Action taken:** Left untouched in Studio (`Save` disabled; modal dismissed with `Done`) and left `status: "running"`, `result: null` in `05_Analytics/tests/THUMB_LEDGER.json` per J6352 step 3 (`film: "029"` and `readBack: "2027-01-13"` recorded in metadata so future audits do not misclassify it as overdue).

---

## Ledger Update & `thumb_ledger.py verdict`

Recorded `T021` and `T054` via `python3 scripts/thumb_ledger.py result <id> --winner draw --read 2026-12-18` and enriched both entries with exact API/modal metadata (`wt_a/wt_b/wt_c: null`, timestamps, `result_state`, `selected_arm`, evidence paths). Left `T010` running with updated `film`, `experiment_state`, `readBack`, and `note`.

Exact `python3 scripts/thumb_ledger.py verdict` output:

```text
ben: won 0 of 0 decided tests (0%), 1 draws
codex: won 0 of 0 decided tests (0%), 16 draws
cursor: won 0 of 0 decided tests (0%), 8 draws
gemini: won 0 of 0 decided tests (0%), 19 draws
house: won 0 of 0 decided tests (0%), 36 draws
unknown: won 0 of 0 decided tests (0%), 8 draws
9 test(s) still running
CALL: no default yet (needs 4+ decided tests and 75% wins); keep testing every new design as B
```

## Preserved Evidence

- Repo (text/JSON only; no media in git):
  - `jobs/reviews/J6352/REPORT.md`
  - `jobs/reviews/J6352/T021_G5uMANXHtNU_readback_api.json`
  - `jobs/reviews/J6352/T054_F-jImX5h7ws_readback_api.json`
  - `jobs/reviews/J6352/T010_vP1BbqZ_dnM_readback_api.json`
  - `jobs/reviews/J6352/EVIDENCE.json`
- Non-git screenshots and live thumbnails on Mac mini (`/Users/benjaminoats/_desk/jobs/J6352/`, SHA-256 hashes in `EVIDENCE.json`):
  - `T021_G5uMANXHtNU_01_edit_20261218T100345Z.png`, `T021_G5uMANXHtNU_02_thumb_20261218T100345Z.png`, `T021_G5uMANXHtNU_03_report_modal_20261218T100613Z.png`, `T021_G5uMANXHtNU_live_maxresdefault.jpg`
  - `T054_F-jImX5h7ws_01_edit_20261218T100412Z.png`, `T054_F-jImX5h7ws_02_thumb_20261218T100412Z.png`, `T054_F-jImX5h7ws_03_report_modal_20261218T100643Z.png`, `T054_F-jImX5h7ws_live_maxresdefault.jpg`
  - `T010_vP1BbqZ_dnM_01_edit_20261218T100438Z.png`, `T010_vP1BbqZ_dnM_02_thumb_20261218T100438Z.png`, `T010_vP1BbqZ_dnM_03_report_modal_20261218T100744Z.png`
