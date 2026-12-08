# J4906 — OWB 031 Hubble Short v03 Independent Listening & Measurement Review

Gemini covering (non-producer specialist worker, Mac mini), 5 December 2026.
**Recommendation: REJECT `hubble_saa_short_vo_v03_t01` (`79caca13...`) — DO NOT APPROVE OR AMEND J4423.**
**Exact recommended remedy for elected Chief:** Order **one final bounded `v04` retake** ONLY AFTER resolving all three empirically proven constraints in a single Chief ruling: (1) raise this Hubble Short's word cap from `<= 50 words` to **`58–60 words` (`~102–108 syllables`, inside `STUDIO_PLAYBOOK.md`'s standard `55–65 word` Short band for `22–27 s`)** using only existing `J4432` STScI facts; (2) remove the hanging trailing `", so"` and end cleanly on a complete sentence (`...flood its detectors.`) so `eleven_v3` stops hard-chopping `"so"` mid-vowel at EOF; and (3) explicitly authorise pure dead-air (`<= −45 dBFS`) inter-sentence silence trimming to `0.18–0.22 s` (`< 0.25 s`) on a separately named/hashed assembly VO derivative (raw NAS WAV preserved untouched; zero speech cut, zero speed/padding), matching `STUDIO_PLAYBOOK.md` line 114.

This is an independent review of a new `<= 50-word` telescope-adapted recording (not E1 lift / no-TTS compliance). No final OK/PASS, merge, second take, credit spend, word/internal pause edit, speed/padding, picture render, or live operation was performed. `J4423` stays held.

## 1. Demonstrated `audio_input` & Verified Exact Artifacts

Direct `audio_input` was demonstrated in THIS session via `read_file` binary `audio/wav` ingestion on the unmodified NAS source WAV, the unmodified two-cycle loop WAV, and five zoomed scratch clips extracted solely to agent scratch (source files untouched), and registered via:
`python3 scripts/chief_relay.py capabilities --agent gemini --available 'audio_input' --evidence ...`

Context read: `jobs/reviews/J4903/REVIEW.md`, `EVIDENCE.json`, `TEXT_SCOPE.md`, `HUBBLE_SHORT_VO_v03.txt`, `DRY_RUN.txt`, `LISTEN_JOB.md`, and `10_Shorts/hubble_saa/SOURCES.md` from Codex's local J4903 branch `codex/j4903-hubble-retake` (commit `8be5cc3a35`, `/Volumes/MiniWork/scratch/j4903-wt`), plus `J4432/CLAIMS_CHECK.md`, `J4429/REVIEW.md`, `J4433/REVIEW.md`, `J4438/REVIEW.md`, `J4439` ruling, and `STUDIO_PLAYBOOK.md`.

All six J4903 artifacts were independently SHA-256 verified (100% exact match, unmodified on NAS):

| Artifact | Path / Source | Verified SHA-256 | Notes |
|---|---|---|---|
| Source WAV | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover/hubble_saa_short_vo_v03_t01.wav` | `79caca13d0d57edba9da2ac6862cdbfc5a62ab745fc9b6a0437faa536006caf2` | 4,039,758 B; 48 kHz, 16-bit stereo PCM, 1,009,920 frames, **21.040 s**, −20.3 LUFS integrated, 4.0 LU LRA, −23.29 dBFS RMS, −3.719 dBFS peak. Heard directly in full. |
| Two-cycle loop WAV | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover/hubble_saa_short_vo_v03_t01_loop2_review.wav` | `6a8c343cf02b4caadf79ff3231242e870ffaa5c856ee03c7b130fca82c0b64b7` | 8,079,404 B; 2,019,840 frames, **42.080 s**. Verified exact bit-for-bit 2× PCM concatenation (`pcm2 == pcm1 + pcm1`). Heard directly in full. |
| Source MP3 | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover/hubble_saa_short_vo_v03_t01.mp3` | `7c1bbc6e545c4d442f54034c15f1b2ecae58021da07863aa0af7199f92212868` | 337,580 B; verified unchanged. |
| Take metadata | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover/hubble_saa_short_vo_v03_t01_TAKE.json` | `0fee74267bc6b51ae9a3180ff8a73e7e8200f3271a75d7ef9016170e0675b248` | 1,974 B; `Ben Orbit Narrator`, `eleven_v3`, house speed `1.04`, `stability=0.34`, `similarity_boost=0.78`, `style=0.42`. |
| Raw Scribe JSON | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover/stt/hubble_saa_short_vo_v03_t01/stt_raw.json` | `aee6d40daa5d0c71b0e3023189a059198c8caeef5ba9a99046528cd02417fb9c` | 14,315 B; 51 word tokens exact match to `J4903/EVIDENCE.json`. |
| Submitted VO text | `8be5cc3a35:jobs/reviews/J4903/HUBBLE_SHORT_VO_v03.txt` | `53f6e2f758c9d122a8f657fdb61ef38d1a33e18b189ac614cc0a5b668a646308` | 50 words, 322 chars, ~88 syllables, single paragraph, no em-dash. |

Zoomed scratch excerpts listened to directly (sources untouched): `0.00–2.30 s` (`Why's Hubble pausing? Its...`), `4.00–7.50 s` (`...South Atlantic. It crosses...`), `9.50–12.00 s` (`...orbits daily. On the ground...`), `14.50–21.04 s` (`...daily lives. Here, trapped particles... detectors, so`), and `19.50–23.00 s` of the 2-cycle loop WAV (`...detectors, so [seam] Why's Hubble pausing?`).

## 2. Word-by-Word Check & `Why's` vs `Why is` Resolution

