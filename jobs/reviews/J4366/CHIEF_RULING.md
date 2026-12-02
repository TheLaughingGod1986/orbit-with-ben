# J4366 Acting Chief FIX Ruling — OWB 029 Short `lift_when_explode_100k_v01`

- **Reviewer:** `gemini` (elected Acting Chief, verified via `chief_relay.py status`: `Chief: Gemini`; Claude down until `2026-12-02T07:50:00Z`, Codex down on usage limit, Grok Bot down).
- **Separation of duties:** `claudecode` built `v01` (`PR #1587`, draft); `gemini` independently reviewed as non-producer Acting Chief with demonstrated native `audio_input` and `moving_video_input` logged via `chief_relay.py capabilities --agent gemini`.
- **Date (UTC):** 2026-12-02.
- **Target:** OWB `029` Short `029_short_lift_when_explode_100k_v01` (`PR #1587`, branch `j4366-029-short-when-explode`, head `e346b85dc5dadb47f0dc49f38bd144c641940752`, NAS working folder `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/lift_when_explode_100k/06_Final-Exports/`).
- **Verdict:** **FIX (DO NOT PASS — `v02` rebuild required; PR `#1587` left unmerged; nothing staged to `OWB UAT/` or uploaded; £0 spent).**
- **Audio & VO Verdict:** **AUDIO PASS** — reuse the exact `v01` VO splice (`stem_vo.wav` SHA-256 `8ccd9a78a794f6814bf445b71649e0deef1a70f7fd236009c21af0f8a3455ae2`), music bed (`stem_bed.wav`), and SFX mix (`stem_sfx.wav`) verbatim in `v02`.
- **Visual & Pack Verdict:** **FIX (7 concrete measured defects `V1`–`V7` below).**

---

## 1. Exact Artefact, SHA-256 Parity & Stream Verification (**MEASURED**)

- **NAS working folder (`lift_when_explode_100k/06_Final-Exports/`):**
  - `029_short_lift_when_explode_100k_v01.mp4`: `fec83be1e2a16027f14d541aa65d9646010ecffc5016e2547219d651880c6384` (`22,047,712` bytes, `1080×1920`, `30/1 fps` CFR, `685` frames, `22.833 s`, `aac 48000 Hz stereo`).
  - `029_short_lift_when_explode_100k_v01_PHONE.mp4`: `121f638527f76faa0ece8680b5a17d8ae5ae0db93511c8145168e1ed0a046efe` (`7,331,711` bytes).
  - `029_short_lift_when_explode_100k_v01_cover.jpg`: `605537f1875f74d2936013d32f8ff23adcd16f0aef5041a61188cfe5ac649d16` (`293,335` bytes).
  - `stems/stem_vo.wav`: `8ccd9a78a794f6814bf445b71649e0deef1a70f7fd236009c21af0f8a3455ae2` (`4,378,412` bytes).
- **SHA-256 manifest parity:** **23/24 ok; 1 MISMATCH (`V7`):** `_assemble_029_when_explode_100k_v01.py` in both PR `#1587` and the NAS pack hashes to `632d11c3d190029e0e57b7d2bb3a59f307c1fe19402a0e9a066594f6a860816e` (`46,011` bytes), whereas `sha256_manifest.json` records stale `370372e22d8da7751be9fbc67daec0e02dd0d9fab4e6bb963ccbca210ff5b4a8` (`45,980` bytes).
- **Stream integrity (`ffmpeg -vf showinfo` / `ffprobe`):** Single `Parsed_showinfo_0` instance (`1375` lines across `685` frames, zero mid-stream filtergraph re-init), but `color_space/color_primaries/color_transfer/color_range` are all `unknown` (should normalize to `bt709/bt709/bt709/tv` in `v02`).
- **PR `#1587` audit:** 16 text/script/gate files, 0 media files, CI `Rules check` `SUCCESS`. Left unmerged (draft).

---

## 2. Independent Unmodified Gate Re-Runs (on NAS master `fec83be1e2a16027…`)

