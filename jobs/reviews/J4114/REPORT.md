# J4114 — 14-Day Studio Readback Report (T048 on OWB:021 `55AEQwvs36g`)

- **Date:** 13 December 2026
- **Worker:** `gemini` (specialist worker on Mac mini; read-only; £0 / 0 credits; zero YouTube writes)
- **Film / Video:** OWB:021 — *How Long Do Saturn's Rings Have Left?* (`55AEQwvs36g`)
- **Channel verified:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) via `cdp_tabs.reuse_page` on CDP `9223` (no duplicate Studio tab opened)
- **Prior arm job:** `J4083` (`jobs/reviews/J4083/REPORT.md`, armed `2026-11-29T15:00:51Z`)

## Observed Experiment Result (Read-Only)

- **Test ID / Experiment ID:** `T048` / `experimentId: 4` (Thumbnail only: `hasThumbnails: true`, `hasTitles: false`; 2 arms: `CREATOR_EXPERIMENT_ARM_COUNT_2`)
- **State:** `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
- **Window:** `2026-11-29T15:00:51Z` (`1795964451`) to `2026-12-13T15:34:01Z` (`1797176041`)
  - Studio modal display: `Test finished. Ran from 29 November 2026 at 15:00 to 13 December 2026 at 15:34.`
- **Result State:** `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA` — `"Not enough impressions to declare a winner"`
- **Winner Arm:** `CREATOR_EXPERIMENT_ARM_UNSPECIFIED` (`winner: "draw"` in `THUMB_LEDGER.json`)
- **Selected / Retained Arm:** `CREATOR_EXPERIMENT_ARM_1` (Arm 1 / Option A `HOW LONG?` — `"Now visible to all viewers"`)
- **Watch-Time Shares:**
  - Arm 1 (`a`, `house`, `HOW LONG?`, live baseline SHA-256 `a24c0fc2c4aad79ecb6d70292cd918e9a89014387e13303ed9caf2f4d6a933e8`): `—` (`wt_a: null`)
  - Arm 2 (`b`, `gemini`, `RING RAIN`, approved `55AEQwvs36g_B_v02.jpg` SHA-256 `95b994c154a715bae476ede38943de6676cc56d137e97e318f3cab95acf3cd2d`): `—` (`wt_b: null`)
  - Variant CTR / experiment impressions: not displayed (`null`).

## Unchanged Live Metadata & Read-Only Verification

- **Title:** `How Long Do Saturn's Rings Have Left?` (unchanged; Round-2 title proposal `How Long Until Saturn Has No Rings?` remains parked for Chief)
- **Description length:** `2726` chars (unchanged vs J4083)
- **Privacy:** `VIDEO_PRIVACY_PUBLIC` (unchanged)
- **Audience:** Not Made for Kids (`VIDEO_MADE_FOR_KIDS_NOT_MFK` checked)
- **Live `maxresdefault.jpg`:** `119,854` bytes, SHA-256 `a24c0fc2c4aad79ecb6d70292cd918e9a89014387e13303ed9caf2f4d6a933e8` (byte-identical to Arm 1 baseline, verified before and after viewing modal)
- **Read-only guard:** `Save` button confirmed disabled (`saveDisabled: true`). Opened `Options` → `View test report` only, captured exact modal text and screenshot, and dismissed with `Done` (no `New test`, no `Set this option`, no `Save`, no thumbnail/title/metadata edits).
- **Post-reload verification:** Reloaded `https://studio.youtube.com/video/55AEQwvs36g/edit` at `2026-12-13T16:07:28Z` and confirmed `saveDisabled: true`, `notMfkChecked: true`, title `How Long Do Saturn's Rings Have Left?`, description length `2726`, thumbnail editor still showing `Results ready`, and live `maxresdefault.jpg` unchanged (`119,854` bytes, SHA-256 `a24c0fc2c4aad79ecb6d70292cd918e9a89014387e13303ed9caf2f4d6a933e8`).

## Ledger Update & `thumb_ledger.py verdict`

Updated `05_Analytics/tests/THUMB_LEDGER.json` row `T048` via `python3 scripts/thumb_ledger.py result T048 --winner draw --read 2026-12-13`, enriched with exact `wt_a: null`, `wt_b: null`, `winner_arm`, `selected_arm`, `result_state`, `finished_reason`, `experiment_id`, and UTC timestamps.

Exact `python3 scripts/thumb_ledger.py verdict` output (against `origin/main` before PR #1975 merges):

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
  - `jobs/reviews/J4114/REPORT.md`
  - `jobs/reviews/J4114/55AEQwvs36g_T048_readback_report.txt`
  - `jobs/reviews/J4114/55AEQwvs36g_T048_readback_api.json`
  - `jobs/reviews/J4114/EVIDENCE.json`
- Non-git screenshots & live thumbnail on Mac mini (`/Users/benjaminoats/_desk/jobs/J4114/`, hashes in `EVIDENCE.json`):
  - `01_edit_page_20261213T160338Z.png`
  - `02_thumb_section_20261213T160340Z.png`
  - `03_t048_report_modal_20261213T160505Z.png`
  - `live_maxresdefault.jpg`
