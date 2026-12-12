# J5567 receipt: git identity on the Mac mini (claudecode, 12 Dec 2026)

Counts only. No address is written here.

1. **Identity.** Global git config of the one account the agents run as: name and email set to the
   role identity (copied from HOS `dc816f5c`). Repo-local config set in **13 studio repos**, covering **257 checkouts and
   worktrees** (OWB, HOS, WW2, the scratch and `_desk` clones). Effective identity checked in each: 0 left on another
   address. No `GIT_AUTHOR_*`/`GIT_COMMITTER_*` overrides in the shell profile or LaunchAgents.
2. **Guard.** New `scripts/git_identity.py`. Called before the commit and again on the built commit before the push in
   `studio.git_transaction` (so `jobs.with_git`, `studio.with_git` and `notes_push.py`), `studio.settle_spend_rows`,
   `ai_spend.py --git`, `channel_pr_sweep.py`, and the relay's heartbeat commit. It refuses unless both author and
   committer are `acct-<12 hex>@example.invalid` or `noreply@anthropic.com`. It covers every checkout whose origin is
   on GitHub (local test repos are left alone unless `STUDIO_IDENTITY_GUARD=1`). Test: `scripts/test_git_identity.py`
   (10 tests).
   **Pre-push hook** installed in all 13 studio repos (shared OWB, HOS, WW2 included; OWB through its Cursor hook
   dispatcher; existing hooks kept and chained, HOS's J3532/J5486/LFS hook unchanged). It refuses pushed commits with a
   personal-domain author or committer. Checked: refuses an old OWB main commit, passes the new role-identity one.
   One scratch clone (`j5491-records`) has `core.hooksPath=/dev/null` and so runs no hooks; left as is.
3. **Merges.** Scripts calling GitHub's merge API across the three repos and the relay: **1**
   (`chief_relay.records_merge`, `gh pr merge`). It now uses `chief_relay.local_merge`: fetch `refs/pull/N/head`, check
   it equals the reviewed head, `merge --no-ff` in a temporary worktree under the role identity, identity check, plain
   push of main (no force, no lease). Tested against a local bare remote. `channel_pr_sweep.py` already merged locally;
   it now refuses a non-role identity before merging and before pushing.
   Scripts changed: **5** (`studio.py`, `ai_spend.py`, `channel_pr_sweep.py`, `chief_relay.py`, new `git_identity.py`)
   plus the test.
4. **Proof.** `jobs.py progress J5567 ... --git` commit `9c9109ef861f05d29da0d269af9f1c1f880d096a` on OWB main, read
   back from the GitHub commits API: author and committer both match the role identity form.
5. No history rewrite. Old commits are untouched (J5485, J2537).

## J5569 revision (claudecode, 12 Dec 2026): Acting-Chief FIX ruling on reviewed head 26fd2d75

What changed, then which statements are **verified** (re-run in this revision, result recorded) and which are
**claims** (from the J5567 run, not repeated here). Counts and repo names only; no address, path or account name.

### Changes

1. **Whole new range, exact base.** New `git_identity.range_problems(repo, base, tip)`: every commit reachable from the
   candidate and not from the exact main base (topic-side commits included; no `--first-parent`), author and
   committer. `chief_relay.local_merge` checks it against the main it fetched; `channel_pr_sweep` records the exact
   `origin/main` it merges onto and checks against that, then pushes that exact head. Unreadable base, tip or range
   refuses.
2. **Fail closed.** `personal_in_push` raises on a malformed pre-push line, a missing outgoing object, or a failed
   range or fallback read; the Python `pre-push` entry exits 1. The canonical shell hook is now in the repo
   (`scripts/git_identity_pre_push.sh`) with the same rules. ~~A remote tip this clone lacks still falls back to
   "not on any remote"~~ (that fallback was unsafe; replaced in round 2 below). No history rewrite.
3. **GitHub readback.** `records_merge` now calls `merge_readback` after the local push: same reviewed head, base
   `main`, state `MERGED`, and GitHub's merge commit equal to the pushed one, read up to 6 times 5 s apart. API
   unavailable, moved head or base, or no confirmed merge leaves the job parked and prints the retry command
   (`chief_relay.py records-merge --agent <a> --job <id>`, which re-reads and closes only on a confirmed merge).
   (Round 2 below makes the pushed merge durable across retries.)
   J4509 closed schema and the Chief delegation gate are unchanged.
4. **Built commits.** `ai_spend.py --git` checks the commits `HEAD:main` would send (origin/main..HEAD) before every
   push attempt, including after its `pull --rebase` retry. `studio.settle_spend_rows` checks the built commit
   against its base and undoes it (rows kept in the file) if refused. The relay heartbeat checks its built
   parentless commit before the push.
5. **Rules.** `python3 scripts/sync_rules.py` run; `.cursor/rules/orbit-studio.mdc` gains the source Never rule
   (personal-identity commits/merges) word for word. `sync_rules.py --check`: rules OK.
6. Earlier receipt: the account name removed from item 1.

### Verified in this revision

- Tests (all run in this worktree): `test_git_identity` 23 OK (13 new: topic-side personal commit refused by the
  range and by `local_merge` and the sweep with remote main unchanged; clean sweep pushes; unreadable commit;
  missing object, short line and corrupt object refused by the Python scanner, the Python hook entry and the shell
  hook with exit 1 and no `@` in the message; old remote tip outside the range passes; heartbeat, settle and
  ai_spend refuse a disallowed built commit with nothing sent; readback confirmed / unreadable / moved head /
  base not main / not merged / merge SHA mismatch; `records_merge` never calls `records-merged` without readback).
  `test_relay_handoffs` 47 OK (its merge test updated from `gh pr merge` to local merge + readback; it failed on
  the reviewed head), `test_chief_relay` 130 OK, `test_metadata_git` 19 OK, `test_channel_pr_sweep` 5 OK,
  `test_ai_spend` 22 OK, `test_ai_spend_writer` 5 OK, `test_studio` 25 OK, `test_email_ratchet` 8 OK,
  `test_no_private_network` 5 OK. `sync_rules.py --check` OK.
- **Hook inventory** (fresh walk of the studio roots on the Mini, counting git clones; worktrees share their
  clone's hooks): 25 clones with a GitHub origin. 20 are studio repos (orbit-with-ben 13, history-of-science 4,
  studio 2, ww2-channel 1); 5 are other projects (oppti, beepbeep-titles), left alone. Before: 11 studio clones
  had the J5567 hook, 1 (the shared OWB checkout) reaches it through its Cursor dispatcher, **7 had no pre-push
  hook**, and 1 (`j5491-records`) had `core.hooksPath=/dev/null`. After: the fail-closed hook installed in all 20
  (old hooks backed up outside the repo; non-J5567 hooks kept and chained). `j5491-records` is **protected**: its
  hooksPath now points at a hooks dir holding only this pre-push, so its other hooks stay off as before.
  Checked on the shared OWB, HOS and WW2 checkouts and `j5491-records`: a missing outgoing object exits 1; a
  same-tip push exits 0 (HOS's chained J3532/J5486/LFS hook still runs and passes with its usual arguments).
- From the Acting-Chief review (not repeated here): the shared three checkout role configs and API proof
  `9c9109ef`.

### Claims not independently repeated

- The J5567 count of 13 repos / 257 checkouts and worktrees with repo-local role config, and "0 left on another
  address". This revision counted clones and hooks (above), not per-worktree config.
- No `GIT_AUTHOR_*`/`GIT_COMMITTER_*` overrides in the shell profile or LaunchAgents.

## J5569 round 2 (claudecode, 12 Dec 2026): Chief FIX on ad59755c (review `152b73f28d`)

### Changes

1. **Destination-verified exclusions.** The Python scanner (`personal_in_push(repo, lines, dest)`, hook entry
   `git_identity.py pre-push <name> <url>`) and the shell hook skip only history verified at the push destination:
   for an update, the destination tip git itself reports (must be in this clone, else refused: "fetch first"); for a
   new branch, the branch and tag tips `git ls-remote <url>` reports at push time that this clone has. Local
   remote-tracking refs are never trusted, so another remote or a stale tracking ref cannot hide a commit. No
   destination argument, a failed `ls-remote`, an unknown destination tip, or a failed range read refuses (exit 1,
   "fail closed", no address printed). Unchanged destination history (including old remote history already at the
   destination) is still outside the range. Hook time on the shared OWB and HOS checkouts for a new-branch line:
   about 0.4 s.
2. **Durable merge attempt.** `records_merge` saves a pending attempt keyed by job/repository/PR (reviewed head,
   exact main base, merge commit) through `local_merge(before_push=...)` before the push; the push does not happen
   if the save fails. Every later run validates GitHub against that attempt (same head, base `main`, `MERGED`, same
   merge SHA) and never merges again. API unavailable, moved head or base, not yet merged, or a different merge SHA
   keeps it held: the attempt records the condition and `retry_at` (15 min), the dispatcher does not wake the
   delegate before then, and the retry command is printed. `records_proof` (inside `jobs.py records-merged`) also
   refuses a merge SHA or head that differs from a pending attempt. The round-2 implementation dropped attempts when destination main differed; round 4 below supersedes this unsafe behavior. A PR already merged
   with no local attempt is still closed through the existing proof. The attempt is cleared only after the job
   closes. J4509 closed schema and Chief delegation are unchanged.

### Verified in this round

- `test_git_identity` 27 OK (4 new: another remote and a stale destination tracking ref cannot hide an unsafe author
  or committer, for a new branch and an unknown tip; unknown tip, no destination and unreadable destination refs
  refuse in all three scanners; legitimate destination history is not rescanned for an update or a new branch,
  while an empty destination does scan it; an installed hook blocks a real `git push` of a new branch whose unsafe
  commit sits under another remote's ref, and lets a clean one through). One earlier assertion (unknown tip passes)
  is now the opposite, as the review required.
- `test_relay_handoffs` 50 OK (3 new: run 1 pushes B, readback unconfirmed, attempt saved with head/base/B, condition
  and retry time, dispatch held; restart run 2 sees MERGED at C and does not close or merge again, and a direct
  `records-merged` naming C is refused by the real proof; moved head, base not main and API unavailable stay held;
  run 3 at B closes through the real gate and proof and clears the attempt. Independent merge with no attempt
  still closes. A verified non-landed push drops the attempt).
- `test_chief_relay` 130, `test_metadata_git` 19, `test_channel_pr_sweep` 5, `test_ai_spend` 22,
  `test_ai_spend_writer` 5, `test_studio` 25, `test_email_ratchet` 8, `test_no_private_network` 5, `test_jobs` 74:
  all OK. `sync_rules.py --check`: rules OK.
- **Hook redeploy.** The 20 studio clones from the round-1 inventory: 21 hook files held the round-1 canonical body
  (`j5491-records` has two: its own hooks dir and the `/dev/null` replacement dir) and all 21 now hold the round-2
  body, re-read by sha256 afterwards (21 current). HOS's chained `pre-push.before-j5567` is untouched; the shared OWB
  checkout reaches the hook through its Cursor dispatcher, which passes git's arguments through. Backups kept outside
  the repo. The hook was run against the real destinations of the shared OWB and HOS checkouts with a new-branch
  line (exit 0) without pushing anything.
- The push of this revision itself went through the new hook (shared OWB hooks).


## J5569 round 4 (Codex, 12 Dec 2026): repairs after review bb3649eccd

### Changes

- The shell hook captures the destination batch object read separately and checks its exit before filtering
  commit tips. A failed batch read refuses even an otherwise clean push; destination-only exclusions remain.
- A failed push acknowledgement always retains the durable merge attempt. A different main tip is no longer
  treated as evidence of non-landing. This deliberately also retains genuinely rejected attempts: the existing
  condition and dated retry stay visible, and closure still requires GitHub to confirm the saved merge SHA.
  No automatic attempt reset or second merge is authorized by a push error.
- The board link-code concurrency test freezes its test clock so requests cannot cross a rate-limit window
  during the assertion. Production board code is unchanged. The preceding required CI failure was the assertion
  in test_overlapping_wrong_guesses_are_capped (run 48964267034), not rules synchronization.

### Verified in this session

- Focused identity, relay handoffs, Chief relay, metadata transactions, sweep, spend, spend writer, studio,
  email privacy, private-network and queue suites: **371 tests OK in 92.267 seconds**.
- Board authentication suite after freezing its test clock: **20 tests OK in 0.853 seconds**.
- New regressions: failed destination batch reads refuse in both Python and shell without printing an address;
  a real local bare-remote merge succeeds, remote main advances, and the client loses its acknowledgement.
  The saved attempt survives. On retry through the real records gate/proof, a different SHA cannot close the
  job, while the saved confirmed SHA can. All remotes in these regressions are temporary local fixtures.
- Hook deployment reused the previous inventory (no fresh full clone inventory claimed): **21 canonical files
  replaced and hash-verified**, **21 injected batch-read failures refused**, with no addresses in diagnostics.
  **One chained hook preserved**; the other hook dispatcher was left untouched. Backups are kept outside git.
  The formerly disabled checkout's replacement hooks directory is included. This is not an independent repeat
  of the older 13-repo/257-worktree identity claim.
- sync_rules.py and sync_rules.py --check: **rules OK**; the source Never rule remains unchanged.
- No production merge, history rewrite, force push, YouTube action or spend. The required scratch offload probe
  reported an existing offload already running; no duplicate was started.

Required GitHub CI and the final exact PR head are recorded in the job/thread handoff after publication.
This receipt records worker verification, not fresh independent Chief approval. J5567 remains held.