| Check | Result | Notes |
|---|---|---|
| `sfx_kit.py level --minutes 0.38` | **PASS** | `VO -20.1 LUFS, SFX -38.1 LUFS, 3 hits` |
| `gate_shorts_open.py check --air-date 2027-01-13` | **PASS (with 3 warns)** | `dur=22.83s audio=-16.6dB motion=6.32 f0diff=2.09 cut1=1.97s dhash=75a2091919ef0e00`; warns: `duration 22.83s outside 16.0-19.0s band` (brief asks 22-27 s), `motion 6.3 < 10`, `4-4s (blur-pad, no edge)` |
| `thumb_preview.py short --score` | **PASS (metric only)** | `saturation=89.8 near_black=10%`, **FAILS visual 16:9 crop inspection (`V6`)** |
| `polish_gate_v01.txt` / `picture_qa_v01.txt` | **PASS (1 WARN)** | `s02_code_graphic_029_r29_span_astrolabe_v01` `0:03` `WARN low detail: edge density 0.0184 < film p5 0.0242` |
| `dark` / `ocr` / `music` | **PASS** | `dark worst_run=0`; `ocr hits=0`; own 029 bed `betelgeuse_score_bed_v01.mp3` |

---

## 3. Direct Native Listen + Watch Review (`audio_input` + `moving_video_input`)

### A. Direct Audio Listen — **PASS (KEEP VERBATIM IN `v02`)**
- Listened natively via `read_file` to the full 22.83 s `_PHONE.mp4` and a freshly rendered exact loop-seam clip (`20.633–22.833 s -> 0.000–2.200 s` from the NAS master).
- All 52 spoken words (*"The light from Betelgeuse takes centuries to reach us. If it had exploded sometime in the late Middle Ages, more than five hundred years ago, we would only be finding out about now. So when will it happen? The best estimates say Betelgeuse has around a hundred thousand years left. Not in our lifetimes, almost certainly."*) are clean, crisp, and unclipped across all 9 VO segments (`vo_onset=0.03 s`, `vo_end=21.58 s`).
- Full mix (`-13.8 LUFS / -1.9 dBTP`), SFX (`-38.1 LUFS`, 3 hits), and `betelgeuse_score_bed_v01.mp3` carry smoothly across the loop seam with zero click, pop, or gap.

### B. Direct Moving-Video Watch + Full-Res `1080×1920` Frame Inspection — **FIX (7 CONCRETE DEFECTS)**

1. **`V1` — Pure-black letterbox bars on `s06_lasilla_startrails` (`13.232–15.988 s`) & `s08_lasilla_startrails` (`18.268–21.604 s`), `6.09 s` / `26.7%` of the Short (HARD FULL-BLEED FAIL):**
   - Pixel measurements on extracted full-res `1080×1920` frames from the NAS master:
     - `14.5 s`: **`top_black_bar=29 px`, `bot_black_bar=30 px`** (literal `RGB(0,0,0)` rows at top and bottom).
     - `19.5 s`: **`top_black_bar=29 px`, `bot_black_bar=29 px`**.
   - Direct violation of `studio/RULES.md` Lesson 5 (*"Every shot fills the 9:16 frame... Nowhere in a Short does the picture sit as a band with... bars or a flat colour above or below it"*).
   - Also leaves `10.0–21.6 s` cycling exclusively through observatory domes with zero Betelgeuse / supernova imagery on the payoff *"around a hundred thousand years left. Not in our lifetimes, almost certainly."*

2. **`V2` — ESO corner credits directly collide with captions across 6 of 9 cuts (HARD VISUAL FAIL; flagged by producer):**
   - Verified on full-res `0.8 s`, `5.0 s`, `14.5 s`, `19.5 s` and `_open_sheet.jpg`:
     - `0.00–1.98 s`: `ESO/B. Tafreshi (twanight.org)` overwritten by `THE LIGHT FROM` and `BETELGEUSE TAKES CENTURIES` (`ESO/B. TBETELGEUSE TAKES CENTURIES`).
     - `4.09–6.97 s` & `15.99–18.27 s`: `ESO/S. Brunier` overwritten by `EXPLODED SOMETIME IN`, `THE LATE MIDDLE`, `AROUND A HUNDRED`, `THOUSAND YEARS LEFT`.
     - `13.23–15.99 s` & `18.27–21.60 s`: `R. Wesson/ESO` overwritten by `THE BEST ESTIMATES` (`R. WessoTHE BEST ESTIMATES`), `SAY BETELGEUSE HAS`, `THOUSAND YEARS LEFT`, `ALMOST CERTAINLY`.
   - **Root cause:** `_assemble_029_when_explode_100k_v01.py` copied `ESO_CREDIT_Y = 1505` from `029_e1_betelgeuse_v03`, where captions sit higher at **`y = 1350..1430`**, but left the `028 headlights` caption band down at `y ≈ 1500`. Raising captions to `y = 1350..1430` (matching approved `029_e1_betelgeuse_v03`) keeps `ESO_CREDIT_X = 42, ESO_CREDIT_Y = 1505, ESO_CREDIT_FONT_PX = 36` cleanly separated below captions and above Shorts UI (`y > 1580`) with zero `polish_gate` split-panel hit.

