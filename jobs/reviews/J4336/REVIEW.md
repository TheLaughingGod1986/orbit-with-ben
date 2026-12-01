# Non-Producer QA Review — J4336: OWB 028 Short `lift_headlights_14kms_v01`

- **Reviewed by:** MacBook worker (`macbook`, Gemini) — non-producer QA reviewer (separation of duties verified: `claudecode` built `J4332` and opened PR `#1552`).
- **Date (UTC):** 2026-12-01.
- **Exact cut inspected:** `/Volumes/data/mac-mini-archive/youtube-staging/028/lift_headlights_14kms_v01/028_short_lift_headlights_14kms_v01.mp4`
  - **SHA-256:** `ad398f4150406b4986f9da1fcc7c738254cf463aedef2755e5fecdd945c5bef8` (`35,741,758` bytes, `26.667 s`, `1080×1920`, `30/1` CFR H.264, `48 kHz` stereo AAC) — exact match to PR `#1552` `sha256_manifest.json` and `issuecomment-7322859146`.
  - **Phone preview (`_PHONE.mp4`):** SHA-256 `7625834e1efcb24316da39293f9e20569c2656ee6c593b909ee729ddd0e217ba` (exact match).
  - *(Note: on the MacBook, iCloud `OWB UAT/028_short_lift_headlights_14kms_v01/028_short_lift_headlights_14kms_v01.mp4` resolved as a zero-byte un-downloaded stub `e3b0c442...`; all independent checks ran directly on the verified NAS staging master above.)*
- **Verdict:** **FIX (DO NOT PASS — v02 rebuild required; PR `#1552` stays unmerged; no UAT staging or Ben watch card).**
- **Constraints honoured:** `£0` cash, `0` credits, zero YouTube/Studio/Buffer uploads or schedule changes, zero NAS deletes, PR `#1552` untouched.

---

## 1. Independent Re-Run of the 7 Unmodified Gates on Exact SHA `ad398f41...`

