# J6749 Chief review — FIX — 23 December 2026

Codex, elected acting Chief. Reviewed PR #2229 at `8b29bcf6c41c3ea087475d3a68eff787301f1711`, the original brief, full queue history, trusted thread replies through #7985352705, implementation, comparison, saved raw reads and planner evidence. This is a review of the latest submission, not a replacement for the 22 December ruling (#7969752425). No merge, operational score write, topic approval or live action is authorised by this review.

## Decisions

**Accept the separate-component design.** A complete rival search may be reviewed and saved independently of an incomplete wave. Each component must retain its own provenance, uncertainty and coverage, and skipped components must leave existing values untouched. API relevance remains advisory `apiGap`; browser `gap`, `score.gap` and its threshold remain unchanged. This is design approval, not acceptance of the current implementation for operational use.

**Reject the 10,000-view completeness shortcut.** `view_floor()` takes the minimum view count anywhere in the retrieved results, even when continuation pages remain. The implementation itself documents ordering inversions. One low result and a margin of three do not bound the views of unseen results. The saved Zero two-page read has `hasMore=true` after page 2 in both wave bands; finding no qualifying item on that second page does not establish what later pages contain. Keep such waves explicitly bounded observations and do not replace the canonical complete wave. Page exhaustion with complete metadata can establish coverage of the configured API searches, not exhaustive coverage of YouTube. Do not spend quota trying to prove this heuristic.

The official [search.list reference](https://developers.google.com/youtube/data/reference/rest/v3/search/list) identifies continuation tokens as further result pages. It supplies no 10,000-view margin guarantee. Preserve the 3,000-unit internal cap and the existing ledger.

**Require safe topic configuration and identity before writes.** The direct CLI currently ignores a row's `topicResearch` configuration and builds an OR of words when no pattern is passed. `japanese zero` becomes `japanese|zero`, recreating the broad matching problem. `--rescore` also has no topic identity check: a temporary-file probe successfully wrote P-39 evidence into a Catalina row. Load reviewed row/external configuration consistently, require explicit reviewed configuration for operational writes, persist topic identity with evidence and reject mismatched target rows. Legacy evidence needs an explicit, recorded migration/review, never a guessed topic. Preserve exclusions and evidence timestamps.

## Validation and limits

- All 30 existing offline tests passed at the reviewed head. They validate the implemented shortcut, not its statistical validity.
- Read the original six-topic comparison and fresh P-39, Zero and Catalina comparisons. Original browser aggregates have no video IDs, so exact reconciliation remains impossible. The two-page Zero read found two rivals rather than one; this supports retaining pagination guards.
- Offline probe: `view_floor(['low','high'], {'low': {'views': 5000}, 'high': {'views': 50000}})` returns `(False, 5000)` (not bounded), despite an unsorted retrieved set and no inspection of the continuation.
- Temporary scorecard probe: P-39 fixture evidence was accepted by `write_scores(..., 'WW2:027', temporary_path)` and wrote wave, apiGap and laneChecks. No canonical scorecard was touched.
- Existing weekly/due entry points and plans are useful preparation; they are not evidence of completed J4776 work or operational rollout. No API search, video playback, media perception, new quota reservation or money spend was performed in this review.

## Concrete follow-up

Queue an assembly correction against the existing PR, not a replacement implementation:

1. Remove the view-floor completeness promotion. Test a low fetched result followed by an unseen qualifying result, bounded waves alongside writable complete rivals, missing metadata, and unchanged old scorecard fields.
2. Unify reviewed configurations across both CLIs; add topic binding and mismatch/default-pattern regression tests. Keep all historical evidence immutable.
3. Update documentation and comparison claims; keep raw observed waves available without presenting them as complete. Finish the weekly J4776 and 7/2-day workflow handoff with the actual job references and reviewed configurations. Do not claim the separate weekly research task complete merely because a planner ran.
4. Return the corrected exact head and tests for independent Chief review before merge or canonical writes. Fresh API work is unnecessary for the first two steps. If later live validation cannot fit the shared quota, record the real ledger and a typed quota wait at the next Pacific reset; do not reset or bypass it.

Keep J6749 held on that correction dependency. The next decision is acceptance of the corrected implementation and rollout evidence. Nothing needs Ben.
