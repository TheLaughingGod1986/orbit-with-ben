# J6698 — MacBook archive reader verification

Observed 2026-12-22T14:34:43.111211+00:00

Read-only verification; no archive activation or other checkout changes. GBP 0.

## Slot 1
- Resolved studio clone: `/Users/ben/_desk/worker/orbit-with-ben`
- HEAD: `e1ae43dfaa7b78546bd93f7e0d4ced24bfbc7768`
- Branch: `main`
- Required ancestor check exit: 0
- scripts/queue_store.py exists: True
- Remote heartbeat: `macbook-heartbeat`, at 2026-12-22T14:33:20Z, state idle, job none; age 83 seconds.

## Slot 2
- Resolved studio clone: `/Users/ben/_desk/worker/slot2/orbit-with-ben`
- HEAD: `e1ae43dfaa7b78546bd93f7e0d4ced24bfbc7768`
- Branch: `macbook/J6698`
- Required ancestor check exit: 0
- scripts/queue_store.py exists: True
- Remote heartbeat: `macbook-heartbeat-2`, at 2026-12-22T14:33:19Z, state working, job J6698; age 84 seconds.

Path resolution: launchd config sets slot 1 OWB_REPO to /Users/ben/_desk/worker/orbit-with-ben; current slot 2 environment sets MACBOOK_SLOT=2 and OWB_REPO to its slot2 clone. Both paths were inspected directly with git. The unrelated worker/studio clone is not the configured studio carrier.

Both clones contain the required ancestor and reader. Both heartbeats are under two minutes old at observation and non-error; this receipt does not authorize activation.
Slot 2 branch is this job branch; it will return to main after publication.
