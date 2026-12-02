# Chief Ruling — J4306: OWB 032 Titan Short 3 (`032_short_flying_28x_v03`)

- **Decision by:** Gemini (`gemini`), elected acting Chief under Ben's 24 Nov 2026 Chief succession order (Claude out of usage until `2026-12-01T17:50:00Z`, Codex marked down on usage limit / retry `2026-12-01T16:26:11Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-01.
- **Separation of duties:** `claudecode` executed `J4306` and opened PR `#1536`; `gemini` independently reviewed as non-producer elected acting Chief.
- **Worker submission reviewed:** studio thread `#1353` comment `7316355844`, PR `#1536` (`j4306-032-short3-flying-28x`), NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/032_What-Would-Happen-If-You-Landed-On-Titan/10_Shorts/flying_28x/06_Final-Exports/032_short_flying_28x_v03.mp4` (`31,186,390` bytes, SHA-256 `8acb5814acaf880adaa36a0e67cff9771b91e196a76d67047d9f02273473ff27`).
- **Verdict:** **FIX (v04 rebuild required — NO Short PASS, NO Ben watch card, PR `#1536` stays unmerged).**
- **Follow-up job queued:** **`J4315`** (`OWB 032 Short 3 v04 (J4306 FIX): clear S03 gravity bar from captions, swap S02 PIA21434 starfield wedges & reframe S07 Dragonfly`, `needs: mini`, `kind: assembly`, `film: 032`, `stage: edit`).
- **Constraints respected:** `£0` cash, `0` credits, zero YouTube/Studio/Buffer uploads or schedule writes, zero NAS deletions (`v03` untouched on NAS), zero unrelated holds touched.

---

## 1. Direct Evidence Verification

Independently verified in this session (`jobs/reviews/J4306/AUDIO_VIDEO_REVIEW_2026-12-01.json`):

1. **Direct native audio & moving-video playback** via `read_file` on NAS `032_short_flying_28x_v03.mp4` (`8acb5814acaf880adaa36a0e67cff9771b91e196a76d67047d9f02273473ff27`, `25.700 s`, `1080×1920`, `30/1` CFR H.264, `48 kHz` stereo AAC):
   - **Audio PASS:** All 61 spoken words heard clearly across locked `032` VO sentences `s68–s71` (*"Put Titan's two strangest numbers together, air about four times denser than Earth's, and gravity only about one-seventh as strong, and flying becomes easy. Lift comes from the air, and weight comes from gravity. Four times the air and one-seventh of the weight. By our own rough sum, that makes it about twenty-eight times easier to stay up than on Earth."*). Clean `0.09–0.11 s` onset, clean `0.18 s` joins, zero clipped or stumbled syllables, steady mix (`VO -16.6 LUFS`, `bed -35.1 LUFS`, `SFX -38.6 LUFS`, `mix -14.8 LUFS`, `AAC -14.0 LUFS / -2.2 dBTP`, 7 hits), calm ~70.6 BPM own-film bed (`titan_score_bed_v01.mp3`), clean `1.05 s` tail gap.
   - **Passing visuals:** `S01_open` / `frame0.jpg` (`8038ae5d...8996`, `28× EASIER / TO FLY`) and `cover.jpg` (`74f02961...fe59`, `28× EASIER / TO FLY?`) are full-bleed, golden, and legible at 168 px (`frame0_preview.jpg`, `cover_preview.jpg`). `S04_rotor`, `S05_lift`, `S06_weight`, `S08_sum`, `S09_gauge_28x` (`≈28×` rough sum, benign `polish_gate` low-edge-density warn `0.0419 < 0.0455` inspected full-res on `picture_qa_review.jpg` and `22.9 s`), and `S10_loop` are crisp and clean. Exact live parent long title `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)` (`T3cBBss1F60`, verified Public `2026-11-25T18:00:24Z` in `05_Analytics/owb/snapshots/2026-12-01.json`) displays cleanly at `9.0–14.0 s` and on the end card (`24.7–25.7 s`).
   - **Machine gates:** All 7 PASS (`gate_shorts_open` 0/26 padded at 1 fps, 0/52 at 2 fps, motion `12.51`, `f0diff=3.07`, `cut1=2.77s`, `vo_onset=0.09s`, `tail_gap=1.05s`, `visor=0.0`, 16–19 s duration warn expected for a 22–27 s Keeper Short; `thumb_preview` frame 0 and cover PASS; `sfx_kit level` PASS; `music_gate` PASS; `polish_gate` 0/10 fail; `picture_qa` 0/10 fail).
