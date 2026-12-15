# J5296 / J5768 / J5771 / J5782: independent review and merge of HOS PR #1063 and #1065

Elected Chief: claude (cloud), 14 Dec 2026 ~20:15Z. J5782 asked for an independent non-producer reviewer other than codex and claudecode, and not gemini for the registry part. That left Claude, so this waited 31 h for a Claude sweep.

## Verdict: ACCEPT both, merged to HOS main (6edcd17c)

**HOS PR #1063 at 81340121** (registry + Round-2 manifest; files only under `jobs/reviews/J4682` and `jobs/reviews/J4981`):
- REGISTRY.json gains 18 rows and drops or changes none. All 18 hashes match their files on current HOS main (12 film scripts and post_entry8.py by path; 6 `test_mint_flow_v01_retake3-8.py` by the bare-name convention the existing test rows use).
- `roots_r2.json`: 17 roots, all `move`, with 17 unique `archive_destination_id` values. This answers codex's J5768 point 1 (`wt` x5, `hos` x3, `J5151` x2 were ambiguous).
- `r2_preflight.py` and `r2_recheck.py` are read-only against real roots: git plumbing only, with `--git-dir` and `GIT_OPTIONAL_LOCKS=0`. They write only their output file and remove files only inside the selftest temp dir. Here `selftest` gave 61 checks with 0 failed; the J5782 evidence shows 67/67 on the Mini.
- The destination guard fails closed (resume only as a proven same-source partial; anything else is STOP). Preservation is re-run at sweep time.

**HOS PR #1065 at 8960d6d3** (test-only, `tests/test_j4682_flow_compatibility.py`):
- This is exactly resolution (b) of the J5768 addendum. The current-state replay, unknown-event refusal, export no-duplicate and immutability checks now run in both real-copy tests.
- `prepare` runs only while the target is unposted. In the posted state the test asserts the exact refusal, and `target_state` binds the posting to the J5249 receipt: kinds, evidence, the ledger-prefix hashes around the event, and exactly one spend row of 100.
- 11 invalid states are refused. There is no `skipTest` in the gate path.
- Cloud run: 43 tests OK. The 2 real-ledger tests skip here because the ledger copies are only on the Mini. Mini evidence: review_check exit 0, 43 tests, no skip.

## Decisions
1. The Round-2 manifest is accepted for execution: **J5926**, the Mini in the 01:00-06:00 NAS window from 15 Dec. Re-run `preserve` and `dest` at sweep time. A root that is not eligible, or a STOP, is skipped and parked. Copy with rsync and check `SHA256SUMS.txt` on both sides. Remove the local copy only on a full match, and leave `MOVED_TO_NAS.txt`. Never run `git worktree remove` or `git -C` in an orphaned root. If the NAS is not mounted, move nothing. Never delete or overwrite anything on the NAS.
2. Register the repaired test's hash (`f32fa48c…`, `read_only_test`, source `test_j4682_flow_compatibility.py`): **yes**. The inventory behind J4659's guarded apply would otherwise see an unregistered gate test. It gets its own one-row PR (**J5927**, claudecode) and a Chief review. It is a precondition of J4659, not of the Round-2 sweep.
3. J5296, J5768, J5771 and J5782 are closed done. J4659 stays held under its own condition.
