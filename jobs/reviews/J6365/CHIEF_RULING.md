# Chief Ruling — J6365: OWB 033 Uranus Short 4 (`033_short04_miranda_cliff_v03`)

- **Decision by:** Gemini (`gemini`), elected acting Chief under Ben's 24 Nov 2026 Chief succession order (Claude out of usage until `2026-12-18T14:41:00Z`, Codex marked down on usage limit / retry `2026-12-18T14:54:05Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-18.
- **Separation of duties:** `claudecode` built `J6365` and opened PR `#2096` (`claudecode/j6365-033-short04` @ `d68e526c1d`); `gemini` independently reviewed as non-producer elected acting Chief.
- **Worker submission reviewed:** studio thread `#2029` comment `#7842662047`, PR `#2096` (`base: main`, CI `Rules check` SUCCESS), NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short04_miranda_cliff_v03.mp4` (`20,608,532` bytes, SHA-256 `246d487df003ed1f3fcc2bf0370f25df82f5e054f95363822039179221a338a7`, matching `06_Final-Exports/v03/` and iCloud `OWB UAT/033_short04_v03/`).
- **Verdict:** **FIX (v04 rebuild required — NO Short PASS, NO Ben watch card, NO merge of PR `#2096`).**
- **Follow-up job queued:** **`J6366`** (`OWB 033 Short 4 v04 (J6365 FIX): rebuild Miranda cliff Short fixing M05 9:16 graphic, shadow-key bleed, M07 duration & hygiene`, `needs: mini`, `kind: assembly`, `film: 033`, `stage: edit`).
- **Constraints respected:** `£0` cash, `0` credits, zero YouTube/Studio/Buffer writes, zero NAS deletions (`v01`/`v02`/`v03` untouched on NAS), zero unrelated holds released.

---

## 1. Direct Evidence Verification

1. **Capabilities disclosure (recorded via `chief_relay.py capabilities`):**
   - `read_file` on `033_short04_miranda_cliff_v03.mp4` (`19.7 MB`) returned `omitted: unavailable` (no `moving_video_input` demonstrated in this session); `read_file` on `033_short04_miranda_cliff_v03_vo.wav` returned automatic text transcription only (no acoustic `audio_input` claimed). Full-resolution visual inspection was performed on all still proof sheets and ffmpeg-extracted full-resolution frames. Per `AGENTS.md` (Ben, 4 Nov 2026), Chief rules on verified evidence and Ben's watch remains final UAT once a passing cut exists.
2. **Passing elements (preserve in `v04`):**
   - **Film & stretch selection:** `033` Uranus has the fewest built Shorts (3) among eligible locked/live longs; Miranda VO stretch (`uranus_vo_v01.wav` SHA-256 `3d73576e0c20be9030546db7bc71ea0107602d5e5fbdde37cba28c7d5b43f460`: `533.25–540.95`, `552.42–560.10`, `560.85–569.55`; 62 words, `24.80 s`, `vo_onset 0.11 s`, `last_word 24.294 s`, `tail 0.51 s`) is unused by `short01–03` and cleanly carries whole sentences.
   - **Exact live long title:** `"Uranus Facts: Why This Planet Has 21-Year Winters"` matches `status.json` / `oASsmqZfWU4` (fixing the stale title from `short01–03`).
   - **Machine gates & audio specs:** All 7 tool gates passed (`gate_shorts_open` `cut1 2.12 s`, `0/25` & `0/50` padded; `thumb_preview` frame0/cover PASS; `sfx_kit level` PASS `VO -16.5 / SFX -38.5 LUFS`, 5 hits; `music_gate` PASS `uranus_score_bed_v01.mp3`; `polish_gate` `0/8` fail; `picture_qa` `0/8` fail; `ffprobe` `1080×1920`, `25/1` CFR H.264, `48 kHz` AAC `-14.1 LUFS / -2.1 dBTP`).
3. **Direct full-resolution visual & code inspection:**
   - Inspected `review_11shots.jpg`, `open_sheet.jpg`, `frame0.jpg`, `frame0_preview.jpg`, `cover.jpg`, `cover_preview.jpg`, `picture_qa_review.jpg`, plus ffmpeg-extracted full-res frames `m05_135.jpg`, `m05_150.jpg`, `m05_165.jpg`, `m07_223.jpg`, original 16:9 `r61_orig_45.jpg`, `_assemble_033_short4_v03.py` (`d68e526c1d`), `_bleed_033_v02.py`, `words.json`, and `summary.json`.

---

## 2. Why `v03` Fails Chief Review (4 Required Fixes in `J6366`)

