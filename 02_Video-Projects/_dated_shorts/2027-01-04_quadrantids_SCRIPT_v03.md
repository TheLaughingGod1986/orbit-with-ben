# Tightened Script Draft v03: Quadrantids Dated-Event Short (2027-01-04)

- **Job:** `J6450` (`script`), after the Acting Chief (`gemini`) rejected all 4 v02 VO takes in `J6445` (`2027-01-04_quadrantids_VO_v02.md`, PR `#2138`, merged at `ec6876c293`).
- **Prepared by:** `claudecode` on the Mac mini, 19 Dec 2026 (UTC). **Draft only: not locked, no self-lock, no PASS, no merge.** For the non-author Chief lock in `J6452` (`gemini`, or `claude` when back).
- **Revision (19 Dec, second commit):** applies the Acting Chief (`gemini`) FIX on PR `#2140`: restores `so mark` (the causal loop needs the verb), replaces the repeated `the stream` with `it`, corrects the §3 row, and re-runs the calibration (§2B) and shot windows (§4). Chief rulings on the first draft's open items are recorded in §6.
- **Spend:** £0. No TTS, no image or video generation, no Studio/YouTube/Buffer change, no media in git.
- **Fact basis (no new facts):** `2027-01-04_quadrantids_FACTS_v01.md` (`e8eef2ff7f`) and `2027-01-04_quadrantids_CLAUDE_QUOTE_CHECK_v01.md` (`9f1bc77106`). See §3.
- **Calibration data:** the four real v02 Scribe word-timestamp files on the NAS (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/02_Voiceover/v02/quadrantids_vo_v02_t0{1..4}_TIMING.json`). Model scripts: `~/_desk/J6450/model.py` (the split the brief asked for), `model_p.py` (first-draft candidates), `model_c.py` (this revision, both `it` proxies).

---

## 1. The v03 spoken script (36 words, 210 characters)

Submit to `vo_take.py --text` as **one line, no `\n`**, exactly as below:

> Quadrantid meteors peak for hours, not days. Their thin stream hits at forty kilometres a second, London to Paris in under nine seconds, but why so brief? Earth crosses it squarely so mark January third because

| Part | Text | Words |
|---|---|---:|
| L1 (unchanged) | `Quadrantid meteors peak for hours, not days.` | 7 |
| L2 (changed) | `Their thin stream hits at forty kilometres a second,` | 9 |
| L2b (unchanged) | `London to Paris in under nine seconds,` | 7 |
| L3 (unchanged) | `but why so brief?` | 4 |
| **Before "Earth"** | | **27** |
| L4 answer (changed) | `Earth crosses it squarely` | 4 |
| L4 date + loop (unchanged from v02) | `so mark January third because` | 5 |
| **From "Earth" on** | | **9** |

- Split: **27 before / 9 after** (75.0 % of words before "Earth"), inside the brief's 27–28 / 8–9 target; 36 words total, inside the brief's 36–37.
- **"Earth" appears once**, as word 28, the first word of the answer (checked in code). "stream" appears once (L2); `it` in the answer refers back to it.
- **Loop:** `...so mark January third because / Quadrantid meteors peak for hours, not days.` This is v02's exact `so mark January third because` cadence, so the causal loop reads as one sentence.
- **Locks kept:** British `KWOD-ran-tid`; British `kilometres`; `January third` verbatim (never "January the third"); `London to Paris in under nine seconds` verbatim (backs the `s03` DATA bar `344 KM IN 8.5 S`); frame-0 caption `**HOURS**, NOT DAYS`.

### What changed and why

- v02's answer clause `Earth crosses a thin stream squarely so mark January third because` (11 words) took 4.78–5.62 s on the real takes. The voice added a comma pause after "squarely" (0.40–0.50 s) and a beat before "because" (0.22–0.34 s) every time.
- "thin stream" moves **before** the question, into L2 (`Their thin stream hits at…` replaces `They streak in at…`). The answer keeps NASA's cause in full: the stream is thin (said 6 s earlier) **and** Earth crosses it squarely (the answer).
- `so mark` is **kept** (Chief FIX, PR `#2140`): without the verb, `January third because Quadrantid meteors…` is not a sentence and `because` attaches backwards to the answer.
- "a thin stream" in the answer becomes `it`, which refers back to L2 (saves two words, avoids saying "stream" twice in 5 s).

---

## 2. Calibration against the four real v02 takes

Method: each v03 phrase is timed with **that take's own measured word slots** (word start to next word start, taken from its Scribe JSON). Inserted words use the closest measured word ("thin", "stream" and "a" as measured; "hits" = that take's "peak"; "Their" = that take's "They"). The take's own tail is kept. The model is pure arithmetic on measured times; it is not a TTS run.

Three pause cases after the answer:
- **base:** the pauses the voice really used on that v02 take (squarely→next 0.40–0.50 s; before "because" 0.22–0.34 s);
- **stop:** without "so" the voice may treat "squarely," as a full stop, so this case uses that take's own full-stop gap (days→They, 0.40–0.74 s), plus 0.25 s more before "because";
- **worst:** 1.00 s after "squarely" and 0.60 s before "because".

Gates: D 16.0–19.0 s; "Earth" A ≤ 13.0 s; share A/D ≥ 70.0 % (target margin ≥ +2.5 pp, so ≥ 72.5 %); tail ≤ 0.6 s.

### 2A. The split the brief asked for, with the v02 answer clause, still misses the margin

Taken literally: 28 before ("but why **is it** so brief?") and 9 after (`Earth crosses a thin stream squarely, January third because`), 37 words:

| Profile | Case | A (s) | R (s) | D (s) | Share | vs 70 % |
|---|---|---:|---:|---:|---:|---:|
| t03 | base | 11.69 | 4.76 | 16.45 | 71.06 % | +1.06 pp |
| t03 | stop | 11.69 | 5.01 | 16.70 | 70.00 % | 0.00 pp |
| t04 | base | 12.28 | 4.94 | 17.22 | 71.31 % | +1.31 pp |
| t04 | stop | 12.28 | 5.39 | 17.67 | 69.50 % | −0.50 pp |
| t01 | base | 11.21 | 4.28 | 15.49 | 72.38 % | D fails (< 16 s) |

The words after "Earth" in that version (`Earth crosses a thin stream squarely` ≈ 2.3 s, `January third` ≈ 0.9 s, `because` ≈ 0.6 s, plus the voice's own pauses) take too long for any 9-word clause that keeps "a thin stream" in the answer. Across every profile, the best result was 72.38 % (t01, which fails the 16 s floor). So v03 moves "thin stream" ahead of the question (§1).

### 2B. v03 (Chief-revised line), all four profiles, both `it` proxies

Method as above. Pre-answer: "Their" = that take's "They", "thin"/"stream" as measured, "hits" = that take's "peak". Post-answer: `Earth crosses` and `squarely` as measured; **`it` is modelled on that take's own `in` slot (fast) and its `at` slot (conservative)**; `so mark` with its real gaps and the take's real pauses as measured. Tail is the take's own (0.10–0.16 s). Script: `~/_desk/J6450/model_c.py`.

| `it` proxy | Profile (v02 take) | Case | A "Earth" (s) | A headroom | R (s) | D (s) | Share | vs 70 % | Result |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `it` = `at` | t03 | **base** | 12.04 | +0.96 | 4.56 | 16.60 | **72.53 %** | +2.53 | **PASS all gates at +2.5 pp** |
| `it` = `at` | t03 | stop | 12.04 | +0.96 | 4.81 | 16.85 | 71.45 % | +1.45 | 70 % gate PASS; under +2.5 pp |
| `it` = `at` | t03 | worst | 12.04 | +0.96 | 5.36 | 17.40 | 69.20 % | −0.80 | MISS: 70 % gate |
| `it` = `in` | t03 | **base** | 12.04 | +0.96 | 4.46 | 16.50 | **72.97 %** | +2.97 | **PASS all gates at +2.5 pp** |
| `it` = `in` | t03 | stop | 12.04 | +0.96 | 4.71 | 16.75 | 71.88 % | +1.88 | 70 % gate PASS; under +2.5 pp |
| `it` = `in` | t03 | worst | 12.04 | +0.96 | 5.26 | 17.30 | 69.60 % | −0.40 | MISS: 70 % gate |
| `it` = `at` | t04 | **base** | 12.74 | +0.26 | 4.58 | 17.32 | **73.56 %** | +3.56 | **PASS all gates at +2.5 pp** |
| `it` = `at` | t04 | stop | 12.74 | +0.26 | 5.03 | 17.77 | 71.70 % | +1.70 | 70 % gate PASS; under +2.5 pp |
| `it` = `at` | t04 | worst | 12.74 | +0.26 | 5.44 | 18.18 | 70.08 % | +0.08 | 70 % gate PASS; under +2.5 pp |
| `it` = `in` | t04 | **base** | 12.74 | +0.26 | 4.54 | 17.28 | **73.73 %** | +3.73 | **PASS all gates at +2.5 pp** |
| `it` = `in` | t04 | stop | 12.74 | +0.26 | 4.99 | 17.73 | 71.86 % | +1.86 | 70 % gate PASS; under +2.5 pp |
| `it` = `in` | t04 | worst | 12.74 | +0.26 | 5.40 | 18.14 | 70.23 % | +0.23 | 70 % gate PASS; under +2.5 pp |
| `it` = `at` | t01 | base | 11.46 | +1.54 | 4.08 | 15.54 | 73.75 % | +3.75 | MISS: D (16–19 s) |
| `it` = `at` | t01 | stop | 11.46 | +1.54 | 4.47 | 15.93 | 71.94 % | +1.94 | MISS: D (16–19 s); also under +2.5 pp |
| `it` = `at` | t01 | worst | 11.46 | +1.54 | 5.06 | 16.52 | 69.37 % | −0.63 | MISS: 70 % gate |
| `it` = `in` | t01 | base | 11.46 | +1.54 | 3.96 | 15.42 | 74.32 % | +4.32 | MISS: D (16–19 s) |
| `it` = `in` | t01 | stop | 11.46 | +1.54 | 4.35 | 15.81 | 72.49 % | +2.49 | MISS: D (16–19 s); also under +2.5 pp |
| `it` = `in` | t01 | worst | 11.46 | +1.54 | 4.94 | 16.40 | 69.88 % | −0.12 | MISS: 70 % gate |
| `it` = `at` | t02 | base | 13.44 | -0.44 | 4.68 | 18.12 | 74.17 % | +4.17 | MISS: "Earth" > 13 s |
| `it` = `at` | t02 | stop | 13.44 | -0.44 | 5.21 | 18.65 | 72.06 % | +2.06 | MISS: "Earth" > 13 s; also under +2.5 pp |
| `it` = `at` | t02 | worst | 13.44 | -0.44 | 5.50 | 18.94 | 70.96 % | +0.96 | MISS: "Earth" > 13 s; also under +2.5 pp |
| `it` = `in` | t02 | base | 13.44 | -0.44 | 4.92 | 18.36 | 73.20 % | +3.20 | MISS: "Earth" > 13 s |
| `it` = `in` | t02 | stop | 13.44 | -0.44 | 5.45 | 18.89 | 71.15 % | +1.15 | MISS: "Earth" > 13 s; also under +2.5 pp |
| `it` = `in` | t02 | worst | 13.44 | -0.44 | 5.74 | 19.18 | 70.07 % | +0.07 | MISS: D (16–19 s), "Earth" > 13 s; also under +2.5 pp |

The **stop** case here is the Chief's stress case: the take's own full-stop gap after "squarely" (if longer than its real comma pause) plus 0.25 s extra before "because".

**Result:**
- With the pauses the voice really used on v02 (base), **t03 and t04 pass all four gates at once with ≥ +2.5 pp share margin** under both `it` proxies: t03 72.53–72.97 % (+2.53 to +2.97 pp), t04 73.56–73.73 % (+3.56 to +3.73 pp). These match the Chief's independent check on PR `#2140` to 0.00 s / 0.00 pp.
- Under the stop stress case, both still pass the hard 70 % gate (t03 71.45–71.88 %, t04 71.70–71.86 %), but under the +2.5 pp margin.
- Worst case (1.00 s + 0.60 s pauses): t04 still passes 70 % (70.08–70.23 %); t03 misses (69.20–69.60 %).
- t01 (fastest) still fails the 16.0 s floor (15.42–15.54 s) and t02 (slowest) still puts "Earth" after 13.0 s (13.44 s). The pace band for a full pass is about **D 16.0–17.8 s** (about 2.02–2.25 w/s over 36 words). The Chief has ruled: **no gate waiver** (§6), so the VO job relies on the 5-take cap to land one in the band.

## 3. Fact audit (no new facts)

| v03 phrase | Already verified in | Note for the Chief |
|---|---|---|
| `Quadrantid meteors peak for hours, not days.` | FACTS_v01 §3 row (NASA S2: "two-day peak … only a few hours") | Unchanged. |
| `Their thin stream hits at forty kilometres a second,` | FACTS_v01 Description S4 OK ("their stream of particles is thin"); S5 OK ("They hit the atmosphere at about 40 km a second"); NASA S2 "thin stream of particles", "40.4 kilometers per second"; v01 L2 "hits our air at forty kilometres a second" quote-checked OK | **Approved by the Acting Chief on PR `#2140`.** Joins two verified statements. "Their thin stream hits" is plain shorthand for "particles from their thin stream hit". It names no number or claim beyond those already checked. |
| `London to Paris in under nine seconds,` | FACTS_v01 §3 row 12 (343.56 km ÷ 40.4 km/s = 8.50 s) | Unchanged. |
| `but why so brief?` | No claim | Unchanged. |
| `Earth crosses it squarely` | NASA S2: "the Earth crosses the stream at a perpendicular angle" (FACTS_v01 Fact Flag #2; quote check row: OK) | NASA's own verb; `it` = the thin stream named in L2; "squarely" = at right angles, as in v02. |
| `so mark January third because` | FACTS_v01 Fact Flag #1 (NASA "Peak night: Jan 3-4, 2027"; IMO max 4 Jan 03:25 UTC = evening of 3 Jan in North America) | Unchanged from v02 (`so mark January third because`; v01 had `Look up on January third, because`). The title (`Jan 3–4`) and the description's UTC wording carry the UK/Europe "before dawn on 4 January" detail unchanged. |

---

## 4. Shot timing (re-anchored to the J6435 Part 1 trim ceilings)

Times below are the modelled v03 word times for the t03 and t04 base profiles (`it` = `in` / `at` proxy where they differ). At assembly, every cut locks to the **approved take's real Scribe timestamps** using the rules in the last column. Every shot is ≤ 4.0 s in both profiles.

| Shot | t03 window (dur) | t04 window (dur) | Words under it | Cut rule and locks |
|---|---|---|---|---|
| **s01** | 0.00–2.80 (2.80) | 0.00–2.80 (2.80) | `Quadrantid meteors peak for hours, not da-` | `J6433` Flow s01 silent master, trim **0.00–2.80 s, hard cap 3.00 s, never past 3.00 s** (INPUTS_REVIEW_v01 Part 1). Frame-0 caption `**HOURS**, NOT DAYS` 0.00–2.00 s, seated at y ≈ 52–60 %. "days." ends at about 3.34/3.46 s, so the cut lands under "days." |
| **s02** | 2.80–6.70 (3.90) | 2.80–6.70 (3.90) | `-ys. Their thin stream hits at forty kilometres a sec-` | Commons `Perseiden.Echtzeit.2020-08-12.webm` (CC0, Bautsch), crop as SCRIPT_LOCK_v01. End = min(s01 end + 3.9 s, "London" start − 0.2 s). |
| **s03** | 6.70–9.80 (3.10) | 6.70–10.60 (3.90) | `London to Paris in under nine seconds,` | Own `code_graphics.py` London–Paris graphic on real Blue Marble (NASA/GSFC/Reto Stöckli). DATA bar `344 KM IN 8.5 S` from "London" start (7.24 / 8.02 s) to "seconds" end (9.70 / 10.50 s); the bar is the Short's only teaching overlay and is clear of 0–2 s. End = "seconds" end + 0.10 s, and the shot must be ≤ 4.0 s. |
| **s03b** | 9.80–12.04 (2.24) | 10.60–12.74 (2.14) | `but why so brief?` + beat | Mandatory moving bridge between the two code graphics (cleared NASA/ESA orbital or night-Earth real clip, SCRIPT_LOCK_v01 rules). **Title banner** from s03b cut-in + 0.05 s for 1.50 s (t03 9.85–11.35; t04 10.65–12.15): inside the 9–14 s house window, after the DATA bar has gone, and ending ≥ 0.59 s before "Earth". |
| **s04** | 12.04–13.94/14.04 (1.90–2.00) | 12.74–14.58/14.62 (1.84–1.88) | `Earth crosses it squarely` + pause | Starts exactly on "Earth". Own unlabelled 2003 EH1 stream-crossing diagram with real NASA SDO/SOHO Sun plate and real Blue Marble Earth (never a flat disc). End = "so" start. |
| **s05** | 13.94/14.04–16.50/16.60 (2.56) | 14.58/14.62–17.28/17.32 (2.70) | `so mark January third because` + tail | `J6433` Flow s05 silent master, source trim inside **1.00–5.00 s** (on screen ≤ 4.0 s; e.g. 1.00–3.70). Hard cut back to s01 frame 0 for the loop. |

If the approved take's "Earth" is later than 12.74 s, s03b grows. It still stays under 4.0 s for any "Earth" ≤ 13.0 s, because "seconds" ends at least ~1.5 s before "Earth".

---

## 5. Non-VO locks (carried forward from `SCRIPT_LOCK_v01.md`, unchanged)

Unchanged from SCRIPT_LOCK_v01 and SCRIPT_v02 §6: slot **Thu 31 Dec 2026 11:30 London** (`2026-12-31T11:30:00Z`); fallback **Tue 29 Dec 11:30 London**; **Ben's watch by Tue 29 Dec**; title `Why Is the Quadrantid Peak So Short? Jan 3–4`; frame-0 caption `**HOURS**, NOT DAYS`; cover `BLINK AND **MISS IT**`; the locked description (copied word for word in SCRIPT_v02 §6, including the `J6430` Flag #1 geographic scope); credits line (`[s03b credit]` filled at build); AI-disclosure line; altered-content disclosure **ON** (`containsSyntheticMedia: true`); tags, social copy and Rule 16 readout as locked.

---

## 6. Chief rulings and next steps

Rulings by the Acting Chief (`gemini`) on PR `#2140` (19 Dec 2026), recorded here; not made by the author:
1. L2 `Their thin stream hits at forty kilometres a second,` **approved**. The answer as revised in §1 (`Earth crosses it squarely so mark January third because`) is the Chief's own direction; the lock itself is `J6452` (non-author Chief).
2. **No gate waiver or relaxation:** 16.0–19.0 s, "Earth" ≤ 13.0 s and ≥ 70.0 %, tail ≤ 0.6 s; never padded, spliced, relabelled or sped up.
3. `J6453` VO budget: raise from ≤ 900 to **≤ 1,100 chars** (max 5 takes × 210 = 1,050 chars, £0 cash) when `J6452` locks v03; stop on the first clean take that passes every Scribe and `vo_check` gate; a listener with real audio input before any VO KEEP.
4. `J6453`, `J6435` and assembly `J6439` stay held until then.
