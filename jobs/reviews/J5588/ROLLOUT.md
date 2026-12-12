# J5588 MacBook Pro identity guard rollout check

- **Date:** 2026-12-12 (UTC)
- **Host:** MacBook Pro (both worker slots)
- **Worker / reviewer:** `macbook-2` (Gemini review lane; independent of the Codex assembly runs that produced J5568 and J5570)
- **Baseline merged PR:** `orbit-with-ben` PR #1902 (`f10a27689840114b57e8157f848f030b1eee7002`)
- **Verdict:** PASS (all 15 discovered publishing studio checkouts/worktrees on the MacBook Pro are now configured with the canonical studio role identity, executable chaining pre-push wrapper, and the merged PR #1902 guard hash; both slots produced GitHub-verified `jobs.py` proof commits).

## Summary counts

| Check | Before rollout | After rollout |
|---|---:|---:|
| Publishing studio checkouts & worktrees discovered | 15 (11 clones, 4 worktrees) | 15 (11 clones, 4 worktrees) |
| Non-publishing local quarantine copies (remote `FETCH_DISABLED`, intentionally untouched) | 3 | 3 |
| Global `user.name` = `Ben` & `user.email` = canonical role (`core.hooksPath` unset) | 1 / 1 | 1 / 1 |
| Effective `user.email` = canonical role identity | 15 / 15 | 15 / 15 |
| Repo-local `user.email` = canonical role identity | 14 / 15 | 15 / 15 |
| `GIT_AUTHOR_IDENT` & `GIT_COMMITTER_IDENT` = canonical role identity | 15 / 15 | 15 / 15 |
| `scripts/git_identity.py check` PASS (`ok: role identity`, exit 0) | 15 / 15 | 15 / 15 |
| Executable `pre-push` wrapper hook present and chaining-capable | 14 / 15 | 15 / 15 |
| Prior executable `pre-push` hook preserved & chained (`pre-push.before-studio-role`) | 2 / 2 | 2 / 2 |
| Installed hook guard (`hooks/studio_git_identity.py`) matches merged PR #1902 SHA-256 | 0 / 15 | 15 / 15 |
| Retained worker `orbit-with-ben` clones carrying all 4 merged PR #1902 scripts | 1 / 2 | 2 / 2 |
| GitHub API readback proof commits (author & committer = canonical role) | 0 / 2 | 2 / 2 |

## Gaps found and fixed during rollout

1. **Stale hook guard across 14 previously-configured checkouts:** Before this run, all 14 checkouts touched during J5568 still carried the pre-reconciliation hook guard hash (`1dae83050cb8caa3...`) instead of the merged PR #1902 fail-closed, destination-verified `scripts/git_identity.py` (`4fd1495899ee4e0b...`). Re-running `scripts/install_git_identity.py` from merged `main` updated all 14 hooks in place while preserving both chained `pre-push.before-studio-role` hooks in the Slot 1 and Slot 2 `history-of-science` `.git/J5312-hooks/` directories.
2. **One missed studio checkout:** `~/orbit-with-ben` (clean on `main`) had been missed by J5568; it had no repo-local `user.email` and no `pre-push` hook. Running `scripts/install_git_identity.py` configured repo-local identity and installed the merged executable `pre-push` hook without changing its branch or tracked files.
3. **Slot 1 `orbit-with-ben` clone stuck 1,465 commits behind `origin/main`:** Slot 1 (`worker/orbit-with-ben`, which `launchd` also runs `macbook_worker.py` from) was stuck at `b36f3f8623` (11 Dec) because its shallow boundary caused plain `git fetch` to pull 286,442 objects and exceed `macbook_worker.py`'s 180 s timeout every 3 minutes. Verified `b36f3f8623` was a strict ancestor of `origin/main` with a clean working tree, fetched cleanly with `--shallow-since=2026-12-10`, fast-forwarded `main` to `origin/main` (`c48e97c0dc`, carrying all four merged PR #1902 scripts), and confirmed subsequent plain `git fetch -q origin +refs/heads/main:refs/remotes/origin/main` completes in ~1.5 s. Also fast-forwarded clean Slot 1 `history-of-science` (`170afffd` -> `47e7a3ee`) and `ww2-channel` (`2d2bb66` -> `b763a59`) to match Slot 2 and `origin/main`.
4. **Operational note for Chief (no files deleted here):** The repeated timed-out fetches in Slot 1 `worker/orbit-with-ben` between 11 Dec and 12 Dec left 510 orphaned `tmp_pack_*` files (~100 GB) in `worker/orbit-with-ben/.git/objects/pack/`. Bringing Slot 1 up to date stops new temp packs from being created; cleanup of those orphaned `tmp_pack_*` files is left for a separate Chief-approved housekeeping job.

## Canonical script SHA-256 hashes (PR #1902 merged `main`)

Verified identical in both Slot 1 (`worker/orbit-with-ben/scripts/`) and Slot 2 (`worker/slot2/orbit-with-ben/scripts/`):

- `scripts/git_identity.py`: `4fd1495899ee4e0b4baf0ed8762d21d348611ec28764fcaee98ebedabca32ef3`
- `scripts/git_identity_pre_push.sh`: `c5a04359f70a23094977aa1a9bf2d23d23c259bf0b2e91eb4bd4658f19044b9c`
- `scripts/install_git_identity.py`: `7f5fed94e47bf5c31dc196b62230704b5a3d2397e57eeb5a688314226284c73b`
- `scripts/safe_pr_merge.py`: `e6317c16e528a7c9812a171b426e3ea0acb8dc8ef1cdca54d9abf4a4ad8ee697`

## Checkout & worktree inventory (post-rollout)

No branches or tracked files were modified in Ben's folders or any worktree. Every checkout's `hooks/studio_git_identity.py` hash matches `4fd1495899ee4e0b...` (the merged canonical `scripts/git_identity.py`).

| Group | Checkout / worktree | Type | Branch | Role `user.email` (eff / local) | `git_identity.py check` | `pre-push` exec & chaining | Prior hook chained | Hook guard SHA-256 (16 hex) | Repo `scripts/git_identity.py` (16 hex) |
|---|---|---|---|---|---|---|---|---|---|
| Slot 1 | `worker/orbit-with-ben` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | `4fd1495899ee4e0b` |
| Slot 1 | `worker/history-of-science` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper, `J5312-hooks`) | yes (exec) | `4fd1495899ee4e0b` | n/a (channel repo) |
| Slot 1 | `worker/ww2-channel` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (channel repo) |
| Slot 1 | `worker/studio` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (rehearsal repo) |
| Slot 2 | `worker/slot2/orbit-with-ben` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | `4fd1495899ee4e0b` |
| Slot 2 | `worker/slot2/history-of-science` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper, `J5312-hooks`) | yes (exec) | `4fd1495899ee4e0b` | n/a (channel repo) |
| Slot 2 | `worker/slot2/ww2-channel` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (channel repo) |
| Slot 2 | `worker/slot2/studio` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (rehearsal repo) |
| Ben | `~/orbit-with-ben` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (older main) |
| Ben | `~/YouTube/orbit-with-ben` | clone | `main` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (older dirty tree) |
| Ben | `~/YouTube/History Of Science` | clone | `macbook/J2170` | yes / yes | PASS (`ok: role identity`) | yes (wrapper) | no | `4fd1495899ee4e0b` | n/a (channel repo) |
| Worktree | `scratch/J0979-wt` | worktree | `macbook/J0979` | yes / yes | PASS (`ok: role identity`) | yes (shared Slot 1 hooks) | no | `4fd1495899ee4e0b` | n/a (older branch) |
| Worktree | `scratch/chief/board-wt/owb` | worktree | detached | yes / yes | PASS (`ok: role identity`) | yes (shared Slot 1 hooks) | no | `4fd1495899ee4e0b` | n/a (older head) |
| Worktree | `scratch/chief/board-wt/hos` | worktree | detached | yes / yes | PASS (`ok: role identity`) | yes (shared Ben HOS hooks) | no | `4fd1495899ee4e0b` | n/a (channel repo) |
| Worktree | `worker/ww2-J3623` | worktree | detached | yes / yes | PASS (`ok: role identity`) | yes (shared Slot 1 WW2 hooks) | no | `4fd1495899ee4e0b` | n/a (channel repo) |

