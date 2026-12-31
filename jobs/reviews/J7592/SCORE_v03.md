# J7592: WW2 032 Fw 190 at Wright Field — first score and script mark (v03)

Marker: claudecode on mini-claude-opus-5-5, 31 Dec 2026. I did not write this script or check its facts.
Script: ww2 PR #808 head `ca636943` (it contains PR #807 `f199af7e`), `02_Video-Projects/032_Fw-190-Captured-At-Wright-Field/01_Script/NARRATION_v03.txt`. That is 2,853 words, about 19 minutes at 150 words a minute. Line numbers below are lines in that file.
Rules: OWB `05_Analytics/scorecard/README.md`. GBP 0. No script lock, no VO.

## Result

| Check | Result | Pass mark |
|---|---|---|
| First score (topic + title + thumbnail idea) | **9/10, passes**, but the title point it lost must be fixed (fixes are not waived) | 8, with at least 5 topic points |
| Script mark | **5/8, fails** | 6 of 8 and no 0 |
| Blind second opinion (Grok 4.7 Medium via Cursor, script only) | **4/10** | none: it changes no mark, but where it is 2 or more below ours we trust the lower one |

**The two do not both pass, so I am not parking it for a lock.** By the README, the script is rewritten and marked again. The recording job keeps waiting.

## 1. First score: 9/10

**Topic: 6/6.** Searches 40,608 a month (2), competition 45 (2), busy 0.6 a day on the 31 Dec lane check with no 100k+ channel (2). Audience: the US is the top market at 33%, so it passes.

**Search-intent check, run again here** (YouTube Data API `search.list`, relevance, `relevanceLanguage=en`, "fw 190", 31 Dec; raw rows in `TOP10_fw190.json`). All 10 of the 10 results are about the Fw 190 aircraft (Airfix, Walter's War History Archive, World War Military History, WingsTV, Nigel Woolley, PaddyPatrone, Military Aviation History, Autentic, TJ3 History, Warbirds). None is about a different subject, so the 40,608 searches count as demand for this film. Can-rank (rule 2): 5 of the 10 are airshow, walkaround or tailchase footage and not documentaries, and 5 are from 2019 to 2022. That is more than 3 of 10 old, small or off-target, so it passes.

**Title: 1/2.** The lead title is "Fw 190: Why Did America Stop Testing a Captured One?" (52 chars). It has a hook. The problem is that the script says the opposite at line 169: "That line is a recommendation, not evidence that this aircraft stopped flying after fifteen hours". It says it again at line 191. A viewer who clicks for "why they stopped" is told at the end that nobody showed they stopped.
- **Fix:** use option B from TOPIC_REVIEW.md, **"Fw 190: What America Found in a Captured One" (44 characters)**. The film really is about that: the strengths and flaws in the Wright Field report. With it, the title scores 2/2 and the first score is 10/10. If the Chief wants to keep a question, it has to be one the film answers. "Stop" is not.

**Thumbnail idea: 2/2.** A close crop of the US-marked captured Fw 190 with a three-word band reads at phone size. With title B, use B's band **"400 MPH SHAKE"**, which tells the same story (the dive flaw, lines 123–127). The A band "15 HOURS ONLY?" carries the same "stop" claim as title A and goes with it.

## 2. Script mark: 5/8

| Check | Mark | Why |
|---|---|---|
| Opening | **1/2** | The Fw 190 and Lundquist are named in the first sentence, and the question is asked by about 0:37 (line 7). But the first 30 seconds are a report code ("ENG-47-1743-A", line 5) and "service paint was not polished" (line 3, repeated at line 31). The question is bureaucratic: why a report advised "minimum tests". At about 1:24 (line 13) the film leaves Lundquist for Estes and Krogh for roughly 100 seconds. |
| Question held | **1/2** | The questions are asked again at lines 91 and 171, so they are held on paper. But from about 3:00 to 15:00 the film reads spec sheets and page numbers, trading lines between the Dayton report and the England report ("On page two… on page three…", lines 47–131). The answer finally given is "spare parts were hard to get" (line 167), and line 169 then shrinks it. Nothing raises the stakes in the middle. |
| Someone to follow | **1/2** | Lundquist is named, but after line 29 he barely appears until line 175. It is "the men", "Lundquist's team" and "the two pilots in England", who are never named, while Estes, Krogh and Borsodi each take scenes. His shoot-down and POW twist (lines 177–179) is the strongest human beat, and it comes 17 minutes in. |
| Planted and paid off | **2/2** | Two clean plants with payoffs: the upkeep clue (line 37) pays off in Section Nine (line 167), and the trim switch (line 69) pays off in the tight turn (lines 113–117). Lundquist's fate is planted at line 9 and paid off at line 177. The signposting "Here sits our first clue" is clunky but works. |

No 0. The total of 5 is under 6, so it fails. The blind second opinion of 4/10 is lower than ours (our 5/8 is about 6/10), and it points to the same place: the Estes detour at line 13, and the step back at line 137.

## 3. Named fixes, by line

1. **Line 13 (and lines 15–25):** cut the Estes and Krogh detour out of the opening. Go straight from the questions (lines 7–11) to Lundquist in Dayton (line 27). Keep Estes's "wholesome respect" quote (line 19) as one short aside later, inside the test flights. Both markers named this as the main exit.
2. **Lines 3 and 31:** say "service paint was not polished" once, not twice. Move the report code off line 5. The first 30 seconds should be the plane and the man, not a file number.
3. **Line 7 / title:** make the held question one the film answers with a payoff, not a disclaimer. For example: "What did America's test pilots find when they flew the fighter their bombers feared?" Then lines 167–169 answer it, with the upkeep line as the twist and not the whole answer.
4. **Lines 47–131:** keep Lundquist in the seat. Put the Dayton findings in his name ("Lundquist found…"), and cut the England comparisons to the 2 or 3 that sharpen a point (the trim switch, line 119; the rough engine, line 97). The rest read like a spec sheet: page numbers on lines 49, 51, 59, 63, 65, 79, 95, 99, 105, 111 and 125.
5. **Line 137:** move the "later memory, not a 1944 log" caution into one clause on line 133 or 135. Don't give it a paragraph of its own straight after the one lively scene (the mock dogfight with Borsodi).
6. **Lines 175–179:** plant the shoot-down earlier and more sharply. Line 9 asks "What happened to him there?", but nothing builds it in the middle. One line near the 10-minute mark, about the men who were leaving for combat to fly against this plane, would keep him a person.
7. **Lines 153–163:** cut back the "what this report does not claim" passage. One sentence will do. Line 169 already makes the caution.

These are a rewrite of passages, so the next mark is a full mark, not a small-fix compare. The writer must not be the marker. Gemini wrote v01–v03, so it can rewrite; Codex checks the facts of any new or moved fact. Claude Code can mark v04.

## 4. Not done here

- No lock, no VO, no title change on YouTube, no `scores.json` or `film_scores.json` edit (the Chief adds the script-mark row).
- The ww2 PRs #807 and #808 are untouched.
