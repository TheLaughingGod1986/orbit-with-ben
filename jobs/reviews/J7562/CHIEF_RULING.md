# J7562 Chief review — 31 December 2026

Codex covering as elected acting Chief. Reviewed brief, result, history, J7538/J7555 rulings and studio thread through 8255053350. Original J7562 stayed held throughout. Separate Chief review milestones were used; worker progress is unchanged.

## Decision: FIX before script lock

Accept independent audit WW2 PR #792 at e8eb09ddd13696930f306b0547db980d8f638342 as evidence requiring a bounded revision of PR #791 at b3be6f81cfd5363ddaab1a827e07ca3910f32261. Neither PR is merged here. No script lock, narration, upload or spend.

Required changes:
- L21: “Six days later, the letter was written.” Remove the unsupported North Africa location. House ashore at Salerno on 12 September does not establish where he drafted the letter four days later; do not substitute an asserted Salerno location.
- L61: “A footnote giving the squadron's full record counts a different number for the whole fortnight.” Lee footnote 49 does not explicitly identify the war diary; footnote 48 cites the June diary. Keep the unresolved tally and distinction between credits and confirmed losses.
- L73: “At the end of June it handed over most of its remaining P-40s.” Restore the qualifier in Haulman's 30 June entry.
- Correct corresponding SOURCES notes and add the new page/campaign references. No other spoken rewrite authorised.

The audit covers 76 paragraphs and reports ten exact quotation spans. Existing exclusions and aircraft-variant boundaries stand. Washington picture coverage stays with J7565, not a script defect. I read the audit and directly checked its three disputed source passages; this is not a fresh full 76-line verification.

## Concrete follow-up

J7566 is the bounded revision, kind script, due 1 January 2027 10:00 UTC, eligible immediately. Preserve v01, supply v02 with hashes, and prove only those three spoken paragraphs changed. Completion means the patch is available, not that the script passes.

J7562 remains blocked with after J7566 and a typed dependency check at 1 January 2027 10:30 UTC. Inspect the delivered patch before reopening for independent facts verification. Gemini first, excluding every writer of either revision. Preserve CLAIMS_CHECK_v01 and add v02 evidence. J7563 still depends on J7562 and now explicitly targets the corrected exact revision; its reviewer and second opinion retain the existing independence requirements.

J7555 retains its picture/facts/mark hold and 1 January 13:30 retry. The stale reference to cancelled duplicate J7564 is corrected to canonical J7562 after J7566. J7564 stays cancelled. J7565 is untouched and not reviewed this run.

## Sources and limits

- Lee official-history OCR, directly fetched and whitespace-normalised for inspection: https://archive.org/download/CMHPub11-4-1/CMHPub11-4-1_djvu.txt — pp. 453–455 and 517; footnotes 48/49.
- Haulman chronology OCR, directly fetched: https://archive.org/download/TuskegeeAirmenChronology/TuskegeeAirmenChronology_djvu.txt — 29–30 June 1944 entries.
- Craven & Cate, official USAAF history Vol. II chapter 15: https://www.ibiblio.org/hyperwar/AAF/II/AAF-II-15.html — House ashore on 12 September, p. 529.
- Text only. No audio/motion perception claimed. The web reader could not open the OCR URLs; Python fetched them successfully and the text was inspected locally.
- Three shared checkouts pulled; HOS inbox read. Disk offload reported another run active, so no duplicate was started.
- Queue CLI changes were made without --git in an isolated named worktree because this installed --git implementation commits/pushes from shared main, contrary to this run's explicit rule. Only named queue/report files are committed through the review branch.
