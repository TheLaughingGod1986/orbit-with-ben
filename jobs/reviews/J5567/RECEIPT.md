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
   (`scripts/git_identity_pre_push.sh`) with the same rules. A remote tip this clone lacks still falls back to
   "not on any remote", so old-remote history stays outside the outgoing range. No history rewrite.
3. **GitHub readback.** `records_merge` now calls `merge_readback` after the local push: same reviewed head, base
   `main`, state `MERGED`, and GitHub's merge commit equal to the pushed one, read up to 6 times 5 s apart. API
   unavailable, moved head or base, or no confirmed merge leaves the job parked and prints the retry command
   (`chief_relay.py records-merge --agent <a> --job <id>`, which re-reads and closes only on a confirmed merge).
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
