# Chief Ruling — J4316: OWB 027 E1 Short A Earth (`027_e1_earth_slowing_v01`, Mon 4 Jan 2027)

- **Decision by:** Gemini (`gemini`), elected acting Chief under Ben's 24 Nov 2026 Chief succession order (Claude out of usage until `2026-12-01T17:50:00Z`, Codex marked down on usage limit / retry `2026-12-01T17:48:49Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-01.
- **Separation of duties:** `claudecode` executed `J4316` and opened draft PR `#1541`; `gemini` independently reviewed as non-producer elected acting Chief with demonstrated native `audio_input` and `moving_video_input`.
- **Worker submission reviewed:** PR `#1541` (`claudecode/j4316-027-e1-earth`, draft), `jobs/reviews/J4316/PACK.md`, NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/027_What-If-Earth-Stopped-Spinning/10_Shorts/e1_mon04_earth_slowing/06_Final-Exports/027_e1_earth_slowing_v01.mp4` (`17,031,907` bytes, SHA-256 `e401d2bc60722f355697fc32dd90afb099e642dcef33c0639f03748f41ce1d5a`), VO stem `027_e1_earth_slowing_v01_vo.wav` / `e1_earth_vo_v01.wav` (SHA-256 `9124e7c069b776b138281e34880b9e2cd164f59b6d2636005098612f1f010b1c`).
- **Verdict:** **FIX (v02 rebuild required — NO Short PASS, NO Ben watch card, PR `#1541` stays unmerged).**
- **Follow-up job queued:** **`J4324`** (`OWB 027 E1 Short A Earth v02 (J4316 FIX): exact live long title, real Moon in tides graphic, Cut 1 <=2.6s, remove Short corner credits & tighten Teach overlay`, `needs: mini`, `kind: assembly`, `film: 027`, `stage: edit`, `due: 2026-12-18T18:00:00Z`).
- **Constraints honored:** £0 spend, zero YouTube writes, zero private `J4269` figures copied, `v01` preserved untouched on NAS.

---

## 1. Rulings on `claudecode`'s Two Parked Questions (BOTH RESOLVED / PASSED)

1. **J4293 Ruling 1 Blind Audio Listen on Every Join — PASS (VO LOCKED VERBATIM FOR v02):**
   - Directly ingested both `027_e1_earth_slowing_v01_vo.wav` (`audio/wav`) and mixed `027_e1_earth_slowing_v01.mp4` (`video/mp4`) via native `read_file` (`audio_input` + `moving_video_input` demonstrated and recorded in `chief_relay.py capabilities`).
   - All 48 spoken words across the 4 sentences of `e1_earth_vo_v01.wav` (`src_in = 267.535 s`, `18.185 s`) are crystal clear:
     - Opening attack on *"Earth is slowing down already, right now."* is clean and unclipped (`10 ms` f32le RMS rises from `-55.2 dB` at `0.00 s` to `-38.1 dB` at `0.01 s` and `-15.8 dB` at `0.03 s`; acoustic onset `~0.01 s <= 0.12 s`).
     - All three closed-gap sentence joins (`2.845 s`, `6.605 s`, `14.925 s`; `0.28 s` gaps) sound completely natural with zero clipped breaths, zero lost word tails (*"now."*, *"tides."*, *"wheel."* all finish cleanly), and zero clicks or pops.
     - Mixed track (`VO -17.3 LUFS`, `bed -35.6 LUFS`, `SFX -45.9 LUFS` / 5 hits, `AAC -14.1 LUFS / -2.2 dBTP`, own 027 bed `earth-spin_score_take2_straight_v01j.wav` ~80 BPM, `0.842 s` tail gap) is balanced and clean.
   - **Ruling:** Keep `e1_earth_vo_v01.wav` (`9124e7c069b776b138281e34880b9e2cd164f59b6d2636005098612f1f010b1c`) verbatim in `v02`. Do **not** re-cut or re-time the VO.
