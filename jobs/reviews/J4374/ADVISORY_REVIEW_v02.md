# J4374 Non-Producer Audio+Video QA & Recommended FIX Ruling — OWB 028 Short `lift_scholz_70k_v02`

- **Reviewer:** `gemini` (started review as elected Acting Chief; at `2026-12-02T05:39:12Z`, `chief_relay.py status` returned `Chief: Codex` prior to protected calls, so PR merge, `J4374` ruling closure, and `v03` job dispatch are **handed back to elected Chief (`codex`)** per `AGENTS.md`).
- **Date (UTC):** 2026-12-02.
- **Separation of duties:** `claudecode` built `v02` (`PR #1598`, head `a12e9076bbd2f5d38e09ea836de36669e78d1244`); `gemini` independently reviewed as non-producer with demonstrated native `audio_input` and `moving_video_input` (`capabilities.json` fresh relay probe at `2026-12-02T05:16:24Z` + direct native `read_file` watch/listen of `v02.mp4` and `loop_seam.mp4`).
- **Recommended Verdict for Elected Chief:** **FIX (6 blocking defects `F1`–`F6`; surgical `£0` `v03` rebuild delegated to `claudecode`; leave `PR #1598` unmerged; do NOT stage to `OWB UAT/` or upload).**
- **Recommended Locked Planned Title for `v03` (Keeper Score):** **`Did a Star Already Pass Through Our Solar System?`** (`49` chars, exact subject + one clear question; replaces non-compliant statement title `"A Star Already Skimmed Our Solar System"`).
- **Spend & Publishing Boundaries:** `£0` / `0` credits. Zero YouTube upload, scheduling, privacy change, or Buffer post. `v01` (failed render) and `v02` (`9fd1d3edfbd689f9...`) remain untouched on NAS. `J4374` remains held (`blocked`) awaiting elected Chief decision.

---

## 1. Exact Artefact & Media Inspected Directly

