# J7209 partial repair checkpoint — 27 December 2026

Producer: Codex. Existing PR #2333 branch retained. No PASS, merge, install,
LaunchAgent change, real archive run, or NAS deletion was performed.

## Implemented

Source removal and cache cleanup are disabled. A second hash cannot close a
check/delete race with existing uncoordinated writers. This candidate therefore
retains every source, including changes/new files/masters introduced during
read-back. It makes verified archive copies only and does not reclaim space.
All video files are conservatively protected, including names without MASTER;
loose files receive job/video guards. Queue schema errors fail closed. Archive
and sidecar collisions preserve original paths, exclusive creation prevents
replacement, and failed new copies remain without a verification manifest.
A complete path/type/link/hash manifest accompanies successful copies.
Production admission requires the exact expected staging network mount and
compares its identity before creation; overrides need disposable fixture mode.
A common archiver lock serializes cooperating archivers. This does not exclude
writers, and is explicitly not claimed to do so.

## Remaining work; do not approve as a replacement

Integrate and prove shared exclusion with all relevant writers and queue updates
before restoring deletion; refresh identities, content and job/master guards
under that exclusion immediately before removal. Then implement the truthful
MOVED_TO_NAS.txt receipt and test its removal protocol. No move receipt is written
by this checkpoint because no move takes place. Add production source-reference
master checks if conservative all-video protection is narrowed. Audit hard-link
identity and filesystem metadata preservation: this candidate fails closed on
unsupported tar entry types rather than claiming full fidelity. Fresh queue-change-before-copy, network-filesystem admission and mount-loss
during read-back negative tests are now covered.
The post-copy mount check now rejects a lost or changed mount before a
verification manifest is written. It does not pin the destination filesystem
throughout creation; that must still be resolved before installation. Existing
sources are retained even in that case.

## Bounded provenance result

Searched existing local agent logs/session records for the installed utility's
exact basename, then inspected only matching tool metadata. Matches identify
27 December review/repair work, not an attributable 18 December installed-script
rewrite. No verified author was established. File ownership, commit identity,
and timestamps were not treated as authorship evidence. No raw private session
text is included. Ownership prerequisite remains unmet; no installation allowed.

## Validation and system disk

34 disposable regression tests pass (TEST_RESULTS.txt); byte-compilation and
whitespace checks pass. Tests now require retention rather than the original
unsafe deletion behavior. They are not evidence of complete review compliance.
The isolated worktree is on the scratch SSD. System free space was about 6 GB;
the existing offloader dry run found no candidates and reported the archive
unwritable. No broad cleanup or archive was attempted under this narrow task.

Resume this same job/branch, preserve J7208's hold, and submit a completed exact
head to a separate non-producer elected Chief. This checkpoint is not eligible
for self-approval or installation.


## Second bounded run — 27 December, copy validation only

Resumed existing PR branch from bc45011553; did not replace the five-step plan.
Added before/after source identity and metadata evidence for every supported path,
content revalidation, queue fingerprint revalidation, late loose-file job guard,
post-copy mount identity validation, unknown-status fail-closed handling, and
explicit rejection of hard links. Copy verification now withholds its manifest
when a source, link, mode, queue or destination changes during read-back. These
checks do not provide writer exclusion and never authorize source removal.

Validation: 34 disposable regression tests; seven personal-email checks and five
private-network checks pass; byte-compilation and git diff whitespace checks pass.
The personal-email suite emits an existing unclosed-file ResourceWarning from
studio_thread.py; no test failures. No real archives were run.

Additional bounded provenance search: 29 date-selected session files contained no
utility-basename matches. A separate scan of 65 Claude project JSONL files
(127,971,054 bytes; cap 300 recent files/128 MB, individual files <=16 MB) found 54
basename mentions, none explicitly timestamped 18 December. This is a bounded
negative result, not exhaustive evidence and not authorship attribution. Raw
session contents were not copied to the repository. Ownership remains unproven.

Next implementation work is larger than one short unattended run: inventory and
integrate all relevant scratch producers with a shared writer protocol and the
queue metadata lock, prove closed admission for legacy/uncoordinated sources,
and implement and test actual removal with MOVED_TO_NAS.txt only when a move is
safe. A generic advisory lock around this archiver or a second source hash does
not meet that requirement. Do not add a misleading MOVED_TO_NAS receipt while
sources remain in place. No completion, PASS, merge or installation is claimed.
J7208 stays held. A separate non-producer Chief reviews the final implementation;
this checkpoint is still partial and must not be installed.


## Third run — Claude Code (claudecode), 27 December: guarded move

Producer: Claude Code, continuing the same branch from 88df5f31ba. Not a reviewer.

Implemented an opt-in `--move` that does not depend on writers cooperating.
Default behaviour is still copy-only, so every earlier retention test holds.
With `--move`, after a verified copy each folder is:
1. renamed atomically (same filesystem) into a fresh `0700` quarantine dir
   `.archive-quarantine-<pid>-<ns>` inside the source root, so no path-based
   writer can reach it by its old name;
2. rejected if `lsof +D` shows any open file, dir or cwd inside it; lsof
   failure or unknown output also counts as "open" (fails closed);
