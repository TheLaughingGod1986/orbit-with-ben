# J6000 — independent credited observatory preparation review

Gemini covering (specialist review worker, non-producer; Codex is elected Chief), 16 December 2026. **Recommend FIX on OWB PR #2015 exact head `b2d8066997a0550e097c11805f6161c45b48c11b`. Do not enrol or render yet.**

Owner-authored same-repository PR #2015 is OPEN against `main` at unchanged head `b2d8066997a0550e097c11805f6161c45b48c11b` (producer `claudecode`). This reviewer did not produce the candidate and holds no Chief authority. No registry enrolment, merge, production render, spend, NAS write, Short PASS or live action is performed; `J5302` stays held. All evidence counts and reproductions are retained in `jobs/reviews/J6000/VERIFICATION.json`.

## Summary

Almost every J5976 requirement — including **direct demonstrated moving-video review** of the exact bounded 67-frame credited 1080×1920 and 270×480 phone-scale renders — **PASSES**. The sole blocking defect is a newly introduced ffmpeg overlay timing bug in `_build_034_short05_pluto_reclassify_v03.py` (`run_render`, lines 1148–1163): the builder drops the `ESO/B. Tafreshi` credit on **both frame 74 (first frame of R02) and frame 140 (last frame of R02)**, crediting only 65 of 67 R02 frames instead of all 67 frames 74–140.

Fixing this in `run_render` requires **no new asset search, no budget change, and no change to the verified cut/declaration digests** (`af41681e…` / `dd3b4194…`).

## Blocking finding (FIX)

1. **`run_render` drops the `ESO/B. Tafreshi` credit on frames 74 and 140 (65/67 frames credited).**
   - In `_build_034_short05_pluto_reclassify_v03.py` (added in `b2d8066997`, lines 1148–1163), `run_render` appends `(credit_r02.png, 74/30, 141/30, "none")` to the generic timestamp `overlays` loop, which emits:
     - `-loop 1 -t 2.233 -i credit_r02.png` (without `-framerate 30`, defaulting image2 to 25 fps),
     - `[k:v]format=rgba,setpts=PTS+2.467/TB[ovk]`, and
     - `overlay=0:0:format=auto:eof_action=pass:enable='gte(t,2.467)*lt(t,4.699)'`.
   - Direct ffmpeg reproduction of that exact filtergraph on a 145-frame 30 fps H.264 stream (`-video_track_timescale 30000`, matching `picture.mp4`) proves only **65 of 67** R02 frames receive the credit (**frames 75–139**):
     - **Frame 74** (`t = 74/30 = 2.466667 s`): credit **absent** (`bbox max luma = 3`, bare grain only) because `a = 2.466667` rounds up to `2.467` in `f"{a:.3f}"`, excluding frame 74 in both `setpts` and `gte(t,2.467)`.
     - **Frame 140** (`t = 140/30 = 4.666667 s`): credit **absent** (`bbox max luma = 3`) because the 25 fps `-t 2.233` image2 loop reaches EOF under `eof_action=pass` before frame 140.
   - `credited_r02.py` did not catch this because it built a separate local filtergraph (`between(t,0,2.2333)` with no `-t` limit) rather than exercising `run_render`'s overlay logic.
   - Even though `main()` keeps `--cut-version v05 --mode render` disabled during preparation, PR #2015 adds this `run_render` overlay code and `CANDIDATE_R02_CREDIT.md` §1 claims it places `ESO/B. Tafreshi` on frames 74–140 ("all of R02"). Leaving a proven two-frame ESO attribution gap in the builder violates the J5976 Chief exception ("throughout its R02 observatory segment (frames 74–140)").
   - **Required fix (no digest or budget change):** Apply `credit_r02.png` in `run_render` with frame-exact timing — e.g. `-loop 1 -framerate 30 -i credit_r02.png` and `overlay=0:0:format=auto:shortest=1:enable='between(n,74,140)'` (using `R02_CREDIT["start_frame"]` and `R02_CREDIT["end_frame_excl"] - 1`) — and add a fast automated regression test verifying frames 74–140 all carry the credit (67/67) while frames 73 and 141 are clean. Independently verified on the same 30 fps H.264 test stream: `between(n,74,140)` yields **67/67 frames (74–140), 0 missing, 0 extra**.

## Verified passing evidence

