# J6691 — Independent Review of J6687 Queue Archive Repair (PR #2191)

- **Reviewer:** `gemini` (independent non-producer review; producers `codex` and `claudecode` excluded)
- **Date:** 22 December 2026
- **Candidate PR:** owner PR `#2191` (`codex/J6667-queue-archive` -> `main`)
- **Reviewed exact head SHA:** `81347c76758bd28d4a6d43f9ca577ef86c3236e0`
- **Diff reviewed:** `0e4fd461b727b4fe2fb2b29dcdebebbbfd0dbe55..81347c76758bd28d4a6d43f9ca577ef86c3236e0` (8 files, `+259 / -34`)
- **Merge-base against `main`:** `1dc4b90dbe1937347b64f9f7bdb75112704bf7e5`
- **Required CI verified on exact head `81347c76758bd28d4a6d43f9ca577ef86c3236e0`:**
  - `Rules check` (run `51070942529`): `completed` / `success`
  - `Content Ops checks` (run `51070942590`): `completed` / `success`
  - `Studio core check` (run `51070942612`): `completed` / `skipped` (path-filtered)
- **Recommendation:** **ACCEPT** PR `#2191` exact head `81347c76758bd28d4a6d43f9ca577ef86c3236e0` for elected-Chief ruling (keep `J6679` and `J6667` held until the elected Chief rules; do not merge, compact live data, or enable `STUDIO_QUEUE_ARCHIVE` in this review).
- **Spend / live state:** GBP 0; candidate branch untouched; no merge; no live queue compaction; `STUDIO_QUEUE_ARCHIVE` unchanged; nothing needs Ben.

---

## Executive Summary

The J6687 repair (`81347c76758bd28d4a6d43f9ca577ef86c3236e0`) resolves all five required blocking defects (`F1`–`F5`) from J6681 and the J6682 Chief FIX ruling (PR `#2198`), adds clean regression coverage (`RecoveryJ6687` in `scripts/test_queue_recovery.py` and the archived-reads Vitest case in `07_Content-Ops/tests/field-order.test.ts`), and addresses `F6.1` (`scripts/chief_relay.py:gemini_line()`).

Independent code audit, full re-run of `jobs/reviews/J6681/probe_j6681.py`, 8 additional adversarial disposable-repository probes (`E1`–`E8`), 227 Python regression tests (run sequentially), 18 Vitest tests (`field-order.test.ts`), Node board checks (`test_studio_app.cjs`), `core_sync.py check`, `studio.py status --check`, `git_identity.range_problems`, and a deterministic `git merge-tree` check against current `origin/main` all **PASS** with **zero Critical, High, or Medium findings**. Only three Low/advisory observations remain (none blocking).

---

## Core Design Assessment (`discard_recovery`)

The central J6687 design change replaces "commit proven interrupted-archive files inside whichever metadata writer runs next on stale `HEAD`" with "prove interrupted-archive edits under `studio-metadata.lock`, restore those proven-redundant edits to `HEAD` via `discard_recovery`, settle any concurrent spend ledger rows, and run the caller's normal fast-forward + write on fresh `origin/main`". Compaction is then re-run via `jobs.py archive --apply --git`, which is idempotent from a clean tree and publishes archives and the deduplicated `jobs/queue.json` atomically in a single commit.

Scrutiny against the J6682 non-destructive recovery invariant confirms this design is **non-destructive and strictly safer**:

- **Proof precedes every restore/unlink:** `discard_recovery` runs only on paths returned by `queue_store.recovery_paths(ROOT, git, ignore={SPEND_LEDGER})` under `studio-metadata.lock`, which requires:
  1. Only `jobs/queue.json` and/or `jobs/archive/queue_YYYY-MM.json` dirty (ignoring `SPEND_LEDGER` for separate settlement).
  2. No symlinks, deleted/missing files, or conflicting staged-vs-working-tree index edits (`git diff --quiet`).
  3. Exact canonical JSON writer formatting (`json.dumps(doc, indent=2, ensure_ascii=False) + '\n'`) on every dirty path (blocking duplicate keys or trailing stray bytes).
  4. Exact complete-queue logical equality against `HEAD` (`canonical(before) == canonical(current)` — including `next_id`, `focus`, and every job record).
  5. Unchanged existing archived records and exact prefix preservation (`new_rows[:len(old_rows)] == old_rows`) on every already-committed monthly archive.
  6. Every dirty archive file is non-empty (`version == 1`, keys `{'version', 'jobs'}`) and contains at least one newly eligible (`done`/`cancelled`, `>21 days` by latest valid TZ-aware change stamp, unreferenced by any non-closed job) row in its exact UTC `YYYY-MM` file.
