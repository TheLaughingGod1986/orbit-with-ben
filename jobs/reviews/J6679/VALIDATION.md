# J6679 repair validation — 22 December 2026

Worker repair of PR #2191, based on dcfa8a6bc9. Independent Chief review is
required; no merge or rollout is approved. No live compaction, opt-in change,
media work, or credit spend.

The metadata lock now admits only a proven interrupted archive transformation:
canonical JSON writer bytes, complete logical equality with HEAD, eligible new
rows in the correct UTC month, unchanged existing monthly records, and no
unrelated paths, symlinks, missing files or conflicting staged versions. Every
recovered path joins the normal identity-checked, verified metadata commit.
Compaction leaves the logically identical board markdown alone. Empty archive
retries are successful no-ops. Push rejection uses existing verified rollback;
original records remain intact on the published parent.

Disposable bare-remote regressions cover interruption after the first month,
after all archives, after queue replacement and after staging before commit;
commit failure/retry; normal subsequent writes; fresh-clone full record equality;
remote push race and persistent rejection; unrelated payload, conflicting index
and role-identity refusal. Existing metadata transaction regressions are retained.

Both StaleChiefDispatch failures were introduced by the new ID reuse guard:
the shared test helper supplied next_id=100 for J41460/J41461. Reproduced on the
candidate; the unchanged baseline test cases pass with the baseline plain-JSON
reader. The helper now derives next_id from its records. The board approval
fixture similarly derives next_id for J0940/J0941. No uniqueness or Chief
assertion is relaxed and no dispatch production code is changed.

Local core sync, rule sync, status check and Node studio app tests pass.
Detailed Python and exact-head GitHub results are recorded in the handover.

MEASUREMENTS.json re-runs the disposable benchmark on the same 6,669-record
input: 4,096 eligible rows; active bytes 38,383,158 to 15,371,071; all records
and board views identical. Three-sample median load/write/local-commit times
0.903s before and 0.604s after. These exclude network/hook/publication costs;
no live queue was compacted. Eligibility changes with the recorded UTC date.
