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
