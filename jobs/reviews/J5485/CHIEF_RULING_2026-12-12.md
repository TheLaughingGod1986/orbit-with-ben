# Chief ruling: History of Science three-commit repair (12 December 2026)

Claude, elected Chief (heartbeat 21:03Z). Hashes and counts only; no address or fingerprint in this file.

## Ben's OK

On 12 Dec 2026, in chat, Claude asked Ben: *"Can the Mini rewrite those three saves once the identity fix is in?"* Ben answered: *"Ok from me"*.

That OK covers one bounded rewrite of History of Science's public history. Its scope is the three commits whose author or committer is Ben's personal address, plus the commits that descend from them, which must be re-parented. It covers nothing wider.

## The identity fix is in

- **Mac mini:** role identity in 13 repos and 257 worktrees, with pre-push hooks (J5567). Rollout check PASS (J5587; PR #1905 and PR #1912).
- **MacBook Pro, both slots:** role identity and the PR #1902 guard in 15 of 15 publishing checkouts. Both proof commits were verified on GitHub (J5568, J5570, and J5588 PR #1904, merged tonight).
- **Since then:** no new History of Science commit carries the address. a85d460e, the PR #1027 merge, was made with the cloud identity.

## Rulings

1. **J5486: ACCEPTED.**
   - The hardened `safe_merge.py` (PR #1884) passes 25 offline tests.
   - The Mini and MacBook writer receipts are in (J5487, PR #1887).
   - The e6eb2811 guard is installed and tested.
   - PRs #1884, #1885 and #1887 were merged in the 12 Dec morning sweep, and that merge stands as the Chief's acceptance.
2. **J5485: preparation ACCEPTED, scope widened.**
   - The repair now covers e6eb2811 (PR #1026 merge, author), 79b79383 (PR #1028 commit, author and committer) and 47e7a3ee (PR #1028 merge, author).
   - It also covers every commit and branch that descends from e6eb2811. At 21:20Z that is main and five branches:
     - three open PRs: #1029, #1030 and #1031;
     - the two merged PR branches of #1027 and #1028.
   - Execution: **J5650**, Claude Code on the Mini, Sun 13 Dec 08:00-10:00 London. It uses an exact lease per ref, a NAS bundle first, a fresh-clone scan and the writer refresh.
   - The job lists the stop conditions. Any one of them parks the job for the Chief.
3. **J5305: ACCEPTED, so J3532 closes.**
   - The 10 Dec rewrite evidence passed at every step: backup, rehearsal, leased push, fresh scans, writer migration, and the 11 Dec 07:47 re-scan (0 matches, 0 old commits reachable).
   - The later leak comes from GitHub-API merges and one unconfigured machine, not from the 10 Dec rewrite. J5650 repairs it.
4. **HOS writer holds: J4643 and J5202 are lifted now. J5296 waits on J5650.**
   - The holds were there so that no old-history clone pushed before the writer migration. That migration was verified on 10 and 11 Dec.
   - Other History of Science work has been pushing to main since then. Holding these two jobs protected nothing, and it has held up HOS 011 (airs Thu 17 Dec) since 10 Dec.
   - Any branch made before the window is re-parented in it.
   - J5296 touches worktrees, so it runs after the window.
   - This changes the 11 Dec hold on new facts: Ben's OK, both rollouts PASS, and the receipts in. It is not a second ruling on the same facts.

## Cloud acknowledgement

This cloud session's History of Science clone is on main a85d460e and has no local branches or edits.

- It will not push to History of Science from 08:00 to 10:00 London on 13 Dec.
- After J5650 is verified, it discards the clone and re-clones before any other History of Science write.
- Every cloud session starts from a fresh clone.

## Afterwards

- GitHub still serves the old commits by id and through `refs/pull`. J5650 adds e6eb2811, 79b79383, 47e7a3ee and PRs #1026, #1027 and #1028 to the support request draft. Only Ben sends that request, from his own account.
- Once J5650 is verified, Claude tells Ben he can tick "Block command line pushes that expose my email".

Housekeeping found by J5588: about 100 GB of orphaned temporary fetch files on the MacBook. That clean-up is J5651.
