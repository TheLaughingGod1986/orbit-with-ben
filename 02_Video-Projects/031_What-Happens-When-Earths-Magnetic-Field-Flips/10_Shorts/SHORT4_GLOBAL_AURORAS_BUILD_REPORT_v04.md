# OWB 031 Short 4 (`global_auroras` v04) — Build & Gate Report (J6381)

- **Job:** `J6381` (`Backlog OWB: next Short cut from a locked long (existing VO + picture only)`)
- **Producer:** `gemini` (fallback assembly lane; parked for non-producer Chief Short PASS)
- **Date (UTC):** 2026-12-18
- **Spend:** £0 cash, 0 credits (existing locked 031 VO, existing NASA/SVS/ISS 031 picture assets, existing 031 score bed `magnetic_field_flip_score_bed_v01.mp3`, existing house SFX kit `kit_v01`, native Python/ffmpeg 9:16 Teach graphic).
- **No upload / no iCloud UAT:** Not uploaded to YouTube/Buffer; not copied to Ben's iCloud `OWB UAT` prior to Chief Short PASS.

## 1. Film Selection

- **Selected long:** `031_What-Happens-When-Earths-Magnetic-Field-Flips` (`G5uMANXHtNU`, Public since 2 Dec 2026).
- **Exact live YouTube title (verified in latest 2026-12-18 snapshot):** `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`.
- **Fewest Shorts built check:** Before J6381, `031` had **3** built Shorts (`testA_opening_flip`, `sat12_solar_wind_air`, `hubble_saa`), fewest among eligible locked/live OWB longs (`033` and `064` have 4; `032` and `034` have 5; `021–029` have 6–10; `030` is a standalone Short; `J01` is a compilation).

## 2. Locked VO Stretch (Unused by Shorts 1–3)

- **Source WAV:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/02_Voiceover/magnetic_field_flip_vo_v02a.wav`
  - Verified SHA-256: `3444635a3efa951a1031d6681390053abd9cdd3cc1ed97d537086ee7de86b3c6`
- **Slices (Ch6, whole sentences):** `480.80–484.74 s` (s78), `493.66–499.28 s` (s80), `534.48–546.38 s` (s84), `0.08 s` lead, `0.22 s` breaths.
- **Spoken transcript (62 words, `0.08–21.98 s`, `23.00 s` total, `1.02 s` tail):**
  > For a few thousand years, Earth would not have two magnetic poles. You might have a South Pole over Africa and a North Pole over Tahiti in the middle of the Pacific. For forty to four hundred human generations, the northern lights would become the lights of the whole world until the liquid iron deep underfoot settled and locked the compass south.
- **Short title (Keeper one-question format):** `Could Earth's Magnetic Flip Bring Auroras to the Whole World?`
- **Full `en-GB.srt`:** All 23 cues covering `00:00:00,080 --> 00:00:21,980` with zero missing dialogue during the 10.08–13.32 s title banner (`8fcf84e0e6895acb3ba8cd1236711862f2690cd8ccb342f7295e4dc6ceb0c274`).

## 3. Shot List, Framing & Teach-on-Screen

| Row | Time (s) | Hold | Source | Upscale | Notes |
|---|---|---|---|---|---|
| `S01` | `0.00–1.80` | `1.80 s` | `plate_031_r02a_iss_aurora_v01.mp4` | `1.99×` | Real NASA ISS emerald aurora over glowing night cities; unique opener (distinct from 031 Short 1 `svs_3822` & Short 2 Sun); `GLOBAL / AURORAS?` hook (`0–1.76 s`). |
| `S02` | `1.80–4.12` | `2.32 s` | `svs_20297_van_allen_earth_only.mp4` | `1.04×` | 4K NASA SVS 20297 solar limb sweeping to Earth's dipole field (`cut1=1.80 s`). |
| `S03` | `4.12–6.40` | `2.28 s` | `GSFC_20171208_Archive_e001788.jpg` | `0.29×` | NASA VIIRS Blue Marble zoomed over Africa (`"a South Pole over Africa"`). |
| `S04` | `6.40–10.08` | `3.68 s` | `svs_12312_epic_earth_timelapse.mp4` | `1.49×` | DSCOVR EPIC rotated to `offset=25.0 s` showing the blue Pacific Ocean dead-centre (`"over Tahiti in the middle of the Pacific"`). |
| `S05` | `10.08–13.36` | `3.28 s` | `iss052e007857_aurora_timelapse.mp4` (`109_R52_c2.mp4`) | `2.00×` | ISS night cities + emerald aurora arc (cropped clear of top-left ISS truss) behind exact live long title (`10.08–13.32 s`, aligned to sentence boundary). |
| `S06` | `13.36–16.76` | `3.40 s` | `code_graphic_031_short4_generations_scale_v04.mp4` | `1.00×` | Single native 9:16 Teach-on-screen animated scale bar over moving SVS 3822 field lines; VO-exact labels `GLOBAL AURORAS`, `1 GENERATION`, `40–400 GENERATIONS`, `A FEW THOUSAND YEARS` (all ≤ 4 words, zero title/caption collision, real footage before and after). |
| `S07` | `16.76–19.40` | `2.64 s` | `svs_12296_earth_interior_cutaway.mp4` | `1.81×` | NASA SVS 12296 glowing liquid iron outer core cutaway. |
| `S08` | `19.40–22.08` | `2.68 s` | `hdev_earth_views_orig.mp4` | `2.00×` | Crisp sunlit ocean & cloud deck (`offset=30.0 s`, full-bleed). |
| `S01_loop` | `22.08–23.00` | `0.92 s` | `frame0_hold_global_auroras_v04.png` | `1.99×` | Seamless loop return to frame 0 (`f0diff=6.17`) + exact long title end card. |

