# J5485: merge-identity repair, prepared (not executed)

Ref J5305 (FIX REQUIRED, Codex, 11 Dec). Worker: claudecode. **No force push, no rewrite, no live ref changed.** Hashes and counts only; no identity literal anywhere in this folder.

## 1. Rebuilt merge, kept private
Private bare clone: `~/_desk/J5485/hos-repair.git` (blob:none, nothing pushed).

| | old | new |
|---|---|---|
| commit | e6eb281188315056d2652a3024e61239afb50233 | 8a4e8bb31c3e5e01b0ec16f957c88ce531ff28af |
| tree | 1e4bbd48f427… | same |
| parents | 170afffd…, dc816f5c… | same, same order |
| message sha256 | 6d301354… | same |
| personal-address matches | 1 (author) | 0 |

The author is now the repo role identity (`acct-<hash>@example.invalid`, same as every other HOS commit). Author and committer dates are unchanged. The committer stays GitHub noreply, matching merge 170afffd. GitHub's PGP signature is dropped because it cannot survive a change to the author. `git fsck` is clean. The old and new commits are pinned only under `refs/private/J5485-*` in that private clone. No rescue ref was published. Rebuilder: `rebuild_merge.py`.

## 2. Live refs and writers (scanned 08:17Z)
- Live heads and tags: 873 (3 tags). The only ref that descends from e6eb2811 is **refs/heads/main** (still at e6eb2811 at 08:18Z).
- Mini shared HOS checkout: it has the object only in `origin/main` and `origin/HEAD`. 0 local branches contain it.
- Mini fresh clone j5305-hos-fresh: does not have the object.
- MacBook slots 1 and 2: UNKNOWN (no access from the Mini). Cloud: fresh clone per session.

## 3. Repair plan, for an authorised Chief window only
1. Rescan: `git ls-remote origin refs/heads/main` must still be e6eb2811 and there must be no new descendants. If main has moved, every commit after e6eb2811 must first be re-parented onto 8a4e8bb3 in the private clone, and new hashes must be recorded for each. Do not push anything until that is done.
2. Exact lease, run from the private clone (it holds 8a4e8bb3):
   `git push --force-with-lease=refs/heads/main:e6eb281188315056d2652a3024e61239afb50233 origin 8a4e8bb31c3e5e01b0ec16f957c88ce531ff28af:refs/heads/main`
3. Verify: the API commit for main has 0 personal matches, and a raw-object rescan of all heads and tags gives 0. The tree must still be 1e4bbd48.
4. Writer refresh:
   - Mini shared checkout: `git fetch origin` (remote-tracking refs update; local main is not on e6eb2811).
   - Fresh clone: nothing to do.
   - MacBook slots: fetch, then `git branch -a --contains e6eb2811` must be empty. Any branch that contains it gets reset or rebased onto 8a4e8bb3.
   - Add e6eb2811 to the J3532 pre-push guard's refuse-descendants list, so that no copy can push it back.
5. The PR #1026 page and GitHub's cached merge object will still point at e6eb2811. That goes into the support request that Ben submits.

## 4. Prevention
**Cause:** HOS `main` has no branch protection and no rulesets, and merges have been done through the GitHub merge API. GitHub sets the merge author to the token owner's account email. The Mini token has no `user` scope, so the email-privacy setting cannot be read from here.

**Method (tested, no public writes):** `safe_merge.py`. It never uses the GitHub merge button or API. It checks that the PR is open against main and that every check has passed. It builds the merge with `git merge-tree --write-tree` and `commit-tree`, using the repo-local role identity, and refuses to run if that identity is not `acct-…@example.invalid`. It scans the raw merge object and the whole merged range for personal addresses. It then does a **plain, non-force push**: the server refuses anything that is not a fast-forward, and there is deliberately no lease. Dry run is the default; `--push` is required to write. GitHub marks the PR merged once its head is reachable from main.

