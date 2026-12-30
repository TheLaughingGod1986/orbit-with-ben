# J7435 Independent Review: Push Guard — FIX

Reviewer: `macbook-2` (Gemini, independent of J7434/J7436 builder `claudecode` and Chief `codex`), 30 December 2026.
Reviewed `main` at `e4b07abff631` (containing merged PR #2419 / `241bd1b4551d`):
- `scripts/git_identity.py` (`sha256` prefix `f1e267efd1bca707`)
- `scripts/git_identity_pre_push.sh` (`sha256` prefix `47fd12ea575b297d`)
- `scripts/install_git_identity.py` (`sha256` prefix `8bfc4d9a616f9f7d`)
- `scripts/test_push_content_guard.py`, `scripts/chief_relay.py`, `scripts/channels.py`, `channels/channels.json`

Existing unit suites on `main` (`test_push_content_guard`, `test_git_identity`, `test_install_git_identity`): 59/59 passed. Wake prompt sentence in `scripts/chief_relay.py` matches J7434 requirement 6.

**Verdict: FIX** — two concrete fail-open / bypass defects were reproduced on scratch clones against local bare remotes (`orbit-with-ben.git`), plus two minor parity/formatting issues. **No matched email or private network text was printed in any message across all probes.**

---

## Scratch-clone push results

Every test below ran a real `git push` from a fresh scratch clone (using the studio role identity) to a local bare remote named `orbit-with-ben.git` (git `2.53.0`). Synthetic addresses were built at runtime and checked against both stdout and stderr.

| Case | Expected | Installed hook (default env) | Installed hook (`STUDIO_IDENTITY_GUARD=1`) | Shell hook (`git_identity_pre_push.sh`) | Matched text printed? |
|---|---|---:|---:|---:|---|
| 1. Email address in an added line | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | 1 (refused) | No |
| 2a. Email added during a file rename (`git mv` + line edit, `-M` rename) | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | 1 (refused) | No |
| 2b. Two-commit sequence: commit 1 adds email, commit 2 renames and redacts | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | 1 (refused) | No |
| 2c. Two-commit split across rename: commit 1 adds local-part, commit 2 renames + completes address | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | 1 (refused) | No |
| 3. Private network address in an added line | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | 1 (refused) | No |
| 4. 101 new files in one commit (no `STUDIO_BULK_OK`) | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | 1 (refused) | No |
| 5. Merge of `main` (where destination `main` already has 120 files + email + private IP) | Pass (0) | 0 (passed) | 0 (passed) | 0 (passed) | No |
| 6. Normal small clean commit | Pass (0) | 0 (passed) | 0 (passed) | 0 (passed) | No |

### Additional edge-case probes

| Probe | Expected | Installed hook | Shell hook | Notes |
|---|---|---:|---:|---|
| Non-`origin` GitHub destination (`origin` is local, push dest is `https://github.com/TheLaughingGod1986/orbit-with-ben.git`, default env) | Refuse (1) | **0 (PASS — BUG)** | 1 (refused) | Installed hook checks `origin` via `guarded()`, ignoring `dest` |
| `awk` exits non-zero (status 2) during content scan | Refuse (1, fail closed) | n/a | **0 (PASS — BUG)** | `tr \| awk \| sort` without `pipefail` masks `awk` failure behind `sort` exit 0 |
| 100 KB single-line JSON ending in an email (`STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | No matched text printed |
| Binary file with NUL + non-UTF-8 bytes + email (`STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | No matched text printed |
| CRLF CSV with email + private IP (`STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | No matched text printed |
| Symlink target containing an email (`STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | No matched text printed |
| No-newline-at-EOF edit adding an email (`STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | No matched text printed |
| Multi-ref push (`clean_b` + `dirty_b`, `STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | No matched text printed |
| Bulk 101 files with `STUDIO_BULK_OK=J7435` where 1 file has an email (`STUDIO_IDENTITY_GUARD=1`) | Refuse (1) | 1 (refused) | 1 (refused) | Bulk override does not waive email scan |
| Rename of 105 existing files (`STUDIO_IDENTITY_GUARD=1`) | Pass (0) | 0 (passed) | 0 (passed) | `-M` avoids false bulk trip on pure renames |
| Clean auto-merge of `main` on same file (`main` already has email on line 1, topic edits line 20) | Pass (0) | 0 (passed) | 0 (passed) | Remerge diff stays empty |
| Merge where `main` renamed file and topic added email | Refuse (1) | 1 (refused) | 1 (refused) | Topic commit still scanned; no leak |
| Invalid-octet dotted number (second octet `999`) | Pass (0) | 0 (passed) | **1 (false positive)** | Shell `hasnet()` uses `[0-9]+` without `<= 255` bound |
| File path containing spaces | Refuse (1), clean path | 1 (trailing `\t` on path) | 1 (trailing `\t` on path) | Git diff appends `\t` after spaced path in `+++` |
| Pure rename / new clean file whose **filename** holds an email (0 offending content lines) | Observation | 0 (passed) | 0 (passed) | Only added content lines are scanned; filename is redacted only when content also matches |

---

## Exact fix list

### Required fixes (must land before final KEEP / MacBook rollout J7437)

1. **Remove the `guarded(repo)` early return from `content_problems()` in `scripts/git_identity.py` (lines 305–306).**
   - **Why:** `install_git_identity.py` deploys `scripts/git_identity.py` (`studio_git_identity.py`) as the active `pre-push` hook on every studio checkout. Because `content_problems()` calls `if not guarded(repo): return []`, and `guarded()` only checks `"github.com" in git remote get-url origin` (unless `STUDIO_IDENTITY_GUARD=1`), the installed hook silently skips **all** email, private-network, and 101-file checks on:
     - any scratch clone pushing to a local bare remote without manually exporting `STUDIO_IDENTITY_GUARD=1` (failing all four required refusal cases in the J7435 brief), and
     - any checkout whose `origin` is local or missing when pushing directly to a GitHub remote/URL (`git push github ...` or `git push https://github.com/TheLaughingGod1986/orbit-with-ben.git ...`).
   - Both `personal_in_push()` (in the same file) and `scripts/git_identity_pre_push.sh` already enforce unconditionally when invoked as a `pre-push` hook, scoping the address scan solely by `dest`.
   - **Fix:** Delete `if not guarded(repo): return []` from `content_problems()` in `scripts/git_identity.py`.
   - **Regression tests:** In `scripts/test_push_content_guard.py`, assert that the installed hook (with `STUDIO_IDENTITY_GUARD` **unset**) refuses an added email, a rename-split email, a private network address, and 101 new files on a local `orbit-with-ben.git` bare remote, and also refuses when `origin` is non-GitHub and `dest` is a GitHub URL for a scanned repo.
   - **Rollout:** After the fix merges, reinstall `studio_git_identity.py` on every Mini clone (updating from `f1e267efd1bca707`) and run MacBook rollout J7437 against the fixed revision.

2. **Eliminate the fail-open pipeline in `scripts/git_identity_pre_push.sh` (lines 96 and 155).**
   - **Why:** `j7434_hits=$(LC_ALL=C tr -d '\000' <"$j7434_tmp" | LC_ALL=C awk '...' | sort); j7434_rc=$?` runs under `/bin/sh` without `pipefail`. `$?` only checks `sort`'s exit code (0 on empty stdin). If `tr` or `awk` exits non-zero abnormally (reproduced by wrapping `awk` to exit 2), `j7434_hits` is empty, `j7434_rc` is 0, and the hook **passes the push** instead of failing closed.
   - **Fix:** Do not pipe `tr` or `awk` into `sort` before checking their exit codes. Either:
     - strip NULs into a second temp file checking `tr`'s exit code (`LC_ALL=C tr -d '\000' <"$j7434_tmp" >"$j7434_clean"`), run `awk` directly on `"$j7434_clean"` and check `$?` (and/or require `awk`'s `END` block to emit an `@@OK` sentinel on clean completion, refusing if `@@OK` is absent), then sort the non-sentinel hit lines; clean up all temp files on every path.
   - **Regression test:** In `scripts/test_push_content_guard.py`, wrap `awk` in a temporary `PATH` directory to exit non-zero on the content scan (mirroring `test_failed_destination_batch_read_refuses_clean_push` in `test_git_identity.py`) and assert `git_identity_pre_push.sh` exits 1 with `fail closed`.

### Recommended parity & polish fixes (low-risk, worth taking in the same repair)

3. **Bound IPv4 octets to `0–255` in `hasnet()` in `scripts/git_identity_pre_push.sh` (line 114).**
   - Currently `hasnet()` matches `[0-9]+` for the trailing octets, refusing non-IP numeric strings with octets `> 255` that `git_identity.py`'s `PRIVATE_NET` (`_OCT`) allows. Splitting on `.` and checking each octet `0 <= o <= 255` (no leading-zero discrepancy) restores exact parity between both hooks.
4. **Strip trailing `\t` from `+++` file paths in both hooks** (`scripts/git_identity.py` line 290 and `scripts/git_identity_pre_push.sh` line 144).
   - Git appends a tab after paths containing spaces in `+++ b/<path>\t`, producing `dir with spaces/my note.md\t: 1 line(s)...`. Stripping a trailing tab (`rstrip("\t")` / `sub(/\t$/, "", path)`) cleans the output.
5. **Optional hardening (Chief's call, outside strict J7434 line-scan wording):** Consider also checking added/renamed destination file paths against `line_flags` / `hasmail`/`hasnet` so a pure rename or empty/clean file named after a personal email or private IP cannot slip past.

---

## Leak check

Checked stdout and stderr of every hook invocation across all 30+ probe runs:
- Zero matched email addresses or private network addresses appeared in any refusal or error message.
- Only file names (or `(a file whose name holds an address)` when a matched file's own name contains an address), line counts, commit short hashes, and fixed refusal reasons are emitted.
