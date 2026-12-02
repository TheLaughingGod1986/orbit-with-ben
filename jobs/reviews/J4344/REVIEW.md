# J4344 Review — OWB 028 Short `lift_headlights_14kms` v02 (Acting Chief + Non-Producer QA)

- **Reviewer:** `gemini` (elected Acting Chief, verified via `chief_relay.py status`: `Chief: Gemini`; non-producer — `v02` built by `claudecode`)
- **Date:** 2026-12-01 (UTC)
- **Target:** OWB `028` Short `lift_headlights_14kms_v02` (`PR #1562`, branch `j4344-028-headlights-v02`, ref `J4336` / `PR #1557`)
- **Verdict:** **FIX (DO NOT PASS — DO NOT MERGE PR `#1562`; DO NOT STAGE TO UAT OR ADD BEN WATCH CARD; REBUILD AS `v03`)**
- **Spend:** £0 / 0 credits (no YouTube upload, schedule, privacy change, or Buffer post)

---

## 1. Exact Artefact & SHA-256 Verification

Verified byte-identical across NAS working folder (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/10_Shorts/lift_headlights_14kms/06_Final-Exports/`) and staging (`/Volumes/data/mac-mini-archive/youtube-staging/028/lift_headlights_14kms_v02/`):

- `028_short_lift_headlights_14kms_v02.mp4`: `b6388dc846f9ca8b3c9b6984bacabd071acacd1a5dcea0e5bcb041c307a6ff47` (`95,167,782` bytes, `1080×1920`, `30/1` CFR H.264, `48 kHz` stereo AAC, `26.633 s`)
- `028_short_lift_headlights_14kms_v02_PHONE.mp4`: `3013ce7320b36fa42c3d135740ee6904d6b6079c8a1f795c7a774020f3a4bd41` (`12,756,894` bytes)
- `028_short_lift_headlights_14kms_v02_cover.jpg`: `f1c5da7177c66d9b777f0caf0e344b20529625b1d5a0d8c7b4b0028ed35d1dff` (`262,807` bytes)
- `stems/stem_vo.wav`: `79efb847eba87b7d2dc520cc53cf011a4c55e2e3de1c94391672c7a13eb6187a`
- `stems/stem_sfx.wav`: `432f51444064e8ccad922e47bef769942ef2fb7ea3c602e6700ca6c8ce391a18`
- `stems/stem_bed.wav`: `2032a358c546fb89b34d5d03f2573c4bfb3a3a2f174efaa941236a9b3259b2cb`
- `v01` staging folder (`lift_headlights_14kms_v01`) verified untouched.

---

## 2. Independent Unmodified Gate Re-Runs (on NAS master `b6388dc846f9...`)

1. **`gate_shorts_open.py check`:**
   - `PASS 028_short_lift_headlights_14kms_v02.mp4 dur=26.63s audio=-16.7dB motion=15.66 f0diff=2.37 cut1=2.47s vo_onset=0.06s tail_gap=1.05s dhash=292961cd0d158214 visor=0.0`
   - Warnings noted: `duration 26.63s outside 16.0–19.0s band` (expected for 22–27 s lift); `the picture does not fill 9:16 on 5/54 sampled frames: 8-9s (blur-pad, no edge), 14-15s (mirror)` (caused by empty uniform navy around the lone dot in `G1`/`G2` — see `V4`).
2. **`thumb_preview.py short --score` (cover & open):**
   - Cover numeric score: `PASS saturation=142.9 near_black=2%` — **however visual inspection FAILS (`V1` below)**.
   - Open numeric score: `PASS saturation=40.0 near_black=3%`.
3. **`sfx_kit.py level`:**
   - `SFX level PASS: VO -20.7 LUFS, SFX -38.7 LUFS, 3 hits`
4. **`music_gate.py`:**
   - `music gate PASS: gliese_score_bed_v03.mp3, 497.8 s, about 70.6 BPM, brief Pace: 64-74 BPM`
5. **`polish_gate.py`:**
   - `polish gate PASS: 0 of 9 rows failed, 1 to look at` — `WARN 0:21 s07_g3_headlights g3_headlights.mp4: low detail: edge density 0.0116 < film p5 0.0126` (see `V5`).
6. **`picture_qa.py`:**
   - `picture QA PASS: 0 of 9 cuts fail, 1 to look at` — same `WARN 0:21 row s07_g3_headlights g3_headlights.mp4: low detail: edge density 0.0116 < film p5 0.0126`.
7. **`ffmpeg loudnorm`:**
   - `Input Integrated: -14.3 LUFS`, `Input True Peak: -1.9 dBTP`, `Input LRA: 3.1 LU`.
8. **`dark_run` + `ocr` receipts:** both `PASS` (`worst_run: 0`, `ocr hits: 0`).

---

## 3. Direct Media Review (`audio_input` + `moving_video_input` + Full-Res `1080×1920` Frames)

Demonstrated capabilities logged via `chief_relay.py capabilities --agent gemini`: direct `read_file` playback of `028_short_lift_headlights_14kms_v02_PHONE.mp4`, `stems/stem_vo.wav`, concatenated `24.13–26.63 s -> 0.00–2.50 s` `loop_seam.mp4`, `028_short_lift_headlights_14kms_v02_cover.jpg`, `_cover_preview.jpg`, `_open.jpg`, `_2fps.jpg`, `_PHONE.jpg`, `picture_qa_review.jpg`, plus full-resolution `1080×1920` frames extracted directly from the exact `v02` master (`0.10 s`, `7.80 s`, `13.50 s`, `21.00 s`, `23.00 s`).

### What PASSED (keep verbatim in `v03`)
- **VO splice, bed, SFX, loudness & loop seam (`audio_input` PASS):** All 66 spoken words clear and unclipped across all 15 joins; `-14.3 LUFS / -1.9 dBTP`; `gliese_score_bed_v03.mp3` + house `kit_v01` balanced cleanly; smooth loop transition (`They just grow.` -> `Gliese 710 hardly drifts at all.`).
- **J4336 `F1` / `F2` / `F4` / `F5` (ESO) / `F6` (stems) progress:** Cropped/blurred 16:9 `r05`/`r07`/`r09` graphics and `gblur` removed; `eso_lasilla_ntt.mp4` removed; Gaia `1.20x -> ~1.30x` push-in fills `1080×1920` full-bleed with `motion=15.66`; `stems/` shipped with SHA-256 hashes; exact live parent long title `What Happens When a Star Enters Our Solar System?` (`F-jImX5h7ws`) at `9.0–14.0 s`.

### Five Defects Requiring `v03` Rebuild (FIX)

1. **`V1_cover_has_stray_caption_and_empty_16x9_crop` (HARD FAIL — `_cover.jpg` & `_cover_preview.jpg`):**
   - `_assemble_028_headlights_14kms_v02.py` grabbed `_cover.jpg` verbatim from the finished MP4 at `t = 8.01 s`.
   - The cover carries an orphaned mid-sentence bottom subtitle (**`MORE THAN 50,000`**) underneath **`14 KM / EVERY SECOND`**.
   - In `_cover_preview.jpg`, the 16:9 centre feed crop cuts the star completely off above the crop box, leaving only `14 KM / EVERY SECOND` on an empty flat navy rectangle.
   - **v03 fix:** Render `028_short_lift_headlights_14kms_v03_cover.jpg` cleanly as a dedicated caption-free `1080×1920` Short cover (zero burnt-in captions), placing both the high-impact star/approach visual (e.g. graded NASA SDO / textured orange Gliese 710 in a rich starfield) and clean 2–3 word hook text (yellow hook word + white rest) inside the 16:9 safe centre band so both the 9:16 and 16:9 previews in `thumb_preview.py short --score` look sharp and deliberate.

2. **`V2_teach_card_late_and_contradicts_spoken_number` (`7.272–8.750 s`, HARD FAIL — master `7.80 s`):**
   - The VO says *"at about 14 kilometers every second"* at `4.816–~7.0 s` and then says *"more than 50,000 kilometers an hour"* starting at `~7.25 s`.
   - Delaying `14 KM / EVERY SECOND` to `7.272–8.750 s` puts **`14 KM / EVERY SECOND`** on screen simultaneously with the spoken line and bottom caption **`MORE THAN 50,000`** — two conflicting numbers at once, breaking *Teach on screen* ("only where it helps the line being said") and the *Per-chapter teaching gate* ("every on-screen keyword or label matches the VO word for word at the moment it shows").
   - **v03 fix:** Match the single Teach card word-for-word to the exact line spoken while it is on screen: either (a) show **`50,000+ KM/H`** (or **`50,000 KM/H`**) cleanly inside `s03` during `7.55–8.85 s` while *"more than 50,000 kilometers an hour"* is spoken (inside the 16:9 band, clear of the star, clear of cuts, clear of `0–2 s` / `9–14 s`, `0.30 s` fades), OR (b) place `s03` so `14 KM / EVERY SECOND` sits entirely inside one shot while *"14 kilometers every second"* is spoken (`~4.8–6.9 s`) without colliding with `"EVERY SECOND"` in the caption. Do not show `14 KM` over `"MORE THAN 50,000"`.

3. **`V3_headlights_graphic_cuts_away_before_headlights_payoff` (`19.024–25.640 s`, HARD FAIL — master `21.00 s` vs `23.00 s`):**
   - In `v02`, `s07_g3_headlights` runs `19.024–22.316 s` (*"on a long, straight road at night"*) and **hard-cuts away to Gaia at `22.316 s`** — right as the narrator delivers the climax: ***"Its headlights do not slide left or right. They just grow."***
   - The payoff sentence plays over white Gaia star-motion streaks instead of growing headlights.
   - **v03 fix:** Reorder the late plates so the upgraded headlights graphic (`G3`) stays on screen through ***"Its headlights do not slide left or right. They just grow."*** (`~22.316–25.640 s`, `3.32 s <= 3.50 s`), preceded by real NASA/ESA night-sky or space footage at `19.024–22.316 s` (e.g. graded smooth push-in on NASA `neowise_dc.tif` or `sts083_hale_bopp.jpg` from `028_harvest_v01`, upscale `<= 1.5x`, keeping real footage between every pair of code graphics and breaking up the 3x `sdo_solar_flare.mp4` repetition), and followed directly by the `1.0 s` Gaia `s_loop` (`25.64–26.64 s`) back into frame 0 Gaia (`0.00 s`).

4. **`V4_g1_and_g2_visually_indistinguishable_generic_dots` (`5.936–9.188 s` & `12.480–15.812 s`, HARD FAIL — master `7.80 s` vs `13.50 s`):**
   - `G1` and `G2` both render as an almost identical single blurred orange Gaussian blob in the top third of a plain empty navy frame.
   - `studio/RULES.md` bans generic glowing-dot filler, requires real bodies (not flat discs) and graphics that read with the sound off, and the empty uniform top/bottom navy caused `gate_shorts_open` to warn `5/54 sampled frames: 8-9s (blur-pad, no edge), 14-15s (mirror)`.
   - **v03 fix:**
     - Build the star body from real graded NASA texture (`07_Edit-Project/code_graphics_v02/assets/sun_sdo.jpg`, tinted warm K-dwarf orange with subtle corona glow, not a bare Gaussian dot).
     - Make `G1` and `G2` visually distinct and readable with the sound off in the house Explainer style (thin glowing lifted-navy coordinate/reticle lines, crisp detail across the full 9:16 frame so `gate_shorts_open` reports zero padding/mirror warnings):
       - **`G1` (speed/approach):** Textured orange K-dwarf star with dynamic outward radial star-streak parallax / subtle speed rings showing rapid approach toward the viewer.
       - **`G2` (zero sideways drift — *"almost none of that motion is sideways. When something barely moves across your view..."*):** Thin glowing astronomical coordinate crosshair/grid centered dead-on the textured star, with fixed reference ticks/background stars along the X/Y axes proving zero lateral drift while the star visibly swells straight toward the camera (keep center clear of the `9–14 s` parent title!).

5. **`V5_g3_headlights_low_detail_warn_and_flat_look` (WARN on both `polish_gate` and `picture_qa` — master `21.00 s`):**
   - Both `polish_gate` and `picture_qa` flagged `g3_headlights.mp4` (`edge density 0.0116 < film p5 0.0126`).
   - Full-res inspection confirms a flat untextured grey trapezoid road with flat dashes and two white blobs.
   - **v03 fix:** Upgrade `G3` to pass `polish_gate` and `picture_qa` with **0 WARNs**: add crisp perspective road shoulder/edge lines, subtle asphalt grain/texture, volumetric headlight beam cones illuminating the road ahead, subtle distant ridge/tree-line horizon silhouette, richer night starfield above, and a subtle vertical center-axis alignment cue proving zero left/right drift as the twin headlights grow steadily larger and brighter straight toward the viewer. Keep the lower caption band (`y ~ 0.78 H`) cleanly readable over muted dashes.

---

## 4. Acting Chief Ruling & Locked Packaging Decisions

- **PR `#1562`:** Left **unmerged** (FIX).
- **Locked planned title for `v03` (Keeper score, distinct from all live/private 028 Shorts):** `Why Doesn't This Approaching Star Seem to Move?` (update `SHORT_TITLE` in the assembler so `meta.json` matches).
- **Next step:** Queue `v03` rebuild (`--kind assembly`, `--needs mini`, `--for claudecode`, `film 028`, `stage edit`, `ref J4344`) keeping `v01` and `v02` untouched, then non-producer QA + Chief Short PASS.
- **No Ben check-in yet:** Do not stage to UAT, upload, schedule, or create a Ben watch card until `v03` passes non-producer QA and Chief Short PASS.
