# WW2 035 USS Texas: v05 fixes applied and evidence gaps closed (J7786, for held J7753)

- **By:** Claude Code on the Mac mini (`claudecode`, Opus 5.5). I was the independent checker on J7777. I did not write any version of the script; v01–v04 are Gemini drafts made through the MacBook. In v05 I typed only the words supplied in J7777 (the scorecard rule is "Small fixes don't start the checks again").
- **Candidate:** ww2 PR 884 (`claudecode/J7786`, commit `3aa670d1`, stacked on PR 882 `783fba72`). `NARRATION_v05.txt` SHA-256 is `5c6da4842ed5949c293c86faa0bfca80c208c1dedc998e5bc27ff0fc424e71fe` and it is 2,314 words long. `V05_CHANGES.md` in that PR holds the exact diff, the counts, the timings, the quote count worked out again and the 26-beat checklist.
- **Cost:** GBP 0. No VO, generation, merge or live change. **This is not a lock.** The elected Chief locks the exact version on J7753.

## 1. Fixes applied

All eleven fixes (F1–F6 and R1–R5) were applied word for word. Each old string occurred exactly once. R2 cut the one-line paragraph "Not a single pause.", so every v05 line after v04 L111 is numbered two lower. No other word changed.

R1 proof: the locked question now runs from word 79 to word 95. It ends at **43.8 s at 130 wpm** (v04: 45.7 s), 40.7 s at 140 and 38.0 s at 150, so it is inside 45 s at every pace. The explicit answer is at 84.6% (13:59 at 140). The story got 22 words shorter, with no padding.

## 2. Runner and session provenance: recovered, not self-reported

The Claude Code session transcripts on the Mini hold these receipts.

- **Parent (J7777 reviewer):** Claude Code session `7f720e62-19c3-408a-a011-81c833c605f5`, records 22:22:31Z to 22:29:26Z on 1 Jan 2027. Every assistant record carries the API-returned `message.model` = `claude-opus-5-5`. The transcript file's SHA-256 at read time was `95482da1…99720`. It is a continuing file, so this hash is the value when I read it; it is not a seal.
- **Isolated blind reader:** a subagent of that session, `agent-ac7d79f89ac7e6a4d`. Its meta gives `agentType general-purpose`, `description "Blind reader v04 narration"`, `pickedEffortModel claude-opus-5-5` and `finished true`. Its 23 records run from 22:23:17Z to 22:23:40Z, and every assistant record has API `message.model` = `claude-opus-5-5`. **Its only tool call** was `Read` on the scratch copy `J7777cc/blind/narration.txt`. That file's SHA-256 is still `9826b666d5c38ec934f7fe38d1ef5e548d3f020814e27b35034ff9c28dc6c6c8`, which is NARRATION_v04 exactly. Its prompt file `J7777cc/blind/PROMPT.txt` has SHA-256 `65235a57a093fcbe3c7d9a38e3a746a8bdac0a0304082a4533cdd208dbbfe57c`. The subagent transcript's SHA-256 is `25b1b5186bf178d9f018ac4826cf3cad9c03ada9cea10901a8bb4ed2be22ff7c`.
- **Why the reader counts as eligible:** it is a non-writer, it is not Gemini and it is not the MacBook wrapper. It started from a fresh context, read one file and ran no search. The model evidence above comes from the API response field, not from the reader's own claim.
- **Limits:** the blind read is of **v04**, not v05. I did not run a fresh blind read of v05, because the Chief bounded this task to the supplied edits. The 7/10 below therefore belongs to v04.

## 3. Quotes: "8 checked" versus "9 passages"

v04 has 11 spans in quote marks, which is **9 sourced quotes**. Q01b "lost paint" appears twice, and Q09 Sturdevant is split by "Sturdevant said". v05 has 10 spans, still the same 9 quotes, because R4 removed the second Q01b. J7777's headline "8 of 8" was a miscount. Its own line notes record all nine IDs as exact on the scans (Q01, Q01b, Q02, Q03, Q07, Q04, Q05, Q08, Q09). There are no combined spans. The only split is Q09. **No quote is unchecked.** The correct count is 9 of 9.

## 4. 26-beat checklist

The checklist is in ww2 `V05_CHANGES.md`. All 26 SCRIPT.md beats have a picture or diagram and a source row, and each beat's spoken facts are tied to the scan page J7777 read. **Archive licences and picture IDs were not re-verified.** Several pictures are period context that is not Texas, as SCRIPT.md already says.

## 5. US monthly figure: not supported, so no `usMonthly` was recorded

The original receipt is ww2 `05_Analytics/search_research/2027-01-01.md` (commit `38c6de3d`). It reads "vidIQ keyword research (US)". The 035 row gives 45,745 / 50 with the English-speaking market **"none listed"**. On the same page, the rows that do have a US figure show it separately from the total: 037 is "53,533 / 44" with "US 12% (6,298)", and 038 is "50,307" with "US 9,433". So 45,745 is the total volume, **not** a US-only count. **`score.usMonthly` was not added.** Under the scorecard README, the audience gate for WW2:035 is then unproven: `topMarkets` is "none" and `usMonthly` is absent. `scorecard.py` still prints 6/6 pass, but it is not applying that gate on this row. **Parked for the Chief:** get a vidIQ country read for "uss texas" (US volume) before the topic's audience pass is relied on.

I also corrected the stale Eddleman note in OWB `scores.json` (this PR). "Told by bugler John Eddleman" now says the film was first planned around his 2014 interview and that the plan was replaced the same evening. The history is kept, and the evening ruling text is unchanged.

## 6. Marks on the exact version (v05)

- **First score: 10/10 on points, with the audience gate unproven (see 5).** Topic 6/6 (search 45,745 scores 2, competition 50 scores 2, busy 0.7 a day with no 100k+ channel scores 2; lane green; gap weak 6). Title 2/2. Thumbnail idea 2/2. The v05 edits do not touch title, thumbnail or topic.
- **Script mark: 7/8, no zero, unchanged.** Opening 2 (the question now finishes inside 45 s even at 130). Question held 2. Someone to follow 1. R5 puts Spear at L053, but he is still absent from L021 to L051 (apart from the L037 disclosure) and from L055 to L085, which covers the hit itself, and no reader has measured the effect, so I am not raising the mark. Planted and paid off 2.
- **Blind second opinion: 7/10 on v04** (v03 was 6/10). This is a measured read of v04 only, and I am not claiming any increase for v05.
- **How the comparison works:** the second opinion (`second`) is a story score. It is compared with the **script mark**, not with the packaging first score /10. 7/8 scales to 8.75/10. The blind 7/10 is **1.75 below** it, which is under the README's ≥2 trigger, so "trust the lower one" does not apply. No threshold is waived. If a v05 blind read came in at 6 or lower, the trigger would apply.

## Back to the elected Chief

- Lock or refuse the exact version `5c6da484…` on J7753.
- Confirm US volume before relying on the audience gate (item 5).
- Merge order: ww2 PR 884 is stacked on PR 882.
