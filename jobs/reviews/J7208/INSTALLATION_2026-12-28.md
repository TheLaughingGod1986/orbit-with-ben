# J7208 installation receipt — 28 December 2026

Codex installed the already merged and independently reviewed archiver under the 28 December instruction in J7208, which records Ben’s approval of the swap. Earlier provenance holds are superseded by that instruction.

- Source: `scripts/archive_miniwork_scratch.py` on main, last changed in `a14ab15df4` (PR #2333). Working source and origin/main matched before installation.
- Tests: `scripts/test_archive_miniwork_scratch.py`, **33/33 OK** under both system Python and the scheduled Python 3.13 interpreter, including disposable fixtures and damaged-tar cases. The independent review remains `jobs/reviews/J7229/REVIEW.md`; its documented accepted limitations are unchanged.
- Installed at 18:33:21 UTC in `~/bin/archive_miniwork_scratch.py`. SHA-256 read back: `e28a13a09296b6596edcea06e5b6088947f2f9adafdae390b7c6e5c52a796f30`, matching main.
- Rollback script, beside the installed file: `archive_miniwork_scratch.py.J7208-20261228T183321Z.bak`. SHA-256: `297a35a8cd20801732c47517cb858f13ceaa005eeef2094eaf054e72cb004732`.
- Rollback LaunchAgent, in `~/Library/LaunchAgents/`: `com.local.archive-miniwork-scratch.plist.J7208-20261228T183321Z.bak`. SHA-256: `a3dc29c206cdc917849b37597b81242a6be606047a3a3694b630764f50e873aa`.
- Both backups have adjacent `.sha256` sidecars. Backup hashes matched their originals before replacement.
- Schedule remains **03:30 and 15:30 local time**. Arguments remain the Python 3.13 interpreter, installed script and `3`, with **`--move` added** because the previous script removed scratch automatically.
- LaunchAgent was idle; a process check found no running archiver. It was unloaded while idle and loaded with the amended arguments; launchd confirmed idle afterward. No run was interrupted, no real archive was started by hand, and no machine was restarted.
- Installation inspection also found the existing low-disk `nas_offload.py --apply` process already running; no second copy was started.

## Dry run and next scheduled run

**Dry run completed with exit 0:** 2,075 folders kept and three candidates, all under `~/_desk`: `J6547` (6 entries), `J6556` (5), `J6559` (7). All three jobs are done. A separate complete traversal of these candidates, with directory-read errors made fatal, found no film masters, video/audio files or paths named by any open, claimed or blocked job. Scratch proposed no candidates. No failure or stopped line appeared. No source or NAS file was removed. Local output: `~/_desk/J7208-dry-run.txt`; local first-run baseline: `~/_desk/J7208-install-baseline.json`.

The next real run is **29 December 2026 at 03:30 UTC** (London winter time). J7208 remains unfinished until its log is checked after that scheduled run. Check installed hash and schedule again, inspect the 03:30 section of `~/Library/Logs/archive-miniwork-scratch.log`, and for every moved folder read its `MOVED_TO_NAS.txt`, archive manifest and SHA-256 sidecar and verify the archived content. If the run is still active, leave it alone and update the dated wait. If anything is wrong, stop the idle schedule and report to the Chief; never interrupt an active run or delete anything on the NAS.

Spend: GBP 0. No YouTube or social changes.

Receipt validation: diff whitespace check, five private-network checks and eight email-ratchet checks passed.
