# J6681 — Independent Review of PR #2191 (Queue Archive Repair & Integration Check)

- **Reviewer:** `macbook-2` (Gemini, independent non-producer review)
- **Date:** 22 December 2026
- **Candidate PR:** owner PR `#2191` (`codex/J6667-queue-archive` -> `main`)
- **Reviewed exact head SHA:** `0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55`
- **Merge-base against `main`:** `1dc4b90dbe1937347b64f9f7bdb75112704bf7e5`
- **Recommendation:** **FIX** (retain HOLD on `J6679` and `J6667`; do not merge, compact live data, or enable `STUDIO_QUEUE_ARCHIVE=1` until F1–F5 are repaired and re-reviewed on a fresh exact head with green required CI)
- **Spend / live state:** GBP 0; no live queue compaction, no merge, no archive activation, no hold change on `J6679`/`J6667`, no Ben request.

---

## Executive Summary

The J6679 repair on PR `#2191` (`0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55`) substantially improves interruption handling over `dcfa8a6bc9` and fixes the two CI fixture `next_id` mismatches (`scripts/test_board_approved.py`, `scripts/test_chief_succession.py`) without relaxing ID uniqueness or Chief authority guards. All 216 tested candidate Python regressions (`test_queue_*.py`, `test_metadata_git.py`, `test_board_approved.py`, `test_chief_succession.py`, `test_email_ratchet.py`, `test_no_private_network.py`, `test_git_identity.py`, `test_jobs.py`), the Node board UI suite (`scripts/test_studio_app.cjs`), `core_sync.py check`, `studio.py status --check`, and `git_identity.range_problems` pass on the exact head.

However, independent code audit and disposable bare-remote adversarial regressions reproduced **three High (blocking) defects** and **two Medium defects** in metadata recovery and cross-repo/TypeScript queue readers:

1. **F1 (HIGH):** Non-queue metadata writes (`studio.with_git`, `notes_push.py`, `launch_check.py`, `studio_split.py`) or no-op `jobs.with_git` calls (`reconcile` with 0 changes, `next` when nothing waits) after a `first_month`/`all_archives` crash commit the archive file(s) to `main` without stripping duplicates from `jobs/queue.json`; a subsequent compaction commit failure after deduplicating `jobs/queue.json` then **deadlocks all future `--git` metadata writes** because `recovery_paths` requires `set(recovered) - set(old)` to be non-empty.
2. **F2 (HIGH):** When a local checkout has pending archive recovery on stale `HEAD` (`C0`) and another machine pushes a new job (`J0004`) to `origin/main` (`C1`), `_metadata_attempt` skips `git merge --ff-only origin/main`, runs `write()` against stale `C0`, fails with `no J0004` (`retry=None`), and exits without retrying or recovering.
3. **F3 (HIGH):** `07_Content-Ops/scripts/field-order-dispatch.ts` was missed by PR `#2191` and reads only `jobs/queue.json`. Once >21-day completed Field Order History `48h`/`7d` analytics reads and rules reviews archive out of `jobs/queue.json` (live queue currently has 33 closed WW2 analytics/rules reads, 6 already >21 days old), the daily dispatch will re-queue already-completed Studio reads and rules reviews.
4. **F4 (MEDIUM):** Concurrent background `05_Analytics/ai_spend/ledger.jsonl` appends (routine during picture/VO runs) combined with a pending archive recovery deadlock `studio.git_transaction` because `settle_spend_rows()` only triggers when `SPEND_LEDGER` is the sole dirty line, and `recovery_paths` then rejects `SPEND_LEDGER` as an unrelated edit.
5. **F5 (MEDIUM):** `recovery_paths` accepts and commits spurious empty archive files (`{"version": 1, "jobs": []}`, e.g. `jobs/archive/queue_2026-09.json`) alongside a valid recovery.

---

## Integration Conflict Diagnosis (Candidate Untouched)

