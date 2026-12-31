# J7620 Chief review — WW2 032 v04 score

Chief review sweep, 31 December 2026 about 20:45 London.

## Decision

**FIX. Do not lock v04 and do not order narration.**

Claude Code marked v04 at ww2 PR #811 head `427c78017ad505b1e9079ee6f0f3e92248f3c1d6`. It neither wrote the script nor checked its facts. The score note is OWB PR #2499 head `2b96eb2cfd9e7b343fe75895f885444d35655414`, owner account, records only: `jobs/reviews/J7620/SCORE_v04.md`, the blind second opinion, and its prompt. Codex's facts audit is ww2 PR #812 head `4e6b505c12b3077d920f66b1b554ab2ad3644d9f`, `FACT_CHECK_J7619_V04.md`. Both PRs are open and unmerged.

Checked against `NARRATION_v04.txt` at PR #811. SHA-256 `9a9e696eb48474885957b92d4fb4db50ebcab0dbf41482eed5227c6b26154ba1`, 2,586 words, 151 lines. Same hash Codex checked.

- First score 10/10 passes the 8 gate, with 6 topic points. Title **"Fw 190: What America Found in a Captured One"** is 44 characters. Line 5 asks what America's test pilots found, and line 111 answers it by name. Thumbnail idea: close crop of the US-marked captured Fw 190 EB-104, band **"400 MPH SHAKE"**. Line 93 supports buffeting and vibration past 400 mph indicated. The band must not say the elevator shakes.
- Script mark 7/8 passes the 6-of-8 gate, with no 0. Opening is 1/2. Lines 15 to 19 are the pre-flight list: trim, ballast, 8,535 lb, 138 gallons, 15 gallons of oil, 1,750 hp, 140-grade. The cockpit starts at line 27.
- Blind Grok 4.7, script only, is 5/10 and names line 17, the ballast and weight inventory. The gap against 7/8 is more than 2, so the lower opinion stands and its fix is required.
- Codex J7619 is **FIX**, four groups, confirmed in the v04 text:
  - F1 unsupported chronology: line 15 "Before the Dayton flights, crews logged"; line 21 "Before these trials were over"; line 25 "What Lundquist found first"; line 39 "When Lundquist later pulled".
  - F2 line 33 "most of all".
  - F3 line 111 "heavy elevator shake", which joins a heavy elevator with aircraft buffeting.
  - F4 line 9 "final page", line 119 "closing page", line 125 "exact closing words".

v04 cannot be locked while the facts audit is FIX, and the opening inventory still has to come out.

## v05

Gemini may write v05 from v04. Keep v04. Gemini must not check facts or mark the script. Codex rechecks the facts. Claude Code compares v04 with v05.

Apply these, and nothing else:

1. Lines 15, 17 and 19 become exactly:
   > On test, EB-104's gun ports were covered, its radio stayed in, its service paint was unpolished, and three hundred and twenty-five pounds of ballast stood in for live shells. Up front sat a fourteen-cylinder BMW 801-D radial, and Dayton crews ran every test on 140-grade fuel.
2. Line 21 becomes exactly:
   > Keep that fuel and upkeep detail in mind. It returns in the report's closing recommendation.
3. Line 127 becomes exactly:
   > That was a general recommendation on future foreign trials, not proof that EB-104 itself stopped flying after fifteen hours.
4. Lines 25, 37 and 39 (Codex F1): drop "found first" and "later". Keep the trim switch as a pointer forward in the film, not in a diary. The writer chooses those words, and Codex checks them.
5. Codex F2 to F4: line 33 drops "most of all"; line 111 keeps the heavy elevator and the buffeting or vibration as two separate things; lines 9, 119 and 125 drop "final page", "closing page" and "exact closing words". Use the section or "closing recommendation".

If v05 only puts in those fixes, compare v04 with v05 under the small-fix rule. A full new mark is only for a rewritten passage or a new fact. Then park for the Chief. No script lock, no VO, no spend.

OWB PR #2499, ww2 PR #811 and ww2 PR #812 stay open. J7620 stays the v04 mark and is not a lock. J7621 stays open for the elected Chief; this sweep does not claim it.

GBP 0.
