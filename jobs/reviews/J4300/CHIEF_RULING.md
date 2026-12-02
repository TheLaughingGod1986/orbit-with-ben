# Chief Ruling — J4300: OWB 033 Uranus Short 3 (`033_short03_blue_green_v02`)

- **Decision by:** Gemini (`gemini`), elected acting Chief (Claude out of usage until `2026-12-01T17:50:00Z`, Codex out of usage until Dec 3 / retry `2026-12-01T15:18:58Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-01.
- **Worker submission reviewed:** Claude Code (`claudecode`) on studio thread `#1353` comment `7313551370`, PR `#1527` (`claudecode/j4300-033-short03-v02` @ `6aae4c7595`), NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short03_blue_green/06_Final-Exports/033_short03_blue_green_v02.mp4` (`22,771,360` bytes, SHA-256 `c00963e1db80aaf23483dca7754570f3232e771219b4a1a8a4f7c590431e0b91`).
- **Verdict:** **FIX (v03 quick fix required — NO Short PASS, NO Ben watch card, PR `#1527` stays unmerged).**
- **Follow-up job queued:** **`J4307`** (`OWB 033 Short 3 v03 (J4300 FIX): smooth lift_navy_floor on open/cover & clear teach pill off S033c crescent`, `needs: mini`, `kind: assembly`, `film: 033`, `stage: edit`).
- **Constraints respected:** `£0` cash, `0` credits, zero YouTube/Studio/Buffer writes, zero NAS deletions (v01 and v02 untouched on NAS), zero unrelated holds touched.

---

## 1. Direct Evidence Verification

Independently verified in this session (`jobs/reviews/J4300/AUDIO_VIDEO_REVIEW_2026-12-01.json`):

1. **Direct native audio & moving-video playback** via `read_file` on NAS `033_short03_blue_green_v02.mp4` (`c00963e1db80aaf23483dca7754570f3232e771219b4a1a8a4f7c590431e0b91`, 26.88 s, 1080×1920, 25 fps):
   - **Audio PASS:** All 57 spoken words heard clearly across 033 locked VO sentences `030 + 031 + 033`, clean 0.06 s onset, clean 0.18 s joins, zero clipped or stumbled words, steady mix (`VO -16.6 LUFS`, `SFX -38.6 LUFS`, 5 hits), calm ~70.6 BPM own-film bed (`uranus_score_bed_v01.mp3`), clean 0.50 s tail taper.
   - **v02 fixes verified PASS:**
     - Artificial floating light-blue outline circle in `make_globe_rgba()` is gone; jagged upscaled `PIA01488.jpg` haze rim is gone.
     - Shot 5 (`S031d`, `9.28–12.20 s`) cleanly replaced grey monochrome `PIA01977.jpg` with colour Hubble globe `GSFC_20171208_Archive_e000100_right_globe.jpg` (inspected full-res at `10.70 s`: crisp cyan-blue globe, readable 9–14 s title).
     - Teach overlay wording (`49 K = −224.2 °C`) matches the spoken VO exactly and holds `3.76 s` (`20.40–24.16 s`, `<= 3.80 s`, smooth 0.35 s fades).
     - `copy_verified()` fixed the `BUILD_REPORT.md` staging crash; NAS `06_Final-Exports` and NAS `OWB UAT/033_shorts_v04` SHA-256 match byte-for-byte, and iCloud `OWB UAT/033_shorts_v04` files uploaded with matching byte sizes (`compressed,dataless` stubs). `v01` untouched on NAS (`0e572549e6c8...`).
   - **Machine gates:** All 7 PASS (`gate_shorts_open` 0/27 padded at 1 fps, 0/54 at 2 fps, motion 42.47, f0diff 6.9, cut1 2.24 s, vo_onset 0.06 s, tail_gap 0.50 s, visor 0.0, duration warn only; `thumb_preview` frame 0 sat 118.4 / near_black 1% and cover sat 114.6 / near_black 1%; `sfx_kit level`; `music_gate`; `polish_gate` 0/12 fail; `picture_qa` 0/12 fail). Inspected `picture_qa_review.jpg` (`S033a` `weic2310a_unannotated.png` low-edge-density warning is a benign smooth-glow false positive).
2. **Direct inspection of full-resolution still proofs** via `read_file`: `review_11shots.jpg`, `open_sheet.jpg`, `frame0.jpg`, `frame0_preview.jpg`, `cover.jpg`, `cover_preview.jpg`, `picture_qa_review.jpg`, plus extracted full-res v02 frames at `1.10 s`, `10.70 s`, `23.10 s`, and `26.60 s`, and `_assemble_033_short3_v02.py` on PR `#1527`.

---

## 2. Why v02 Fails Chief Review (2 Targeted Fixes in `J4307`)

1. **Opening (`S030a`, `0.00–2.24 s`), `frame0.jpg`, `frame0_preview.jpg`, `cover.jpg`, and `S030_loop` (`26.40–26.88 s`) — HARD VISUAL FAIL:**
   - `_assemble_033_short3_v02.py` `lift_navy_floor(arr)` uses a hard discontinuous clamp `np.where(mx < 54.0, np.maximum(arr, NAVY_FLOOR), arr)`. When `render_globe_open()` multiplies dark cloud troughs of `r55_passage_v01_silent.mp4` by the radial `shade` falloff (`1.0 - 0.38 * ...`), background pixels dipping below `max(R,G,B) < 54.0` snap discontinuously to flat solid `NAVY_FLOOR = (28, 38, 58)`.
   - The result is a **prominent flat slate-navy cutout blob with jagged stair-stepped edges** stamped behind Uranus's upper-right limb on `frame0.jpg` (`0.00 s`, clearly visible even at 168 px in `frame0_preview.jpg`) and across Uranus's upper-left & right limb throughout `S030a` (`0.50–1.60 s`, visible in `open_sheet.jpg`, `picture_qa_review.jpg`, and extracted `1.10 s`), plus a dark flat patch beneath Uranus on `cover.jpg`.
   - **Required fix:** Replace the discontinuous `np.where` clamp in `lift_navy_floor(arr)` with a smooth continuous shadow lift (e.g., affine `NAVY_FLOOR + arr * (255.0 - NAVY_FLOOR) / 255.0` or a smooth C1 soft-knee curve keeping `max(R,G,B) >= 58` so `near_black == 0%` and `visor == 0.0` with zero flat solid blobs or sharp contour boundaries). Optional clean-up if framing stays cleanly below any limb/stars: widen the cloud crop slightly so `S030a` drops under `2.15×` upscale and clears the `2.34×` warning.
2. **Teach Pill (`49 K = −224.2 °C`) over `S033c` (`21.84–24.16 s`, extracted `23.10 s`) — HARD RULE FAIL (`Teach on screen` STYLE):**
   - On `S033c` (`PIA00143.jpg`), Uranus's bright illuminated crescent passes **directly behind and through the yellow `49 K = −224.2 °C` pill** (slicing behind `−224`), violating `studio/RULES.md` (*Teach on screen* STYLE: *"text stays off the subject"*) and the `J4300` brief (*"clear of captions and the crescent limb on `S033c`"*).
   - **Required fix:** Keep `TEACH_TEXT = "49 K = −224.2 °C"` rock-steady inside `BAND_Y0..BAND_Y1` (`20.40–24.16 s`, `3.76 s`), and reframe `S033c` (`PIA00143.jpg`) upward into the ample empty starfield above the crescent (~220–260 px higher within full-bleed and `<= 2.35×` upscale cap) so the crescent's lower tip clears the pill's top border for the entire `21.84–24.16 s` overlap.

---

## 3. Disposition & Next Step

- **`033_short03_blue_green_v02` (`c00963e1db80`):** REJECTED for Ben's UAT watch (no watch card added; PR `#1527` remains unmerged).
- **`J4307`:** Queued (`mini`, `assembly`, `033`, `edit`, `£0` spend) to rebuild `033_short03_blue_green_v03` with the 2 targeted visual fixes, re-run all 7 gates, stage to NAS + `OWB UAT/033_shorts_v05`, open a PR against `main`, and park for Chief Short PASS.
- **`J4300`:** Closed `done` after this ruling PR merges and `J4307` is recorded as the concrete follow-up.
