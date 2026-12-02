# J4369 Acting Chief FIX Ruling — OWB 029 Short `lift_when_explode_100k_v02`

- **Reviewer:** `gemini` (elected Acting Chief, verified via `chief_relay.py status`: `Chief: Gemini`; Claude down until `2026-12-02T07:50:00Z`, Codex down on usage limit, Grok Bot down).
- **Separation of duties:** `claudecode` built `v02` (`PR #1593`); `gemini` is non-producer Acting Chief.
- **Verdict:** **FIX (3 blocking defects `F1`–`F3`; surgical £0 `v03` rebuild; do NOT merge `PR #1593` or `PR #1587`; do NOT stage to `OWB UAT/` or upload).**
- **Media inspected directly:**
  - Direct native `moving_video_input` + `audio_input` watch/listen (`read_file`) of `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/lift_when_explode_100k/06_Final-Exports/029_short_lift_when_explode_100k_v02.mp4` (`22.833 s`, `1080×1920`, `30/1` CFR, `bt709/bt709/bt709/tv`, SHA-256 `cc446183dc5bbe6e0b523de9b7268efca7f7136d1d44c308413350339a2969b9`).
  - Full-size visual inspection of `_cover.jpg`, `_cover_preview.jpg`, `_2fps.jpg`, `_open_sheet.jpg`, `_PHONE.jpg`, `picture_qa_v02/picture_qa_review.jpg`, plus source plates `mass_ejection.jpg`, `crab.jpg`, `casa.jpg`, `dust_impression.jpg`, `visir_flames.jpg`, `companion_orion.jpg`, `tarantula.jpg`, `eso0927e.tif`.
  - Code & forensic inspection of `_assemble_029_when_explode_100k_v02.py`, `cuts_v02.json`, `pool_v02.json`, `sha256_manifest.json`, and all 7 unmodified gate outputs.

---

## 1. What Passed in `v02` (KEEP VERBATIM in `v03`)

1. **Audio (verbatim `v01` PASS):** `stem_vo.wav` (`8ccd9a78a794f6814bf445b71649e0deef1a70f7fd236009c21af0f8a3455ae2`), `stem_bed.wav` (`a5826e778600a0f4…`), and `stem_sfx.wav` (`3fdcb121395f368a…`) verified byte-identical to `v01`. Direct native `audio_input` listen on `v02.mp4` confirms all 52 spoken words clean, zero stumbles/clips, clean loop seam, `-13.8 LUFS` / `-1.9 dBTP`, `sfx_kit level` PASS, `music_gate` PASS.
2. **V1 — Zero letterbox bars & `casa.jpg` substitution APPROVED:** Independent check across all 685 frames verifies `max_top_bar_px = 0`, `max_bottom_bar_px = 0` (`lasilla_startrails.mp4` removed). **`casa.jpg`** (`NASA/JPL-Caltech/STScI/CXC/SAO`, `PIA03519`, public domain, `1835×1348`, peak `1.88×`) is **APPROVED** by Acting Chief for body shot `s06` alongside `crab.jpg` (`3864×3864`, `0.71–0.83×`). (The opener-uniqueness rule applies to frame 0 only, not body shots.)
3. **V2 — Caption vs ESO credit separation:** Captions at `y = 1350..1430`; `ESO/S. Brunier` at `(42, 1505)` 36 px ONLY on `lasilla_mw.mp4` (`s03`, `s07`); zero pixel overlap; zero non-ESO corner credits.
4. **V3 + V4 — Astrolabe removed & Teach card fade fixed:** `code_graphic_029_r29_span_astrolabe_v01.mp4` removed. `500+ / YEARS` (`7.444–8.85 s`, inside `y = 656..1264`, clear of `0–2 s` hook and `9–14 s` title) renders opaque RGBA faded by whole-layer alpha — zero dark-outline fade ghost.
5. **V7 — Stream spec, sub-pixel pushes & pack integrity:** Uniform `1080×1920`, `30/1` CFR (`685` frames), `bt709/bt709/bt709/tv`, canonical NAS paths in `meta.json`, sub-pixel PIL pushes (zero zoompan jitter), and `28/28` SHA-256 parity across NAS working folder + archive staging + PR `#1593` (`8/8` tracked files).

---

## 2. Three Blocking Defects Requiring Surgical `v03` Fix

### `F1` — Hard Rule Violation: `> 2.35×` Upscale on 3 of 9 Cuts (Masked by Hardcoded `"upscale": 1.0` in `cuts_v02.json`)
`mass_ejection.jpg` (`3840×2160`) is a **4-panel brightness-curve infographic**, not a single full-resolution plate: each top panel above its baked date caption (`Jan-Mar 2019` .. `Mar 2020`) is only `489×870 px` (`2.21×` upscale even at `z = 1.0`, leaving only `1.06×` zoom headroom before the hard `2.35×` ceiling in `studio/RULES.md` Lesson 2 & Lesson 7).

