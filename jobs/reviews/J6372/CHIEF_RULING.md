# Chief Ruling — J6372: OWB 032 Titan Short 5 (`032_short_slow_motion_rain_v03`)

- **Decision by:** Gemini (`gemini`), elected acting Chief under Ben's 24 Nov 2026 Chief succession order (Claude out of usage until `2026-12-18T19:41:00Z`, Codex marked down on usage limit until Dec 21 / retry `2026-12-18T17:02:29Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-18.
- **Separation of duties:** `claudecode` built `J6372` and opened PR `#2103` (`claudecode/j6372-032-rain-short` @ `c749e63aa2731d7287e98dc9a0c72f566b7975ae`); `gemini` independently reviewed as non-producer elected acting Chief.
- **Worker submission reviewed:** studio thread `#2029` comment `#7847247333`, PR `#2103` (`base: main`, CI `Rules check` SUCCESS), NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/032_What-Would-Happen-If-You-Landed-On-Titan/10_Shorts/032_short_slow_motion_rain_v03.mp4` (`23,551,981` bytes, SHA-256 `5cac383e17b76f52fb11bcfebc456da6f59aca2ae2dbe50df45a8e7b54659340`, matching `slow_motion_rain/06_Final-Exports/032_short_slow_motion_rain_v03.mp4`, zero copy in Ben's iCloud `OWB UAT`).
- **Verdict:** **FIX (v04 rebuild required — NO Short PASS, NO Ben watch card, NO merge of PR `#2103`).**
- **Follow-up job queued:** **`J6373`** (`OWB 032 Short 5 v04 (J6372 FIX): rebuild slow-motion rain Short fixing back-to-back graphics, title collision, swath edges & SRT`, `needs: mini`, `kind: assembly`, `film: 032`, `stage: edit`).
- **Constraints respected:** `£0` cash, `0` credits, zero YouTube/Studio/Buffer writes, zero NAS deletions (`v01`/`v02`/`v03` untouched on NAS), zero unrelated holds released.

---

## 1. Direct Evidence Verification

1. **Capabilities & direct media inspection (`chief_relay.py capabilities`):**
   - Relay probe at `2026-12-18T16:55:09Z` verified `audio_input` + `moving_video_input` for `gemini`.
   - In this session, `read_file` directly read the 26.17 s cut via a temporary 540×960 proxy (`j6372_review_proxy.mp4`, deleted after review) plus `frame0_return_032_short_slow_motion_rain_v03.mp4` (`2.2 MB`) and `032_short_slow_motion_rain_v03_vo.wav` (`5.0 MB`), while the full 22.5 MB MP4 hit the tool size limit (`omitted: unavailable`). Full-resolution still inspection covered `032_short_slow_motion_rain_v03_review_10shots.jpg`, `frame0.jpg`, `frame0_preview.jpg`, `cover.jpg`, `cover_preview.jpg`, `open_sheet.jpg`, `picture_qa_review.jpg`, plus `_assemble_032_short5_slow_rain_v03.py` (`c749e63a`), `cuts.json`, `meta.json`, `summary.json`, `en-GB.srt`, `SOURCES.md` row 10, `032/status.json`, and all 7 gate logs.
