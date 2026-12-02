# J4425 — OWB 031 Hubble / South Atlantic Anomaly Short opener: SOURCE FIX + Unlocked Draft, 2 December 2026

**Agent:** `gemini` (specialist worker covering the `review` lane; **not** elected Chief).
**Status:** **SOURCE FIX** on existing-recorded lift from `magnetic_field_flip_vo_v02a`. Includes an **UNLOCKED DRAFT** new Short script grounded in OWB 031's verified SAA sources.
**Linked job:** `J4423` (local source evidence `/Volumes/MiniWork/scratch/J4423-work`, `codex/j4423-short` @ `527264d6fa`). **This review and its unlocked draft do NOT release `J4423`, do NOT grant script lock or PASS, and do NOT authorise recording, generation, assembly, upload, scheduling or credit spend.**
**Capability statement:** Text, script and `stt_raw.json` word-timestamp inspection only. **No audio perception is claimed from ASR; no audio was heard and no moving video was watched.**

---

## 1. Inputs Verified

| Input | Path / Ref | Verified SHA-256 |
|---|---|---|
| Locked 031 VO | `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/02_Voiceover/magnetic_field_flip_vo_v02a.wav` | `3444635a3efa951a1031d6681390053abd9cdd3cc1ed97d537086ee7de86b3c6` |
| Locked 031 word alignment | `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/02_Voiceover/stt/magnetic_field_flip_vo_v02a/stt_raw.json` (1,322 word tokens; copied from v02 per `COPIED_FROM_v02.txt`, identical timing) | `b8e51942b0f0e39ecc9021b0375d520024c966619345217e03d18c39ab3ffa1e` |
| Locked 031 master script | `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/01_Script/magnetic_field_flip_script_master_v03.md` | verified in `RECORDED_CANDIDATES_AUDIT.json` |
| Verified 031 sources & quote check | `01_Script/SOURCES.md` (rows 9–12, 16) and `01_Script/CLAUDE_QUOTE_CHECK_v01.md` (incl. Hedge F) | verified in `RECORDED_CANDIDATES_AUDIT.json` |
| Prior source selection & repair history | `/Volumes/MiniWork/scratch/J4423-work/jobs/reviews/J4423/SOURCE_SELECTION.md` (`527264d6fa`), `jobs/reviews/J4113/CHIEF_REVIEW.md`, `/Volumes/MiniWork/scratch/J4113-wt/jobs/reviews/J4113/REPAIR_SELECTION.md` + `SOURCE_AUDIT_2026-11-29.json`, `jobs/reviews/J4117/REVIEW.md`, and `031/.../10_Shorts/SHORTS_PLAN_v01.md` | cross-checked |

Existing OWB 031 concepts excluded from duplication:
- **Short 1 (Test A, scheduled `5qw8oW5Pwpc`):** Opening magnetic flip (`s00–s08`, `0.14–35.32 s`, including `S06`).
- **Short 2 (Keeper question, scheduled `QEoYKIVvKBA`):** Solar wind / air loss (`s65, s67, s70, s74`).
- **J4113 draft (v05 FIX; superseded by 034 frozen-fossil Short 3 in J4117):** Rock-compass (`S07` / `S17`).
- **Reserve Short 3 in `SHORTS_PLAN_v01.md`:** Aurora / night sky (`s78, s79, s83`).

---

## 2. Exhaustive Question-Opener Screen (`magnetic_field_flip_vo_v02a`)

All **16** question sentences in the 568.28 s locked VO (`stt_raw.json`) were checked against Keeper Score rule 1 (one question per Short in title and line 1; Test A is the sole exception and 031 already has its Test A Short), J0900/J0907 (named subject in `0–2.5 s`, no unanchored pronouns, no `0.5 s` pause in `4–8 s`), and OWB-2026-11-E1 (first word `<= 0.15 s`, spoken surprise `<= 1.5 s`, no internal sentence-1 pause `> 0.15 s`, honest answer `>= 70%`, loop tail `< 1.2 s`, `55–65` spoken words, `22–27 s`):

