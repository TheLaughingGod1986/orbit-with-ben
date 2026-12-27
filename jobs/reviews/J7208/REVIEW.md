# J7208 Chief review — FIX, 27 December 2026

Reviewer: Codex, elected acting Chief; authority checked immediately before ruling.
Original job remains held. PR #2333 is not approved for merge or installation.
Reviewed exact head: `0e8f8997b86953f0c9585e4886f002eab95a2acb`, owner branch `j7208-archiver-sha`, base `main`, same repository.

## Evidence and decision

Read the complete job body, result and history, both proposed files, installed script (read only), and HOS PR #1356 audit summary. The worker's supplied synthetic test passes, including damaged and truncated archives. It proves basic content comparison, but does not prove safe deletion under the cases below.

Ran `reproduce_review_findings.py` against the exact candidate in disposable temporary directories. All four counterexamples reproduce; output is in `REPRODUCTION.txt`. No real archive was created by these tests, no production source was removed, and neither installed script nor LaunchAgent was changed.

1. **High: a source edited during read-back is removed without its new contents being archived.** The candidate hashes the source once, then compares that saved manifest with the tar. It never verifies the current source again before `shutil.rmtree`. The fixture changes a source file immediately after tar read-back; deletion still succeeds. Fix by excluding active writers with a shared exclusion mechanism, refreshing source identities/content and guards immediately before removal, and retaining anything whose stability cannot be proved. A second hash alone leaves a final check/delete race; do not claim it solves concurrency without writer exclusion. Cover added, replaced and modified files and newly introduced masters too.
2. **High: job protection is a stale snapshot, and loose files bypass it altogether.** The queue is read once at startup. The fixture adds an open job naming the folder during read-back; the folder is still removed. A separate fixture removes both a loose `film_MASTER.mp4` and a loose file explicitly named by a blocked job. Apply all protection rules to loose files, refresh the queue under the same removal exclusion, and fail closed if unreadable or changed. Protect real masters from production references rather than relying solely on the substring `master`; an ambiguous video should be retained.
3. **Medium: a pre-existing archive is renamed on a collision.** `write_and_verify` refuses an existing tar, but the caller then passes that tar to `keep_failed`, which renames it as FAILED. The fixture proves a prior archive is moved even though this run did not create it. Preserve pre-existing archives and sidecars byte-for-byte at their original paths. Only quarantine a newly created archive owned by this run, with collision-safe exclusive creation and one archiver run at a time.
4. **High, static finding: destination writability is not proof of a mounted NAS.** Production uses `os.access(A.root, os.W_OK)` but never verifies the expected mount. A leftover writable directory could receive the archive on the Mini, after which source removal still proceeds. Require an actual expected mounted destination and stable mount identity before archive creation and removal. Keep fixture-root overrides separate from production admission. Add negative tests.

Further acceptance requirements: preserve the required local `MOVED_TO_NAS.txt` receipt; retain complete path/type/link manifests as well as regular-file hashes; test symlinks, unreadable source paths, malformed queue data and archive collisions. Do not turn these fixes into a broad storage cleanup.

## Installation and ownership

The worker explicitly could not establish who wrote the 18 December rewrite. This review does not establish it either; machine ownership and file timestamps are not authorship proof. The original brief makes studio authorship a prerequisite to changing the installed utility. Leave it and its LaunchAgent untouched. A follow-up should perform bounded provenance research in existing local session/change records and report attributable evidence without publishing private session contents. If authorship cannot be established, return that specific finding for a Chief scope decision; do not install by inference or ask Ben to repeat authorization.

## Concrete follow-up

Queue one assembly repair/provenance task against PR #2333. It may repair and test repository code immediately, but may not merge, install, run real archival work or delete anything on the NAS. Preserve all existing waits and production holds. Once the repaired exact head and tests are ready, a separate non-producer elected Chief reviews it; installation still requires the authorship condition and a subsequent merge. J7208 stays blocked on that named follow-up, with a dated verification recorded in the queue.

No spend, publication, YouTube action or production PASS. Film links are inapplicable to this infrastructure review.

Startup disk check found about 7.4 GB free. The existing offloader's dry run listed only three eligible folders and negligible system-volume relief. No real archive was used as a test; the related HOS audit also flags prior offloader preservation deficiencies, so this review does not authorize a broader cleanup.