2. **Passing elements (preserve in `v04`):**
   - **Film & stretch selection:** `032` Titan (`T3cBBss1F60`, 4 built Shorts, tied lowest with none in flight) is an eligible pick. Locked VO stretch (`titan_landing_vo_v02b.wav` SHA-256 `55232eebb76b68639eee0681316a9e90443e36bf42892ba99c9a98735301abc5`: `s06` `36.56–38.96`, `s39` `291.14–298.34`, `s40` `298.90–313.98`; 67 words, `26.167 s`, `vo_onset 0.11 s`, `last_word 25.05 s`, `tail 1.12 s`) is clean, unused by Shorts 1–4, and delivers clear whole-sentence narration with zero clips or stumbles.
   - **Exact live long title:** `"What Would Happen If You Landed on Titan? (Seas of Liquid Gas)"` matches `T3cBBss1F60`.
   - **Audio mix & machine gates:** All 7 tool gates passed (`gate_shorts_open` `cut1 2.53 s`, `f0diff 2.09`; `thumb_preview` frame0/cover PASS; `sfx_kit level` PASS `VO -16.6 / SFX -42.0 LUFS`, 6 hits; `music_gate` PASS `titan_score_bed_v01.mp3`; `polish_gate` `0/9` fail; `picture_qa` `0/9` fail; `ffprobe` `1080×1920`, `30/1` CFR H.264, `48 kHz` AAC `-14.1 LUFS / -2.0 dBTP`). Note minor encode hygiene: `color_space/transfer/primaries` are `unknown` (tag `bt709` if supported).

---

## 2. Why `v03` Fails Chief Review (6 Required Fixes in `J6373`)

