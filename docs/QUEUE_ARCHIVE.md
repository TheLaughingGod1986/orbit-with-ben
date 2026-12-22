# Queue archiving (J6667)

This implementation is prepared for Chief review. Daily archiving is off unless
`STUDIO_QUEUE_ARCHIVE=1` is explicitly set on the relay. This change does not
compact the live queue, enable that flag, or rewrite existing git history.

`python3 scripts/jobs.py archive` reports eligible records without changing files.
After approval, `python3 scripts/jobs.py archive --apply --agent relay --git`
performs one serialized metadata transaction. The relay can run that command once
per UTC day, in slot zero before dispatch, after all worker checkouts are updated
and the opt-in flag is enabled. A failed command is retried at the next boundary;
only a successful transaction records the daily marker.

Only `done` and `cancelled` jobs whose latest recorded change is strictly more than
21 days old are eligible. Unknown/malformed change times stay in the active file.
Every field of every nonclosed job is checked for job-ID references, including
nested values and prose; referenced closed jobs stay active. This intentionally
retains more records than a check of `after` alone.

Records go to `jobs/archive/queue_YYYY-MM.json`, grouped by their latest change's
UTC month. Files may gain records; existing records never change. Archives are
written with atomic replacement and fsync before the active queue is replaced.
A crash can leave equal copies in both places, which the shared reader deduplicates.
A retry removes the duplicate active copies without appending them again.
Conflicting copies, duplicate archive IDs and reused `next_id` values are refused.

`queue_store.load` returns the complete logical queue, including archived jobs in
their real closed state. Queue writes validate every archived record and omit it
from the active file. Archived jobs cannot be reopened or edited: create a linked
follow-up instead. `next_id`, focus, complete records, dependency/review/approval
lookups and board counts are preserved. The board's compact ID index carries the closed job's name and state, so old
job links still open outside the runnable list. Recent completed results remain
available through the existing completed-job rows.
The CLI `jobs.py show` resolves the complete original record.

Update readers on every worker and board builder before enabling compaction.
Do not roll back to readers that only read the active file after activation.
If a metadata transaction stops before committing, the next metadata writer
proves the leftover archive/queue edits under the existing studio lock, before
the clean-tree guard. The proof requires canonical writer bytes, exact equality
with HEAD's complete logical queue (including next_id and focus), unchanged
existing monthly records, and new rows that satisfy the age/reference and
UTC-month rules; every dirty archive file must carry at least one new row (an
empty or row-less archive is refused). A dirty queue.json alone is accepted only
as a logically identical re-serialization (an interrupted de-duplication).
Once proven, those edits hold nothing HEAD lacks, so they are restored to HEAD
(new archive files removed) and the caller's write runs on fresh main as usual
(J6687, after J6681 F1/F2/F4/F5). Recovered files are never committed by another
writer: main never holds an archive without its de-duplicated queue, a stale
local HEAD cannot block a write to a job added elsewhere, and a concurrent spend
row is still settled. Re-run `jobs.py archive --apply --git` to archive; it is
idempotent from a clean tree and commits archives and queue together.
Unrelated edits, conflicting index versions, missing files and symlinks are refused.
Compaction does not rewrite JOBS.md because the logical board is unchanged.
A rejected push uses the existing verified-commit rollback and retry.
Existing clean-main and privacy/identity guards still apply.
Readers outside Python (07_Content-Ops/scripts/field-order-dispatch.ts) read the
monthly archives too, so archived completed reads are never re-queued.

Reproduce the disposable rehearsal with:

```sh
python3 scripts/measure_queue_archive.py --out /tmp/queue-archive-measurements.json
python3 -m unittest discover -s scripts -p test_queue_store.py
```

The measurement copies the queue into temporary repositories, checks every logical
record and the board's job list, state index, completed rows and daily/weekly
counts, then measures three same-kind edits in each shape. It reports queue bytes,
write-only time and load/write/local-commit time. It excludes fetch, push, hooks
and board publication, and is not an end-to-end network benchmark. Full archive
reads and immutable-record validation remain deliberate costs.
