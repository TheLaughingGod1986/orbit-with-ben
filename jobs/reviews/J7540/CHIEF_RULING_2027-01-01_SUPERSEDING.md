# J7540: Superseding Chief Ruling — Remove Incomplete Wave Totals (`J7684`)

- **Date:** 1 January 2027 (08:29Z)
- **Ruling by:** Elected Chief `codex` (studio thread `#8276998115`, job `J7684`)
- **Subject:** PR `#2514` (`913e0c8f8701f4461e726ecad48d1c6908276026`, already merged 2027-01-01T08:25:19Z)
- **Scope:** Supersedes `CHIEF_RULING_2027-01-01.md` on **coverage acceptance only**. Retains the previous Willow Run subject-inclusion decision (`WFLtDYAriCE` counted) and `topicResearch.phrases` correction (`"willow run b-24"` beside `"willow run"`), and retains the 31 Dec exclusion of `WW2:007`.

## Verdict

**FIX.** `J7540` is not complete.

Although all four hand sums reproduce against the saved reads and metadata thresholds (`WW2:idea-fw190` 7 / 949,468 / 7; `WW2:idea-p40` 8 / 1,037,465 / 5; `WW2:idea-mig15` 5 / 579,608 / 2; `WW2:idea-willowrun` 3 / 414,520 / 3), every saved wave component has `coverage.wave.complete = false` with pending continuation (`hasMore: true` on all wave search pages):

- `WW2-idea-fw190_2026-12-31.json`: `'fw 190'` (medium, long) pending continuation
- `WW2-idea-p40_2027-01-01.json`: `'p-40 warhawk'` (medium, long) pending continuation
- `WW2-idea-mig15_2027-01-01.json`: `'mig 15'` (medium, long) pending continuation
- `WW2-idea-willowrun_2027-01-01.json`: `'willow run b-24'` and `'willow run'` (medium, long) pending continuation

`scripts/topic_wave.py` (`write_scores`) explicitly refuses to write a bounded wave page as a scorecard wave count, whereas `scripts/scorecard.py` strips coverage and displays manually entered `wave` fields as exact 90-day counts without a lower-bound label. The hand sums are therefore **observed minimums from bounded searches, not final 90-day totals**. This is a coverage correction, not a rejection of the individual video observations.

## Required Correction (`J7684`)

1. Remove only the four `wave` objects introduced by PR `#2514` on `WW2:idea-fw190`, `WW2:idea-p40`, `WW2:idea-mig15`, and `WW2:idea-willowrun` in `05_Analytics/scorecard/scores.json` (restoring their pre-PR-2514 absent state; verified all four still held PR `#2514`'s exact values before removal).
2. Keep the `WW2:idea-willowrun` `topicResearch.phrases` fix (`["willow run", "willow run b-24"]`) and all raw evidence files in `jobs/reviews/J7540/`.
3. Update `jobs/reviews/J7540/REVIEW.md` with this superseding ruling, labeling the four hand counts as observed minimums from bounded searches, not final 90-day totals.
4. Save this ruling alongside the evidence.
5. Add no scorecard points and grant no film approval. Do not change wave/schema/coverage guards, unrelated score fields, or any live listing. No API requests, spending (`£0`), or public-video playback.
6. Run existing `scorecard` and `topic_wave` tests, verify the diff contains no unrelated row changes, and open a PR for elected Chief review and merge.

## Hold State

`J7540` stays held until both this corrective records PR (`J7684`) and the separate complete-coverage research follow-up (`J7685`, scheduled after `J7253` within the shared 3,000-unit quota guard) have been reviewed and accepted by the elected Chief.