*Note on `studio` clones (`worker/studio`, `worker/slot2/studio`):* both track the J3012 split-rehearsal repository (`rehearsal/j3012-20261127` at `eda8187`; remote has no `refs/heads/main`). Both received the updated local role identity config and merged hook guard without altering branches or files.

## Explicit `git_identity.py check` on the three main checkouts

Executed directly with `python3 scripts/git_identity.py check <path>` in both worker slots:

- Slot 1 `orbit-with-ben`: `ok: role identity` (exit 0)
- Slot 1 `history-of-science`: `ok: role identity` (exit 0)
- Slot 1 `ww2-channel`: `ok: role identity` (exit 0)
- Slot 2 `orbit-with-ben`: `ok: role identity` (exit 0)
- Slot 2 `history-of-science`: `ok: role identity` (exit 0)
- Slot 2 `ww2-channel`: `ok: role identity` (exit 0)

## Proof commits per slot (GitHub API readback)

Both proof commits were created after updating the clones and installing the merged `4fd1495899ee4e0b` pre-push guard, using harmless `jobs.py progress J5588 --agent macbook-2 ... --git` transactions executed from each slot's own `orbit-with-ben` checkout, then read back via `gh api repos/TheLaughingGod1986/orbit-with-ben/commits/<sha>`:

| Slot | Commit SHA | Command | GitHub API author = role | GitHub API committer = role |
|---|---|---|---|---|
| Slot 1 (`worker/orbit-with-ben`) | `b0857fb10137d3cc4e5a809d1d9201094b9cca38` | `jobs.py progress J5588` | yes (`Ben`, role email match) | yes (`Ben`, role email match) |
| Slot 2 (`worker/slot2/orbit-with-ben`) | `934adc287ac367692fbfa5fe95c0cbd90a76b6b1` | `jobs.py progress J5588` | yes (`Ben`, role email match) | yes (`Ben`, role email match) |

## Scope & safety confirmation

- No email addresses or private-network details printed or recorded.
- No PR merged, approved, or closed; no force push; no history rewrite; no credit spend; no YouTube or NAS changes; no files deleted.
- Worker checkouts left clean on `main`.
