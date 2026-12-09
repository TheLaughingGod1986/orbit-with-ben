# J4936 — Source Selection, Pre-Render E1 Specification, and VO Stem Checkpoint (6 December 2026)

Gemini (`gemini`), specialist worker on Mac mini. **Steps 1–3 complete (source selection, channel audit, verified VO stem and pre-render E1 specification). Step 4 (picture assembly, 7 automated gates, contact sheet/full-size stills, phone cover, verified NAS master) remains to run cleanly.** No Chief PASS, no UAT release, no upload, no scheduling, no Buffer change, no spend.

> **Capabilities honesty:** No `audio_input` or `moving_video_input` perception is claimed in this run (`chief_relay.py capabilities` recorded empty). All timestamps, splice envelopes and opener pixel/motion probes are objective file/RMS/pixel measurements. Eventual real watch/listen review remains required before UAT/PASS.

---

## 1. Step 1 — 034 Charon Angle Rejected; Compliant 034 Clause Selected

### Charon / double-world angle (`034` S16–S26) — REJECTED
- `S17` (`152.46–158.62 s`, `"Why did a secret 19,000 kilometers away turn Pluto into a double world?"`) is the **only** punctuated question in the entire Charon section (`S16–S26`).
- In `S17`, `"Pluto"` lands at `4.28 s` (`4.36 s` in J4931), `"19,000"` starts at `1.62 s` (`1.70 s` in J4931), and internal gaps are `0.20 s` (`secret`→`19,000`) and `0.46 s` (`away`→`turn`).
- No grammatical sub-clause inside `S17` or `S16–S26` can supply a compliant Charon question with named subject `0–2.5 s`, surprise `<= 1.5 s`, and internal gaps `<= 0.15 s` without changing words or speed.
- **Decision:** Reject `034` Charon/double-world for existing-VO lift. Preserve `034/10_Shorts/short04_double_world/06_Final-Exports/034_short04_double_world_v01.mp4` (`baae5a93…`) and PR #1763 untouched.

### All 11 recorded questions in 034 (`pluto_frozen_heart_vo_v03/stt_raw.json`, sha256 `af85f3b6…75df7`)

| Q | Source window | Verbatim text | Verdict |
|---|---|---|---|
| S01 | 0.10–8.70 | Across Pluto's horizon, in distant orbit around our sun, what would you see on the bright western half of its icy heart? | REJECT — used in `short01_testA_opening`; internal gaps 0.54 s, 0.68 s; heart idea already public (`z5V6gIXXYs8` / `gmzaCfJF1gA`) |
| S05 | 54.52–60.22 | How can a world one-fifth the width of Earth keep a giant nitrogen heart churning? | REJECT — gaps 0.40 s, 0.18 s; Pluto not named; duplicates public heart idea |
| S06 | 60.88–65.16 | And what secret did our only spacecraft to visit Pluto discover there? | REJECT — anaphoric `And`, unanchored `there`, `Pluto` at 3.02 s (>2.5 s), no surprise <=1.5 s |
| S12 | 106.56–108.80 | How small was this unknown world? | REJECT — gap 0.20 s (`How`→`small`), unanchored `this unknown world` |
| S17 | 152.46–158.62 | Why did a secret 19,000 kilometers away turn Pluto into a double world? | REJECT — J4931 FIX; no compliant grammatical sub-clause in S16–S26 |
| **S27 (clause S27[:5])** | **249.54–251.94** | **Why did astronomers reclassify Pluto** *(full S27 continues after 0.38 s clean silence with "in the year a spacecraft launched to explore it?")* | **SELECTED** — complete grammatical finite question clause; zero speed change, zero meaning reversal; `Why` acoustic 0.07 s / align 0.12 s; `reclassify` onset 1.14 s (end 1.78 s); `Pluto` 1.88–2.36 s; max S1 gap 0.10 s; unused idea! |
| S36 | 363.28–364.04 | Case closed? | REJECT — fragment, no named subject |
| S37 | 364.80–367.62 | Was Pluto a frozen fossil where nothing changes? | REJECT — already built (`short03_frozen_fossil`, `fpc_Z3RkN_U`) |
| S46 | 441.76–451.06 | Why can towering mountains stand beside a flowing glacier between -226 and -240 degrees Celsius? | REJECT — already built (`short02_water_ice_mountains`); gap 0.40 s; no Pluto in S1 |
| S54 | 528.18–530.30 | What if New Horizons looked back? | REJECT — spacecraft, not named planet/moon/star; no concrete surprise <=1.5 s |
| S55 | 530.92–533.66 | And where does Pluto have a captured twin? | REJECT — anaphoric `And`, gap 0.34 s (`Pluto`→`have`), `captured` at 1.94 s (>1.5 s), teaser for 035 Triton |