- **Result:** **No git merge conflict exists** between PR `#2191` exact head `0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55` and current `origin/main` (`3fa753ed692f9f088dbcf1ad88fabee33300f4eb`).
- **Affected paths:** **None (0 overlapping paths).**
  - Files changed on `main` since merge-base `1dc4b90dbe1937347b64f9f7bdb75112704bf7e5` (4 data files): `04_Audio/elevenlabs_ledger.jsonl`, `05_Analytics/ai_spend/ledger.jsonl`, `JOBS.md`, `jobs/queue.json`.
  - Files changed in PR `#2191`: 27 code/test/doc/review files (`05_Analytics/kanban/board_site/studio_app.js`, `docs/QUEUE_ARCHIVE.md`, `jobs/reviews/J6667/*`, `jobs/reviews/J6679/*`, `scripts/*`). Intersection is empty.
- **Deterministic git verification:** `git merge-tree --write-tree --name-only origin/main 0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55` exited `0` with clean tree `45fc4810451f3a119217ca62ea500ef1e19b66a5` and zero conflict messages.
- **Why GitHub reported non-mergeable / unknown:** Continuous queue metadata commits to `main` (roughly every minute) repeatedly invalidate GitHub's asynchronous mergeability cache on open PRs. During this review, `gh api repos/TheLaughingGod1986/orbit-with-ben/pulls/2191` returned `mergeable: true, mergeable_state: "clean"` once GitHub completed recomputation, and transiently returned `mergeable: null, mergeable_state: "unknown"` immediately after a `main` metadata push.
- **Integration repair plan:** No conflict resolution is required against `main`. Because F1–F5 require code fixes on PR `#2191` anyway, the repair commit(s) should be applied on `codex/J6667-queue-archive` (optionally rebased/merged cleanly onto current `main` using the studio role identity only, never the GitHub merge button), followed by full green required CI and a fresh exact-head independent review.

---

## Severity-Ranked Findings

### F1 — HIGH (Blocking): Incomplete recovery commits duplicates to `main` and deadlocks future metadata writes on deduplication commit failure

