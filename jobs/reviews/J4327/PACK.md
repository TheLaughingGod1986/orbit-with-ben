# J4327 — Assembly Pack: OWB 029 E1 Short B Betelgeuse (`029_e1_betelgeuse_v03`)

- **Job:** `J4327` (implements all 5 Acting Chief FIX items from `jobs/reviews/J4317/CHIEF_RULING.md`)
- **Producer:** `gemini` (Mac mini, clean worktree on `/Volumes/MiniWork/scratch/J4327_owb029_v03`; root disk untouched)
- **Date (UTC):** 2026-12-01
- **Status:** **PARKED FOR NON-PRODUCER CHIEF SHORT PASS** (separation of duties: `gemini` built `v03`, so a non-producer Chief reviews and grants Short PASS; no upload, no schedule, no Ben watch card, no UAT copy)
- **Spend:** £0 / 0 credits
- **Prior cuts untouched:** `029_e1_betelgeuse_v01` and `029_e1_betelgeuse_v02` (`1a2a6ad8c17e4670f65dca3dbff585d5746fdb67f3a05115397e223728faeed0`) remain byte-identical on the NAS.

---

## 1. Deliverables & SHA-256 Checksums

- **NAS export directory:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v03/06_Final-Exports/`
- **Master MP4:** `029_e1_betelgeuse_v03.mp4` (`1080×1920`, `25 fps` CFR, `16.08 s`, `402` frames, `AAC -14.10 LUFS / -2.20 dBTP`)
  - SHA-256: `4d551d7745036469d558fdf3cd08a8761b43968a8acddd072c1d855e7e8a9502`
- **Frame 0 JPEG:** `029_e1_betelgeuse_v03_frame0.jpg`
  - SHA-256: `37a5876e90fb52cb30b53073a3ab5cb8cb2b57102088100fbc2e789086f13a10`
- **Short Cover JPEG:** `029_e1_betelgeuse_v03_cover.jpg`
  - SHA-256: `a7c00e9bef9ee253e68bd1d94b8758ff6863b3cb4bea52f7ed155465b002d7d9`
- **VO Stem (VERBATIM from Chief blind-listen PASSed `v02`):** `029_e1_betelgeuse_v03_vo.wav`
  - SHA-256: `e187f7ac59b1dc664a6a0c44997b655a093ec3ea90ad4be7d24a2bbb6217488e` (exact match to `029_e1_betelgeuse_v02_vo.wav`; zero re-cutting or re-timing)
- **Music Bed Source (own 029 bed):** `05_Music/betelgeuse_score_bed_v01.mp3`
  - SHA-256: `c57755de833b12f9cccf23924958e90714654c2fbf51e5a8d1378a4b1187311b`
- **Reproducible Assembler (`F4`):**
  - Git: `02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v03/_assemble_029_e1_betelgeuse_v03.py`
  - NAS: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v03/_assemble_029_e1_betelgeuse_v03.py`
  - SHA-256 (verified identical in git and NAS): `f2de89f1fe79b15f9695db487971df6becb673f9b56713afd177032f71810bd2`

### Proof Sheets on NAS (`06_Final-Exports/`)
- `029_e1_betelgeuse_v03_review_8shots.jpg` (all 8 shots at 360×640 phone width)
- `029_e1_betelgeuse_v03_open_sheet.jpg` (`gate_shorts_open.py` open sheet)
- `029_e1_betelgeuse_v03_frame0_preview.jpg` & `029_e1_betelgeuse_v03_cover_preview.jpg` (`thumb_preview.py` phone-size sheets)
- `029_e1_betelgeuse_v03_picture_qa/picture_qa_review.jpg` & `PICTURE_QA.md`
- Full-res `1080×1920` verification frames: `proof_f0_0p04s.jpg`, `proof_s02_2p40s.jpg`, `proof_s03_4p50s.jpg`, `proof_s05_title_9p50s.jpg`, `proof_s06_moon_title_11p20s.jpg`, `proof_s06_moon_clear_12p70s.jpg`, `proof_s07_teach_14p10s.jpg`, `proof_s08_endcard_15p70s.jpg`

---

## 2. Verification of All 5 J4317 FIX Items

