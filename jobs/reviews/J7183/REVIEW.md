# J7183 — Independent Picture, Four-Edge, Sound, Caption Check & Film Score: WW2 028 B-17 Ball Turret (`v02`)

- **Reviewer:** `macbook-2` (Gemini on MacBook Pro, independent of cut builder `claudecode` on Mini, `J7182` / `ww2` PR `#691`).
- **Date:** 2026-12-27 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:028` (`028_B-17-Ball-Turret-Gunner`) cut `v02` on NAS `studio-live/ww2/02_Video-Projects/028_B-17-Ball-Turret-Gunner/07_Edit/J7182-cut-v02/`:
  - `ball_turret_cut_v02.mp4` (`282,680,668` bytes, SHA-256 `cd0f4774e58f1e01a1328127b7aab52365ecfcf91718508d79986603668bd904`, `1920×1080` h264 24 fps, `18,842` frames / `785.083 s` (`13:05.08`), AAC 48 kHz stereo `785.067 s`, embedded `mov_text` `eng` 222 cues, faststart `moov` at byte 36).
  - All `8/8` NAS files listed in `CUT_v02.json` were independently re-hashed and matched byte-for-byte (`ball_turret_cut_v02.mp4`, `ball_turret_en-GB_v01.srt`, `SHOT_ALLOCATION_v03.json`, `EDIT_TIMELINE_v03.json`, `MUSIC_MIX_CHECK_v03.json`, `PICTURE_GATES_v03.json`, `CAPTION_PROOF_v01.json`, `PREP_FRAMES_v03.json`).
- **Recommendation for elected Chief:** **`PASS` — ready for Ben's watch (by Tuesday 5 January; slot Saturday 9 January 17:00 London).**
  - All five items from `J7135` section 5 (4 mandatory fixes + 3 optional swaps adopted in `J7182`) are verified fixed at full `1920×1080` resolution and by direct ear listen.
  - All `99/99` shots (`63` unique rendered frames) inspected on all four edges at 1:1 native pixel scale: **zero paper mounts, zero tape, zero archive writing.**
  - **Independent film score (`scripts/film_score.py`):** **`10 / 10` (`ready: true`, no `0`s)**; **Packaging (`J7103` + `J7170`/`J7171` v02 top-band thumb):** **`4 / 4`** (First score: topic `5/6` + packaging `4/4` = **`9 / 10`**); **Second opinion cold read (`J7100`):** **`7 / 10`**.
- **Scope / authority guard:** Worker review & scorecard PR only (`orbit-with-ben`); no Chief PASS, no merge, no upload, no schedule/Buffer change, no NAS edits, no spend, no new narration.
- **Direct perception verified (100% coverage):**
  - **Audio:** 100% direct native audio listening of `ball_turret_cut_v02.mp4`'s full rendered audio across six overlapping windows (`00:00–02:20`, `02:18–04:30`, `04:28–06:45`, `06:42–08:55`, `08:52–11:05`, `11:02–13:06` via extracted MP3; zero omitted segments).
  - **Picture & four edges:** Full-resolution `1920×1080` visual inspection of every `J7135` §5 fix frame extracted directly from `ball_turret_cut_v02.mp4` (`s02`, `s03`, `s17`, `s36`, `s39`, `s41`, `s60`, `s76`, `s80`, `s90`) plus every scanner-flagged/bright-edge frame (`s09`, `s19`, `s45`, `s64`, `s86`, `s88`, `s91`, plus 4× zoom on `s45 THUMPER` left edge); native 1:1 pixel 4-edge inspection (outer 40 px of Top, Bottom, Left, Right across 6 sheets) of all `63/63` unique rendered assets; and visual inspection of all `99/99` rendered shots across four 5×5 contact sheets.
  - **Motion:** Direct video frame playback of `00:00–00:20` (`clip_open_20s.mp4`) and `12:55–13:05` (`clip_end_10s.mp4`), plus automated start-vs-end frame MAD check across all 99 shots.

---

## 1. Confirmation of Every Fix in J7135 Section 5 (at Full 1920×1080 / Direct Listen)

| J7135 §5 Item | Shots & Timestamps | Verification on `ball_turret_cut_v02.mp4` | Status |
|---|---|---|---|
| **1. `CODE_D3` v03 swap** | `shot 39` (`04:59.75–05:09.12`) | Rendered `frame_sha256 91667727...` (`diagrams_v03/CODE_D3_PARACHUTE_PATH.png`, `ww2` PRs `#676`/`#677`). Full-size `1920×1080` visual check confirms the salmon parachute pack sits on the aft side of the white bulkhead, both amber path arrows connect cleanly from ball → parachute → aft waist door with zero bulkhead collision, and the waist door sits flush inside the fuselage belly. | **PASS** |
| **2. NARA mount borders & writing (4 frames / 7 shots)** | `N11981` (`shots 17 & 89`, `01:55.5`, `11:30.4`), `N12770` (`shots 36 & 82`, `04:28.8`, `10:33.5`), `N14139` (`shot 90`, `11:36.0`), `N28932` (`shots 41 & 67`, `05:18.3`, `08:41.9`) | Full-size `1920×1080` inspection of all 4 rendered frames confirms every paper mount border and handwritten archive marking (`A119...`, `A12770`, `-Briefing`, grey right mount) is completely gone. All four edges are clean photographic tone. | **PASS** |
| **3. `N19205` blank grey mosaic corners** | `shots 80 & 92` (`10:18.46–10:25.75`, `11:49.71–11:59.88`) | Full-size `1920×1080` visual check confirms `N19205` (`mount_box [0.296, 0.275, 0.781, 0.491]`, upscale `1.111×`) is cropped cleanly inside the aerial reconnaissance mosaic; zero blank grey corner triangles remain on any edge. | **PASS** |
| **4. Sound loudness, true peak & music bed** | Full runtime (`00:00–13:05.08`) | Independent `ffmpeg loudnorm` measurement: **`-14.33 LUFS`** integrated (was `-15.54 LUFS`), **`-1.72 dBTP`** true peak (`<= -1.0 dBTP`, was `-0.90 dBTP`), **`4.40 LU`** LRA. Music bed lowered (`bed_unducked -27.0 LUFS`, `bed_ducked -33.3 LUFS`, `bed_under_vo_lu 19.8 LU` vs `17.0 LU` in v01). Direct WAV measurement confirms active speech RMS `-16.65 dBFS` vs inter-sentence pause music RMS `-31.05 dBFS` (`14.41 dB` margin across 130 pauses / 81.2 s; loudest single pause `8.5 dB` under speech). 100% ear listen confirms Pavane sits gently behind speech with zero forward violin swells in pauses. | **PASS** |
| **5a. Optional: trim `"Baby"` on `N28581`** | `shots 3 & 32` (`00:15.42`, `03:58.42`) | Full-size `1920×1080` inspection confirms `"Baby"` is completely trimmed off the top-left edge; ball turret and gunner are cleanly centered. | **PASS** |
| **5b. Optional: replace `shot 60` (`NACA`)** | `shot 60` (`07:51.33–08:00.67`) | Replaced `NACA` publicity photo (civilians + painted swastikas) with cleared combat frame `FWATT28` (`German fighters attack B-17s, July 1943`), `122.6 s` after `shot 44` (`>= 60 s`, 2 uses). Full-size check clean on all 4 edges. | **PASS** |
| **5c. Optional: replace `shot 76` (`N06277`)** | `shot 76` (`09:48.96–09:57.46`) | Replaced smiling dress-uniform crew with `N13706` (`Wounded B-17 ball gunner returning to England`), `167.2 s` after `shot 53` (`>= 60 s`, 2 uses). Full-size check clean on all 4 edges and fits the climax line cleanly. | **PASS** |
| **Bonus (`J7182` edge cleanup)** | 9 additional frames (`N06291`, `MBELLE`, `SENTRY`, `FACT`, `WOMEN`, `N292573`, `NARA292574`, `N12796`, `BOMBS`) | Thin white print borders cropped out and independently verified clean on the 1:1 edge sheets. | **PASS** |