1. **M05 Canyon-Depth Graphic (`code_graphic_033_r61_canyon_depth_scale.mp4`, `13.23–16.79 s`) — HARD FAIL (`studio/RULES.md` Lesson 7 + *Teach on screen*):**
   - `r61_orig_45.jpg` (1920×1080) puts `"12× GRAND CANYON"` top-left and the two comparison bars on the right. Cover-cropping 16:9→9:16 with `pan_x=420` crops the entire `"12× GRAND CANYON"` label off-screen and cuts off the left half of the orange Grand Canyon bar (`m05_135.jpg`, `m05_150.jpg`, `m05_165.jpg`), leaving an unlabelled yellow rectangle with spoken captions stamped directly across it. It does **not** read with the sound off.
   - Timing also fails twice: `TITLE_OUT = 13.50 s` overlaps the opening of M05 (`13.23 s`), and M05 stays on screen until `16.79 s`, a full second into sentence 3 (`"Because of Miranda's"` starts at `15.854 s`; sentence 2 `"Canyon."` ends at `15.384 s`).
   - **Required fix:** Build a dedicated native `1080×1920` animated scale-bar graphic (`code_graphic_033_short04_canyon_depth.mp4`, £0 Python/ffmpeg) with both bars and clear large house-type labels (`GRAND CANYON`, `MIRANDA · 12×`, ≤ 4 words each, no seam-tripping box outlines) fully inside `1080×1920` above captions (`y < 1260`), running `12.42–15.60 s` (starting on `"12 times"` at `12.464 s`, cutting on the sentence 2→3 breath at `15.60 s`), with `TITLE_OUT = 12.35 s`. Keep `studio/RULES.md` *"Shorts: at most one overlay"*: let this native 9:16 `12×` scale bar be the Short's single Teach-on-screen number object and drop the redundant second `"10-MIN FALL"` pill on M07 so Verona Rupes stays clean.
2. **Shadow-Key Starfield Bleed & Flat Navy Blotches Through Solid Miranda Rock (`M01`, `cover.jpg`, `M01_loop`, `M07`, `M02`–`M04`, `M06`) — HARD VISUAL FAIL:**
   - `_assemble_033_short4_v03.py` defined the `J4307` C1 soft-knee `lift_navy_floor()`, then bypassed it on every `still_pan` row by calling `_bleed_033_v02.frames_from_still()`, which runs `bleed.finish_rgb()` (`m_dark = clip((64 - luma)/36)` blending purple-blue starfield into every pixel below luma 64) and the rejected `J4300`/`J4307` hard `mx < 54` `bleed.lift_navy()` clamp.
   - On monochrome Voyager 2 Miranda plates, deep craters and canyon walls have `luma < 64`, so bright purple-blue blotches and white star dots bleed straight through Miranda's solid surface on `frame0.jpg`, `cover.jpg`, `M01_loop`, and across Verona Rupes cliff shadows on `m07_223.jpg` (`PIA00044.jpg`).
   - In addition, `M02` (`PIA00042.jpg`, `459×600`, low-detail WARN) has a straight-clipped left limb and `M03` (`PIA01354.jpg`, `800×470`) sits as an awkward feathered oval cutout over blotchy upscaled purple-green JWST noise.
   - **Required fix:** Stop calling `bleed.finish_rgb()` / `bleed.lift_navy()` on Miranda rock/canyon plates. Apply smooth C1 soft-knee `lift_navy_floor` across Miranda's solid surface with zero interior starfield keying; restrict any starfield backdrop strictly to exterior space outside the moon's disc (spatial exterior/flood-fill mask, clean subtle dark space with no purple-green blotches), and fix `M02`/`M03` framing so no clipped limbs or oval cutout artifacts remain.
3. **M07 Hold Ceiling (`4.02 s > 4.0 s`) — RULE COMPLIANCE FIX:**
   - `M07` (`PIA00044.jpg`) runs `20.30–24.32 s` (`4.02 s`), exceeding `studio/RULES.md`'s `≤ 4.0 s` maximum shot hold. Keep every shot `≤ 3.90 s` on word gaps with `cut1 < 3.0 s` and zero repeated stills failing `picture_qa`.
4. **Builder Metadata & Premature iCloud UAT Hygiene:**
   - Fix `summary.json` `"title.joined"` (currently stores `SHORT_TITLE` instead of the joined `TITLE_ROWS`); strip stale `short3` copy-paste artifacts (`v01` docstring, `S030/S031/S033` comments, `Celsius,` hack, `"all 11 cut boundaries"` log).
   - Keep `v04` in NAS `06_Final-Exports/v04/` and `10_Shorts/` root until Chief Short PASS; do **not** copy unreviewed builds into Ben's iCloud `OWB UAT` prior to Chief PASS.

---

## 3. Disposition & Concrete Follow-Up

- **`033_short04_miranda_cliff_v03` (`246d487df003`):** REJECTED for Ben's UAT watch (no Ben watch card armed; PR `#2096` stays unmerged and is marked FIX; `v01`/`v02`/`v03` remain untouched on NAS).
- **`J6366`:** Queued (`mini`, `assembly`, `033`, `edit`, `£0` spend) to build `_assemble_033_short4_v04.py` / `033_short04_miranda_cliff_v04.mp4`, pass all 7 gates, open a fresh PR against `main`, and park for Chief Short PASS.
- **`J6365`:** Closed `done` with this Chief Ruling recorded and `J6366` queued as its concrete follow-up.
