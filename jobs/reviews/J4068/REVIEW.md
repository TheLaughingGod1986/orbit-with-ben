# J4068 — split tracker correction

Codex covering, 29 Nov 2026.

The early-live Orbit test now reads status files and upload receipts from the registered Orbit checkout. The default tracker upload index now combines the registered channels’ upload registers; explicit-root calls retain their existing behavior. Film 020 keeps its numbered live card in the separated layout.

A repaired same-day rehearsal failure retains a streak-reset marker. The recorded 29 Nov zero-blocker result is day 1, rather than reviving the earlier streak. Repeated passes retain that reset.

Validation:
- Tracker suite: 42 tests OK, one skipped (optional HOS sparse fixture absent).
- Split suite: 25 tests OK, including same-day failure repair and repeated-pass reset persistence.
- Final complete split-layout rehearsal at 08:26Z, code 6850cac95f: zero blockers; all categories zero; tests run. Recorded in the shared split latest/history files; computed streak is 1.
- PR #1447 CI passed on the code revision before this evidence-only commit.
- Diff checked: no secrets, addresses, account details or raw exports added.

No studio.py, jobs.py or gate changes. No repository move, upload, schedule, title, privacy or social change. Continue daily rehearsals; the actual move still waits for Ben and seven clean days.