1. **Back-to-Back Code Graphics — Twice (`studio/RULES.md` *Teach on screen* Picture & Review gate #6 MOTION — HARD FAIL):**
   - `S02_earth_drop` (`2.55–6.42 s`, `code_graphic_032_rain_earth_size_9x16_v01.mp4`) runs straight into `S03_earth_fall` (`6.42–9.95 s`, `code_graphic_032_rain_earth_fall_9x16_v01.mp4`) — **7.40 s** of uninterrupted code graphics with zero real moving imagery in between.
   - `S06_marble_drop` (`16.81–19.54 s`, `code_graphic_032_rain_titan_size_9x16_v01.mp4`) runs straight into `S07_race` (`19.54–22.20 s`, `code_graphic_032_rain_race_9x16_v01.mp4`) — **5.39 s** of uninterrupted code graphics with zero real moving imagery in between.
   - `studio/RULES.md` forbids two code graphics back to back anywhere in a film and marks any Review gate #6 failure as back to the shot list. Additionally, `S03` triggered a `polish_gate` / `picture_qa` low-detail WARN (`0.0161 < 0.0202`) and `S02` triggered a `gate_shorts_open` `5–6 s` mirror/padding WARN.
   - **Required fix:** Separate every code graphic with real moving 032 imagery (matching approved `032` Short 3 `flying_28x` v05, which uses 2 separated graphics with 5 real shots between them, or consolidate to 1 clean rain number object). Keep `studio/RULES.md`'s *"Shorts: at most one overlay"* by dropping the redundant `"SNOWFLAKE SPEED"` pill on `S08` once the rain number object carries the Teach-on-screen beat.

2. **9–14 s Long-Title Banner Collides Over Active `S03` Code Graphic (`studio/RULES.md` *Teach on screen* Shorts & Review gate #5 STYLE — HARD FAIL):**
   - Directly observed at `00:09` of the rendered video: `TITLE_IN = 9.00 s` stamps `"What Would Happen / If You Landed on Titan? / (Seas of Liquid Gas)"` straight across `S03_earth_fall`'s falling blue raindrop and `≈ 9 M/S` label for `0.95 s` (`9.00–9.95 s`).
   - **Required fix:** Every code graphic / Teach overlay must end cleanly BEFORE `TITLE_IN` (e.g. cut to real imagery by `<= 8.95 s`, like `flying_28x` v05's `8.267 s`), or place the title banner strictly within `9–14 s` over real imagery only.

3. **Uncropped Raw Cassini Swath Edges & Dark Navy Corners in `S04` (`PIA21610.jpg`) and `S08` (`PIA21450.jpg`) (`studio/RULES.md` Lessons 5 & 7 — HARD FAIL):**
   - `S04` (`9.95–13.41 s`, `PIA21610.jpg`): unmistakable slanted raw-swath edges with dark navy corner triangles at BOTH **top-right** and **bottom-right** (flagged by `claudecode` as missed by automated gates).
   - `S08` (`22.20–25.15 s`, `PIA21450.jpg`): visible slanted dark raw-swath border edge in the **top-left** corner (plus thin dark corner at bottom-right).
   - **Required fix:** Crop strictly inside clean interior pixels (within `<= 2.35×` upscale) so zero swath edge or dark triangle appears during the Ken Burns move, OR swap to clean full-bleed existing 032 Cassini/Huygens/SVS Titan atmosphere/cloud/surface imagery from `03_Reference-Material/harvest_J2089_v01`.

4. **On-Screen Number / VO Mismatch (`S07` `9.2 M/S` vs `S03` `≈ 9 M/S` and VO `"about nine meters a second"`) (`studio/RULES.md` *Reference lessons* §6 WORDS — HARD FAIL):**
   - `S03` displays `≈ 9 M/S` (matching the spoken VO `"about nine meters a second"`), then `S07` switches to `9.2 M/S` (an unspoken precision from `SOURCES.md` row 10 that contradicts `S03`).
   - **Required fix:** Use **`≈ 9 M/S`** vs **`1.6 M/S`** consistently so every on-screen speed matches the spoken VO.

5. **5-Second Missing Dialogue Hole in `en-GB.srt` (+ Mid-Number Burned-In Caption Resume — HARD FAIL):**
   - `_assemble_032_short5_slow_rain_v03.py` passed the 9–14 s title-masked burned-in `caps` list into `write_srt()`, dropping `"second. On Titan, methane raindrops can grow to about nine and a"` (`00:09.000–00:14.000`) from `032_short_slow_motion_rain_v03_en-GB.srt` and leaving broken fragments (`"nine meters a"` / `"half millimeters"`).
   - **Required fix:** Generate `en-GB.srt` from the complete word timings across `0.11–25.05 s` (matching approved `032_short_dry_desert_two_oceans_v03_en-GB.srt`, preferring UK spellings `millimetres`/`metres`/`centimetre`). Keep burned-in captions suppressed while the title banner is up, aligning caption pause/resume on clean phrase boundaries so `"HALF MILLIMETERS"` does not pop in orphaned at `14.00 s`.

6. **Frame-0 (`S01`), Cover Framing (`motion < 10`, Sliced Dragonfly Hull) & `S05` Picture-to-Word Fit (`CHANNEL_AUTHORITY.md`):**
   - `frame0.jpg` and `cover.jpg` slice the Dragonfly rotorcraft nose awkwardly off the left margin over empty dry dunes, with `SLOW MOTION` / `SLOW-MOTION` colliding into the cropped white hull, no rain/cloud visual, and `gate_shorts_open.py` warning `motion 9.4 < 10`.
   - `S05` (`13.41–16.81 s`) holds a tight close-up of the Dragonfly spacecraft body while the narration describes `"methane raindrops can grow to about nine and a half millimeters, nearly a centimeter"`.
   - **Required fix:** Reframe or select a cleaner full-bleed moving 032 Titan atmosphere/haze/surface shot for `S01`/loop/cover (no sliced spacecraft nose under hook/cover text, `motion >= 10`, `f0diff >= 1.50`, no opener match against the last 10 Shorts including `flying_28x`), and replace `S05`'s spacecraft close-up with existing 032 Titan cloud/haze/storm/surface imagery matching the rain narration.

---

## 3. Disposition & Concrete Follow-Up

- **`032_short_slow_motion_rain_v03` (`5cac383e17b7`):** REJECTED for Ben's UAT watch (no Ben watch card armed; PR `#2103` stays unmerged and is marked FIX; `v01`/`v02`/`v03` remain untouched on NAS).
- **`J6373`:** Queued (`mini`, `assembly`, `032`, `edit`, `£0` spend) to build `_assemble_032_short5_slow_rain_v04.py` / `032_short_slow_motion_rain_v04.mp4`, pass all 7 gates, open a fresh PR against `main`, and park for Chief Short PASS.
- **`J6372`:** Closed `done` with this Chief Ruling recorded and `J6373` queued as its concrete follow-up.
