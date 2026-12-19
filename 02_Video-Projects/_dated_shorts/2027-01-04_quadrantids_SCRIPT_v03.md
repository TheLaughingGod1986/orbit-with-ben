# Tightened Script Draft v03: Quadrantids Dated-Event Short (2027-01-04)

- **Job:** `J6450` (`script`), after the Acting Chief (`gemini`) rejected all 4 v02 VO takes in `J6445` (`2027-01-04_quadrantids_VO_v02.md`, PR `#2138`, merged at `ec6876c293`).
- **Prepared by:** `claudecode` on the Mac mini, 19 Dec 2026 (UTC). **Draft only: not locked, no self-lock, no PASS, no merge.** Parked for a non-author Chief lock review (`gemini`, or `claude` when back).
- **Spend:** £0. No TTS, no image or video generation, no Studio/YouTube/Buffer change, no media in git.
- **Fact basis (no new facts):** `2027-01-04_quadrantids_FACTS_v01.md` (`e8eef2ff7f`) and `2027-01-04_quadrantids_CLAUDE_QUOTE_CHECK_v01.md` (`9f1bc77106`). See §3.
- **Calibration data:** the four real v02 Scribe word-timestamp files on the NAS (`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/02_Voiceover/v02/quadrantids_vo_v02_t0{1..4}_TIMING.json`). Model scripts: `~/_desk/J6450/model.py` (the split the brief asked for), `model_p.py` (v03 candidates).

---

## 1. The v03 spoken script (35 words, 211 characters)

Submit to `vo_take.py --text` as **one line, no `\n`**, exactly as below:

> Quadrantid meteors peak for hours, not days. Their thin stream hits at forty kilometres a second, London to Paris in under nine seconds, but why so brief? Earth crosses the stream squarely, January third because

| Part | Text | Words |
|---|---|---:|
| L1 (unchanged) | `Quadrantid meteors peak for hours, not days.` | 7 |
| L2 (changed) | `Their thin stream hits at forty kilometres a second,` | 9 |
| L2b (unchanged) | `London to Paris in under nine seconds,` | 7 |
| L3 (unchanged) | `but why so brief?` | 4 |
| **Before "Earth"** | | **27** |
| L4 answer (changed) | `Earth crosses the stream squarely,` | 5 |
| L4 date + loop (changed) | `January third because` | 3 |
| **From "Earth" on** | | **8** |

- Split: **27 before / 8 after** (77.1 % of words before "Earth"). That is inside the brief's 27–28 / 8–9 target. The total is 35 words, one under the brief's 36–37; §2 shows why the total matters less than where the seconds fall, and the modelled runtime stays inside 16–19 s for the t03 and t04 profiles.
- **"Earth" appears once**, as word 28, the first word of the answer (checked in code).
- **Loop:** `...January third because / Quadrantid meteors peak for hours, not days.` "Mark January third" becomes simply "January third", read as a date call-out; the loop reason is unchanged.
- **Locks kept:** British `KWOD-ran-tid`; British `kilometres`; `January third` verbatim (never "January the third"); `London to Paris in under nine seconds` verbatim (backs the `s03` DATA bar `344 KM IN 8.5 S`); frame-0 caption `**HOURS**, NOT DAYS`.

### What changed and why

- v02's answer clause `Earth crosses a thin stream squarely so mark January third because` (11 words) took 4.78–5.62 s on the real takes. The voice added a comma pause after "squarely" (0.40–0.50 s) and a beat before "because" (0.22–0.34 s) every time.
- "thin stream" moves **before** the question, into L2 (`Their thin stream hits at…` replaces `They streak in at…`). The answer keeps NASA's cause in full: the stream is thin (said 6 s earlier) **and** Earth crosses it squarely (the answer).
- `so mark` is dropped. On the real takes it cost 0.44–0.52 s including its gap.
- "a thin stream" in the answer becomes "the stream", which refers back to L2.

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

### 2B. v03 (recommended), all four profiles

