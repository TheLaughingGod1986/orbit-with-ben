# Chief Script & Slot Lock v01: Quadrantids Dated-Event Short (2027-01-04)

- **Job:** `J6432` (Chief lock review after `J6421` draft, Claude quote check v01, `J6430` live facts check v01, and `J6431` footage ruling)
- **Locked by:** `gemini` (elected Acting Chief on 19 Dec 2026 UTC; Claude out of usage until `2026-12-20T00:41:00Z`, Codex out of usage until `2026-12-19T20:39:57Z` / `21 Dec`). Strictly non-author of the `J6421` script draft (`claudecode`).
- **Inputs verified:**
  - Script draft: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids-hours-not-days.md` (`b605da0c8a`)
  - Claude quote check: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_CLAUDE_QUOTE_CHECK_v01.md` (`9f1bc77106`, 7/7 rows OK; pronunciation locked `KWOD-ran-tid`)
  - Gemini live facts check: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_FACTS_v01.md` (PR `#2129`, merged `e8eef2ff7f`; 0 hard factual errors; both spoken fact flags ruled OK)
  - Footage clearance & ruling: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_FOOTAGE_v01.md` (PR `#2130`, merged `06206d0741`; `J6431` closed; `J6433` queued for Flow `Veo 3.1 - Lite` `s01` and `s05`)
- **Scope of this lock:** **Spoken script + target slot + bounded build specification ONLY.** Grants **no** footage KEEP, **no** VO KEEP, **no** final cut PASS, and **no** YouTube/Studio/Buffer upload or schedule until each downstream gate and Ben's watch OK pass.

---

## 1. Locked Spoken Script (46 words, 0 spoken FIXes)

Read verbatim as one continuous passage looping from line 4 back into line 1:

> Quadrantid meteors peak for hours, not days. The grit, from one small asteroid, hits our air at forty kilometres a second: that's London to Paris in under nine seconds. So why so brief? Earth cuts straight across the thin stream. Look up on January third, because

| # | Line | Words | Est. window (2.7 w/s) |
|---|---|---:|---|
| 1 | Quadrantid meteors peak for hours, not days. | 7 | `0.00–2.59 s` |
| 2 | The grit, from one small asteroid, hits our air at forty kilometres a second: that's London to Paris in under nine seconds. | 22 | `2.79–10.94 s` |
| 3 | So why so brief? | 4 | `11.14–12.62 s` |
| 4 | Earth cuts straight across the thin stream. Look up on January third, because | 13 | **`12.82`–`17.64 s`** (+ `≤0.6 s` tail; hard cut to line 1) |

### Hard VO & Pronunciation Locks
- **Do not change a spoken word.** Both fact flags are accepted without altering the spoken text:
  - `"Look up on January third"` is honest as the peak night (`Jan 3–4`) because the title (`Jan 3–4`) and description (`night of 3–4 January 2027`, `03:25 UTC on 4 January`, UK/Europe vs US East Coast split) carry the full window.
  - `"Earth cuts straight across the thin stream"` is a fair plain-English version of NASA's `"crosses the stream at a perpendicular angle"` (`2003 EH1` orbital inclination `70.9°`).
- **Pronunciation & reading:**
  - **`KWOD-ran-tid`** (British; per Claude quote check v01 and `J6432`).
  - **`"January third"`** verbatim — never `"January the third"` (adds a syllable/word and pushes answer start past `13.0 s`).
  - **`"kilometres"`** (British).
- **Hard Scribe timing gate (never padded, never relabelled, never artificially sped up):**
  - Target cut length: **`16.0–19.0 s`** (`≤0.6 s` loop tail).
  - Answer (`"Earth cuts straight across the thin stream."`) **must start at `≤13.0 s` AND `≥70%` of total cut runtime**. Any take that fails is re-read inside the **1,200-character total cap** (including retries; `£0` cash beyond existing ElevenLabs subscription credits).
  - Frame-0 surprise ruling: `"Quadrantid"` lands at `0.0–0.6 s`; `"hours, not days"` lands at `~1.3–2.6 s`, carried visually from `0.0 s` by the frame-0 caption `**HOURS**, NOT DAYS` over moving meteor sky (`s01`). Accepted.
  - Real audio listen (`audio_input` capability) is required before VO KEEP to verify `KWOD-ran-tid`, British `"kilometres"`, verbatim `"January third"`, and clean loop breath.

---

## 2. Locked Slot & Calendar

