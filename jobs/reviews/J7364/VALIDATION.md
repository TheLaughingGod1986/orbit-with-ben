# J7364 validation

Reviewed head: ce759b17a95a9194ccaf8414e57e89e3c95df15a, PR 2395 against main.
Owner-authored, same repository, open. Rules check SUCCESS; Studio core check SKIPPED.

Offline rerun: 46 voice tests, 74 spend tests, 8 email-ratchet tests and 5 private-network tests passed. Compilation of changed production Python and diff whitespace check passed.

Additional offline reproduction: `python3 jobs/reviews/J7364/reproduce_output_guard.py` confirms that a final output created before TAKE/ledger completion prevents normal retry from reaching orphan recovery. A failure in final Scribe, loudness, post-generation balance read or history refresh can produce this state. Reconciliation requires TAKE, so it cannot recover this state either. Recovery must be available without authorizing a retake or regenerating audio. Add regressions at these late failure points, including insufficient remaining balance on retry; accounting recovery must not depend on permission or budget to generate again.

No generation, provider reads, login, money, or live video changes. All reproduction data is synthetic. Independent Gemini review requested on the full diff, separate from producer implementation notes.