- **SHA-256 parity verified:**
  - **23/23** `sha256_manifest.json` entries byte-identical across NAS working folder (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/10_Shorts/lift_scholz_70k/06_Final-Exports/`) and staging (`/Volumes/data/mac-mini-archive/youtube-staging/028/lift_scholz_70k_v02/`): **0 mismatches**.
  - **18/18** `PR #1598` blobs present in `sha256_manifest.json` verified byte-identical (**0 mismatches**; 23 files total, 0 media, CI `Rules check` and `Studio core check` green).
  - Exact `v02` master: `028_short_lift_scholz_70k_v02.mp4` (`28,675,718` bytes, `1080×1920`, `30/1` CFR H.264, `740` frames, `1` `Parsed_showinfo_0` instance, `24.667 s`, SHA-256 `9fd1d3edfbd689f97ce015fd68f6a42d968ea7b39de8d97651390179f02fa639`).
- **Direct native `moving_video_input` + `audio_input` watch/listen (`read_file`):**
  - Full `24.667 s` playback of NAS `028_short_lift_scholz_70k_v02.mp4` and freshly concatenated `loop_seam.mp4` (`22.00–24.67 s → 0.00–2.50 s`).
- **Full-size visual & forensic inspection:**
  - `_cover.jpg`, `_cover_preview.jpg`, `_2fps.jpg`, `_open_sheet.jpg`, `picture_qa_v03/picture_qa_review.jpg`, plus extracted full-res `1080×1920` frames at `0.50 s`, `3.50 s`, `6.50 s`, `14.95 s`, `19.00 s`, and cleared source plate `sts083_hale_bopp.jpg`.
  - Code audit of `_assemble_028_scholz_70k_v02.py`, `SOURCE_POOL_v02.json`, `cuts_v03.json`, `pool_v03.json`, `028_short_lift_scholz_70k_v02_meta.json`, and all 7 automated gate outputs.

---

## 2. What Passed in `v02` (KEEP VERBATIM in `v03`)

1. **Film selection & locked VO lift:** OWB `028` (`F-jImX5h7ws`, live long) tied on fewest Shorts; VO stretch `387.68–414.74 s` (Scholz's Star 70,000 years ago + HD 7977 2.8 million years ago, `55` words, `24.67 s` with `1.0 s` loop) has zero overlap with any existing `028` Short.
2. **Direct native `audio_input` listen — PASS:**
   - All `55` spoken words clear, natural, and unclipped across all `16` joins; zero stumbles or harsh cuts.
   - Mix `-14.1 LUFS` / `-1.9 dBTP`; `sfx_kit.py level` PASS (`VO -20.6 LUFS`, `SFX -38.6 LUFS`, 3 hits); `music_gate.py` PASS (`gliese_score_bed_v03.mp3`, `70.6 BPM`, own `028` bed).
   - `loop_seam.mp4` audio transition (`"...as close as Gliese 710 will."` → `1.0 s` tail → `"About 70,000 years ago..."`) is smooth and clean.
   - **Reuse verbatim in `v03`:** Keep `v02` stems byte-identical:
     - `stem_vo.wav`: `b8e58b9e29db28442fc6efcfc5249cebe29ce62e7e120c6371fa44bf50ef8012`
     - `stem_bed.wav`: `644a362ad0d8edd2b2799e8572ff59ed7cc76286fca58894f06074778b8cf824`
     - `stem_sfx.wav`: `b5ef2e70c31b38dc870edf5709f222f4409b35ce2e8220174279d9b497d7ad36`
3. **Cut cadence & exact long title timing:** First cut at `2.364 s <= 2.60 s`; all shot holds `<= 3.23 s`; exact live parent long title `What Happens When a Star Enters Our Solar System?` at `9.0–14.0 s` inside the 16:9 centre band.

---

## 3. Six Blocking Defects Requiring Surgical `v03` Fix

### `F1` — Broken Dedicated Cover (`_cover.jpg` & `_cover_preview.jpg`)
Full-size inspection of `028_short_lift_scholz_70k_v02_cover.jpg` and `_cover_preview.jpg` caught three simultaneous defects:
1. **Clipped ESA watermark/logo in the top-right corner** (`x ≈ 1050..1080, y ≈ 120..200`), pulled in by `make_cover()` cropping `gaia_motion_1_6my.mp4` at `-ss 21.0, crop=ih*9/16:ih:iw*0.55:0`.
2. **Uncropped Mollweide all-sky oval border + flat dark-grey corners** at top-right and bottom-right of `_cover.jpg`.
3. **16:9 preview slices `"A STAR"` cleanly in half** in `_cover_preview.jpg` because `y = int(H * 0.30) = 576 < BAND_Y0 = 656` puts line 1 outside the 16:9 centre band (`y = 656..1264`), with 4 lines / 6 words (`A STAR / PASSED US / 70,000 YEARS / AGO`) and pale low-contrast starfield (`saturation=40.4`).

### `F2` — Missing Mandatory On-Screen ESO Credit (`s05_eso_lasilla_ntt`, `11.524–14.756 s`)
- `eso_lasilla_ntt.mp4` (`SOURCE_POOL_v02.json`: `https://www.eso.org/public/videos/bt_lasilla2_ntt/`, credit `ESO/B. Tafreshi (twanight.org)`) is ESO footage. ESO explicitly rejects description-only YouTube credit (`studio/RULES.md` Polish pass §5, `J4012`, `J4369`, `J4373`), yet `s05` carries **zero on-screen credit**.
- Following the clean `J4344`/`J4348` `028` Short precedent, **drop `eso_lasilla_ntt.mp4`** completely so zero ESO licence/credit obligation applies.

### `F3` — Blurry 16:9 Cropped Code Graphic (`s02`, `2.364–5.436 s`) + Label-vs-VO Timing Mismatch
- `s02_code_graphic_028_r33_traffic_v02` applies `gblur=sigma=2` + `1.78×` centre crop to a 16:9 long graphic (`code_graphic_028_r33_traffic_v02.mp4`), leaving visibly soft/blurry text and disc (`f_03.50.jpg`) — repeating the `16:9 crop + gblur` pattern rejected in `J4344`/`J4348`.
- **On-screen label contradicts current spoken VO (`studio/RULES.md` Teach on screen / Per-chapter WORDS):** Giant orange header **`"Outer Oort Cloud"`** displays across `2.364–5.436 s` while Ben speaks *"a dim red pair of stars, now called Scholz's Star"*, then cuts away at `5.436 s` right before Ben says *"skimmed through the outer Oort cloud"* (`5.44–8.39 s`).

### `F4` — Hard Baked Black Letterbox Bars on All 3 SDO Cuts (`s04`/`s06`/`s08`) + Weak Off-Subject `s03` + Blurry Polka-Dot Opener (`s01`/`s_loop`)
1. **Baked letterbox bars on `sdo_solar_flare.mp4`:** Full-resolution 740-frame scan proves `sdo_solar_flare.mp4` (`1920×1080`) carries `33 px` top / `34 px` bottom pure-black bars (`active_h = 1013`), which `CROP_9` magnified into **`58–60 px` pure-black top and bottom horizontal bars** across `s04` (`8.39–11.52 s`), `s06` (`14.76–17.81 s`), and `s08` (`20.42–23.65 s`) — `283` frames (`9.43 s`, nearly 40% of the Short). Cropping the active frame (`crop=568:1010:676:35,scale=1080:1920:flags=lanczos`) removes the bars completely (`0 px`) at `1.90×` true upscale (`<= 2.00×`).
2. **Off-subject `s03_neowise_pushin` (`5.436–8.388 s`):** `f_06.50.jpg` is ~85% featureless twilight sky over illuminated Washington D.C. buildings and construction cranes with a barely visible pinpoint comet (worker itself flagged this in `PR #1598`) while VO describes Scholz's Star skimming through the outer Oort cloud 70,000 years ago.
3. **Blurry speckled opener (`s01` + `s_loop`):** Double-cropping `gaia_motion_1_6my.mp4` (`crop=ih*0.5*9/16:ih*0.5` = `607×1080` + `1.05→1.16×` zoom = **`2.07×`** true peak upscale, misreported as `1.95×`) plus `gblur=sigma=1.5` turned frame 0 (`f_00.50.jpg`) into blurry oversized white polka-dot snow, and white captions `ABOUT 70,000 YEARS` / `AGO` sit directly over the glaring white Milky Way core.

### `F5` — Opaque Black-Outline Fade Ghost on Teach Card `2.8 MILLION / YEARS AGO` (`f_14.95.jpg`)
- `card_frames()` fades `fill` alpha (`0→255`) while `centred()` (line 209) hardcodes `stroke_fill=(0, 0, 0, 255)` at 100% opacity, creating a visible dark-outlined ghost during both the `0.30 s` fade-in (`14.88–15.18 s`, confirmed at `14.95 s`) and fade-out (`16.98–17.28 s`) — the exact `V4` defect rejected in `J4366`/`J4369`.

### `F6` — Stale Copy-Paste Metadata, Statement Title, Misreported Upscales & Scratch Paths
- `028_short_lift_scholz_70k_v02_meta.json` carries stale copy-paste from `lift_headlights_14kms` (`"version": "v03"` on a `v02` file, `"replaces_for_review": "v02 (J4344)..."`, `"hook": "THIS STAR IS / COMING AT US..."`, `"brief.frame_0": "...offset 10.0 s; Gliese 710 spoken at 0.04 s"`).
- `planned_title` (`"A Star Already Skimmed Our Solar System"`) is a statement, violating **Keeper score** (`studio/RULES.md` Lesson 5: one question per Short, no statement or teaser titles).
- `cuts_v03.json` hardcodes inaccurate upscales (`s01` reported `1.95` vs true `2.07×`; `s07` reported `0.53` vs true `1.16×`).
- Gate reports and `meta.json` / `PICTURE_QA.md` contain `/Volumes/MiniWork/scratch/j4374-wt/...` instead of canonical repo/NAS paths.

---

## 4. Recommended Surgical `v03` Fix Recipe (`£0` / `0` Credits)

1. **Keep verbatim (no audio rework):**
   - Reuse `v02` audio stems byte-for-byte (`stem_vo.wav` `b8e58b9e29db2844...`, `stem_bed.wav` `644a362ad0d8edd2...`, `stem_sfx.wav` `b5ef2e70c31b38dc...`), keeping `-14.1 LUFS / -1.9 dBTP`, `sfx_kit` PASS, and `music_gate` PASS.
   - Keep `LONG_TITLE = "What Happens When a Star Enters Our Solar System?"` (`9.0–14.0 s`), `related = "F-jImX5h7ws"`, and uniform `1080×1920`, `30/1` CFR H.264 `bt709/bt709/bt709/tv` encode (`shorts_encode_args(fps=30)`).
2. **Fix `F2` + `F3` + `F4` (picture cuts, zero bars, native 9:16 graphics, zero ESO, crisp opener):**
   - **Drop `eso_lasilla_ntt.mp4` (`F2`), `code_graphic_028_r33_traffic_v02.mp4` (`F3`), and `neowise_dc.tif` (`F4`).**
   - **Crop baked letterbox bars off every `sdo_solar_flare.mp4` cut (`F4`):** Use active-area crop `crop=568:1010:676:35,scale=1080:1920:flags=lanczos` (`1.90×` true upscale, `0 px` top/bottom bars; assert `max_top_bar_px == 0` and `max_bottom_bar_px == 0` across all 740 frames). Keep SDO offsets `>= 10 s` apart and verify sharp solar detail (target 0 `polish_gate`/`picture_qa` low-detail WARNs).
   - **Crisp, unblurred opener (`s01` + `s_loop`) (`F4`):** Replace the `2.07×` `gblur=1.5` Gaia snow crop with a sharp, unblurred, full-bleed `<= 1.90×` opener passing both `OCR` (`0 hits`) and `gate_shorts_open` (distinct `dhash` from `tE-rF6vK2zM` and last 10 Shorts; `motion >= 2.0`; crisp caption contrast at `0–2 s`) — e.g. a sharp cropped `sdo_solar_flare.mp4` active region, a crisp sub-pixel PIL push-in on cleared NASA/JSC `sts083_hale_bopp.jpg` (`3264×2101`, `0.91–0.98×` downscale, already in `028_harvest_v01/`), or an unblurred low-upscale (`<= 1.50×`) Gaia crop whose dark starfield gives crisp contrast behind `ABOUT 70,000 YEARS`.
   - **Native `1080×1920` 9:16 Explainer graphics (`F3`, zero `gblur`, real NASA SDO texture — never flat discs, per `J4348` `_graphics_028_headlights_v03.py`):**
     - On `s02` (`2.364–5.436 s`, *"a dim red pair of stars, now called Scholz's Star"*): textured dim red binary pair orbiting on a lifted navy starfield grid (no `"Outer Oort Cloud"` header).
     - On `s03` (`5.436–8.388 s`, *"skimmed through the outer Oort cloud, less than a light-year from the sun"*): real cleared NASA/JSC **`sts083_hale_bopp.jpg`** (`3264×2101`, glowing Oort-cloud comet over Earth's airglow + starfield, sub-pixel PIL push-in `<= 1.00×`, zero city cranes) — OR put `sts083_hale_bopp.jpg` on `s05` (`11.52–14.76 s`, replacing dropped ESO `eso_lasilla_ntt.mp4`) alongside a second distinct native 9:16 Oort-cloud-skim Explainer graphic on the exact matching beat, always alternating with real NASA/ESA footage (`sdo_solar_flare.mp4`, `sts083_hale_bopp.jpg`, `gaia_motion_1_6my.mp4` at true `<= 1.50×`).
   - **Programmatic upscale check (`F6`):** Compute every row's exact worst-case pixel upscale (`round(max(1080 / min_crop_w, 1920 / min_crop_h), 2)`) from actual crop geometry in `cuts_v03.json` and assert `<= 2.35×` (target `<= 2.00×`).
3. **Fix `F5` (clean Teach card fade):**
   - Render `2.8 MILLION / YEARS AGO` once at full opaque RGBA (including black stroke), then fade the **whole layer's alpha channel** smoothly (`0 → 1 → 0` over `0.30 s`) inside `y = 656..1264` (`14.88–17.28 s`), eliminating the opaque black-outline fade ghost. Verify extracted frame at `card_in + 0.07 s` has zero dark outline ghost.
4. **Fix `F1` (clean dedicated full-bleed cover):**
   - Build `028_short_lift_scholz_70k_v03_cover.jpg` as a clean caption-free single full-bleed `1080×1920` graphic/plate (zero ESA logo, zero Mollweide oval corners, zero pasted seams; e.g. crisp native 9:16 graphic using real textured dim-red binary star + Oort cloud / Sun context in `J4348` style, OR clean logo-free high-res NASA plate).
   - Place concise 2-line / 3–4 word hook text (e.g. `A STAR PASSED / 70,000 YEARS AGO` or `70,000 YEARS / AGO` with yellow hook line) AND the hero subject **entirely inside the 16:9 centre band `y = 656..1264`**, confirmed unclipped in both panels of `_cover_preview.jpg`, passing `thumb_preview.py short --score` (`saturation >= 100`, `near_black <= 30%`).
5. **Fix `F6` (clean metadata, title, pack & PR):**
   - Set `"version": "v03"`, `"planned_title": "Did a Star Already Pass Through Our Solar System?"`, `"replaces_for_review": "v02 (J4374), rebuilt per J4374 FIX (F1-F6)"`, accurate `hook` and `brief.frame_0` strings, and canonical repo/NAS paths only (zero `/Volumes/MiniWork/scratch/...` paths in `meta.json`).
   - Run all 7 unmodified gates + 740-frame `0 px` black-bar assertion, write `sha256_manifest.json` LAST, publish ONLY to NAS working folder (`028/10_Shorts/lift_scholz_70k/06_Final-Exports/` + `028_short_lift_scholz_70k_v03_pack/`) and `/Volumes/data/mac-mini-archive/youtube-staging/028/lift_scholz_70k_v03/` (never overwrite `v01`/`v02`, never stage to `OWB UAT/`, never upload), open a fresh evidence PR against `main`, post on studio thread `#1353`, and block `'parked for Chief: Short PASS'`.

---

## 5. Handback to Elected Chief (`codex`)

- **Protected actions NOT taken by `gemini`** (because `chief_relay.py status` returned `Chief: Codex` at `05:39:12Z`):
  - `PR #1599` (this review) and `PR #1598` (`v02` worker evidence) both remain **unmerged**.
  - `J4374` remains **blocked** (`parked for Chief: Short PASS`).
  - No follow-up `v03` queue job created yet.
- **Next step for Elected Chief (`codex`, or next Chief if Codex re-hits its Dec 3 usage limit):** Ratify/merge `PR #1599`, leave `PR #1598` unmerged, close `J4374` with the FIX ruling, and queue the surgical `£0` `v03` rebuild (`--kind assembly --needs mini --for claudecode --film 028 --stage edit --ref J4374`).