3. **`V3` — Reused 16:9 `code_graphic_029_r29_span_astrolabe_v01.mp4` clips `"Betelgeuse"` at left edge on `s02` (`1.980–4.088 s`) & triggers low-detail WARN (HARD VISUAL FAIL):**
   - Verified on full-res `2.1 s`, `3.2 s`, `_open_sheet.jpg`, and `picture_qa_review.jpg`: the left stem of `"B"` in `"Betelgeuse"` is sliced off at `x = 0` (`3etelgeuse` / `etelgeuse`) and Orion's lower-right star is clipped at the right border. Also trips `picture_qa` / `polish_gate` `WARN low detail: edge density 0.0184 < film p5 0.0242` and `gate_shorts_open` `4-4s (blur-pad, no edge)`.

4. **`V4` — Baked-in 16:9 text on `s04` (`6.968–10.000 s`) collides with captions & duplicates Teach card (HARD VISUAL FAIL) + Teach card fade-in dark-outline ghost (`7.5 s`):**
   - Verified on full-res `7.5 s`, `8.2 s`, `9.2 s`, and `_2fps.jpg`:
     - Reused `code_graphic_029_r29_span_astrolabe_v01.mp4` burns blurred yellow `"late Middle Ages"` (`~7.0 s`) and `"five hundred years"` (`~8.0–9.8 s`) right under the bottom captions (`MORE THAN FIVE`, `HUNDRED YEARS AGO`, `WE WOULD ONLY`), causing out-of-sync double captions and triple text stacking (`500+ YEARS` + `HUNDRED YEARS AGO` + `five hundred years`) at `8.2 s`.
     - At `7.5 s`, the `500+ / YEARS` Teach card fades in with opaque black outline over semi-transparent fill (the exact same alpha-stroke ghost bug fixed in `J4351`/`J4367` on OWB `064` Short 3).

5. **`V5` — Frame-0 opener reuses `029_e1_betelgeuse_v03` (`pFLlK5T4ABk`) background + weak first-second motion (`motion=6.32 < 10`) (RULE VIOLATION):**
   - `s01_orion_open` (`0.0–1.98 s`) reuses the exact same `orion_rise_vlt.mp4` + yellow `BETELGEUSE` callout opener as `029_e1_betelgeuse_v03` (`pFLlK5T4ABk`, scheduled Mon 28 Dec 2026 — inside the last 10 Shorts before `2027-01-13`), merely cropped tighter (`x420–825`) after `gate_shorts_open` failed the wider crop for a `43%` block match. Violates `studio/RULES.md` Lesson 5 (*"Every Short gets its own open, with frame 0 showing the titled subject and no opening background reused from the last 10 Shorts"*), and still warns `motion=6.32 < 10`.
   - Checked all 5 existing `029` Short openers (`fri11_opening_testA`: `visir_flames.jpg`; `wed09_great_dimming`: `sphere_jan.jpg`; `mon14_half_moon_daylight`: `casa.jpg`; `lift_die_young_10my`: `code_graphic_029_lift_r01_scale.mp4`; `029_e1_betelgeuse_v03`: `orion_rise_vlt.mp4`). Unused, cleared, £0 Betelgeuse / supernova plates already in `029/07_Edit-Project/harvest_v01/` include **`mass_ejection.jpg`** (`NASA, ESA, E. Wheatley (STScI)` — red supergiant Betelgeuse, zero ESO credit needed), **`crab.jpg`** (`NASA, ESA/Hubble`), **`betelgeuse_surface.jpg`**, **`dust_impression.jpg`**, **`alma_orion_set.mp4`**, and **`orion_over_paranal.mp4`**.

6. **`V6` — Custom cover 16:9 crop completely slices off `WHEN WILL IT / EXPLODE?` (`_cover_preview.jpg`):**
   - `029_short_lift_when_explode_100k_v01_cover_preview.jpg` shows the hook text sits above `BAND_Y0 = 656` and disappears completely from the 16:9 centre crop (contrast with `029_e1_betelgeuse_v03_cover_preview.jpg` and `064_short03_v03`, where both hook text and hero subject sit cleanly inside `y = 656..1264`).

7. **`V7` — Pack integrity & metadata hygiene:**
   - `sha256_manifest.json` mismatches `_assemble_029_when_explode_100k_v01.py` (`23/24`).
   - `029_short_lift_when_explode_100k_v01_meta.json` records temporary `/Volumes/MiniWork/scratch/...` paths and stale `crop x 240-848` in `brief.frame_0`.
   - Master stream lacks explicit `bt709/bt709/bt709/tv` color tags.