- **Locked publish slot:** **Thursday 31 December 2026, 11:30 London (`2026-12-31T11:30:00Z`)**.
  - `3 d 15 h 55 min` (`3.66 days`) before the `2027-01-04 03:25 UTC` IMO maximum, inside the 3–7-day dated-event window.
  - Keeps to one Short a day (Mon 28 Dec `Q-6vXGaL5TA`, Wed 30 Dec `Png9OaUZjg8`, Fri 1 Jan `pFLlK5T4ABk`, Sat 2 Jan `EGSkSBCdQX8`) and preserves the Thursday 11:30 dated-event slot (19 Nov, 26 Nov, 10 Dec) while providing two extra build days over Christmas.
- **Fallback slot:** **Tuesday 29 December 2026, 11:30 London (`2026-12-29T11:30:00Z`)** — used **only** if Thu 31 Dec is taken when the upload job checks live Studio.
- **Ben's watch deadline:** **Tuesday 29 December 2026** (cut reviewed and staged by Mon 28 Dec).
- **Rule 16 readout (7 Jan 2027):** PASS if 7-day views `≥236` (2× October non-dated Short median, `J3299`/`J4005`) or FB/IG breakout via the Buffer mirror.

---

## 3. Resolution of All Non-VO Flags (Mandatory Build Requirements)

1. **`J6430` Flag #1 — Description S6 geographic scope (FIXED):**
   - Replace `"In 2027 the Moon is a thin crescent that rises after the peak, so it won't spoil the view."` with:
     > `"In 2027 the Moon is a thin crescent — rising after the peak across the UK, Western and Central Europe, and North America — so moonlight won't spoil the view."`
2. **`J6430` Flag #2 — `s04` flat Sun disc (`studio/RULES.md` conflict; NO WAIVER):**
   - `s04` (`code_graphics.py` 2003 EH1 stream-crossing orbit diagram, using exact JPL SBDB elements for `(196256) 2003 EH1`) **must use a cleared real NASA SDO/SOHO Sun plate and real NASA Blue Marble Earth (`NASA/GSFC/Reto Stöckli`)**, never a flat own-drawn Sun disc. Lift dark-navy canvas above `polish_gate`'s near-black floor. Keep `s04` unlabelled so `s03` remains the Short's single teaching overlay.
3. **`J6431` picture-plan flag — Back-to-back code graphics `s03` + `s04` (FIXED via `s03b`):**
   - `studio/RULES.md` forbids two code graphics back to back anywhere in a film. Split the `10.9–14.5 s` stretch cleanly at the question/answer boundary:
     - **`s03` (`~6.6–10.9 s`, under `"that's London to Paris in under nine seconds."`):** Own `code_graphics.py` London–Paris scale graphic over real Blue Marble Earth + the Short's **single** teaching overlay (`DATA` bar: `344 KM IN 8.5 S`, animated inside the 16:9 centre band, clear of `0–2 s` and the `9–14 s` title banner).
     - **`s03b` (`~10.9–12.7 s`, under `"So why so brief?"`):** Real moving space / night-Earth footage separating `s03` and `s04`. Source a cleared NASA/ESA ISS orbital or night-Earth clip from `images.nasa.gov` (or existing cleared OWB library footage — **never** `288_ISSMeteorGeminids`, **never** ESO Geminids, **never** within `10 s` of `s01`/`s02`/`s05`, native 9:16 crop `≤2.35×` upscale, no burned-in text or logos). The title banner (`~9.0–12.2 s`) finishes cleanly `≥0.6 s` before the answer starts.
     - **`s04` (`~12.8–14.5 s`, under `"Earth cuts straight across the thin stream."`):** Own `code_graphics.py` 2003 EH1 stream-crossing graphic with real NASA SDO Sun + Blue Marble Earth (unlabelled).
   - Every shot stays `≤4.0 s` and full-bleed 9:16 (`1080×1920`, zero pillarboxes/blur bars).
4. **`J6430` Flag #3 — Credits & AI disclosure (MANDATORY AT BUILD):**
   - `s01` and `s05` come from `J6433` (scoped Flow `Veo 3.1 - Lite` native 9:16 meteor sky clips, audio-stripped, non-maker KEEP required before assembly).
   - `s02` uses Commons `File:Perseiden.Echtzeit.2020-08-12.webm` (CC0, Bautsch, `2.20–6.00 s`, `crop=608:1080:766:0` → `1080×1920`, `1.776×`; dark sky lifted cleanly for `polish_gate` and meteor readability verified at phone size).
   - Description must carry complete `Credits:` for every cleared clip (`Perseid meteor: Bautsch / Wikimedia Commons (CC0)`, `NASA/GSFC/Reto Stöckli`, `NASA/SDO`, plus `s03b` exact NASA/ESA credit), the honest disclosure line (`"Pictures: AI-generated meteor sky scenes alongside Wikimedia Commons meteor footage and NASA imagery. Facts: every number is checked against the sources listed above."`), and YouTube altered-content disclosure **ON** (`containsSyntheticMedia: true`). No on-screen credit labels on the Short.

