# J4115 — 14-Day Studio Readback Report (T049 on OWB:022 `h8HGfyShEHI`)

- **Date:** 13 December 2026
- **Worker:** `gemini` (specialist worker on Mac mini; read-only; £0 / 0 credits; zero YouTube writes)
- **Film / Video:** OWB:022 — *Is the Sun Getting Brighter?* (`h8HGfyShEHI`)
- **Channel verified:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) via `cdp_tabs.reuse_page` on CDP `9223` (no duplicate Studio tab opened)
- **Prior arm job:** `J4084` (`jobs/reviews/J4084/REPORT.md`, armed `2026-11-29T15:13:56Z`)

## Observed Experiment Result (Read-Only)

- **Test ID / Experiment ID:** `T049` / `experimentId: 3` (Thumbnail only: `hasThumbnails: true`, `hasTitles: false`; 2 arms: `CREATOR_EXPERIMENT_ARM_COUNT_2`)
- **State:** `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
- **Window:** `2026-11-29T15:13:56Z` (`1795965236`) to `2026-12-13T15:27:21Z` (`1797175641`)
  - Studio modal display: `Test finished. Ran from 29 November 2026 at 15:13 to 13 December 2026 at 15:27.`
- **Result State:** `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA` — `"Not enough impressions to declare a winner"`
- **Winner Arm:** `CREATOR_EXPERIMENT_ARM_UNSPECIFIED` (`winner: "draw"` in `THUMB_LEDGER.json`)
- **Selected / Retained Arm:** `CREATOR_EXPERIMENT_ARM_1` (Arm 1 / Option A `BURNING HARDER` — `"Now visible to all viewers"`)
- **Watch-Time Shares:**
  - Arm 1 (`a`, `house`, `BURNING HARDER`, live baseline SHA-256 `bfe57f174500b201ca8cc6159807998c1d4490310ee5e2ae22b48eae626c5893`): `—` (`wt_a: null`)
  - Arm 2 (`b`, `gemini`, `LESS FUEL, HOTTER`, approved `h8HGfyShEHI_B_v02.jpg` SHA-256 `93102b507fd6becb694a2750d24c8feb3ffa65878fdae60e5020c436371ca83b`): `—` (`wt_b: null`)
  - Variant CTR / experiment impressions: not displayed (`null`).

## Unchanged Live Metadata & Read-Only Verification

- **Title:** `Is the Sun Getting Brighter?` (unchanged; Round-2 title proposal `Why the Sun Gets Brighter as It Runs Out of Fuel` remains parked for Chief)
- **Description length:** `3958` chars, SHA-256 `79b42ae393f54129ed735fc836210b54b09415441b9ee1d0d814439a4a767780` (byte-identical to J4084)
- **Privacy:** `VIDEO_PRIVACY_PUBLIC` (unchanged)
- **Audience:** Not Made for Kids (`VIDEO_MADE_FOR_KIDS_NOT_MFK` checked; `VIDEO_TARGETED_AUDIENCE_ALL`)
- **Live `maxresdefault.jpg`:** `129,039` bytes, SHA-256 `bfe57f174500b201ca8cc6159807998c1d4490310ee5e2ae22b48eae626c5893` (byte-identical to Arm 1 baseline, verified before and after viewing modal)
- **Read-only guard:** `Save` button confirmed disabled (`saveDisabled: true`). Opened `Options` → `View test report` only, captured exact modal text and screenshot, and dismissed with `Done` (no `New test`, no `Set this option`, no `Save`, no thumbnail/title/metadata edits).
- **Post-reload verification:** Reloaded `https://studio.youtube.com/video/h8HGfyShEHI/edit` at `2026-12-13T16:15:19Z` and confirmed `saveDisabled: true`, `notMfkChecked: true`, title `Is the Sun Getting Brighter?`, description length `3958` (SHA-256 `79b42ae393f54129ed735fc836210b54b09415441b9ee1d0d814439a4a767780`), thumbnail editor still showing `Results ready`, and live `maxresdefault.jpg` unchanged (`129,039` bytes, SHA-256 `bfe57f174500b201ca8cc6159807998c1d4490310ee5e2ae22b48eae626c5893`).

## Ledger Update & `thumb_ledger.py verdict`

Updated `05_Analytics/tests/THUMB_LEDGER.json` row `T049` via `python3 scripts/thumb_ledger.py result T049 --winner draw --read 2026-12-13`, enriched with exact `wt_a: null`, `wt_b: null`, `winner_arm`, `selected_arm`, `result_state`, `finished_reason`, `experiment_id`, and UTC timestamps.

Exact `python3 scripts/thumb_ledger.py verdict` output (against `origin/main` before PRs #1975 / #1977 merge):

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
  - `jobs/reviews/J4115/REPORT.md`
  - `jobs/reviews/J4115/h8HGfyShEHI_T049_readback_report.txt`
  - `jobs/reviews/J4115/h8HGfyShEHI_T049_readback_api.json`
  - `jobs/reviews/J4115/EVIDENCE.json`
- Non-git screenshots & live thumbnail on Mac mini (`/Users/benjaminoats/_desk/jobs/J4115/`, hashes in `EVIDENCE.json`):
  - `01_edit_page_20261213T161241Z.png`
  - `02_thumb_section_20261213T161243Z.png`
  - `03_t049_report_modal_20261213T161511Z.png`
  - `live_maxresdefault.jpg`
