# QA Listen + Watch Review — J4335: OWB 032 Titan Short 3 (`032_short_flying_28x_v05`)

- **Reviewed by:** `macbook-2` (MacBook worker, non-producer QA reviewer).
- **Date (UTC):** 2026-12-01.
- **Separation of duties:** `claudecode` built `J4325` (`v05`) and opened PR `#1545`; `macbook-2` independently re-ran all 7 unmodified machine gates and performed direct native `audio_input` and `moving_video_input` verification on the exact NAS master.
- **Submission reviewed:** PR `#1545` (`j4325-032-short3-flying-28x-v05-pr`, CI `Rules check` SUCCESS), NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/032_What-Would-Happen-If-You-Landed-On-Titan/10_Shorts/flying_28x/06_Final-Exports/032_short_flying_28x_v05.mp4` (`29,266,295` bytes, SHA-256 `571a43cd2b2864d9b03e1ee26c3b88296e37776c199e01c23746c08ce3507863`).
- **Verdict:** **KEEP / Short PASS** (clean on every gate and direct listen + watch, authorised by Claude acting Chief in `J4335`).
- **MacBook worker handoff boundary:** Per MacBook worker rules (`Never merge, approve or close a PR` and `On the NAS you add to a film's own folder and nothing else`), `macbook-2` leaves PR `#1545` and this review PR open for the elected Chief to merge, leaves `v03`–`v05` untouched on NAS, and queues the Mini Chief-merge + `J4257`-pattern UAT/R2 watch-staging follow-up jobs.
- **Constraints honored:** `£0` spend, `0` credits, zero YouTube/Studio/Buffer uploads or schedule writes, zero NAS deletions, zero files written outside the film folder on NAS.

---

## 1. Exact File & Stream Verification

- **Master MP4:** `571a43cd2b2864d9b03e1ee26c3b88296e37776c199e01c23746c08ce3507863` (`29,266,295` bytes) — **EXACT MATCH** to `J4335` brief and `J4325` / PR `#1545`.
- **Stream spec (`ffprobe`):** `h264`, `1080×1920`, `30/1` CFR (`771` frames, `25.700 s`), `aac` `48,000 Hz` stereo (`9.11 Mbps` overall).
- **Ancillary hashes verified:**
  - `frame0.jpg`: `8038ae5d6b29b8b45493d88ff8860e9f591613d51057ac965fabc571caee8996`
  - `cover.jpg`: `74f029610a414ae2798f0f11a3a41d812e07598245b206291a636d4377b0fe59`
  - `vo.wav`: `be1a0d48acba7a98cd1b1f2c046ce00ab27264791637c6d6c3ef97f60b483d18`
  - `bed.wav`: `97f4c46f96702f6f38a0d719e5e881d4f38dc27508ad7973cd847f5d585f0038`
  - `sfx.wav`: `618b1bff6d9c75a07e0d8354571374142860b0bc6001e7e6e0d467927dde135c`
- **Live parent long title check (`05_Analytics/owb/snapshots/2026-12-01.json`):** `T3cBBss1F60` Public (`2026-11-25T18:00:24Z`), exact live title `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)`.

---

## 2. Independent Re-Run of All 7 Unmodified Gates (All RC 0 PASS)

Re-run from scratch on the exact NAS MP4 and stems into local scratch (zero NAS writes):

1. **`gate_shorts_open.py check --air-date 2026-12-26`:** **RC 0 PASS** — `dur=25.7s`, `audio=-16.9dB`, `motion=12.51`, `f0diff=3.07`, `cut1=2.77s`, `vo_onset=0.09s`, `tail_gap=1.05s`, `dhash=0c97aec75daadc81`, `visor=0.0`; `2/26` at 1 fps / `3/52` at 2 fps soft no-edge warn at `3-4s` (inspected full-res on `3.50 s` and `open_sheet.jpg`: benign smooth golden Titan atmosphere above/below the sharp Cassini spacecraft in `S02_air`, full-bleed 9:16 with zero bars or blurred-copy padding); `25.70s` outside `16.0–19.0s` warn expected for a 22–27 s Keeper Short.
2. **`thumb_preview.py short` (frame 0):** **RC 0 PASS** — `saturation=134.8`, `near_black=1%`. `28× EASIER / TO FLY` crisp at 168 px.
3. **`thumb_preview.py short` (cover):** **RC 0 PASS** — `saturation=165.8`, `near_black=2%`. `28× EASIER / TO FLY?` crisp at 168 px.
4. **`sfx_kit.py level`:** **RC 0 PASS** — `VO -16.6 LUFS`, `SFX -38.6 LUFS`, `7 hits`.
5. **`music_gate.py`:** **RC 0 PASS** — `titan_score_bed_v01.mp3`, `585.4 s`, `about 70.6 BPM`, brief `Pace: 68-78 BPM`.
6. **`polish_gate.py`:** **RC 0 PASS** — `0 of 10 rows failed`, `1 to look at` (`S09_gauge_28x` `0.0419 < film p5 0.0455`, inspected full-res at `22.90 s` and accepted).
7. **`picture_qa.py`:** **RC 0 PASS** — `0 of 10 cuts fail`, `1 to look at` (`S09_gauge_28x`, inspected on `picture_qa_review.jpg` and accepted).