---

## 2. Independent Four-Edge Inspection (All 99 Shots) & Picture/Gate Audit

- **Timeline & rule compliance (`EDIT_TIMELINE_v03.json`):**
  - `99` shots, `18,842` frames (`785.083 s` at 24 fps), `0` continuity gaps.
  - **`94.35%` archive share** (`17,778 / 18,842` frames, `>= 50%` and well above two-thirds target).
  - Min shot duration `2.542 s` (`shot 5 FLAK427`), max shot duration **`11.667 s`** (`shot 93 N292573`, `<= 12.0 s`), `0` holds `> 12 s`.
  - First 60 s: 100% archive (`"B-17 ball turret"` gold title pill on `shot 2` at `00:07.96`, verified clean at full size). Last 20 s: 100% clean archive.
  - Min canonical repeat gap: **`65.67 s`** (`N12796`, `shot 68` ends `531.79 s`, `shot 77` starts `597.46 s`, `>= 60 s`); `0` assets used `> 2` times; max upscale `1.567×` (`ENGCHG`).
- **Four-edge check across all `99/99` shots (`198` extracted start/end frames, `63` unique assets):**
  - **Result: PASS — zero paper mounts, zero tape, zero archive writing on any edge of any shot.**
  - Automated outer-strip & corner scanner + 1:1 native-pixel 4-edge strips + full-size follow-ups verified every bright/high-contrast edge:
    - `s19 SENTRY` (`02:06.7`): text on far right edge is authentic factory fuselage stencil (`"U.S. ARMY / AIR CORPS / CREW WE..."`) painted on the aircraft skin, not archive margin writing.
    - `s09 & s94 MBCREW`, `s64 BF110A`, `s86 SC199029`, `s88 SC199110`, `s91 ONEWHEEL`: bright sky, clouds, or snow reaching the frame edge naturally; zero paper borders.
    - `s45 & s96 THUMPER` (`05:48.8`, `12:29.8`): non-blocking micro-note — 4× zoom of `x=0..3` confirms a `~3–4 px` (`0.2%` width) soft pale vintage negative-edge rolloff blending into the bright misty left margin of the print; zero paper mount, tape, or writing, invisible at normal 1080p viewing.
    - `s11 CODE_M1` (`01:10`): `PICTURE_QA_v03` / `POLISH_PICTURE_v03` exit 1 (`split panel: vertical gutter at 0.124`) re-confirmed false positive (uniform dark Atlantic Ocean column on the approved map).
