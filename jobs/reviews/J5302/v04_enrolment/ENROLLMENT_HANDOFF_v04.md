# J5957: Pluto Short 5 v04 cut list and enrolment candidate (prep only)

Producer: claudecode (Mac mini), 15 Dec 2026. Follows the Chief ruling `jobs/reviews/J5302/CHIEF_RULING_v03_2026-12-15.md` (option 1).
**No master rendered, no NAS write, no registry change, no spend.** v01/v02/v03 files and the v03 builder are untouched.

## What changed (v03 -> v04)

- New builder `02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v04.py`.
  It is the v03 builder with these edits only (generator: a scripted copy, every replacement asserted):
  - Row R02b (flyby hold 42.233-43.033 s, timeline 4.70-5.50 s) removed. R02 is now a 67-frame strip render (`-frames:v 67`, same pan filter, same 40.0 s offset); its framing label is `r02_67f` instead of `r02_r02b_91f_split_67`.
  - R03 starts at 4.70 s: 138 frames (141-278), ends 9.30 s, clear of the 9.50 s title. `teaching_component.START` is set to 141 in the v04 builder (the shared component file is not edited; the builder asserts its v03 values first). The number onsets stay at frame 242 (30 AU, 8.067 s) and frame 271 (30-50 AU, 9.033 s); END stays 279.
  - `eligible_cut` / `intentional_return` 8 -> 7 (one row fewer); reuse-check R03 index 3 -> 2.
  - Names and export dir move to v04 (`034_short05_pluto_reclassify_v04`, `06_Final-Exports/v04/`, `kuiper_30_50_au_v04`). The VO, bed, SFX, words (`v03_words.json`), prescription, captions, hook, title and the R01/R08 terminal-loop rows are unchanged.
- Row diff against the v03 candidate's portable cut list: R01, R04, R05, R06, R07, R08 identical (same timelines); R02 only framing label + note; R03 `timeline_in` 5.50 -> 4.70, source name, note; R02b dropped. Declaration: only `cut` 8 -> 7.

## Enrolment candidate (`ENROLLMENT_CANDIDATE.json`, this folder)

- Authorization key `034_short05_pluto_reclassify_v04`, band [22, 27], duration 710/30 s.
- `declaration_sha256` `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef`
- `cuts_sha256` `ba9cc50e398920ee6cc4b175ec448cb2f4baa6767c75a0549356e8b823057b4e`
- Reproduced byte-identically by two fresh prep runs (`/Volumes/MiniWork/scratch/J5957-prep-01` and `-02`): same candidate, cuts, pool and declaration JSONs and the same scratch R03 graphic sha (`5a338959c31b...`).
- `terminal_loop.validate` -> `source_preflight`, `eligible_cut` 7 (in-memory test registry; `studio/terminal_loop_durations.json` untouched).
- `picture_qa.reuse_checks` on the full 8-row list: 0 failures.
- R01 hook+grain MAE 4.9431 / 1.8670; R08 grain MAE 0.1844 / 0.2920 (limit 8), unchanged from v03.
- R03 graphic: mean luma min 63.83, near-black max 1.46%; step diffs f141->142 0.458, f241->242 0.789 (30 AU), f270->271 1.433 (30-50 AU).

Command: `python3 <v04 builder> --mode prepare-enrollment --film /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters --out <fresh scratch>`

## Polish low-detail floor on every row (floor: FAIL when std < 13.44 AND edge < 0.0259)

`floor_probe.py` renders each row's bare picture with the builder's own row functions (no grain, captions or title) and measures every frame at polish_gate's 960x540 size; it also runs `polish_gate.judge` (mid-frame, as the real gate) on a scratch picture-only concat. Results in `FLOOR_PROBE.json`.

| Row | Window | Bare-picture std min / edge min | Frames under floor (bare) |
|---|---|---|---|
| R01 | 0-2.467 | 15.81 / 0.0019 | 0 |
| **R02** | 2.467-4.70 | **6.73 / 0.0022** | **67 of 67** |
| R03 | 4.70-9.30 | 13.70 (f141, label fade-in) / 0.0223 | 0 (median std 22.01) |
| R04 | 9.30-12.20 | 28.09 / 0.0092 | 0 |
| R05 | 12.20-15.90 | 30.06 / 0.0163 | 0 |
| R06 | 15.90-19.60 | 59.57 / 0.2654 | 0 |
| R07 | 19.60-23.067 | 44.28 / 0.6585 | 0 |
| R08 | 23.067-23.667 | 17.78 / 0.0027 | 0 |

Because the rows R01, R02 and R04-R08 sit on the same timeline in v03 and v04 (same picture, captions, title and grain filter), `v03_master_window_probe.py` reads the v03 master every frame for them (`V03_MASTER_WINDOW_PROBE.json`):

- R01 0 / R04-R08 0 frames under the floor.
- **R02: 13 of 67 frames under the floor in the composited v03 master.** Captioned frames hold std 13.3-15.4 (edge 0.011-0.016); the caption-gap frames 77, 101, 102 and 140 drop to std 6.8-7.0, and frames 115-127 sit at std 13.3-13.4. The real gate judges only the mid-frame (frame 107, 3.58 s), which read 13.55 (WARN) in v03 and should read the same in v04.
- The v03 R02b window (dropped) failed on 24 of 24 frames; the v03 R03 window had 0.

## Flag for the independent review (J5958) and the Chief

R03 from 4.70 s clears the floor on every frame, even without captions. **R02, which the ruling keeps unchanged, is under the floor on every bare frame and on 13 composited frames.** The seven-gate run will most likely still pass it (mid-frame 13.55, 0.11 above the std floor), but only by sampling one frame. I did not change R02: the brief says every other row stays. Whether that margin is acceptable, or R02 needs its own fix before render, is the reviewer's and Chief's call.

## Files

- `ENROLLMENT_CANDIDATE.json`: portable candidate (paths redacted to `<FILM>`).
- `FLOOR_PROBE.json`, `floor_probe.py`: every-frame floor on bare row pieces + judge mid-frame on a scratch picture-only concat.
- `V03_MASTER_WINDOW_PROBE.json`, `v03_master_window_probe.py`: every-frame floor on the composited v03 master.
- Scratch (local, not committed): `/Volumes/MiniWork/scratch/J5957-prep-01`, `-prep-02`, `J5957-floor-01` (R03 key-frame PNGs f141-f278, row pieces, unsigned declaration and cuts with real paths).