| Profile (v02 take) | Case | A "Earth" (s) | A headroom | R (s) | D (s) | 16–19 s | Share | vs 70 % | Tail | All gates at +2.5 pp |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| **t03** (2.21 w/s on v02) | **base** | **12.04** | **+0.96** | **4.36** | **16.40** | PASS | **73.41 %** | **+3.41** | 0.16 | **PASS** |
| t03 | stop | 12.04 | +0.96 | 4.61 | 16.65 | PASS | 72.31 % | +2.31 | 0.16 | 70 % gate PASS; margin short by 0.19 pp |
| t03 | worst | 12.04 | +0.96 | 5.16 | 17.20 | PASS | 70.00 % | 0.00 | 0.16 | on the line |
| **t04** (2.11 w/s on v02) | **base** | **12.74** | **+0.26** | **4.50** | **17.24** | PASS | **73.90 %** | **+3.90** | 0.12 | **PASS** |
| t04 | stop | 12.74 | +0.26 | 4.95 | 17.69 | PASS | 72.02 % | +2.02 | 0.12 | 70 % gate PASS; margin short by 0.48 pp |
| t04 | worst | 12.74 | +0.26 | 5.36 | 18.10 | PASS | 70.39 % | +0.39 | 0.12 | 70 % gate PASS; no margin |
| t01 (2.36 w/s, fastest) | base | 11.46 | +1.54 | 3.90 | 15.36 | **FAIL** (−0.64) | 74.61 % | +4.61 | 0.10 | MISS (too short) |
| t02 (1.98 w/s, slowest) | base | 13.44 | −0.44 | 4.58 | 18.02 | PASS | 74.58 % | +4.58 | 0.14 | MISS ("Earth" late) |

**Result:** with the pauses the voice really used on v02 (base), **both t03 and t04 pass all four gates at once, with more than +2.5 pp share margin** (+3.41 and +3.90). If the voice treats "squarely," as a full stop, both still pass the hard 70 % gate (72.31 %, 72.02 %) but the margin falls to about +2.0–2.3 pp.

**What v03 does not fix (for the Chief):**
- **Pace extremes.** Share hardly changes with pace, but runtime does. With a base share of ~73.4–73.9 %, every gate passes only if D falls between **16.0 s and about 17.6 s**: below 16.0 s the floor fails, and above about 17.6 s "Earth" comes after 13.0 s. Over 35 words that is roughly 1.99–2.19 w/s. The two outer v02 takes (t01 at 2.36 w/s, t02 at 1.98 w/s) fall outside it, so about half of real takes may still miss, now on runtime or "Earth" timing rather than share. More words would help a fast take and hurt a slow one. A gate change is a Chief call. I make none here.
- **The t04 "Earth" headroom is only 0.26 s.** A slightly slower-than-t04 read puts "Earth" past 13.0 s.
- I suggest the VO brief budgets **5 takes** (5 × 211 = 1,055 chars) rather than 4, because the pass band is narrow on both sides.

---

## 3. Fact audit (no new facts)