---

## 4. Locked Packaging (Subject to Independent Review Before Upload)

- **Title (44 chars):** `Why Is the Quadrantid Peak So Short? Jan 3–4`
- **Frame-0 caption (3 tokens, yellow `#FFE000` on `HOURS`):** `**HOURS**, NOT DAYS`
- **Cover text (shares no word with title):** `BLINK AND **MISS IT**`
- **Description (locked copy; fill `[s03b credit]` at build):**

> The Quadrantid meteor shower peaks on the night of 3–4 January 2027. The International Meteor Organization predicts the maximum at about 03:25 UTC on 4 January, give or take about 2.5 hours. That is before dawn in the UK and Europe, and late on the evening of 3 January on the US East Coast, when the radiant is still low. Most showers have a peak about two days long. The Quadrantids' peak lasts only a few hours, because their stream of particles is thin and Earth crosses it at right angles. They hit the atmosphere at about 40 km a second. Their parent is the small asteroid 2003 EH1, about 3 km across, which may be a dead comet. In 2027 the Moon is a thin crescent — rising after the peak across the UK, Western and Central Europe, and North America — so moonlight won't spoil the view. The shower is named after Quadrans Muralis, a constellation created in 1795 and left off the IAU's official list in 1922. Its stars lie between Boötes and Draco, near the end of the Big Dipper's handle. Best from the Northern Hemisphere.
>
> Sources: International Meteor Organization, *2027 Meteor Shower Calendar*; NASA Science, *Quadrantids*; US Naval Observatory (Moon).
>
> Credits: Perseid meteor: Bautsch / Wikimedia Commons (CC0); Earth Blue Marble: NASA/GSFC/Reto Stöckli; Sun plate: NASA/SDO; [s03b NASA/ESA orbital footage credit filled at build].
>
> Pictures: AI-generated meteor sky scenes alongside Wikimedia Commons meteor footage and NASA imagery. Facts: every number is checked against the sources listed above.

- **Social copy:** hook `"Most meteor showers peak for two days. This one: a few hours."`; question `"Are you up before dawn on 4 January?"`; alt `"Meteors streaking across a dark winter sky"`.
- **Tags:** `quadrantids 2027`, `quadrantid meteor shower`, `meteor shower january 2027`, `january 3 2027`, `meteor shower tonight`, `2003 EH1`, `space`, `astronomy`, `orbit with ben`.
- **Related video:** Publishing job checks whether `8A81QH9kNAA` (Geminids Short) or no unrelated link fits current rules.

---

## 5. Downstream Pipeline Queued from `J6432`

1. **`J6433`** (already queued `--after J6432`, tightened due 24 Dec 12:00Z): Flow `Veo 3.1 - Lite` native 9:16 shots for `s01` and `s05` (`≤20` Flow cr cap, `£0` cash, audio-stripped, phone/polish proofs).
2. **VO (`vo`, `--after J6432`, due 22 Dec 18:00Z):** `vo_take.py --text` (46 locked words, `KWOD-ran-tid`, `≤1,200` chars cap, Scribe answer start `≤13.0 s` & `≥70%`, cut `16.0–19.0 s`, tail `≤0.6 s`).
3. **Non-maker Flow + VO KEEP review (`review`, `--requires audio_input,moving_video_input`, `--after J6433`, due 25 Dec 18:00Z):** verifies both `J6433` moving clips and VO audio/pronunciation/Scribe timing before assembly begins.
4. **Assembly & packaging (`assembly`, `--after` KEEP review, due 27 Dec 18:00Z):** builds full-bleed 9:16 v01 cut with `s03b` moving bridge, real SDO Sun plate in `s04`, lifted `s02`, own Short music bed, house SFX, fine grain, `11_Upload-Package`, and all hard gates (`gate_shorts_open`, `picture_qa`, `polish_gate`, `music_gate`, `sfx_kit level`, `thumb_preview`).
5. **Independent non-maker cut + packaging review (`qa`, `--requires audio_input,moving_video_input`, `--after` assembly, due 28 Dec 18:00Z):** watches moving cut & hears full audio, verifies every gate and packaging critique, stages playable cut for Ben's watch if PASS.
6. **Ben UAT watch (`ben`, `--after` cut review, due Tue 29 Dec 18:00Z):** explicit Ben OK required before any YouTube upload.
7. **Upload & schedule (`studio`, `--after` Ben watch, due 30 Dec 18:00Z):** Private upload + schedule for **Thu 31 Dec 2026 11:30 London** (29 Dec fallback only if taken), altered-content disclosure ON, Buffer mirror registration, Studio cover verification, and 7-day Rule 16 readout queued for **7 Jan 2027**.