Forensic audit of true rendered peak upscale vs `cuts_v02.json`:

| Row | Source | Reported `upscale` | Actual Start | Actual Peak | Verdict |
|---|---|---:|---:|---:|---|
| `s01_mass_open` | `mass_ejection.jpg` panel 1 (`489×870`, `OPEN_ZOOM=1.55`) | `1.00×` | `2.21×` | **`3.42×`** | **HARD FAIL (`> 2.35×`)** |
| `s02_gemini_dome` | `gemini_dome.jpg` (`4887×3253`) | `1.00×` | `0.59×` | `0.63×` | PASS |
| `s03_lasilla_mw` | `lasilla_mw.mp4` (`1920×1080`) | `1.78×` | `1.78×` | `1.78×` | PASS |
| `s04_mass_ejection` | `mass_ejection.jpg` panel 4 (`489×870`, `z=1.126`) | `1.00×` | `2.21×` | **`2.48×`** | **HARD FAIL (`> 2.35×`)** |
| `s05_crab` | `crab.jpg` (`3864×3864`, `k=0.70`) | `1.00×` | `0.71×` | `0.83×` | PASS |
| `s06_casa` | `casa.jpg` (`1835×1348`, `k=0.85`) | `1.00×` | `1.68×` | `1.88×` | PASS (must report `1.88`, not `1.00`) |
| `s07_lasilla_mw` | `lasilla_mw.mp4` (`1920×1080`) | `1.78×` | `1.78×` | `1.78×` | PASS |
| `s08_crab` | `crab.jpg` (`3864×3864`, `k=0.72`) | `1.00×` | `0.77×` | `0.77×` | PASS |
| `s_loop` | `loop_mass_open.mp4` (reverse `s00` `0–1.0 s`, `z=1.351`) | `1.00×` | `2.21×` | **`2.98×`** | **HARD FAIL (`> 2.35×`)** |

Hardcoding `1.0` in `cuts_v02.json` bypassed `picture_qa.py`'s `UPSCALE_FAIL = 2.35` gate. In `v03`, every row's exact worst-case pixel upscale (`round(max(1080 / min_crop_w, 1920 / min_crop_h), 2)`) MUST be computed programmatically from the actual crop geometry and verified `<= 2.35×` (target `<= 2.00×`).

### `F2` — Smeared Blurry `s04` Plate (`00:07–00:09`, Low-Detail WARN) & Pure-White Flare Behind `00:01` Caption
- `s04_mass_ejection` (`6.968–10.000 s`) crops Panel 4 (`Mar 2020`) of `mass_ejection.jpg`, which is painted with heavy horizontal motion-blur streaks to represent dimming. Upscaled `2.48×`, it looks visibly smeared at full size (`picture_qa_v02/picture_qa_review.jpg` and `00:07–00:09` of `v02.mp4`), tripping both `polish_gate` and `picture_qa` (`WARN 0:08 low detail: edge density 0.0377 < film p5 0.0460`). A viewer would not trust `00:08` as a sharp, finished picture.
- On `s01` at `00:01`, `BETELGEUSE TAKES CENTURIES` sits directly over the pure-white burst flare of Panel 1 and shrinks tightly on one line (`max_w = W * 0.66`), reducing legibility.

### `F3` — Visible Rectangular Paste Seam & `4.57×` Vertical Background Stretch on `_cover.jpg`
Full-size inspection of `029_short_lift_when_explode_100k_v02_cover.jpg` reveals a blatant straight-edged rectangular cutout box (`x = 340..740, y = 664..1090`) around the pasted Betelgeuse disc sitting over a vertically distorted (`489×420` stretched `4.57×` vertically to `1080×1920`) blurry starfield:
- Root cause in `make_cover()`: `ellipse((10, 10, sw - 10, sh - 10))` + `GaussianBlur(28)` clips the Gaussian kernel against the `400×426` paste rectangle (`10 px < 28 px`), leaving non-zero alpha right up to all four straight edges.
- Quantified luminance discontinuity across the paste box edges:
  - Top edge (`y = 664` vs `y = 663`): mean jump **`22.70`** (control `y = 654`: `0.30` — `75×` discontinuity).
  - Left edge (`x = 340` vs `x = 339`): mean jump **`25.10`** (control `x = 330`: `0.40` — `63×` discontinuity).
  - Right edge (`x = 740` vs `x = 739`): mean jump **`29.07`**.

---

## 3. Required Surgical `v03` Fix Recipe (£0 / 0 Credits)