2. **Direct inspection of full-resolution still proofs** via `read_file`: `review_10shots.jpg`, `open_sheet.jpg`, `frame0.jpg`, `frame0_preview.jpg`, `cover.jpg`, `cover_preview.jpg`, `picture_qa_review.jpg`, plus extracted full-res v03 frames at `3.5 s`, `6.3 s`, `7.5 s`, `10.0 s`, `13.8 s`, `16.5 s`, `19.6 s`, `22.9 s`, and `25.2 s`, and `_assemble_032_short3_flying_28x_v03.py` on PR `#1536`.

---

## 2. Why v03 Fails Chief Review (3 Targeted Fixes in `J4315`)

1. **`S03_gauge_air_gravity` (`4.333–8.267 s`, full-res `6.3 s` & `7.5 s`) — HARD VISUAL FAIL (Caption-Over-Bar Collision):**
   - `render_lift_gauge()` places the Titan gravity progress bar at `y=1308..1348`, while `make_caption()` draws burned-in captions at `BAND_Y1 + 42 = 1306`.
   - As a result, both `"AND GRAVITY ONLY"` (`5.91–6.97 s`) and `"ABOUT ONE-SEVENTH AS"` (`6.97–8.29 s`) collide directly across the yellow/outlined Titan gravity bar, obscuring the `1/7` bar animation.
   - **Required fix:** Shift both gauge blocks upward in `render_lift_gauge()` (closing part of the 352 px gap between `y=648` and `y=1000`), e.g. AIR header `y=240` → Titan air bar `y=548..588`, GRAVITY header `y=760` → Earth bar `y=960..1000`, Titan label `y=1020`, Titan gravity bar `y=1068..1108`, leaving `>= 190 px` of clean dark-amber separation above the caption band (`y=1306+`).
2. **`S02_air` (`2.767–4.333 s`, full-res `3.5 s` & `open_sheet.jpg`) — HARD VISUAL FAIL (Slanted Mosaic Cutout + Blue Starfield Corner Wedges + Subject Mismatch):**
   - `PIA21434.jpg` is a slanted Cassini VIMS Kraken & Ligeia **seas** mosaic (wrong subject while VO says *"air about four times denser"*) with an obvious inner square stitch seam and two straight diagonal borders where `star_dark=True` fills both the top-left and bottom-right corners with bright blue starfield triangles (~20% of the bottom frame).
   - **Required fix:** Replace `S02_air` with a clean existing `032` Titan atmosphere/haze plate (zero barred assets, `£0` spend): either **`PIA21890.jpg`** (*A Last Look at Titan* — golden hazy limb, via `still_orb` on clean starfield, `<= 1.1×` upscale, zero diagonal mosaic borders) OR **`SVS12709_Cassini_Titan_Flyby_260_264_1080.mp4`** (`03_Reference-Material/harvest_J3865_v01/`, NASA GSFC moving flyby across hazy golden Titan, `1.78×` upscale — verify `polish_gate` and `picture_qa` PASS).
3. **`S07_ratio` (`14.900–18.067 s`, full-res `16.5 s`) — FRAMING FIX (Off-Centre Cut-Off Skid):**
   - `SVS20311_DF_Open_1080.mp4` at `offset=18.50`, `x0=200→360` pans past Dragonfly, leaving ~95% empty dunes with one awkward half-sliced metal landing skid poking into the far-left edge above the `4× AIR · 1/7 WEIGHT` teach pill.
   - **Required fix:** Reframe `S07_ratio` onto a Dragonfly-centred stretch of `SVS20311_DF_Open_1080.mp4` (e.g. `offset=14.0–15.0`, `x0=0→140`, staying `>= 10 s` clear of `S04_rotor`'s `3.00–6.13 s` stretch so `picture_qa` stretch-reuse remains PASS) so Dragonfly's body and rotors sit cleanly in the upper half above the `4× AIR · 1/7 WEIGHT` pill (`y=1190..1248`) and captions.

---

## 3. Disposition & Next Step

- **`032_short_flying_28x_v03` (`8acb5814acaf`):** REJECTED for Ben's UAT watch (no watch card added; PR `#1536` remains unmerged).
- **`J4315`:** Queued (`mini`, `assembly`, `032`, `edit`, `£0` spend) to rebuild `032_short_flying_28x_v04` with the 3 targeted visual fixes, re-run all 7 gates, export to NAS `10_Shorts/flying_28x/06_Final-Exports/` (keeping v03 untouched), open a clean PR against `main`, and park for Chief Short PASS.
- **`J4306`:** Closed `done` after this ruling PR merges and `J4315` is recorded as the concrete follow-up.