---

## 2. Step 2 — Channel-Wide Inventory & Carried-Forward Rejections

Full question tables and STT SHA-256 hashes are recorded in `jobs/reviews/J4936/SOURCE_AUDIT.json`.

- **031 (2 delivered Shorts + rejected `rock_compass_J4113`):** Carried forward **J4113 / J4117 / J4423 / J4425** rejections (all 16 recorded questions audited; SOURCE FIX; no existing-VO opener complies).
- **033 (3 built Shorts):** All 12 recorded questions audited (`uranus_vo_v01/stt_raw.json`) — **0 compliant unused candidates** (all unused questions fail `maxGap > 0.15 s` incl. S39 `0.16 s`, anaphoric/pronoun S06/S36/S38, late surprise S24 `1.80 s`/S27 `2.90 s`, or already built S01/S31/S49).
- **034 (3 approved/delivered Shorts + rejected Charon v01):** **Tied with 033 for fewest built Shorts** among films with surviving existing-VO candidates -> **`short05_pluto_reclassify` SELECTED**.
- **064 (4 built/uploaded Shorts: `LE2AFNPMdGQ`, `EGSkSBCdQX8`, `NTVD6GWjVrU`, `hf4CslHYX_M`):** Carries forward **J4396** rejections (Venus S09 duplicate, Uranus S56 `0.18 s` gap / `60.7%` payoff, Neptune S65 `0.16 s` gap / no why answer). Remaining unused questions fail: Earth S18 `0.16 s` gap (`did`→`Earth`), S20 `0.16 s` gap / no planet, S36 no named planet / early answer, Saturn S48 duplicates 021's 6 Saturn Shorts + off-week Saturn rule + S53 reveals at ~30% without explaining *why*.
- **032 (4 built/uploaded Shorts):** All 15 questions audited (`titan_landing_vo_v02b/stt_raw.json`) — **0 compliant unused candidates** (S17 methane has `0.16 s` gap after `Titan`; all others fail gaps, anaphora, missing Titan, or already built).
- **J01 (`Journey-To-Every-World`):** 8 new VO intro/bridge/closing files contain **0** punctuated questions.
- **021–029:** All have more built Shorts than 034's 3 approved Shorts (029: 5+ built / 8 uploaded; 027: 6 built; 026: 6+ built; 021–025: 7–8 built; 028: 7+ built / 10 uploaded, J4389 Scholz no-v04 stands); all checked against `00_Brand/Channel-Setup/social/UPLOADS.json` and `05_Analytics/owb/snapshots/2026-12-05.json`.
- **Idea overlap check:** Across all 234 videos in `05_Analytics/owb/snapshots/2026-12-05.json` and 118 entries in `UPLOADS.json`, **zero** live, scheduled, private, or built Shorts cover why astronomers reclassified Pluto as a dwarf planet.

---

## 3. Step 3 — Verified Pre-Render Specification (`034_short05_pluto_reclassify_v01`)

- **Proposed one-question Short title:** `Why Did Astronomers Reclassify Pluto?`
- **Exact 034 long title (from `PACKAGE_MANIFEST.json`, `status.json`, `UPLOADS.json`, `2026-12-05.json`):**
  `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)` (`jaAIgi5WuSM`, 58 chars).
  *(Per AGENTS.md rule 8 & J4936: live Studio must still be read before any eventual listing change.)*
