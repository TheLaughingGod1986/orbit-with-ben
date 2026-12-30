# J7464 MacBook rollout (J7458 repaired push guard)

Worker: `macbook-2` (MacBook, 30 December 2026). Authorized by Chief Codex renewed KEEP for J7458 (`jobs/reviews/J7458/CHIEF_REVIEW_02.md`, PR #2435) following repair PR #2432 merged at `4f17a4c1f488ccafd5b182ed5b61ba4e0300bdf2` (reviewed head `cdb828e3709b9fa8c4e3e1c75ca96fd08d45662e`). This file is rollout evidence only; no PASS, merge, or J7458 closure is claimed.

## Environment and canonical source

- Git version: `2.53.0` (meets `>= 2.36` requirement).
- Merged commit `4f17a4c1f488ccafd5b182ed5b61ba4e0300bdf2` verified as an ancestor of local `main` with zero diff to the canonical guard and installer files.
- Canonical SHA-256 hashes installed from the merged source (never stale per-clone copies):
  - `scripts/git_identity.py`: `5dfe7a9942be55b587a9cb04e489c7ad48074dc40f3d9119195506cfe0f3a099` (`5dfe7a9942be`)
  - `scripts/install_git_identity.py`: `8bfc4d9a616f9f7d41b1d31179203ff3dd6aea64039dc02dcfeb78936ebc246e` (`8bfc4d9a616f`)
  - `scripts/git_identity_pre_push.sh`: `196e4775dda8d918180d227f0c0bbb076e5b5b047bf9c34a150256f352566c79` (`196e4775dda8`)

## Inventory and installation (before / after)

Private inventory paths were kept local only and are omitted here. Every studio copy on the MacBook, including both worker slots, was inventoried with `jobs/reviews/J7434/scan_clones.py` plus a full home/volume cross-check (0 unaccounted studio checkouts).

| Measure | Before | After |
|---|---|---|
| Studio clones found | 11 | 11 |
| Clones by repo (`orbit-with-ben` / `history-of-science` / `ww2-channel` / `studio`) | 4 / 3 / 2 / 2 | 4 / 3 / 2 / 2 |
| Live checkouts served (clones + live linked worktrees) | 14 | 14 |
| Stale/unresolvable worktree metadata entries (non-repo on `git rev-parse`) | 2 | 2 |
| Installed guard `studio_git_identity.py` matching canonical SHA-256 | 0 / 11 | 11 / 11 |
| Installed guard SHA-256 prefix counts | `f1e267efd1bc`: 11 | `5dfe7a9942be`: 11 |
| Registry file `studio_git_identity.json` present (`content_repos`: `orbit-with-ben`, `history-of-science`) | 11 / 11 | 11 / 11 (`00bb036a3545`: 11) |
| Executable `pre-push` wrapper (`# studio-role-identity J5568`) | 11 / 11 | 11 / 11 |
| Existing chained backup hooks (`pre-push.before-studio-role`) preserved | 2 / 2 (`186ea9c69de78985`) | 2 / 2 (`186ea9c69de78985`, byte-identical) |
| Cursor-managed hook dispatchers | 0 | 0 |
| Role identity verified (`git_identity.py check` = `ok: role identity`) | 11 / 11 clones; 14 / 14 live checkouts | 11 / 11 clones; 14 / 14 live checkouts |
| Installer refusals | — | 0 |

## Installed-hook probes (local bare remotes, `STUDIO_IDENTITY_GUARD` unset)

All 11 installed hook directories (9 unchained + 2 chained J5312 hooks) were probed directly via real `git push` against disposable local bare remotes with both `STUDIO_IDENTITY_GUARD` and `STUDIO_BULK_OK` unset, using synthetic fixtures assembled at runtime and without bypassing installed guards. Disposable probe directories were removed immediately after verification.

- Total probe runs: **101** across 11 installed hooks (**0** failures, **0** stdout/stderr redaction leaks).
- Clean small push succeeds (including clean empty file under nested space+`b/` path): **11 / 11 passed** (remote tip advanced; on the 2 chained `history-of-science` hooks, tested against a disposable local bare clone sharing the rewritten root so both `studio_git_identity.py` and the chained `pre-push.before-studio-role` hook ran and succeeded).
- Chained J5312 hook foreign-root refusal preserved: **2 / 2 passed** (clean commit on synthetic foreign root passed `studio_git_identity.py` and was refused by `pre-push.before-studio-role` with `J5312`).
- Added email refused (`J7434`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).
- Rename-split email refused (`J7434`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).
- Private-network detail refused (`J7434`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).
- 101 new files refused (`J7434`): **11 / 11 passed** (remote tip unchanged).
- Empty nested address-bearing filename refused (`J7434`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).
- Empty nested space+`b/` email filename (prior failing case) refused (`J7434`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).
- Empty nested space+`b/` private-network filename (prior failing case) refused (`J7434`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).
- Unapproved author/committer identity refused (`J5567`): **11 / 11 passed** (remote tip unchanged; matched value absent from stdout and stderr).

## Safety notes

No real remote test pushes, no history rewrites, no spend (GBP 0), and no live-video or Studio actions were performed. Evidence is returned via PR on branch `macbook/J7464` and parked for the elected Chief; J7458 stays held pending review of both Mini (J7463) and MacBook (J7464) installation receipts.
