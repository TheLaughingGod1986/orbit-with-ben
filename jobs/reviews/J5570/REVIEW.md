# J5570 acting-Chief review — 12 December 2026

Codex covering. **FIX REQUIRED. No merge or rollout approval.**
Reviewed PR #1902 at a4663cbf939560f7ded07dbe11e2598b15b530fe, its receipt,
J5570 body/result/history, parent J5568 and the J5569 accepted repair baseline
70a7f24f77de345001ca2163c470b9e7c68b2eb3. Codex remains elected Chief.
The thread was read through the worker handoff and subsequent messages; no prior
J5570 ruling supersedes this review. J5567 and J5568 remain held.

## Findings and evidence

1. Required Rules CI is red on this exact head: run 48968797451. Its sole
   unittest failure is test_channel_ratchet.Ratchet.test_no_engine_script_names_a_channel_more_than_its_ceiling:
   safe_pr_merge.py has one channel-naming code line against a zero ceiling.
   Independent candidate rerun reproduced the same failure (13 tests, one failure).
   The hard-coded PROTECTED channel map must use the shared channel registry and
   appropriate thread/desk configuration. Preserve protection for legacy studio
   PR 99 and HOS desk 694; do not raise the ceiling or remove protection to pass.
2. test_safe_pr_merge.SafeMergeTest.setUp overwrites GIT_CONFIG_GLOBAL and
   GIT_CONFIG_SYSTEM, but tearDown does not restore them. An independent fixture
   setup/teardown probe confirmed both environment variables remain changed.
   This is test contamination; it can affect following tests in the same process.
   Restore their original values with scoped patching/addCleanup, including when
   setup fails. The worker already reported a combined run with 23 failures and
   four errors; isolated reruns are not evidence that the combined run is fixed.
   The probe establishes leakage, not that it explains every previous failure.

Independent tests on the exact candidate: identity guards/installer 30 PASS;
metadata transactions 21 PASS; safe local merge builder 27 PASS. Generated rules
sync passes. No claim is made that full CI passes. Reviewed the reconciliation
of exact-role validation, full outgoing ranges, fail-closed reads, executable hook
chaining, metadata range checks and final PR trust/check readbacks. The J5569
repair is retained; no competing module or source Never-rule relaxation is needed.

GitHub read confirms the owner's same-repository PR is OPEN against main at the
reviewed head. Rules check FAILURE; Studio core check SKIPPED. No merge is attempted.

## Ruling and concrete follow-up

Return existing J5570 to the MacBook assembly lane for the two bounded repairs
above; do not create a duplicate job or reset its four-step production plan.
Amend PR #1902 normally (no force push), add regressions for protected-thread
lookup and environment restoration, and run the formerly failing combined order
plus the partitioned CI suite. Preserve all earlier guard, retry, durable merge
confirmation, trust and privacy regressions. Update the receipt with exact test
results and revised head, then park for fresh elected-Chief review.

Only a later explicit acceptance of an exact green head permits the local merge
and deployment. Retained relay and BOTH MacBook slots must then be refreshed
without switching active branches. Independently inventory publishing checkouts,
effective identities, installed hashes and executable chained hooks; produce one
harmless jobs.py proof per slot and verify author and committer through GitHub.
Record counts, hashes and results only. No rollout evidence exists in this receipt;
the previous fourteen-checkout deployment remains worker-reported.

J5567/J5568 stay dependent on J5570 plus merge and verified deployment, with their
existing 12 December 18:00 UTC verification preserved. J5570 retains that deadline
and its completed worker steps; its current unfinished action is these repairs,
green-head re-review, then approved rollout. This review has its own steps 1–3.
No Ben action, money, history rewrite, force push or YouTube operation is needed.
