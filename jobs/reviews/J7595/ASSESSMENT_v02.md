# J7595: WW2 031 Willow Run, first score and script mark (assessment v02)

**Version note (J7640, claudecode, 1 Jan 2027):** v02 of this assessment, corrected on the Chief codex J7595 ruling of 1 Jan 2027. v01 is in commit `115cb3c939f21691eecf3cde94888b7284643106`. The earlier Chief ruling and history are kept unchanged in `REVIEW.md` and `REVIEW_2026-12-31-2020.md`, and this file does not replace them. Changes from v01: the search timestamp now matches the raw evidence; the can-rank evidence rests only on the three old results (view counts do not show subscriber counts); the "ONLY 24 IN 1942" suggestion is withdrawn (the Chief keeps 24 IN 1942); the Chief's decisions on F1–F7, the Sorensen beat and the comment ask are recorded. The marks are unchanged.

Marked by Claude Code (`claudecode`, mini-claude-opus-5-5) on 1 Jan 2027, about 00:51–01:15Z. I did not write this script (Gemini did) or facts-check it (Codex did). This is a worker mark, not a PASS: the Chief locks the script and orders the narration.

- **Script marked:** ww2 `02_Video-Projects/031_Willow-Run-B-24-Bomber-Factory/01_Script/NARRATION_v02.txt`, SHA-256 `a2c41c0a371e7d277000615639b20c1f352b3791f9b6f733356ebe3a2760c80f` (checked on ww2 main).
- **Title:** Willow Run: Why America's B-24 Plant Nearly Failed (50 characters).
- **Thumbnail idea (from SCRIPT.md):** a tight, bright crop of P1 (`NARA 196389`, the huge Willow Run B-24E final assembly line), with a dark bottom band reading **24 IN 1942** (3 words, no arrows).
- **Length:** 17,431 characters, 2,897 words, about 19.3 min at 150 words a minute.

## Verdict: both marks pass (first score 10/10, script 6/8, no 0). The script only just passes; the fixes below are cuts and wording changes with no new facts.

## 1. Search-intent check (redone, not taken from the ledger)

The signed-out YouTube results page was read at 00:52:43Z on 1 Jan 2027 (`readAt` in `SEARCH_TOP10.json`) (hl=en, gl=US, no cookies). The Data API route could not be used: topic research had already used 2,926 of its 3,000 units for the day, and a search costs 100. The raw results are in `SEARCH_TOP10.json`.

- **"willow run b-24": 10 of 10 results are about the plant**, so its searches are real demand for this film. Three are old (PeriscopeFilm 11 years, The Henry Ford 7 years, Jason Rousseau 14 years). Those three alone meet the can-rank rule (3 or more of the top 10 old, small or off-target). Three other results have low view counts (70, 103 and 466 views). That does not show the channels' subscriber counts, so they are not counted as small channels. Every recent rival uses "a bomber every hour" or "every 63 minutes", and none says "nearly failed".
- **"willow run": 6 of 10 are about the plant.** Three are Willow Smith's song "run!" and one is modern jet footage. This confirms the ledger was right to score the narrower phrase.

## 2. First score: 10/10 (needs 8, with at least 5 topic points)

| Part | Points | Basis |
|---|---|---|
| Topic | 6/6 | `scorecard.py` today: search 13,605 (2), competition 43 (2), busy 0 a day on the 30–31 Dec lane checks, no 100k+ channel (2). The narrow phrase holds up on today's top 10. Audience: vidIQ lists no top markets, so this rests on the ledger's vidIQ **US** figure of 13,605, over the 3,000 US floor. I could not re-read vidIQ from the Mini. |
| Title | 2/2 | It says plainly what the film is about (Willow Run, the B-24 plant) and carries a hook ("Nearly Failed") that no one in today's top 10 uses. |
| Thumbnail idea | 2/2 | Three big words read at phone size, and the failure number tells the same story as the title. The idea stays **24 IN 1942** (three words). The v01 suggestion to add "ONLY" is withdrawn: the Chief rejected it on 1 Jan 2027. The real thumbnail gets marked when it is chosen. |

## 3. Script mark: 6/8, no 0 (needs 6)

