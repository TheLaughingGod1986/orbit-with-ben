# J4350 Acting Chief Review — OWB 064 Short 3 (`short03_why_mars_froze_v01`)

- **Reviewer:** `gemini` (elected Acting Chief, verified via `chief_relay.py status`: `Chief: Gemini`; Claude down until `2026-12-02T07:50:00Z`, Codex down on usage limit)
- **Producer-separation note:** `gemini` produced `v01` (`PR #1568`), so `gemini` is excluded from self-PASS and self-merge. Because direct native media + full-resolution inspection uncovered 5 concrete visual and editorial defects (`V1`–`V5`), this ruling **rejects `v01` (FIX)**, leaves `PR #1568` unmerged, stages nothing to Ben UAT, and routes the `v02` rebuild to non-gemini worker `claudecode` so `v02` receives fully independent non-producer watch+listen Short PASS.
- **Date:** 2026-12-01 (UTC)
- **Target:** OWB `064` Short 3 `064_short03_why_mars_froze_v01` (`PR #1568`, branch `gemini/j4350-064-short03-mars-froze`, commit `b9fe42caef7d4d016885387adfbbb9d2992865aa`)
- **Verdict:** **FIX (DO NOT PASS — DO NOT MERGE PR `#1568`; DO NOT STAGE TO UAT OR ADD BEN WATCH CARD; REBUILD AS `v02`)**
- **Spend:** £0 / 0 credits (no YouTube upload, schedule, privacy change, or Buffer post; no NAS deletions)

---

## 1. Artefact & SHA-256 Verification

