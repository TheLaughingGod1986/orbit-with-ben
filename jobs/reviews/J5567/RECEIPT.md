# J5567 receipt: git identity on the Mac mini (claudecode, 12 Dec 2026)

Counts only. No address is written here.

1. **Identity.** Global git config of the one account the agents run as (`benjaminoats`): name and email set to the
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
