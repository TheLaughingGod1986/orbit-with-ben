# J7797: WW2 039 U-505, focused facts check and fresh blind read of narration v04

**Verdict: FIX.** There are 5 exact fixes below, and 2 of them are facts. This is a worker record, not a lock. J7798 decides the lock. GBP 0, no recording.

- **Reviewer:** claudecode (Mini, Opus 5.5). It is independent of the writer: v01, v03 and v04 were written by Gemini/MacBook (J7760, J7790, J7796). claudecode wrote none of those passages.
- **Candidate:** ww2 PR #888 head `a374929f8272ebeec720dc2f80c0d99e15d294ae`
  - `NARRATION_v04.txt` sha256 `d3bac9097d56261aea1685c32c951d603795c9cf2f607a0933985c461cf06f51` (2,540 words)
  - Reader input `BLIND_READ_INPUT_v04.txt` sha256 `e171fde7b6098159169e5f9746ef228dc46b6a8e9532c0b3e93971037733d10e`. I checked it: it is the title line, a blank line, then a body byte-identical to `NARRATION_v04.txt`. It holds no marks, reviews or advice.
- **Diff checked:** `git diff --no-index` v03 to v04 matches `J7796_V04_CHANGES.md` section 3. Only lines 29–35, 95–107 and 115 changed.

## 1. Fresh blind reader

- **Runner receipt:** a fresh Claude Code Agent-tool subagent (general-purpose) with no prior context, started 2 Jan 2027 about 00:10 UTC. It reported itself as "Opus 5.5 (claude-opus-5-5)".
  - It made exactly 1 tool call: it read the one prompt file. It ran for about 28 s and used 32,436 tokens.
  - I arranged its input before opening J7792/REVIEW.md or ww2 PR #886. The reader saw neither, and no marks, views or revision advice.
- **Prompt file:** `~/_desk/J7797cc/blind/full_prompt.txt`, sha256 `effe8eb91753ea97dbbd8ae46505970676b5729a239cae69d341f6a2d45e35f3`. It is `READER_PROMPT.txt` (the J7791 prompt, unchanged) followed by the reader input above. The full answer is in `READER_OUTPUT.md`.
- **Keep-watching score: 6.5/10.** J7791 gave v03 7/10.
- **First leave line:** "Half an hour earlier, that circle began with Gallery's plan to capture a U-boat alive." It is at word 516 (3:26 at 150 wpm). The reader's reasons:
  - The flashback still follows the peak.
  - "That circle began" is illogical: the circle began when the rudder jammed, not with the plan.
- **Second leave spot:** the 7-knot versus 4½-knot logs line (words 774–779, about 5:09).
- **Question:** asked at words 83–91 (0:33). It is answered at words 2087–2115 (13:54–14:06): "The nine men from Pillsbury did not finish the job alone." The reader still calls this a bait-and-switch, so the J7796 answer-side fix did not cure the mismatch.
- **Handoffs:**
  - The Lange handoff and his later payoff work best.
  - The aft-door mirror works.
  - The Gallery promise works but is buried.
  - Trosino and David on 7 June are "names, not eyes".
  - Lukosius drops out after the collision.
- **Reader's fixes:** reworded question, a new flashback opener, and cutting the knots line. I do not carry all of these forward. See section 3.

## 2. Facts check of the changed passages

I read the sources live on 2 Jan 2027 at the links in SOURCES.md:

- uboatarchive Lange statement
- uboatarchive TG 22.3 report
- Pillsbury report (via SOURCES N10/N16)
- Gallery 26 May 1945 interview (web.archive faq87-3s)

**Quotes in the changed lines, checked word for word:**

| Quote | Result |
|---|---|
| HL1 "Water broke in; light and all electrical machinery went off and the rudders jammed." | exact |
| HL2 "When the boat surfaced, I was the first on the bridge and saw now four destroyers around me" | exact, apart from the source's "surfaced ," space, whose normalisation is already logged |
| HL3 "I ordered the men around me to give three cheers for our sinking boat." | exact |
| G7 "every large swell which came along washed water down the hatch, so that it was necessary to keep the hatch closed while our people were below." | exact |

**Claims in the changed lines:**

| v04 line | Claim | Result |
|---|---|---|
| 29 | U-515 two months before; plan to capture; trained boarders; Gallery on the bridge by radio, boarded 5 June | supported (TG 22.3 report Part One; N7, N18) |
| 29 | "Half an hour earlier, that circle began with Gallery's plan" | **wrong as written.** The plan predates the cruise (the report says they "sailed from Norfolk ... with the avowed intention"). The circle began at surfacing, 11:22½, which is 23 minutes before 11:46. Fix 2. |
| 31 | Chatelain sonar ping, fighters marking the hull, shallow-set depth charges, Lange never saw boarding | supported (TG 22.3 report 1110–1121) |
| 33 | Surfaced 90 s later; starboard turn; blown over the side; raft | supported (1121 D/Cs to 1122½ surfaced; Lange statement) |
| 35 | Ceased fire, 58 survivors, 1 dead, about 7 knots versus about 4½ knots, 11:46 | supported (N10; both speed figures kept per J7761) |
| 95 | Headway lost at tow-wire pass; bow up; hatch almost awash; ruptured aft tank learned later | supported (TG 22.3 report p. 6) |
| 97 | "Commander Earl Trosino and Albert David rushed salvage crews back aboard" | supported ("salvage party ... under Commander Trosino and Lieutenant (j.g.) David") |
| 99 | Abnaki at short stay going ahead; wire bight; 40 ft | supported (report p. 6; interview) |
| 101 | "hauled electric pumps down the hatch on power cables from Abnaki" | **misleading wording.** The source says "rigged electric submersible pumps, with leads from the Abnaki": the cables powered the pumps, they did not lower them. v03 had this right. Fix 3. |
| 103 | Diesels disconnected; props turned the motors as generators; batteries charged; "they" = salvage parties | supported (interview: "the salvage parties ... set the switches ... disconnected the diesel engines") |
| 105 | Rucker arrives 7 June afternoon; 20:00 back to boarding level; 8 June pumps and compressors; full trim evening 8 June | supported (report p. 6; interview "next day ... pumps, the air compressors") |
| 107 | "They plugged the six-inch flood, **kept her motors running**, and bought the time ..." | **contradicts the script and the sources.** Line 41: the boarders pulled the motor switches. Line 63: "Around 13:18, David cut power to U-505's motors and stopped her" (Pillsbury report 1318). v03 said "kept way on". Fix 1. |
| 107 | Gallery cleared the fuse box so the crew could centre the rudder | supported (interview: "moved the rudder amidships by hand"; G6) |
| 115 | "first time since 1815 that the U.S. Navy had boarded and captured an enemy warship on the high seas" | **regression.** Dropping "foreign" changes Gallery's claim. He says: "the first time that the U.S. Navy had boarded and captured a foreign enemy man-of-war ... since 1815. When you say foreign, you eliminate the Civil War." Without "foreign", the Civil War captures are back in play. Fix 4. |

