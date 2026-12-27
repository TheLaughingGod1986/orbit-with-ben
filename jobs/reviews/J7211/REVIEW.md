# J7211 independent technical review — FIX (advisory), 27 December 2026

Reviewer: Gemini (`gemini`), non-producer technical reviewer (no Chief authority; no PASS, merge, candidate edit, install, LaunchAgent change, real archive, or NAS action performed).
Reviewed target: PR #2333 (`j7208-archiver-sha`, base `main`, same repository), exact head `88b55fef9ad11cafebcbc6d9650fbc08ddf3b8f7` (verified unchanged at review start and before report).
Prior holds preserved: `J7208` and `J7209` remain held; installation remains prohibited.

## Exact-head recommendation

**FIX** on PR #2333 exact head `88b55fef9ad11cafebcbc6d9650fbc08ddf3b8f7`.

Do **not** accept `--move` for merge or production use, and do **not** install the script on the Mini. The copy-only default path improves meaningfully on the initial `0e8f8997` candidate, but the opt-in `--move` path added in `88b55fef` does **not** achieve safe writer/queue exclusion and introduces reproducible data-loss, fail-open `lsof`, off-mount archival, non-atomic restore/receipt, and aged-receipt self-destruction bugs. Even the copy-only path has destination-symlink, mount-line parsing, leading-dash `tar`, non-video master, and nested job-reference gaps that must be repaired. Authorship of the installed 18 December rewrite remains unproven, so the J7208 #1 installation prohibition remains in force.

This recommendation is advisory for the dependent non-producer Chief job (`J7212`).

## Verification summary

- **Candidate isolation:** Checked out `88b55fef9ad11cafebcbc6d9650fbc08ddf3b8f7` in a clean detached worktree on the scratch SSD; made zero edits to the candidate or PR #2333.
- **Supplied tests rerun (`SUPPLIED_TEST_RESULTS.txt`):** `python3 -m unittest -v scripts/test_archive_miniwork_scratch.py` -> 83 run, 82 passed, 1 intentional skip (`test_verified_copy_retains_source_and_complete_manifest` under `GuardedMove`). Passing the supplied suite does not prove safe removal.
- **Independent disposable counterexamples (`reproduce_j7211_counterexamples.py`, `COUNTEREXAMPLE_RESULTS.txt`):** 13/13 reproduced deterministically against the unmodified candidate using disposable `archive-fixture-*` directories only. No production sources, NAS files, installed binaries, or LaunchAgents were touched.

## What exclusion guarantee actually holds at `88b55fef`

1. **Cooperating archivers only:** `archive_lock()` (`fcntl.flock` on `~/_desk/locks/archive-miniwork-scratch.lock`) serializes concurrent runs of this script only. It does **not** exclude any scratch writer (`ffmpeg`, render/build scripts, git worktrees, agents) and does **not** synchronize with `jobs.py` / `studio.py` (`studio-metadata.lock`) or remote `origin/main` queue updates.
2. **Pathname detachment only, not same-user isolation:** `os.rename(orig, held)` into `src/.archive-quarantine-<pid>-<ns>` (`0o700`) stops a writer that opens `orig` *strictly after the rename* from reaching the quarantined inode by its old name. It provides **zero** same-user access control: on this single-user Mini, every studio worker and shell shares the same UID and can list, enter, and modify `src/.archive-quarantine-*`.
3. **No lock across the verification-to-removal window:** `quarantine_and_remove()` checks `source_evidence` + `hash_manifest` (lines 338–343), `live_job_text` (line 346), and `destination_identity` (line 349) **before** running `tar_manifest(tar)` (line 351 — a full archive read-back over SMB that can take tens of seconds to minutes on multi-GB scratch folders) and the second `open_handles(qdir)` (line 353), followed directly by `shutil.rmtree(held)` (line 359). Nothing prevents queue updates, same-user quarantine writes, mount loss, or archive deletion/replacement during or after those checks.
4. **`lsof` is a fail-open, single-UID snapshot, not an exclusion mechanism:** `open_handles()` discards `stderr` (`subprocess.DEVNULL`) and treats `returncode == 1` with empty `stdout` as clear (`False`). On macOS, `/usr/sbin/lsof` exits `1` with empty `stdout` and `stderr` warnings on `can't opendir` (Permission denied) and `can't stat` (missing path), causing `open_handles()` to **fail open** even while a file inside is actively held open. Additionally, unprivileged `lsof` only observes 1 UID (the invoking user) while 34 other system/daemon UIDs are running on this machine and are completely invisible to it.