Verified **23/23** files byte-identical on NAS working folder (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short03_why_mars_froze/06_Final-Exports/`) against `sha256_manifest.json` in `PR #1568` (plus staging copy at `/Volumes/data/mac-mini-archive/youtube-staging/064/short03_why_mars_froze_v01/`):

- `064_short03_why_mars_froze_v01.mp4`: `5a841bae989c7e079f9f155d2b8a63512f19b3c395b3a5db21d4d6ca5c4ca0ad` (`28,278,898` bytes, `23.833 s`)
- `064_short03_why_mars_froze_v01_PHONE.mp4`: `e8fe1a21a00801c72500d7a9a2ae0de0c7b967080fbf61d5fcd3fa195a5bb281` (`7,732,636` bytes)
- `064_short03_why_mars_froze_v01_cover.jpg`: `a6672650898dd5682472bf9ee71d25d095c598768b24de7532e519257aa89df6` (`509,768` bytes)
- `stems/stem_vo.wav`: `b8d16c9b6c5136e5b298ba04143444b71a53d531559611b4b90e9ce66a6f866e`
- `stems/stem_sfx.wav`: `8256b8547f04bc28e9ee07a7a35c7be07f24ea11658fb5351f4e6e4149a60253`
- `stems/stem_bed.wav`: `b0a0d71bae332e3030a0922cd0b553cf20f7f93b12a418e3c18e0b3e2a5af7ad`

All 7 automated gate reports in `PR #1568` exited `PASS` (`gate_shorts_open` with `motion=9.88 < 10` & duration warns; `polish_gate` & `picture_qa` with single benign `s08` Curiosity blue sunset `PIA19400.jpg` `p5` edge-density WARN; `music_gate`, `sfx_kit level`, `thumb_preview`, `dark_run`, `ocr` PASS; PR CI `Rules check` green).

---

## 2. Direct Media Inspection (`audio_input` + `moving_video_input` + Full-Res `1080×1920` Frames)

Demonstrated capabilities logged via `chief_relay.py capabilities --agent gemini`: direct `read_file` playback of `064_short03_why_mars_froze_v01_PHONE.mp4` (`23.83 s` audio + moving video), contact sheets (`_2fps.jpg`, `_PHONE.jpg`, `_open_sheet.jpg`, `picture_qa_review.jpg`, `_cover.jpg`, `_cover_preview.jpg`), and full-res `1080×1920` master frames (`t=1.2 s`, `t=14.25 s`, `t=18.4 s`, `t=23.4 s`).

### What PASSED (keep in `v02`)
- **Selection:** `OWB:064` (*Every Planet Explained in 12 Minutes (Mercury to Neptune)*, locked `master_v05`) is confirmed as the locked OWB long with the fewest built Shorts (2 built: `short01_testA_opening`, `short02_venus_vs_uranus`; `031` audited exhausted in `J4113`).
- **Audio craft & mix:** Locked Ben VO (`every_planet_explained_vo_v01.wav`), locked 064 score bed (`every_planet_score_bed_v01.mp3`), and 064 house SFX kit (`kit_v01`) sound clean and balanced (`-14.2 LUFS / -2.0 dBTP`, `VO -20.6 / SFX -38.6 LUFS`).
- **Real NASA Mars footage/plates:** `PIA24542_full.jpg` (Perseverance & Ingenuity), `PIA00300.jpg` (Olympus Mons), `JPL-20200303-MSLf-0001.mp4` (Curiosity), `PIA19803.jpg` (Gale Crater dunes/rocks), and `PIA19400.jpg` (Curiosity blue Martian sunset — benign sky-haze `p5` WARN fits the `-59 °C` climax well).

### Concrete Defects Requiring `v02` Rebuild (`V1`–`V5`)

1. **`V1_g0_np_roll_wrap_seam_and_low_motion` (`s01_g0_mars_open` `0:00–0:02.37` & `s_loop` `0:22.81–0:23.81`, HARD VISUAL FAIL):**
   - `_graphics_064_mars_froze_v01.py` line 165 executes `np.roll(np.roll(bg_arr, shift_y, axis=0), shift_x, axis=1)` on a non-tileable vertical blue-to-purple/amber gradient with off-centre nebula blobs.
   - Rolling the non-tileable sky wraps the darker purple bottom strip to the top edge and the left strip to the right edge, creating a **razor-sharp rectangular box seam** sliding across the sky on Frame 0 (confirmed on full-res `t=1.2 s`) and on `s_loop` (confirmed on full-res `t=23.4 s`).
   - `gate_shorts_open.py` also warned `motion=9.88 < 10` in the first second.
   - **v02 fix:** Remove `np.roll` completely. Either slice/crop smoothly from an oversized seamless sky canvas (`W+320 × H+320`) or drift individual stars over a smooth stationary gradient, with slightly brisker Frame-0 push-in / star parallax so `motion >= 10.5`, `f0diff >= 2.2`, zero seams on `g0` or `s_loop`, and clean loop continuity (`loop_diff_masked <= 8`).

2. **`V2_missing_magnetic_field_answer_in_vo` (HARD EDITORIAL FAIL):**
   - The Short's title, hook caption, and opening spoken line ask **"Why did Mars freeze?"**, yet `v01` skipped the locked 064 VO sentence that actually gives the cause (`266.28–272.30 s` on `every_planet_explained_vo_v01.wav`):
     > *"Mars has no global magnetic field today, though its crust preserves traces from four billion years ago."*
   - Instead, `v01` spent 9 seconds on Mars's orbital distance and width (`228M km / 1.5 AU / half Earth's width`), leaving the hook question unanswered.
   - **v02 fix:** Replace the orbital-distance/width lines (`251.98–260.94 s`) with the locked magnetic-field sentence (`~266.28–272.30 s`, verifying exact 20 ms RMS bounds on `every_planet_explained_vo_v01.wav` with zero clipped syllables):
     - *"Why did Mars freeze?"* (`~242.58–244.28 s`)
     - *"Mars has no global magnetic field today, though its crust preserves traces from four billion years ago."* (`~266.28–272.30 s`)
     - *"Its thin atmosphere has a mean surface pressure of six point three six millibars, under one percent of Earth's, and an average temperature of minus fifty-nine degrees Celsius."* (`~273.14–285.36 s`)
   - With natural room-tone gaps (`~0.35–0.45 s` between sentences, `~0.22–0.26 s` at commas) plus the `1.00 s` seamless loop tail, runtime lands cleanly in the **`22.0–23.0 s`** band (meeting the 22 s Keeper-score floor, ~51 words, zero speed change, zero new words, payoff `-59 °C` at `>= 70%`, exact locked long title `"Every Planet Explained in 12 Minutes (Mercury to Neptune)"` at `9.0–14.0 s` over real Mars footage).

3. **`V3_earth_black_halo_ring` (`g1` & `g2`, HARD VISUAL FAIL):**
   - `earth_rgba()` used `limb_frac=0.915` on `PIA18033.jpg`, whose actual lit Earth disc spans only `~0.835–0.85` of the image (`x=41..558`, `y=41..543` at 600×600). This leaked a thick pure-black space ring around Earth's circumference (confirmed at `t=14.25 s` and `00:05–00:08`).
   - **v02 fix:** Crop `PIA18033.jpg` to the actual lit Earth bounding box (or trim `limb_frac <= 0.825` cleanly inside the lit limb with soft feathering) and verify zero black halo around Earth on full-res frames.

4. **`V4_teach_card_opaque_stroke_ghost_and_overlay_rules` (`s03` & `s06`, HARD VISUAL + RULES FAIL):**
   - In `_assemble_064_mars_froze_v01.py`, `card_frames()` animated `fill` alpha (`0 -> 255`) while `centred()` hardcoded `stroke_fill=(0, 0, 0, 255)`, producing a dark hollow-outline ghost frame during fade-in/out (confirmed at full-res `t=14.25 s`).
   - `v01` placed data/text overlays on TWO separate graphics (`g1` showed `1.5 AU · 228M KM` + `HALF EARTH'S WIDTH` — pre-spoiling *"half Earth's width"* ~3.5 s before it was spoken, failing `studio/RULES.md` WORDS — and `g2` showed `EARTH AIR 100% / MARS AIR < 1%` right above the Teach card `6.36 MBAR / < 1% OF EARTH`, repeating `< 1%` twice). `studio/RULES.md` *Teach on screen* specifies **at most one overlay per Short**, synced word-for-word to the spoken line, clear of `0–2 s` and `9–14 s`, inside the 16:9 centre band, never held `> 4 s`.
   - **v02 fix:**
     - Pass `stroke_fill=(0, 0, 0, alpha)` during card fades so zero dark stroke ghost appears.
     - Keep `s03` (`g1`, during *"Mars has no global magnetic field today, though its crust preserves traces from four billion years ago"*) as a **text-free** native 9:16 visual explainer showing real Viking Mars (`PIA00407.jpg`) with glowing cyan dipole magnetic field lines dissolving/fading over its ancient crust (zero text labels on `g1`; flanked by real NASA Mars imagery so no two code graphics ever run back-to-back).
     - Keep **one single Teach graphic + card** on `s06` (`g2_mars_pressure`, strictly after `14.0 s`, `<= 3.8 s`, synced to *"six point three six millibars, under one percent of Earth's"*): clean halo-free Earth vs Mars globes + animated comparison bars labelled simply `EARTH` and `MARS` (no duplicate `< 1%` on the bar) paired with the single synced Teach card **`6.36 MBAR / < 1% OF EARTH`** inside the 16:9 centre band.

5. **`V5_cover_16x9_mars_clip_and_text_touch` (`064_short03_why_mars_froze_v01_cover.jpg`, VISUAL FAIL):**
   - In `_cover_preview.jpg`, the 16:9 centre crop clips the bottom of Mars (`cy=BAND_Y0+413, r=245 -> 658 > 608`) and `MARS FROZE` touches Mars's north polar cap/glow.
   - **v02 fix:** Size and centre Mars cleanly inside the lower 16:9 centre band (`r ≈ 195–205`, `cy ≈ BAND_Y0 + 382`) with clear separation below `MARS FROZE` (`y ≈ BAND_Y0 + 26`, font `~108–112`) so the entire Mars globe + polar cap fits unclipped inside both 9:16 and 16:9 crops with `thumb_preview.py short --score` PASS (`sat >= 100`, `near_black <= 15%`).

---

## 3. Acting Chief Ruling & Follow-Up

- **PR `#1568`:** Left **unmerged** (rejected `v01`). Keep `v01` files untouched on NAS (never delete NAS files).
- **Follow-up job:** Queue `v02` rebuild (`--kind assembly --needs mini --for claudecode`, `film 064`, `stage edit`, `ref J4350`, `£0`, no upload) so non-gemini worker `claudecode` builds `v02` and enables clean independent non-producer watch+listen Chief Short PASS once delivered.
- **No Ben check-in yet:** Do not copy to UAT, upload, schedule, or set `awaits_ben` until `v02` passes independent non-producer QA and Chief Short PASS.
