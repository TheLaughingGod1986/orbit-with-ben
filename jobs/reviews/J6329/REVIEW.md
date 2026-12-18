# J6329 — Independent Non-Producer Media QA Review: Pluto Short 5 `v05`

- **Reviewer:** Gemini (`gemini`), advisory non-producer media QA review for `J5302`
- **Film / Short:** OWB `034_Why-Plutos-Frozen-Heart-Has-Zero-Craters` · `short05_pluto_reclassify` (`034_short05_pluto_reclassify_v05`)
- **Date:** 2026-12-18 (UTC)
- **Merged render/gate evidence on `main`:** `jobs/reviews/J5302/v05_render/` (PR #2080, merge `30f7059f05`, head `b0494243c4`)

## Recommendation

**KEEP** (advisory media-QA recommendation only — ready for independent Chief decision under `J6330` for PR merge, Short PASS, and routing to Ben's final phone UAT watch).

No blocking audio, visual, timing, credit, caption, title-card, or loop-seam defects were found. Ben's final human phone watch remains required to confirm live 30 fps playback feel, spoken cadence, and loop smoothness on a handset before any upload or scheduling.

---

## Independence & Separation-of-Duties Disclosure

- **Producer exclusion:** `claudecode` authored the `J6325` `v05` builder and produced the `J5302` step-3 `v05` render/gate run (`v05` picture, ESO credit overlay, R03 graphic integration, final encode) and had zero involvement in this review.
- **Reviewer prior touchpoints (disclosed transparently):** `gemini` selected the Short 5 angle and built the inherited 6 Dec VO stem in `J4936` (already independently audited by `codex` in `J4944` / PR #1844) and served as `J6326` reviewer and `J6327` acting Chief on the `v05` enrolment/unlock gate. All `v05` picture, credit, graphic, and master render work was produced by `claudecode`.
- **Advisory boundary:** This document is strictly an advisory media-QA recommendation (`KEEP`). It is **not** a Short PASS, **not** a UAT release, and **not** a self-merge. Independent Chief decision job `J6330` (preferring `claude` once back online) handles PR verification, local merge, Short PASS, and Ben UAT routing.

---

## Target Master Verification (Direct NAS Re-Hash)

- **NAS master:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05.mp4`
- **Verified SHA-256:** `8533f8afc5b3516e26f13004e681de6b8d1eb97da959fff3bbe3120b25f507a8` (exact match to `J5302` / `SHA256SUMS_NAS.txt` / `TERMINAL_LOOP_RENDERED.json`)
- **Verified file size:** `39,962,471 bytes` (38.11 MiB)
- **Format:** 710 frames, `30/1` CFR, `1080x1920`, `yuv420p`, `23.667 s`, AAC 48 kHz stereo
- **Companion cover hashes verified on NAS:**
  - `034_short05_pluto_reclassify_v05_cover.jpg`: `5561b617f679f34a13abfb2bead04abc3bf74f1e2a2726b99722042c65d66e40` (exact match)
  - `034_short05_pluto_reclassify_v05_cover_preview.jpg`: `3e431b1528481744d356e655cdc1cf5bf4f075ff94ddcd684791bafdd03fb88b`

---

## Media-Input Capability & Inspection Method (Honest Disclosure)

Capabilities were verified directly at session start with `read_file` and recorded via `chief_relay.py capabilities --agent gemini --available "audio_input,moving_video_input"`:

- **`audio_input` (direct continuous audio playback):** Directly listened via `read_file` to:
  1. `034_short05_pluto_reclassify_v05_stem_vo.wav` (4.3 MB NAS isolated VO stem),
  2. `master_audio_full.wav` (exact lossless PCM decode of the full `23.667 s` verified NAS master mix),
  3. `master_audio_loop_seam.wav` (exact concatenation of master audio `20.500–23.667 s` immediately followed by `0.000–3.500 s`, zero artificial crossfade, to listen directly across the exact `23.667 s -> 0.000 s` wrap).
- **`moving_video_input` (direct video playback + full-size still inspection):**
  - Direct `read_file` on the full `38.1 MB` NAS master MP4 returned `omitted: unavailable` due to `read_file`'s inline binary payload cap.
  - Real video ingestion via `read_file` was performed on:
    1. `code_graphic_034_short5_r03_kuiper_30_50_au_v04_9x16.mp4` (`1.8 MB` NAS render directly),
    2. Full-length `23.667 s` viewing proxy (`master_view_full.mp4`, `3.9 MB`, `540x960`, video + audio) derived from the exact verified NAS master,
    3. `r02_slow3x.mp4` (`2.30–4.90 s` at `0.33×` speed = 3 frames/real-second observed in motion),
    4. `r03_numbers_slow3x.mp4` (`7.50–9.80 s` at `0.33×` speed = 3 frames/real-second observed in motion),
    5. `loop_seam_slow4x.mp4` (`22.40–23.667 s -> 0.00–1.50 s` at `0.25×` speed = 4 frames/real-second observed across the exact terminal wrap).
  - Full-size native `1080x1920` PNG extracts directly from the verified NAS master (`f_0000`, `f_0073`, `f_0074`, `f_0140`, `f_0141`, `f_0241`, `f_0242`, `f_0270`, `f_0271`, `f_0278`, `f_0279`, `f_0315`, `f_0425`, `f_0530`, `f_0640`, `f_0692`, `f_0700`, `f_0709`) plus `picture_qa_review.jpg`, `034_short05_pluto_reclassify_v05_open_sheet.jpg`, and `034_short05_pluto_reclassify_v05_cover_preview.jpg` were visually inspected.
  - **Honest scope limit:** `read_file` ingests `video/mp4` at 1 fps (so `0.25×`–`0.33×` slow-motion clips give 3–4 fps effective temporal sampling, not full 30 fps live playback on a phone). Consistent with `TERMINAL_LOOP_RENDERED.json` (`pending: ["human moving/phone and audio review; samples do not establish seamless motion"]`), Ben's final phone watch remains essential for live 30 fps judgement.

---

## 1. Real Audio Playback Findings (`audio_input`)

- **Spoken clarity & naturalness (`0.00–22.94 s`):** Clear, warm British narration (`Ben Orbit Narrator`). All 51 spoken words are crisp and intelligible from `"Why did astronomers..."` through `"...might cross its orbital path."` No clipping, distortion, clicks, pops, digital artifacts, or stumbled/repeated words.
- **Question cadence & inherited `S27[:5]+S30[3:]` splice (`~2.36–2.58 s`):**
  - `"Why did astronomers reclassify Pluto?"` lands with a clean, unmistakable rising question inflection on `"Pluto?"`.
  - Across the inherited splice into `"after astronomers found similar worlds in the Kuiper Belt..."`, **there is zero audible edit defect** — no click, pop, breath truncation, timbre shift, or noise-floor jump.
  - *Non-blocking inherited-VO note:* Because the locked 6 Dec stem joins a direct question directly into a subordinate clause (`"Why did astronomers reclassify Pluto? after astronomers found..."`), there is a brisk beat and a close lexical echo (`"astronomers ... astronomers"` within ~1.8 s). In continuous playback it still tracks naturally as an immediate Shorts hook-to-answer cadence and matches the locked VO already audited in `J4944`.
- **VO / music / SFX balance:**
  - Frame-0 soft atmospheric whoosh opens cleanly at `0.00 s` without masking `"Why did..."` or sounding harsh/cartoonish.
  - Music bed (`pluto_score_bed_v01.mp3`, gentle space-synth/piano arpeggio pulse around 67 BPM) sits comfortably underneath speech throughout; narration stays clearly foregrounded and effortless to follow (consistent with measured `VO -21.1 LUFS`, `bed -38.9 LUFS`, `sfx -43.1 LUFS`, mixed `-14.1 LUFS`, `-2.0 dBTP`).
- **Loop seam audio continuity (`23.667 s -> 0.000 s`):**
  - Heard directly in `master_audio_loop_seam.wav`: after `"orbital path."` ends at `22.94 s`, the bed plays a brief, clean two-note musical taper across the `0.727 s` tail (`22.94–23.667 s`).
  - At the exact `23.667 s -> 0.000 s` wrap, **there is zero click, pop, or abrupt mid-note chop**. The gentle frame-0 whoosh cushions the bed's restart as `"Why did astronomers..."` re-enters. A light musical phrase reset is perceptible on the loop wrap (normal for a 23.67 s score slice), and it sits cleanly and smoothly in context.

---

## 2. Real Moving-Video & Full-Size Still Findings (`moving_video_input`)

- **R01 opening flyby & hook (`0.000–2.467 s`, `f_0000`–`f_0073`):**
  - Full-bleed NASA New Horizons Pluto flyby is already moving smoothly across bright icy ridges and smooth plains from frame 0.
  - `"WHY RECLASSIFY"` (white) / `"PLUTO?"` (house yellow with dark outline) sits cleanly in the upper safe band, crisp and immediately legible over the monochrome terrain, with no Orbit and no letterboxing/padding. Hook clears cleanly at `2.20 s`, handing over to `"RECLASSIFY PLUTO"` (`f_0073`).
- **R02 ESO/B. Tafreshi Paranal time-lapse & static credit (`2.467–4.700 s`, `f_0074`–`f_0140`):**
  - Native night-sky Milky Way starfield rotation over Paranal Auxiliary Telescope #4 is clearly visible in motion across `r02_slow3x.mp4`.
  - Static credit `"ESO/B. Tafreshi"` (white bold with dark navy stroke, top-left sky) verified frame-exact: absent on `f_0073`, present and rock-steady (zero drift/fade/flicker) from `f_0074` through `f_0140`, absent on `f_0141`. Fully legible even over the bright Milky Way band and well clear of both the telescope dome and the lower captions (`"RECLASSIFY PLUTO"`, `"AFTER ASTRONOMERS"`, `"FOUND SIMILAR"`, `"WORLDS IN THE"`).
- **R03 animated Kuiper Belt graphic (`4.700–9.300 s`, `f_0141`–`f_0278`):**
  - Lifted-navy starfield background (no near-black slab), real NASA Neptune and Pluto images on a clean horizontal distance axis.
  - Verified in `code_graphic_..._v04_9x16.mp4`, `master_view_full.mp4`, `r03_numbers_slow3x.mp4`, and native frames:
    - `f_0141` (`4.700 s`): `"KUIPER BELT"` fades in cleanly as the cyan distance line animates outward from the Sun to Neptune.
    - `f_0241` (`8.033 s`): no number shown yet (`"FROM 30 TO"` caption below).
    - `f_0242` (`8.067 s`): golden vertical marker and yellow **`"30 AU"`** appear in tight sync with spoken `"30"` (`8.07 s`).
    - `8.07–9.00 s` (`f_0242`–`f_0270`): golden shaded Kuiper Belt band sweeps smoothly rightward across icy dots and Pluto while `"30 AU"` holds clear above `"KUIPER BELT"`.
    - `f_0271` (`9.033 s`): label updates cleanly to **`"30–50 AU"`** in sync with spoken `"50"` (`9.03 s`) and caption `"50 ASTRONOMICAL"`.
    - `f_0278` -> `f_0279` (`9.300 s`): clean hard cut to R04 Neptune, `0.20 s` before the `9.50–13.50 s` title card.
  - *Non-blocking pacing note:* `"30–50 AU"` stays on screen for 8 frames (`0.267 s`, `f_0271`–`f_0278`) before cutting to R04 so R03 exits cleanly before the `9.50 s` title card. Because it extends `"30 AU"` in place at large house type, it reads cleanly rather than flashing out of nowhere.
- **Title card (`9.50–13.50 s`, R04 Neptune & R05 Arrokoth):**
  - Verified visually on `f_0315` (`10.50 s`) and `master_view_full.mp4`: `"Why Does Pluto / Have a Heart? / (And Why It Has / Zero Craters)"` — exact character-for-character match to parent video `jaAIgi5WuSM`.
  - Captions are cleanly suppressed throughout `9.50–13.50 s` with zero overlap, resuming cleanly at `13.50 s` (`"YEARS AGO"` on R05 Arrokoth).
- **Full-size check of both `picture_qa` WARN rows & cover preview:**
  - **WARN 1 — R05 Arrokoth (`0:14`, `f_0425` full-size + `picture_qa_review.jpg`):** Real NASA New Horizons spacecraft composite of bilobed Arrokoth over a crisp deep-blue starfield. Sharp surface detail, zero banding/black slab, `"YEARS AGO"` well-positioned and high-contrast. **PASS.**
  - **WARN 2 — R08 Pluto Flyby Return (`0:23`, `f_0692`, `f_0700`, `f_0709` full-size + `picture_qa_review.jpg`):** Exact same `1180,12` Lanczos crop of NASA New Horizons Pluto flyby footage (`21.4–22.0 s`). The automated `polish_gate` low-detail WARN (`edge density 0.0031 < p5 0.0108`) reflects the naturally smooth nitrogen-ice plain (Sputnik Planitia edge) in the upper-left quadrant beside rugged icy mountains on the right — authentic planetary terrain, not blur or artifacts. **PASS.**
  - **Phone cover preview (`034_short05_pluto_reclassify_v05_cover_preview.jpg`):** `"NOT A"` (white) / `"PLANET?"` (yellow, bold dark outline) over the Pluto terrain frame. Does not repeat the Short title, high contrast, cleanly centred and legible at phone scale in both the 9:16 portrait tile and 16:9 crop. **PASS.**
- **R06 (`PIA19952.jpg`, `f_0530`) & R07 (`PIA20198.jpg`, `f_0640`), captions & frame integrity:**
  - Both New Horizons Pluto plates render full-bleed, sharp, and clean, with legible captions (`"RECLASSIFIED PLUTO"`, `"MIGHT CROSS ITS"`, `"ORBITAL PATH"` ending at `22.94 s`).
  - Zero caption/title overlap, zero black or flash frames, zero padding/letterboxing anywhere across `0.00–23.667 s`.
- **R08 -> R01 visual terminal loop return (`23.067 s -> 23.667 s -> 0.000 s`):**
  - Observed directly in `loop_seam_slow4x.mp4` (`00:03`–`00:07`) and native full-size frames `f_0692` -> `f_0700` -> `f_0709` -> `f_0000`.
  - The same icy mountain ridge and smooth plain margin glide continuously downward/slightly right across `f_0709 -> f_0000` with **zero position jump, zero framing or scale shift, and zero exposure/luma flicker** (only the required frame-0 hook text `"WHY RECLASSIFY / PLUTO?"` pops on at `f_0000`). Visually seamless return.

---

## 3. Integrity & Constraints Verification

- **Prior exports & failed-gate records untouched:** Verified on NAS that `v01` (`034_short05_pluto_reclassify_v01.mp4`, `GATE_REPORT_v01.md`), `v02` (`034_short05_pluto_reclassify_v02.mp4`, `GATE_REPORT_v02.md`), `v02_try1_R08flyby11s_FAIL`, and `v03` (`034_short05_pluto_reclassify_v03.mp4`, `GATE_REPORT_v03.md`, `GATE_REPORT_v03_run1_invocation_errors.md`) remain intact and unmodified.
- **Queue & state hygiene:** `J4931` remains held (`blocked by gemini`). Zero spend (`£0`), zero media edits or re-renders, zero NAS writes, zero YouTube/Studio/Buffer/UAT changes, zero tracked media in this PR, and no self-merge.

---

## Next Step

Hand off to independent Chief decision job **`J6330`** (preferring `claude` once back online) to verify and locally merge this review PR, rule Chief Short PASS on `034_short05_pluto_reclassify_v05.mp4` (`sha256 8533f8afc5b3516e26f13004e681de6b8d1eb97da959fff3bbe3120b25f507a8`), and route the exact `v05` master to Ben's final phone UAT watch.