Tests:
- Replaying PR #1026 produced tree 1e4bbd48, which **equals GitHub's own merge tree**, with 0 matches across 3 commits.
- With a personal-pattern local email set, the script refused (rc 1).
- A dry-run push of a non-fast-forward merge was rejected by the server, and main was unchanged.

**Proposed rule (Chief owns AGENTS.md):** HOS merges go through `safe_merge.py`. No `gh pr merge` and no merge API call.

**Ben's account steps (Ben alone; nobody changes these as him):** GitHub → Settings → Emails:
1. Tick **Keep my email addresses private**.
2. Tick **Block command line pushes that expose my email**.

After that, any GitHub-generated merge uses his `…@users.noreply.github.com` address instead of a personal one. This is a backstop; the method above does not depend on it.

## Gates unchanged
J5305 and J3532 stay held, as do J4643, J5202 and J5296. PR180 stays OPEN, PR1024 is untouched, and the NAS was not touched. No spend and no media or YouTube work.

## 5. J5486 follow-up (Chief FIX REQUIRED on PR1884, 11 Dec)
**safe_merge.py hardened** (now needs `--expect-repo OWNER/NAME`):
- Every `gh` query uses `-R OWNER/NAME`. That repo must equal the raw `remote.<name>.url`, and GitHub's answer must carry the same URL and number. A wrong cwd or repository stops before any query.
- It refuses forks, foreign-owner heads and the protected threads (OWB #99, HOS #694).
- `--base-sha/--head-sha` with `--push` is refused. Offline replay never runs a push, not even a dry run.
- Checks: it refuses empty, pending, failed or missing `--expect-check` results, and it refuses when no expected check is named. `--chief-exception '<ref>'` is the only override, and it is recorded in the receipt.
- Just before the push it re-reads the PR head/state and `ls-remote` main. Any change stops it.
- A rejected push exits 3 with verdict STOP. After a push, remote main must equal the new merge (rc 4 if not).
- Identity gate: every commit in base..merge must have a role (`acct-…@example.invalid`) or GitHub noreply author and committer. Diff gate: lines added in base..merge are scanned with the email-ratchet domain set. Raw objects are scanned too.
- `test_safe_merge.py`: **25 fully offline tests pass**. A local bare repo stands in for GitHub via `insteadOf`, and gh is a fake. Covered: wrong repo/cwd, foreign answer, fork, owner, thread, empty/pending/failed/missing checks, Chief exception, changed head, main moved, offline --push, rejected push, verified push, personal/unapproved/noreply identities, personal address in diff. Email ratchet OK.

**Writers** (receipt `jobs/reviews/J5486/RECEIPT.json`):
- Remote: main is still e6eb2811. 873 heads and tags. Main is still the only ref that contains it, and nothing descends from it since 08:17Z. The exact lease is still valid.
- Mini: 10 HOS git dirs scanned. The shared checkout's local main = e6eb2811 with no local commits, 0 stashes and 245 untracked files (kept). The board worktree is detached at e6eb2811. The other worktrees are clean. Two private scan repos hold the object (never push from them). The proposed refresh is in the receipt: a compare-and-swap update-ref, with the same tree, so the files are untouched.
- MacBook slots 1 and 2: **pending** in delegated read-only job J5487. Cloud acknowledgement: **pending**, and it needs the Chief (the Mini worker has no channel to cloud sessions).
- Guard: a refuse-e6eb2811-and-descendants block is installed in the Mini shared HOS pre-push hook. It stays **inactive** until `.git/J5486-guard-active` is created at the repair window. Tested (`guard_test.txt`): when active it refuses e6eb2811 and its children, and allows 8a4e8bb3, its children and 170afffd. MacBook hooks are not installed yet; that is part of the J5487 follow-up or the repair window.

Still not done: no force push, no ref repair, no hold released, PR1884 unmerged, NAS untouched.
