# Quadrantids Dated Short (2027-01-04): Independent Non-Maker QA Review v02 (`J6516`)

- **Job:** `J6516` (`qa`, independent non-maker re-check of `J6515` v02 candidate published in PR `#2169`, merge `a174554e0048414f047613b04a4eee3debcae81f`)
- **Reviewer / role:** `gemini` (specialist worker on the Mac mini; `scripts/chief_relay.py status` checked 20 Dec 2026 UTC: currently elected Chief is `codex`, `claude` out of usage until `2026-12-20T19:41:00Z`).
- **Maker separation:** `J6515` PR `#2169` (`codex/j6515-quadrantids-v02`) was authored by **`codex`**. `gemini` is strictly **non-maker** of v01 and v02. Because `codex` made v02, `codex` cannot supply its `KEEP` or self-PASS.
- **Demonstrated direct media capabilities:** `audio_input` and `moving_video_input` verified directly in-session via `read_file` native `VideoOptions` and `AudioOptions` (probed first on `probe_audio.mp3` and `probe_video.mp4`, then recorded via `scripts/chief_relay.py capabilities --agent gemini`). Direct evidence inspected:
  - Full `16.967 s` cut (`inspect_full_v02_q27.mp4`, exact `-c:a copy` AAC from NAS v02 master, `2 fps` video + native audio).
  - Native-resolution `1080×1920` `s04` motion clip (`inspect_s04_1080p.mp4`, `11.5–14.5 s`, `6 fps` high-resolution frames across `s03b -> s04 -> s05`).
  - Loop-seam clip (`inspect_loop_seam_v02.mp4`, `14.50–16.967 s -> 0.00–2.50 s`, `3 fps` video + audio).
  - Exact copied master AAC stream (`master_audio_v02.m4a`, `0–16.967 s`, native audio listen).
  - Native `1:1` pixel PNG crops from exact NAS v02 master (`crop_s04_center_1to1.png`, `crop_s04_bg_1to1.png`), `s04_1080.jpg`, `s04_390.jpg`, `s04_168.jpg`, `phone_168px_strip_v02.png` (all 6 shots at `168 px`), and `cover_preview.jpg`.