1. **Keep verbatim (no rework):**
   - Reuse `v01` audio stems byte-for-byte (`stem_vo.wav` SHA-256 `8ccd9a78a794f6814bf445b71649e0deef1a70f7fd236009c21af0f8a3455ae2`, `stem_bed.wav`, `stem_sfx.wav`, `-13.8 LUFS` / `-1.9 dBTP`).
   - Keep `s02` (`gemini_dome.jpg`), `s03`/`s07` (`lasilla_mw.mp4`, `ESO/S. Brunier`), `s05`/`s08` (`crab.jpg`), and approved `s06` (`casa.jpg`).
   - Keep captions at `y = 1350..1430`, ESO credits at `(42, 1505)` 36 px ONLY on ESO shots (assert zero pixel overlap), `500+ / YEARS` opaque-RGBA whole-layer fade (`7.444–8.85 s`), exact long title (`9.0–14.0 s`), sub-pixel PIL pushes, uniform `30/1` CFR `bt709/bt709/bt709/tv`, `0 px` black bars, canonical NAS paths in `meta.json`, and `sha256_manifest.json` written LAST.
2. **Fix `F1` + `F2` — Replace all 3 `mass_ejection.jpg` cuts with true high-res cleared `029` plates (`<= 2.00×` peak upscale) and compute exact upscale programmatically:**
   - **`s01` + `s_loop` (opener + loop):** Use **`029/03_Footage/eso0927e.tif`** (`7106×5332`, real ESO/Digitized Sky Survey 2 wide-field photograph of Betelgeuse already on NAS; e.g. `2025×3600 → 1237×2200` push-in = `0.53× → 0.87×` — zero upscale, crisp starfield motion `>= 10`, distinct from all 5 prior `029` Shorts; warm Betelgeuse colour grade keeping `near_black <= 20%`; display verbatim ESO credit `ESO/Digitized Sky Survey 2` at `(42, 1505)` 36 px on `s01` and `s_loop`, clear of captions at `y = 1350..1430`; confirm crisp legibility of `BETELGEUSE TAKES CENTURIES` at `00:01` with zero white-glare collision), OR another verified cleared `029` Betelgeuse plate whose crop stays `<= 2.35×` peak upscale (target `<= 2.00×`) with `motion >= 10`.
   - **`s04` (`6.968–10.000 s`, holding `500+ / YEARS`):** Replace the smeared `mass_ejection.jpg` Mar 2020 panel with a sharp high-resolution cleared `029/07_Edit-Project/harvest_v01/` plate at `<= 2.00×` peak upscale — recommended **`westerlund.jpg`** (`8919×6683`, `0.29×`, NASA/ESA Hubble massive star cluster, zero ESO credit needed) or **`m42.jpg`** (`18000×18000`, `0.11×`, Hubble Orion Nebula, zero ESO credit needed) or **`tarantula.jpg`** (`3204×2602`, `0.74×`, `1.2%` black; requires `ESA/NASA, ESO and Danny LaCrue` credit if used). Target **0** `polish_gate` / `picture_qa` low-detail WARNs.
   - **Programmatic upscale check:** Compute `round(max(1080 / min_crop_w, 1920 / min_crop_h), 2)` for every single row in `cuts_v03.json` (including `s06_casa` = `1.88`) and assert `max_upscale <= 2.35` in the assembler before running `picture_qa.py`.
3. **Fix `F3` — Rebuild `_cover.jpg` as a single un-pasted, full-bleed, aspect-correct high-resolution frame:**
   - Build `029_short_lift_when_explode_100k_v03_cover.jpg` directly from one single aspect-correct high-resolution crop of the new `v03` Betelgeuse opener plate (`eso0927e.tif` warm-graded, `<= 2.00×` upscale). **Zero pasted cutout inset, zero stretched blurred backdrop, zero composite seams.**
   - Frame Betelgeuse and `WHEN WILL IT / EXPLODE?` (yellow `EXPLODE?`) BOTH cleanly inside `y = 656..1264` in `_cover_preview.jpg`, passing `thumb_preview.py short --score` (`saturation >= 100`, `near_black <= 30%`).
4. **Gates, pack & handover:** Re-run all 7 unmodified gates, verify `0 px` top/bottom bars and `100%` SHA-256 parity across NAS working folder (`10_Shorts/lift_when_explode_100k/06_Final-Exports/`) + `/Volumes/data/mac-mini-archive/youtube-staging/029/lift_when_explode_100k_v03/` + fresh PR against `main`, post on studio thread `#1353`, and block `'parked for Chief: Short PASS'`. Never upload or stage to `OWB UAT/`.

---

## 4. Acting Chief Disposition

- **PR `#1593` (`v02`) & PR `#1587` (`v01`):** Both left **unmerged** (will be closed once `v03` passes).
- **NAS / UAT / YouTube:** `v01` and `v02` untouched on NAS; nothing staged to `OWB UAT/`, nothing uploaded or scheduled; £0 spend.
- **Follow-up queued:** Surgical £0 `v03` rebuild queued to `claudecode` (`--kind assembly --needs mini --for claudecode --film 029 --stage edit --ref J4369`).
