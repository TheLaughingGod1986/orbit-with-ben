# Packaging panel decision: HOS 137 Accidental Inventions (J6234 v02 set), J6240

17 Dec 2026. Claude Code (`claudecode`, Claude Opus 5.5 on the Mac mini), worker deciding for the panel. The Chief's PASS stands on this file. No spend, no Studio change, no media edit.

**Inputs read:** `codex.md` (J6237), `gemini.md` (J6238), `cursor.md` (J6239) in this folder; HOS `08_Thumbnail/PICK_J6257.md` (Codex Chief ruling, PR #1198); `11_Upload-Package/Descriptions/accidental_inventions_long_description_v01.txt`; `01_Script/accidental_inventions_script_master_v02.md` Part 01; `02_Voiceover/CHIEF_VO_RULING_J6027.md`; HOS `studio/RULES.md` description order (11 Dec 2026).

**Independence:** Gemini made the J6233/J6234 thumbnails, so its critique is advice, not a sign-off, and it does not author this file (J6240 reroute). Claude Code wrote `cursor.md` while covering the cursor seat; this decision counts that critique as one vote out of three, no more. Where it disagreed with the other two critics, the other two win below. No audio or motion review is claimed.

## Summary

| Item | Panel | Decision |
|---|---|---|
| Title | No two critics agree on any rewrite (Codex keep; Cursor "…Saved Millions"; Gemini "…Scientists Almost Missed") | **KEEP** `Accidental Inventions: 5 Mistakes That Worked` |
| Thumbnail | Codex + Gemini pick B; all three fault C v01; all three fault A's secondary props | **KEEP** the Chief's J6257 ruling: B v01 at upload, A v02 as T&C B, C replaced by C v02 (J6258) under its own panel J6259–J6262 |
| Opening hook (first 30 s) | **All three** agree the spoken open should name Greatbatch's wrong resistor first, not the general question | **CHANGE** at the edit, with existing recorded VO only (below) |
| Description opening | Codex + Gemini: scene-first, drop the spoiler bullets; all three: get the 1956 hook into the first lines | **CHANGE** (exact text below) |
| Description blocks | Codex + Gemini: add Watch next, comment question, 1–3 hashtags (also required by HOS RULES) | **CHANGE** (below) |
| Chapters | Codex + Gemini keep the story-beat names; Cursor wants keyword names | **KEEP** names; re-time on the final cut |

## 1. Title: KEEP

`Accidental Inventions: 5 Mistakes That Worked` (45 chars) stays. It is locked, has 0 collisions (J3503), and the two rewrites offered point in different directions. Cursor's "Saved Millions" is also the stakes line Gemini flags as overstated for Post-it Notes and rubber, so it is not adopted.

## 2. Thumbnail: KEEP (no new build)

- **At upload: B v01 WRONG / RESISTOR** (`2bc9326b…`). Codex and Gemini both chose B and both said they would click it.
- **Test & Compare B: A v02 CRACKED / GLASS** (`0c0158e4…`). All three critics fault A's Petri dish, sticky note and basket, but the elected Chief weighed exactly these reports in J6257 and kept A as a real contrast arm. The critics' rewrites of A also disagree (GLASS HELD TOGETHER / DIDN'T SHATTER / NEVER SHATTERED). That is not grounds to overturn a Chief ruling, so no A rebuild is queued.
- **Third arm: C v01 is out** (all three critics, and J6257 FIX). Its replacement C v02 RESISTOR / STARTED / HEART (J6258, HOS PR #1199) is already under panel J6259–J6262. This decision does not judge C v02.
- No `thumb` job and no THUMB_LEDGER.json row from this decision. Ledger rows are added when a test is actually armed in Studio.

## 3. Opening hook: CHANGE the cut order, with no new VO

All three critics found the same thing: the picture shows the resistor and heartbeat from 0:00, but the voice opens with a general question and an abstract thesis, and doesn't name Greatbatch's mistake until about 0:25.

The script and the Part 01 v01 take are locked (J3687, J6027), and a re-record would cost credit and a fresh VO review. So the fix is made in the edit, using lines already recorded in `hos137_part01_v01`. **No spoken word is changed or added.** One recorded sentence is dropped.

**New Part 01 order (exact recorded lines):**

1. "In nineteen fifty-six, electrical engineer Wilson Greatbatch was building an oscillator to record heart sounds. Reaching into his parts box, he accidentally grabbed a one-megohm resistor instead of a ten-thousand-ohm resistor — one hundred times too large."
2. "Instead, Greatbatch's circuit suddenly pulsed for one point eight milliseconds — less than two thousandths of a second, a tiny fraction of a blink — paused one full second, and repeated."
3. "It matched the exact rhythm of a human heart."
4. "How did five laboratory mistakes survive the rubbish bin and remake the modern world?"
5. "Not by blind luck. Each time an experiment went wrong, a prepared mind paused to ask why the mistake actually worked."
6. "From a beating heart to shatterproof glass and life-saving mould, five lab mistakes saved millions — starting in Buffalo."
7. Then Part 01 continues unchanged from the 0:55 beat (Buffalo VA Hospital, May 1958).

**Dropped:** "What would you expect to hear when you wire a circuit a hundred times off? Silence, or a dead transistor." After line 1, "Instead" still reads as a contrast with the mistake.

Effect: Greatbatch is named at 0:00, "one hundred times too large" lands at about 0:13, and the heartbeat by about 0:25. Under the current order those come at about 0:25 and 0:50. That pays off thumbnail B straight away.

Conditions: the editor keeps natural pauses at each new join (§4 pause rules) and re-times the Part 01 VISUAL MUST beats to the new order; the 0:00 resistor-to-heartbeat shot already matches line 1. The VO PASS path in J6027/J6032 is unaffected because the recorded words are unchanged. Ben's watch remains the listening check on the joins. Gemini's single-critic point that "saved millions" overstates Post-it/rubber is not acted on here (one critic; facts are locked). It is noted for the final package review.

## 4. Description: CHANGE (v02)

Replace the first paragraph of `accidental_inventions_long_description_v01.txt` with this exact text (Codex's rewrite: scene-first, the search phrase in sentence 2, and no pacemaker spoiler):

> In 1956, Wilson Greatbatch fitted the wrong resistor and watched an unexpected pulse appear. His circuit begins five stories of accidental inventions—and the people who investigated what went wrong.

Then, in the HOS RULES order:

- Keep the second paragraph ("Follow five famous lab surprises — …") unchanged.
- **Delete** the whole `In this film:` bullet block (Codex + Gemini: it retells every payoff).
- **Add** `Watch next:` with 1–2 links to matching **public** HOS films, verified public at build time, with no `/go/` links. If none fits yet, leave the block out until final packaging rather than linking a private film.
- **Keep** the chapters exactly as named: `The Wrong Resistor` · `The Hot Stove Spill` · `The Flask That Refused to Shatter` · `The Mouldy Dish` · `The Glue That Wouldn't Hold`. The times stay nominal until re-timed on the final cut.
- **Add** this comment question after the chapters: `Which of these five laboratory accidents surprised you most?` The pinned comment uses the same question.
- Keep Sources and the made-with line. Replace the placeholder "credited per plate at edit" with the real licence-required credits once the picture is final. That is final-package work, not this build.
- **Add** this last line: `#HistoryOfScience #AccidentalInventions #ScienceHistory`

Keep v01 as history; write v02 beside it and point PACKAGE_MANIFEST.json at v02 if the lint allows. No live listing exists, and none is changed.

## Follow-up queued

One £0 HOS job (non-Gemini maker preferred, since Gemini made the thumbnails, though this is text): write description v02 exactly as in §4, and record the §3 Part 01 cut order in the film's edit notes and PICTURE_PLAN re-time, with `check_all.sh 137` passing, in a HOS PR for Chief review. No Studio job: nothing is uploaded yet.