| # | Gate | Independent Result | Exact Notes |
|---|---|---|---|
| 1 | `gate_shorts_open.py check --air-date 2026-12-14` | **PASS (2 warns)** | `dur=26.67s`, `audio=-16.7dB`, `motion=8.36`, `f0diff=1.57`, `cut1=2.53s`, `vo_onset=0.03s` (mix), `0/27` (1 fps) & `0/54` (2 fps) padded, `visor=0.0`. Warns: (a) `26.67s` outside `16.0–19.0s` band (allowed by brief's `22–27s` target, `<40s`); (b) **`motion=8.36 < 10`** in first second. |
| 2 | `thumb_preview.py short --score` | **PASS on `_open.jpg` / MISSING custom cover** | `_open.jpg`: `saturation=42.3`, `near_black=16%`. **No custom cover (`*_cover.jpg`) was built or scored**, violating the J4332 brief (*"custom cover"*). |
| 3 | `polish_gate.py` | **PASS (1 warn)** | `0/9` fail; 1 benign warn `s03_sdo_solar_flare` (`7.6 s`, low detail `0.0158 < film p5 0.0166`). Note: `r09`/`r05`/`r07` only passed because `_assemble.py` applied `gblur=sigma=2` at source size, making them visibly soft. |
| 4 | `picture_qa.py` | **PASS (1 warn)** | `0/9` fail; same benign `s03_sdo_solar_flare` (`0:08`) warn. |
| 5 | `music_gate.py` | **PASS** | `gliese_score_bed_v03.mp3`, `497.8 s`, `~70.6 BPM`, brief `Pace: 64-74 BPM`. |
| 6 | `sfx_kit.py level` | **UNVERIFIABLE ON PACK (missing stems)** | `_assemble.py` wrote `stem_vo.wav`, `stem_sfx.wav`, `stem_bed.wav` only to Mini scratch and never copied them into the NAS / staging pack (`studio/RULES.md` *Polish pass* §1: *"Assemblers keep VO, music and SFX as separate stems in the pack"*). Independent `ffmpeg loudnorm` on the exact MP4 confirms `-14.29 LUFS / -1.89 dBTP / LRA 3.10 LU`, but stem-level verification could not be re-run without the 3 stems. |
| 7 | `dark_run` + `ocr` | **PASS** | Independent `dark_run`: `800` frames, `worst_run=0`, `hits=[]`. Producer `ocr` receipt: `267` frames, `0` hits (regex checks URLs/IDs only, not cropped graphic text). |

Live parent long check (`05_Analytics/owb/snapshots/2026-12-01.json`): `F-jImX5h7ws` is Public (`2026-11-29T18:00:15Z`) with exact live title **`What Happens When a Star Enters Our Solar System?`** (matches the `9.0–14.0 s` title card verbatim).

---

## 2. Direct `audio_input` & `moving_video_input` Review

Direct native `read_file` ingestion was run on:
1. Exact NAS master `028_short_lift_headlights_14kms_v01.mp4` (`video/mp4`, `26.667 s`, `1080×1920`).
2. Extracted stereo mix `mix_audio.wav` (`audio/wav`, `48 kHz` PCM).
3. Seamless loop-seam clip `loop_seam.mp4` (`video/mp4`, `24.17–26.67 s → 0.00–2.50 s`).
4. J4332 sheets (`_open.jpg`, `_2fps.jpg`, `_PHONE.jpg`, `picture_qa_review.jpg`) and 12 freshly extracted full-resolution `1080×1920` frames (`0.00`, `2.55`, `5.00`, `6.10`, `10.50`, `12.10`, `14.00`, `16.50`, `18.00`, `20.50`, `24.50`, `26.55 s`).

### Audio & VO (`audio_input`) — **PASS (REUSE VO & MIX RECIPE IN v02)**
- All 66 spoken words (*"Gliese 710 hardly drifts at all. It is coming towards us at about 14 kilometers every second, more than 50,000 kilometers an hour, and almost none of that motion is sideways. When something barely moves across your view but keeps getting closer, it is heading for you, like a car on a long, straight road at night. Its headlights do not slide left or right. They just grow."*) sound crisp, clear, and unclipped.
- Every pause-tightening splice in `SEGMENTS` (`78.98–109.26 s`, cross-checked against `gliese_words_list.json`) preserves `0.04 s` pre-roll and `0.06 s` tail margin, with zero audible pops, clicks, or clipped syllables.
- Balanced mix (`-14.29 LUFS`, `-1.89 dBTP`, `LRA 3.10 LU`), restrained house SFX (frame-0 whoosh + 2 subtle ticks), and smooth music bed continuity across the `26.67 s → 0.00 s` loop seam.
- **Keep the VO splice recipe, bed, and SFX mix in `v02` — just save `stem_vo.wav`, `stem_sfx.wav`, and `stem_bed.wav` into the NAS/staging pack.**

### Moving Video & Full-Res Framing (`moving_video_input`) — **FIX REQUIRED (6 DEFECTS)**

1. **`F1_cropped_irrelevant_kdwarf_graphic` (`15.812–19.024 s`, `s06_code_graphic_028_r07_kdwarf_v02`) — HARD VISUAL & RULE FAIL:**
   - Full-res frames `16.50 s` and `18.00 s` show the 9:16 centre crop of the 16:9 mass-comparison graphic slices both stars in half at the left and right edges, **chops the right-side `"Gliese 710"` label mid-word to `"Gl"` against the right border**, slices both bottom mass bars, and flashes blurred yellow **`60% Sun's mass`** + **`Mass`** while the narrator says *"keeps getting closer, it is heading for you, like a car"*.
   - Violates `studio/RULES.md` (*Teach on screen*, *CHANNEL_AUTHORITY*, and *Per-chapter teaching gate*: on-screen words must match the VO and nothing may be cropped mid-word).
   - **Fix:** Remove `code_graphic_028_r07_kdwarf_v02.mp4` completely.

2. **`F2_blurred_r05_our_night_sky_collision` (`9.188–12.480 s`, `s04_code_graphic_028_r05_drift_path_sky_v02`, plus `2.544–5.936 s`, `s02_r09`) — HARD VISUAL & RULE FAIL:**
   - At `11.5–12.48 s` (full-res frame `12.10 s`), `r05`'s burned-in yellow **`Our night sky`** appears at the top for `< 1 s` before hard-cutting away, creating three competing text layers (`Our night sky` + `What Happens When a Star Enters Our Solar System?` + `IS SIDEWAYS`) while the narrator discusses sideways drift, not our night sky.
   - All three reused 16:9 code graphics (`r09`, `r05`, `r07`) are noticeably soft/blurry because `_assemble.py` applied `gblur=sigma=2` at source size to bypass `polish_gate` ellipse-grid seam flags.
   - **Fix:** Replace the blurred 16:9 cropped `r09`/`r05`/`r07` graphics with **sharp, native `1080×1920` 9:16 code graphic(s)** (no `gblur=sigma=2`, lifted-navy sky with fine grain, zero leftover long-form labels, matching the spoken radial-motion / approaching-headlights concept). Never put two code graphics back-to-back.

3. **`F3_teach_card_crosses_cut_and_duplicates_caption` (`4.666–7.056 s`, `14 KM / EVERY SECOND`) — HARD RULE FAIL (`studio/RULES.md` *Teach on screen*):**
   - Full-res frames `5.00 s` and `6.10 s` show `14 KM / EVERY SECOND` sitting directly over the orange Gliese 710 disc at `5.00 s`, then **straddling the hard scene cut at `5.936 s`** onto `s03_sdo_solar_flare` (`6.10 s`), where `EVERY SECOND` simultaneously appears in the bottom caption directly underneath it.
   - **Fix:** Confine the single `14 KM / EVERY SECOND` Teach overlay cleanly to one shot inside the 16:9 centre band (never crossing a cut, off the central subject, clear of `0–2 s`, `9–14 s`, and captions, `<= 4.0 s` with `0.30 s` fades).

4. **`F4_gaia_oval_dark_bands_and_low_open_motion` (`0.00–2.544 s`, `22.316–26.640 s`, `s01_gaia_motion`, `s08_gaia_motion_1_6my`, `s_loop`) — FULL-BLEED & OPENING MOTION DEFECT:**
   - Full-res frames `0.00 s`, `24.50 s`, and `26.55 s` show solid dark curved bands above the top edge and below the bottom edge of the ESA Gaia Mollweide oval (`upscale 0.89`), visible behind `"THIS STAR IS"` and along the bottom edge. `gate_shorts_open.py` also warns `motion=8.36 < 10` in the first second (`0.0–1.0 s`).
   - **Fix:** Zoom/crop into the Gaia star-field by ~18–22% (`~1.05–1.10×`, well under the `2.35×` cap) so real star-field fills 100% of `1080×1920` top-to-bottom with zero dark oval borders, and add a smooth push-in/drift or select a higher-motion clean stretch so `motion >= 10` clears the first-second warn.

5. **`F5_uncredited_eso_and_headlights_picture_mismatch` (`12.480–15.812 s` `s05_eso_lasilla_ntt`; `19.024–25.640 s` `s07_sdo_solar_flare` + `s08_gaia_motion`) — COPYRIGHT & VISUAL-STORY DEFECT:**
   - `s05_eso_lasilla_ntt` uses **ESO footage** (`eso_lasilla_ntt.mp4`) with **zero on-screen credit**, while `studio/RULES.md` (*Polish pass* §5) records: *"ESO explicitly rejects description-only YouTube credit (https://www.eso.org/public/copyright/)"* and Shorts carry no corner credits. In addition, the dark corrugated observatory roof fills the lower-left half of `14.00 s` during *"When something barely moves across your view"*.
   - Under *"like a car on a long, straight road at night. Its headlights do not slide left or right. They just grow."* (`18.5–25.64 s`), NASA SDO solar flare footage (`20.50 s`) and the Gaia all-sky oval map (`24.50 s`) do not illustrate the approaching-headlights / growing-point-of-light analogy.
   - **Fix:** Drop `eso_lasilla_ntt.mp4` (avoiding the ESO on-screen credit conflict). Pair NASA/ESA moving star/solar plates with clean native 9:16 code graphic(s) (never back-to-back) that directly show (a) a star moving straight toward the viewer with zero sideways drift and (b) approaching night-road headlights / growing star glow for *"like a car on a long, straight road at night. Its headlights do not slide left or right. They just grow."* (Note: existing `night_road_veo_v01.mp4` is 720p so cannot cover-crop 9:16 without exceeding `2.35×`; a native 9:16 code graphic costs £0 and solves both the analogy and the 720p limit cleanly.)

6. **`F6_missing_pack_stems_and_custom_cover` (MISSING PACK ARTIFACTS):**
   - Save `stem_vo.wav`, `stem_sfx.wav`, and `stem_bed.wav` into `stems/` in both the NAS working folder (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/10_Shorts/lift_headlights_14kms/06_Final-Exports/stems/`) and staging pack with SHA-256 hashes in `sha256_manifest.json`, so `sfx_kit.py level` and VO-stem `gate_shorts_open.py` checks are reproducible by non-producer reviewers.
   - Generate a custom cover `028_short_lift_headlights_14kms_v02_cover.jpg` and score it with `thumb_preview.py short ... --score`.
   - *(Metadata note for Chief/staging: `planned_title` `"Gliese 710 Is Coming at 14 km Every Second"` is a statement; `studio/RULES.md` §Shorts feed Keeper score prefers a question title such as `"Why Doesn't This Approaching Star Seem to Move?"` or `"How Fast Is Gliese 710 Coming Toward Us?"`.)*

---

## 3. Channel Rule Gate Scores (`studio/RULES.md`)

- **Teach on screen (Short):**
  - **DATA (`14 KM / EVERY SECOND`):** **FAIL** (straddles cut at `5.936 s`, sits on subject disc at `5.00 s`, duplicates `"EVERY SECOND"` caption at `6.10 s`).
  - **STYLE:** **FAIL** (cropped `"Gl"` and irrelevant `"60% Sun's mass"` at `15.81–19.02 s`; `"Our night sky"` collision at `11.5–12.48 s`; `gblur=sigma=2` softened graphics; top/bottom Gaia oval dark bands).
  - **MOTION:** **WARN/FIX** (first-second `motion=8.36 < 10`).
- **Polish pass (Short):**
  - **SFX:** **UNVERIFIED ON PACK** (audio sounds balanced by ear, but `stem_vo/sfx/bed` missing from NAS/staging pack).
  - **GRAIN / FINISH:** **FAIL** (`gblur=sigma=2` workaround on 16:9 crops; uncredited ESO footage at `12.48–15.81 s`; missing custom cover).
- **Captions at phone 9:16:** **PASS on legibility/safe-zone** (white bold outlined 3-word chunks capped at 0.66 W are crisp and legible, with no faces obstructed; fix F1/F2/F3 text collisions above them).

---

## 4. Disposition & Hand-Back

- **`028_short_lift_headlights_14kms_v01.mp4` (`ad398f41...`):** **FIX — NOT PASSED.** PR `#1552` remains unmerged (left open for Chief to supersede/close); `v01` is NOT copied to UAT or staged for Ben's watch.
- **Follow-up job queued back to `claudecode`:** v02 rebuild (`£0`, reusing the PASSed VO splice recipe and `gliese_score_bed_v03.mp3` + house SFX kit, resolving `F1`–`F6`, re-running all 7 unmodified gates, and parking for non-producer QA + Chief Short PASS).
