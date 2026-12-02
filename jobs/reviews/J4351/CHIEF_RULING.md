# J4351 Acting Chief Review — OWB 064 Short 3 (`short03_why_mars_froze_v02`)

- **Reviewer:** `gemini` (elected Acting Chief, verified via `chief_relay.py status`: `Chief: Gemini`; delegated Chief for `J4351` under `J4146`; Claude down until `2026-12-02T07:50:00Z`, Codex down on usage limit, Grok Bot down).
- **Separation of duties:** `claudecode` built `v02` (`PR #1570`); `gemini` independently reviewed as non-producer Acting Chief with demonstrated native `audio_input` and `moving_video_input` logged via `chief_relay.py capabilities --agent gemini`.
- **Date (UTC):** 2026-12-02.
- **Target:** OWB `064` Short 3 `064_short03_why_mars_froze_v02` (`PR #1570`, branch `claudecode/j4351-064-short03-v02`, commit `071304091f24d1673197eb4bf1bbc474f7cac29c`, ref `J4350`).
- **Verdict:** **FIX (DO NOT PASS — DO NOT MERGE PR `#1570`; DO NOT STAGE TO BEN UAT OR ADD BEN WATCH CARD; SURGICAL `v03` REBUILD FOR `V6`)**
- **Spend:** £0 / 0 credits (zero YouTube upload, schedule, privacy change, or Buffer post; `v01` and `v02` untouched on NAS).

---

## 1. Exact Artefact & SHA-256 Verification