| Check | Mark | Why |
|---|---|---|
| Opening | 1/2 | The subject is named in the first sentence and the evidence is strong (24 bombers, "Willit Run?", Tulsa). But line 1 opens on a date and a report being "ordered into print", and the question doesn't come until about 0:51 (line 13). **Fix F1.** |
| Question held | 2/2 | The question "Why did it nearly fail, and what turned it around?" is asked at line 13 and sharpened at line 89 (takeover? Sorensen?). It is answered at line 125 (no takeover), lines 139–153 (blocks, tooling, man-hours) and line 161 (Sorensen leaves). The tooling stretch (lines 67–79) sags. **Fixes F3, F4.** |
| Someone to follow | 1/2 | Sorensen is set up well (lines 3 and 19, the rope, "Cast-Iron Charlie") and quoted three times. But he is absent from about 3:40 (line 35) to 9:20 (line 87), and again to about 16:30 (line 161), so for most of the film we follow the plant, not him. No cut fixes this. It would need a sourced Sorensen beat somewhere in lines 37–160, which is a new fact and would need a facts check. That is recommended, but the script passes without it. |
| Planted and paid off | 2/2 | "Remember that rule" (line 27) pays off at lines 81 and 139. The "second detail to watch", the centre-wing fixtures (line 69), pays off at lines 145–149. The opening's Senate report comes back at lines 117–119. Wilson's snow forecast gets its punchline. The takeover question pays off at line 125. |

## 4. Second opinion: Grok, 6/10

- **How it was run:** Cursor `agent` CLI 2026.12.29-c9d2c23, `--model grok-4.7 --mode ask` (flag accepted, exit 0). It worked in a folder holding only `script.txt` (the v02 narration) and the neutral prompt in `SECOND_OPINION_prompt.txt`. It saw no marks, views, facts audit or title. Its full reply is in `SECOND_OPINION_grok.txt`.
- **Result:** SCORE 6. It would most likely stop at line 67, "Next came the tools." (about 6:50).
- **Comparison:** our script mark is 6/8, or 7.5 on a 10 scale. Grok is 1.5 lower, under the 2-point rule, so our mark stands. Its stopping point agrees with ours: the tooling stretch is the weakest passage.
- **Its cuts:** F3, F4, F5 and F7 below take four of them. On the comment ask, see the note after the fixes.

## 5. Fixes, by line (cuts and word changes only, no new facts)

Under the small-fix rule, each of these needs only a compare of v02 against v03, not a new full check.

- **F1, line 1 (opening).** Replace "The tenth of July, 1943. A Senate report on wartime aircraft output was ordered into print. Its account of Willow Run's B-24 Liberator bombers was blunt." with: "In July 1943, a Senate report on America's wartime aircraft gave a blunt verdict on Ford's giant Willow Run bomber plant."
- **F2, line 17.** Cut the whole line ("In June 1940, as France was falling, Air Corps officers looked to Detroit to speed up warplanes."). Line 21 repeats "In June 1940" and the Air Corps approach straight after it.
- **F3, line 77.** Keep only the first sentence: "Before they finished, Ford's tool men built twenty-nine thousand dies and used no more than fifteen thousand." Cut "They reworked about two thousand four hundred of them. They built twenty-one thousand jigs and fixtures, and only about eleven thousand ever went to work." (Grok 3.)
- **F4, line 147.** Cut "Each fixture was sixty feet long and fifteen feet high." Line 79 already gives those sizes.
- **F5, line 93.** Cut "By the end of December, the official Army tally stood at just twenty-four complete B-24 bombers." Line 5 gives the same tally. (Grok 1.)
- **F6, line 169.** Cut the whole line ("Sorensen left Ford while Willow Run's output was climbing."). It repeats line 161.
- **F7, line 183.** Cut "At its peak, its monthly airframe weight equalled half the German airframe industry's peak monthly total." Line 159 makes the same point. (Grok 4.)

**Not adopted:**
- **Grok 2,** cutting line 69 ("Here is the second detail to watch…"): that line is the plant that lines 145–149 pay off, so it stays.
- **Grok 5,** cutting the comment ask (line 185): that is house format. The Chief kept it (1 Jan 2027).

## For the Chief

- This is a pass at the minimum script mark, with a 1.5-point gap to the second opinion.
- **Chief decisions, 1 Jan 2027 (J7640):** the marks are accepted as the minimum assessment, not a script lock. v03 is to carry exactly F1–F7. No Sorensen beat is commissioned. The comment ask and end-screen line stay. The title stays "Willow Run: Why America's B-24 Plant Nearly Failed" (50 characters). The thumbnail idea stays 24 IN 1942.
- **v03 delivered (J7640):** WW2 PR #822, `NARRATION_v03.txt` SHA-256 `4382f24408b28b28b3747d344ab5325b7e80c2d6ef38a076b00e5752845e235f` (16,827 characters, 2,799 words). The diff and the opening and picture-plan checks are in `01_Script/COMPARE_v02_v03_J7640.md` there.
- Not done here: no script lock, no narration, no ledger or `film_scores.json` edit, no spend. GBP 0.
- The scores.json row `WW2:idea-willowrun` still carries the old working title ("…Bomber Factory Nearly Failed"). The Chief updates it at lock.