- **No information loss:** Because the dirty working-tree state is mathematically proven to contain nothing absent from `HEAD`, restoring tracked files via `git checkout -q HEAD -- <name>` and removing newly created archive files via `git rm -q --cached --ignore-unmatch -- <name>` + `unlink()` preserves every logical job record, `next_id`, `focus`, reference, and immutable committed archive in `HEAD`.
- **Fail-closed refusals preserved:** Unrelated files, private files, conflicting index edits, modified/noncanonical archive payloads, invalid role identity, edited spend ledger rows, and empty/row-less archive files all fail closed without modifying `HEAD`, `origin/main`, or unrelated/private files.

---

## Findings Ranked by Severity

### Critical / High / Medium

**None.** All blocking findings (`F1`–`F5`) from J6681 / J6682 are verified resolved.

### Low / Advisory Observations (Non-blocking)

1. **O1 — LOW (Advisory, carried from F6.2): `jobStates` payload growth and `test_studio_app.cjs` fixture parity**
   - **Files:** `scripts/kanban_snapshot.py:133-140, 1307`, `scripts/test_studio_app.cjs:2003`, `jobs/reviews/J6687/HANDOFF.md:44-46`
   - **Factual correction to `J6687/HANDOFF.md`:** `HANDOFF.md` notes that `jobStates` growth (+1.80 MB at 6,692 live jobs: `485,138` -> `2,287,197` bytes, verified by `probe_j6681.py` Probe 8) *"shrinks once compaction is active"*. That is inaccurate: `kanban_snapshot.py:1307` calls `job_state_records(alljobs)` where `alljobs = queue_store.load(q)["jobs"]` merges active and archived records, so `jobStates` remains ~2.29 MB after compaction and grows monotonically with total historical jobs.
   - **Fixture parity:** `scripts/test_studio_app.cjs:2003` still passes `result: 'Delivered the finished cut'` directly on `jobStates.J0001`, whereas `kanban_snapshot.py:job_state_records` omits `result` (relying on `q.done` merge in `boardJob` for recent/last-per-stage jobs only).
   - **Impact:** Non-blocking for correctness; Chief may choose to trim archived entries in `jobStates` and align the `test_studio_app.cjs` fixture in a small follow-up before or after activation.

2. **O2 — LOW (Informational): Unchecked `git rm --cached` return code in `discard_recovery`**
   - **File:** `scripts/studio.py:404-405`
   - **Detail:** `git("rm", "-q", "--cached", "--ignore-unmatch", "--", name)` does not check `.returncode` before `pathlib.Path(path).unlink()`. In practice harmless because `recovery_paths` already proved the file matches `HEAD` and line 371 (`if state.returncode or state.stdout.strip():`) fails closed immediately after `discard_recovery` if index cleanup did not leave a clean tree.

3. **O3 — LOW (Informational): `ignore={SPEND_LEDGER}` filters by path rather than ` M` status**
   - **Files:** `scripts/studio.py:358`, `scripts/queue_store.py:163`
   - **Detail:** If `05_Analytics/ai_spend/ledger.jsonl` is staged (`M `) or deleted (` D`) alongside an interrupted archive, `recovery_paths` ignores it by path and `discard_recovery` restores the proven-redundant archive files before line 371 refuses the transaction because `state.stdout.splitlines() != [f" M {SPEND_LEDGER}"]`. Verified in Extra Probe `E2`: `SPEND_LEDGER` is preserved untouched, `origin/main` is unchanged, and no logical queue record is lost.

---

## J6682 / J6681 Requirement-by-Requirement Verification