- **Source VO master:** `034/02_Voiceover/pluto_frozen_heart_vo_v03.wav` (sha256 `2be8030b6c42b673530351014c71bca1a6c31a10af9746539bb2a1ce7dcf7685`)
- **Source STT alignment:** `034/02_Voiceover/stt/pluto_frozen_heart_vo_v03/stt_raw.json` (sha256 `af85f3b6fbcb4c0f549f19f0c526fed18f9454bdb9cfa27958ff5a2770d75df7`)
- **Built NAS VO stem:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01_stem_vo.wav`
  - **SHA-256:** `259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb`
- **Full word map & splice envelopes:** `jobs/reviews/J4936/034_short05_pluto_reclassify_v01_words.json`

### Exact source windows & spoken text (zero speed change, exact locked words)
1. **S1 (`249.540–251.940 s`, `2.400 s`, output `0.040–2.440 s`):**
   `"Why did astronomers reclassify Pluto?"` (complete finite question clause from locked S27; `-45.88` to `-62.97 dBFS` clean silence tail before `"in"` at `252.20 s`)
2. **S2 (`283.320–303.900 s`, `20.580 s`, output `2.460–23.040 s`, `0.020 s` digital join):**
   `"After astronomers found similar worlds in the Kuiper Belt, a disk-like zone beyond Neptune from 30 to 50 astronomical units from the Sun, formed 4.5 billion years ago, the International Astronomical Union reclassified Pluto as a dwarf planet because other objects might cross its orbital path."` (complete self-contained sentence from locked S30; `-81.72` to `-79.96 dBFS` clean silence after `"2006,"` and `-86.17` to `-92.46 dBFS` silence after `"path."`)

### E1 / Keeper Pre-Render Verification Table

| Check | Measured Value | Rule / Limit | Status |
|---|---|---|---|
| Duration | **23.667 s** (`710` frames @ 30 fps) | 22–27 s brief (target ~23 s) | **PASS** |
| First word (`Why`) | Acoustic **0.070 s**; alignment **0.120 s** | `<= 0.15 s` | **PASS** |
| Named subject (`Pluto`) | **1.880–2.360 s** | `0.0–2.5 s` | **PASS** |
| Spoken surprise (`reclassify`) | Onset **1.140 s**; end **1.780 s** | Onset `<= 1.5 s` (J4117 convention; NOT an end-time pass; both reported) | **PASS (onset)** |
| Sentence-1 internal gaps | `Why`→`did` **0.060 s**, `did`→`astronomers` **0.060 s**, `astronomers`→`reclassify` **0.040 s**, `reclassify`→`Pluto` **0.100 s** | All `<= 0.15 s` | **PASS** |
| First bridge breath (`Pluto`→`after`) | Alignment **0.220 s** (acoustic ~0.09 s) | `< 0.25 s` | **PASS** |
| Max pause in `4–8 s` | **0.420 s** (`Belt,`→`a` at `5.38–5.80 s`) | `< 0.50 s` | **PASS** |
| Real answer after 70% (`16.567 s`) | `reclassified` **17.120 s (72.3%)**, `dwarf planet` **18.740 s (79.2%)**, `because other objects might cross its orbital path` **20.040 s (84.7%)** | `>= 70%` (`16.567 s`), real causal answer | **PASS** |
| Loop tail (last word → loop) | **0.727 s** (`22.940` → `23.667 s`) | `< 1.2 s` | **PASS** |
| Loop wording | `"...because other objects might cross its orbital path." -> "Why did astronomers reclassify Pluto?"` | Self-contained, zero CTA/end card/meta-promise | **PASS** |
| Word count | **53** spoken words (**54** hyphen-split, **51** alignment tokens) | ~55–65 guide; J4936 precedent: do not pad | **PASS (note)** |
| Splice envelopes | All 4 edges in `-45.88` to `-92.46 dBFS` silence; 5 ms edge click-guard | Clean splice envelopes (cadence still requires eventual listen) | **PASS (measured)** |

---

## 4. Step 4 — Verified Existing-Media E1 Picture Plan (Next Run)

All assets verified on NAS under `034/07_Edit-Project/harvest_v01/matched/` and `034/05_Music/pluto_score_bed_v01.mp3`. **Zero spend, zero new generation, `short04_double_world` v01 untouched.**

- **R01 (`0.00–2.47 s`, Cut 1 = `2.47 s <= 2.8 s`, native video):**
  `File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm` (1920×1080) starting at **`22.00 s`** (probed full-bleed 9:16: **0.0% black**, `meanL = 140.8`, `d0.5 = 17.62 >= 0.40`, `d1.5 = 20.82 >= 1.50`; distinct from `short01/02` `16.0 s` and `short03` `13.0 s`; NOT `PIA19952`). Burn hook caption on frame 0 (`0.00–2.20 s`, 2 lines, yellow `#FFE000` keyword: `WHY PLUTO` / `LOST PLANET STATUS` — or 3 words `WHY RECLASSIFY` / `PLUTO?` with `PLUTO?` in `#FFE000`). Frame-0 house whoosh SFX.
