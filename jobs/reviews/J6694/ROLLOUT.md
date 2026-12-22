# J6694: queue archive rollout preparation and board fixture parity

Claude Code (worker), 22 December 2026, 14:21–14:30Z. GBP 0. Prepares the rollout only. Nothing was compacted live and `STUDIO_QUEUE_ARCHIVE` was not enabled. Activation is the elected Chief's call (J6692).

## 1. Accepted candidate on main

- PR #2191 exact head `81347c76758bd28d4a6d43f9ca577ef86c3236e0` was merged as `f0b2446324f00389230c77d37f19d99af7affb0e`, which is an ancestor of main. Main was `e8891f4490d6` when checked.
- All 30 files the merge changed (24 outside `jobs/reviews`) are byte-identical to the candidate head on that commit, and nothing on later main has touched them (`git diff` is empty both ways).
- Evidence PR #2200 merged as `2304cfbcca81` and J6692 ruling PR #2201 merged as `dae7a20e6506`, both under the Chief's no-check exception in J6692. Nothing was left for this job to integrate.

## 2. Reader inventory (active reader versions)

| Reader | Where it runs | Code it runs | Archive-aware |
|---|---|---|---|
| Chief relay (`com.owb.chief-relay`, slot 0 archive hook) | Mini | shared checkout, main ≥ `f0b2446` | yes (`queue_store`) |
| Board builder (`com.owb.board-publish` → `board_publish.py`, `kanban_snapshot.py`, `board_check.py`) | Mini | shared checkout | yes |
| `missed_runs`, `ai_spend_daily` (launchd) | Mini | shared checkout (pull `--ff-only` first) | they don't read job records |
| Cursor worker (`~/_desk/bin/cursor_worker.sh`) | Mini | `$OWB_REPO`, which defaults to the shared checkout | yes (runs `jobs.py`) |
| Codex / Claude Code relay sessions | Mini | the shared checkout's `jobs.py` (both live sessions had their working directory in the shared checkout at 14:22Z) | yes |
| Field Order dispatch (`07_Content-Ops/scripts/field-order-dispatch.ts`) | Mini | shared checkout | yes (reads the monthly archives) |
| MacBook slot 1 (`macbook`) and slot 2 (`macbook-2`) | MacBook | the worker's own clones; `pull_main()` fast-forwards main at the start of every run, before the guards; launchd tick every 15 min, loop capped at 13 min | yes, after the first tick that started after 14:11Z |

**MacBook evidence:** both heartbeats were pushed at 14:20:26Z with state `idle` ("no MacBook job waiting"). That is after the 14:11Z merge. A failed pull would have pushed `error`. The heartbeat does not record the clone's HEAD, though, so the exact MacBook reader version cannot be read from here (see checklist step 2).

**Direct `jobs/queue.json` readers that bypass `queue_store` (all safe):**
- `cdp_tabs.studio_job_running` looks only for `claimed` jobs, and those are never archived.
- `analytics_session.py` and `core_sync.py` only test whether the file exists.
- `macbook_cutover.py` reads the frozen queue at its activation commit to check that it is drained (claimed jobs only). It is a dormant cutover tool.
- `progress24.py` reads the published board, not the queue.

None of them needs a closed record.

**Old-reader checkouts:** 90 of the 93 OWB worktrees on the Mini predate `f0b2446`, almost all of them finished job scratch in `~/_desk`. No process had its working directory inside any of them at 14:22Z, there were no tmux sessions, and no launchd job points at one. They are not readers unless an agent runs `jobs.py` from inside one. The HOS and WW2 repos have no code that reads the OWB queue, only old reports that mention it.

**Old-reader processes:** none found. Nothing was stopped or killed.

## 3. Disposable rehearsal on current records

`python3 scripts/measure_queue_archive.py` ran on a temporary copy of the queue at `input_sha256 3fb06dcc…ceed7`. Results are in `MEASUREMENTS.json`; the whole run took 11.2 s.

| | Before | After |
|---|---|---|
| Jobs (logical) | 6,695 | 6,695 (2,587 active + 4,108 archived) |
| Active `queue.json` bytes | 38,559,403 | 15,465,563 (−59.9 %) |
| Archive files | none | `queue_2026-10.json`, `queue_2026-11.json`, `queue_2026-12.json` |
| `next_id` | 6696 | 6696 |
| Median write | 0.343 s | 0.209 s |
| Median load + write + local commit | 0.979 s | 0.544 s |

- `all_records_identical = true`: every complete logical record matches, including IDs, references, `next_id` and focus.
- `board_view_identical = true`: the job list, the `jobStates` ID index (old job links), completed rows and daily/weekly counts all match.
- `test_queue_store.py`: 9 tests pass.
- These times leave out fetch, push, hooks and board publication. Per J6692, the board's `jobStates` payload is unchanged by compaction, and that payload cost is accepted.

## 4. Board fixture parity (J6692 O1)

`scripts/test_studio_app.cjs` used to hand-write `result` on `jobStates.J0001`, which production never does. The fixture is now produced by the real `kanban_snapshot.job_state_records` and `completed_jobs` functions, run on synthetic jobs. The test asserts:

- `jobStates` carries no `result`.
- A recent done job gets its result through `q.done` and shows "Finished" with the result.
- An old archived done job outside `q.done` shows "Finished", its name and its title, but no result.
- An archived cancelled job shows "Cancelled".
- None of these pages says "In the queue".

Archived records and production code are unchanged. `node scripts/test_studio_app.cjs` and `test_ai_page.py` pass.

## 5. Activation checklist (for the elected Chief)

1. Run `git rev-parse origin/main` on the Mini's shared checkout and confirm it contains `f0b2446`. Confirm `scripts/queue_store.py` exists and that `python3 -m unittest discover -s scripts -p test_queue_store.py` passes.
2. MacBook: confirm both slots are on main ≥ `f0b2446`. Either use a MacBook job that prints `git -C <clone> rev-parse HEAD` for slots 1 and 2, or add the HEAD to `push_heartbeat`. Both heartbeats must be later than that commit and not `error`.
3. Safe boundary: wait until `jobs.py list` shows no `claimed` job running from a checkout older than `f0b2446`, and no metadata write is in flight. Check `git status` on the shared checkout: no leftover `jobs/archive/` edits, clean main.
4. Rerun the rehearsal right before activating (`measure_queue_archive.py --out <scratch>`). It needs `all_records_identical` and `board_view_identical` true, and `next_id` must match live.
5. Run `python3 scripts/jobs.py archive` (dry run, no change) and check the eligible count against the rehearsal.
6. Chief decision: either run one serialized `python3 scripts/jobs.py archive --apply --agent relay --git`, or set `STUDIO_QUEUE_ARCHIVE=1` in the `com.owb.chief-relay` launchd environment so it runs in slot 0 before dispatch. It is not set today (`launchctl print` shows no such variable).
7. After the first apply, check:
   - `jobs.py show` works on an archived ID, e.g. one from October.
   - The next `board_publish.py` run passes `board_check.py`.
   - The board still opens an old `#job/<id>` link as Finished.
   - The Field Order dispatch re-queues nothing.
   - The MacBook's next heartbeat is not `error`.
8. No rollback to readers that only read the active file. If something breaks, unset the flag and fix forward. Archived records never change.
