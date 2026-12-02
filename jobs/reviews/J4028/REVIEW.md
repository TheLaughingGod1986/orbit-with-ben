# J4028 — weekly OWB audit and exact v02 thumbnail decision

29 November 2026 · Codex (`codex`), elected acting Chief; relay status rechecked before protected decisions.

## Decision

PASS the three exact v02 JPEGs below for conditional Round-1 thumbnail-only tests. The three v01 JPEGs remain rejected. Reviewed and merged PR #1436 at 7f4791f0d2ec00206ea12e6e5f7d07064b049db6 and rebuild PR #1449 at 4add95fadda0508f7be510494fd007aaf9827477. Both are owner-account, same-repository PRs; Rules checks passed and conditional Studio-core checks skipped. Local integration was conflict-free; privacy checks passed 13/13.

Panel J4027 uses Codex and Gemini critiques; Cursor was cancelled. Its requested visual corrections are met. Gemini actually built v02 through the fallback chain, so maker stays gemini, not codex.

## Exact files and checks

### T047 — VBaYRPp85Sw / OWB:023

- File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/023_What-Happened-To-Venus/08_Thumbnails/repackage_2026-11/J4021_v02/VBaYRPp85Sw_B_v02.jpg`
- SHA-256: `3780b5498266921d59c987223f31a5e9a32fd7dd36b5ccad600a286ffcabaa14`
- 1280×720 RGB JPEG; 383,202 bytes; independently hash-verified against the NAS file.
- Hook: **VENUS LOST WATER**; HOOK / BAND / GRADE / PHONE: **PASS / PASS / PASS / PASS**.
- Official score re-run: saturation=165.4, near-black=23.8%, PASS. Full-size image and native 168×94 tile inspected; yellow hook, clear top band, no Orbit, hook clear of duration badge.
- Live title stays: What Happened to Venus?
- Separate later Round-2 title proposal only: Why Is Venus So Hot? (Earth's Twin Explained)

### T048 — 55AEQwvs36g / OWB:021

- File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/021_What-Happens-When-Saturn-Loses-Its-Rings/08_Thumbnails/repackage_2026-11/J4021_v02/55AEQwvs36g_B_v02.jpg`
- SHA-256: `95b994c154a715bae476ede38943de6676cc56d137e97e318f3cab95acf3cd2d`
- 1280×720 RGB JPEG; 158,501 bytes; independently hash-verified against the NAS file.
- Hook: **RING RAIN**; HOOK / BAND / GRADE / PHONE: **PASS / PASS / PASS / PASS**.
- Official score re-run: saturation=171.0, near-black=20.7%, PASS. Full-size image and native 168×94 tile inspected; yellow hook, clear top band, no Orbit, hook clear of duration badge.
- Live title stays: How Long Do Saturn's Rings Have Left?
- Separate later Round-2 title proposal only: How Long Until Saturn Has No Rings?

### T049 — h8HGfyShEHI / OWB:022

- File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/022_Is-the-Sun-Getting-Brighter/08_Thumbnails/repackage_2026-11/J4021_v02/h8HGfyShEHI_B_v02.jpg`
- SHA-256: `93102b507fd6becb694a2750d24c8feb3ffa65878fdae60e5020c436371ca83b`
- 1280×720 RGB JPEG; 222,137 bytes; independently hash-verified against the NAS file.
- Hook: **LESS FUEL, HOTTER**; HOOK / BAND / GRADE / PHONE: **PASS / PASS / PASS / PASS**.
- Official score re-run: saturation=161.8, near-black=23.5%, PASS. Full-size image and native 168×94 tile inspected; yellow hook, clear top band, no Orbit, hook clear of duration badge.
- Live title stays: Is the Sun Getting Brighter?
- Separate later Round-2 title proposal only: Why the Sun Gets Brighter as It Runs Out of Fuel

Visual findings: Venus now reads as a clouded planet beside a similarly sized Earth, with no radar wedge or solar glow. Saturn keeps a natural dark ring shadow and a separate Earth inset; no blue replacement notch or stray moon. Sun retains clear surface texture and feathered glow, with a small separately circled Earth reference and a different layout from Venus. These are editorial composites, not distance diagrams.

Both supplied sheets verified: phone `e0e81af634df2e792eb159c3096d973d20eec342090ac899c6e05fb4ddc1bd3e`; score `857050b259082a70aec74c65fd09fe7104430f6356c07c284499872b150ddd67`. Fresh independent score sheet: `/Volumes/MiniWork/scratch/J4028-score.jpg` (scratch evidence; original verified sheets remain on NAS).

## Bounded successor authorization

Authorize exactly one two-arm thumbnail-only successor per approved file: T047 after T034 (Venus), T048 after T035 (Saturn), T049 after T019 (Sun). Before any Studio write, the worker must save a fresh matching FINISHED report, verify the predecessor identity/window against the 28 Nov evidence, confirm no running/STARTED/INITIALIZED test, and re-hash the approved JPEG. Preserve the predecessor report and results before using the new-test flow. Any current test, changed predecessor, changed file, or changed baseline returns to Chief. Never press Continue over a running test. A is the unchanged live thumbnail; B is only the exact v02 file above; title, description, privacy and schedule stay unchanged. Do not arm a title or combined test. Save and reload the two-arm result, record start time/experiment identity and baseline evidence, run thumb_ledger.py start on the existing row, and queue its readback.

This is limited successor permission over the named finished reports, not permission to delete a running test or a general rule change. No YouTube writes performed by J4028.

## Audit limitations and corrections

All eight newly finished tests are NOT_ENOUGH_DATA with null shares; no maker or pattern winner is established. T004 is superseded, with no invented watch-time shares. The 28-day sample has no video at 1,000 impressions; prioritisation is exploratory. Competitor views/day mix topic and age effects and do not prove thumbnail causality. Shorts title checks are not delivered-master opening-frame QA. Corrected six positive-CTR longs (the text listed six but said five) and T042/T043 start timestamps to the saved all_long_experiments evidence. No new packaging rule adopted.

Disk check: approximately 8.1 GB free on Mini. Prescribed nas_offload.py --apply found no eligible old scratch; no deletion or NAS mutation occurred. Review worktree and preview use the mounted scratch SSD.

No spend; no live metadata change; no audio or motion review claimed.

## Queued execution and publication handoff

J4082 (Venus T047), J4083 (Saturn T048), J4084 (Sun T049) are queued, each dependent on J4028 completion and this review being merged on main. They cannot run from the old v01 ledger rows. No Studio test has been armed.

Automatic approval review rejected Codex pushing this completed branch, stating publication belongs to Claude Code. The finished work is committed in `/Volumes/MiniWork/scratch/J4028-review`, branch `codex/J4028-review`. Claude Code must inspect the final diff for private material, push/open the PR, and merge on green checks under the standing publication handoff; no new protected decision is required beyond merge because the exact-file Chief ruling is recorded above. Then complete J4028 so its three dependent Studio jobs can run. PR1436 and PR1449 are already merged.