| Fix | Requirement (`J4317/CHIEF_RULING.md`) | `v03` Implementation & Visual Verification |
|---|---|---|
| **F1** | Exact live parent long title of `vP1BbqZ_dnM`: **`Is Betelgeuse About to Explode? (We'd See It in the Daytime Sky)`** on mid-Short title (`9–14 s`, never starting at `8.0 s`) and end card (`15.28–16.08 s`), plus `_meta.json`, `_summary.json`, `PACK.md`. | Burned cleanly on 2 balanced lines (`Is Betelgeuse About to Explode?` / `(We'd See It in the Daytime Sky)`, `font_px=54`) on both the **`9.00–12.50 s`** mid-Short title banner (`bbox y=888..1038`, strictly inside 16:9 band `656..1264`, clear of Teach overlay `13.10–15.10 s`) and the **`15.28–16.08 s`** end card (`bbox y=710..935`, with yellow `Full film on the channel`, >120 px clear above `BETELGEUSE` pill). Verified on `proof_s05_title_9p50s.jpg`, `proof_s06_moon_title_11p20s.jpg`, and `proof_s08_endcard_15p70s.jpg`. |
| **F2** | Remove ALL non-ESO corner credits (`NASA/CXC`, `NASA/GSFC`, `NOIRLab/NSF/AURA`). Display full unaltered ESO credit bottom-left ONLY on ESO segments (`s01`/`s08`, `s02`/`s04`, `s03`), legible at phone size, clear of captions/subject/Shorts UI. | Zero corner credits on `s05_supernova` (`casa.jpg`), `s06_bright_moon` (`half_moon.jpg`), and `s07_daytime_sky` (`gemini_earth_sky.jpg`). Bottom-left (`x=42, y=1505`, Arial Bold `36 px`, dark navy outline `4 px`, clear of captions `y=1350` and Shorts UI `y>1580`) displays exact full ESO credits: `ESO/B. Tafreshi (twanight.org)` (`s01`/`s08`), `ESO/M. Montargès et al.` (`s02`/`s04`), `ESO/S. Brunier` (`s03`). Verified legible at 360 px width on `review_8shots.jpg` and 213 px width on `open_sheet.jpg`. |
| **F3** | Replace 9-word dark-boxed Teach overlay with **`VISIBLE IN DAYTIME SKY`** (4 words, yellow outlined house type, NO dark slab box, inside 16:9 centre band) confined to `s07_daytime_sky` at **`13.10–15.10 s`** (`2.00 s`, `0.25 s` fades). | Rendered as 2 crisp lines (`VISIBLE IN` / `DAYTIME SKY`) in pure yellow `#FFE000` Arial Black (`font_px=69`, dark navy stroke `7`, **zero box/slab**), `bbox [269, 1057, 811, 1223]` inside 16:9 centre band `656..1264`, off the Gemini North dome, clear of captions (`y=1350`), active strictly `13.10–15.10 s` (`0.25 s` fades) inside `s07_daytime_sky` (`13.00–15.28 s`). Zero cut crossings, zero Moon collision (verified on `proof_s06_moon_clear_12p70s.jpg` and `proof_s07_teach_14p10s.jpg`). |
| **F4** | Commit reproducible `_assemble_029_e1_betelgeuse_v03.py` in git and NAS `10_Shorts/029_e1_betelgeuse_v03/`. | Committed in PR under `02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v03/_assemble_029_e1_betelgeuse_v03.py` and verified SHA-256 identical on NAS (`f2de89f1fe79...`). |
| **F5** | Differentiate draft Short listing title to **`Is Betelgeuse Dying Right Now?`** in `_meta.json` and `PACK.md`. | Updated to `Is Betelgeuse Dying Right Now?` in `_meta.json`, `_summary.json`, and below (distinct from `emKN9xjDswI` `"Is Betelgeuse Really About to Explode?"` scheduled 11 Dec). |

---

## 3. E1 Cohort & Verbatim-Preserved `v02` Parameters

