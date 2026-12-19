# Tightened Script Draft v02: Quadrantids Dated-Event Short (2027-01-04)

- **Job:** `J6443` (`script`, following Acting Chief rejection of all 4 v01 VO takes in `J6434` / PR `#2132`, merged at `187f9066a4`, `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_VO_v01.md`)
- **Prepared by:** `macbook-2` (`2026-12-19`, UTC). **Draft only — NOT locked, NO self-lock, NO PASS, NO KEEP, NO merge.** Parked for non-author Chief lock review.
- **Spend & safety:** **£0 spend**, no TTS calls, no image/video generation, no Studio/YouTube/Buffer edits, zero media in git.
- **Source & lock basis (zero new unverified facts):**
  - Live facts verification: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_FACTS_v01.md` (PR `#2129`, `e8eef2ff7f`)
  - Claude quote check: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_CLAUDE_QUOTE_CHECK_v01.md` (`9f1bc77106`)
  - Footage clearance: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_FOOTAGE_v01.md` (PR `#2130`, `06206d0741`)
  - Non-VO locks carried forward unchanged: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_SCRIPT_LOCK_v01.md` (`J6432`)
  - Empirical `eleven_v3` VO failure evidence: `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_VO_v01.md` (PR `#2132`, `187f9066a4`) and Scribe word-timestamp JSONs on the NAS (`2027-01-04_quadrantids/02_Voiceover/v01/*_TIMING.json`)

---

## 1. Why v01 Failed & Algebraic Constraint

On the 46-word (`263`-char) v01 script, `Ben Orbit Narrator` (`eleven_v3`, `preset:legacy`, applied `{"stability": 0.5}`) read at **`1.89–2.21 w/s`** (`113–133 wpm`), not the `2.7 w/s` assumed in `J6432`:

| v01 Take | Format | Cut `D` (s) | Overall w/s | `"Earth"` `A` (s) | Share `A/D` | Post-answer `R = D - A` (s) | Pause after `"stream."` | Pause before `"because"` | Tail (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `t01` | single line | `23.28` | `1.98` | `16.90` | `72.59%` | `6.38` | `0.82 s` | `0.54 s` | `0.12` |
| `t02` | single line | `23.76` | `1.94` | `16.54` | `69.61%` | `7.22` | `1.40 s` | `0.58 s` | `0.24` |
| `t03` | 5 lines (`\n`) | `24.32` | `1.89` | `17.74` | `72.94%` | `6.58` | `1.18 s` | `0.48 s` | `0.26` |
| `t04` | single line | `20.80` | `2.21` | `14.46` | `69.52%` | `6.34` | `0.80 s` | `0.48 s` | `0.16` |

### Hard Algebraic Constraints
Simultaneously passing all four timing gates (`16.00 <= D <= 19.00 s`, `A <= 13.00 s`, `A / (A + R) >= 0.70`, `tail <= 0.60 s`) imposes two hard algebraic ceilings:

1. **Post-answer remainder ceiling:**
   $$R = D - A \le \frac{3}{7} A \le \frac{3}{7}(13.00) = \mathbf{5.57\text{ s}}$$
   In v01, L4's 13 words plus its full-stop pause (`0.80–1.40 s`) and `, because` comma pause (`0.48–0.58 s`) drove `R = 6.34–7.22 s`, making a simultaneous pass mathematically impossible even if Lines 1–2 were trimmed.
2. **Total cut duration ceiling:**
   $$D = A + R \le \frac{A}{0.70} \le \frac{13.00}{0.70} = \mathbf{18.57\text{ s}}$$
   The true simultaneous pass box is therefore **`16.00 <= D <= 18.57 s`**, **`A <= 13.00 s`**, **`R <= 5.57 s`**, **`A / D >= 70.0%`**, and **`tail <= 0.60 s`**.

### Punctuation Pause Findings from v01 Single-Line Takes (`t01`, `t02`, `t04`)
Direct inspection of the v01 Scribe word JSONs showed **`~5.8 s` of punctuation silence** in v01:
- Full stop `.`: **`0.80–1.40 s`** (mean `0.95 s`; `t01`: `1.02 / 1.18 / 0.82 s`, `t02`: `0.96 / 1.00 / 1.40 s`, `t04`: `0.80 / 0.54 / 0.80 s`)
- Question mark `?`: **`0.78–1.20 s`** (mean `1.01 s`)
- Colon `:`: **`0.40–0.60 s`** (mean `0.50 s`)
- Parenthetical / clause commas: **`0.20–0.42 s`**; comma right before `"because"` (`third, because`): **`0.48–0.58 s`** (mean `0.53 s`)
- Multi-line `\n` breaks (`t03`): pushed L1–L2 pause to `1.30 s` (`24.32 s` total). **v02 VO must be submitted as one single line with no `\n` breaks.**

---

## 2. Tightened Spoken Script v02 (37 Words, 213 Characters)

Read verbatim as **one continuous single-line passage** looping directly from `"because"` into `"Quadrantid"`:

> Quadrantid meteors peak for hours, not days. They streak in at forty kilometres a second, London to Paris in under nine seconds, but why so brief? Earth crosses a thin stream squarely so mark January third because

### Segment Breakdown & Empirical Calibration (Nominal `2.17 w/s`, `D = 17.07 s`)

| # | Segment | Words | v01 Words | Change from v01 | Nominal Window (`2.17 w/s`) |
|---|---|---:|---:|---|---|
| L1 | `Quadrantid meteors peak for hours, not days.` | 7 | 7 | Unchanged verbatim | `0.08–3.40 s` (+ `0.92 s` period breath) |
| L2 | `They streak in at forty kilometres a second, London to Paris in under nine seconds,` | 15 | 22 | Trimmed `-7` words (cut `, from one small asteroid,`, `that's`, colon & L2 period) | `4.32–9.79 s` (+ `0.28 s` comma breath) |
| L3 | `but why so brief?` | 4 | 4 | Joined smoothly after L2 comma (saves `~0.65 s` full-stop pause) | `10.07–11.22 s` (+ `0.98 s` question beat) |
| **Pre-answer total** | **L1 + L2 + L3** | **26** | **33** | **`-7` words, `-2` parenthetical commas, `-1` colon, `-1` full stop** | **`0.00–12.20 s`** (**`A = 12.20 s`**) |
| L4a (Answer) | `Earth crosses a thin stream squarely` | 6 | 7 | Matches NASA exact `"crosses"` + `"thin stream"` + `"perpendicular angle"`; **zero full stop** | **`12.20`**–`14.71 s` |
| L4b (Payoff + Loop) | `so mark January third because` | 5 | 6 | Tightened from `Look up on January third, because`; **zero mid-L4 stop, zero comma before `"because"`** | `14.79–16.90 s` (+ `0.17 s` tail → **`17.07 s`**) |
| **Post-answer total** | **L4a + L4b** | **11** | **13** | **`-2` words, `-1` full stop (`~1.0 s` saved), `-1` `, because` pause (`~0.5 s` saved)** | **`R = 4.87 s`** (**`A/D = 71.46%`**) |
| **Grand total** | **Full passage (`213` chars)** | **37** | **46** | **`-9` words (`-50` chars; up to 5 takes inside 1,200-char cap)** | **`D = 17.07 s`**, **`tail = 0.17 s`** |

### Spoken Locks, Pronunciation & Loop Verification
- **Word count & counts verified programmatically:** `37` whitespace-separated words (`26` pre-answer + `11` post-answer; pure word ratio `26/37 = 70.27%`), `213` characters.
- **Single `"Earth"` occurrence:** `"Earth"` appears **exactly once** in the entire script (word 27, the exact start of the answer), so Scribe's `answer_word = "Earth"` match is unambiguous.
- **Seamless causal loop:** `"...Earth crosses a thin stream squarely so mark January third because / Quadrantid meteors peak for hours, not days."`
  - Cause → action → loop reason is 100% logically valid ("mark January third *because* Quadrantid meteors peak for hours, not days"), and Line 1 stands cleanly alone as the opening sentence.
- **Pronunciation & VO direction (unchanged from `J6432`):**
  - **`KWOD-ran-tid`** (British; verified 4/4 in `J6434`).
  - **`"kilometres"`** (British `kih-LOM-ih-ters`).
  - **`"January third"`** verbatim — never `"January the third"`.
  - **Single-line text input only** (`vo_take.py --text` on one line, `preset:legacy`, no `\n` line breaks).
  - **Hard Scribe timing gate (unchanged — never padded, spliced, relabelled, or artificially sped up):** `16.0–19.0 s`, `"Earth"` start `<= 13.0 s` AND `>= 70.0%` of total cut runtime, `tail <= 0.6 s`, real `audio_input` listen before VO KEEP.

---

## 3. Factual & Creative Lock Audit (Zero New Unverified Facts)

Every spoken claim maps directly to facts already verified live in `2027-01-04_quadrantids_FACTS_v01.md` and `2027-01-04_quadrantids_CLAUDE_QUOTE_CHECK_v01.md`:

| Spoken v02 Phrase | Verified Source in `FACTS_v01` / `CLAUDE_QUOTE_CHECK_v01` | Status & Notes for Non-Author Chief Lock |
|---|---|---|
| `"Quadrantid meteors peak for hours, not days."` | NASA Science *Quadrantids* (`S2`): `"Most meteor showers have a two-day peak … The Quadrantids peak, on the other hand, is much shorter — only a few hours."` | **Unchanged verbatim** from v01. Preserves Anchor #1 & frame-0 caption `**HOURS**, NOT DAYS`. |
| `"They streak in at forty kilometres a second,"` | NASA (`S2`): `"25 miles (40.4 kilometers) per second"`, `"tiny pieces hit our atmosphere and burn up"`; IMO (`S1`): `V∞ = 41 km/s`; `FACTS_v01` §4B verified social alt `"Meteors streaking across a dark winter sky"`. | **Flagged for Chief lock:** Tightens v01 `"The grit, from one small asteroid, hits our air at forty kilometres a second:"`. Zero new facts/numbers. Dropping `"from one small asteroid"` from speech also improves visual-verbal honesty over `s02` (CC0 Perseid meteor footage; Perseids are cometary, while Description S5 still carries `2003 EH1`). |
| `"London to Paris in under nine seconds,"` | Own haversine arithmetic verified in `FACTS_v01` §3 Row 12 (`C1`): `343.56 km ÷ 40.4 km/s = 8.504 s` (`÷ 41.0 = 8.379 s`), both `< 9 s`. | **Verbatim** Anchor #2, backing `s03` DATA overlay `344 KM IN 8.5 S`. |
| `"but why so brief?"` | Rhetorical transition; no factual claim. | Smooth pivot replacing v01 `. So why so brief?` without implying speed causes brevity. |
| `"Earth crosses a thin stream squarely"` | NASA (`S2`): `"due to the shower's thin stream of particles and the fact that the Earth crosses the stream at a perpendicular angle"`; JPL SBDB `(196256) 2003 EH1` `i = 70.9°` (`FACTS_v01` §2 Fact Flag #2). | **Flagged for Chief lock:** Tightens v01 `"Earth cuts straight across the thin stream."` Uses NASA's exact verb `"crosses"` + exact `"thin stream"` + British `"squarely"` (at right angles / broadside), preserving Anchor #3 with answer starting on `"Earth"`. |
| `"so mark January third because"` | NASA (`S2`): `"Peak night: Jan 3-4, 2027"`; IMO (`S1`): `"Maximum: January 4, 03h25m UT"` (`22:25 EST` / `19:25 PST` on 3 Jan in North America; night of 3–4 Jan in UK/Europe; `FACTS_v01` §2 Fact Flag #1). | **Flagged for Chief lock:** Tightens v01 `"Look up on January third, because"`. Preserves verbatim `"January third"` and `"because"` loop (Anchor #4) while removing the v01 caveat about UK viewers looking out early on 3 Jan (`"mark"` = mark the date/peak night, backed by Title `Jan 3–4` and Description UTC split). |

---

## 4. Empirical Timing Model & `1.95–2.30 w/s` Sensitivity Analysis

### 4A. Exact v01 Single-Line Take-Twin Simulation (Word + Punctuation Model)
Calibrating each word duration and punctuation pause directly from the actual `eleven_v3` Scribe JSONs (`t01`, `t02`, `t04` — validated on 46-word v01 to within `0.12 s` / `0.5%` of observed single-line mean `22.61 s`), v02 removes 2 full-stop pauses (`~1.9 s`), 2 parenthetical commas (`~0.6 s`), 1 colon (`~0.5 s`), and 1 `, because` pause (`~0.5 s`). Because of that reduced pause load, **every single v01 single-line delivery profile automatically runs faster in effective `w/s` and passes all four gates simultaneously**:

| Simulated Delivery Profile (using exact v01 take word-speed & pause parameters) | Effective Pace (w/s) | Cut `D` (s) | Gate `16–19 s` | `"Earth"` `A` (s) | Gate `<= 13.0 s` | Post `R` (s) | Gate `<= 5.57 s` | Share `A/D` | Gate `>= 70%` | Overall |
|---|---:|---:|---|---:|---|---:|---|---:|---|---|
| `v01 t01-twin` (read v01 @ `1.98 w/s`) | `2.08` | `17.75` | PASS | `12.83` | PASS (`+0.17 s`) | `4.92` | PASS (`+0.65 s`) | `72.29%` | PASS (`+2.29 pp`) | **PASS** |
| `v01 t02-twin` (read v01 @ `1.94 w/s`) | `2.07` | `17.83` | PASS | `12.70` | PASS (`+0.30 s`) | `5.13` | PASS (`+0.44 s`) | `71.22%` | PASS (`+1.22 pp`) | **PASS** |
| `v01 t04-twin` (read v01 @ `2.21 w/s`) | `2.29` | `16.13` | PASS | `11.46` | PASS (`+1.54 s`) | `4.67` | PASS (`+0.90 s`) | `71.03%` | PASS (`+1.03 pp`) | **PASS** |
| `v01 mid-emp` (mean single-line) | **`2.17`** | **`17.07`** | **PASS** | **`12.20`** | **PASS (`+0.80 s`)** | **`4.87`** | **PASS (`+0.70 s`)** | **`71.46%`** | **PASS (`+1.46 pp`)** | **PASS** |
| `v01 mid-emp` + `0.25 s` breath before `"so"` | `2.15` | `17.24` | PASS | `12.20` | PASS (`+0.80 s`) | `5.04` | PASS (`+0.53 s`) | `70.77%` | PASS (`+0.77 pp`) | **PASS** |

*Result:* **5/5 empirical profiles PASS**, including twins of the slowest single-line v01 takes (`t01`, `t02`), the fastest (`t04`), and a conservative robustness test where `eleven_v3` inserts an unpunctuated `0.25 s` breath between `"squarely"` and `"so"`.

### 4B. Overall Pace Sensitivity Table (`1.95–2.30 w/s`, Empirical Time Share `71.46%`)

| Overall Pace `r` (w/s) | Cut `D = 37/r` (s) | Gate `16.0–19.0 s` | `"Earth"` `A` (s) | Gate `<= 13.0 s` | Post `R` (s) | Gate `<= 5.57 s` | Share `A/D` | Gate `>= 70.0%` | All Gates |
|---:|---:|---|---:|---|---:|---|---:|---|---|
| `1.95` | `18.97` | PASS | `13.56` | MISS (`+0.56 s`)* | `5.42` | PASS | `71.46%` | PASS | MISS (`A`)* |
| `2.00` | `18.50` | PASS | `13.22` | MISS (`+0.22 s`)* | `5.28` | PASS | `71.46%` | PASS | MISS (`A`)* |
| `2.04` | `18.14` | PASS | `12.96` | PASS (`+0.04 s`) | `5.18` | PASS | `71.46%` | PASS | **PASS** |
| **`2.05`** | **`18.05`** | **PASS** | **`12.90`** | **PASS (`+0.10 s`)** | **`5.15`** | **PASS** | **`71.46%`** | **PASS** | **PASS** |
| **`2.10`** | **`17.62`** | **PASS** | **`12.59`** | **PASS (`+0.41 s`)** | **`5.03`** | **PASS** | **`71.46%`** | **PASS** | **PASS** |
| **`2.15`** | **`17.21`** | **PASS** | **`12.30`** | **PASS (`+0.70 s`)** | **`4.91`** | **PASS** | **`71.46%`** | **PASS** | **PASS** |
| **`2.17` (nominal)** | **`17.07`** | **PASS** | **`12.20`** | **PASS (`+0.80 s`)** | **`4.87`** | **PASS** | **`71.46%`** | **PASS** | **PASS** |
| **`2.20`** | **`16.82`** | **PASS** | **`12.02`** | **PASS (`+0.98 s`)** | **`4.80`** | **PASS** | **`71.46%`** | **PASS** | **PASS** |
| `2.25` | `16.44` | PASS | `11.75` | PASS (`+1.25 s`) | `4.69` | PASS | `71.46%` | PASS | **PASS** |
| `2.30` | `16.09` | PASS | `11.50` | PASS (`+1.50 s`) | `4.59` | PASS | `71.46%` | PASS | **PASS** |

*Honest pace-floor note:* For any 37-word script, `r = 1.95 w/s` yields `D = 18.97 s`, which exceeds the hard algebraic ceiling `D <= 18.57 s` (`13.00 / 0.70`). The simultaneous four-gate pass band is **`2.04–2.31 w/s`** — covering **100%** of the empirical `2.05–2.20 w/s` target band AND extending cleanly to `2.30 w/s` without dropping below `16.0 s`. As Table 4A shows, because v02 strips four major pauses out of v01, even `t01`-like and `t02`-like deliveries (`1.94–1.98 w/s` on v01) naturally land inside `2.07–2.08 w/s` on v02 (`A = 12.70–12.83 s`, `D = 17.75–17.83 s`, `share = 71.22–72.29%`). Real Scribe word timestamps decide at VO; any failing take is re-read within the `1,200`-char cap (up to 5 takes at `213` chars each), never padded or sped up.

---

## 5. Updated Shot Timing Table (Empirical `2.05–2.20 w/s` Model; Every Shot `<= 4.0 s`)

All shots full-bleed `1080×1920` (zero pillarboxes, zero blurred bars, zero back-to-back code graphics). Actual cut timestamps lock to the approved v02 Scribe word timestamps at assembly; every shot remains **`<= 3.91 s`** (`<= 4.0 s`) even at the slow `2.05 w/s` edge (`D = 18.05 s`).

| Shot | Nominal Window (`2.17 w/s`, `17.07 s`) | Dur (s) | Window @ `2.05 w/s` (`18.05 s`) / Dur | Window @ `2.20 w/s` (`16.82 s`) / Dur | Spoken Words Under Shot | Picture Source & Mandatory Lock (`SCRIPT_LOCK_v01` unchanged) |
|---|---|---:|---|---|---|---|
| **`s01`** | `0.00–3.70 s` | `3.70` | `0.00–3.91 s` (`3.91 s`) | `0.00–3.64 s` (`3.64 s`) | `"Quadrantid meteors peak for hours, not days."` (`0.08–3.40 s`) | `J6433` Flow `Veo 3.1 - Lite` native 9:16 meteor sky clip (audio-stripped, non-maker KEEP required). **Frame-0 caption (`0.00–2.00 s`):** `**HOURS**, NOT DAYS` (yellow `#FFE000` on `HOURS`). |
| **`s02`** | `3.70–6.95 s` | `3.25` | `3.91–7.35 s` (`3.44 s`) | `3.64–6.85 s` (`3.21 s`) | `"They streak in at forty kilometres a second,"` (`4.32–6.92 s`) | Commons `File:Perseiden.Echtzeit.2020-08-12.webm` (CC0, Bautsch; `crop=608:1080:766:0` → `1080×1920`, `1.776×`; dark sky lifted cleanly for `polish_gate` and phone readability; trim `~2.75–6.00 s` so meteor 2 at source `5.2–5.8 s` streaks cleanly inside the shot). |
| **`s03`** | `6.95–9.85 s` | `2.90` | `7.35–10.41 s` (`3.07 s`) | `6.85–9.70 s` (`2.86 s`) | `"London to Paris in under nine seconds,"` (`7.20–9.79 s`) | Own `code_graphics.py` London–Paris scale graphic over real Blue Marble Earth (`NASA/GSFC/Reto Stöckli`) + the Short's **single teaching overlay** (`DATA` bar: `344 KM IN 8.5 S`, animated `7.05–9.70 s` inside the 16:9 centre band — **clear of `0–2 s` and finishes `0.15 s` before the title banner**). |
| **`s03b`** | `9.85–12.20 s` | `2.35` | `10.41–12.90 s` (`2.49 s`) | `9.70–12.02 s` (`2.32 s`) | `"but why so brief?"` (`10.07–11.22 s` + beat) | **Mandatory moving bridge** separating code graphics `s03` and `s04` (`studio/RULES.md`). Cleared NASA/ESA ISS orbital or night-Earth real moving clip (never `288_ISSMeteorGeminids`, never ESO Geminids, never within `10 s` of `s01`/`s02`/`s05`, native 9:16 crop `<= 2.35×` upscale, no burned-in text or logos). **Title banner (`9.85–11.60 s`, `1.75 s`):** sits inside the `9–14 s` house window, starts after `s03` `DATA` bar exits, and ends **`0.60 s` before `"Earth"` starts at `12.20 s`**. |
| **`s04`** | `12.20–14.75 s` | `2.55` | `12.90–15.59 s` (`2.70 s`) | `12.02–14.53 s` (`2.51 s`) | `"Earth crosses a thin stream squarely"` (`12.20–14.71 s`) | Own `code_graphics.py` 2003 EH1 stream-crossing orbit diagram (JPL SBDB true `i = 70.9°`) using **cleared real NASA SDO/SOHO Sun plate + real NASA Blue Marble Earth (`NASA/GSFC/Reto Stöckli`)**, never a flat Sun disc. Lifted dark-navy canvas above `polish_gate` near-black floor. **Unlabelled** so `s03` remains the Short's sole teaching overlay. |
| **`s05`** | `14.75–17.07 s` | `2.32` | `15.59–18.05 s` (`2.45 s`) | `14.53–16.82 s` (`2.29 s`) | `"so mark January third because"` + tail (`14.79–17.07 s`) | `J6433` Flow `Veo 3.1 - Lite` native 9:16 winter night-sky / meteor clip (distinct asset from `s01`, audio-stripped, non-maker KEEP required). **Hard cut back to `s01` frame 0** for seamless loop. |

### Overlay & Clearance Summary (Nominal `2.17 w/s`, Scales Proportionally with Locked Scribe Timestamps)
- **Frame-0 hook caption (`**HOURS**, NOT DAYS`):** `0.00–2.00 s` on `s01`.
- **`s03` single teaching overlay (`DATA` bar `344 KM IN 8.5 S`):** `7.05–9.70 s` inside the 16:9 centre band — `5.05 s` clear of `0–2 s` and `0.15 s` clear of the title banner.
- **Title banner (`Why Is the Quadrantid Peak So Short? Jan 3–4`):** `9.85–11.60 s` on `s03b` — inside the `9–14 s` house window, clear of `0–2 s`, clear of `s03` `DATA` bar, and finishes `0.60 s` before `"Earth"` starts (`12.20 s`). At build, anchor banner start to `s03b` cut-in (`>= 9.0 s`, after `s03` `DATA` bar exits) and banner end to `answer_start_s - 0.60 s`.
- **On-screen credit labels:** None (Shorts carry no corner credits; all credits go in the description).

---

## 6. Non-VO Locks Carried Forward Unchanged from `SCRIPT_LOCK_v01.md`

All calendar, picture, credit, disclosure, and packaging locks from `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_SCRIPT_LOCK_v01.md` remain in force unchanged:

- **Locked publish slot:** **Thursday 31 December 2026, 11:30 London (`2026-12-31T11:30:00Z`)** (`3 d 15 h 55 min` before IMO `2027-01-04 03:25 UTC` maximum; one Short per day).
- **Fallback slot:** **Tuesday 29 December 2026, 11:30 London (`2026-12-29T11:30:00Z`)** — used only if Thu 31 Dec is taken when the upload job checks live Studio.
- **Ben's watch deadline:** **Tuesday 29 December 2026** (cut reviewed and staged by Mon 28 Dec).
- **Rule 16 readout (7 Jan 2027):** PASS if 7-day views `>= 236` (2× October non-dated Short median, `J3299`/`J4005`) or FB/IG breakout via the Buffer mirror.
- **Picture & disclosure locks:**
  - `J6430` Flag #1 description geographic scope preserved verbatim below.
  - `J6430` Flag #2: real NASA SDO/SOHO Sun plate + real Blue Marble Earth in `s04` (no flat Sun disc).
  - `J6431` fix: real moving space / night-Earth `s03b` bridge between `s03` and `s04`.
  - `J6430` Flag #3: full `Credits:` for every cleared clip, honest AI disclosure line, and YouTube altered-content disclosure **ON** (`containsSyntheticMedia: true`).
- **Locked packaging (subject to independent review before upload):**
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

## 7. Parked for Non-Author Chief Lock Review

1. **Confirm v02 spoken wording & lock** (specifically the three tightened clauses verified against `FACTS_v01` in §3: `"They streak in at forty kilometres a second,"`, `"Earth crosses a thin stream squarely"`, and `"so mark January third because"`).
2. **Queue bounded v02 VO job (`vo`) on the Mac mini** after Chief lock (`213` chars/take, single-line text input, `preset:legacy`, `<= 1,000`–`1,200` char cap, `£0` cash, Scribe gates `16.0–19.0 s`, `"Earth"` `<= 13.0 s` & `>= 70.0%`, `tail <= 0.6 s`, real `audio_input` listen before VO KEEP).
3. **Hold downstream assembly (`J6439`)** until non-maker Flow (`J6433`) and v02 VO KEEP both PASS.
