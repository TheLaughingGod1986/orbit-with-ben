# J4111 — 14-Day Studio Readback Report (T047 on OWB:023 `VBaYRPp85Sw`)

- **Date:** 13 December 2026
- **Worker:** `gemini` (specialist worker on Mac mini; read-only; £0 / 0 credits; zero YouTube writes)
- **Film / Video:** OWB:023 — *What Happened to Venus?* (`VBaYRPp85Sw`)
- **Channel verified:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) via `cdp_tabs.reuse_page` on CDP `9223` (no duplicate Studio tab opened)
- **Prior arm job:** `J4082` (`jobs/reviews/J4082/REPORT.md`, armed `2026-11-29T14:34:07Z`)

## Observed Experiment Result (Read-Only)

- **Test ID / Experiment ID:** `T047` / `experimentId: 3` (Thumbnail only: `hasThumbnails: true`, `hasTitles: false`; 2 arms: `CREATOR_EXPERIMENT_ARM_COUNT_2`)
- **State:** `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
- **Window:** `2026-11-29T14:34:07Z` (`1795962847`) to `2026-12-13T15:32:25Z` (`1797175945`)
  - Studio modal display: `Test finished. Ran from 29 November 2026 at 14:34 to 13 December 2026 at 15:32.`
- **Result State:** `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA` — `"Not enough impressions to declare a winner"`
- **Winner Arm:** `CREATOR_EXPERIMENT_ARM_UNSPECIFIED` (`winner: "draw"` in `THUMB_LEDGER.json`)
- **Selected / Retained Arm:** `CREATOR_EXPERIMENT_ARM_1` (Arm 1 / Option A `MELTS LEAD` — `"Now visible to all viewers"`)
- **Watch-Time Shares:**
  - Arm 1 (`a`, `house`, `MELTS LEAD`, live baseline SHA-256 `2d0de6a45f8663c1d707aaa0b936d84d4f8c6ef115db29d977b20e565ee9f049`): `—` (`wt_a: null`)
  - Arm 2 (`b`, `gemini`, `VENUS LOST WATER`, approved `VBaYRPp85Sw_B_v02.jpg` SHA-256 `3780b5498266921d59c987223f31a5e9a32fd7dd36b5ccad600a286ffcabaa14`): `—` (`wt_b: null`)
  - Variant CTR / experiment impressions: not displayed (`null`).

## Unchanged Live Metadata & Read-Only Verification

- **Title:** `What Happened to Venus?` (unchanged; Round-2 title proposal `Why Is Venus So Hot? (Earth's Twin Explained)` remains parked for Chief)
- **Description length:** `4385` chars (unchanged)
- **Privacy:** `VIDEO_PRIVACY_PUBLIC` (unchanged)
- **Audience:** Not Made for Kids (`VIDEO_MADE_FOR_KIDS_NOT_MFK` checked)
- **Live `maxresdefault.jpg`:** `230,844` bytes, SHA-256 `2d0de6a45f8663c1d707aaa0b936d84d4f8c6ef115db29d977b20e565ee9f049` (byte-identical to Arm 1 baseline)
- **Read-only guard:** `Save` button confirmed disabled (`saveDisabled: true`). Opened `Options` → `View test report` only, captured exact modal text and screenshot, and dismissed with `Done` (no `New test`, no `Set this option`, no `Save`, no thumbnail/title/metadata edits).
- **Post-reload verification:** Reloaded `https://studio.youtube.com/video/VBaYRPp85Sw/edit` and confirmed `experimentId: 3`, `state: CREATOR_EXPERIMENT_STATE_FINISHED`, `finishedReason: CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`, `selectedArm: CREATOR_EXPERIMENT_ARM_1`, `resultState: CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA`, `winnerArm: CREATOR_EXPERIMENT_ARM_UNSPECIFIED` preserved (`resultsDisplayed` flipped `false` → `true` upon viewing the finished report modal).

## Ledger Update & `thumb_ledger.py verdict`

Updated `05_Analytics/tests/THUMB_LEDGER.json` row `T047` via `python3 scripts/thumb_ledger.py result T047 --winner draw --read 2026-12-13`, enriched with exact `wt_a: null`, `wt_b: null`, `winner_arm`, `selected_arm`, `result_state`, `finished_reason`, `experiment_id`, and UTC timestamps.

Exact `python3 scripts/thumb_ledger.py verdict` output:

```text
ben: won 0 of 0 decided tests (0%), 1 draws
codex: won 0 of 0 decided tests (0%), 14 draws
cursor: won 0 of 0 decided tests (0%), 6 draws
gemini: won 0 of 0 decided tests (0%), 17 draws
house: won 0 of 0 decided tests (0%), 32 draws
unknown: won 0 of 0 decided tests (0%), 6 draws
15 test(s) still running
CALL: no default yet (needs 4+ decided tests and 75% wins); keep testing every new design as B
```

## Preserved Evidence

- Repo (text/JSON only; no media in git):
  - `jobs/reviews/J4111/REPORT.md`
  - `jobs/reviews/J4111/VBaYRPp85Sw_T047_readback_report.txt`
  - `jobs/reviews/J4111/VBaYRPp85Sw_T047_readback_api.json`
  - `jobs/reviews/J4111/EVIDENCE.json`
- Non-git screenshots & live thumbnail on Mac mini (`/Users/benjaminoats/_desk/jobs/J4111/`, hashes in `EVIDENCE.json`):
  - `01_edit_page_20261213T153848Z.png`
  - `02_thumb_section_20261213T153938Z.png`
  - `03_t047_report_modal_20261213T154105Z.png`
  - `live_maxresdefault.jpg`
