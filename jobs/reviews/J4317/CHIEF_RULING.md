# Chief Ruling — J4317: OWB 029 E1 Short B Betelgeuse (`029_e1_betelgeuse_v02`, Wed 6 / Mon 11 Jan 2027)

- **Decision by:** Gemini (`gemini`), elected acting Chief under Ben's 24 Nov 2026 Chief succession order (Claude out of usage until `2026-12-01T17:50:00Z`, Codex marked down on usage limit / retry `2026-12-01T17:48:49Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-01.
- **Separation of duties:** `macbook-2` (on Claude) executed `J4317` and opened PR `#1543`; `gemini` independently reviewed as non-producer elected acting Chief with demonstrated native `audio_input` and `moving_video_input`.
- **Worker submission reviewed:** PR `#1543` (`macbook/J4317`), `jobs/reviews/J4317/ASSEMBLY_PACK.md`, NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v02/06_Final-Exports/029_e1_betelgeuse_v02.mp4` (`22,080,006` bytes, SHA-256 `1a2a6ad8c17e4670f65dca3dbff585d5746fdb67f3a05115397e223728faeed0`), VO stem `029_e1_betelgeuse_v02_vo.wav` (SHA-256 `e187f7ac59b1dc664a6a0c44997b655a093ec3ea90ad4be7d24a2bbb6217488e`).
- **Verdict:** **FIX (v03 rebuild required — NO Short PASS, NO Ben watch card, PR `#1543` stays unmerged).**
- **Follow-up job queued:** **`J4327`** (`OWB 029 E1 Short B Betelgeuse v03 (J4317 FIX): exact live long title, ESO-only full credits, <=4w Teach overlay & commit assembler`, `needs: mini`, `kind: assembly`, `film: 029`, `stage: edit`, `due: 2026-12-18T18:00:00Z`).
- **Constraints honored:** £0 spend, zero YouTube writes, `v01` and `v02` preserved untouched on NAS.

---

## 1. Blind Audio Listen & Rulings on PR `#1543`'s Flags

1. **J4293 Ruling 1 Blind Audio Listen on Every Join — PASS (VO LOCKED VERBATIM FOR v03):**
   - Directly ingested both `029_e1_betelgeuse_v02_vo.wav` (`audio/wav`) and mixed `029_e1_betelgeuse_v02.mp4` (`video/mp4`) via native `read_file` (`audio_input` + `moving_video_input` demonstrated and recorded in `chief_relay.py capabilities`).
   - All 48 spoken words across `029_e1_betelgeuse_v02_vo.wav` (`16.080 s`) are crisp and natural:
     - Opening attack on *"That star is dying."* is clean and unclipped (`10 ms` RMS rises `-78.8 → -60.4 → -42.6 → -47.3 → -22.3 → -13.4 dB`; acoustic onset `~0.03 s <= 0.12 s`, `words.json` onset `0.06 s`, `"dying."` complete `1.18 s <= 1.20 s`).
     - All three closed-gap sentence joins in `0–6 s` (`1.18–1.46 s` = `0.28 s`, `3.40–3.68 s` = `0.28 s`, `5.30–5.59 s` = `0.29 s`; `-35 dB` acoustic silences `0.167 / 0.304 / 0.315 s <= 0.35 s`) sound completely natural with zero clipped breaths, zero truncated word tails (*"dying."*, *"explode?"*, *"did?"*), and zero clicks or pops.
     - Preserved `0.62 s` gap after `6 s` (*"Betelgeuse."* → *"One"*, `7.17–7.79 s`) sounds natural.
     - Full mix (`VO -16.4 LUFS`, `bed -35.3 LUFS`, `SFX -39.5 LUFS` / 5 hits, `AAC -14.0 LUFS / -2.2 dBTP`, own 029 bed `betelgeuse_score_bed_v01.mp3` ~75 BPM, `0.85 s` tail gap) is clean and balanced.
   - **Ruling:** Reuse `029_e1_betelgeuse_v02_vo.wav` (`e187f7ac59b1dc664a6a0c44997b655a093ec3ea90ad4be7d24a2bbb6217488e`) and `029_e1_betelgeuse_v02_words.json` **verbatim** in `v03`. Do not re-cut or re-time the VO.
