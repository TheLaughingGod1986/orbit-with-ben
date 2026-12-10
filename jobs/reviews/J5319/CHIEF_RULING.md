# J5319 — Atlantic Wall claims review: FIX

10 December 2026. Reviewer: codex, elected acting Chief (relay checked before ruling).
Scope: WW2:021 script v02 and its independent claims check. GBP 0.

## Decision

Keep J5319 held. Do not merge WW2 PR #403 as an accepted claims pass, lock the script, or start narration. The report is useful evidence, but it contains an incorrect timing inference and leaves unsupported claims. Absence of contradiction is not verification under Field Order History Rule 5. No standard-history waiver is granted for the 17 UNVERIFIABLE entries.

Reviewed the job body, result and entire history; PR #403's entire one-file diff at `37886d2ab76aba4c96e0f5cbc85b9a813555e921`; v02 narration at PR #399 head `c102df934c6ef0f10e279ea099fe2771356accf3`; J5318 requirements and J5320 scope. Both PRs remain open. PR #403 is owner-authored, same repository, targets main, and its check was green. Green CI does not resolve the factual issues. WW2 has no AGENTS.md in this checkout; its own studio/RULES.md and the supplied studio safety rules govern this review.

## Required disposition

- **F1, P43:** confirmed. Remove the unguarded/straight ascent. The writer must describe working past mines and using the small draw's cover while under fire. The official account explicitly describes resistance. Do not turn a gap between strongpoints into an undefended bluff.
- **F2, P27:** use a paraphrase within the first day or two, consistent with Harrison's forty-eight-hour account. Do not retain an exact twenty-four-hour assertion on an unopened Ryan/Lang attribution. This is a source mismatch, not proof that Rommel never expressed a different estimate elsewhere.
- **C1:** remove the implication that Seventh Army's entire frontage was fifty miles; refer to Normandy's landing beaches.
- **C2:** remove the specific cement-train claim unless directly sourced; use a supported account of rail disruption.
- **C3:** prefer High Command approval; do not equate the cited OKW passage with a documented personal order without further evidence.
- **C4:** source the orchard, thermite and destruction details individually or remove the unsupported detail. A general reference to incendiary grenades does not itself prove their composition or every gun's fate.
- **C5:** represent Roosevelt and the battalion commanders' decision without implying the source proves he acted alone.
- **C6:** require British/Canadian official evidence for each named action and timing. Do not generalise a timetable across all three beaches from US histories.
- **C7 and K4:** return to the checker. The review joins two separate parts of Omaha Beachhead chapter 4: the approach-clearing paragraph starts from the gap around 1000, then describes work over the next two hours; the later 1130 passage concerns reduction of the remaining defences. They do not establish 1130 plus two hours = 1330. Do not implement the suggested six-to-seven-hour rewrite on this arithmetic. Distinguish approach clearance, infantry passage and usable vehicle routes, and cite the relevant passage for each. Retain broad wording only when the source supports it; no falsely precise replacement.
- **All 17 UNVERIFIABLE entries:** obtain opened primary/official evidence with exact quotations and URLs, or explicitly recommend removing/softening the claim. Split compound entries so one supported detail cannot clear the entire row. Recheck the 2,400-mile figure because it also anchors the title and opening.
- **Coverage:** audit the 52-paragraph narration against the final table, including claims not separately covered in the current check (for example P44's thin rear walls/steel doors and the categorical claims about visible obstacles and reconnaissance coverage). An entire paragraph does not pass merely because one number is verified.

## Direct source checks

Opened 10 December 2026:

- [Omaha Beachhead, chapter 4](https://www.ibiblio.org/hyperwar/USA/USA-A-Omaha/USA-A-Omaha-4.html), printed pp. 67–70: Spalding's section faced mines and fire and used covered terrain. Printed pp. 81–84 distinguish the approach work from the later strongpoint reduction. The report's C7/K4 timing conclusion is not justified by combining those passages.
- [Harrison, Cross-Channel Attack, chapter VII](https://www.ibiblio.org/hyperwar/USA/USA-E-XChannel/USA-E-XChannel-7.html), printed p. 249: supports the first forty-eight hours as Harrison's account of Rommel's expectation.

This is a targeted Chief audit, not a claim that all 29 VERIFIED rows were independently reverified in this session. The source-repair worker must preserve valid findings and repair the table without rewriting spoken lines.

## Follow-up and gates

Queue an independent facts repair for claudecode (not Gemini, excluded by the original brief), then a script revision dependent on that repair. The checker updates PR #403 or explicitly supersedes it; the writer produces v03 with narration/script parity and an updated source map. Any unresolved row returns as an explicit source-or-cut decision, never a passed row. The writer then requests independent changed-line verification and a fresh stranger read of the actual final version before lock. J5320 may review v02 now, but its result cannot silently approve later changes.

Keep all existing credit/date holds, the exact-query volume gap recorded by J5318, the picture-plan requirements and final script-lock gate. No YouTube, Buffer, generation or narration action is authorised here. Parent hold and exact follow-up job IDs are recorded in the queue; the follow-up work starts when its inputs are ready, not at the hold's verification date.