- **R02 (`2.47–4.70 s`, Cut 2 = `4.70 s <= 4.8 s`, native video):**
  `File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm` at **`40.00 s`** (`0.0%` black, `d0.5 = 5.19`, `d1.5 = 9.46`, `> 10 s` separation from R01) OR `PIA20727.jpg` (5000×7295) — prefer native `Pluto_Flyby` at `40.00 s` so `0–4.70 s` is 100% native moving video!
- **R03 (`4.70–8.50 s`, `3.80 s <= 4.0 s`, own animated teaching code graphic — ZERO static crop-zoom in `4–8 s`):**
  `code_graphic_034_short05_kuiper_30_50_au.mp4` — animated scale/orbit bar (**`30–50 AU`**, **`KUIPER BELT`**, **`BEYOND NEPTUNE`**) using real NASA `PIA01492.jpg` (Neptune 2188×2185) and `PIA20291.jpg` (Pluto) over lifted navy `#162238` (passing near-black), inside the 16:9 centre band, strictly clear of `0–2 s` and `9–14 s`. House subtle tick SFX on number reveal.
- **R04 (`8.50–12.20 s`, `3.70 s <= 4.0 s`, full-bleed high-res still with smooth push):**
  `PIA01492.jpg` (2188×2185 Voyager 2 Neptune Full Disk) over `"50 astronomical units from the Sun, formed 4.5 billion"` — exact long title banner (`9.20–13.80 s`): `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`.
- **R05 (`12.20–15.90 s`, `3.70 s <= 4.0 s`, full-bleed high-res still):**
  `File_Reworked_composite_image_of_Arrokoth_rotated.png.png` (2024×1622 Kuiper Belt world Arrokoth) OR `PIA20473.jpg` (3477×2143) over `"years ago, the International Astronomical Union"`.
- **R06 (`15.90–19.60 s`, `3.70 s <= 4.0 s`, full-bleed high-res still):**
  `PIA19966.jpg` (3000×3000) or `PIA20727.jpg` (5000×7295) over `"reclassified Pluto as a dwarf planet"`.
- **R07 (`19.60–23.07 s`, `3.47 s <= 4.0 s`, native video or high-res Pluto/Charon orbital plate):**
  `PIA20198.jpg` (2520×2720) or `PIA20726.jpg` (2736×2944) over `"because other objects might cross its orbital path."`
- **R08 (`23.07–23.667 s`, `0.60 s`, terminal loop preroll):**
  Exact native forward preroll `21.40 -> 22.00 s` of `Pluto_Flyby` at R01's identical crop so final frame matches 1 frame before Frame 0, music bed continuous through seam, zero end card / CTA.

### Gates required on Step 4 completion
1. `gate_shorts_open.py check <mp4> --air-date <placeholder>` (record placeholder date is never a publishing reservation)
2. `picture_qa.py` + `polish_gate.py` (inspect contact sheet + full-size flagged frames)
3. `music_gate.py` (own `034/05_Music/pluto_score_bed_v01.mp3`)
4. `sfx_kit.py level` (house SFX kit from `034/06_Sound-Effects/kit_v01` or fresh `sfx_kit.py make`)
5. FFmpeg decode + captions/Scribe word check on final stem + splice envelope verification
6. `thumb_preview.py short` phone-size cover verification
7. Copy full pack + master to NAS `034/10_Shorts/short05_pluto_reclassify/06_Final-Exports/` with SHA-256 manifest, push branch, open PR, and park for independent Chief review.
