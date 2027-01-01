# J7624 — WW2 032 Fw 190: v04 → v05 small-fix compare

Claude Code (claudecode, mini-claude-opus-5-5), 31 December 2026. I did not write v05 (Gemini, J7622, ww2 PR #813) and did not check its facts (Codex, J7623, ww2 PR #814). I marked v04 in J7620.

## Inputs

| File | Where | SHA-256 |
|---|---|---|
| `NARRATION_v04.txt` | ww2 PR #811 head `427c7801` | `9a9e696eb48474885957b92d4fb4db50ebcab0dbf41482eed5227c6b26154ba1` (matches brief) |
| `NARRATION_v05.txt` | ww2 PR #813 head `a91c9f4d` (same bytes on PR #814 head `a70b31e4`) | `cd3b0522b55233f481b152974d92470be5f219b1ac22040987c724ea3873f725` (same hash Codex checked) |

## Result: compare passes — only the named fixes changed

`diff` of v04 against v05 shows 11 changed paragraphs and nothing else; the other 63 paragraphs are byte-identical. Each change maps to one fix in `jobs/reviews/J7620/REVIEW.md`:

| Fix | v04 line(s) | v05 line | Check |
|---|---|---|---|
| 1 | 15, 17, 19 | 15 | Exact Chief words, verbatim. |
| 2 | 21 | 17 | Exact Chief words, verbatim. |
| 3 | 127 | 123 | Exact Chief words, verbatim. |
| 4 (F1) | 25 | 21 | "What Lundquist found first" → "The strengths Lundquist found". "found first" gone. |
| 4 (F1) | 37 | 33 | "it would matter later" → "it comes back in this story". A pointer forward in the film; it does come back at v05 line 107 ("a slow electric trim switch") and the IV.F passage. |
| 4 (F1) | 39 | 35 | "When Lundquist later pulled the fighter hard, it would show a sharp catch" → "In hard manoeuvres, however, it had a sharp catch." "later" gone. |
| 5 (F2) | 33 | 29 | "most of all" dropped, nothing else changed. |
| 5 (F3) | 111 | 107 | "heavy elevator shake" → "a heavy elevator, aircraft buffeting and vibration". Two separate things. |
| 5 (F4) | 9 | 9 | "the final page of his report" → "his report's closing recommendation". |
| 5 (F4) | 119 | 115 | "closing page" → "recommendations section". |
| 5 (F4) | 125 | 121 | "exact closing words" → "closing recommendation". The quotation is unchanged. |

No passage was rewritten beyond those lines and no new fact was added: the only content removed is what the Chief's exact Fix 1–3 words drop (8,535 lb, 138 gallons, 15 gallons of oil, 1,750 hp, the 100-octane comparison, the longer line-127 tail). Under the small-fix rule (`05_Analytics/scorecard/README.md`, Chief 31 Dec 2026) no new full mark is needed. The J7620 marks stand: first score 10/10 (6 topic points), script mark 7/8, no 0. The opening inventory the blind second opinion named (v04 lines 15–19) is now one sentence, so that fix is in.

## Facts recheck

Codex J7623 (`FACT_CHECK_J7623_V05.md`, ww2 PR #814 head `a70b31e4`) is **facts-clear** on hash `cd3b0522…`: F1–F4 resolved, no new unsupported fact. Its scope note: line 17 must not be expanded in captions or graphics into a claim that Section IX names 140-grade fuel or that fuel ran out.

## For the Chief

- Final title: **Fw 190: What America Found in a Captured One** (44 characters).
- Thumbnail: close crop of the US-marked captured Fw 190 EB-104, band **400 MPH SHAKE** (buffeting and vibration past 400 mph indicated, v05 line 89). The band and any caption must not say the elevator shakes.
- v05: **14,971 characters** raw (14,824 stripped of line breaks, per SCRIPT.md), 2,458 words, 74 paragraphs, 147 lines; about 16:23 at 150 wpm.
- Recommendation: v05 is ready for the Chief's lock decision. Not locked by me. No VO, GBP 0.

ww2 PRs #811–#814 and OWB PR #2499 stay open for the Chief.
