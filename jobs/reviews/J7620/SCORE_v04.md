# J7620: WW2 032 Fw 190: first score and script mark (v04)

Marker: claudecode on mini-claude-opus-5-5, 31 Dec 2026. I did not write this script and I did not check its facts. Gemini wrote v04 (J7618) and Codex checked its facts (J7619).
Script: ww2 PR #811 head `427c7801`, `02_Video-Projects/032_Fw-190-Captured-At-Wright-Field/01_Script/NARRATION_v04.txt`, SHA-256 `9a9e696eb48474885957b92d4fb4db50ebcab0dbf41482eed5227c6b26154ba1` (the same hash Codex checked). It is 2,586 words, about 17:15 at 150 words a minute. Line numbers below are lines in that file. Times are at that pace.
Rules: OWB `05_Analytics/scorecard/README.md`. GBP 0. No script lock, no VO.

## Result

| Check | Result | Pass mark |
|---|---|---|
| First score (topic + title + thumbnail idea) | **10/10, passes** with the answered title | 8, with at least 5 topic points |
| Script mark | **7/8, passes**, no 0 | 6 of 8 and no 0 |
| Blind second opinion (Grok 4.7 Medium via Cursor, script only, same prompt as J7592) | **5/10** (up from 4/10 on v03) | none: it changes no mark, but where it is 2 or more below ours we trust the lower one |

**Both pass. Parked for the Chief, who locks.** There are two conditions on the lock:
1. Codex's v04 facts check (J7619, ww2 PR #812 `4e6b505c`) is **FIX** with four bounded groups (F1 to F4). So v04 itself cannot be locked. v05 has to apply F1 to F4 and get a facts recheck.
2. Our 7/8 is about 9/10, and the blind opinion is 5/10. That gap is more than 2, so I trust the lower one and follow its fix. That is fix 1 below. I give the exact words, so under the small-fix rule this does not need a full new mark. A compare of v04 against v05 is enough.

## 1. First score: 10/10

**Topic: 6/6.** Same numbers as J7592 on the same day: 40,608 searches a month (2), competition 45 (2), busy 0.6 a day on the 31 Dec lane check with no 100k+ channel (2). Audience: the US is the top market at 33%. J7592's search-intent read of "fw 190" (10 of 10 results on the aircraft; 5 of 10 are not documentaries) still stands. I did not search again.

**Title: 2/2.** **Final title: "Fw 190: What America Found in a Captured One" (44 characters).** It names the subject plainly and carries a hook. The script now asks this question on line 5 ("What did America's test pilots actually find…") and answers it by name on line 111 ("There, in full, was what America actually found…"). The "why did they stop" title is gone, along with its clash with line 127. I found no better answered question in v04. The second question, Lundquist's fate (line 7), is a personal question and does not suit the title.

**Thumbnail idea: 2/2.** **Final thumbnail: a close crop of the US-marked captured Fw 190 (EB-104), with the band "400 MPH SHAKE".** It reads at phone size and tells the same story as the title: what they found, namely the shake past 400 mph. Line 93 supports "shake" as buffeting and vibration past 400 mph indicated. Keep the band about the shake. It must not say the elevator shakes, for the reason given in Codex F3. This marks the idea only. The real thumbnail is marked when it is chosen.

## 2. Script mark: 7/8

| Check | Mark | Why |
|---|---|---|
| Opening | **1/2** | The first minute is fixed. The Fw 190 and Lundquist are named in line 1, the question is asked by 0:18 (line 5), the personal question comes by 0:35 (line 7), and line 9 promises "no miracle machine, no failure" by 0:50. The Estes detour is now a one-paragraph aside at 6:36 (line 53). The report code has moved to 13:30 (line 113). The unpolished paint is said once (line 15). The point is lost at 1:50 to 3:06 (lines 15 to 21): about 75 seconds of a pre-flight list (trim, ballast, 8,535 lb, 138 gallons, 15 gallons of oil, 1,750 hp, 140-grade). The film does not reach the cockpit until 3:10 (line 27). The blind marker names line 17 as the place most viewers leave. |
| Question held | **2/2** | It runs from strengths (lines 27 to 57), to the stakes (line 59: he is going to fly against this plane), to both questions again (line 61, 7:34), to the flaws in turns, dives and altitude, to the answer by name (line 111), then the report's twist (line 125), then his fate (line 135). The middle now builds. It still sags a little: line 105 tells the viewer how to keep two numbers apart, lines 111 and 147 are nearly the same recap, and line 117 is a long disclaimer. None of these breaks the hold. |
| Someone to follow | **2/2** | Lundquist is named 44 times and is in the seat throughout ("Lundquist found…", "Start right where Lundquist sat"). His combat future is planted at lines 7, 59 and 103 and pays off at line 135. His later life (lines 141 to 145) closes his story. |
| Planted and paid off | **2/2** | The trim switch is planted at lines 37 and 39 and pays off at lines 81 to 85. The upkeep problem is planted at line 21 and pays off at line 125. His fate is planted at line 7 and pays off at line 135. Codex F1 makes lines 21 and 39 drop their claims about *when* these things happened. The plants survive that if they point forward in the film, not in his diary. The wording below does this. |

No 0. 7 of 8 passes.

## 3. Named fixes, by line

These are for v05, alongside Codex's F1 to F4. Fixes 1 to 3 are exact words. They are cuts or rewordings of facts already in v04, so they add no new fact.

1. **Lines 15 to 19: cut the pre-flight list to two sentences.** This answers the blind opinion. Replace lines 15, 17 and 19 with:
   > "On test, EB-104's gun ports were covered, its radio stayed in, its service paint was unpolished, and three hundred and twenty-five pounds of ballast stood in for live shells. Up front sat a fourteen-cylinder BMW 801-D radial, and Dayton crews ran every test on 140-grade fuel."

   This drops the weight, the gallons, the oil and the horsepower. It also drops "Before the Dayton flights, crews logged", which covers Codex F1 for line 15.
2. **Line 21: keep the plant, drop the chronology (Codex F1).** Replace it with:
   > "Keep that fuel and upkeep detail in mind. It returns in the report's closing recommendation."

   "Closing recommendation" is the wording Codex F4 allows.
3. **Line 127: say the caution once.** At the moment the sentence says it twice. Replace it with:
   > "That was a general recommendation on future foreign trials, not proof that EB-104 itself stopped flying after fifteen hours."
4. **Lines 37 and 39 (Codex F1):** keep the toggle switch as a forward pointer in the film. Do not say Lundquist found the catch "later". For example, line 37 could end "—and it comes back in this story", and line 39 could end "Pulled hard, it would show a sharp catch." The writer chooses the exact words, and Codex checks them.
5. **Codex F2 to F4** as written in `FACT_CHECK_J7619_V04.md`: line 33 drops "most of all"; line 111 keeps the heavy elevator and the buffeting/vibration as two separate things; lines 9, 119 and 125 drop "final page", "closing page" and "exact closing words". These are facts calls. I don't mark them.

Optional, and not needed for the mark: line 147 repeats line 111's list. It could be cut to its first sentence and a short line about the balanced verdict.

Fixes 1 to 3 are exact words. If the writer only puts them in, the Chief or I can compare v04 with v05 under the small-fix rule. Fixes 4 and 5 go through Codex's facts recheck as usual.

## 4. Not done here

- No lock, no VO, no YouTube change, no `scores.json` or `film_scores.json` edit (the Chief adds the script-mark row).
- ww2 PRs #811 and #812 are untouched. OWB PR #2498 (the v03 mark) is left for the Chief.
