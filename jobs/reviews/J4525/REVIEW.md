# J4525 Independent Picture Review — 064 Uranus Sideways Short v11 (PR #1658)

- **Reviewer:** `gemini` (independent non-producer; `claudecode` built `v11` under `J4521`)
- **Date:** 3 December 2026
- **Candidate:** PR #1658 (`claudecode/j4521-v11` at `9d4c4f7751d28e74e26794175a0778992047753a`)
- **NAS pack:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short04_uranus_sideways/06_Final-Exports/v11/`
- **Master:** `064_short04_uranus_sideways_v11.mp4` — SHA-256 `b24a11ed2be4487955d7d42733f9d60543e4080397a73f0f0c65e38a2283d1fb` (`1080×1920`, `24 fps`, `566` frames, `23.583 s`, AAC `48 kHz`, `-14.1 LUFS`, `-2.2 dBTP`)
- **Scope & perception disclosure:** Still-image, waveform/RMS, `ffprobe`, manifest, and code/record inspection only. No audio listening or moving-video perception is claimed; Ben's finished-cut watch remains the actual watch/listen.

## Recommendation (advisory only)

**Recommend PASS** for the Chief ruling on `J4521` / `J4400` / `J4396`.

This is a worker recommendation only — **no final PASS, UAT release, upload, schedule, or merge is granted.** `J4400`, `J4396`, and PR #1658 remain held for the elected Chief's ruling.

All five items in the `J4400` FIX ruling (`J4521` body) are satisfied, all `64/64` NAS manifest checksums verify cleanly, and full-size inspection of every required frame shows clean execution with zero blocking defects.

---

## 1. Manifest, Gates, and Build Integrity

- **NAS checksum verification:** `shasum -a 256 -c sha256_manifest_v11.txt` passed **64 / 64 OK** on the NAS `v11/` directory.
- **PR vs NAS manifest parity:** `diff -u` between `origin/claudecode/j4521-v11:jobs/reviews/J4521/v11/sha256_manifest_v11.txt` and NAS `v11/sha256_manifest_v11.txt` returned zero differences.
- **Master verification:** `ffprobe` confirms `h264 1080×1920`, `24/1 fps`, `566` read frames, `23.583333 s`, `aac 48000 Hz`. Decoded MP4 frames (`0, 3, 6, 12, 24, 48, 108, 180, 190, 205, 360, 565`) match the saved pre-encode `full_frame_*.png` stills within `1.55–2.44/255` mean absolute difference (consistent with `noise=alls=4:allf=t` temporal film grain + CRF 18 encode).
- **Prior versions untouched:** `v08`, `v09`, and `v10` remain intact beside `v11` on the NAS.
- **Unmodified automated gates (`gate_results.json`):** all 7 exit `0` (`open=0`, `picture=0`, `polish=0`, `sfx=0`, `music=0`, `decode=0`, `cover=0`).
- **Source plate hashes & native dimensions (independently recomputed):**
  - `weic2332a_hires.jpg` (`2048×1536`): SHA-256 `b241901c2754e811…` — match
  - `PIA02963_borderless.jpg` (`2160×2160`): SHA-256 `c4ca9704656909a4…` — match
  - `weic2310a_unannotated.png` (`2000×2000`): SHA-256 `e5f7a1a0e10a6e6c…` — match
  - `PIA18182.jpg` (`1720×1720`): SHA-256 `3dcc83114f1a25ca…` — match
  - `PIA18033.jpg` (`8000×8000`): SHA-256 `872e1a5317ac3161…` — match
- **Still appearance counts (`cuts.json`):** `weic2332a_hires.jpg` = 2 (`R01`, `R10`); `PIA02963_borderless.jpg` = 2 (`R02`, `R09`); `PIA18033.jpg` = 2 (`R05`, `R08`, plus downscaled Earths inside `R03`); `PIA18182.jpg` = 1 (`R04`); `weic2310a_unannotated.png` = 1 (`R06+R07` back-to-back, or 2 if counting `R03`'s underlying plate). All within the `<= 2` still-appearance rule.

---

## 2. Check Against the Five J4400 FIX Ruling Items

### (1) R03 Earth/Uranus size comparison (4.0–8.0 s): **PASS**
- **Sources & locked ratio:** Built from verified held `weic2310a_unannotated.png` and `PIA18033.jpg` as `code_graphic_064_short04_r03_size_v11.mp4`. Uses the locked `064` claims-pack diameters from `01_Script/SOURCES.md` (`51,118 km` Uranus equatorial diameter, Row 13; `12,756 km` = `2 × 6,378.137 km` Earth equatorial diameter, Rows 5 & 12 -> ratio `4.00737×`). No invented precision.
- **Scale & pixel check:** Uranus equatorial (vertical) limb in `weic2310a` is `764 px` (`U_EQ`). Both bodies share exact pixels-per-km (`d = 764 × (1920/ch) × 12,756 / 51,118`). At `frame 180` (`t = 7.50 s`, `ch = 1970.40 px`, scale `0.9744×`), each Earth is `185.77 px`, so four Earths span `743.09 px` vs Uranus's `744.46 px` equatorial diameter (`728.87 px` horizontal polar diameter; `7.11 px` / `0.98%` overhang per side due to Uranus's real oblateness, visually flush on the glowing limb). Uranus plate upscale is `<= 1.00×`; Earth (`8000×8000`) is heavily downscaled.
- **Full-size visual inspection (`full_frame_0098`, `0108`, `0120`, `0132`, `0144`, `0168`, `0180`, `0190`):** All four Earths are crisp, unmistakably real textured NASA Blue Marble globes (North/Central America, oceans, clouds, soft dark drop shadow for crisp contrast against bright Uranus) gliding in left-to-right on staggered arcs (`MOVES = [(0.0, 0.80), (0.95, 0.75), (1.80, 0.75), (2.65, 0.75)]` s after cut; landing by `7.40 s` and holding `0.60 s` to `8.00 s`) over full-bleed JWST Uranus (`ch: 1920 -> 1977.6 px`). Not a static crop-zoom; zero padding; zero sharpening halos.
- **Text-free, safe band, timing, sole teaching graphic:** Zero labels, arrows, or numbers in the graphic (only ordinary verbatim single-word captions at `y = 1360`). Earth discs stay within `y = 807.1..1052.9 px` (inside the 16:9 centre safe band `656.3..1263.8 px`), after `2 s` (`4.0–8.0 s`) and clearing `1.0 s` before the `9–14 s` parent title. No other teaching graphic exists in the cut.

### (2) R06 / R07 unannotated Uranus (`12.25–16.083 s`): **PASS**
- **Full-size inspection (`full_frame_0330.png` at `13.75 s`, `full_frame_0360.png` at `15.00 s`):** The v10 `R06` tilt arc, axis, reference lines, and teaching labels are completely removed. Only the required `9–14 s` parent title (`Every Planet Explained / in 12 Minutes / (Mercury to Neptune)`, clearing at the `14.0 s` cut to `R07`) and verbatim captions remain.
- **Orientation & framing:** `weic2310a_unannotated.png` is unrotated, preserving sideways ring structure above and below the globe. `R07` (`1.39×`) frames the full globe limb-to-limb with ring arcs visible top and bottom (no cropped right limb).
- **R07 low-detail warning (`0:15`):** `picture_qa` and `polish_gate` warn `edge density 0.0074 < film p5 0.0087`. Full-size inspection of `full_frame_0360.png` confirms this reflects Uranus's naturally smooth cyan atmosphere in JWST `weic2310a`; polar cap, bright storm spot, crisp limb, and concentric rings are clean with zero artefacts.

### (3) VO breaths under 0.25 s and `"possibly"` kept: **PASS (acoustic/record)**
- **Verbatim word preservation:** `064_short04_uranus_sideways_v11_words.json` contains all **46 spoken words**, matching `v10` word-for-word (`True`), including `"possibly"` at `18.41–18.91 s` (`src 536.48–536.98 s`). No TTS used. `coverage.json` passes `100%` across all 10 source windows.
- **Independent 10 ms RMS silence audit (`064_short04_uranus_sideways_v11_stem_vo.wav`):**
  - At `-45 dBFS`: internal silences `>= 0.10 s` are `2.14–2.25 (0.11 s)`, `4.54–4.76 (0.22 s)`, `5.14–5.24 (0.10 s)`, `8.87–9.04 (0.17 s)`, `12.04–12.24 (0.20 s)`, `15.94–16.13 (0.19 s)`, `18.20–18.40 (0.20 s)`, `20.38–20.58 (0.20 s)` (plus end tail `22.92–23.58 = 0.66 s`). Every internal silence is **`<= 0.22 s`** (under the `0.25 s` limit; the former `0.44 s` early bridge is cleanly tightened).
  - Even at `-40 dBFS`, the longest internal silence is `0.23 s` (`< 0.25 s`).
  - All 5 newly split inter-clause cut boundaries (`seg 2..9`) sit in `-54.6 dB` to `-110.6 dB` noise floor (no clipped speech energy).
- **Retiming consistency:** Captions, cut bounds, `9–14 s` parent title, SFX hits (`whoosh` at `4.00 s`, `rumble` at `12.25 s`; `sfx_kit.py level` PASS: VO `-16.7 LUFS`, SFX `-40.9 LUFS`, 6 hits), loop (`23.583 s`), and `coverage.json` all align.

### (4) Opener shadow pass, highlight headroom, loop, R02 recentring, and Voyager replacements: **PASS**
- **Full-size opener inspection (`full_frame_0000`, `0003`, `0006`, `0012`, `0024`, `0048`, `0565`):**
  - The darkening-only shadow pass (`gain <= 1`, `0.04–0.46 s`) enters clearly from the left in `0003` (`0.125 s`, mean luma `164.1`), crosses the centre of Uranus in `0006` (`0.250 s`, mean luma `150.8`), and clears cleanly by `0012` (`0.500 s`, mean luma `173.1`).
  - **Zero clipping:** Pre-encode clamp (`min(246, round(v * 0.965))`) gives `0.00%` pixels `>= 250` in the planet zone (`y = 500..1300`) across frames `0–48`; after film grain and H.264 encode, `gray >= 250` across the whole frame (including white hook text) is `1.56–2.29%` (vs `14.3%` in v10), and `planet_zone` max-channel `>= 250` is `0.08–0.83%`. Polar cap shading, storm dot, bright limb, and concentric rings retain clear detail throughout.
  - **First-second motion & composition:** `16%` pull-out in `0–1 s` (`motion_0_1s = 32.49`, `frame0_kick_0_0_5s = 12.41`), `0.0%` near-black/empty sky on frame 0 (`>= 60%` subject: Uranus + rings fill 100% of frame 0), native upscale `2.34×` (`<= 2.35×`). Underlying Webb softness is within the J4400 ruling allowance.
  - **Loop geometry (`full_frame_0565` vs `full_frame_0000`):** Framing, colour, and hook text match cleanly (`0.36/255` mean abs diff on pre-grain PNGs; `2.60/255` on encoded MP4 with temporal grain).
- **R02 recentred (`full_frame_0070.png`):** `PIA02963_borderless.jpg` (`1.18×`) centres the full golden ring ellipse cleanly around the globe.
- **Replaced degraded `PIA01488` stills:** Replaced with `PIA18182.jpg` (`R04`, `1.16×`, `8.0–9.0 s`, `full_frame_0205.png`) and `PIA02963_borderless.jpg` (`R09`, `1.19×`, `18.333–21.667 s`, `full_frame_0460.png`). `full_frame_0205.png` shows an off-centre Voyager 2 cyan Uranus limb against black space — crisp, authentic, non-degraded, and appropriate for a `1.0 s` bridge on `"orbit."`.

### (5) Scales and records match `cuts.json`: **PASS**
- Independently recalculated native upscales from `build_v11.py`'s `geom()` and actual native image dimensions match `cuts.json`, `E1_AUDIT.json`, and `HANDOVER_v11.md` on every row (`R01–R10`):

| Row | Time (s) | Source | Native (px) | Crop H (px) | `cuts.json` / `E1` / Recalc | Handover |
|---|---|---|---:|---:|---:|---:|
| R01 | 0.000–2.208 | `weic2332a_hires.jpg` | 2048×1536 | 822.0 → 1112.4 | 2.3358× | 2.34× |
| R02 | 2.208–4.000 | `PIA02963_borderless.jpg` | 2160×2160 | 1687.5 → 1624.1 | 1.1822× | 1.18× |
| R03 | 4.000–8.000 | `code_graphic_…_r03_size_v11.mp4` (`weic2310a` + `PIA18033`) | 2000×2000 | 1920.0 → 1977.6 | 1.0000× | 1.00× |
| R04 | 8.000–9.000 | `PIA18182.jpg` | 1720×1720 | 1720.0 → 1653.8 | 1.1609× | 1.16× |
| R05 | 9.000–12.250 | `PIA18033.jpg` | 8000×8000 | 8000.0 → 7692.3 | 0.2496× | 0.25× |
| R06 | 12.250–14.000 | `weic2310a_unannotated.png` | 2000×2000 | 1880.0 → 1767.2 | 1.0865× | 1.09× |
| R07 | 14.000–16.083 | `weic2310a_unannotated.png` | 2000×2000 | 1420.0 → 1377.4 | 1.3939× | 1.39× |
| R08 | 16.083–18.333 | `PIA18033.jpg` | 8000×8000 | 6896.6 → 6666.7 | 0.2880× | 0.29× |
| R09 | 18.333–21.667 | `PIA02963_borderless.jpg` | 2160×2160 | 1661.5 → 1611.9 | 1.1911× | 1.19× |
| R10 | 21.667–23.583 | `weic2332a_hires.jpg` | 2048×1536 | 854.9 → 822.0 | 2.3358× | 2.34× |

---

## 3. Channel Review Gates (Short Applicable Items)

- **Teach on screen (Short: 1 DATA, 5 STYLE, 6 MOTION):**
  - `1. DATA`: **PASS** — single true-scale Earth/Uranus width comparison matches `SOURCES.md` (`51,118 / 12,756 = 4.007×`) and reads clearly with sound off.
  - `5. STYLE`: **PASS** — own code graphic, real NASA/ESA bodies, text-free, inside 16:9 safe centre band (`y = 807..1053`), clear of `0–2 s` and `9–14 s` title, full-bleed with no black slab or padding.
  - `6. MOTION`: **PASS** — Earths animate in smoothly across `4.0–7.4 s`, hold `0.6 s` (`<= 4 s`), no back-to-back code graphics.
- **Polish pass (Short: 1 SFX, 3 GRAIN):**
  - `1. SFX`: **PASS** — `sfx_kit.py level` PASS (`VO -16.7 LUFS`, `SFX -40.9 LUFS`, 6 hits, retimed to `4.00 s` and `12.25 s`).
  - `3. GRAIN`: **PASS** — temporal grain (`noise=alls=4:allf=t`) applied before encode; `polish_gate` PASS (`0` fails).

---

## 4. Non-Blocking Advisory Notes for the Chief

1. **`R04` (`full_frame_0205.png`, `PIA18182.jpg`, 1.0 s):** Visually minimal (clean Voyager 2 cyan limb on black space with faint inherent NASA mosaic seam), but sharp and authentic; acceptable as a 1.0 s visual transition between `R03` and `R05`.
2. **Minor rounding deltas vs handover:** Encoded MP4 loop diff measured `2.60/255` (handover `2.3/255`; pre-grain PNGs `0.36/255`); longest `-45 dBFS` internal silence measured `0.22 s` at `4.54–4.76 s` (handover `0.21 s` at `4.55–4.76 s`, 10 ms frame-edge quantization). Both comfortably pass.
3. **Carried v10 opener splice (`seg 0 -> seg 1`):** `seg 1` begins at `0.98 s` (`-30.0 dB`, 40 ms before `"roll"`), unchanged from v10; confirm natural breath transition by ear during Ben's watch.
4. **Carried advisory metrics:** Runtime `23.583 s` sits inside the `22–27 s` house lock (triggers the `gate_shorts_open.py` advisory warning outside `16.0–19.0 s`), and `46` spoken words are carried verbatim from locked v08/v10 clauses (no TTS).
5. **Cosmetic script note:** `build_v11.py` L242 retains an unused `.mp4` branch string referencing `plate_031_r26_iss_clouds_v01.mp4`; it is never triggered (`pool.json` is clean).

---

## 5. Full-Size Frames Inspected

- **Opener & shadow pass:** `full_frame_0000.png`, `full_frame_0003.png`, `full_frame_0006.png`, `full_frame_0012.png`, `full_frame_0024.png`, `full_frame_0048.png`
- **R02 recentred:** `full_frame_0070.png`
- **R03 comparison sequence:** `full_frame_0098.png`, `full_frame_0108.png`, `full_frame_0120.png`, `full_frame_0132.png`, `full_frame_0144.png`, `full_frame_0168.png`, `full_frame_0180.png`, `full_frame_0190.png`
- **R04–R10 & loop:** `full_frame_0205.png`, `full_frame_0260.png`, `full_frame_0330.png`, `full_frame_0360.png`, `full_frame_0420.png`, `full_frame_0460.png`, `full_frame_0520.png`, `full_frame_0565.png`
- **Sheets & cover:** `contact_sheet.jpg`, `picture_qa/picture_qa_review.jpg`, `064_short04_uranus_sideways_v11_open_sheet.jpg`, `064_short04_uranus_sideways_v11_cover.jpg`
