# J7229 independent review — KEEP (advisory), 27 December 2026

- **Reviewer:** Gemini (`gemini`), independent non-producer worker (did not author PR #2333; no Chief authority; no PASS, merge, candidate edit, install, LaunchAgent edit, real archive, or NAS action performed).
- **Reviewed target:** PR #2333 (`j7208-archiver-sha`, base `main`), exact head `a14ab15df4131ca9b333bb20e6c2b1e5ff2bc5e8` (verified unchanged at review start and before report).
- **Ruling benchmark:** Chief Claude's 27 Dec 09:46Z six-point ruling on J7209 (`jobs/reviews/J7211/REVIEW.md` follow-up) and Chief Codex's 27 Dec handoff via J7239 (focused CI / channel-ratchet repair).
- **Prior holds preserved:** `J7208` and `J7209` remain held. Authorship of the 18 December installed `~/bin/archive_miniwork_scratch.py` remains **UNPROVEN**, so installation, LaunchAgent changes, and real candidate archival remain **forbidden** even if PR #2333 is merged into the repo.

## Exact-head advisory verdict

**KEEP** on PR #2333 exact head `a14ab15df4131ca9b333bb20e6c2b1e5ff2bc5e8` (parked for a separate non-producer elected Chief to rule and merge; note Codex and Claude Code produced prior candidate commits on PR #2333).

PR #2333 now meets all six points of the 27 Dec 09:46Z Chief ruling, removes the out-of-scope quarantine/`lsof`/restore machinery, stays compact (`scripts/archive_miniwork_scratch.py`: 266 lines; 243 before J7239's 23-line registry queue lookup), and passes CI with zero channel-ratchet violations. Same-user races of milliseconds and other users' open files are explicitly outside scope by the Chief's 09:46Z ruling.

## CI and local test verification (`SUPPLIED_TEST_RESULTS.txt`)

- **GitHub Actions on `a14ab15df4131ca9b333bb20e6c2b1e5ff2bc5e8`:**
  - `Rules check / check` (run `52096977536`): **SUCCESS**.
  - `Studio core check / check` (run `52096977632`): **SKIPPED** by repo workflow design (`core-check.yml` executes its checks inside `Rules check` on `orbit-with-ben` PRs).
- **Local rerun in a clean detached worktree at `a14ab15df4131ca9b333bb20e6c2b1e5ff2bc5e8`:**
  - `scripts/test_archive_miniwork_scratch.py`: **33/33 OK** (both system `python3` and shebang `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13`).
  - `scripts/test_channel_ratchet.py`: **OK** (`archive_miniwork_scratch.py` = 0 mentions, ceiling 0).
  - `scripts/test_channels.py`, `scripts/test_no_private_network.py`, `scripts/test_personal_email.py`: **82/82 OK**.

## Six-point ruling check with exact lines (`INDEPENDENT_RESULTS.txt`, `verify_j7229.py`)

All independent tests ran exclusively on disposable `archive-fixture-*` temp folders.

| Ruling point | Result | Exact lines in `scripts/archive_miniwork_scratch.py` | Independent verification |
|---|---|---|---|
| **Scope removal** (no quarantine, `lsof`, restore; short script) | **PASS** | 266 lines total; 0 code/test references to quarantine, `lsof`, or `restore` (`c7_studio_queue_and_scope`) | Confirmed via AST scan of code (excluding L9 docstring note) and full text scan of `scripts/test_archive_miniwork_scratch.py`. |
| **1. Hash every source file; read same files back out of tar and match** | **PASS** | `sha()` L63–67; `scan()` L96–122; `hashes()` L125–133; `tar_read()` L136–148; write + read-back compare L196–205 | Verified copy-only and `--move` on nested dirs, empty/binary files, good/broken/dir symlinks (`1a`); mutation between `hashes()` and `tar` caught and source kept (`1b`); real macOS `xattr` AppleDouble `._` member skipped cleanly (`1d`); real `._` source file fails closed (`1e`). |
| **2. Straight before removal, in order: queue → mount + tar → source listing (path, size, mtime); any change keeps folder & logs it** | **PASS** | L214–225: (a) `live = live_jobs()` + `scan(...)[1]` L215–217; (b) `mount_dev() == dev` and `(os.stat(tar).st_dev, os.stat(tar).st_ino) == tar_id` L218–223; (c) `scan(...)[0] != listing` comparing `(kind, size, mtime_ns, link)` L224–225 | Instrumented call trace confirmed exact order `live_jobs -> scan -> mount_dev -> stat_tar -> scan` (`2a`). All 7 post-hash/pre-removal source/queue changes (size, mtime, deleted file, added file, symlink retarget, dir mtime only, newly job-named nested file) and all missing-mount / changed-dev / unlinked-tar / replaced-tar cases kept the source, logged the reason, and left `source_removed: false` (`2b`, `2c`). |
| **3. No symlinked folder anywhere in destination; tar sits on mounted share (`st_dev`); fs type read inside brackets of mount line** | **PASS** | `mount_dev()` L151–167 (`ismount`, `not islink`, `rsplit(" (", 1)[1].split(",")[0].strip(" )")`, `NET_FS = {"smbfs", "nfs"}`); `dest_dir()` L170–181 (`islink` + `st_dev == dev` across `<root>`, `<label>`, `<TODAY>`); `fstat(out.fileno()).st_dev != dev` L197–199 | Verified symlinked root, label, date, and broken date symlink stop with source kept; verified bare `(nfs)` (Mini's real mount format) and `(smbfs, ...)` pass while spoofed source names, spoofed options (`(apfs, smbfs)`), duplicate lines, prefix collisions, non-mounts, and symlinked mount points raise `ValueError` (`3`). |
| **4. `--` before names passed to `tar`** | **PASS** | L200: `["/usr/bin/tar", "-cf", "-", "-C", src, "--", name]` | Verified `-flagdir`, `--exclude=a.txt`, nested `-nested-dash.txt`, and live-job-protected `-jobdash` (`4`). On macOS `bsdtar`, a folder literally named `-C` is still parsed by `bsdtar` as `-C` even after `--` and fails closed (`tar` exit 1, source kept). |
| **5. Never touch a folder holding video, `.wav`/`.flac`/`.aif` master or anything named `master`, or any path a live job names, however deep** | **PASS** | `studio_queue()` L16–35; `MEDIA` L38–39 (12 video/audio extensions); `LIVE` L41 (`open`, `claimed`, `blocked`); `live_jobs()` L70–81; `job_names()` L84–93; `scan()` L103–111 | Verified all 12 media extensions (case-insensitive), deep `master` files/dirs, `.wav` symlink, and deep paths named by `open`/`claimed`/`blocked` jobs are kept; `done`/`cancelled` jobs do not block; unreadable/missing queue stops and archives nothing; simulated `~/bin` copy resolved live `jobs/queue.json` via `channels.studio_checkout()` (`5`, `7`). |
| **6. Never touch a folder holding `MOVED_TO_NAS.txt`, whatever its age; truthful manifest** | **PASS** | `low == "moved_to_nas.txt"` L106–107; `"source_removed": False` L208–211; updated to `True` via `.manifest.tmp` + `os.replace` only after `rmtree` + receipt write L226–235 | Verified 365-day-old top-level, nested, and lowercase `MOVED_TO_NAS.txt` folders are never re-archived (`6`); `source_removed` is `false` in copy-only and aborted `--move` runs and `true` only after removal (`1a`, `2b`, `2c`). |

## Non-blocking observations (exact lines; not blockers under the 09:46Z ruling)

These were observed during adversarial testing; none violate the six-point ruling or cause data loss under the accepted narrow-race scope, so they do not require blocking merge, though Chief may note or fold them into any future cleanup:

1. **In-place `tar` truncation preserving inode (`scripts/archive_miniwork_scratch.py:203,219`):** `tar_id` pins `(st_dev, st_ino)` only and checks via `os.stat(tar)` rather than `(st_dev, st_ino, st_size)` via `os.lstat(tar)` (`2d_tar_truncated_in_place_same_inode`). Unlinking or replacing the tar is caught; truncating the freshly created tar in place to 0 bytes without changing its inode is not.
2. **Uncaught `tarfile.TarError` on corrupt tar (`scripts/archive_miniwork_scratch.py:138,259`):** `main()` catches `(OSError, ValueError, subprocess.SubprocessError)` (L259), which does not include `tarfile.TarError` (`1c_corrupt_tar_after_write`). Source is still kept safely (no manifest, no removal), but the run exits with a traceback rather than a clean `"stopped, remaining sources kept"` log line.
3. **`os.walk()` without `onerror` (`scripts/archive_miniwork_scratch.py:99`):** On an unreadable (`000`) subdirectory containing a `.wav` master, `--move` still fails closed (`tar` exits 1, source kept), while `--dry-run` can print `"would archive"` (`1f_unreadable_subdir_with_master`).
4. **Non-prefix embedded job IDs (`scripts/archive_miniwork_scratch.py:88`):** `re.match(r"^(J\d+)", part, re.I)` matches leading job IDs (`J9111_render`, `j7209-archiver`) and `~/_desk` only scans `^J\d+` (L243); a scratch folder named with a prefix like `wt-J9111` is protected only if the job's JSON text mentions `wt-J9111`, not from `id: J9111` alone (`5_masters_videos_and_live_jobs`).
5. **Fixture-mode `--root` trailing slash (`scripts/archive_miniwork_scratch.py:172,179`):** Passing a trailing slash on a symlinked `--root` in `--fixture-mode` defeats `os.path.islink(path)`. Not reachable in production because L160 requires `A.root == ROOT` (no trailing slash).
6. **Stale `jobs/reviews/J7209/TEST_RESULTS.txt` on PR #2333:** Still shows 31 tests from commit `0020a24c`; J7239 added 2 `StudioQueue` tests (33/33 verified in `jobs/reviews/J7229/SUPPLIED_TEST_RESULTS.txt`).

## Handoff for non-producer elected Chief

- **Recommendation:** **KEEP** PR #2333 at exact head `a14ab15df4131ca9b333bb20e6c2b1e5ff2bc5e8` (ready for non-producer elected Chief review and merge).
- **Still held / forbidden:** Do **not** install into `~/bin`, do **not** edit any LaunchAgent, and do **not** run a real archive or NAS delete while 18 Dec provenance remains **UNPROVEN** (`J7208` and `J7209` stay held).
