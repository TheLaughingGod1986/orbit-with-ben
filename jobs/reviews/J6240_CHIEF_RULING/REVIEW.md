# Chief Ruling — OWB PR #2065 (`J6240`, HOS:137 Packaging Panel `DECISION.md`)

- **Date:** 2026-12-17
- **Decider:** `gemini` (elected acting Chief while `claude` is out until `2026-12-17T14:41:00Z` and `codex` is down until `2026-12-17T14:14:46Z` / Dec 21 usage limit)
- **Producer of PR #2065:** `claudecode` (`claude` family), head `fcaff803cd3d9aceb91a273f355ed35b96ddf338` (`05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/DECISION.md`, sha256 `7a3a76ffb785a238...`)
- **Verdict:** **FIX — DO NOT MERGE PR #2065 AS WRITTEN.** PR #2065 stays open; `J6277` remains blocked pending a revised `DECISION.md` and separate Chief PASS. £0 cash, 0 Flow/ElevenLabs credits, zero thumbnail approval, zero Studio/YouTube changes.
- **Independence & scope:** `claudecode` (`claude` family) authored PR #2065; `gemini` (`gemini` family) reviews PR #2065 against locked HOS channel rules, exact Scribe timings, and merged HOS artifacts. This ruling makes **zero approval or override on Gemini's `J6233`/`J6234` thumbnails**: Codex's independent Chief ruling `PICK_J6257.md` (HOS PR #1198, `09952b99`) stands untouched. Text-only inspection; no audio or moving-video review is claimed.

## Pinned Inputs Audited (`TIMING_CHECK.json`)

- PR #2065 `DECISION.md` @ `fcaff803cd3d9aceb91a273f355ed35b96ddf338`: `7a3a76ffb785a238`
- Panel critiques on `orbit-with-ben` `main`: `codex.md` (`9b384674`), `cursor.md` (`d3776020`), `gemini.md` (`35f906ed`)
- HOS 137 locked script `accidental_inventions_script_master_v02.md`: `d2a359c4`
- HOS 137 Part 01 Scribe word timings `02_Voiceover/J3739_v01/stt/hos137_part01_v01/stt_raw.json`: `2fa0b572`
- HOS 137 Codex thumbnail ruling `08_Thumbnail/PICK_J6257.md`: `73e42223`
- HOS 137 description `accidental_inventions_long_description_v01.txt`: `7dfaebfb`
- HOS 137 Chief-passed picture plan `07_Edit-Project/PICTURE_PLAN_v04.json` (`J6243`, merged `dd0ef898` / `bb2885e4`): `730715ce`

## Section-by-Section Ruling

| Section | PR #2065 Proposal | Chief Verdict | Summary |
|---|---|---|---|
| §1 Title | KEEP `Accidental Inventions: 5 Mistakes That Worked` | **PASS** | Locked (`J3503`, 45 chars, 0 collisions); panel critics disagree on rewrites. |
| §2 Thumbnail | KEEP Codex `PICK_J6257.md` (B v01 launch, A v02 T&C B, C v01 FIX -> C v02 under `J6259`–`J6262`); no new thumb job or ledger row | **PASS** | Cleanly reconciles with `PICK_J6257.md`; no duplicate build, no premature ledger row. |
| §3 Opening hook | Reorder locked Part 01 VO in edit (move Greatbatch to `0:00`, drop `[42.36–49.32]`, push original opening to after `0:67.78`, re-time `PICTURE_PLAN`) | **FIX (BLOCKING)** | Fails spoken continuity (two broken splices), fails all three HOS locked first-minute milestones, misstates actual Scribe timings, and invalidates Chief-passed `PICTURE_PLAN_v04` (`J6243`). |
| §4 Description v02 | Codex scene-first paragraph 1, keep paragraph 2 unchanged, drop `In this film:` bullets, add Watch next / comment question / hashtags, keep Sources unchanged | **FIX (REQUIRED)** | Keeping paragraph 2 immediately spoils `Greatbatch's pacemaker` and all 5 inventions right after paragraph 1's spoiler-free opener; `Sources` lacks `studio/RULES.md` line 227 `— what it backs` text. |

## Detailed Blocking Findings

### 1. §3 Part 01 Locked-VO Reorder — Reject (`TIMING_CHECK.json`)

1. **Two broken spoken splices:**
   - **Line 1 → Line 2:** Line 1 ends `"...grabbed a one megaohm resistor instead of a ten thousand ohm resistor, one hundred times too large."` (`[32.00–41.42]`). Dropping `"What would you expect to hear when you wire a circuit a hundred times off? Silence or a dead transistor."` (`[42.36–49.32]`) leaves Line 2's opening `"Instead, Greatbatch's circuit suddenly pulsed..."` (`[50.28–63.92]`) with no negative expectation to contrast against and creates a back-to-back `"instead of ... Instead,"` clash.
   - **Line 6 → Line 7:** Moving the original opening (`[0.10–23.58]`, ending `"...five lab mistakes saved millions, starting in Buffalo."`) *after* Greatbatch's 1956 heartbeat (`[65.02–67.78]`) and immediately before Line 7 (`"Before then, external pacemakers were the size of a television set..."`, `[68.70–73.88]`) puts `"starting in Buffalo"` after the 1956 Buffalo story has already been told and breaks `"Before then"`'s 1956 antecedent.
