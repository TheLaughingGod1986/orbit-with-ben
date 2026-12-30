# J7487 — Finished Studio Readback Report (T045 on OWB:064 `7WOH8YGkPgU`)

- **Date:** 30 December 2026
- **Worker:** `gemini` (specialist worker on Mac mini; read-only; £0 / 0 credits; zero YouTube writes)
- **Film / Video:** OWB:064 — *Solar System Explained: Every Planet in 12 Minutes* (`7WOH8YGkPgU`)
- **Channel verified:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`, confirmed via `ytcfg.get('CHANNEL_ID')` and `get_creator_videos` `channelId`) via `cdp_tabs.reuse_page` on CDP `9223` under `~/_desk/locks/studio-9223.lock` (no duplicate Studio tab opened)
- **Prior jobs:** Armed in `J4359` (`jobs/readbacks/J4359.json`, 1 Dec 2026); 14-day check in `J6916` (`jobs/reviews/J6916/2026-12-30_14d_readout.md`, still `CREATOR_EXPERIMENT_STATE_STARTED` at `2026-12-30T18:15:49Z`)

## Observed Experiment Result (Read-Only)

- **Test ID / Experiment ID:** `T045` / `experimentId: 1` (Thumbnail only: `hasThumbnails: true`, `hasTitles: false`; 3 arms: `CREATOR_EXPERIMENT_ARM_COUNT_3`)
- **State:** `CREATOR_EXPERIMENT_STATE_FINISHED` (`CREATOR_EXPERIMENT_FINISHED_REASON_COMPLETED`)
- **Window:** `2026-12-16T18:00:10Z` (`1797444010`) to `2026-12-30T18:19:39Z` (`1798654779`) — closed 19m 29s past its nominal 14-day window (3m 50s after J6916's `18:15:49Z` check)
  - Studio modal display: `Test finished. Ran from 16 December 2026 at 18:00 to 30 December 2026 at 18:19.`
- **Views during test period:** `24 views during test period`
- **Result State:** `CREATOR_EXPERIMENT_RESULT_STATE_NOT_ENOUGH_DATA` — `"Not enough impressions to declare a winner"`
- **Winner Arm:** `CREATOR_EXPERIMENT_ARM_UNSPECIFIED` (`winner: "draw"` in `THUMB_LEDGER.json`)
- **Selected / Retained Arm:** `CREATOR_EXPERIMENT_ARM_1` (Arm 1 / Option A `8 EXTREME WORLDS` — `"Now visible to all viewers"`, visually verified in report modal and live `maxresdefault.jpg`)
- **Watch-Time Shares:**
  - Arm 1 (`a`, `gemini`, `8 EXTREME WORLDS`, `064_thumb_A_extreme_worlds_v02.jpg` SHA-256 `bc1b60dbacf405e9ef2c2bf169f5442cea1e5312dd56ceade96560c73fb2e393`): `—` (`wt_a: null`)
  - Arm 2 (`b`, `gemini`, `464°C / -224°C`, `064_thumb_B_venus_uranus_v02.jpg` SHA-256 `29ea71dab31ab13efa723d5257856324be02a91e96f1aaa47783f3a395b34c75`): `—` (`wt_b: null`)
  - Arm 3 (`c`, `gemini`, `REAL NASA PHOTOS`, `064_thumb_C_real_nasa_saturn_v02.jpg` SHA-256 `4ec5544c4fd9a7e9338bb207be936c90ec2d0683eb307e45d3224aa7458903f1`): `—` (`wt_c: null`)
  - Variant CTR / experiment impressions: not displayed (`null`).

## Unchanged Live Metadata & Read-Only Verification

- **Title:** `Solar System Explained: Every Planet in 12 Minutes` (unchanged)
- **Description length:** `3908` chars, SHA-256 `4a96aa6f90e8bc6c9a4e057aef37abca3c6c9341cd104b5f10f89d072b05517d` (byte-identical to J6916, before and after)
- **Privacy:** `VIDEO_PRIVACY_PUBLIC` (unchanged)
- **Audience:** Not Made for Kids (`VIDEO_MADE_FOR_KIDS_NOT_MFK` checked)
- **Live `maxresdefault.jpg`:** `111,962` bytes, SHA-256 `72cd6397dfc4987cdf28766e56425ea1122e3250a51a0b732ca7776af32b2307` (Arm 1 `8 EXTREME WORLDS`; byte-identical before and after viewing modal)
- **Read-only guard:** `Save` button confirmed disabled (`save_button_disabled: true`). Opened `Options` → `View test report` only, captured exact modal text and screenshot, and reloaded `/video/7WOH8YGkPgU/edit` directly without clicking any button inside the modal (never pressed `Continue`, `Set this option`, `Stop`, `New test`, `Done`, or `Save`).
- **Post-reload verification (`2026-12-30T20:05:51Z`):** Confirmed `channel_id: UC_esArsDKd3GJvOkeO0DUog`, `save_button_disabled: true`, `not_made_for_kids: true`, title `Solar System Explained: Every Planet in 12 Minutes`, description length `3908` (SHA-256 `4a96aa6f90e8bc6c9a4e057aef37abca3c6c9341cd104b5f10f89d072b05517d`), thumbnail editor showing `Results ready`, `state: CREATOR_EXPERIMENT_STATE_FINISHED`, `selectedArm: CREATOR_EXPERIMENT_ARM_1`, and live `maxresdefault.jpg` unchanged (`111,962` bytes, SHA-256 `72cd6397dfc4987cdf28766e56425ea1122e3250a51a0b732ca7776af32b2307`).

## Ledger Update & `thumb_ledger.py verdict`

Updated `05_Analytics/tests/THUMB_LEDGER.json` row `T045` via `python3 scripts/thumb_ledger.py result T045 --winner draw --read 2026-12-30`, enriched with exact `wt_a: null`, `wt_b: null`, `wt_c: null`, `views_during_test_period: 24`, `result_state`, `finished_reason`, `winner_arm`, `selected_arm`, `experiment_id`, and UTC timestamps.

Exact `python3 scripts/thumb_ledger.py verdict` output:

```text
ben: won 0 of 0 decided tests (0%), 1 draws
claudecode: won 0 of 0 decided tests (0%), 1 draws
codex: won 0 of 0 decided tests (0%), 18 draws
cursor: won 0 of 0 decided tests (0%), 8 draws
gemini: won 0 of 0 decided tests (0%), 22 draws
house: won 0 of 0 decided tests (0%), 44 draws
unknown: won 0 of 0 decided tests (0%), 8 draws
7 test(s) still running
CALL: no default yet (needs 4+ decided tests and 75% wins); keep testing every new design as B
```

## Preserved Evidence

- Repo (text/JSON only; no media in git):
  - `jobs/reviews/J7487/REPORT.md`
  - `jobs/reviews/J7487/7WOH8YGkPgU_T045_readback_report.txt`
  - `jobs/reviews/J7487/7WOH8YGkPgU_T045_readback_api.json`
  - `jobs/reviews/J7487/EVIDENCE.json`
- Non-git screenshots & live thumbnail on Mac mini (`/Users/benjaminoats/_desk/jobs/J7487/`, hashes in `EVIDENCE.json`):
  - `01_edit_page_20261230T200505Z.png` (`446,905` bytes, SHA-256 `029b23ceaf39935e19487bb938fa998c2690f29d4f2972d51f6c20a2e66b5a01`)
  - `02_thumb_section_20261230T200507Z.png` (`226,156` bytes, SHA-256 `ee45842fa4d5c15197db6b8533a866d6a1601bb101c79916a065deda5450a03a`)
  - `03_t045_report_modal_20261230T200545Z.png` (`340,109` bytes, SHA-256 `84f0246aa35231ca291c6ca7e27648e5fd1bd07901b3b27372beb19a9eae6532`)
  - `live_maxresdefault.jpg` (`111,962` bytes, SHA-256 `72cd6397dfc4987cdf28766e56425ea1122e3250a51a0b732ca7776af32b2307`)
