# J4117: review of the J4113 recorded-passage alternate (KEEP the sequence), 29 Nov 2026

Claude Code (`claudecode`), covering the review lane as a worker. This rules on which recorded passage to use. It is not a Short PASS, not UAT, and not a Chief final OK. Text and word timings only. No audio was heard and no moving picture was watched.

## Inputs checked

- `codex/j4113-short` @ aaa689a233: `jobs/reviews/J4113/REPAIR_SELECTION.md` and `SOURCE_AUDIT_2026-11-29.json`, read in the local worktree. The branch was not pushed.
- main: `jobs/reviews/J4113/CHIEF_REVIEW.md` (FIX).
- 034 locked alignment `pluto_frozen_heart_vo_v03/stt_raw.json`. I re-hashed it myself: sha256 `af85f3b6…5df7`, which matches the audit and SHORTS_PLAN_v01.
- 034 locked script `pluto_frozen_heart_script_master_v03.md` (lines 20, 62, 69).
- The rules applied: STUDIO_PLAYBOOK "OWB-2026-11-E1", the Keeper one-question rule, "Two lines, then one hard fact" and the planet named in sentence 1; RULES.md for 22–27 s, 55–65 words and the single overlay.
- The existing Pluto Shorts: 034 short01 (Test A opening, v02 builder), 034 short02 (water-ice mountains, raw 441.66–482.39), and the public standalone `gmzaCfJF1gA` "Why Does Pluto's Giant Ice Heart Have Zero Craters?".

## The 031 rejections

I accept them. The rejected windows in REPAIR_SELECTION are specific, and no unused 031 opener names Earth and lands its surprise within 1.5 s. The 031 v05 cut remains FIX and should not be re-rendered unchanged.

## 034 sequence: word times I re-read myself (offsets from each sentence's start)

| # | Raw window | Text | Notes |
|---|---|---|---|
| 1 | 364.80–367.62 | Was Pluto a frozen fossil where nothing changes? | 8 tokens. Pluto 0.16–0.50, frozen 0.72–1.06, fossil 1.18–1.52. Largest internal gap 0.12 s. The previous word ("closed?") ends at 364.04, a clean 0.76 s gap. |
| 2 | 109.70–123.30 | With an equatorial diameter of 2,377 kilometers, Pluto is one-fifth the width of Earth, two-thirds the diameter of Earth's moon, and half the width of the United States. | 28 tokens. Previous word ends at 108.80 and the next starts at 124.44, so the sentence lifts cleanly. Largest gap is 0.52 s after "kilometers," which falls at output 8.06–8.58, just outside the 4–8 s no-pause window. |
| 3 | 369.64–375.96 | When the pictures came down, scientists were surprised by the paradox of how active Pluto's surface is today. | 18 tokens. Starts after "Wrong." (ends at 369.00), a clean 0.64 s gap. |

With a 0.06 s lead, 0.18 s joins and a 0.60 s tail, the edit runs 23.76 s. Sentence 3 starts at 16.84 s, past the 70% mark of 16.632 s. "active" lands at 21.22 s. Last word to loop point is 0.60 s, under the 1.2 s limit. First word at 0.06 s is within ≤0.15 s. The breath after sentence 1 is 0.18 s, under 0.25 s. Pluto is named at 0.22 s, inside 0–2.5 s.

## Rulings

1. **Surprise (E1 ≤1.5 s): passes, measured at word onset.** The surprise phrase is "frozen fossil". In the output, "frozen" runs 0.78–1.12 s and "fossil" starts at 1.24 s. Both onsets are inside 1.5 s, but the phrase finishes at 1.58 s. I measure at onset, the same way E1 measures "first word". The assembler's E1 record must list both values (onset 1.24 s, end 1.58 s) and must not call it an end-time pass. Do not trim the lead or speed up the speech to move the end time.
2. **Word count: 59 spoken words, inside 55–65.** The alignment has 54 tokens, and "2,377" is one of them. The locked script line 20 has it spoken as "two thousand three hundred and seventy-seven", which is 6 words, so 53 + 6 = 59. If a counter splits the hyphenated words (one-fifth, two-thirds, seventy-seven), the total is 62. The token's 2.34 s length fits six spoken words. I have not heard it, so the assembler's Scribe/caption count on the cut stem is the measurement that counts.
3. **The answer is real, not filler: KEEP the order.** Sentence 3 answers the yes/no question honestly (no: the surface is active today), and it comes after 70%. Sentence 2 earns its place: it is the line-2 hard number (2,377 km) that sentence 1 bridges into, and it sets up the "paradox" sentence 3 names (a world smaller than our Moon should be dead). Without sentence 2, "paradox" would refer to nothing. Do not add "Wrong." (368.52–369.00). After sentence 2 it would sound like it contradicts the size facts. Before sentence 2 it would bring the answer before 70%.
4. **No duplication; existing slots stay as they are.** None of the windows overlaps short01 (the opening, which ends at "…and solved that mystery.") or short02 (441.66–482.39). The question is not the public `gmzaCfJF1gA` idea (why the heart has zero craters). The new Short never says heart, craters or glacier. Its subject is the frozen-relic belief against the whole surface being active. Short01 (Mon 21 Dec) and short02 (Wed 23 Dec) keep their slots. A third 034 Short would be the plan's reserve slot (25 Dec or later), and only a separately authorised scheduling job can pick it. That job checks the one-Short-a-day rule and the R3 rule against whatever is live then.

**Verdict: KEEP the three-sentence sequence 1→2→3 exactly as proposed.** Use existing words only, no new VO, no change in speed.

## Concrete assembly action (J4113 reopened)

Build a new, separately named 034 Short, `10_Shorts/short03_frozen_fossil/` (v01), from `pluto_frozen_heart_vo_v03.wav` using the three windows above, with a 0.06 s lead, 0.18 s joins and a 0.60 s tail (23.76 s).

- Frame 0 is moving, full-bleed Pluto material already used in the long. It must not be PIA19952, which opened `gmzaCfJF1gA`. Follow SHORTS_PLAN_v01 §3 and check native motion and the upscale limit.
- Cut 1 at ≤2.8 s, Cut 2 at ≤4.8 s, and no hold over 4 s.
- A single overlay: a 2,377 km scale bar between about 4.5 and 8.9 s, kept clear of the 9–14 s banner showing the exact long title "Why Pluto's Frozen Heart Has Zero Craters".
- The ending returns to the opening source on real forward preroll, with the terminal-loop contract validated against the actual final framing.
- House music and SFX only.
- Run gate_shorts_open, picture QA/polish, music, decode, captions and word count, the full E1 record (including both surprise values), title verification and the phone-size frame check.
- Copy to the NAS and verify hashes. Keep 031 v05 and its evidence untouched.
- Then submit for independent review. Splice cadence needs a reviewer with demonstrated `audio_input`, and motion needs one with `moving_video_input`.

No spend, upload, schedule, privacy or rule change.