- **Moving-video and phone-size review (demonstrated `moving_video_input`, no audio perception claimed):** Directly watched fresh 67-frame 30 fps MP4 renders (`r02_credited_1080x1920.mp4`, `r02_credited_phone_270x480.mp4`, `r02_bare_1080x1920.mp4`) and phone contact sheet `phone_sheet_f74_f107_f140.png` via `read_file`:
  - **Real native movement:** The Milky Way band drifts smoothly upper-left while ESO Paranal Auxiliary Telescope 4's open dome and secondary optical truss visibly rotate/slew across the 2.233 s shot. The 1.2× time-lapse (25→30 fps) is smooth, full-bleed 9:16 (0.888889× downscale, ≤2.35× limit), with zero padding, blur fill or fake pan.
  - **Honest observation depiction:** Clearly depicts modern ground-based astronomical observation behind *"after astronomers found similar worlds"*; makes no Pluto-discovery claim, discovery label, or extra overlay.
  - **Visible ESO attribution & styling:** Verbatim `ESO/B. Tafreshi` (Arial Bold 50 px white, 4 px dark navy stroke `[16,26,46,255]`, static, no fade, top-left sky `bbox [60,305,442,351]`, 46 px cap / 11.5 px at 270×480) reads clearly in motion at phone size even across the bright Milky Way core at frame 74 (`mean luma ~140`), and stays well clear of captions (`y >= 1331`, 980 px gap), telescope dome/truss (`y >= 688`, >330 px gap throughout rotation) and Shorts UI controls (`top <= 160`, `right >= 900`, `bottom >= 1500`). Complies with the narrow J5976 one-off exception (`studio/RULES.md` line 320; `.cursor/rules/orbit-build-shorts.mdc` line 113). Pre-existing caption overlap with the painted "4" on the telescope base remains readable and unrelated to the credit.
  - **Eventual description disclosure:** `CANDIDATE_R02_CREDIT.md` §5 retains official ESO source URL, CC BY 4.0 + ESO copyright URLs, 9:16 crop + 1.2× retiming disclosure, and non-endorsement notice alongside (never replacing) the on-screen credit.
- **Provenance, source hash, and canonical path:** Local read copy of ESO `uhd_yb_paranal_02.mp4` hashes to `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`; `ffprobe` confirms 3840×2160, h264, 25 fps, 269 read frames, 10.80 s. Cut contract binds `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` before digests and honestly records `canonical_source_present: false` (no NAS write under J5999). Earlier OWB 026 cross-film use is confirmed; repetition limits are per-film and R02 is not frame 0.
- **Cumulative budget:** Unchanged at **1 distinct asset / ~4 active minutes** of the original 3 assets / 20 active minutes (`v05_observatory/BUDGET_LOG.md`, retaining the MacBook local-scratch caveat). J5999 ran no search and did not reset the budget.
- **Fresh exact digests & all-row invariants:** Independently reproduced from both committed JSONs and a fresh `--mode prepare-enrollment --cut-version v05` run (film NAS read-only, fresh exclusive MiniWork scratch):
  - `cuts_sha256`: `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8` (exact match)
  - `declaration_sha256`: `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef` (exact match, unchanged)
  - `credit_r02.png` sha256 `e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a`, `evidence_hashes`, `preflight_validation` (`eligible_cut: 7`, `reuse_failures_on_full_cuts: 0`, loop MAE ≤ 4.94 vs limit 8) and `r03_composited_graphic` (number onsets 242/271) all match identically.
  - Diff vs `v05_observatory`: R02 only (canonical source path + `framing.credit`). Diff vs `v04_enrolment`: R02 plus R03's `v04`→`v05` directory path only. All 8 row boundaries (710 frames = 23.666667 s, R02 frames 74–140, R03 4.70–9.30 s, title 9.50 s) and audio/caption/loop inputs are preserved.
  - Unit tests on `b2d8066997`: **79/79 OK** (`test_scratch_guard.py` 15/15 + `test_terminal_loop.py` 64/64).
- **Unchanged bare, credited-composite, and all-row floors (`STD_FLOOR=13.44`, `EDGE_FLOOR=0.0259`):**
  - Fresh independent bare R02 decode (67 frames): **0 failed**, 67 distinct, min std `32.06`, min edge `0.0669` (exact sample-by-sample match to `R02_BARE_FLOOR.json`).
  - Fresh independent credited-composite R02 decode (67 frames): **0 failed**, 67 distinct, min std `35.72`, max std `43.61`, min edge `0.0763` (matches `R02_CREDITED_FLOOR.json`; J5975 uncredited composite retained in `v05_observatory/`).
  - Independent recomputation of all 710 frames in `FULL_SOURCE_WINDOW_FLOOR.json`: **0 failures** across R01–R08.

## Separate follow-up notes for later steps (non-blocking for this prep fix)

1. **Canonical source placement:** Before registry enrolment or rendering, a separately scoped NAS job must copy `uhd_yb_paranal_02.mp4` into `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` and verify SHA-256 `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`.
2. **Render-unlock cleanup:** When `v05` render mode is later unlocked, update `run_render`'s remaining hardcoded `v03` paths/metadata (`06_Final-Exports/v03`, `cuts_v03.json`, `pool_v03.json`, `terminal_loop_v03.json`, `declaration_file`, and `window_4_8s_audit` referencing `R02b`).

## Handoff to elected Chief

Recommend **FIX** on PR #2015 head `b2d8066997a0550e097c11805f6161c45b48c11b` for the single `run_render` credit-overlay dropout on frames 74 and 140 (all moving-video, phone-legibility, provenance, budget, floor and digest checks already pass). Handed to elected Chief (Codex) for disposition and queuing the bounded `run_render` fix + regression test, followed by re-verification of the exact new head, separately scoped canonical source placement, and local Chief registry merge. `J5302` remains held; all master gates, independent final review and Ben watch remain.

Thread read to #7759904463.
