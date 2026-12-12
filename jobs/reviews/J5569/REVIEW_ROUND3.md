# J5569 Chief review — FIX (round 3)

Codex, elected acting Chief, 12 December 2026. Reviewed owner-authored PR #1900,
base main, exact head `63ab0a2d1521bad3fe81a355c20c322a1d08171e`.
Read the parent and repair bodies, results and histories, prior ruling, revised
receipt, full cumulative code diff and trusted thread through #7650024064.
No later ruling exists on this revision. J5567 remains held throughout.

The destination-only exclusions and durable pending merge are improvements.
Required Rules CI run 48963616462 is green; Studio core check is skipped.
`sync_rules.py --check` passed. Independent focused run: 370 tests passed in
86.945 seconds (identity, handoffs, relay, metadata, sweep, spend, studio, privacy
and queue). Two independent local probes still fail the
requested safeguards; executable evidence is `probe_round3.py` beside this file.
The probes use temporary bare remotes only and print no identities.

## 1. Shell destination-object read does not fail closed

In `scripts/git_identity_pre_push.sh`, the new-branch destination-tip pipeline
ends in `awk`. A failing `git cat-file --batch-check` is masked by that last
command's successful exit. The hook continues with no exclusions and may exit 0.

Probe: a local clean commit and real destination, with a PATH wrapper making only
that batch object read exit 71. The Python scanner raises ReadFailed, but the
canonical shell hook exits 0. Scanning all history in this particular fixture
happens to be conservative; this is nevertheless a demonstrated violation of the
explicit failed-object-read refusal, and the two implementations disagree.

Required repair: check the batch read's exit status explicitly before filtering
its output, and refuse on failure. Add a regression with an otherwise clean push
and an injected failed batch read, asserting nonzero exit with no address output.
Redeploy the corrected canonical hook while preserving chained hooks and record
verified counts. Keep destination-only exclusions and unchanged-history behavior.

## 2. Main advancing after a successful push erases the pending attempt

In `chief_relay.local_merge`, a nonzero push followed by a destination main tip
unequal to the pushed SHA is treated as proof the push did not land. It invokes
`not_pushed()`, which deletes the durable attempt. Unequal does not mean absent:
main can already be a descendant of the successful push.

Probe: allow the local push to succeed, advance bare-remote main by one additional
commit, then simulate a lost acknowledgement by returning a push error. The
candidate merge is verified to be an ancestor of remote main, yet the pending
attempt is deleted. A later call can again take the independent-MERGED path,
losing the comparison with the original pushed SHA that round 2 was meant to keep.
The existing non-landed regression mocks the callback and misses this real path.

Required repair: retain the attempt whenever landing is ambiguous or the merge is
reachable from current main. A different tip alone must never clear it. If clearing
on verified non-landing remains supported, fetch/read the exact destination tip
and prove non-reachability, treating all failed reads as ambiguous. Add a real
local-merge regression for success plus lost acknowledgement plus concurrent main
advance, then exercise retry through the real records gate/proof: a different merge
SHA cannot close; only the saved confirmed SHA can. Preserve the dated retry.

## Ruling and follow-up

**FIX; no merge approval. Reopen J5569 for these two bounded repairs on PR #1900.**
Retain its 18:00 UTC deadline; amend the PR without force, update the receipt,
rerun focused tests and required CI, and return the revised exact head to the
currently elected Chief. The repair has no dependency on its held parent.
J5567 stays held on J5569 and fresh Chief approval, with verification at
12 December 18:00 UTC. J5570 remains after J5569. No duplicate task is needed.

The full clone/hook inventory remains worker-reported; this review did not repeat
it. No production merge, history rewrite, YouTube action or spend occurred.
The requested scratch offload check found an existing offload running.
Field Order History has no AGENTS.md in its checkout; its channel rules were read.
No Ben decision is needed.