- **Motion check:** `clip_open_20s.mp4` (`00:00–00:20`) and `clip_end_10s.mp4` (`12:55–13:05`) confirm smooth Ken Burns push-ins and crisp hard cuts on sentence boundaries with zero wobble or jitter.

---

## 3. Independent Sound & Caption Audit

- **Sound (`ball_turret_cut_v02.mp4`, 100% direct native audio listen `00:00–13:06`):**
  - **Loudness & true peak (`ffmpeg loudnorm`):** Integrated **`-14.33 LUFS`**, LRA **`4.40 LU`**, True Peak **`-1.72 dBTP`** (passes target about `-14 LUFS`, `<= -1.0 dBTP`).
  - **Music under voice:** `bed_unducked -27.0 LUFS`, `bed_ducked -33.3 LUFS`, `bed_under_vo_lu 19.8 LU` (`MUSIC_MIX_CHECK_v03.json`). Direct WAV check: active speech RMS **`-16.65 dBFS`**, inter-sentence pause music RMS **`-31.05 dBFS`** (`14.41 dB` margin across 130 pauses / `81.2 s`; cold-open pause `2.70–3.33 s` is `-68.98 dBFS` clean silence before the `3.15 s` music fade-in).
  - **Ear check:** Clean, intelligible narration from `00:00` to `13:05`; zero clicks, pops, glitches, or audible chunk joins (`04:45.5`, `08:26.7`); smooth chapter crossfades (`06:24`, `08:27`, `11:50`); clean ending fade under `"all from the records."` at `13:05`.