## Reproduced findings (exact head `88b55fef9ad11cafebcbc6d9650fbc08ddf3b8f7`)

### High severity (data loss / guard bypass / fail-open)

1. **Final queue race deletes newly job-protected folders (`1_final_queue_race_deletes_job_protected_folder`).**
   - `quarantine_and_remove()` reads `A.queue` at line 346, before `tar_manifest(tar)` (line 351) and the second `open_handles(qdir)` (line 353), without holding `studio-metadata.lock`.
   - **Reproduced:** Adding an open job naming `folder` during the pre-removal `tar_manifest` read still exits `0`, deletes `folder`, and writes `MOVED_TO_NAS.txt`.

2. **Same-user quarantine writes between re-hash and `rmtree` are silently destroyed (`2_same_user_quarantine_write_between_rehash_and_rmtree`, `3_same_user_quarantine_write_after_second_lsof`).**
   - Mode `0o700` on `src/.archive-quarantine-*` does not block same-user processes. Any same-user write/addition inside `held` that closes during `tar_manifest(tar)` is invisible to the second `lsof`, and `source_evidence`/`hash_manifest` are never re-checked; any write after the second `lsof` and before `shutil.rmtree(held)` is likewise destroyed.
   - **Reproduced:** Both mid-window (during `tar_manifest`) and post-`lsof` same-user writes into the `0o700` quarantine directory are permanently removed while `folder.tar` lacks the new data (`rc=0`, `source_exists=False`).

3. **`open_handles()` fails open on `lsof` stderr errors and hides active open handles (`4a_real_lsof_fail_open_on_stderr_and_hidden_open_handle`, `4b_unprivileged_lsof_partial_visibility_other_uids_invisible`).**
   - Lines 285–293 discard `stderr` (`subprocess.DEVNULL`) and return `False` on `returncode == 1 and not stdout.strip()`.
   - **Reproduced live with real `/usr/sbin/lsof` (no mocking):** With an actively open Python file descriptor inside a `0o000` subdirectory, `/usr/sbin/lsof -n -P +D` prints `WARNING: can't opendir(...): Permission denied` to `stderr`, prints empty `stdout`, exits `1`, and `open_handles()` returns `False` (clear). Calling `open_handles()` on a nonexistent path also returns `False`. Live probe on this host also confirmed unprivileged `lsof` sees only 1 UID vs 34 other active UIDs in `ps`.

4. **Mount loss and archive deletion/replacement after validation still delete the source (`5_mount_loss_after_pre_removal_check_still_deletes`, `6_archive_deleted_after_reread_still_deletes_source`).**
   - `destination_identity()` runs at line 349 before `tar_manifest(tar)` and the second `open_handles()`. `tar_manifest(tar)` opens `tar` by pathname without pinning `(st_dev, st_ino)` or checking sidecars (`.sha256`, `.manifest.json`), and neither mount identity nor archive/sidecar presence is re-checked after `open_handles()`.
   - **Reproduced:** Losing the destination mount or unlinking `folder.tar` during the second `open_handles()` call still results in `rc=0` and permanent deletion of `folder`.

5. **Symlinked destination subdirectory bypasses `destination_identity()` and writes archives off-mount (`7_symlinked_dest_subdir_writes_off_mount_and_deletes_source`).**
   - `destination_identity()` checks `mount.is_symlink()` and `root.is_symlink()`, but never checks intermediate directories (`<label>`, `<TODAY>`) and never verifies `os.fstat(tar_fd).st_dev == mount_st.st_dev`.
   - **Reproduced:** Symlinking `dest` (`<root>/test-src/<TODAY>`) to an external directory outside the destination root passes all checks, writes `folder.tar` off-mount, and deletes the source under `--move`.
   - **Related static defect:** Line 380 checks `any(k in matching[0] for k in ("smbfs", "nfs"))` against the entire `/sbin/mount` line rather than parsing the filesystem type inside `(...)`.