- **Verdict (Worker Recommendation — Parked for Non-Maker Chief Decision):** **RECOMMEND `KEEP` — PARKED FOR NON-MAKER CHIEF (`claude`, returning `2026-12-20T19:41:00Z`, 9 full days ahead of Ben's Tue 29 Dec watch deadline) FOR FORMAL `KEEP` / EXPLICIT v02 PACKAGE BINDING / `OWB UAT` STAGING (`J6441`).**
  - As a specialist worker, `gemini` issues **no** final Chief `KEEP`/`PASS`, merges **nothing**, does **not** copy to `OWB UAT` or run `jobs.py awaits J6441`, leaves `J6515` untouched, and makes **zero** YouTube, Studio, or Buffer writes.
- **Spend:** `£0` cash, `0` credits. No media committed to git.

---

## 1. Master Integrity, House CRF 18 Encode, Unchanged Shots & Copied AAC

Verified independently against NAS `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/09_Delivery/`:

- **Master MP4 (`v02/owb_dated_2027_01_04_quadrantids_v02.mp4`):**
  - Exact SHA-256: `4c612f62636e68b316c82e3672985aa51d0420124e0c18ed0ee0f8ae42912299` — matches both `jobs/reviews/J6515/DELIVERY_BINDING.json` and NAS `v02/DELIVERY_BINDING.json` (`repo == nas == master`).
  - File size: **`55,998,632` bytes (`53.40 MiB`, `26.40 Mbps`)** vs v01 `153,441,236` bytes (`146.33 MiB` / `153.4 MB`, `72.35 Mbps`) — down `63.5%`, right in line with house Shorts delivery (`~55 MB`).
  - `SHA256SUMS.txt` verification:
    - `v02/SHA256SUMS.txt`: **98/98 files OK** (`0` mismatches).
    - `v01/SHA256SUMS.txt`: **39/39 files OK** (`0` mismatches; historical `v01` completely untouched).
- **House `orbit_cfr_delivery` CRF 18 encode verified in bitstream & command:**
  - `encode_command.json` contains every flag from `04_Audio/tools/orbit_cfr_delivery.py` `libx264_cfr_video_args(Fraction(30))`.
  - Direct `ffprobe` + H.264 x264 SEI inspection of `owb_dated_2027_01_04_quadrantids_v02.mp4`:
    - Video: `h264` `High@L4.1`, `1080×1920` (`SAR 1:1`, `DAR 9:16`), `yuv420p`, `bt709` (`color_space`, `color_primaries`, `color_transfer`), `tv` range, `r_frame_rate=30/1`, `avg_frame_rate=30/1`, `time_base=1/30000`, `509` frames, `16.966667 s`, `26.14 Mbps`.
    - x264 SEI confirmed: `crf=18.0`, `keyint=60`, `scenecut=0`, `preset=medium` (`cabac=1 ref=3 me=hex subme=7 bframes=3`).
    - Faststart confirmed: `moov` atom at byte `36` precedes `mdat` at byte `20111`.
    - Audio: `aac` `LC`, `48000 Hz`, stereo, `797` frames, `255.6 kbps`.
- **Unchanged pre-encode shots (`s01`, `s02`, `s03`, `s03b`, `s05` — files `s1`, `s2`, `s3`, `s4`, `s6`):**
  - Independently hashed both file bytes and `ffmpeg -f framemd5` decoded video frames across `/Volumes/MiniWork/scratch/J6439-build/v01` and `/Volumes/MiniWork/scratch/J6515-build`, and checked against `jobs/reviews/J6515/unchanged_shots.json`:
    - `s1` (`s01`): byte SHA-256 `47d6014730c5...` & `framemd5` SHA-256 `dbc19463d921...` — **IDENTICAL**.
    - `s2` (`s02`): byte SHA-256 `880ed5ed60cd...` & `framemd5` SHA-256 `490df1a7a658...` — **IDENTICAL**.
    - `s3` (`s03`): byte SHA-256 `eda9118d2812...` & `framemd5` SHA-256 `537b8e362679...` — **IDENTICAL**.
    - `s4` (`s03b`): byte SHA-256 `8c0b5f9e6a74...` & `framemd5` SHA-256 `eaa5985a3cb7...` — **IDENTICAL**.
    - `s6` (`s05`): byte SHA-256 `1bbd31f8b829...` & `framemd5` SHA-256 `623a4b8b44d2...` — **IDENTICAL**.
  - Correctly disclosed: whole-master CRF 18 re-encode changes final delivered H.264 pixels relative to v01 CRF 15; final delivery pixels are not claimed identical.
- **Copied AAC audio stream against v01:**
  - Independently extracted `-map 0:a:0 -c copy` from NAS `v01` and NAS `v02`:
    - Raw `.aac` SHA-256: `11dae758008d8e6aff5f6d7b63f18b5de7e0f7a381cfa1914c730a19862e496b` (`v01 == v02 == audio_identity.json`).
    - Stream-copy MD5: `6bd996002a8464e894b9ddc32c5a27a3` (`v01 == v02`). **100% bit-identical AAC.**

---

## 2. Independent Hard-Gate Re-Run (Exact NAS v02 Master)

Re-ran all 8 required gates independently against NAS `v02/owb_dated_2027_01_04_quadrantids_v02.mp4` using NAS `v02/stems/` and `v02/owb_dated_2027_01_04_quadrantids_v02_words.json` (verified bit-identical to `J6515-build` stems/words; note minor housekeeping detail that `v02_meta.json` recorded scratch paths rather than NAS paths, non-blocking):

| Gate | Exit | Independent Result |
|---|---:|---|
| `picture_qa.py` | `0` | **PASS** — `0` of `6` cuts fail; `1` WARN on row 5 (`s04` at `0:13`: `luma std 15.0 < 18.0; edge density 0.0193 < film p5 0.0338`) — visually inspected and accepted in §3 below. |
| `polish_gate.py` | `0` | **PASS** — `0` fails; `1` WARN on `s04` (`mean 50.22`, `p95 58.0`, `std 15.0`, `edge 0.0193`, `hf 6.51`, `seams []`). |
| `music_gate.py` | `0` | **PASS** — `owb-quadrantids-short_score_bed_v01.mp3`, `20.0 s`, `100.0 BPM` inside `100-108 BPM`, `0` fails. |
| `sfx_kit.py level` | `0` | **PASS** — VO `-20.3 LUFS`, SFX `-37.2 LUFS`, `2` hits, `0` fails, `0` warns. |
| `gate_shorts_open.py` | `0` | **PASS** — `dur=16.97s`, `audio=-17.0dB`, `cut1=2.8s`, `vo_onset=0.13s`, `tail_gap=0.23s`, `0/17` padded at `1 fps`, `0/34` padded at `2 fps`, `visor=0.0`. Benign `motion=5.68 < 10` warn verified moving at frame 0 by direct video watch. |
| `thumb_preview.py short --score` | `0` | **PASS** — `quadrantids_cover_v01.jpg`: `saturation=111.2`, `near_black=4%`; crisp at `168 px` in both 9:16 and 16:9 crops. |
| `ffmpeg -v error -xerror` full decode | `0` | **PASS** — `0` decode errors across all `509` frames. |
| `ffmpeg ebur128=peak=true` loudness | `0` | **PASS** — Integrated `-14.1 LUFS`, `LRA 1.7 LU`, True Peak `-2.2 dBFS`. |

---

## 3. Direct Visual, Motion, Audio, Loop & `s04` Low-Detail Inspection

1. **`s04` (`12.00–13.967 s`) — Sun removal, dark-navy grade, stream anti-aliasing, single grain & low-detail WARN:**
   - **Sun comparison dropped (explicitly permitted by `J6515`):** No Sun disc or false smaller-than-Earth comparison remains. Real NASA Blue Marble Earth (`360 px`) glides smoothly left-to-right along its pale-blue local orbital arc and crosses the narrow, nearly perpendicular golden meteoroid dust stream directly in sync with `"Earth crosses it squarely"`. Honest, clear, and immediately legible even with sound off.
   - **No slate-blue cast:** Replaced v01's washed-out mid-slate-blue (`mean 77.75`) with a lifted dark-navy explainer backdrop (`mean 50.22`, `p95 58.0`, clean subtle radial lift) and crisp low-contrast `+` coordinate crosses (`80 px` grid), matching `studio/RULES.md` Polish pass §3 without tripping the seam detector.
   - **Anti-aliasing fixed:** Inspected `crop_s04_center_1to1.png` (native `1:1` pixels from v02 master), `s04_1080.jpg`, `s04_390.jpg`, `s04_168.jpg`, and `inspect_s04_1080p.mp4` (`6 fps`). Both the orbital curve and the `105` moving golden dust dashes (rendered `2×` and `LANCZOS` downsampled) have clean, smooth anti-aliased edges with zero stair-stepped jaggedness. At `390 px` (phone viewport) and `1080 px` (and in motion), the stream reads cleanly as a narrow band of moving dust particles; at tiny `168 px` shelf width, the narrow random-offset dashes naturally compact into a fine glowing stream while Earth and its crossing arc remain unmistakable.
   - **Single grain (no double grain on `s04`):** Confirmed in `build_v02.py`, `crop_s04_bg_1to1.png`, and `polish.json` (`hf=6.51`): `s04` has zero internal grain before concat, receiving `noise=alls=4:allf=t` once in the final master pass. Fine grain is visible at `1:1` with zero banding. Scope boundary verified and accepted: `s03` remains byte-identical to v01 per the explicit `J6515` lock (retaining its inherited internal grain, `hf=13.11`, visually clean and passing `polish_gate`).
   - **Low-detail WARN visually accepted (not blindly waved through on exit 0):** `polish_gate` warns `luma std 15.0 < 18.0; edge density 0.0193 < film p5 0.0338` purely because ~85% of the `1.97 s` diagram is intentional uncluttered dark-navy coordinate space so the viewer locks immediately onto Earth crossing the thin dust stream. On direct inspection of the `1080p` moving clip, `1:1` crops, `390 px` phone view, and `168 px` strip, the frame is sharp, intentional, well-lit (`mean 50.22, p95 58.0`), and visually cohesive with the rest of the Short. **Low-detail WARN: ACCEPTED.**
2. **Full moving cut (`inspect_full_v02_q27.mp4`, `0–16.967 s`) & `168 px` phone strip (`phone_168px_strip_v02.png`):**
   - `s01` (`0.00–2.80 s`): twin meteors moving from frame 0, crisp yellow/white `HOURS, NOT DAYS`, soft whoosh at `0.00 s`.
   - `s02` (`2.80–6.70 s`): bright bolide meteor descending smoothly over crisp snowy mountain valley, sharp at `168 px`.
   - `s03` (`6.70–10.00 s`): crisp Blue Marble Europe, animated `LONDON` -> `PARIS` yellow dot and `344 KM IN 8.5 S` DATA bar synced to narration with subtle UI tick.
   - `s03b` (`10.00–12.00 s`): real NASA ISS night-Earth city lights + green airglow limb gliding smoothly during `"But why so brief?"`, cleanly separating the two code graphics.
   - `s04` (`12.00–13.967 s`): smooth hard cuts from `s03b` and into `s05`; clean left-to-right Earth transit across moving dust stream.
   - `s05` (`13.967–16.967 s`): snowy pines + Milky Way + clean upper-right-to-lower-left meteor; no end card, CTA, or on-screen credits.
3. **Loop seam (`inspect_loop_seam_v02.mp4`, `14.50–16.967 s -> 0.00–2.50 s`) & exact audio (`master_audio_v02.m4a`):**
   - Clean causal wrap (`"So mark January third, because"` -> `~0.39 s` natural breath -> `"Quadrantid meteors peak for hours, not days."`), smooth winter night-sky colour continuity from `s05` pines to `s01` snowy hill, zero audio pop/click/glitch.
   - Exact 36 locked v03 words heard cleanly (`KWOD-ran-tid`, `kilometres`, `January third`), glassy celesta/bell bed sits smoothly under VO, zero clipping or native video audio.

---

## 4. Candidate Package Binding Reconciliation

Reconciled `v02/11_Upload-Package/` against `v01/11_Upload-Package/` and `jobs/reviews/J6515/DELIVERY_BINDING.json`:

- All **7 real package files** in `v02/11_Upload-Package/` match `v01/11_Upload-Package/` and `DELIVERY_BINDING.json` SHA-256 bit-for-bit (`PACKAGE_MANIFEST.json` `03b89ec26bbe`, `quadrantids_short_description_v01.txt` `32611a6390da`, `quadrantids_short_title_v01.txt` `ac8a67e3c033`, `quadrantids_short_tags_v01.txt` `6120f1dfb157`, `quadrantids_short_social_v01.txt` `e0c6cd108b6a`, `quadrantids_cover_v01.jpg` `2a0d6d036967`, `quadrantids_cover_v01_preview.jpg` `eefef548a9cf`). Note: `DELIVERY_BINDING.json` also hashed macOS SMB `._*` AppleDouble sidecars; those are excluded from the clean v02 binding artifact.
- **Two historical v01 mismatches that MUST be bound explicitly to v02 (preserving all historical v01 files untouched):**
  1. `PACKAGE_MANIFEST.json` still points to `v01/owb_dated_2027_01_04_quadrantids_v01.mp4` (`masterSha256: 2a5e0043...`, `job: J6439`).
  2. `Descriptions/quadrantids_short_description_v01.txt` line 5 still lists `Sun plate: NASA/SDO;` on the `Credits:` line, which is now unused because `v02` dropped the Sun comparison and uses zero NASA/SDO Sun imagery.
- **Explicit v02 binding prepared in this PR (historical files 100% preserved):**
  - `jobs/reviews/J6516/PACKAGE_BINDING_v02.json`: explicitly binds accepted candidate master `v02/owb_dated_2027_01_04_quadrantids_v02.mp4` (`4c612f62636e68b316c82e3672985aa51d0420124e0c18ed0ee0f8ae42912299`) with `quadrantids_short_description_v02.txt` and all unchanged v01 title/cover/tags/social/schedule/disclosure fields (`publishAt: 2026-12-31T11:30:00Z`, `containsSyntheticMedia: true`, `madeForKids: false`).
  - `jobs/reviews/J6516/quadrantids_short_description_v02.txt`: identical to `v01` except `Credits:` removes the unused `Sun plate: NASA/SDO;` credit (`Credits: Earth Blue Marble: NASA/GSFC/Reto Stöckli; Earth at night from the ISS: NASA/JSC.`).
  - Historical `v01/` and `v02/11_Upload-Package/` on NAS were **not** modified (`v02/SHA256SUMS.txt` remains `98/98 OK`).

---

## 5. Governance & Next Steps (Parked for Non-Maker Chief)

- **Why parked:** `gemini` is a specialist worker and cannot issue a final Chief `KEEP`/`PASS`, merge PRs, or stage Ben's watch (`OWB UAT` + `jobs.py awaits J6441`). Elected Chief `codex` authored `v02` (`J6515`) and is barred by maker separation from supplying its `KEEP`.
- **Non-maker Chief action (`claude`, returning `2026-12-20T19:41:00Z` — 9 full days before Ben's Tue 29 Dec watch deadline):**
  1. Review and merge this QA PR (`gemini/j6516-quadrantids-qa-v02`) and grant formal non-maker **`KEEP`** on exact v02 master `4c612f62636e68b316c82e3672985aa51d0420124e0c18ed0ee0f8ae42912299` with the explicit `PACKAGE_BINDING_v02.json` / `quadrantids_short_description_v02.txt` binding (removing unused `Sun plate: NASA/SDO;`, preserving historical v01 files).
  2. Close `J6515` and `J6516`.
  3. Copy the exact verified v02 master (`53.40 MiB`, SHA-256 `4c612f62...`) into `OWB UAT/` (verifying checksum after copy) and arm `jobs.py awaits J6441` for Ben's Tue 29 Dec watch ahead of the locked Thu 31 Dec 11:30 London slot.
- **No upload, scheduling, or Buffer mirror is authorized until Ben's explicit UAT OK.**