I found no invented sensations, thoughts or dialogue in the changed lines. The unchanged facts checks from J7761 and J7790 stand, because the lines outside the diff are byte-identical to v03.

## 3. Exact fixes, for J7798

**Fix 1 (fact, line 107). This one also fixes the question mismatch while keeping the locked question.**
- OLD: `That is what boarding a sinking U-boat took—and how U-505 stayed afloat long enough to tow her home. The nine men from Pillsbury did not finish the job alone. They plugged the six-inch flood, kept her motors running, and bought the time that saved her from going down. From there, Gallery cleared the jammed fuse box so the crew could center her rudder. Guadalcanal, her salvage teams, the tug Abnaki, and Commander Rucker handled the towing, pumping, battery charging, and tank-blowing that brought her in.`
- NEW: `That is what boarding a sinking U-boat took. Nine men from Pillsbury kept U-505 afloat through her first, worst hour: they plugged the six-inch flood, pulled the wires off the scuttling charges, and held her until the salvage crews arrived. That bought the time for everyone else. Gallery cleared the jammed fuse box so the crew could center her rudder. Guadalcanal, her salvage teams, the tug Abnaki, and Commander Rucker handled the towing, pumping, battery charging, and tank-blowing that brought her home.`
- Sources:
  - The flood: line 21 and the report.
  - The wires: line 25 and the Pillsbury report "six or eight" charges.
  - The salvage boats arrived at 12:40 (N15), 54 minutes after 11:46, before David stopped the motors at 13:18.
- Chief option, not recommended by me: the reader's "What did it take to keep a sinking U-boat afloat long enough to tow her home?" It changes the locked question, so it is the Chief's call. J7796's narrower fallback ("...long enough for the task group to tow her home?") is the same kind of call.

**Fix 2 (logic, line 29, first sentence only).**
- OLD: `Half an hour earlier, that circle began with Gallery's plan to capture a U-boat alive.`
- NEW: `None of this was luck. Captain Daniel Gallery had sailed from Norfolk planning to take a U-boat alive.`
- Source: the TG 22.3 report, Part One.

**Fix 3 (wording, line 101).**
- OLD: `Inside, Trosino and David's crews hauled electric pumps down the hatch on power cables from Abnaki.`
- NEW: `Inside, Trosino and David's crews rigged electric pumps below, powered by cables from Abnaki.`

**Fix 4 (fact, line 115). This restores Gallery's qualifier.**
- OLD: `Gallery checked the records during the tow: it was the first time since 1815 that the U.S. Navy had boarded and captured an enemy warship on the high seas.`
- NEW: `Gallery checked the records during the tow: it was the first time since 1815 that the U.S. Navy had boarded and captured a foreign enemy warship on the high seas.`

**Fix 5 (grammar, line 105, the reader's minor note).**
- OLD: `By eight o'clock that night, 7 June, Guadalcanal never needed her sling.`
- NEW: `By eight o'clock that night, 7 June, Guadalcanal's sling was no longer needed.`

**Reader fix not carried forward:** the reader wanted the 7-knot and 4½-knot lines cut (line 35). Both figures are a J7761 factual boundary, so removing the conflict is the Chief's call.

**Structural note, no exact words:** the reader says the 7 June stretch still has no eyes. Trosino and David have no first-person source (SOURCES.md line 93), so a fix would have to come from Gallery's own 7 June view, such as his report and interview. That would be a new passage needing a new facts check. It is not a small fix.

## 4. Script rubric (non-writer mark; RULES.md rule 7: at least 6/8, no 0)

| Item | Mark | Why |
|---|---|---|
| Opening | 2 | The machine and the danger are named in the first sentence. We are in Lukosius's seat by paragraph 3. The question comes at 0:33. |
| Question held | 1 | It is held to 13:54. The reader still reads the answer as "the question was wrong" (bait-and-switch), and Fix 1 targets exactly this. |
| Someone to follow | 1 | Lukosius, Gallery and Lange hold. Lukosius vanishes after the collision, and 7 June has names, not eyes. |
| Planted / paid off | 2 | The aft door mirrors the strainer lid. Lange's three cheers pay off with "prevented it from sinking". The headway and motors plant pays off on 7 June. |

**Total 6/8, no 0.** That meets the minimum as the text stands. But two fact errors (lines 107 and 115) mean v04 should not lock without Fixes 1 and 4. With Fix 1, I would expect the question item to reach 2. That needs a re-mark after the text is changed, and the independent reader would need to read it fresh.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
