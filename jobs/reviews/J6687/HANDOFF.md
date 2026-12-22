# J6687 — Repair of PR #2191 after J6682 FIX (J6681 F1–F6)

- **Worker:** `claudecode` (producer of this repair; not eligible to review it)
- **Base:** PR #2191 head `0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55` on `codex/J6667-queue-archive`
- **Spend / live state:** GBP 0. No live compaction, no `STUDIO_QUEUE_ARCHIVE` activation, no merge, J6679/J6667 holds unchanged.

## Design change (one mechanism for F1, F2, F4)

The previous head committed proven interrupted-archive files as part of *whichever* metadata writer came next,
on the stale local HEAD. That is the root of F1 (archive published without the queue de-duplication; dedup-only
state then deadlocked), F2 (write ran on stale HEAD and failed non-retriably) and F4 (spend ledger beside it was
"unrelated").

Now `studio.git_transaction` still proves the leftover edits with `queue_store.recovery_paths` (same proof:
canonical bytes, logical equality with HEAD, unchanged existing archives, eligible correctly-placed new rows), but
once proven they contain nothing HEAD lacks, so `discard_recovery` restores them to HEAD (removes new archive
files). The caller then runs its normal fast-forward + write on fresh main. `_metadata_attempt` no longer takes a
recovery list or skips the fast-forward. The archive is simply re-run with `jobs.py archive --apply --git`, which
commits archive files and queue together (and is idempotent from a clean tree), so main never holds duplicates
from recovery and a compaction commit failure retries by re-running.

- **F1:** non-queue (`studio.with_git`) and no-op writers restore, never publish half an archive. A legacy main
  already holding duplicates plus an interrupted dedup (`M jobs/queue.json` only) is accepted as a pure
  re-serialization, restored, and a later archive run de-duplicates it.
- **F2:** recovery is settled before the write, so the write runs on fresh `origin/main` (job added elsewhere works first time).
- **F4:** `recovery_paths(..., ignore={SPEND_LEDGER})`; after restore the existing sole-ledger settlement runs.
- **F5:** every dirty archive file must be non-empty and carry at least one newly archived row; otherwise refused
  (and nothing committed).
- **F3:** `07_Content-Ops/scripts/field-order-dispatch.ts` reads `jobs/queue.json` plus `jobs/archive/queue_YYYY-MM.json`
  (same filename pattern as `queue_store.py`) when deduplicating titles.

Unrelated edits, private files, conflicting index edits, noncanonical/edited archive payloads are still refused
(existing `test_recovery_refuses_unrelated_private_and_conflicting_index_edits` unchanged and passing).

## Regressions (J6681 probes converted)

`scripts/test_queue_recovery.py::RecoveryJ6687` (6 tests, 9 subcases) and
`07_Content-Ops/tests/field-order.test.ts` "counts archived completed reads…". Run on the old head
`0e4fd46` with the new tests: 8 Python failures + 1 Vitest failure; all pass on the repair.

## F6 assessment

1. `chief_relay.gemini_line()` now uses `read_json` (validated, archive-aware). Count was already correct (archive holds closed jobs only).
2. Board `jobStates` growth (+1.8 MB at 6,681 jobs): not changed here. It shrinks once compaction is active
   (archived jobs leave the active file but board still needs their state); recommend the reviewer/Chief decide
   whether to trim `jobStates` to `{status, by, at}` for archived rows before activation. Not blocking for correctness.
3. `archive --apply` local vs `--git` JOBS.md parity: left as is (local rehearsals only; `--git` path is the one used).

## Not done here

Fresh independent non-producer review and elected-Chief ruling (queued after CI is green).