- **Word 1 — `'Why's'` vs Scribe `'Why is'` (`0.090–0.440 s`): PASS (Scribe tokenization artifact, NOT a spoken mismatch).**
  - Direct listening on both the full WAV and zoomed `0.00–2.30 s` clip confirms the narrator speaks the natural contracted British monosyllable **"Why's"** (`/waɪz/`), not two separate words "Why is".
  - Acoustic proof confirms what is heard: continuous voiced energy runs `0.090–0.330 s` (`−13.9` to `−19.6 dBFS`; across Scribe's `0.260–0.300 s` split boundary, RMS stays continuously voiced at `−16.7` to `−17.5 dBFS` with `0.000 s <= −45 dBFS`), flowing straight into the `/z/` sibilant (`0.340–0.400 s`, `−34.4` to `−38.6 dBFS`).
- **Words 2–50 (49/49 remaining words): PASS.** Exact lexical match across `HUBBLE_SHORT_VO_v03.txt`, `stt_raw.json`, and direct listening. Crisp British diction, zero stumbles, zero dropped or added words.
- **Scribe punctuation `detectors. So` vs submitted `detectors, so`:** Unlike `v02`, there is NO long dead-air break between `"detectors"` and `"so"` (`0.120 s` Scribe / `0.030 s` acoustic `<= −45 dBFS`), but `"detectors"` carries a mild downward cadence dip before `"so"` — and `"so"` itself is then **hard-truncated mid-vowel at EOF** (see §4).

## 3. Measured Timing & Pause Audit

**Calculation denominator:** untrimmed source WAV duration **21.040 s** (`1,009,920 / 48,000`).

| Criterion (J4433 / J4903 / J4906) | Requirement | Measured Value (Actual Timestamps) | Status |
|---|---|---|---|
| Natural usable duration | `22.000–24.000 s` | Untrimmed **21.040 s** (`0.960 s` below floor); active speech excluding the 5 gaps is only **17.821 s** (`18.981–19.181 s` if 5 gaps were `0.20–0.24 s`) | **HARD FAIL** |
| First word onset | `<= 0.150 s` | Acoustic (`> −45 dBFS` & `> −40 dBFS`): **0.090 s**; Scribe `Why`: **0.120 s** | **PASS** |
| Completed `"pausing?"` | `<= 1.500 s` | Scribe end: **1.460 s**; acoustic drop `<= −45 dBFS`: **1.470 s** (`−41.1 dBFS` at `1.46–1.47 s`, `−46.0 dBFS` at `1.47–1.48 s`) | **PASS** |
| Sentence-one interword gaps | None `> 0.150 s` | `Why's→Hubble`: **0.040 s** Scribe (`0.000 s <= −45 dBFS`); `Hubble→pausing?`: **0.140 s** Scribe (**0.050 s** `<= −45 dBFS` at `0.740–0.790 s`, natural `/p/` stop closure before `0.790 s` burst) | **PASS** |
| All joins / breaths | `< 0.250 s` | **5 failures** (`0.360 s` to `0.820 s` Scribe; `0.280 s` to `0.750 s` acoustic `<= −45 dBFS`; total `3.059 s` Scribe). All 45 other word joins PASS (`<= 0.180 s` Scribe, `<= 0.050 s` quiet `<= −45 dBFS`). | **FAIL** |
| No `>= 0.500 s` stall in `4–8 s` | None `>= 0.500 s` | `Atlantic. → It` (`5.860–6.420 s`): **0.560 s** Scribe / **0.560 s** acoustic `<= −45 dBFS` (`5.840–6.400 s`) | **FAIL** |
| Earliest causal answer (`Here` start) | `>= 70%` & outside `9–14 s` | Scribe `Here,` start: **16.219 s** (acoustic `> −40 dBFS`: **16.210 s**). `16.219 / 21.040 = 77.087%` (`70%` = `14.728 s`), outside `9–14 s` | **PASS** (on untrimmed `21.040 s`) |
| L3 `7–9` affected-passage window | Counter ends `< 9.000 s` | `"seven to nine"` runs `7.800–8.520 s` (`< 9.0 s`); `"consecutive orbits daily."` ends `10.180 s` | **Note for assembly** |
| Last word to loop | `< 1.200 s` & clean forward seam | Scribe `So` end `21.000 s` → EOF `21.040 s` = **0.040 s** (`0.160 s` to next `Why's` at `21.160 s`), **BUT acoustic tail is `0.000 s`**: `"so"` is hard-truncated mid-vowel at `−23.9 dBFS` (`21.030–21.035 s` `−21.4 dBFS` RMS / `−16.0 dBFS` peak; final sample `+0.0217`) | **FAIL (mid-vowel EOF truncation)** |

### All 5 Scribe Gaps `>= 0.250 s` — Confirmed Real Audible Dead Air

Every single one of the five Scribe gaps `>= 0.250 s` is **real, plainly heard digital dead air** (`−79.9` to `−86.9 dBFS` floor), NOT a Scribe alignment artifact:

| # | Boundary | Scribe Span (s) | Scribe Gap (s) | Acoustic Quiet `<= −45 dBFS` (s) | Floor / Median (dBFS) | Heard Judgement |
|---|---|---|---|---|---|---|
| 1 | `pausing?` → `Its` | `1.460–2.100` | **0.640** | **0.600** (`1.470–2.070`) | −81.9 / −73.7 | **FAIL (`>= 0.25 s`).** Audible dead-air pause after the opening question; weakens J4433 guard 1's immediate L1→L2 clarification. |
| 2 | `Atlantic.` → `It` | `5.860–6.420` | **0.560** | **0.560** (`5.840–6.400`) | −84.8 / −67.8 | **DOUBLE FAIL (`>= 0.25 s` & `>= 0.50 s` stall in `4–8 s`).** Plainly heard mid-Short dead-air stall inside `4–8 s`. |
| 3 | `daily.` → `On` | `10.180–11.000` | **0.820** | **0.750** (`10.210–10.960`) | −86.9 / −76.5 | **FAIL (`>= 0.25 s`).** Longest silence in the take; audible full-paragraph stop before `"On the ground"`. |
| 4 | `lives.` → `Here,` | `15.540–16.219` | **0.679** | **0.670** (`15.540–16.210`) | −86.5 / −67.6 | **FAIL (`>= 0.25 s`).** Clear dead-air stop before the causal pivot. |
| 5 | `Here,` → `trapped` | `16.520–16.880` | **0.360** | **0.280** (`16.570–16.850`) | −79.9 / −57.9 | **FAIL (`>= 0.25 s`).** Noticeable silent comma pause after `"Here,"` (+0.110 s Scribe / +0.030 s acoustic over cap). |

*(Improvements vs `v02`: `ground, → this` dropped from `0.340 s` to `0.080 s`; `orbit → and` dropped from `0.280 s` to `0.040 s`; `detectors. → So` dropped from `0.460 s` to `0.120 s`. However, removing `\n\n` breaks did NOT eliminate `0.56–0.82 s` silences after `.` and `?`.)*

## 4. Qualitative Listening Judgements

1. **Voice quality & naturalness:** Clean British narration (`−20.3 LUFS`, `−3.719 dBFS` peak), crisp articulation, zero clicks inside the body, zero stumbles (**PASS** on voice timbre). Overall Short pacing **FAILS** because of the five `0.28–0.75 s` dead-air breaks and the abrupt EOF chop.
2. **Natural observation meaning of `"pausing"` (J4433 guard 1): CONDITIONAL PASS on tone, WEAKENED by `0.640 s` (`0.600 s` acoustic) gap.** `"Why's Hubble pausing?"` sounds naturally inquisitive rather than catastrophic (does not imply spacecraft power-off or stopped orbit), and `"Its observations normally stop over South America and the South Atlantic."` clarifies it clearly — but the `0.600 s` dead-air break delays the immediate handoff.
3. **Ground-to-orbit `"Here,"` contrast (J4433 guard 5): PASS on vocal contrast.** Listening to `14.50–21.04 s` confirms `"On the ground, this region currently causes no visible effects on people's daily lives."` sets the surface baseline cleanly, and `"Here, trapped particles reach Hubble's orbit..."` lands with crisp contrastive emphasis on `"Here,"` and `"Hubble's orbit"`, unmistakably referring to Hubble's orbital environment rather than the ground. (The `0.679 s` pre-pause and `0.360 s` post-pause still fail the `< 0.25 s` rule.)
4. **Detector-background vs hardware-damage meaning of `"flood"` (J4433 guard 5): PASS.** `"and flood its detectors"` is delivered evenly and informatively — zero dread, alarm, or physical-destruction emphasis; reads naturally as high particle background overwhelming observation.
5. **Forward-moving `"so"`-to-question loop cadence (J4433 guard 6): FAIL (abrupt mid-vowel EOF hard truncation).** Hearing both the full `42.080 s` two-cycle loop and zoomed `19.50–23.00 s` confirms that removing the em-dash closed the `detectors → so` gap (`0.120 s` Scribe / `0.030 s` quiet `<= −45 dBFS`), with a slight downward dip on `"detectors"`, **but `"so"` is then abruptly sliced off mid-vowel at EOF (`21.040 s`)**: `"so"` holds steady vocal energy at `−24 dBFS` right through `21.035 s` (`21.030–21.035 s` `−21.4 dBFS` RMS / `−16.0 dBFS` peak; `21.035–21.040 s` `−30.6 dBFS` RMS, final sample `+0.0217`, **`0.000 s` acoustic tail**) before dropping instantaneously into `0.090 s` dead silence (`−82` to `−100 dBFS`) ahead of `"Why's Hubble pausing?"`. On the two-cycle loop it sounds visibly/audibly chopped mid-word (*"...flood its detectors, so—[hard cut] Why's Hubble pausing?"*).

## 5. Diagnostic Comparison (`v02` vs `v03`) & Concrete Remedy for Chief

### Why `v03` got SHORTER despite adding 3 words / 8 syllables — proving the current constraint set is overconstrained

Comparing our two empirical `eleven_v3` recordings (identical voice `Ben Orbit Narrator`, house speed `1.04`, `stability=0.34`, `style=0.42`):

| Metric | `v02` (`\n\n` breaks, 47w / 80 syl) | `v03` (1 paragraph, 50w / 88 syl) | Diagnostic Proof |
|---|---|---|---|
| Total untrimmed duration | `23.760 s` | **21.040 s** (`−2.720 s`) | Single-paragraph formatting accelerated delivery AND shrank pauses. |
| Sum of gaps `>= 0.25 s` | `5.280 s` (8 gaps) | **3.059 s** (5 gaps) | `eleven_v3` **still** inserts `0.56–0.82 s` dead air at every `.` / `?` even with zero blank lines. |
| Active sentence speech (excl. `>= 0.25 s` gaps) | `18.320 s` (`2.57 w/s`, `4.37 syl/s`) | **17.821 s** (`2.81 w/s`, `4.94 syl/s`) | Single-paragraph speech ran **+13% faster** (identical 14-word S4 dropped `5.260 s → 4.540 s`, `−0.720 s`). |
| Projected duration if gaps trimmed to `0.20 s` | `20.080 s` (FAILS `22 s`) | **18.981 s** (or **18.601 s** without truncated `so`) | **Proves `<= 50 words` at speed `1.04` with `< 0.25 s` pauses CANNOT reach `22.000 s`.** |

Because we now have **two consecutive empirical takes** proving:
1. `<= 50 words` at house speed `1.04` with `< 0.25 s` pauses tops out around `~19.0–20.1 s` (mathematically unable to reach `22.000 s` without forbidden dead air, padding, or time-stretching);
2. `eleven_v3` reliably inserts `0.56–0.82 s` pure digital silence (`−80` to `−87 dBFS`) at sentence boundaries `.` / `?` even in one continuous paragraph; and
3. Ending the prompt on a hanging `"..., so"` causes either a terminal pause before isolated `"So"` (`v02`) or mid-vowel EOF truncation at `−23.9 dBFS` (`v03`),

ordering another `<= 50-word` single-paragraph retake under the unchanged rules will fail again for the exact same mechanical reasons.

### ONE Concrete Recommended Remedy for Elected Chief

**Reject `hubble_saa_short_vo_v03_t01` (`79caca13...`) and keep `J4423` held.** Before spending another credit, issue **one explicit Chief ruling** authorising **one final bounded `v04` retake** with all **three** structural fixes locked together:

1. **Adjust the Hubble Short word cap from `<= 50 words` to `58–60 words` (`~102–108 syllables`, inside `STUDIO_PLAYBOOK.md`'s standard `55–65 word` band for `22–27 s` Shorts):**
   - At `v03`'s measured single-paragraph rate (`4.94 syl/s`) to the `v02`/`v03` midpoint (`4.65 syl/s`) at unchanged house speed `1.04`, `102–106` syllables yields `20.65–22.80 s` of active speech; adding `~1.00 s` for five `0.20 s` joins + `~0.40 s` onset/natural tail lands cleanly at **`22.05–23.80 s`** (squarely inside **`22.0–24.0 s`**) while keeping `"Here,"` at `>= 70%` and outside `9–14 s`, and `"seven to nine"` ending before `9.0 s`.
   - Expand ONLY with already-verified `J4432` STScI Cycle 34 facts (zero new external claims — e.g., explicitly naming *"the South Atlantic Anomaly"* and STScI's *"for twenty to twenty-five minutes"* per crossing while preserving every J4432 guard; run a quick claims check before lock).
2. **Drop the hanging trailing `", so"` and end cleanly on a complete sentence (`...flood its detectors.`):**
   - Eliminates `eleven_v3`'s hanging-conjunction failure (`v02`'s isolated `"So"` stop and `v03`'s `−23.9 dBFS` mid-vowel EOF chop). `"detectors."` finishes with a clean natural decay (`~0.25–0.40 s`, `< 1.2 s` tail rule) while the visual return and music crossfade carry cleanly back into `"Why's Hubble pausing?"`. (Only if Chief strictly requires spoken `"so"` should the take instead submit `"..., so why's Hubble pausing?"` as an anchor phrase and explicitly authorise a clean word-boundary tail cut before the second `"why's"`.)
3. **Explicitly authorise pure dead-air (`<= −45 dBFS`) inter-sentence silence trimming to `0.18–0.22 s` (`< 0.25 s`) in a separately named/hashed assembly VO derivative:**
   - Raw NAS WAV remains preserved untouched; zero speech cut, zero time-stretch, zero padding. Aligns directly with `STUDIO_PLAYBOOK.md` line 114 (`trim the sentence-1 VO pause ... to <0.25 s`) and guarantees zero `>= 0.25 s` join failures and zero `>= 0.50 s` `4–8 s` stall on the first pass without repeated speculative TTS spend.

*(Mathematical footnote on zero-spend `v03` reuse — NOT recommended under current rules: `v03` cannot meet the `22.0–24.0 s` floor by any compliant edit. Trimming `v03`'s 5 pure silences to `0.20 s` and cutting the hard-truncated `"so"` cleanly after `"detectors."` at `20.660 s` where RMS hits `−56.9 dBFS` yields **`18.601 s`**, with `"Here,"` at `14.320 s` = `76.99%` and `"seven to nine"` at `7.00–7.72 s`. That zero-spend path is strictly unavailable unless the elected Chief explicitly waives J4433's `22.0 s` Keeper floor down to `gate_shorts_open.py`'s `16.0–19.0 s` `DUR_BAND` AND explicitly authorises both pure-silence trimming and cutting `"so"` at `20.660 s`.)*

## 6. Holds & Untouched State

- Parked `J4906` for elected Chief decision (`jobs.py block J4906 --agent gemini --reason "parked for Chief: ..."`).
- Note: Codex's J4903 local branch (`codex/j4903-hubble-retake`, `8be5cc3a35`) remains unpublished locally per `J4903`'s own publication-approval hold; this PR publishes only Gemini's independent `J4906` review artifacts (`jobs/reviews/J4906/REVIEW.md` and `EVIDENCE.json`).
- `J4423` remains held (no source approval or amendment).
- Zero ElevenLabs spend, zero retakes, zero edits to NAS files, zero renders, zero YouTube/Buffer operations.