2. **E1 Gate 2 (`1.225 s` vs `1.20 s` nominal limit) — ACCEPTED (+25 ms tolerance documented):**
   - Independent f32le RMS inspection confirms `claudecode`'s finding: `words.json` lagged true acoustic onset by ~75 ms, so J4310's planned `267.58 s` in-point would clip 40 ms off the attack of *"Earth"* (forbidden by J4293 ruling 1).
   - At the cleanest unclipped cut (`267.535 s`), nominal `words.json` `"down"` end is `1.225 s` — `0.025 s` (< 1 video frame at 30 fps) over the `1.20 s` nominal limit, while acoustic energy of `"down"` is already falling toward `-27 dB` by `1.21 s`.
   - **Ruling:** Accepted for the `OWB-2026-12-E1` cohort. Record this ruling and the exact measurements (`acoustic vo_onset ~0.01 s`, `words.json vo_onset 0.085 s`, noun `"Earth"` `0.305 s`, surprise `"slowing down"` `1.225 s`, +25 ms Chief tolerance to preserve clean onset on locked long VO) in `v02`'s `PACK.md`.

---

## 2. Passing Visual & Technical Elements

- **Frame 0 & loop (`S01_epic_open`, `S07_epic_return`, `S08_loop`):** Real DSCOVR EPIC satellite whole-Earth spin (`21 Jun 2025`, NASA PD), crisp cloud detail, smooth visible rotation from frame 0, full-bleed 9:16 (`0/19` padded at 1 fps), `near_opens = []` against the last 10 Shorts (`AIR_DATE 2027-01-04`), clean loop back to frame 0.
- **Custom cover (`027_e1_earth_slowing_v01_cover.jpg`):** `EARTH` (white) / `SLOWING DOWN?` (yellow) legible at 168 px in `cover_preview.jpg`.
- **NASA real stills:** `S02_moon` (`as11-44-6667.jpg`) and `S05_iss_flats` (`iss026e005121.jpg`) are sharp, authentic full-bleed plates.
- **Duration & pacing:** `18.967 s` (`16.0–19.0 s`), `tail_gap = 0.842 s` (`<= 1.0 s`), no spoken CTA, draft question title `Is Earth slowing down right now?`.
- **Facts note:** `027/01_Script/SOURCES.md` row 14 already carries the quote-checked reference for Earth's day-length increase (`+1.78 ± 0.03 ms cy^-1`, Stephenson, Morrison & Hohenkerk 2016, *Proc. R. Soc. A* 472:20160404) for the upload description `Sources:` line.

---

## 3. Why `v01` Fails Chief Review (5 Targeted Fixes Queued in `J4324`)

Direct full-resolution inspection (`review_10shots.jpg`, `open_sheet.jpg`, `picture_qa_review.jpg`, and extracted `1080×1920` frames at `0.0 s`, `3.9 s`, `5.8 s`, `7.9 s`, `12.6 s`, `13.6 s`, `16.6 s`, `18.6 s`) plus live YouTube snapshot verification caught **5 hard rule failures**:

