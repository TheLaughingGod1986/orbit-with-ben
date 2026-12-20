# OWB 031 Short 4 (`global_auroras` v05) — S08 Fix & Gate Report (J6393)

- **Job:** `J6393` (`031 Short 4 global_auroras v05: replace soft S08 (FIX from J6392)`)
- **Producer:** `gemini` (fallback assembly lane; parked for non-producer Chief Short PASS; next QA must be non-`gemini`)
- **Fixes:** Non-producer QA `J6392` (PR #2117) and `J6382` (PR #2111) on `v04` (PR #2110, SHA `11acc687…`)
- **Date (UTC):** 2026-12-19
- **Spend:** £0 cash, 0 credits (existing locked 031 VO, existing NASA/SVS/ISS 031 assets, existing 031 score bed `magnetic_field_flip_score_bed_v01.mp3`, existing house SFX kit `kit_v01`).
- **No upload / no iCloud UAT:** Not uploaded to YouTube/Buffer; not copied to iCloud `OWB UAT` prior to Chief Short PASS. `v04` on the NAS is untouched (`11acc68793db3929582c23889f4de5f4bb3659b233962f736d766daac31ecff9`).

## 1. Single-Row Change (S08 Only)

- **Replaced row:** `S08` (`19.40–22.08 s`, hold `2.68 s`), spoken line: *"...settled and locked the compass south."*
  - **Removed (v04):** `hdev_earth_views_orig.mp4` (native `1280×720`, effectively upscaled >2×, smeared/blocky purple-cast clouds).
  - **Replaced with (v05):** Razor-sharp `2048×2048` NASA VIIRS/DSCOVR Blue Marble Western Hemisphere (`GSFC_20171208_Archive_e000678.jpg`, true disc radius `817.2 px`, foreground scale **`0.45×–0.47×` downsampled**, strictly ≤ `1.5×`) composited into a settled, vertically inverted NASA SVS 3822 magnetic dipole (`svs_3822_magfield_left.mp4`, `t=63.8–66.9 s`, `speed=1.15`, clear of sun glare, electric-blue north pole / golden-amber south pole matching *"settled and locked the compass south"*, smooth linear settle `target_r=368→382 px`).
  - **Not a code graphic:** Real NASA Earth photography over real NASA SVS field-line imagery (same visual grammar as S04/S07; S07 sits between S06 and S08 so there are no back-to-back graphics).
- **Unchanged from v04:** Rows `S01–S07` and `S01_loop`, locked VO (`3444635a3efa951a1031d6681390053abd9cdd3cc1ed97d537086ee7de86b3c6`, 62 words, `0.08–21.98 s`, `23.00 s` total), burned captions, 23-cue `en-GB.srt` (identical SHA `8fcf84e0…`), `0–1.76 s` hook (`GLOBAL / AURORAS?`), `10.08–13.32 s` verbatim live long title (`What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`), `S06` Teach graphic (identical SHA `37db8058…`), `22.08–23.00 s` loop/end card, `frame0.jpg` (identical SHA `a169f60e…`), `cover.jpg` (identical SHA `34aad339…`), score bed and SFX stems (`-14.1 LUFS`, `-2.1 dBTP`).

## 2. Shot List Summary

| Row | Time (s) | Hold | Source | Upscale | Notes |
|---|---|---|---|---|---|
| `S01` | `0.00–1.80` | `1.80 s` | `plate_031_r02a_iss_aurora_v01.mp4` | `1.99×` | Unchanged from v04 |
| `S02` | `1.80–4.12` | `2.32 s` | `svs_20297_van_allen_earth_only.mp4` | `1.04×` | Unchanged from v04 |
| `S03` | `4.12–6.40` | `2.28 s` | `GSFC_20171208_Archive_e001788.jpg` | `0.29×` | Unchanged from v04 |
| `S04` | `6.40–10.08` | `3.68 s` | `svs_12312_epic_earth_timelapse.mp4` | `1.49×` | Unchanged from v04 |
| `S05` | `10.08–13.36` | `3.28 s` | `iss052e007857_aurora_timelapse.mp4` (`109_R52_c2.mp4`) | `2.00×` | Unchanged from v04 |
| `S06` | `13.36–16.76` | `3.40 s` | `code_graphic_031_short4_generations_scale_v05.mp4` | `1.00×` | Unchanged from v04 (identical bytes) |
| `S07` | `16.76–19.40` | `2.64 s` | `svs_12296_earth_interior_cutaway.mp4` | `1.81×` | Unchanged from v04 |
| **`S08`** | **`19.40–22.08`** | **`2.68 s`** | **`GSFC_20171208_Archive_e000678.jpg` + `svs_3822_magfield_left.mp4`** | **`0.47×`** | **NEW in v05:** Crisp 2048×2048 NASA Blue Marble Earth (downsampled 0.45×–0.47×) in settled inverted SVS 3822 dipole (`t=63.8–66.9 s`) |
| `S01_loop` | `22.08–23.00` | `0.92 s` | `frame0_hold_global_auroras_v05.png` | `1.99×` | Unchanged from v04 |

## 3. Machine Gates (7/7 PASS, `rc=0`)

| Gate | Result | Details |
|---|---|---|
| `gate_shorts_open.py` | **PASS** | `dur=23.0s`, `audio=-16.8dB`, `motion=22.8`, `f0diff=6.17`, `cut1=1.8s`, `vo_onset=0.08s`, `tail_gap=1.02s`, `dhash=de0f7eeee65c8743`, full-bleed `0.00/0.25/0.50s` fills frame, `0/23` padded at 1 fps (`2/46` warn at 2 fps on unchanged S05 dark night-ocean `10–11s, 12–13s`; standard `23.0s` outside 16–19s warn). Re-verified PASS with `--meta` + `--vo` on NAS master. |
| `thumb_preview.py short` (frame 0) | **PASS** | `saturation=88.3`, `near_black=2%` |
| `thumb_preview.py short` (cover) | **PASS** | `saturation=101.8`, `near_black=2%` (`GLOBAL / AURORAS?` inside 16:9 safe band) |
| `sfx_kit.py level` | **PASS** | `VO -16.8 LUFS, SFX -43.2 LUFS, 6 hits` |
| `music_gate.py` | **PASS** | Own score `magnetic_field_flip_score_bed_v01.mp3` (full runtime, ~109.1 BPM vs 66–74 brief warn noted for listener) |
| `polish_gate.py` | **PASS** | `0 of 9` rows failed; **`S08` = `ok`** (`1` unchanged warn: `S02` `svs_20297` edge density `0.0168 < p5 0.0264`, cleared in J6382/J6392) |
| `picture_qa.py` | **PASS** | `0 of 9` cuts failed; **`S08` = `ok`** (`1` unchanged warn: same `S02` low-detail note) |

## 4. NAS Artifacts & SHA-256

- **Master MP4 (`v05` subfolder + `10_Shorts/` root, identical SHA-256, `50,923,032` bytes):**
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/global_auroras/06_Final-Exports/v05/031_short_global_auroras_v05.mp4`
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/031_short_global_auroras_v05.mp4`
  - SHA-256: `fa222f0cfa841d1e103bb5638105d0f6ecd953695ea84bce653d59a5c60c66ec`
- **Full-res S08 verification crops (`t = 20.70 s` from encoded master):**
  - Full 1080×1920 frame: `.../v05/031_short_global_auroras_v05_s08_full.jpg` (`d9e57f46e498506b1a385eefb523b6032d50c6b0f71eb1e45cb04b1a50119bb7`)
  - 720×720 1:1 full-res crop: `.../v05/031_short_global_auroras_v05_s08_crop720.jpg` (`0d01e058bc36fb0d16436997a8f5f7122cdb8179d0da6bb6f534c21101984fc9`)
- **Contact sheets & covers:**
  - `.../v05/031_short_global_auroras_v05_review_9shots.jpg` (`bcdc6e937ff18a12a583265ff22ab70c2fa2b97015d017e3abf9db37d1673cc1`)
  - `.../v05/031_short_global_auroras_v05_frame0_preview.jpg`
  - `.../v05/031_short_global_auroras_v05_cover_preview.jpg`
  - `.../v05/031_short_global_auroras_v05_open_sheet.jpg`
  - `.../v05/031_short_global_auroras_v05_picture_qa/picture_qa_review.jpg`
- **Preserved `v04` master (unmodified):** `.../v04/031_short_global_auroras_v04.mp4` (`11acc68793db3929582c23889f4de5f4bb3659b233962f736d766daac31ecff9`)
- **Builder script (committed in this PR):** `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/_assemble_031_short4_global_auroras_v05.py`

## 5. Capabilities Disclosure & Next Step

- **Capabilities (honest):** Visually verified full-res stills (`s08_full.jpg`, `s08_crop720.jpg`, `review_9shots.jpg`, `frame0_preview.jpg`, `cover_preview.jpg`) directly as images. Probed `read_file` on `031_short_global_auroras_v05.mp4` (`frames+audio` layers) and it returned `omitted: unavailable`; no audio playback or moving-video review is claimed in this session.
- **Next:** Independent **non-`gemini`** QA + non-producer Chief `Short PASS` ruling and PR merge.