- **Max shot hold:** `3.68 s <= 4.0 s` (`S04`).
- **No back-to-back code graphics:** 1 graphic (`S06`), flanked by real moving NASA imagery (`S05` & `S07`).
- **Audio mix:** `1080×1920`, `25/1` CFR H.264 (`bt709`), `48 kHz` stereo AAC (`I = -14.1 LUFS`, `TP = -2.1 dBTP`; VO `-16.8 LUFS`, bed `-34.9 LUFS`, SFX `-43.2 LUFS`, 5 hits from `kit_v01`).

## 4. Machine Gates (7/7 PASS)

| Gate | Result | Details |
|---|---|---|
| `gate_shorts_open.py` | **PASS** | `dur=23.0s`, `motion=22.8`, `f0diff=6.17`, `cut1=1.8s`, `vo_onset=0.08s`, `tail_gap=1.02s`, `dhash=de0f7eeee65c8743`, full-bleed `0.00/0.25/0.50s` fills frame, `0/23` padded at 1 fps (`2/46` warn at 2 fps on dark night-ocean `10–11s, 12–13s`; standard `23.0s` outside 16–19s warn). |
| `thumb_preview.py short` (frame 0) | **PASS** | `saturation=88.3`, `near_black=2%` |
| `thumb_preview.py short` (cover) | **PASS** | `saturation=101.8`, `near_black=2%` (`GLOBAL / AURORAS?` inside 16:9 safe band) |
| `sfx_kit.py level` | **PASS** | `VO -16.8 LUFS, SFX -43.2 LUFS, 6 hits` |
| `music_gate.py` | **PASS** | Own score `magnetic_field_flip_score_bed_v01.mp3` (full runtime, pace warn noted for listener) |
| `polish_gate.py` | **PASS** | `0 of 9` rows failed (`1` warn: `S02` `svs_20297` mid-sweep solar wind edge density `0.0168 < p5 0.0264`, visually verified clean) |
| `picture_qa.py` | **PASS** | `0 of 9` cuts failed (`1` warn: same `S02` low-detail note, visually verified clean on `picture_qa_review.jpg`) |

## 5. NAS Artifacts & SHA-256

- **Master MP4 (subfolder + `10_Shorts/` root, identical SHA-256):**
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/global_auroras/06_Final-Exports/v04/031_short_global_auroras_v04.mp4` (`50,929,351` bytes, SHA-256 `11acc68793db3929582c23889f4de5f4bb3659b233962f736d766daac31ecff9`)
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/031_short_global_auroras_v04.mp4`
- **Teach graphic:** `.../v04/code_graphic_031_short4_generations_scale_v04.mp4` (`37db8058a29fd6412edaf34dd94f86fb037b9da40151b6f910fcdb7b5ec6819a`)
- **Contact sheets & covers:**
  - `.../v04/031_short_global_auroras_v04_review_9shots.jpg` (`7259fa41c93aba6dc74d99bba760e274a05865b3cacd4787b0cccaa1d0ce5e91`)
  - `.../v04/031_short_global_auroras_v04_open_sheet.jpg`
  - `.../v04/031_short_global_auroras_v04_frame0.jpg` (`a169f60eebdb063ad394c951f3bb516be0bb101705eea5a9710117f2655939d0`)
  - `.../v04/031_short_global_auroras_v04_cover.jpg` (`34aad339a40c1587d56cc50f8248e2f575c6c2d52fd6c3ec2a07b829a232bd00`)
  - `.../v04/031_short_global_auroras_v04_picture_qa/picture_qa_review.jpg`
- **Builder script (committed in this PR):** `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/_assemble_031_short4_global_auroras_v04.py`

## 6. Capabilities Disclosure & Next Step

- Visually verified all still sheets (`review_9shots.jpg`, `frame0.jpg`, `cover.jpg`, `open_sheet.jpg`, `picture_qa_review.jpg`); no audio/moving-video playback was claimed in this producer build session.
- **Next:** Independent non-producer Chief review (`Short PASS` + PR merge; neither `gemini` producer nor self-approval).
