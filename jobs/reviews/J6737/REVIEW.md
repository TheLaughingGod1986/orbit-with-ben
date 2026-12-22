# J6737 — Independent Film Score and Join Review: WW2 019 P-38 Lightning (`v02`)

- **Reviewer:** `gemini` (independent of builder `codex`, J6717)
- **Date:** 2026-12-22
- **Candidate reviewed:** `WW2:019` `v02` comparison cut on held local branch `codex/J6717-p38-v02` (head `b57ce0c`), deliverable `p38_cut_captions_v02.mp4` (`269,558,295` bytes, SHA-256 `2cb862b372168f57868d44b1ff25dbab0e83de35929dabed24cfea0de2196300`, `1068.84 s` / `17:48.84`, `26,721` frames at 25 fps). All six NAS files listed in `NAS_MANIFEST_v02.json` were independently re-verified for existence, byte size, and SHA-256, and the worktree SRT matches the NAS SRT byte-for-byte.
- **Recommendation for elected Chief:** **`FIX`** (small, zero-spend, zero-narration picture/chapter cleanup before Ben's watch — two unabsorbed sub-0.5 s archive-photo flash tails at Joins A and B, plus an orphaned Chapter 3 title).
- **Independent film score (`scripts/film_score.py`):** **`8 / 10`** (no `0`s; up from `7 / 10` on `v01d`; meets the advisory `8/10` ready bar — provisional until the 24 December readout `J5436`).
- **Scope / authority guard:** Recommendation only; no Chief PASS, no merge, no publication of the held `codex/J6717-p38-v02` branch (separately awaiting Claude Code privacy review), no upload, no change to scheduled `v01d` (`ccoolnATNbw`), no spend, and no new narration.
- **Perception boundary:** This review inspected rendered stills extracted directly from `p38_cut_captions_v02.mp4` and `fixed_joins.jpg`, plus SRT captions, timeline/provenance JSON, and `ffprobe`/loudness/QA reports. **No audio listening or moving-video perception was performed or is claimed.** Under the existing Chief ruling, Ben's watch remains the sound-and-motion check.

---

## 1. Independent Film Score (`v02`, `1068.84 s` / `17:48.84`)

Rubric: `orbit-with-ben/05_Analytics/scorecard/README.md` and `scripts/film_score.py` (`passMark: 8`, no `0`s; advisory until `J5436` on 24 Dec).

| Check | Score | Measurement (`v02` SRT & Timeline) | Evidence & Timestamps |
|---|---:|---|---|
| **Opening** | **2 / 2** | `storyStarts: 29`, `answerGivenAway: false` | Ralph Virden's fatal P-38 dive opens at `0:00` (`00:00:00,080`); controls lock in a high-altitude dive at `0:29` (`0:26–0:35`, ≤ `0:40`). Two-part question posed `0:36–0:43`: *"What could hold a fighter's nose down against a pilot's full strength, and what would finally let pilots pull out?"* Neither shock-wave physics nor dive-recovery flaps are revealed in the first minute (`0:43–1:00` introduces Major Signa Gilkey's late-spring 1941 warning dive). Opening 60 s holds five full-bleed archive photos (`0:00–0:43.60`), one `6.84 s` schematic (`V4_1`, ≤ `8 s` FOH Rule 1), then archive photos past `1:00`. |
| **Question held** | **2 / 2** | `questionAsked: true`, `answeredAt: 833` (full verdict `947`) | `75%` of `1068.84 s` = **`801.63 s` (`13:21.63`)**. Question 1 (why controls locked) is explained `04:05–06:13`. Question 2 (last asked in first minute: *"what would finally let pilots pull out?"*) introduces dive-recovery flaps at `13:08` (`788 s`), completes how they restore lift and deploy at **`13:53–14:07` (`833–847 s`, `77.9%–79.2%`** — exact counterpart of `v01d`'s `16:06` / `966 s` mark shifted `-133.32 s`, now past `75%`), finishes operational rules and June 1944 delivery at `15:14` (`914 s`, `85.5%`), and lands the full qualified verdict (*"Was the dive beaten? ... within its limits, a pilot now had a tool to counter the dive"*) at **`15:47` (`947 s`, `88.6%`)**. Passes `≥ 75%` under either boundary. |
| **Someone to follow** | **1 / 2** | `followed: "partly"` | Ralph Virden opens (`0:00–0:25`, recalled `0:46`, `3:34`, `6:06`) and closes (`16:56–17:01`), while Gilkey (`0:47`), John Stack (`3:35`, `7:31`), Kelly Johnson (`7:16`), Schweinfurt/55th FG (`8:52`), Yamamoto/Mitchell/Bong/McGuire (`10:21–12:00`), and Albert Erickson (`12:35`) rotate through the middle. Cutting `3:47` tightens pacing, but Chapters 3–4 (`8:01–12:00`, `22%` of runtime) still roam across theaters without one continuous protagonist. |
| **Planted & paid off** | **1 / 2** | `payoffs: ["Virden's death, 0:00 and 17:00"]` | One clear early-plant-to-late-payoff: Ralph Virden's fatal November 1941 dive (`0:00–0:22`, recalled `6:06`) returns at `16:56–17:01` (*"Langley's tunnel tests of the Lightning had begun a few weeks after Ralph Virden died"*). *(The Aug 1945 AAF manual at `1:29–2:43` recurs at `9:29`, `14:30`, and `15:28` as a cited source rather than a planted narrative clue; the Mar 1942 flap concept / 1944 wait at `7:31–8:00` returns at `14:09–15:14` but is planted mid-film at `42%`. Strict rubric marking holds `payoff` at `1/2`, matching `v01d`'s standard.)* |
| **Pictures** | **2 / 2** | `longestPicture: 12.0` | Independently verified across all `134` cuts in `EDIT_TIMELINE_v02.json`: longest single cut is **`12.00 s`** (`300` frames, row `12`, `archive_51`, `01:29.44–01:41.44`, ≤ `12 s`); zero adjacent duplicate assets; archive share `62.64%` (`≥ 50%`); minimum canonical-asset repeat gap `72.32 s` (`≥ 60 s`). *(Does not excuse the two sub-0.5 s Join A/B flash cuts flagged in §2.)* |
| **Total** | **8 / 10** | `ready: true` (provisional) | Improves `v01d` (`7/10`) by lifting `question` from `1/2` (`74.5%`) to `2/2` (`77.9%–88.6%`). |

Proposed `film_scores.json` measurement block (for Chief to adopt only if/when a `v02`/`v02b` cut replaces `v01d`):
```json
{
  "cut": "v02",
  "seconds": 1069,
  "measured": {
    "storyStarts": 29,
    "answerGivenAway": false,
    "questionAsked": true,
    "answeredAt": 833,
    "followed": "partly",
    "payoffs": ["Virden's death, 0:00 and 17:00"],
    "longestPicture": 12.0
  }
}
```
*(Packaging score is unchanged from `v01d` — `titlePlain: true`, `titleHook: true`, `thumbReads: true`, `thumbSameStory: true`.)*

---

## 2. Inspection of Joins A–D, Repeat Repairs, Absorbed Tails, and Chapters

### A. Four joins (transcript, silence margins, and rendered stills)

All four joins cut on complete sentences inside measured VO silences (`≥ 0.327 s` margin on every side, `JOINS_v02.json`; `289` embedded caption cues match `p38_en-GB_v02.srt`, zero clipped words in `TRANSCRIPT_JOINS_v02.json`). However, inspecting `EDIT_TIMELINE_v02.json` and rendered stills from `p38_cut_captions_v02.mp4` revealed **two unabsorbed sub-half-second archive flash tails at Joins A and B**:

| Join | `v02` time | Silence margins (L / R) | Transcript flow | Picture transition (rendered stills inspected) | Verdict |
|---|---|---|---|---|---|
| **A** | `09:24.920` (`564.92 s`) | Cut 1: `0.520 s` / `0.542 s`; Cut 2: `0.374 s` / `0.410 s` | *"Army planners hoped that would be enough."* → *"High-altitude escort also narrowed the dive margin."* Reads cleanly. | **DEFECT — 0.44 s flash cut:** `row 69` (`archive_51`, ends `564.92 s`) → **`row 79` (`archive_59`, `564.92–565.36 s`, `0.44 s` / `11` frames, `P-38J-10-LO, 1944`)** → `row 80` (`V37_1` dive-margin chart, `565.36–572.68 s`). `row 79` is an orphaned tail from the deleted Join A paragraph (*"The newer model, the J, cooled that air better..."*) flashing during the silent beat right before `V37_1`. | **FIX** |
| **B** | `10:20.600` (`620.60 s`) | Cut 1: `0.327 s` / `0.331 s`; Cut 2: `0.407 s` / `0.425 s` | *"...combat rarely went above twenty thousand feet."* → *"Range showed on the eighteenth of April, nineteen forty-three."* Reads cleanly. | **DEFECT — 0.48 s flash cut:** `row 86` (`archive_32`, ends `620.60 s`) → **`row 92` (`archive_30`, `620.60–621.08 s`, `0.48 s` / `12` frames, `P-38 Lightnings in flight, 1943`)** → `row 93` (`V43_1` Southwest Pacific map, `621.08–627.24 s`). `row 92` is an orphaned tail from the deleted Join B engine-out paragraph (*"In a Lightning, the pilot cut the fuel to the bad engine..."*) and also causes 1 of the 7 polish low-detail warnings. | **FIX** |
| **C** | `15:15.320` (`915.32 s`) | Cut 1: `0.516 s` / `0.553 s`; Cut 2: `0.435 s` / `0.425 s` | *"...a long wait for an airplane."* → *"Was the dive beaten?"* Reads cleanly. | **CLEAN:** `row 129` (`archive_11`, ends `915.32 s`) cuts directly to `row 136` (`archive_60`, `P-38 Lightning in flight, 1944`, `915.32–921.72 s`, `6.40 s`). Stills at `915.36 s` and `918.0 s` (and `fixed_joins.jpg`) confirm zero leftover flash of absorbed `0.68 s` schematic stub `row 135`. | **PASS** |
| **D** | `15:47.440` (`947.44 s`) | Cut 1: `0.420 s` / `0.392 s`; Cut 2: `0.458 s` / `0.466 s` | *"...a pilot now had a tool to counter the dive."* → *"Just over 10,000 Lightnings were built..."* Reads cleanly. | **CLEAN:** `row 139` (`archive_57`, ends `947.44 s`) cuts directly to `row 146` (`archive_10`, `Lockheed outdoor assembly lines, c. November 1942`, `947.44–953.00 s`, `5.56 s`). Stills at `947.48 s` and `950.0 s` (and `fixed_joins.jpg`) confirm zero leftover flash of absorbed `0.52 s` schematic stub `row 145`. | **PASS** |

Root cause verified in `build_p38_v02_J6717.py` lines 62–67: the stub-absorption loop hardcoded only `[(135, 136), (145, 146)]` (schematic tails at Joins C/D) and missed the two sub-half-second archive tails `(79, 80)` and `(92, 93)` at Joins A/B.

### B. Four existing-photo repeat repairs (rendered stills & provenance verified)

All four replacement shots use live-verified US Federal PD photos already cleared in `03_Picture/ARCHIVE_PROVENANCE.md`, render crisp full-bleed 16:9 with clean bottom-left identity captions, and maintain `≥ 72.32 s` canonical-asset spacing (`canonical_asset_id`, `asset_id`, and `master_sha256` all verified `≥ 60 s`):

1. **`row 84` (`09:53.48–10:04.72`, `11.24 s`):** `archive_51` → `archive_26` (`AAM 11965`, `364th Fighter Group P-38Js, England, 1944`, from row `76`). Crisp aerial formation over clouds; matches European escort narration. **PASS.**
2. **`row 85` (`10:04.72–10:16.00`, `11.28 s`):** `archive_50` → `archive_58` (`AAM 12257`, `P-38 Lightning, 1943`, from row `8`). Crisp airfield P-38; min gap to next `archive_58` (`row 101`) is `72.32 s`. **PASS.**
3. **`row 136` (`15:15.32–15:21.72`, `6.40 s`):** `archive_25` → `archive_60` (`AAM 3288`, `P-38 Lightning in flight, 1944`, from row `15`). Crisp color P-38 in flight starting cleanly at Join C. **PASS.**
4. **`row 147` (`15:53.00–15:58.04`, `5.04 s`):** `archive_11` → `archive_23` (`NMUSAF Iceland 1st FG`, `1st Fighter Group P-38Fs, summer 1942`, from row `4`). Crisp airfield lineup following assembly lines at Join D. **PASS.**

*(Minor non-blocking metadata note: `EDIT_TIMELINE_v02.json` retains the pre-substitution `cue_text` text on rows `84, 85, 136, 147`, though `asset_id`, `canonical_asset_id`, `master_sha256`, and rendered on-screen `identity_caption` are all correctly updated.)*

### C. Chapters and technical probe check

- Independent `ffprobe -show_chapters` on `p38_cut_captions_v02.mp4` confirms all seven embedded chapter boundaries match `CHAPTERS_v02.json` (`0:00`, `0:43`, `3:16`, `8:01`, `10:16`, `12:13`, `15:47`, ending `1068.84 s`). *(Note: `TECHNICAL_PROBE_v02.json` recorded streams and format only, omitting `-show_chapters`.)*
- **DEFECT — Orphaned Chapter 3 title:** Chapter 3 (`8:01–10:16`, `481.16–616.00 s`) is still titled **`Chapter 3 — Too Cold for the Job`** in `CHAPTERS_v02.json`, `CHAPTERS_v02.txt`, and the embedded MP4 chapter track (`id=3`), even though Join A removed the entire freezing-cockpit / spark-plug passage (`9:25–10:51`). Across all `322` spoken words of `v02` Chapter 3, `"cold"`, `"freezing"`, `"frost"`, and `"spark"` appear **0 times**; the chapter now covers why the Army kept flying the P-38 in North Africa/Europe and how high-altitude escort narrowed its dive margin.

---

## 3. Raw Picture QA & Polish Gate Mapping to Field Order History Rules

The raw tool exits are preserved verbatim (`GATE_SUMMARY_v02.json`):
- **Raw `picture_qa`:** **EXIT `1` (FAIL)** — `55` failed rows of `134` cuts (`41` Orbit two-use-cap + `14` Orbit picture-kind), `10` warning rows (`PICTURE_QA_RAW_v02.txt`, `picture_qa_v02.json`).
- **Raw `polish_gate`:** **EXIT `0` (PASS)** — `0` failed rows, `7` low-detail warning rows (`POLISH_GATE_RAW_v02.txt`, `POLISH_GATE_v02.json`).
- **Audio/captions (`MEDIA_CHECK_v02.json`):** **PASS** — video/audio duration match (`1068.84 s`), `289` embedded caption cues match SRT, mix `-15.47 LUFS` / `-0.83 dBTP`, continuous original music bed with 3 s end fade and `4 s` max bed dip (`< 6 s` threshold).

Independent assessment against `ww2/studio/RULES.md` (which states Orbit With Ben's rules do not apply to Field Order History):

1. **`41` Orbit reuse-cap failures (`appears 3..6 times, limit 2`):** **Not applicable to FOH.** FOH Rule 1 governs archive use by archive share `≥ 50%` (`62.64%` PASS), hold duration `≤ 12 s` (`12.00 s` PASS), and canonical-asset repeat spacing `≥ 60 s` (`min gap 72.32 s`, `0` violations PASS).
2. **`14` Orbit picture-kind failures (`diagram`/`schematic`/`chart`/`labelled`):** **Allowed under FOH Rule 1.** Rows `6 (V4_1), 13 (V7_2), 31–32 (V16_1–2), 38–40 (V19_2, V20_1–2), 63 (V29_2), 80–82 (V37_1–2, V38_1), 148–149 (V68_1–2), 154 (V70_3)` are code-drawn schematics/charts. Verified: opening schematic `V4_1` is `6.84 s ≤ 8 s`; `V70_3` (visually inspected) sits between archive photos (`archive_61` and `archive_18`) with zero job IDs or compliance boilerplate.
3. **`7` Polish Gate low-detail warnings (and `2` warn-only Picture QA low-detail rows):** Six rows are `archive_30` (rows `3, 16, 29, 49, 92, 138`, edge density `0.0259–0.0267` vs film p5 `0.0274`) and one is `archive_01` (row `160`, `0.0254`). Visual inspection of rendered frames (`26.6 s` and `1065.5 s`) confirms both are sharp, crisp aerial P-38 photographs whose low edge density comes solely from open sky/cloud area — **false positives, acceptable under FOH rules** (and row `92` disappears once Join B's flash is absorbed).
4. **`8` Picture QA map/concept full-size warnings:** All eight rendered frames extracted from `p38_cut_captions_v02.mp4` were inspected visually — `V13_2` (r26, `3:28`), `V27_1` (r56, `7:38`), `V31_1` (r66, `8:58`), `V43_1` (r93, `10:24`), `V43_2` (r94, `10:31`), `V44_2` (r96, `10:49`), `V45_1` (r98, `11:07`), `V49_1` (r107, `12:18`). All eight are clean, legible, dark-slate code maps/timeline with zero clipped or colliding labels, zero orphaned pointer arrows, zero internal job IDs, and no split-panel gutter defect. **All 8 PASS FOH Rule 1.**

---

## 4. Recommendation & Exact Fixes (for Elected Chief Decision)

**Recommendation: `FIX` (fast zero-spend `v02b` rebuild before Ben's watch by 27 December).**

The narrative cut itself works well and lifts the film score from **`7/10` (`v01d`) to `8/10` (`v02`, ready under the advisory rubric)** with clean sentence joins, clean repeat repairs, and FOH Rule 1 compliance. Two small, concrete defects from the trim should be fixed in one quick pass (~5–10 min, zero spend, zero new narration) before putting the comparison cut on Ben's watch:

1. **Remove the two sub-half-second orphaned archive flash tails at Joins A and B (`build_p38_v02_J6717.py`):**
   - **Join A (`09:24.92`, `564.92–565.36 s`):** Absorb `row 79` (`archive_59`, `0.44 s` / `11` frames) either forward into `row 80` (`V37_1`, `7.32 s → 7.76 s`, starting cleanly at `564.92 s`) or backward into `row 69` (`archive_51`, `5.24 s → 5.68 s`).
   - **Join B (`10:20.60`, `620.60–621.08 s`):** Absorb `row 92` (`archive_30`, `0.48 s` / `12` frames) either forward into `row 93` (`V43_1`, `6.16 s → 6.64 s`, starting cleanly at `620.60 s`) or backward into `row 86` (`archive_32`, `4.60 s → 5.08 s`).
   - Both options keep max hold `≤ 12.00 s`, keep archive share `≥ 62.55%` (vs `50%` floor), preserve `≥ 72.32 s` canonical repeat spacing, and eliminate both 11–12 frame visual flash cuts plus one polish low-detail warning (`row 92`).
2. **Rename orphaned Chapter 3 (`8:01`) in `CHAPTERS_v02.json`, `CHAPTERS_v02.txt`, and the embedded MP4 chapter track:**
   - Replace `"Chapter 3 — Too Cold for the Job"` (orphaned when Join A removed the cold-cockpit/spark-plug passage) with a title matching the retained `8:01–10:16` narration, e.g. `"Chapter 3 — Combat Before a Cure"` or `"Chapter 3 — Escort on a Narrow Margin"`.
3. *(Optional hygiene while touching `build_p38_v02_J6717.py`)*: Include `-show_chapters` in `TECHNICAL_PROBE_v02.json` and update stale `cue_text` strings on repaired rows `84, 85, 136, 147` in `EDIT_TIMELINE_v02.json`.

**Handoff to elected Chief (`J6717` / `J6738`):**
- Decide whether to run this quick `v02b` fix before Ben's watch (recommended) or send `v02` as-is with the two sub-0.5 s flashes noted; either way, Ben's watch (by 27 December) remains required for sound and motion before any decision to replace scheduled `v01d` (`ccoolnATNbw`, Tue 29 Dec 17:00Z).
- Held branch `codex/J6717-p38-v02` remains untouched and awaiting Claude Code privacy review.
