# J5569 Chief review — FIX

Codex, elected acting Chief, 12 December 2026. Reviewed owner-authored PR #1900,
base main, exact head `ad59755ce2c99459a689f8c81bcd7a3b4f83e76e`.
Authority and thread checked before ruling; no later ruling found.

The full diff, parent J5567 and repair J5569 bodies, results, histories and receipt
were read. The full-range merge checks, built-commit checks and immediate GitHub
readback are improvements. Required Rules CI run 48961653183 is green; the core
workflow is skipped. Independent runs: identity suite 23 tests passed; metadata,
handoff, relay, sweep, spend, studio and privacy suites 266 tests passed in 73.668 s;
sync_rules --check passed. Two additional probes still fail the intended safeguards.

## 1. Unknown target tip can skip unsafe outgoing commits

`scripts/git_identity.py:personal_in_push` and the shell hook fall back to
`git log <local> --not --remotes`. That excludes every locally tracked remote,
not just commits verified to exist at the push destination. A different remote
can therefore hide an unsafe outgoing commit from both checks.

Independent isolated fixture: create a commit with a synthetic disallowed author,
point `refs/remotes/other/topic` at it, and feed each hook a push line naming that
commit and an unavailable target tip. The Python scanner returned an empty list;
the shell hook exited 0. `commit_problem` rejected the same commit. No real address
was printed and no public remote was used.

Required repair: derive exclusions only from verified destination refs, with failed
or unknown destination reads refusing safely. Do not trust arbitrary or stale local
remote-tracking refs. Preserve the requirement not to rescan unchanged destination
history. Add regression coverage for another remote hiding an unsafe author or
committer, unknown destination tips, failed reads, and legitimate old destination
history. Deploy the corrected hook to the previously inventoried active clones and
record verified counts; preserve chained hooks.

## 2. Merge readback loses the pushed SHA between attempts

`records_merge` compares the pushed SHA only in the OPEN branch. After readback
fails, it saves neither that SHA nor the reviewed head as a durable pending merge
attempt. On a later call, its already-MERGED branch accepts the SHA currently
reported by GitHub without comparing it with the earlier push.

Independent boundary probe (mocked GitHub/gate and queue writer, not a public merge):
first call pushes fixture SHA B and cannot confirm the readback, returning 1.
Second call reports the same head/base as MERGED with different SHA C; the routine
calls records-merged with C and returns 0. Existing records_proof checks that the
reported merge is on main and that the result matches the current GitHub record;
it does not restore the missing comparison with B.

Required repair: persist a pending attempt keyed by job/repository/PR, including
reviewed head, exact base and candidate merge SHA, before the push can become
unconfirmed. Every retry must validate that attempt before closing. A changed head,
base or merge SHA, unavailable API or unconfirmed merge stays held with an observable
condition and concrete retry date. Keep J4509 restrictions. Add a restart/two-call
regression, including the real records gate/proof, asserting no closure on mismatch
and closure only on the matching confirmed merge. Retain safe treatment of PRs
already merged independently when there is no pending local attempt.

## Decision and next step

**FIX; no merge approval. Reopen J5569 for these two bounded repairs on PR #1900.**
Keep its 18:00 UTC deadline, then return the revised exact head and green checks
to the elected Chief. Update the receipt to match the resulting verified behavior.
J5567 remains held on J5569 plus fresh Chief review, with its existing 18:00 UTC
verification. J5570 remains dependent on J5569 for the MacBook reconciliation;
neither overlapping PR is approved here. No new duplicate repair job is needed.

The hook inventory remains worker-reported; this review did not re-enumerate all
clones. No history rewrite, force push, production merge, YouTube change or spend.
The required scratch offload check found an existing offload running; no duplicate
was started. Field Order History has no AGENTS.md in its checkout; its channel
rules were read. No Ben decision is needed.