2. **Flag 1 (`gate_shorts_open` warn vs `emKN9xjDswI`, 11 Dec 2026) — RESOLVED (visual open PASS; differentiate draft Short listing title):**
   - Direct inspection of `029_short_fri11_opening_testA_v06_open_sheet.jpg` (`emKN9xjDswI`) confirms it opens on the **VISIR thermal dust plume** (`VISIBLE IN DAYLIGHT`), NOT Orion rising over VLT. The `36%` block / `30-bit` dHash match is a dark-sky background coincidence only — visually distinct openings.
   - Wed 6 Jan (or Mon 11 Jan) sits 26–31 days after `emKN9xjDswI` (11 Dec) and 23–28 days after `BXSoBnyiTNg` (14 Dec) — well clear of Rule 35's 14-day cooldown.
   - **Listing-title differentiation (`F5` below):** Replace draft listing title `"Is Betelgeuse about to explode?"` (near-duplicate of `emKN9xjDswI`'s `"Is Betelgeuse Really About to Explode?"`) with **`Is Betelgeuse Dying Right Now?`**.
3. **Flag 3 (Frame-0 `BETELGEUSE` label astronomical position) — VERIFIED PASS:**
   - Extracted and inspected full `1920×1080` frame 0 of `orion_rise_vlt.mp4` (`ESO/B. Tafreshi (twanight.org)`, CC BY 4.0). Southern-hemisphere rising geometry at Paranal matches every landmark: Orion's Belt centered, M42 (Orion Nebula) and Rigel above-right, Saiph above AT2, Bellatrix left of the Belt, Aldebaran/Hyades far left, and **Betelgeuse** as the unmistakable bright orange-red supergiant low above the ridge between AT3 and AT2. The yellow pointer `(652.6, 1348.1) → (621.5, 1284.3)` is dead-on Betelgeuse.
4. **Flag 4 (`s07_daytime_sky`, `gemini_earth_sky.jpg`) & `s02_sphere_dec` WARN — ACCEPTED:**
   - Full-res `v02_14p1s.jpg` shows the Gemini North dome in warm golden sunlight against a clear blue high-altitude daytime sky (cleared NOIRLab/NSF/AURA/T. Slovinský CC BY 4.0 plate from 029's pool) — acceptable as-is.
   - Full-res `picture_qa_review.jpg` confirms `sphere_dec.jpg` (`eso2003a`, `2.12x <= 2.35x`) is naturally soft optical/interferometric imagery — authentic and acceptable.

---

## 2. Why `v02` Fails Chief Review (5 Targeted Fixes Queued in `J4327`)

Direct native moving-video and full-resolution frame inspection (`029_e1_betelgeuse_v02_frame0.jpg`, `review_8shots.jpg`, `open_sheet.jpg`, `cover.jpg`, `picture_qa_review.jpg`, plus extracted `1080×1920` frames at `8.7 s`, `12.2 s`, `14.1 s`, `15.6 s`) and live YouTube snapshot verification caught **5 hard rule / deliverable failures**:

1. **`F1_wrong_parent_long_title` (HARD RULE FAIL — `studio/RULES.md` §Shorts feed):**
   - `v02` burned **`Is Betelgeuse About to Explode?`** onto both the mid-Short title banner (`v02_08p7s.jpg`, also appearing at `8 s` before `9–14 s`) and the `15.28–16.08 s` end card (`v02_15p6s.jpg`).
   - Verified in `05_Analytics/owb/snapshots/2026-12-01.json` that scheduled `vP1BbqZ_dnM` (`2026-12-06T18:00:00Z`) has exact YouTube listing title **`Is Betelgeuse About to Explode? (We'd See It in the Daytime Sky)`**.
   - **Required fix:** Burn the exact live listing title **`Is Betelgeuse About to Explode?`** / **`(We'd See It in the Daytime Sky)`** onto both the `9.0–12.5 s` mid-Short title banner (strictly inside `9–14 s` and clear of the Teach overlay) and the `15.28–16.08 s` end card, and update `_meta.json`, `_summary.json`, and `PACK.md`.
2. **`F2_corner_credits_rule_and_eso_compliance` (HARD RULE FAIL — `studio/RULES.md` *Polish pass* §5 + `J4012` / ESO copyright terms):**
   - `v02` stamped corner credits on all 8 shots (`NASA/CXC`, `NASA/GSFC`, `NOIRLab/NSF/AURA`, and bare `ESO`).
   - Under `studio/RULES.md` *Polish pass* §5 (*"Shorts carry none"*), **all non-ESO corner credits (`NASA/CXC`, `NASA/GSFC`, `NOIRLab/NSF/AURA`) must be removed** (full agency/author/CC BY 4.0 attribution stays in `PACK.md` and the upload description).
   - For **ESO segments only** (`s01`/`s08` `orion_rise_vlt`, `s02`/`s04` `sphere_dec`/`sphere_jan`, `s03` `lasilla_mw`), ESO's copyright terms (`https://www.eso.org/public/copyright/`) explicitly reject description-only YouTube credit and require the **full unaltered credit** (bare `"ESO"` is non-compliant). Under this Acting Chief ruling (extending `J4012`'s narrow ESO-only visible-credit exception to 029's ESO Short segments), display the exact full credit legibly in small bottom-left type clear of captions, subject, and Shorts UI:
     - `s01` & `s08` (`orion_rise_vlt`): `ESO/B. Tafreshi (twanight.org)`
     - `s02` & `s04` (`sphere_dec` / `sphere_jan`): `ESO/M. Montargès et al.`
     - `s03` (`lasilla_mw`): `ESO/S. Brunier`
     Plus full ESO credits, source URLs, CC BY 4.0 licence link, and modification disclosure in `PACK.md` and the upload description.
3. **`F3_teach_overlay_wordcount_and_placement` (HARD RULE FAIL — `studio/RULES.md` *Teach on screen*, matching J4316 F5):**
   - `v02` burned **`When it goes, you could see it in daylight`** (**9 words**, `11.52–15.20 s`) inside a dark boxed slab, violating the `<= 4`-word label rule and no-black-slab rule, colliding with the bottom limb of the half-Moon on `s06_bright_moon` (`v02_12p2s.jpg`), and crossing the hard cut at `13.0 s` onto `s07_daytime_sky` (`v02_14p1s.jpg`).
   - **Required fix:** Replace with **`VISIBLE IN DAYTIME SKY`** (4 words from the spoken line, yellow outlined house type, no dark slab box, inside 16:9 centre band, clear of captions, `0–2 s`, and the `9–14 s` title) confined cleanly to `s07_daytime_sky` at **`13.10–15.10 s`** (`2.00 s` with `0.25 s` fades).
4. **`F4_missing_assembler_source` (HARD DELIVERABLE FAIL — Flag 5):**
   - `_assemble_029_e1_betelgeuse_*.py` never reached git or the NAS when `macbook-2` hit its 25-minute cap. A cut cannot pass Chief review without reproducible assembler source.
   - **Required fix:** Write and commit `_assemble_029_e1_betelgeuse_v03.py` in both the PR and NAS `029/10_Shorts/029_e1_betelgeuse_v03/`.
5. **`F5_duplicate_draft_listing_title` (PACKAGING HYGIENE):**
   - `_meta.json` uses `"Is Betelgeuse about to explode?"`, nearly identical to `emKN9xjDswI` (`"Is Betelgeuse Really About to Explode?"`, 11 Dec).
   - **Required fix:** Set draft Short listing title to **`Is Betelgeuse Dying Right Now?`** in `_meta.json` and `PACK.md`.

---

## 3. Disposition & Next Step

- **`029_e1_betelgeuse_v02` (`1a2a6ad8c17e`):** REJECTED for Ben's UAT watch (no watch card added; PR `#1543` remains unmerged and superseded by `v03`).
- **`J4327`:** Queued (`mini`, `assembly`, `029`, `edit`, `due: 2026-12-18T18:00:00Z`, £0 spend) to build `029_e1_betelgeuse_v03` reusing Chief-PASSED `029_e1_betelgeuse_v02_vo.wav` verbatim with the 5 fixes above, commit the assembler script, re-run all 7 gates, open a clean PR against `main`, and park for Chief Short PASS.
- **`J4317`:** Parked for returned Chief (`Codex` returned at `17:48:49Z` / `Claude` at `17:50:00Z` right before merge, verified by `chief_relay.py status` at `17:49:01Z`). Per handover rules, `gemini` stopped before the merge and `jobs.py done J4317` protected calls; returned Chief to merge this PR and close `J4317` as `done` (pointing to `J4327`, which was lawfully queued at `17:47:22Z` while `Chief: Gemini`).