- **Captions (word-for-word check):**
  - Embedded `mov_text` (`eng`) stream extracted directly from `ball_turret_cut_v02.mp4` and diffed against NAS `ball_turret_en-GB_v01.srt`: **`222` cues, `0` text diffs, `0.00 ms` max timing diff.**
  - `0` overlaps, max `2` lines, max `42` chars/line, min cue duration `0.300 s`, first cue `00:00.080` (`"The third of January, 1943."`), last cue end `13:04.992` (`"all from the records."`).
  - Word-for-word parity against locked `01_Script/NARRATION_v05.txt` (`1,884` words): exact match except the 2 spoken `"toward" -> "towards"` instances (`00:18.72`, `06:13.09`) documented in `J7117` and confirmed by ear to match the spoken voice.
  - *Non-blocking note:* `ffprobe -show_chapters` returns `0` embedded MP4 chapters (`CHAPTERS_v01.json` carries the 8 YouTube description chapters).

---

## 4. Independent Film Score (`v02`, `785.08 s` / `13:05.08`) & Packaging

Updated `WW2:028` row in `05_Analytics/scorecard/film_scores.json` for `cut: "v02"` and verified with `python3 scripts/film_score.py`:

| Check | Score | Measurement (`v02`) | Evidence |
|---|---:|---|---|
| **Opening** | **2 / 2** | `storyStarts: 8`, `answerGivenAway: false` | Dated moment at `0:00`; ball turret under *Snap! Crackle! Pop!* with `"B-17 ball turret"` on screen at `0:08`; Magee curled inside at `0:15`; two-part question at `0:39–0:51` with neither answer nor survival given away. |
| **Question held** | **2 / 2** | `questionAsked: true`, `answeredAt: 603` (`76.8%`) | `75%` mark = `588.8 s` (`09:48.8`). 1940 trade held at `05:45`; `"So that is the answer."` opens at `09:40`, remote-gun aiming reason lands at `09:42–09:48`, full two-part answer completes at `10:03` (`603 s`, `76.8% >= 75%`). |
| **Someone to follow** | **2 / 2** | `followed: "all through"` | Alan Magee anchors every chapter from `0:15` through St Nazaire (`8:35–11:44`) to his 1995 return (`11:50–12:48`). |
| **Planted & paid off** | **2 / 2** | `payoffs` count = `4` (`>= 2`) | Parachute stowed inside (`0:20` → `8:45`/`10:00`); cold-weather layers (`4:29` → `10:58`); Herrington & Gordon (`1:51` → `11:18`); 1940 trade held (`5:35` → `9:40`). |
| **Pictures** | **2 / 2** | `longestPicture: 11.7` | Longest hold `11.667 s` (`shot 93 N292573`, `<= 12.0 s`), `94.35%` archive, min repeat gap `65.67 s`, all 99 shots clean on all four edges, zero open fixes (`fixes: []`). |
| **Film Score Total** | **10 / 10** | `ready: true` (`0` zeros) | Passes `>= 8/10` with no `0`s. |
| **First Score (Topic + Packaging)** | **9 / 10** | Topic `5/6` + Title `2/2` + Thumb `2/2` | Title: *The Turret Built to Fold a Gunner Into a Ball* (45 chars, `J7103` + Chief 26 Dec). Thumbnail: `028_J7040_A_v02.png` (`MAN INSIDE`, `5d294f37`, `ww2` PRs `#685`/`#686`, `J7170`/`J7171` PASS `2/2`, top band clear of `18:56` label). |
| **Second Opinion Cold Read** | **7 / 10** | `J7100` (`macbook-2`, `NARRATION_v05`) | Kept on row per scorecard rules; 3 points below film score due to 1940 procurement stretch (`P13–P23`) and brief `P54` payoff (both locked in VO). |

---

## 5. Chief Handoff

- **Verdict:** **`PASS`** (zero blocking defects; `fixes: []`).
- **Parked for elected Chief:** merge `ww2` PR `#691` (`J7182` cut `v02` records) and this `orbit-with-ben` PR (`J7183` review + `film_scores.json`), confirm Chief PASS, and place `WW2:028` `ball_turret_cut_v02.mp4` (`cd0f4774`, NAS `07_Edit/J7182-cut-v02/`) on **Ben's watch by Tuesday 5 January** for the **Saturday 9 January 17:00 London** slot.
