# J6763 — prepared watch-storage guard and retention proposal

Codex covering, 22 December 2026. Implementation prepared for Chief review; no rollout or cleanup performed.

The bucket read remains **397 objects, 14,281,269,723 bytes**, including **381 watch objects, 14,041,440,970 bytes**. Proposed retained size is **14,281,269,723 bytes**, safe reclaimable bytes **0**, and the gap to 7,000,000,000 bytes is **7,281,269,723 bytes**. Every exact watch object has action **PROTECT** in the private manifest. There is no deletion list.

## Prepared behavior

- `watch_upload.mjs` now admits every direct/automatic/phone upload through `watch_storage.mjs`, before reading media into memory. A complete paginated whole-bucket listing includes social objects. Failed or incomplete reads deny admission. Existing size at/above 7 GB, or projected size above the target, denies admission.
- All Mini watch writers, across worktrees, share one directory lock under the existing private studio-kanban configuration directory. It remains held through the upload, so another watch writer cannot admit against the same free bytes. A crashed writer leaves the lock held conservatively; verify that no writer remains before manually clearing such a lock. Nothing automatically steals it. The next admission re-lists the bucket.
- Large automatic uploads probe capacity before starting a phone encode, then check the actual encoded size again under the upload lock. The preliminary source-size projection is conservative and may defer a proxy that could fit. No lock is held for encoding. A copy already running is allowed to finish normally.
- The publisher passes its freshly verified board checks to the snapshot. Only live, undecided, non-superseded watch entries may start a new automatic phone copy. Missing/stale checks fail closed for new starts. Approved delivery entries and completed/historical asks only reuse registered playback. Historical-gallery large copies remain disabled.
- Storage refusal writes a private status file. The next snapshot puts its safe fields in `briefs.watchStorage`; Review and player pages show the hold and no longer promise a phone copy within half an hour while held.
- Existing playback/signing code and source media are unchanged. Buffer/social writers are unchanged. The lock serializes **Mini watch writers**; this is not a distributed reservation for external writers or social delivery. Their bytes count in each admission read, but they can still grow the bucket independently. The guard is not a billing guarantee.

## Actual publisher verification

The actual publisher checkout was `/Users/benjaminoats/_desk/scratch/chief/board-wt/owb`, observed at `e36eef875c`. Its last snapshot implementation change was `ede6993e8dfed75f6bb02e5da3b2cbad02640538` (PR 2228, "Phone copies only for cuts waiting on Ben"). That implementation had `big_ok=False` for galleries but unconditional `big_ok=True` in `ask_watch`, also called by `approved_doc`; `ask_entries` includes done jobs. The change here closes those automatic-start paths rather than relying on the PR's stronger description. The publisher checkout was inspected only; no code was copied into it.

## Retention evidence

Private raw files, deliberately kept outside the public repository:

- `/Users/benjaminoats/_desk/J6763/inventory.json`: fresh read-only whole-bucket listing (GET only), matching the earlier J6761 measurement.
- `/Users/benjaminoats/_desk/J6763/retention.json`: exact keys, bytes, last modification, current and historical register references, queue/watch/delivery references, current board references, local-path existence/size checks, recovery assessment, and protected action for each watch object.

`watch_retention.py` reproduces the join without uploading, fetching media, deleting, or changing registers. It checked both current registers, **37 historical git register revisions**, the complete current plus archived queue (**6,764 jobs** at the scan), pending watch entries, approved delivery cards and the current board. There were **no reference-read failures**. Objects sharing a currently referenced watch ID all remain protected because playback resolves that ID dynamically.

There are **75 unreferenced investigation objects, 462,553,775 bytes**. They are not cleanup candidates: none has an independently recorded exact-object checksum proving recovery of that exact proxy. A same-size local file or the original master is insufficient, and no bulk backup was downloaded. Even if all 75 could later be proved recoverable, retaining all current references would still leave **13,818,715,948 bytes**, **6,818,715,948 bytes over target**.

Next decision: review and deploy the guard separately; then either (a) prepare bounded exact-proxy recovery evidence and a deliberate reference-retirement/playback migration plan, preserving pending watches and deliveries, or (b) retain the storage hold while moving future review delivery to existing storage through a separately reviewed implementation. A paid allowance requires Ben's own money decision; this job does not authorise it. No currently referenced object may be silently removed to meet the target.

## Validation

- `node --test scripts/test_watch_storage.mjs`: **6 passed**, including whole-bucket pagination, boundary/projection, malformed/read failures, overlapping writers, and the actual upload CLI with mocked network (direct, phone filename and probe; no real PUT).
- `python3 -m unittest discover -s scripts -p 'test_watch*.py'`: **31 passed**, including actual snapshot eligibility, approved/completed/superseded cases, missing/stale checks, registered playback reuse, exact-proxy protection and phone encoding regression.
- `python3 -m unittest discover -s scripts -p 'test_board_publish.py'`: **52 passed** with process inspection available. An initial sandbox run could not run `ps` for three lock-recovery tests; rerunning with that permission passed all 52.
- `node scripts/test_studio_app.cjs`: passed, including escaped storage holds on Review/player and removal of the misleading half-hour promise.
- Node/Python syntax checks and `git diff --check`: passed.

No deployment, media removal, bulk backup, YouTube action, account change or spend. Independent review is the next action, not Ben's approval of internal code.