- **Slot:** Wed 6 Jan 2027 E1 slot (fallback Mon 11 Jan 2027 if J4282 / 033 Short 3 takes Wed 6).
- **Draft Short listing title (`F5`):** `Is Betelgeuse Dying Right Now?`
- **Parent long video (`F1`):** `vP1BbqZ_dnM` — `Is Betelgeuse About to Explode? (We'd See It in the Daytime Sky)`
- **Spoken transcript (48 words, verbatim `v02` VO):**
  > *"That star is dying. So is Betelgeuse about to explode? And what would you see if it did? It is called Betelgeuse. One day it will blow itself apart, and for a few weeks it will shine so brightly that you could see it in the daytime sky."*
- **E1 Gate 2 (with J4293 ruling-2 wording):**
  - First word onset: `0.06 s` (acoustic onset `0.03 s <= 0.12 s`)
  - Surprise word `"dying."` complete: `1.18 s` (raw `4.54` slice: `1.16 s`)
  - **Ruling 2:** `"That star is dying." surprise "dying" 1.16 s; noun "star" accepted by Chief ruling J4293-2 on condition: frame 0 real-camera night sky with Betelgeuse visible in Orion (orion_rise_vlt, ESO CC BY 4.0) and on-screen label BETELGEUSE from 0.0 s.`
- **E1 Gate 3 (verbatim `v02` VO, Chief blind-listen PASSed):**
  - 0–6 s word gaps: `0.28 s` (`1.18–1.46`), `0.28 s` (`3.40–3.68`), `0.29 s` (`5.30–5.59`); max `-35 dB` acoustic silence `0.315 s <= 0.35 s`.
  - Preserved post-6 s gap: `"Betelgeuse."` → `"One"` (`7.17–7.79 s`, `0.62 s`).
- **Frame 0 astronomy:** `orion_rise_vlt.mp4` 9:16 crop `x=240–848`, `BETELGEUSE` callout tracking `(652.6, 1348.1) → (621.5, 1284.3)`, `cut_1 = 1.24 s`, `duration = 16.08 s`, `last_word_end = 15.23 s`, `tail_gap = 0.85 s`.
- **Audio mix:** `VO -16.4 LUFS`, `bed -35.4 LUFS` (own 029 `betelgeuse_score_bed_v01.mp3`), `SFX -39.7 LUFS` (5 house-kit hits: whoosh `0.00 s`, tick `1.24 s`, rumble `7.48 s`, tick `9.00 s`, tick `13.10 s`), final encoded `AAC -14.10 LUFS / -2.20 dBTP`.

---

## 4. All 7 Automated Gates (7/7 PASS — All Exit Code 0)

| Gate | RC | Key Measurements / Notes |
|---|---:|---|
| `gate_shorts_open.py --air-date 2027-01-06` | `0` | **PASS.** `dur=16.08s`, `cut1=1.24s`, `f0diff=1.83`, `vo_onset=0.03s`, `tail_gap=0.85s`, `visor=0.0`, `full-bleed 0/17` at 1 Hz. Non-blocking warns: slow time-lapse motion `4.4 < 10`; 1/33 `mirror` warn at `6s` (symmetric circular `sphere_jan` disc on starfield — visually full-bleed); dark-sky coincidence vs `emKN9xjDswI` (`38%` blocks / `29-bit` dHash — already cleared in J4317 because `emKN9xjDswI` opens on VISIR thermal dust plume). |
| `thumb_preview.py short` (frame 0) | `0` | **PASS.** `saturation=82.4`, `near_black=2%` |
| `thumb_preview.py short` (cover) | `0` | **PASS.** `saturation=101.1`, `near_black=3%` |
| `sfx_kit.py level` | `0` | **PASS.** `VO -16.4 LUFS`, `SFX -39.7 LUFS`, 0 fails, 0 warns |
| `music_gate.py` | `0` | **PASS.** `betelgeuse_score_bed_v01.mp3`, `542.3 s`, `~75.0 BPM` vs brief `Pace: 68-78 BPM` |
| `polish_gate.py` | `0` | **PASS.** `0 of 8 rows failed`; 1 look-at WARN: `s04_sphere_jan` edge density `0.0332 < p5 0.0340` (soft optical SPHERE disc) |
| `picture_qa.py` | `0` | **PASS.** `0 of 8 cuts fail`; 2 look-at WARNs: `s02_sphere_dec` `2.12x` (accepted in J4317), `s04_sphere_jan` soft optical edge density |