- **Only two recorded questions relate to the South Atlantic Anomaly / weak-spot subject:**
  1. **`S06` (`23.80–27.86 s`, `4.06 s`, 15w):** *"So why do satellites in orbit already have to shut down over the South Atlantic?"* — Clause 1 of a 3-part compound sentence in locked `v03` line 7; anaphoric `"So"`; already spoken verbatim in Short 1 (`testA_opening_flip`) and rejected as an opener in `J4113/REPAIR_SELECTION.md`.
  2. **`S37` (`215.92–219.62 s`, `3.70 s`, 11w):** *"And where on Earth is our shield already sagging inward today?"* — Clause 2 of a 2-part compound sentence in locked `v03` line 42; anaphoric `"And"`; rejected as an opener in `J4113/REPAIR_SELECTION.md`.
- **The other 14 recorded questions are unusable for an unused Hubble/SAA Short:**
  - Already used/pending concepts: `S02` (survival/air), `S07` & `S17` (rock-compass), `S08` & `S77` (night sky/aurora), `S63`, `S65`, `S72` (solar wind / Mars air loss).
  - Off-topic or context-dependent/anaphoric: `S23` (core engine, `8.12 s`), `S31` (backwards eddies), `S36` (*"Why is it dropping now?"*), `S51` (*"Case closed?"*), `S52` (*"Are we overdue for a total flip right now?"*), `S58` (*"How did scientists unlock that mystery year by year?"*).
- **Declarative Chapter 3 openers (`S40`–`S50`) also fail:**
  - Opening on `S47` (`277.06–289.02 s`, *"The Hubble Space Telescope flies through that dent..."*) violates Keeper rule 1 (not a question), opens with an unanchored demonstrative (`"that dent"` at `+2.50 s`), has internal pauses of `0.38 s` (`1.50–1.88 s`, failing E1 sentence-1 `<= 0.15 s`) and `0.68 s` (`6.14–6.82 s`, failing the `4–8 s` no-`0.5 s`-pause rule), and delays `"stops observing"` until `7.76 s`.

---

## 3. Audit of Three Genuinely New Existing-Recorded Sentence Arrangements

None of the three multi-sentence SAA arrangements below was previously assembled or proposed in `SHORTS_PLAN_v01.md`, `J4113` or `J4423`. All output times use standard E1 edit assumptions (`0.06 s` lead, `0.18 s` inter-sentence joins, `0.60 s` tail to loop point, `< 1.2 s` tail limit) without speeding up or trimming inside sentences. Full word-level measurements are in `jobs/reviews/J4425/RECORDED_CANDIDATES_AUDIT.json`.

### Candidate 1 (`C1_S06_S42_S43`) — **FAIL (SOURCE FIX)**

- **Proposed one-question title:** *Why Do Satellites Shut Down Over the South Atlantic?*
- **Source windows & verbatim words (`magnetic_field_flip_vo_v02a`):**
  1. `S06` (`23.80–27.86 s`, `4.06 s`, out `0.06–4.12 s`, 15 tok / 15 spoken): *"So why do satellites in orbit already have to shut down over the South Atlantic?"*
  2. `S42` (`244.10–251.12 s`, `7.02 s`, out `4.30–11.32 s`, 16 tok / 17 spoken [`six hundred`]): *"Above most of the planet, our field holds trapped space radiation safely out beyond 600 kilometers."*
  3. `S43` (`252.06–264.74 s`, `12.68 s`, out `11.50–24.18 s`, 32 tok / 33 spoken [`two hundred`]): *"Over the South Atlantic, because a patch of magnetic field on the liquid core has already flipped backwards, the shield sags down to 200 kilometers, half the height of the space station."*