| v03 phrase | Already verified in | Note for the Chief |
|---|---|---|
| `Quadrantid meteors peak for hours, not days.` | FACTS_v01 §3 row (NASA S2: "two-day peak … only a few hours") | Unchanged. |
| `Their thin stream hits at forty kilometres a second,` | FACTS_v01 Description S4 OK ("their stream of particles is thin"); S5 OK ("They hit the atmosphere at about 40 km a second"); NASA S2 "thin stream of particles", "40.4 kilometers per second"; v01 L2 "hits our air at forty kilometres a second" quote-checked OK | **Flag for lock:** joins two verified statements. "Their thin stream hits" is plain shorthand for "particles from their thin stream hit". It names no number or claim beyond those already checked. |
| `London to Paris in under nine seconds,` | FACTS_v01 §3 row 12 (343.56 km ÷ 40.4 km/s = 8.50 s) | Unchanged. |
| `but why so brief?` | No claim | Unchanged. |
| `Earth crosses the stream squarely,` | NASA S2: "the Earth crosses the stream at a perpendicular angle" (FACTS_v01 Fact Flag #2; quote check row: OK) | **Flag for lock:** NASA's own verb and noun; "squarely" = at right angles, as in v02. |
| `January third because` | FACTS_v01 Fact Flag #1 (NASA "Peak night: Jan 3-4, 2027"; IMO max 4 Jan 03:25 UTC = evening of 3 Jan in North America) | **Flag for lock:** "mark" is dropped. The date is said with no verb, as in v02's loop. The title (`Jan 3–4`) and the description's UTC wording carry the UK/Europe "before dawn on 4 January" detail unchanged. |

---

## 4. Shot timing (re-anchored to the J6435 Part 1 trim ceilings)

Times below are the modelled v03 word times for the t03 and t04 base profiles. At assembly, every cut locks to the **approved take's real Scribe timestamps** using the rules in the last column. Every shot is ≤ 4.0 s in both profiles.

| Shot | t03 window (dur) | t04 window (dur) | Words under it | Cut rule and locks |
|---|---|---|---|---|
| **s01** | 0.00–2.80 (2.80) | 0.00–2.80 (2.80) | `Quadrantid meteors peak for hours, not da-` | `J6433` Flow s01 silent master, trim **0.00–2.80 s, hard cap 3.00 s, never past 3.00 s** (INPUTS_REVIEW_v01 Part 1). Frame-0 caption `**HOURS**, NOT DAYS` 0.00–2.00 s, seated at y ≈ 52–60 %. "days." ends at about 3.34/3.46 s, so the cut lands under "days." |
| **s02** | 2.80–6.70 (3.90) | 2.80–6.70 (3.90) | `-ys. Their thin stream hits at forty kilometres a sec-` | Commons `Perseiden.Echtzeit.2020-08-12.webm` (CC0, Bautsch), crop as SCRIPT_LOCK_v01. End = min(s01 end + 3.9 s, "London" start − 0.2 s). |
| **s03** | 6.70–9.80 (3.10) | 6.70–10.60 (3.90) | `London to Paris in under nine seconds,` | Own `code_graphics.py` London–Paris graphic on real Blue Marble (NASA/GSFC/Reto Stöckli). DATA bar `344 KM IN 8.5 S` from "London" start (7.24 / 8.02 s) to "seconds" end (9.70 / 10.50 s); the bar is the Short's only teaching overlay and is clear of 0–2 s. End = "seconds" end + 0.10 s, and the shot must be ≤ 4.0 s. |
| **s03b** | 9.80–12.04 (2.24) | 10.60–12.74 (2.14) | `but why so brief?` + beat | Mandatory moving bridge between the two code graphics (cleared NASA/ESA orbital or night-Earth real clip, SCRIPT_LOCK_v01 rules). **Title banner** from s03b cut-in + 0.05 s for 1.50 s (t03 9.85–11.35; t04 10.65–12.15): inside the 9–14 s house window, after the DATA bar has gone, and ending ≥ 0.59 s before "Earth". |
| **s04** | 12.04–14.42 (2.38) | 12.74–15.22 (2.48) | `Earth crosses the stream squarely,` | Starts exactly on "Earth". Own unlabelled 2003 EH1 stream-crossing diagram with real NASA SDO/SOHO Sun plate and real Blue Marble Earth (never a flat disc). End = "January" start. |
| **s05** | 14.42–16.40 (1.98) | 15.22–17.24 (2.02) | `January third because` + tail | `J6433` Flow s05 silent master, source trim inside **1.00–5.00 s** (on screen ≤ 4.0 s; e.g. 1.00–3.00). Hard cut back to s01 frame 0 for the loop. |

If the approved take's "Earth" is later than 12.74 s, s03b grows. It still stays under 4.0 s for any "Earth" ≤ 13.0 s, because "seconds" ends at least ~1.5 s before "Earth".

---

## 5. Non-VO locks (carried forward from `SCRIPT_LOCK_v01.md`, unchanged)

Unchanged from SCRIPT_LOCK_v01 and SCRIPT_v02 §6: slot **Thu 31 Dec 2026 11:30 London** (`2026-12-31T11:30:00Z`); fallback **Tue 29 Dec 11:30 London**; **Ben's watch by Tue 29 Dec**; title `Why Is the Quadrantid Peak So Short? Jan 3–4`; frame-0 caption `**HOURS**, NOT DAYS`; cover `BLINK AND **MISS IT**`; the locked description (copied word for word in SCRIPT_v02 §6, including the `J6430` Flag #1 geographic scope); credits line (`[s03b credit]` filled at build); AI-disclosure line; altered-content disclosure **ON** (`containsSyntheticMedia: true`); tags, social copy and Rule 16 readout as locked.

---

## 6. Parked for the Chief

1. Lock (or change) the three edits flagged in §3: L2 `Their thin stream hits…`, the answer `Earth crosses the stream squarely,`, and dropping `mark`.
2. If locked, queue a bounded v03 VO job: one line exactly as in §1 (211 chars); suggested cap 5 takes = 1,055 chars; same Scribe gates; a listener with real audio input before any VO KEEP.
3. Decide whether the narrow pace band (§2B: D about 16.0–17.6 s) calls for anything else (more takes, or a gate ruling). That is a Chief call, not a worker one.
4. Keep assembly `J6439` held until a v03 VO KEEP.
