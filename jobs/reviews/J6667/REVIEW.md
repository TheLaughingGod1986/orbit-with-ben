# J6667 — implementation ready for independent Chief review

Codex built this on `codex/J6667-queue-archive`. No live compaction or relay
activation has occurred. No approval or merge is claimed here. GBP 0.

The shared reader reconstructs complete records; monthly compaction writes durable
archives before removing active copies, preserves IDs and prevents archive edits.
All nonclosed records are scanned for links before selecting old closed records.
The CLI, relay, board builder, tracker, delivery/review tools and worker lookups
use the complete queue where they require historical state. The board also resolves
closed job links through its compact ID index, outside the runnable job list.
Full original records remain available through jobs.py show; recent completion
results use the existing board completed-job rows, avoiding large duplicated histories.

The disposable real-queue rehearsal used 6,669 records and `next_id` 6,670.
4,089 records were eligible. Active bytes fell from 38,383,158 to 15,438,116
(59.8%). All reconstructed records and the measured board output matched exactly.
The three-sample median load/write/local-commit time was 0.853 s before and
0.528 s after; write-only medians were 0.316 s and 0.205 s. The raw samples,
input hash and timestamp are in MEASUREMENTS.json. These exclude network and
publication; full archive reading/validation is retained for correctness. The
compact board ID index is 2,279,479 bytes for this input; full histories are kept
in the archives rather than duplicated in board.json.

Validation completed: 9 archive/command/relay tests; 77 job tests; 35 workflow
state tests; 36 board snapshot tests; 132 relay tests; 52 board publication tests;
45 tracker tests (one unavailable live fixture skipped); 28 handoff tests; 5 review
lane tests; and the Node board UI suite. Board publication tests initially hit
sandbox restrictions on process inspection/temp git worktrees, then all passed
with the necessary permissions. The delivery, metadata, scorecard and privacy suites also passed;
VALIDATION.md records all 501 Python tests across 14 suites.

The reviewer should check the rollout order in docs/QUEUE_ARCHIVE.md, the
read-only archived-record policy, board ID-index size, and the opt-in daily relay
hook. Approving the PR does not itself enable daily maintenance. All workers and
the board builder must receive the compatible readers before compaction starts.