- **Feasibility (`55–65` words / `22–27 s`):** **65 spoken words** (63 alignment tokens) / **`24.78 s`** (`70%` threshold = **`17.35 s`**) — fits length/word band.
- **Measured timing & rule check:**
  - **First word (`So`):** `0.06–0.14 s` (`<= 0.15 s`, PASS on onset, **FAIL** as anaphoric/compound opener from `v03` line 7).
  - **Subject:** `"satellites"` `0.50–0.94 s`, `"orbit"` `1.16–1.56 s`; **neither Earth nor Hubble is named in sentence 1** (`"South Atlantic"` starts at `3.24 s`, past `2.5 s`). **FAIL.**
  - **Surprise (`shut down`):** `"shut"` starts at **`2.38 s`** (`+2.32 s` from word 1, ends `2.58 s`), `"down"` `2.62–2.88 s`. **FAIL** E1 `<= 1.5 s` by **`+0.88 s`** (even a prohibited mid-sentence trim of `"So"` across the `0.04 s` gap leaves `"shut"` at `2.26 s` / `+2.20 s`, still failing by `+0.76 s`).
  - **Internal pauses:** Sentence 1 max gap `0.08 s` (PASS). `S42` has `0.38 s` (`5.60–5.98 s`) and `0.46 s` (`8.46–8.92 s`); `S43` has `0.54 s` (`18.08–18.62 s`) and `0.58 s` (`21.58–22.16 s`).
  - **Honest answer `>= 70%` (`17.35 s`):** **FAIL.** The causal explanation (*"because a patch of magnetic field on the liquid core has already flipped backwards"*) starts at **`13.22 s` (`53.3%`)** — right inside the `9–14 s` promo banner — and `"flipped"` begins at **`17.16 s` (`69.2%`)**.
  - **Hubble coverage & loop wording:** **FAIL.** Omits Hubble completely (adding `S47` pushes runtime to `36.92 s` / 96 words). Loop *"...half the height of the space station." → "So why do satellites in orbit already have to shut down over the South Atlantic?"* creates a false causal `"So"` after ISS altitude.

### Candidate 2 (`C2_S06_S40_S47`) — **FAIL (SOURCE FIX)**

- **Proposed one-question title:** *Why Do Satellites Shut Down Over the South Atlantic?*
- **Source windows & verbatim words (`magnetic_field_flip_vo_v02a`):**
  1. `S06` (`23.80–27.86 s`, `4.06 s`, out `0.06–4.12 s`, 15 tok / 15 spoken): *"So why do satellites in orbit already have to shut down over the South Atlantic?"*
  2. `S40` (`226.26–233.10 s`, `6.84 s`, out `4.30–11.14 s`, 17 tok / 17 spoken): *"High above South America and the South Atlantic Ocean, the magnetic shield has developed a deep dent."*
  3. `S47` (`277.06–289.02 s`, `11.96 s`, out `11.32–23.28 s`, 31 tok / 31 spoken): *"The Hubble Space Telescope flies through that dent on seven to nine orbits in a row every day, and each time it stops observing because stray radiation would swamp its instruments."*
- **Feasibility (`55–65` words / `22–27 s`):** **63 spoken words** (63 alignment tokens) / **`23.88 s`** (`70%` threshold = **`16.72 s`**) — fits length/word band.
- **Measured timing & rule check:**
  - **First word / subject / surprise:** Identical fatal `S06` failures — anaphoric `"So"` from compound `v03` line 7; no Earth or Hubble in sentence 1 (`"South Atlantic"` at `3.24 s`); `"shut"` onset **`2.38 s`** (`+2.32 s`, **FAIL** E1 `<= 1.5 s` by `+0.88 s`).
  - **4–8 s pause check:** **FAIL.** Inside `S40`, the **`0.56 s`** gap between `"Ocean,"` and `"the"` lands at output **`7.62–8.18 s`**, breaking the no-`0.5 s`-pause-in-`4–8 s` rule.
  - **Honest answer `>= 70%` (`16.72 s`) & editorial precision:** **FAIL.** While `"stops observing because stray radiation would swamp its instruments"` lands at `19.02–23.28 s` (`79.6%–97.5%`), `S40` already reveals *"the magnetic shield has developed a deep dent"* at `8.18–11.14 s` (`34.3%–46.6%`). Moreover, pairing `S06`'s *"have to shut down"* question with `S47`'s Hubble sentence risks implying Hubble powers off (STScI states Hubble stops observing; NASA attributes shutting down *non-essential components* to satellite operators generally). Also omits ground-safety reassurance (`S44–S45`) and the 200 km reversed-core mechanism (`S43`).
  - **Loop wording:** **FAIL.** *"...because stray radiation would swamp its instruments." → "So why do satellites in orbit already have to shut down over the South Atlantic?"* asks `"So why..."` immediately after stating `"because stray radiation..."`.