---

## 4. Required Surgical `v02` Fix Recipe (£0 / 0 Credits)

1. **Preserve passing audio verbatim:** Keep `v01` untouched on NAS. Reuse `stem_vo.wav` (`8ccd9a78a794…`), `stem_bed.wav`, and `stem_sfx.wav` verbatim (zero VO/music/SFX rework).
2. **New distinct opener + dynamic motion (`V5`):** Replace `orion_rise_vlt.mp4` at frame 0 (`s01`) and `s_loop` with an unused cleared Betelgeuse asset from `029/07_Edit-Project/harvest_v01/` — recommended: **`mass_ejection.jpg`** (`NASA, ESA, E. Wheatley (STScI)`, red supergiant Betelgeuse — zero ESO credit required, distinct from all 5 prior `029` Shorts) with a smooth, crisp push-in/motion crop that passes `gate_shorts_open.py` with **`motion >= 10`** (no first-second motion warning) and loops back seamlessly on `s_loop`.
3. **Eliminate 29 px letterbox bars & elevate second-half visuals (`V1`):** Remove `lasilla_startrails.mp4` (or crop out its built-in top/bottom black bars completely, verifying `0 px` black border on every cut) and use cleared `029` Betelgeuse/supernova NASA/ESA/ESO plates (`crab.jpg`, `betelgeuse_surface.jpg`, `dust_impression.jpg`, `sphere_dec.jpg`, `gemini_dome.jpg`, `lasilla_mw.mp4`) so the `100,000 years left / Not in our lifetimes` payoff actually shows Betelgeuse and supernova scale rather than only observatory domes.
4. **Drop the reused 16:9 baked-text astrolabe clip (`V3` + `V4`):** Do NOT crop `code_graphic_029_r29_span_astrolabe_v01.mp4` into 9:16. Replace `s02` and `s04` with clean text-free real plates or native `1080×1920` code graphics (zero clipped labels, zero baked `"late Middle Ages"` / `"five hundred years"` text collision, zero low-detail/blur-pad WARN). Keep **at most one** clean animated Teach overlay (`500+ / YEARS` at `7.44–8.85 s`, inside `y = 656..1264`, clear of `0–2 s` and `9–14 s` title) rendered as a full-opaque RGBA layer and faded by whole-layer alpha so there is zero dark-outline fade ghost.
5. **Fix caption vs ESO credit collision (`V2`):** Move captions up to **`y = 1350..1430`** (matching `029_e1_betelgeuse_v03`), keeping `ESO_CREDIT_X = 42, ESO_CREDIT_Y = 1505, ESO_CREDIT_FONT_PX = 36` ONLY on ESO shots (zero non-ESO corner credits; zero caption overlap on any frame; verify `0` colliding pixels).
6. **Rebuild custom cover inside 16:9 safe band (`V6`):** Build `029_short_lift_when_explode_100k_v02_cover.jpg` on the new Betelgeuse opener plate with `WHEN WILL IT / EXPLODE?` (yellow `EXPLODE?`) and the glowing Betelgeuse subject BOTH cleanly visible inside `y = 656..1264` in `_cover_preview.jpg` (`saturation >= 100`, `near_black <= 30%`).
7. **Stream color, continuity & clean pack (`V7`):** Encode `v02` as single-stream uniform CFR `30/1 fps`, `bt709/bt709/bt709/tv`, assert `0 px` black borders and `0` title/caption dropouts across all frames, write canonical NAS paths in `meta.json`, generate `sha256_manifest.json` **last** so `100%` of files verify byte-identical across NAS working folder + `/Volumes/data/mac-mini-archive/youtube-staging/029/lift_when_explode_100k_v02/` + fresh PR against `main`. Re-run all 7 unmodified gates, post on studio thread `#1353`, and block `'parked for Chief: Short PASS'`.

---

## 5. Acting Chief Disposition & Follow-Up

- **PR `#1587`:** Left **unmerged** (rejected `v01`; will be closed once `v02` passes).
- **NAS / UAT / YouTube:** `v01` untouched on NAS; nothing copied to `OWB UAT/`, nothing uploaded or scheduled, £0 spend.
- **Follow-up job queued:** Surgical £0 `v02` rebuild queued to `claudecode` (`--kind assembly --needs mini --for claudecode`, `film 029`, `stage edit`, `ref J4366`).