- **Files:** `scripts/studio.py:359-424`, `scripts/queue_store.py:211-216`
- **Mechanism:**
  1. Compaction crashes at `first_month` or `all_archives`: `jobs/archive/queue_YYYY-MM.json` is durable on disk while `jobs/queue.json` still holds copies of those archived records.
  2. The next `studio.git_transaction` caller is either a non-queue metadata writer (`studio.with_git`, `notes_push.py`, `launch_check.py`, `studio_split.py`) or a no-op `jobs.with_git` (`jobs.py reconcile --git` with no changes, `jobs.py next --git` when nothing waits). None of these rewrite `jobs/queue.json`.
  3. `_metadata_attempt` stages `paths + recovery` (only the archive file(s) plus the caller's own paths) and pushes to `origin/main`. `origin/main` now stores duplicate records in both `jobs/archive/queue_YYYY-MM.json` and `jobs/queue.json`.
  4. When compaction later runs to deduplicate `jobs/queue.json` and hits a failure before/during `git commit`, only `jobs/queue.json` is dirty (`M  jobs/queue.json`).
  5. Every subsequent `--git` metadata transaction runs `recovery_paths`, which computes `added = set(recovered) - set(old) == set()` and raises `ValueError('archive recovery requires unchanged existing archives and new eligible rows')` (`scripts/queue_store.py:215`). All `--git` metadata writes deadlock with `"metadata --git requires a clean working tree and index"`.
- **Reproduced empirically:** `probe_j6681.py` Probes 1 and 5 (`deadlocked: true`; `dup_ids_still_in_remote_active_queue: ["J0001", "J0002"]`; subsequent `jobs` write and `archive` retry both refused).
- **Concrete repair:**
  - In `scripts/queue_store.py:recovery_paths`, allow pure active-queue deduplication when `added` is empty **if and only if** `jobs/queue.json` is the only modified path, `canonical(before) == canonical(current)`, existing committed archives are untouched, and every row removed from active `jobs/queue.json` is identically present in `old = archives(baseline)` (i.e. strictly reducing committed duplicates without changing any logical record).
  - In `scripts/studio.py` (or a small recovery finalizer called inside `_metadata_attempt`), when recovering archive files without a caller rewrite of `jobs/queue.json`, also strip already-archived rows from `jobs/queue.json` via `queue_store.save(queue_store.load(QUEUE), QUEUE)` and include `jobs/queue.json` in `paths` so `main` never receives duplicated active records from non-queue or no-op recovery.
  - Add disposable bare-remote regressions for non-queue recovery (`studio.with_git`), no-op `jobs.with_git` recovery, and deduplication commit-failure retry.

### F2 — HIGH (Blocking): Pending archive recovery on stale `HEAD` fails non-retriably when `origin/main` adds or updates a target job

- **Files:** `scripts/studio.py:397-413`
- **Mechanism:**
  - When `recovery` is non-empty, `_metadata_attempt` skips `git merge --ff-only origin/main` so recovery commits on local `HEAD` (`C0`), relying on a subsequent push rejection to trigger rollback and retry on `origin/main` (`C1`).
  - However, if another machine pushed `C1` adding a new job (e.g. `J0004`) or changing a job's state such that `write()` returns an application error on stale `C0` (e.g. `no J0004`, `not claimed`, `recheck_of` guard), `_metadata_attempt` returns `(out, err), None` with `retry=None`. The transaction aborts without pushing, never triggers rollback/fast-forward, fails spuriously on an existing remote job, and leaves the checkout dirty.
- **Reproduced empirically:** `probe_j6681.py` Probe 2 (`err: "no J0004"`, `still_dirty: true`, `failed_without_retry: true`).
- **Concrete repair:**
  - When `recovery` is non-empty and `head != remote_base` (`git rev-parse refs/remotes/origin/main`), settle recovery **before** running `write()` against stale `HEAD`: because `recovery_paths` has already proved that local working-tree state is logically identical to committed `HEAD` (and `HEAD` is an ancestor of `origin/main`), commit-and-push recovery standalone (or, knowing `HEAD != origin/main` will necessarily lose the push race, verify `HEAD` is an ancestor of `origin/main`, cleanly discard only the proven-redundant recovery files via `git checkout --` / unlink of newly created proven archive files, fast-forward to `origin/main`, and then execute `write()` on fresh `origin/main`).
  - Add a disposable bare-remote regression where `origin/main` adds `J0004` while the local checkout holds an interrupted archive on `C0`, and verify a `jobs.with_git` update targeting `J0004` succeeds on the first call and leaves a clean tree.

### F3 — HIGH (Blocking): Unupdated TypeScript queue reader `07_Content-Ops/scripts/field-order-dispatch.ts` re-queues completed WW2 reads after archiving

- **Files:** `07_Content-Ops/scripts/field-order-dispatch.ts:44-47`
- **Mechanism:**
  - `dispatchReads` deduplicates daily/48h/7d Field Order History Studio read and rules-review jobs by reading only `jobs/queue.json` directly:
    `const queue=()=>JSON.parse(fs.readFileSync(path.join(queueRepo,'jobs/queue.json'),'utf8')).jobs`
    with the explicit invariant: `// All statuses count: completed/suppressed reads must not regenerate every morning.`
  - `planReads` iterates all public WW2 long videos with `now >= publishedAt + 48h/168h`. Once completed `48h`/`7d` read and rules-review jobs age past 21 days and move into `jobs/archive/queue_YYYY-MM.json`, `dispatchReads` stops seeing them and re-queues duplicate jobs every morning (and again after each 21-day cycle).
  - Live `jobs/queue.json` already contains 33 closed `Field Order History analytics read` / `rules review` jobs, 6 of which (`J3680`, `J3681`, `J3858`, `J3859`, `J4179`, `J4180`) are already older than 21 days as of 22 Dec 2026.
- **Reproduced empirically:** `probe_j6681.py` Probe 7 — archiving 4 completed Nov 2026 WW2 read/review jobs caused `dispatchReads` to re-queue all 4 completed jobs (`requeued_completed_reads` length 4 vs 0 before archive).
- **Concrete repair:**
  - Update `07_Content-Ops/scripts/field-order-dispatch.ts` to read both `jobs/queue.json` and any `jobs/archive/queue_YYYY-MM.json` files (matching `queue_store.py` filename pattern and deduplication), and add a Vitest unit test in `07_Content-Ops/tests/field-order.test.ts` verifying that archived completed reads are not regenerated.

### F4 — MEDIUM: Concurrent `05_Analytics/ai_spend/ledger.jsonl` appends deadlock archive recovery

- **Files:** `scripts/studio.py:352-366`
- **Mechanism:**
  - `studio.git_transaction` only invokes `settle_spend_rows()` when `state.stdout.splitlines() == [f" M {SPEND_LEDGER}"]`.
  - Background picture/VO runs routinely append to `05_Analytics/ai_spend/ledger.jsonl` (3 auto-settlement commits landed on `main` shortly before this review). If a spend row is appended while an interrupted archive is on disk, `settle_spend_rows()` is skipped and `recovery_paths` rejects `05_Analytics/ai_spend/ledger.jsonl` as an unrelated edit, deadlocking all `--git` metadata writes.
- **Reproduced empirically:** `probe_j6681.py` Probe 3 (`err: "metadata --git requires a clean working tree and index"`, `deadlocked: true`).
- **Concrete repair:**
  - In `scripts/studio.py:git_transaction`, check if ` M {SPEND_LEDGER}` is present alongside candidate archive paths; if so, either allow `settle_spend_rows()` to run when all other dirty entries are proven archive recovery paths (note: `settle_spend_rows()` itself must handle or run before/after recovery without failing on dirty archive files), or fold validated `SPEND_LEDGER` settlement cleanly after proving the remaining entries are valid `recovery_paths`. Add a disposable regression covering both dirty together.

### F5 — MEDIUM: `recovery_paths` accepts and commits spurious empty archive files

- **Files:** `scripts/queue_store.py:217-226`
- **Mechanism:**
  - `recovery_paths` validates `set(doc) == {'version', 'jobs'}`, `doc['version'] == 1`, and checks rows in `doc['jobs']` whose `id` is in `added`, but never checks that `doc['jobs']` is non-empty or that every dirty archive file actually gained at least one row in `added`.
  - An empty `jobs/archive/queue_2026-09.json` (`{"version": 1, "jobs": []}`) alongside a valid interrupted archive passes validation and is committed to `main`.
- **Reproduced empirically:** `probe_j6681.py` Probe 4 (`err: null`, `spurious_empty_archive_committed_to_main: true`).
- **Concrete repair:**
  - Reject any dirty archive file in `names` that has `not doc['jobs']` or contributes zero IDs to `added` (unless unmodified vs `HEAD`, in which case it wouldn't appear in `status --porcelain`). Add a unit test in `scripts/test_queue_recovery.py`.

### F6 — LOW (Non-blocking observations)

1. **`scripts/chief_relay.py:3630` (`gemini_line()`):** Still uses `json.loads((STUDIO / "jobs" / "queue.json").read_text())["jobs"]` directly instead of `read_json(...)`. Harmless today because it counts only `open`/`claimed` jobs, but inconsistent with every other reader in `chief_relay.py` and bypasses `queue_store` validation.
2. **Board payload size & test fixture parity (`scripts/kanban_snapshot.py:133`, `scripts/test_studio_app.cjs:2003`):** Expanding `jobStates` from `{status, by, at}` to 12 fields grows `jobStates` on the current 6,681-job queue from **484,314 bytes** to **2,283,504 bytes** (+1.80 MB, 4.7×) in `board.json` on every publish/load. Additionally, `scripts/test_studio_app.cjs:2003` places `result` directly on `jobStates.J0001`, whereas `kanban_snapshot.py:job_state_records` omits `result` (relying on `q.done` merge in `boardJob` for recent/last-per-stage jobs only). Test the real `job_state_records` shape (without `result` in `jobStates`) and confirm whether +1.80 MB in `board.json` is acceptable for mobile board loads.
3. **CLI parity (`scripts/jobs.py:1703` vs `1685`):** `jobs.py archive --apply` (local non-`--git`) rewrites `JOBS.md`, whereas `jobs.py archive --apply --git` intentionally skips `JOBS.md`. Aligning them avoids unnecessary local diffs during rehearsals.

---

## Verified Strengths & Requirement Coverage

The following J6667 / J6679 requirements were independently verified and **PASS** on `0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55`:

- **Eligible selection & reference scanning (`scripts/queue_store.py:106-116`):** Only `done`/`cancelled` jobs strictly older than 21 days by latest valid TZ-aware timestamp across `created_at`, `updated_at`, `modified_at`, `escalated_at`, `since`, `progress.at`, and `history[].at` are selected; unknown/malformed timestamps stay active; full JSON dump regex scan across all non-closed jobs protects `after`, `ref`, `recheck_of`, `review_of`, `taskKeys`, `awaits_ben`, nested values, and prose references.
- **Immutability & ID uniqueness (`scripts/queue_store.py:38-80`, `scripts/jobs.py:1785`):** `next_id` reuse guard (`next_id <= max(id)`) enforced on `load()`; edits, deletions, or reopens of archived jobs fail closed both in `jobs.py` CLI and `queue_store.save()`; existing monthly archive append recovery preserves prior row order and content (verified by Probe 6).
- **CI fixture repairs (`scripts/test_board_approved.py:108`, `scripts/test_chief_succession.py:57`):** Both fixtures legitimately failed under the new `next_id` guard (`next_id=2` for `J0940`/`J0941`; `next_id=100` for `J41460`/`J41461`); deriving `next_id` from fixture records preserves ID uniqueness and Chief authority assertions without altering production dispatch code.
- **Privacy, role identity & scope:** `git_identity.range_problems` returns `None` across all 3 commits on PR `#2191` (all author/committer identities use `acct-1060171615b3@example.invalid`); `test_email_ratchet.py`, `test_no_private_network.py`, `test_git_identity.py`, `core_sync.py check`, and `studio.py status --check` all pass; `STUDIO_QUEUE_ARCHIVE` remains opt-in and disabled; no live queue compaction or unrelated code edits appear in the diff.
- **Prior FIX context:** Local branch `codex/J6667-chief-review` (`jobs/reviews/J6667/CHIEF_REVIEW.md`) exists only on the Mac Mini worktree and is not pushed to `origin`; its authoritative summary in studio thread comment `7949813614`, `J6679` brief, and `origin/codex/J6679-chief-routing` (`jobs/reviews/J6679/CHIEF_ROUTING.md`) were read in full.

---

## Reproducible Verification Commands

All checks ran against a detached worktree at exact head `0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55` with disposable temporary repositories (no live queue compaction):

```sh
# 1. Exact-head merge-tree check against origin/main (exit 0, clean tree 45fc4810451f3a119217ca62ea500ef1e19b66a5)
git fetch origin main pull/2191/head:refs/remotes/origin/pr-2191
git merge-tree --write-tree --name-only origin/main 0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55

# 2. Candidate suites on detached worktree at 0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55
git worktree add --detach /tmp/J6681-review 0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55
cd /tmp/J6681-review
python3 -m unittest discover -s scripts -p 'test_queue_*.py' -v                  # 24 tests OK (4.931s)
python3 -m unittest scripts/test_metadata_git.py scripts/test_board_approved.py \
  scripts/test_chief_succession.py scripts/test_email_ratchet.py \
  scripts/test_no_private_network.py scripts/test_git_identity.py -v             # 115 tests OK (226.918s)
python3 -m unittest scripts/test_jobs.py -v                                      # 77 tests OK (0.047s)
node scripts/test_studio_app.cjs                                                 # PASS
python3 scripts/core_sync.py check                                               # core OK (63 shared files)
python3 scripts/studio.py status --check                                         # STATUS.md OK
PYTHONPATH=scripts python3 -c 'import git_identity, pathlib; print(git_identity.range_problems(pathlib.Path("."), "1dc4b90dbe1937347b64f9f7bdb75112704bf7e5", "0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55"))'  # None

# 3. Independent adversarial regression probe (reproduces F1-F5 and verifies Probe 6 & Probe 8)
python3 jobs/reviews/J6681/probe_j6681.py --candidate /tmp/J6681-review --content-ops 07_Content-Ops --live-queue jobs/queue.json
```

---

## Return for Elected Chief Ruling

- **Verdict recommended:** **FIX** on PR `#2191` (`0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55`) for F1–F5 (with F6 cleanup recommended).
- **Holds unchanged:** `J6679` and `J6667` remain blocked; no merge, no live compaction, no `STUDIO_QUEUE_ARCHIVE` activation, GBP 0, nothing needed from Ben.
- **Follow-up:** A runnable `kind: chief` ruling job referencing `J6681` is queued immediately so the elected Chief can issue the formal FIX ruling without waiting for the `2026-12-23T12:00:00Z` dependency verification date.