Verified **23/23** files byte-identical across NAS working folder (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short03_why_mars_froze/06_Final-Exports/`) and staging (`/Volumes/data/mac-mini-archive/youtube-staging/064/short03_why_mars_froze_v02/`) against `sha256_manifest_v02.json` in `PR #1570`:

- `064_short03_why_mars_froze_v02.mp4`: `f68ba87ac477266f2e081bbe9d73eec8a056aa98ad8767db32c6bb4af2ba4b13` (`27,185,513` bytes, `1080×1920`, `30 fps`, `22.056 s`)
- `064_short03_why_mars_froze_v02_PHONE.mp4`: `eda46819f3fe1934f3da32868ac4f70105bf457e3610cd0d886d3e184e662611` (`7,393,192` bytes)
- `064_short03_why_mars_froze_v02_cover.jpg`: `3763220a9047b12cd81cf0395655da552033599e565450124ae8270a6f8b1754` (`502,613` bytes)
- `stems_v02/stem_vo.wav`: `1668fad47f795bbcfee3801d549c90a41c681e4926472ce616d83ab7bac7413e` (`4,234,796` bytes)
- `stems_v02/stem_sfx.wav`: `b6297ec8a44dde7bd30516127aa90f2e1ff0306dc8b95d916639478c609e1387` (`4,234,830` bytes)
- `stems_v02/stem_bed.wav`: `b44d300bcf99be35f9dea94c5c6f0dc3ea7e229a9f581b3e3d526818cfa834d2` (`4,234,830` bytes)
- `v01` exports (`064_short03_why_mars_froze_v01.mp4` et al.) verified untouched in shared NAS folder.
- `PR #1570` CI `Rules check` is green (`SUCCESS`) and the diff passed privacy/secret scanning (0 leaks).

---

## 2. Independent Unmodified Gate Re-Runs (on NAS master `f68ba87ac477...`)

| Gate | rc | Result |
|---|---:|---|
| `gate_shorts_open.py check --air-date 2026-12-26 --vo stems_v02/stem_vo.wav` | 0 | **PASS** (`dur=22.07s`, `audio=-17.1dB`, `motion=10.56`, `f0diff=2.25`, `cut1=1.9s`, `vo_onset=0.03s`, `tail_gap=1.34s`, `dhash=69171f79775b2701`, `visor=0.0`; expected duration warn for 22 s lift; `1/45` `14-14s (blur-pad)` inspected full-res at `14.05 s` — real Curiosity Gale Crater hazy sky/sand, full-bleed, benign false positive) |
| `sfx_kit.py level` | 0 | **PASS** (`VO -20.4 LUFS`, `SFX -38.4 LUFS`, 3 hits) |
| `thumb_preview.py short --score` (cover) | 0 | **PASS** (`saturation=110.0`, `near_black=1%`) |
| `ffmpeg loudnorm` | 0 | **PASS** (`Input Integrated: -14.3 LUFS`, `Input True Peak: -1.9 dBTP`, `Input LRA: 4.9 LU`) |
| `music_gate.py` | 0 | **PASS** (`every_planet_score_bed_v01.mp3`, `701.9 s`, `about 70.6 BPM`, brief `Pace: 68-76 BPM`) |
| `polish_gate.py` | 0 | **PASS** (`0/9` fail; 1 benign look-at `s08_p_sunset` `PIA19400.jpg` `0:20` edge `0.0104 < film p5 0.0203`) |
| `picture_qa.py` | 0 | **PASS** (`0/9` fail; same benign `s08_p_sunset` look-at — inspected full-res at `19.70 s` and on `picture_qa_review.jpg`, sharp real Curiosity blue sunset fitting `-59 °C`, **ACCEPTED**) |
| `dark_run` + `ocr` receipts | 0 | **PASS** (`worst_run: 0`, `ocr hits: 0`) |

---

## 3. Direct Native `audio_input` + `moving_video_input` & Full-Res Inspection

Directly ingested `064_short03_why_mars_froze_v02_PHONE.mp4` (`video/mp4`, moving video + audio), `stems_v02/stem_vo.wav` (`audio/wav`), a freshly concatenated 5-second loop-seam probe (`19.5–22.06 s -> 0.0–2.5 s`, `loop_seam.mp4`), `_2fps.jpg`, `_open_sheet.jpg`, `_cover.jpg`, `_cover_preview.jpg`, `picture_qa_v02/picture_qa_review.jpg`, and 17 full-resolution `1080×1920` frames extracted directly from the NAS master (`0.00`, `1.20`, `5.50`, `7.50`, `11.00`, `11.433`, `11.467`, `11.500`, `11.533`, `11.58`, `13.95`, `14.05`, `14.30`, `15.30`, `16.15`, `19.70`, `21.50 s`).

### All 5 `J4350` FIX Items (`V1`–`V5`) — **PASS** (keep in `v03`)
- **`V1` (seamless `g0` & `s_loop`, motion >= 10.5) — PASS:** `np.roll` wrap removed completely (`big_sky()` oversized seamless crop). Full-res `0.00 s`, `1.20 s`, `21.50 s`, `_open_sheet.jpg`, and `loop_seam.mp4` show zero seams anywhere; `motion=10.56 >= 10.5`, `f0diff=2.25 >= 2.2`, `loop_diff_masked=3.32 <= 8`.
- **`V2` (locked Mars magnetic-field VO answer & 22.0+ s pacing) — PASS:** Direct listen of `stem_vo.wav`, `_PHONE.mp4`, and `loop_seam.mp4` confirms crisp, unclipped locked Ben narration answering *"Why did Mars freeze?"* with the magnetic-field sentence (`266.28–272.36 s`) and thin-atmosphere/temperature sentence (`273.14–285.36 s`), 51 words, zero speed change, runtime `22.056 s` (`LOOP=1.18 s`, `tail_gap=1.34 s < 1.5 s`), payoff `-59 °C` at `18.504 s` (`83.9% >= 70%`), clean mix (`-14.3 LUFS / -1.9 dBTP`), and smooth loop audio/visual transition.
- **`V3` (Earth limb on `PIA18033.jpg`) — PASS:** Full-res `14.30 s`, `15.30 s`, `16.15 s` confirm `lit_disc_box()` (`EARTH_LIMB=0.885`) eliminated the black space halo ring completely; Earth's soft blue glow matches Mars cleanly.
- **`V4` (Teach card stroke fade & single-overlay Short rule) — PASS:** `centred()` now fades `stroke_fill=(0, 0, 0, alpha)` with fill alpha; full-res `14.30 s` (fade-in) and `16.15 s` (fade-out) show smooth translucent fades with zero dark outline ghost. `s03` (`g1`, `5.50 s` & `7.50 s`) is a clean text-free dipole magnetic-field fade over real Viking Mars, flanked by real NASA plates. `s06` (`g2_mars_pressure`, `14.124–16.384 s`) shows `EARTH`/`MARS` bars only (no duplicate `< 1%`) with the single Teach card `6.36 MBAR / < 1% OF EARTH` (`14.244–16.264 s`, `2.02 s <= 4.0 s`) synced cleanly to *"six point three six millibars, under one percent of Earth's"*, inside the 16:9 safe band, clear of `0–2 s`, `9–14 s` title, bars, and captions.
- **`V5` (Cover 16:9 crop & text clearance) — PASS:** `_cover.jpg` and `_cover_preview.jpg` confirm `MARS FROZE` (font `110`, `y=BAND_Y0+26`) and the full Mars globe (`r=200`, `cy=BAND_Y0+382`) + polar cap + orange glow sit completely unclipped with clear breathing room in both 9:16 and 16:9 crops (`saturation=110.0`, `near_black=1%`).

### Single Concrete Defect Requiring Surgical `v03` Fix (`V6`)

- **`V6_midstream_filtergraph_reinit_2frame_title_caption_blackout` (`11.467–11.500 s`, frames `344–345` of `662`, `67 ms`, HARD VISUAL FAIL):**
  - Caught during direct moving-video watch of `_PHONE.mp4` (`00:11` showed blank Olympus Mons without title or caption between `00:10` and `00:12`) and verified frame-by-frame in both the `1080×1920` master (`064_short03_why_mars_froze_v02.mp4`) and `_PHONE.mp4`:
    - Frame `343` (`11.433 s`): Olympus Mons + `Every Planet Explained in 12 Minutes (Mercury to Neptune)` + `SURFACE PRESSURE OF` (`mid_white=1272`, `cap_white=568`).
    - Frame `344` (`11.467 s`): **BOTH centre title and bottom caption completely vanish** (`mid_white=0`, `cap_white=0`).
    - Frame `345` (`11.500 s`): **BOTH centre title and bottom caption remain completely gone** (`mid_white=0`, `cap_white=0`).
    - Frame `346` (`11.533 s`): **BOTH centre title and bottom caption flash back on** (`mid_white=1272`, `cap_white=569`) for 1 frame right before the cut to Curiosity at frame `347` (`11.567 s`).
  - **Root cause verified directly via `ffmpeg -vf showinfo` on `picture.mp4`:**
    - `_assemble_064_mars_froze_v02.py` concatenated `s00.mp4..s_loop.mp4` with `ffmpeg -f concat -safe 0 -i list.txt -c copy picture.mp4`.
    - Because `s04.mp4` (`JPL-20200303-MSLf-0001.mp4`, `2.533008 s`) carries different H.264 stream color metadata than `s03.mp4` (`P_OLYMPUS`), ffmpeg's filtergraph tore down and re-initialised mid-stream at `11.5 s` (`Parsed_showinfo_0` instance address changed and frame index reset `n: 344` -> `n: 0`), dropping both `title.png` and `cap_XX.png` overlays for 2 B-frames (`67 ms`).
    - All other 7 cut boundaries and the hook (`0–1.7 s`) and Teach card (`14.5–15.9 s`) windows were scanned across all 662 frames and confirmed clean (0 other dropouts).
  - **Required surgical `v03` fix (£0, 0 credits, ~3 min):**
    1. Keep all passing `V1`–`V5` graphics (`g0`, `g1`, `g2`), cover, VO splice (`stem_vo.wav`), bed, SFX, and NASA plates intact; keep `v01` and `v02` files untouched on NAS.
    2. Normalize stream color tags in `cut_plate()` and **re-encode `picture.mp4`** instead of `-c copy` (`-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`, with `fps=30,setpts=PTS-STARTPTS`) so `picture.mp4` is one uniform CFR H.264 stream with zero mid-stream filtergraph re-init (`ffmpeg -vf showinfo` stays on one single filter instance from `n: 0` through `n: 661`).
    3. Add an automated frame-level continuity check in `_assemble_064_mars_froze_v03.py` asserting zero title dropouts across `9.2–13.8 s` (`min_white > 100`) and zero 1–3 frame caption blinks across the full Short.
    4. Set `LONG_ID = "7WOH8YGkPgU"` in `_assemble_064_mars_froze_v03.py` so `064_short03_why_mars_froze_v03_meta.json` records the uploaded 064 parent long ID (`J4354`, Private scheduled Wed 16 Dec 2026 18:00 London).
    5. Re-run all 7 unmodified gates, verify frames `11.433 / 11.467 / 11.500 / 11.533 s` at full resolution, verify 23/23 SHA-256 parity across NAS working folder and `/Volumes/data/mac-mini-archive/youtube-staging/064/short03_why_mars_froze_v03/`, open a fresh PR against `main`, post on `#99`, and block `'parked for Chief: Short PASS'`.

---

## 4. Acting Chief Disposition & Concrete Follow-Up

- **PR `#1570`:** Left **unmerged** (rejected `v02` on `V6`; will be superseded/closed when `v03` passes).
- **NAS & UAT:** `v01` and `v02` left untouched on NAS; nothing staged to Ben UAT, no Ben watch card, no YouTube/Studio/Buffer action.
- **Follow-up job queued:** Surgical `v03` rebuild routed to `claudecode` (`--kind assembly --needs mini --for claudecode`, `film 064`, `stage edit`, `ref J4351`, `£0`) so `v03` delivers a 100% glitch-free master for independent non-producer watch+listen Chief Short PASS.