---

## 3. Direct Native `audio_input` & `moving_video_input` Review

Verified directly via `read_file` on the exact NAS MP4 (`571a43cd...`), a 4.0 s concatenated loop-seam check clip (`23.70–25.70 s` → `0.00–2.00 s`), 14 extracted full-res `1080×1920` frames (`0.00`, `2.75`, `3.50`, `6.30`, `7.50`, `10.00`, `13.80`, `15.00`, `16.50`, `18.00`, `19.60`, `22.90`, `25.20`, `25.66 s`), and freshly generated `open_sheet.jpg`, `frame0_preview.jpg`, `cover_preview.jpg`, and `picture_qa_review.jpg`:

- **Audio (`PASS`):** All 61 words of locked `032` VO sentences `s68–s71` sound clear and natural in Ben Orbit Narrator's voice (*"Put Titan's two strangest numbers together, air about four times denser than Earth's, and gravity only about one-seventh as strong, and flying becomes easy. Lift comes from the air, and weight comes from gravity. Four times the air and one-seventh of the weight. By our own rough sum, that makes it about twenty-eight times easier to stay up than on Earth."*). Crisp `0.09–0.11 s` attack, clean joins with natural breath spacing, zero stumbles or clipped endings, balanced mix (`AAC -14.0 LUFS / -2.2 dBTP`), continuous ~70.6 BPM Titan score bed with zero gaps, and smooth `1.05 s` tail into the `25.70 s → 0.00 s` loop seam.
- **J4315 FIX item — `S07_ratio` (`14.900–18.067 s`, `PASS`):** Confirmed on moving video and full-res `15.00`, `16.50`, and `18.00 s` frames. `NASA_Dragonfly_BannerFactSheet_2024.jpg` (unique in this Short, `0.41×` downscale, zero barred assets) frames the **whole Dragonfly rotorcraft in flight** — body, tail fins, and both spinning coaxial rotor pairs clearly visible in the upper half over warm golden-amber Titan dunes with a smooth `1.035×` push-in. Zero green-cast ground, zero sliced skids, zero straight horizontal seam (the 140 px soft blend reads naturally as atmospheric haze). The `4× AIR · 1/7 WEIGHT` teach pill (`15.00–17.95 s`, `y=1190..1248`) sits cleanly inside the 16:9 centre band, well below Dragonfly and cleanly above the burned captions.
- **Remaining shots, frame 0, captions & loop seam (`PASS`):**
  - `S01_open` / `frame0` (`0.00–2.767 s`) & `cover`: full-bleed Dragonfly on dunes, no Orbit, high-contrast `28× EASIER / TO FLY` (`TO FLY?` on cover) crisp at phone 168 px.
  - `S02_air` (`2.767–4.333 s`): clean full-bleed `SVS12709` Cassini flyby across Titan's hazy golden globe, zero mosaic borders or blue wedges.
  - `S03_gauge_air_gravity` (`4.333–8.267 s`): animated air and gravity comparison bars sit cleanly above burned captions at `6.30 s` and `7.50 s` with zero overlap.
  - `S04_rotor`–`S06_weight` (`8.267–14.900 s`) & `S08_sum` (`18.067–21.033 s`): clean full-bleed Dragonfly shots; exact live parent long title `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)` displays legibly at `9.0–14.0 s` without colliding with captions.
  - `S09_gauge_28x` (`21.033–24.700 s`): crisp animated `≈28×` rough-sum graphic well above captions; benign low-edge-density warn accepted.
  - `S10_loop` (`24.700–25.700 s`): clean visual return to frame 0 (`f0diff=3.07`) with exact parent title + yellow `Full film on the channel` end card, looping cleanly back into `0.00 s`.
  - Captions legible across all shots at phone 9:16 inside the 66% width cap; zero faces obscured; zero corner credits.

---

## 4. Channel Rule Scores (`studio/RULES.md`)

- **Teach on screen (Short):**
  - **DATA/FACT overlay (`4× AIR · 1/7 WEIGHT`):** **PASS** (4 words, matches spoken line).
  - **STYLE:** **PASS** (house render inside 16:9 centre band, clear of `0–2 s`, `9–14 s`, captions, and Dragonfly, no black slab).
  - **MOTION:** **PASS** (smooth animations, `2.95 s <= 4.0 s`, no back-to-back code graphics).
- **Polish pass (Short):**
  - **SFX:** **PASS** (`sfx_kit level` PASS, 7 restrained hits).
  - **GRAIN / FINISH:** **PASS** (clean grain, zero banding, zero corner credits, `polish_gate` PASS).
- **Structured evidence:** `jobs/reviews/J4335/AUDIO_VIDEO_REVIEW_2026-12-01.json`.
