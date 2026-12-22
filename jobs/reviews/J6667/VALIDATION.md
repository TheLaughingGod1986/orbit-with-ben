# J6667 validation

All listed Python suites passed. Tracker skipped one unavailable live fixture.
The board publication suite passed with process-inspection and temporary-git
permissions after sandbox-only failures on its first run.

| Suite | Test file | Tests |
|---|---|---:|
| Archive invariants and commands | `test_queue_store.py` | 9 |
| Jobs | `test_jobs.py` | 77 |
| Workflow state | `test_workflow_state.py` | 35 |
| Board snapshot | `test_kanban_snapshot.py` | 36 |
| Relay | `test_chief_relay.py` | 132 |
| Board publication | `test_board_publish.py` | 52 |
| Tracker | `test_video_tracker.py` | 45 |
| Stage handoffs | `test_workflow_handoffs.py` | 28 |
| Review lane | `test_review_lane.py` | 5 |
| Delivery and listing | `test_listing_deliver.py` | 39 |
| Metadata git transactions | `test_metadata_git.py` | 21 |
| Channel scorecard | `test_channel_scorecard.py` | 9 |
| Email privacy | `test_email_ratchet.py` | 8 |
| Network privacy | `test_no_private_network.py` | 5 |

`node scripts/test_studio_app.cjs` passed, including the new closed-job link test.
Python compilation and `git diff --check` passed.

The real-queue rehearsal is reproducible with `scripts/measure_queue_archive.py`.
It asserts complete logical queue equality, queue Markdown, live jobs, ID-index
records, completed rows and daily/weekly board counts before versus after.
All compaction and timing writes ran against disposable copies on the scratch SSD.
The shared live queue has not been compacted; daily relay maintenance is disabled.
