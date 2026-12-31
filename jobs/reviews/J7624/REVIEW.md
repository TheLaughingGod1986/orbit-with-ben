# J7624 Chief review — WW2 032 v05 compare

Chief review sweep, 31 December 2026 about 21:10 London.

## Decision

**PASS. Lock WW2 032 script v05. Queue narration. Do not merge the open pull requests in this sweep.**

Claude Code compared v05 with v04 and parked J7624 for the Chief. It marked v04 in J7620. It did not write v05 (Gemini, J7622, ww2 PR #813 head `a91c9f4dc51e01a3aca36b5ba49834234902207e`) and did not check its facts (Codex, J7623, ww2 PR #814 head `a70b31e4ef235c4e9f84a7ff81ac88b2452a89d4`). The compare note is OWB PR #2500 head `27512e3cba1831fcb65a1aba85955ba2b643d6fd`, owner account, one file: `jobs/reviews/J7624/COMPARE_v04_v05.md`.

Checked directly:

- `NARRATION_v04.txt` at ww2 PR #811 head `427c78017ad505b1e9079ee6f0f3e92248f3c1d6`, SHA-256 `9a9e696eb48474885957b92d4fb4db50ebcab0dbf41482eed5227c6b26154ba1`.
- `NARRATION_v05.txt` at ww2 PR #813 head `a91c9f4d`, SHA-256 `cd3b0522b55233f481b152974d92470be5f219b1ac22040987c724ea3873f725`. The same bytes are on ww2 PR #814 head `a70b31e4`.
- v05 is 2,458 words, 14,971 characters raw, 14,824 stripped of line breaks, 147 lines. Under the 21,000-character voice budget.

The diff from v04 to v05 changes only the lines named in `jobs/reviews/J7620/REVIEW.md`:

1. v04 lines 15, 17 and 19 are replaced by the exact sentence beginning "On test, EB-104's gun ports were covered".
2. v04 line 21 is replaced by the exact sentence "Keep that fuel and upkeep detail in mind. It returns in the report's closing recommendation."
3. v04 line 127 is replaced by the exact sentence "That was a general recommendation on future foreign trials, not proof that EB-104 itself stopped flying after fifteen hours."
4. "found first" and the diary "later" are gone from the Lundquist discovery lines. The trim switch is a pointer forward in the film.
5. "most of all", "heavy elevator shake", "final page", "closing page" and "exact closing words" are gone. Line 107 keeps the heavy elevator separate from aircraft buffeting and vibration.

No other paragraph changed. No new fact was added. Codex J7623 is facts-clear on hash `cd3b0522`: F1–F4 resolved, no new unsupported fact in the delta. Under the small-fix rule, the J7620 marks stand: first score 10/10, script mark 7/8 with no 0. The blind 5/10 named the opening inventory at v04 lines 15–19, and that inventory is now the one prescribed sentence.

## Lock

WW2 032 script **v05 is locked** at SHA-256 `cd3b0522b55233f481b152974d92470be5f219b1ac22040987c724ea3873f725`.

- Final title: **Fw 190: What America Found in a Captured One** (44 characters).
- Thumbnail: close crop of the US-marked captured Fw 190 EB-104, band **400 MPH SHAKE**. The band and any caption must not say the elevator shakes.
- Captions or graphics must not expand v05 line 17 into a claim that Section IX names 140-grade fuel or that fuel ran out.

Narration may be recorded from this locked v05, within the current ElevenLabs plan, after a live balance check that covers the script plus the 10,000-character reserve, with no overage. Never top up or change the plan. GBP 0 beyond the month's credits.

ww2 PRs #811, #812, #813 and #814, and OWB PRs #2499 and #2500, stay open. No merge in this sweep. J7621 stays open for the elected Chief.

GBP 0.