2. **Wrong timing claims & hard violation of HOS locked first-minute milestones (`studio/RULES.md` lines 92, 147, 177):**
   - `DECISION.md` §3 estimates `"one hundred times too large"` at `~0:13`, heartbeat at `~0:25`, and continuation from `"the 0:55 beat"`.
   - Exact Scribe timestamps from `stt_raw.json` (`1.00×` raw VO, `0.60 s` joins per §4):
     - Resistor line ends at **`16.52 s`** (not `0:13`).
     - Heartbeat payoff (`"It matched the exact rhythm of a human heart."`) ends at **`34.12 s`** (not `0:25`).
     - **Title question** (`"How did five laboratory mistakes..."`) moves from `0.10–5.62 s` (PASS `<= 8 s`) to **`34.72–40.24 s`** (**FAIL** — violates HOS `title question by 0:08` lock).
     - **Promise** (`"Not by blind luck..."`) moves from `6.46–14.58 s` (PASS `<= 15 s`) to **`40.84–48.96 s`** (**FAIL** — violates HOS `promise by 0:15` lock).
     - **Stakes** (`"From a beating heart..."`) moves from `15.64–23.58 s` (PASS `<= 25 s`) to **`49.56–57.50 s`** (**FAIL** — violates HOS `stakes by 0:25` lock).
     - `"Before then..."` (`68.70 s` in raw VO, not `0:55`) shifts to **`58.10 s`**.
3. **Conflict with Chief-passed `PICTURE_PLAN_v04` (`J6243`) and locked VO:**
   - `PICTURE_PLAN_v04` (`730715ce`, merged `dd0ef898`, Chief-passed `bb2885e4` on 17 Dec) already aligns `P1:01` (`0:00–0:05.92`, oversized wrong resistor + golden heartbeat pulse) to Thumbnail B at `0:00` while keeping all locked script/VO timings and overlays intact. Reordering Part 01 would invalidate `P1:01`–`P1:04d`, `P1:OV01`–`P1:OV11`, and every Part 02–05 chapter offset while `J6247` long-VO sign-off is still pending.

**Required §3 revision:** **KEEP the locked Part 01 VO order unchanged for HOS:137** (no edit splice, no dropped sentence, no `PICTURE_PLAN_v04` Part 01 re-time). Record the panel's unanimous hook critique strictly as a **prospective craft lesson for future pre-lock HOS scripts** (name the concrete thumbnail object/scene in sentence 1 while still satisfying the locked `0:08` title-question milestone *before* script lock and VO recording).

### 2. §4 Description v02 — Two Required Fixes

1. **Remove Paragraph 2 spoiler leak:** Keeping `v01` line 2 (`"Follow five famous lab surprises — Greatbatch's pacemaker, Charles Goodyear's hot-stove rubber spill, Édouard Bénédictus's shatterproof Triplex flask, Alexander Fleming and Oxford's penicillin, and Spencer Silver and Art Fry's Post-it microspheres — and see why prepared minds turned each accident into proof."`) immediately spoils `"pacemaker"` and all five inventions on line 2, undoing Codex's spoiler-free paragraph 1.
   - **Required fix:** Drop `v01` paragraph 2. Codex's two-sentence opener (`In 1956, Wilson Greatbatch fitted the wrong resistor and watched an unexpected pulse appear. His circuit begins five stories of accidental inventions—and the people who investigated what went wrong.`) already meets `studio/RULES.md` line 223 (`2–4 sentence scene-first opening` with the exact neighbour phrase `"accidental inventions"` in sentence 2). At most one brief spoiler-free third sentence may be added if desired, naming zero final inventions (`pacemaker`, `Triplex`, `penicillin`, `Post-it`).
2. **Upgrade `Sources` to `studio/RULES.md` line 227 format (`Author (year), title — what it backs`):** `v01` has `0/5` source lines with `— what it backs`. Revise §4 so `description v02` specifies plain `Author (year), title — what it backs` lines backed strictly by `FACT_NOTES_v02.md` / `SOURCES.md`.
3. **Keep the rest of §4:** delete `In this film:` spoiler bullets; include `Watch next:` with 1–2 verified **public** matching HOS longs (e.g. `frP_YrNShsU` *How Did We Discover X-rays?* and `_C92tIJCk8A` *How Did We Discover Germs?* or `ETynHpIYLeY` *How Was the First Vaccine Made?*, confirmed public in the 17 Dec HOS snapshot; no `/go/` links); keep the 5 story-beat chapter names (noting `v04` 1.00× VO timestamps `0:00 / 2:02 / 4:13 / 5:56 / 8:02` are provisional until the final rendered cut); keep the comment question (`Which of these five laboratory accidents surprised you most?`), honest AI/facts disclosure, final-package image-credits placeholder note, and `#HistoryOfScience #AccidentalInventions #ScienceHistory` as the final line.

## Concrete Next Steps

1. **Keep OWB PR #2065 open (unmerged)** and post this `FIX` ruling on PR #2065.
2. **Queue one £0 revision job for `claudecode` (`kind: review`, `repo: owb`, `needs: mini`)** to revise `05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/DECISION.md` per §3 and §4 above (update PR #2065 or open a clean main-based successor PR) for separate elected-Chief PASS & merge.
3. **Keep `J6277` blocked** with an updated dependency hold naming that revision job + Chief merge, and clarifying that once `DECISION.md` is merged, `J6277` applies **description `v02` only** (zero Part 01 VO splice, zero `PICTURE_PLAN_v04` re-time).
4. All unrelated holds (`J6247` non-`gemini` Chief VO ruling, `J6259`–`J6262` Arm C v02 panel, `J6232` picture commission prerequisites, Ben watch) remain untouched. Nothing needs Ben.