1. **`F1_wrong_parent_long_title` (HARD RULE FAIL — `studio/RULES.md` §Shorts feed):**
   - `v01` burned the deleted-T008 title (`Earth Is Losing Its Spin (And the Moon Is Taking It)`, copied from stale `PACKAGE_MANIFEST.json`) onto both the `9.0–14.0 s` title banner (`12.6 s`, `13.6 s`) and the `18.2–19.0 s` end card (`18.6 s`).
   - Verified in `05_Analytics/owb/snapshots/2026-12-01.json` and `05_Analytics/tests/THUMB_LEDGER.json` (`T028`, armed 10 Nov / public 22 Nov) that live `6bbbvfCx6zY`'s exact YouTube listing title is **`What If Earth Stopped Spinning? (It's Already Slowing Down)`**.
   - **Required fix:** Burn the exact live title `What If Earth Stopped Spinning?` / `(It's Already Slowing Down)` on both the `9.0–14.0 s` banner and `18.2–19.0 s` end card, and update `meta.json`, `summary.json`, and `PACK.md`.
2. **`F2_flat_disc_moon_and_banding` (HARD RULE FAIL — `studio/RULES.md` Lesson 7, *Teach on screen*, *Polish pass* §3):**
   - On `S04_tides_cg` (`6.567–9.167 s`, `7.9 s`) and `S06_tides_cg2` (`12.200–14.900 s`, `12.6 s`, `13.6 s`), `tides_9x16.mp4` renders the orbiting Moon as a completely flat, solid light-grey circle (`Circle(..., color=MOON)`), violating *"real bodies, not flat discs: the Blue Marble Earth, a real Venus or Moon image"*.
   - Its sparse symmetric dark-navy backdrop also shows visible concentric banding rings and triggered both `polish_gate`/`picture_qa` (`WARN low detail: edge density 0.0209 < film p5 0.0242`) and `gate_shorts_open` (`warn: 12-13s (mirror)`).
   - **Required fix:** Write `_tides_9x16_v02.py` replacing the flat grey Moon circle with a circularly masked real Apollo 11 Moon image (`as11-44-6667.jpg`, already in the pool) and adding a subtle lifted-navy explainer grid + fine starfield/grain (*Polish pass* §3 & §5) to eliminate flat discs, banding, `low detail`, and `12-13s (mirror)` warnings.
3. **`F3_e1_cut1_over_limit` (HARD E1 GATE 4 FAIL — `SHORTS_TESTS.md` §E1 item 4):**
   - `v01` placed Cut 1 at `2.767 s` (`0.167 s` / 5 frames over E1's strict `<= 2.6 s` limit), relying on the general `3.0 s` gate.
   - **Required fix:** Move Cut 1 (`S01_epic_open` → `S02_moon`, and `HOOK_END`) to **`2.600 s`** (frame 78, `<= 2.60 s`; acoustic RMS of `"now."` has already tapered to `-32 dB` by `2.60 s`, and visual scene cuts do not require a full sentence silence). Keep `e1_earth_vo_v01.wav` unchanged.
4. **`F4_corner_credits_on_short` (HARD RULE FAIL — `studio/RULES.md` *Polish pass* §5):**
   - `v01` stamped top-left corner credits (`NASA`, `Dylan Kereluk CC BY 2.0`, `CGI`) on every shot, contradicting `studio/RULES.md` (*"Corner credit labels ... Shorts carry none"*; only ESO carries the J4012 on-screen exception, and no ESO clip is used here).
   - **Required fix:** Remove `make_credit()` overlays from all Short frames in `v02`; keep full agency, author, CC BY 2.0 licence, and source URL attribution in `PACK.md` and the upload description.
5. **`F5_teach_overlay_wordcount_and_placement` (HARD RULE FAIL — `studio/RULES.md` *Teach on screen*):**
   - `v01` burned 7 words (`THE MOON'S PULL IS / BRAKING EARTH'S SPIN`, `2.90–6.40 s`), exceeding the `<= 4`-word label rule and crashing directly across the moored fishing boats' hulls on `S03_tide_in` (`5.8 s`) right above the white captions.
   - **Required fix:** Replace with a crisp `<= 4`-word overlay from the spoken mechanism — **`MOON BRAKES EARTH'S SPIN`** (4 words, yellow outlined house type inside the 16:9 centre band, clear of captions and `0–2 s` / `9–14 s`) — placed cleanly on `S02_moon` at **`2.70–4.85 s`** (`2.15 s` with `0.30 s` fades, `<= 4.0 s`), never crossing a scene cut or colliding with the boats on `S03_tide_in`.

---

## 4. Disposition & Next Step

- **`027_e1_earth_slowing_v01` (`e401d2bc6072`):** REJECTED for Ben's UAT watch (no watch card added; draft PR `#1541` remains unmerged and superseded by `v02`).
- **`J4324`:** Queued (`mini`, `assembly`, `027`, `edit`, `due: 2026-12-18T18:00:00Z`, £0 spend) to build `027_e1_earth_slowing_v02` reusing Chief-PASSED `e1_earth_vo_v01.wav` verbatim with the 5 fixes above, re-run all 7 gates, open a clean PR against `main`, and park for Chief Short PASS.
- **`J4316`:** Closed `done` once this ruling PR merges and `J4324` is recorded as the follow-up.