### Candidate 3 (`C3_S37_S42_S43`) — **FAIL (SOURCE FIX)**

- **Proposed one-question title:** *Where on Earth Is Our Magnetic Shield Already Sagging?*
- **Source windows & verbatim words (`magnetic_field_flip_vo_v02a`):**
  1. `S37` (`215.92–219.62 s`, `3.70 s`, out `0.06–3.76 s`, 11 tok / 11 spoken): *"And where on Earth is our shield already sagging inward today?"*
  2. `S42` (`244.10–251.12 s`, `7.02 s`, out `3.94–10.96 s`, 16 tok / 17 spoken): *"Above most of the planet, our field holds trapped space radiation safely out beyond 600 kilometers."*
  3. `S43` (`252.06–264.74 s`, `12.68 s`, out `11.14–23.82 s`, 32 tok / 33 spoken): *"Over the South Atlantic, because a patch of magnetic field on the liquid core has already flipped backwards, the shield sags down to 200 kilometers, half the height of the space station."*
- **Feasibility (`55–65` words / `22–27 s`):** **61 spoken words** (59 alignment tokens) / **`24.42 s`** (`70%` threshold = **`17.09 s`**) — fits length/word band.
- **Measured timing & rule check:**
  - **First word (`And`):** `0.06–0.20 s` (`<= 0.15 s` onset, **FAIL** as anaphoric `"And"` from 2-part compound question in `v03` line 42; already rejected in `J4113/REPAIR_SELECTION.md`).
  - **Subject (`Earth`):** `0.70–1.00 s` (PASS for Earth naming; Hubble not mentioned).
  - **Surprise (`sagging`):** **`2.40–2.84 s`** (`+2.34 s` from word 1). **FAIL** E1 `<= 1.5 s` by **`+0.90 s`** (even a prohibited trim of `"And"` across the `0.08 s` gap leaves `"sagging"` at `2.18 s` / `+2.12 s`, still failing by `+0.68 s`).
  - **Sentence-1 internal pause:** **FAIL.** Gap between `"shield"` and `"already"` (`217.64–217.82 s`) is **`0.18 s > 0.15 s`** at output `1.78–1.96 s`.
  - **Honest answer `>= 70%` (`17.09 s`):** **FAIL.** The direct answer to *"where on Earth"* (`"Over the South Atlantic"`) lands at **`11.48–12.42 s` (`47.0%–50.9%`)** inside the `9–14 s` promo banner, and `"flipped"` starts at **`16.80 s` (`68.8%`)**.
  - **Hubble coverage & loop wording:** **FAIL.** Omits Hubble (`S37 + S47 + S43` runs `29.36 s` / 75 spoken words and strands `"that dent"` in `S47` without an antecedent). Loop *"...half the height of the space station." → "And where on Earth..."* starts with unanchored `"And"` after already naming the South Atlantic.

### Why a 1-line hybrid new opener spliced onto existing Chapter 3 VO also fails

Replacing only sentence 1 with a newly recorded question (e.g. `~3.2 s`, 9 words) and splicing onto existing Chapter 3 sentences still breaks standing rules:
- `New S1 + S42 + S43` (`~24.0 s`, 59w) still starts the causal answer (`"because a patch..."`) inside the `9–14 s` banner (`~12.5 s`, ~52%), omits Hubble and ground safety, and keeps `S43`'s `0.54–0.58 s` pauses.
- `New S1 + S40 + S47` (`~23.0 s`, 57w) inherits `S40`'s `0.56 s` pause inside `4–8 s` (`~6.8–7.4 s`), reveals `"deep dent"` early (`~33%–45%`), and omits the 200 km reversed-core mechanism and ground safety.
- Splicing a fresh ElevenLabs sentence onto `magnetic_field_flip_vo_v02a` also creates a voice-timbre / room-tone boundary that cannot be verified without demonstrated `audio_input`.

**Conclusion on existing recorded VO (`magnetic_field_flip_vo_v02a`):** **EXPLICIT SOURCE FIX.** No unused, compliant, existing-recorded Hubble/South Atlantic Anomaly Short arrangement exists in `magnetic_field_flip_vo_v02a`.