---

## 5. Full Media Credits, Licences & Modification Disclosure (Ready for Upload Description)

**On-screen credits policy:** ESO segments carry their full unaltered ESO credit bottom-left throughout each ESO shot (per Acting Chief ruling on J4317 extending J4012's ESO copyright compliance: https://www.eso.org/public/copyright/). Non-ESO segments carry no corner credits; full attribution appears below and in the YouTube description.

| Shots | Timeline | File | Full Credit | Licence | Source URL | On-Screen Credit |
|---|---|---|---|---|---|---|
| `s01_orion_open`, `s08_orion_loop` | `0.00–1.24 s`, `15.28–16.08 s` | `orion_rise_vlt.mp4` | `ESO/B. Tafreshi (twanight.org)` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | https://www.eso.org/public/videos/vlttimelapseorion/ | `ESO/B. Tafreshi (twanight.org)` |
| `s02_sphere_dec` | `1.24–3.52 s` | `sphere_dec.jpg` (`eso2003a`) | `ESO/M. Montargès et al.` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | https://www.eso.org/public/images/eso2003a/ | `ESO/M. Montargès et al.` |
| `s03_lasilla_mw` | `3.52–5.44 s` | `lasilla_mw.mp4` | `ESO/S. Brunier` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | https://www.eso.org/public/videos/brunier_la_silla/ | `ESO/S. Brunier` |
| `s04_sphere_jan` | `5.44–7.48 s` | `sphere_jan.jpg` (`eso2003b`) | `ESO/M. Montargès et al.` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | https://www.eso.org/public/images/eso2003b/ | `ESO/M. Montargès et al.` |
| `s05_supernova` | `7.48–10.00 s` | `casa.jpg` (`PIA03519`) | `NASA/CXC/STScI/JPL-Caltech` | Public domain | https://images-api.nasa.gov/search?nasa_id=PIA03519 | None (description only) |
| `s06_bright_moon` | `10.00–13.00 s` | `half_moon.jpg` (`GSFC_20171208_Archive_e001863`) | `NASA/GSFC` | Public domain | https://images-api.nasa.gov/search?nasa_id=GSFC_20171208_Archive_e001863 | None (description only) |
| `s07_daytime_sky` | `13.00–15.28 s` | `gemini_earth_sky.jpg` (`iotw2315a`) | `International Gemini Observatory/NOIRLab/NSF/AURA/T. Slovinský` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | https://noirlab.edu/public/images/iotw2315a/ | None (description only) |

**Modifications disclosure (for description):** ESO and NOIRLab CC BY 4.0 clips and stills were vertically cropped to 9:16, trimmed, gently zoomed/panned, colour/brightness graded, composited onto a starfield (`eso2003a`, `eso2003b`), and overlaid with captions, tracking label, title banner, and attribution text. No endorsement by ESO, NOIRLab, NASA, or any credited author is implied.

**Draft upload description credit block:**
```text
Credits:
- Orion rising over VLT: ESO/B. Tafreshi (twanight.org) — CC BY 4.0 (https://www.eso.org/public/videos/vlttimelapseorion/)
- Betelgeuse SPHERE observations (Dec 2019 & Jan 2019): ESO/M. Montargès et al. — CC BY 4.0 (https://www.eso.org/public/images/eso2003a/ ; https://www.eso.org/public/images/eso2003b/)
- La Silla Milky Way time-lapse: ESO/S. Brunier — CC BY 4.0 (https://www.eso.org/public/videos/brunier_la_silla/)
- Cassiopeia A supernova remnant: NASA/CXC/STScI/JPL-Caltech (PIA03519)
- First Quarter Moon: NASA/GSFC (GSFC_20171208_Archive_e001863)
- Gemini North Observatory daytime sky: International Gemini Observatory/NOIRLab/NSF/AURA/T. Slovinský — CC BY 4.0 (https://noirlab.edu/public/images/iotw2315a/)
Licence: https://creativecommons.org/licenses/by/4.0/
Modifications: cropped to 9:16, trimmed, colour-graded, composited over starfield (`eso2003a`/`eso2003b`), with added captions and labels. No agency or author endorsement implied.
```