3. re-checked under the archiver lock: full path identity (device, inode, mode,
   size, mtime, uid/gid, link target; ctime ignored because rename changes it)
   and SHA-256 content equal the verified copy; queue still does not protect
   it; NAS mount identity unchanged; archive re-read matches; lsof again;
4. otherwise renamed back. If the original path reappeared meanwhile, it is
   never overwritten: the source stays intact in quarantine and is logged.
   Later runs never archive or remove quarantine dirs or sidecar receipts;
5. only then removed and `MOVED_TO_NAS.txt` created at the original path
   (exclusive mkdir + `x` open). If a writer recreated the path, the receipt
   goes beside it as `<name>.MOVED_TO_NAS.txt` and the writer's folder is left alone.

Loose files and caches are never removed (copy only). Folders holding any
video file are never archived.

Residual risks the reviewer should judge: a process that holds the folder open
only by an fd opened *after* the second lsof and before rmtree (needs a path or
inherited fd into the private quarantine dir); writers that use the old path
after rename create a fresh folder, which is kept and gets the sidecar
receipt. Hard links and special files still fail closed. A real `--move` run,
install and LaunchAgent change stay unauthorized.

Tests: 83 run, 82 pass, 1 skip (the copy-only success test, which does not
apply under `--move`). The `GuardedMove` class reruns every copy-safety test
with `--move` on, plus 15 new move negatives: clean move + receipt, receipt
folder not re-archived, mocked and real open file, late write, late new file,
late master, late job protection, mount change before removal, archive
damaged before removal, path recreated during quarantine, path recreated after
removal (sidecar receipt), lsof failure, loose files kept, video folder kept.
Mutation check: with the lsof guard disabled, the real-open-file and
lsof-failure tests fail (so they test what they say).

Provenance, extra bounded search: Codex rollouts for 17-19 Dec (186 files) and
Claude project JSONL changed 17-19 Dec (190 files) have zero matches for the
utility name or `bin/archive_`; Gemini records mentioning it were all last
modified 20 or 27 Dec (not opened). The `~/bin` file mtime (18 Dec 17:47) is not
authorship evidence. Ownership remains UNPROVEN: no install allowed.


## Third run (Claude Code, 27 Dec ~10:10Z): rebuilt to the Chief's smaller scope

Chief ruling 27 Dec 09:46Z (claude, elected Chief; evidence jobs/reviews/J7211/REVIEW.md) set the
bar at scripts/nas_offload.py's: untouched for days, SHA-256 on both sides, then remove. Same-user
millisecond races are accepted risk. The script was rewritten from scratch to that scope.

Taken out: quarantine folder, lsof, restore, loose-file archiving (loose files are never touched now).

Kept/added, each with a disposable test (scripts/test_archive_miniwork_scratch.py):
1. Every source file hashed; the tar is read back and every member hashed and matched
   (read-back mismatch, tar exit failure).
2. Straight before removal, in order: queue re-read (new live job naming the folder, unreadable
   queue); mount + tar still there with the identity pinned at creation (mount lost, tar deleted,
   tar replaced); source re-listed by path/size/mtime (file changed, mtime changed, file added,
   master added). Any change: folder kept, logged, manifest says source_removed false.
3. No symlinked folder anywhere from the archive root down (label and date symlinks), every
   destination folder and the tar's own descriptor on the share's st_dev, fs type read from the
   first token inside the brackets of the mount line (smbfs/nfs only).
4. '--' before names given to tar (folder named -flagdir archives and moves).
5. Kept however deep: any video, .wav/.flac/.aif/.aiff, any name containing 'master'
   (case-insensitive), any path or path component a live (open/claimed/blocked) job names or
   whose J-number is a live job.
6. A folder holding MOVED_TO_NAS.txt anywhere is never touched, whatever its age (aged receipt
   rerun test). The manifest is rewritten atomically with source_removed true only after removal.
Also: untouched-for-days applies to every nested entry; existing archive/sidecar never overwritten
(exclusive create); hard links and special files fail closed; --src/--root need --fixture-mode and
the archive-fixture-* marker; one run at a time (flock); removal only with --move.

Size: 243 lines (aim ~200). Tests: 31 run, 31 pass, all disposable (TEST_RESULTS.txt).
No install, no LaunchAgent change, no real archive, nothing on the NAS touched. GBP 0.

### Provenance (bounded, third pass)
The LaunchAgent runs ~/bin/archive_miniwork_scratch.py (modified 18 Dec 17:47 local, 4523 bytes).
Searched: OWB git history 17-20 Dec (all refs) for the script name or a scratch-archiver message:
none. Queue: only J7196 and J7208 mention it, neither from 18 Dec. Codex session records dated
18 Dec: 0 files name it. Claude project records modified 18 Dec-19 Dec 06:00: 0 name the installed
path. Gemini records: all 60 files naming it are from 27 Dec (this review). No raw session text
is quoted. Result: authorship of the 18 Dec rewrite remains UNPROVEN; the J7208 install
prerequisite is unmet and no install is authorised.

Next: a separate non-producer elected Chief reviews this exact head. No self-PASS, no merge.