---

## 4. UNLOCKED DRAFT — New Hubble / South Atlantic Anomaly Short

> **UNLOCKED DRAFT — NOT AUTHORISED TO RECORD OR BUILD.**
> Requires: (1) independent `facts` verification (`SOURCES.md` quote check against live pages), (2) Chief `script` lock, and (3) a separate Chief-authorised ElevenLabs VO spend decision (~335 characters) before any VO, picture, assembly or scheduling work. **This draft does NOT release `J4423`.**

- **Draft Keeper Title (one question, 55 chars):** `Why Does Hubble Stop Observing Over the South Atlantic?`
- **Frame 0 Hook Caption (`0.0–2.2 s`, 2 lines, `#FFE000` keyword):** `HUBBLE STOPS` / **`OBSERVING`**
- **Parent-Title Banner (`9.0–14.0 s`, exact 031 listing title):** `What Happens When Earth's Magnetic Field Flips?`
- **Single Teach on Screen Overlay (optional, `~18.5–22.0 s`, clear of `0–2 s` and `9–14 s`, inside 16:9 centre band):** animated altitude bar `200 KM` vs `ISS 400 KM` (`HALF ISS HEIGHT`, ≤4 words/label, grounded in `031/01_Script/SOURCES.md` row 10).
- **Spoken Word Count:** **61 spoken words** (`55–65` band; `59` tokens if numerals `600`/`200` are digitised — both inside `55–65`).
- **Projected Runtime (at Ben's measured 031 Chapter 3 rate of `2.552 spoken words/s`, `0.06 s` lead, `0.18 s` joins, `0.60 s` tail):** **`25.10 s`** (`70%` threshold = **`17.57 s`**).
  - **Rate sensitivity (`2.40–2.75 w/s`):** `23.38–26.62 s` — remains strictly inside **`22–27 s`** across the entire plausible narration speed range.

### Draft Spoken Lines (Verbatim — UNLOCKED)

| # | Spoken Words | Projected Output Window (@ `2.552 w/s`) | % of Runtime | Draft Line (UNLOCKED) | Role & Rule Check |
|---|---:|---|---|---|---|
| **S1** | 9 | `0.06–3.59 s` | `0.2%–14.3%` | *Why does Hubble stop observing over the South Atlantic?* | Keeper one-question line 1 matching title; `"Why"` at `0.06 s <= 0.15 s`; `"Hubble"` ~`0.40–0.70 s` (named subject `<= 2.5 s`); `"stop"` onset ~`0.74 s`, `"observing"` ~`1.02–1.48 s` (projected `<= 1.5 s`, must be measured on actual VO after lock); never claims Hubble is powered off. |
| **S2** | 14 | `3.77–9.25 s` | `15.0%–36.9%` | *Every day, it crosses that region on seven to nine orbits in a row.* | Concrete STScI number immediately after `< 0.25 s` breath; states **what** happens without giving away **why**; zero meta-promise. |
| **S3** | 21 | `9.43–17.66 s` | `37.6%–70.4%` | *Above most of Earth, our shield holds trapped radiation safely beyond six hundred kilometres, and on the ground you feel nothing.* | Names `"Earth"`, establishes normal `>600 km` baseline, explicitly clarifies people on the ground feel nothing (no ground-harm claim); bridges `9–14 s` banner with no false finish. |
| **S4** | 17 | `17.84–24.50 s` | **`71.1%–97.6%`** | *A reversed magnetic patch sags that shield to two hundred kilometres, where radiation would swamp Hubble's instruments.* | **Honest answer starts at `71.1%` (`>= 70%` across all rates `2.40–2.75 w/s`)**: reversed magnetic patch → `200 km` dip → why Hubble stops observing (`would swamp Hubble's instruments`, matching STScI/locked v03). |

- **Loop wording (`0.60 s` tail `< 1.2 s`, matched cut back to frame 0, no CTA/end card):**
  > *"...where radiation would swamp Hubble's instruments."* → *"Why does Hubble stop observing over the South Atlantic?"*
  Clean thematic return with no awkward `"So"`/`"And"` collision; music runs smoothly across the `<= 0.3 s` visual crossfade.
- **Note for Chief at script lock:** `"Hubble"` and `"South Atlantic"` anchor S1 unambiguously without pronouns, and `"Earth"` enters in S3; if Chief wants `"Earth"` explicitly inside S1, note the tradeoff of extra syllables before `"South Atlantic"` (keep `"Hubble stop observing"` inside `<= 1.5 s`).

### Grounding in Existing OWB 031 Verified Sources (`01_Script/SOURCES.md` & `CLAUDE_QUOTE_CHECK_v01.md`)

Every factual claim in the unlocked draft comes strictly from rows already verified in `031/01_Script/SOURCES.md` (independent `facts` re-check still required before script lock):

| Draft Claim | Existing `031/01_Script/SOURCES.md` Backing | Accuracy / Safety Guard |
|---|---|---|
| Hubble stops observing over the South Atlantic on 7–9 orbits in a row every day because radiation would swamp its instruments | **Row 11 (OK):** STScI HST Cycle 26 Primer (*"No astronomical or calibration observations are possible ... during spacecraft passage through the SAA because of high background induced in the scientific instruments and FGSs. ... intersects the SAA each day for seven to nine orbits in a row"*) & NASA Hubble milestone (*"the South Atlantic Anomaly (a high radiation belt through which Hubble cannot observe)"*). | Never claims Hubble is powered off or damaged; matches locked v03 `"stops observing"` / `"would swamp its instruments"`. |
| Above most of Earth, magnetic shield holds trapped radiation safely beyond 600 km | **Row 10 (OK):** NASA Goddard SAA (*"The innermost belt begins about 400 miles [~644 km] from the surface of Earth, which keeps its particle radiation a healthy distance from Earth and its orbiting satellites"*). | Matches locked v03 `"safely out beyond six hundred kilometres"`. |
| On the ground, you feel nothing | **Row 16 (OK) & `CLAUDE_QUOTE_CHECK_v01.md` Hedge F:** NASA Langley NTRS 20030063010 (~1,000 g/cm² column mass); BGS reversals; locked v03 line 56 (*"On the ground, you feel nothing."*). | Explicitly rules out harm on the ground; avoids the rejected *"stops every particle"* overstatement. |
| Reversed magnetic patch sags shield to 200 km (over the South Atlantic Anomaly) | **Rows 9–10 (OK):** NASA Goddard SAA (*"a localized field with reversed polarity grows strongly in the SAA region"*), BGS reversals (*"This reverse patch is also responsible for the minimum in field strength called the South Atlantic Anomaly"*), Wikipedia SAA (*"dipping down to an altitude of 200 kilometres"*). | Matches locked v03 `"flipped backwards"` / `"sags down to two hundred kilometres"`. (Visual overlay `200 KM` vs `ISS 400 KM` backed by Row 10 Wikipedia ISS ~400 km.) |

---

## 5. Chief Decision Needed (Link to `J4423`)

As a worker, `gemini` parks `J4425` for the elected Chief. `J4423` stays held — **nothing here releases `J4423`**.

1. **Ruling on existing-VO scope:** Accept **SOURCE FIX** that `magnetic_field_flip_vo_v02a` has no compliant unused Hubble/SAA recorded opener or sequence (all 3 tested arrangements and all 16 recorded questions fail E1/Keeper rules).
2. **Choose next path for `J4423` / OWB 031:**
   - **Path A (New VO for OWB 031 SAA Short):** Queue independent `facts` pass + Chief `script` lock on the unlocked 61-word draft above, followed by a separately authorised ElevenLabs VO job (~335 chars) and assembly only after VO timestamps pass E1 (`<= 1.5 s` surprise, `>= 70%` payoff, `22–27 s`).
   - **Path B (Keep strict £0 existing-VO scope):** Leave 031 SAA unbuilt under £0 lift (note 031 already has 2 active scheduled Shorts plus a scripted reserve aurora Short in `SHORTS_PLAN_v01.md`) and direct `J4423` to a separately verified compliant recorded sequence from another eligible locked long.

**Spend & side-effects:** £0, 0 credits. Locked long untouched. No VO, picture, generation, upload, schedule, privacy or social changes. Nothing asked of Ben.