| Item | Severity in J6681 | Status on `81347c7675` | Verification Evidence |
|---|---|---|---|
| **F1** Non-queue/no-op recovery & dedup commit-failure deadlock | HIGH | **RESOLVED** | `probe_j6681.py` Probes 1 & 5 (`remote_has_archives: false`, `deadlocked: false`); `RecoveryJ6687` F1 tests (`studio` & `noop` across `first_month` & `all_archives`; legacy-duplicate dedup retry); Extra Probes `E6` (archive push-race rollback & retry) & `E7` (commit failure after appending to existing monthly archive -> clean discard & retry). |
| **F2** Stale-`HEAD` recovery vs new remote job | HIGH | **RESOLVED** | `probe_j6681.py` Probe 2 (`err: null`, `still_dirty: false`, `failed_without_retry: false`); `RecoveryJ6687.test_f2_stale_head_recovery_lets_a_write_target_a_new_remote_job`; Extra Probe `E1` (stale `HEAD` + interrupted archive + concurrent remote/local spend append + new remote `J0004`). |
| **F3** `field-order-dispatch.ts` archive-aware dedup | HIGH | **RESOLVED** | `07_Content-Ops/scripts/field-order-dispatch.ts:44-50` reads `jobs/queue.json` plus `jobs/archive/queue_YYYY-MM.json` (ignoring non-matching files like `notes.json`); `probe_j6681.py` Probe 7 (`eligible_archived: 4`, `requeued_completed_reads: []`); `07_Content-Ops/tests/field-order.test.ts` (18/18 PASS including J6687 F3 test). |
| **F4** Concurrent `ai_spend/ledger.jsonl` + interrupted archive | MEDIUM | **RESOLVED** | `probe_j6681.py` Probe 3 (`err: null`, `deadlocked: false`); `RecoveryJ6687.test_f4_spend_row_alongside_interrupted_archive_settles`; Extra Probes `E1`–`E4` (remote+local spend merge succeeds; staged spend, edited spend, and spend + `private.txt` all fail closed preserving local files). |
| **F5** Empty / row-less dirty archive refusal | MEDIUM | **RESOLVED** | `queue_store.py:216-217` rejects dirty archive files with empty `jobs` or zero newly added IDs; `probe_j6681.py` Probe 4 (`spurious_empty_archive_committed_to_main: false`); `RecoveryJ6687.test_f5_spurious_empty_archive_is_refused_and_never_committed`; Extra Probe `E5` (touched committed archive with zero added rows alongside a valid new archive refused). |
| **F6.1** `chief_relay.gemini_line()` reader parity | LOW | **RESOLVED** | `scripts/chief_relay.py:3654` now uses `read_json(STUDIO / "jobs" / "queue.json")`; Extra Probe `E8` confirms archive-aware count (`1 gemini job waiting`). |
| **F6.2** Board `jobStates` payload & fixture parity | LOW | **ASSESSED (O1)** | Non-blocking; documented correction to `HANDOFF.md` claim and `test_studio_app.cjs` `result` fixture mismatch above. |
| **F6.3** Local `archive --apply` vs `--git` `JOBS.md` parity | LOW | **ASSESSED** | Left unchanged for local rehearsals (`--git` path skips `JOBS.md`); non-blocking. |

---

## Mergeability Against Current `main` (Candidate Untouched)

- **Checked `origin/main` SHA:** `bce08101b72cc38bbad5023bbd3e389a4418a9ea`
- **Merge-base:** `1dc4b90dbe1937347b64f9f7bdb75112704bf7e5`
- **Overlapping paths:** **0** (`comm -12` between `merge-base..origin/main` and `merge-base..81347c76758bd28d4a6d43f9ca577ef86c3236e0` is empty).
- **Deterministic git merge verification:** `git merge-tree --write-tree --name-only origin/main 81347c76758bd28d4a6d43f9ca577ef86c3236e0` exited `0` with clean tree `abc46c17d10154fd3f74b8d7ce4fee260bf365bd` and zero conflicts.
- **GitHub API state:** `gh api repos/TheLaughingGod1986/orbit-with-ben/pulls/2191` reported `mergeable: null, mergeable_state: "unknown"` transiently while `main` continues receiving frequent metadata commits; git confirms clean mergeability without touching PR `#2191`.

---

## Reproducible Verification Commands & Results

All checks ran on a disposable detached worktree of exact head `81347c76758bd28d4a6d43f9ca577ef86c3236e0` (removed after testing), one test suite at a time, with zero live queue mutations:

```sh
# 1. Mergeability against current origin/main (exit 0, clean tree abc46c17d10154fd3f74b8d7ce4fee260bf365bd, 0 overlapping paths)
git fetch origin main codex/J6667-queue-archive
git merge-tree --write-tree --name-only origin/main 81347c76758bd28d4a6d43f9ca577ef86c3236e0

# 2. Detached candidate checkout & J6681 probe suite (Probes 1-7 clean, Probe 8 parity confirmed)
git worktree add --detach /tmp/J6691-candidate 81347c76758bd28d4a6d43f9ca577ef86c3236e0
python3 jobs/reviews/J6681/probe_j6681.py --candidate /tmp/J6691-candidate --content-ops 07_Content-Ops --live-queue jobs/queue.json

# 3. Sequential Python, Node, sync, status, and identity checks on /tmp/J6691-candidate
cd /tmp/J6691-candidate
python3 -m unittest discover -s scripts -p 'test_queue_*.py' -v                    # 35 tests OK (27.021s)
python3 -m unittest scripts/test_metadata_git.py -v                                # 21 tests OK (17.350s)
python3 -m unittest scripts/test_jobs.py -v                                        # 77 tests OK (0.055s)
PYTHONPATH=scripts python3 -m unittest scripts/test_email_ratchet.py \
  scripts/test_no_private_network.py scripts/test_git_identity.py -v               # 43 tests OK (15.095s)
PYTHONPATH=scripts python3 -m unittest scripts/test_board_approved.py \
  scripts/test_chief_succession.py -v                                              # 51 tests OK (172.543s)
node scripts/test_studio_app.cjs                                                   # PASS
python3 scripts/core_sync.py check                                                 # core OK (63 shared files)
python3 scripts/studio.py status --check                                           # STATUS.md OK
PYTHONPATH=scripts python3 -c 'import git_identity, pathlib; print(git_identity.range_problems(pathlib.Path("."), "1dc4b90dbe1937347b64f9f7bdb75112704bf7e5", "81347c76758bd28d4a6d43f9ca577ef86c3236e0"))'  # None

# 4. Candidate Vitest regression (temp copy + symlinked node_modules; 18/18 PASS)
TMP_CO=$(mktemp -d /tmp/J6691-content-ops.XXXXXX)
cp -R /tmp/J6691-candidate/07_Content-Ops/* "$TMP_CO"/
ln -s "$(pwd)/07_Content-Ops/node_modules" "$TMP_CO/node_modules"
(cd "$TMP_CO" && npx vitest run tests/field-order.test.ts)                         # 18 passed (18)
rm -rf "$TMP_CO"

# 5. Required GitHub Actions runs on exact head 81347c76758bd28d4a6d43f9ca577ef86c3236e0
gh api 'repos/TheLaughingGod1986/orbit-with-ben/actions/runs?head_sha=81347c76758bd28d4a6d43f9ca577ef86c3236e0' \
  --jq '.workflow_runs[] | {id, name, status, conclusion}'
# Rules check 51070942529: success; Content Ops checks 51070942590: success; Studio core check 51070942612: skipped
```

### Additional Independent Adversarial Probes Verified (`E1`–`E8`, all PASS)

- **E1 (Compound F2 + F4):** Stale `HEAD` + interrupted archive + remote spend append + local spend append + remote new job `J0004` -> `err: null`, clean tree, both spend rows on `origin/main`, `J0004` updated cleanly.
- **E2 (Staged `SPEND_LEDGER` + interrupted archive):** Refused (`err != None`), remote unchanged, staged spend row preserved.
- **E3 (Edited non-append `SPEND_LEDGER` + interrupted archive):** Refused with `"the spend ledger was edited, not only added to; settle it by hand before any queue write"`, remote unchanged, local file preserved.
- **E4 (`SPEND_LEDGER` append + `private.txt` + interrupted archive):** Refused, remote unchanged, `private.txt`, `SPEND_LEDGER`, and archive files untouched.
- **E5 (Touched committed archive with zero new rows alongside valid new archive):** Refused, remote unchanged.
- **E6 (`jobs.py archive --apply --git` push-race rollback & retry):** `err: null`, clean tree, remote archives committed, active queue deduplicated to `["J0003"]`, concurrent remote marker preserved, all 3 jobs readable.
- **E7 (Commit failure after appending to existing committed monthly archive -> retry):** First commit failed as injected (`M  jobs/archive/queue_2026-10.json`, `M  jobs/queue.json`), retry succeeded cleanly, `queue_2026-10.json` IDs preserved in exact order `["J0001", "J0002"]`.
- **E8 (`chief_relay.gemini_line()` archive-aware count):** Returns `"1 gemini job waiting"` when closed Gemini jobs are archived and 1 open Gemini job remains.

---

## Return for Elected Chief Ruling

- **Recommendation:** **ACCEPT** PR `#2191` exact head `81347c76758bd28d4a6d43f9ca577ef86c3236e0` (`codex/J6667-queue-archive`).
- **Holds unchanged:** `J6679` and `J6667` stay held; no merge, no live compaction, no `STUDIO_QUEUE_ARCHIVE` activation performed here.
- **Next step:** Elected-Chief ruling job (`kind: chief`, `ref: J6691`) queued immediately for formal decision on PR `#2191` (`81347c76758bd28d4a6d43f9ca577ef86c3236e0`) and this review evidence PR.