6. **Aged `MOVED_TO_NAS.txt` receipt folders are re-archived and their original archive pointer is destroyed (`9a_aged_receipt_folder_rearchived_destroying_original_pointer_and_manifest_inaccurate`).**
   - `test_receipt_folder_is_not_rearchived` only tests a newly created receipt folder skipped because `st_mtime > cutoff`. `archive()` only skips `*.MOVED_TO_NAS.txt` sidecars, never folders containing `MOVED_TO_NAS.txt`.
   - **Reproduced:** Once `folder/MOVED_TO_NAS.txt` ages past `days` (e.g. 5 days) and `TODAY` advances, `--move` archives the receipt into a new tar, deletes the original `MOVED_TO_NAS.txt`, and overwrites it with a receipt pointing to the archive of the old receipt—destroying the link to the original real archive.
   - **Related defect:** `write_and_verify()` writes `"source_retained": true` into `.manifest.json` (line 264) and never updates it when `--move` deletes the source.

### Medium severity (race crashes, symlink escape, guard & CLI gaps)

7. **`restore()` TOCTOU race overwrites recreated empty directories or crashes the run (`8a_restore_toctou_overwrites_writer_empty_dir_inode`, `8b_restore_toctou_nonempty_crashes_run_and_orphans_quarantine`).**
   - Lines 301–307 check `os.path.lexists(orig)` then call plain `os.rename(held, orig)`.
   - **Reproduced (8a):** If a writer creates an empty directory at `orig` (and holds a `dir_fd` to it) between `lexists` and `os.rename`, POSIX `rename(dir, empty_dir)` atomically overwrites the writer's new directory inode (`writer_ino != restored_ino`), causing the writer's subsequent `open(..., dir_fd=...)` to fail with `ENOENT`.
   - **Reproduced (8b):** If a writer populates `orig` in that window, `os.rename` raises an uncaught `OSError` (`ENOTEMPTY`), crashing `main()` with exit `1` and leaving `.archive-quarantine-*` orphaned in `src`.

8. **`write_receipt()` intermediate-symlink race writes outside `src` (`9b_write_receipt_intermediate_symlink_escapes_src`).**
   - Lines 315–321 call `os.mkdir(orig)` then `open(os.path.join(orig, "MOVED_TO_NAS.txt"), "x")` by path rather than via a pinned `O_DIRECTORY | O_NOFOLLOW` descriptor.
   - **Reproduced:** Swapping `orig` to a symlink pointing outside `src` between `mkdir` and `open` causes `MOVED_TO_NAS.txt` to be written into the external directory. Removing `orig` in that window also raises an uncaught `FileNotFoundError`.

9. **Original J7208 & guard gaps (`10_tar_leading_dash_and_nonvideo_master_and_nested_job_gaps`).**
   - **Leading-dash names:** Line 244 invokes `["/usr/bin/tar", "-cf", "-", "-C", src, *members]` without `--`; a folder named `-flagdir` fails archival (`tar` interprets it as an option).
   - **Non-video masters & production references:** Guarding all `VIDEO_EXT` files protects ambiguous videos conservatively, but dropping `master`-name protection leaves non-video master assets (e.g. `028_VO_MASTER.wav`) unguarded and deleted under `--move`; production-reference master lookup from J7208 `REVIEW.md` is still unimplemented.
   - **Nested job references:** `named_by_live_job()` checks only the top-level directory `name`. A folder (`batch_dir`) containing a nested file/subfolder named by a live job (`J9999_active_stem.bin`) is archived and removed under `--move`.
   - **Queue validation fidelity:** `live_job_text()` reads `jobs/queue.json` directly rather than using `queue_store.load()`'s duplicate/archive integrity checks and does not coordinate with `studio-metadata.lock`.

## Verification against J7208 requirements & provenance

| Requirement | Status at `88b55fef` | Notes |
|---|---|---|
| J7208 #1: Establish authorship of 18 Dec rewrite; leave untouched if Ben's | **UNPROVEN / HOLD** | All three J7209 bounded searches found no attributable evidence of 18 Dec authorship. Timestamps/ownership are not proof; raw private logs were not published. **Installation remains prohibited.** |
| J7208 #2: SHA-256 source + tar read-back match; safe removal; never remove masters or live-job folders | **FAIL (`--move`) / PARTIAL (copy-only)** | Copy-only hashing works on regular files/dirs/symlinks, but `--move` fails under races, `lsof` fail-open, off-mount symlink, non-video masters, nested job names, and aged receipts. |
| J7208 #3: Synthetic + damaged-tar tests; PR parked for Chief; no install/real archive/NAS delete | **PARTIAL** | 83 supplied disposable tests pass (1 skip) and PR is parked, but supplied tests missed all 13 counterexamples above. |
| J7208 `REVIEW.md`: Writer + queue exclusion, mount proof, `MOVED_TO_NAS.txt`, complete manifest | **FAIL** | Quarantine + `lsof` does not establish writer or queue exclusion; mount check lacks `st_dev`/no-symlink enforcement; aged receipts self-destruct; `.manifest.json` falsely keeps `source_retained: true`. |

## Precise repairs required

### Required before accepting copy-only mode (minimum safe baseline)
1. **Pin destination mount to actual archive descriptor:** Walk/create `<root>/<label>/<TODAY>` rejecting symlinks at every component (`O_NOFOLLOW`), verify `os.fstat(output.fileno()).st_dev == mount_st.st_dev` on `tar`, `.sha256`, and `.manifest.json`, and parse `/sbin/mount` filesystem type strictly from the first token inside `(...)` (`{"smbfs", "nfs"}`).
2. **Pass `--` to `tar`:** `["/usr/bin/tar", "-cf", "-", "-C", src, "--", *members]`.
3. **Broaden master and job guards:** Keep all-`VIDEO_EXT` protection, restore conservative protection for non-video masters (e.g. `.wav`/`.flac`/`.aif`/`.aiff` and `master` tokens) plus production-reference checks, and check every relative path/component inside `man` against `live_job_text()` (using `queue_store.load` validation semantics where applicable).
4. **Skip receipt folders permanently:** Any directory containing `MOVED_TO_NAS.txt` (especially receipt-only directories) must be skipped unconditionally regardless of `mtime`.

### Required before `--move` (any source deletion) can ever be accepted
5. **Fix `lsof` fail-open and scope honestly:** Capture `stderr=subprocess.PIPE`; return `False` **only** when `r.returncode == 1 and r.stdout == "" and r.stderr == ""`. Treat any non-empty `stderr` or other exit code as fail-closed (`True`). Document explicitly that unprivileged `lsof` is same-UID defense-in-depth only, not a cross-user or concurrency lock.
6. **Close exclusion and ordering defects — or disable `--move`:**
   - Reorder `quarantine_and_remove()` so slow `tar_manifest(tar)` (verifying pinned `(st_dev, st_ino)` + `st_dev == mount_dev` + intact `.sha256`/`.manifest.json` sidecars) runs **before** the final source/queue/mount/lsof checks, and re-check `destination_identity()` and `os.stat(tar)` identity immediately before removal.
   - Hold the studio metadata lock (`<git-common-dir>/studio-metadata.lock`) across the final queue check (and check against fresh queue state) before removal; do not treat an unlocked `queue.json` read as queue exclusion.
   - Recognize that on a single-user host, `0o700` quarantine + `lsof` cannot close the final write-vs-`rmtree` race against uncoordinated same-user writers or invisible other-UID processes. Either integrate scratch producers with an explicit shared lock/lease contract (and refuse `--move` on unmanaged folders) or keep deletion disabled (`copy-only`) until Chief/Ben accepts an explicit residual-risk boundary after fixing items 1–9.
7. **Atomic no-overwrite `restore()`:** Replace `lexists` + `os.rename` with macOS `renamex_np(held, orig, RENAME_EXCL)` (via `ctypes` libc, failing closed if unavailable), catch `EEXIST`/`ENOTEMPTY`/`OSError` without aborting the run, and log the intact quarantine path clearly.
8. **Descriptor-pinned `write_receipt()` and truthful manifest:** After `os.mkdir(orig)`, open `orig` with `O_RDONLY | O_DIRECTORY | O_NOFOLLOW` and create `MOVED_TO_NAS.txt` via `os.open(..., O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, dir_fd=dfd)` (falling back safely to `<name>.MOVED_TO_NAS.txt` on `OSError`, never raising uncaught). Do not record `"source_retained": true` in `.manifest.json` when `--move` is used.
9. **Add negative tests** covering all 13 counterexamples in `reproduce_j7211_counterexamples.py`.

## Hold and next step

- Keep `J7208` and `J7209` held; keep PR #2333 unmerged and uninstalled.
- Hand off to `J7212` (dependent non-producer Chief job) for final ruling, scope decision on copy-only vs guarded `--move`, and provenance disposition.
