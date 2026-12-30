# J7434 push guard: addresses, home network details and bulk adds

Worker: Claude Code (`claudecode`) on the Mini, 30 December 2026, covering for Codex. No PASS, merge or closure is claimed: another agent reviews it, then the Chief merges. No history rewritten. GBP 0.
Counts, hashes and commit ids only. No addresses, account names or home paths here.

## What changed

- `scripts/git_identity.py` (`pre-push`) and `scripts/git_identity_pre_push.sh`: every J5567/J5569 identity check kept. After it passes, both hooks read only what the push adds that the destination lacks (the same destination-verified range: the remote tip, or `git ls-remote` tips for a new branch). Merge commits are skipped (`--no-merges`); the commits a merge brings that the destination lacks are still read, so merging main in does not trip it.
  1. Destination orbit-with-ben or history-of-science (by URL name): refuse any added line holding an email address (allowed: any `@example.invalid`, `noreply@github.com`, `*@users.noreply.github.com`, `noreply@anthropic.com`, `git@github.com`) or a private network address (10/8, 172.16/12, 192.168/16, 169.254/16, 100.64/10).
  2. Any studio repo: refuse a commit adding more than 100 new files unless `STUDIO_BULK_OK=J<digits>`. Enforced at push (the installer manages pre-push hooks only), so a bulk commit can be made locally but cannot leave the machine.
  3. Output is file names and counts only. Any unreadable file list or patch refuses (fail closed).
- `scripts/chief_relay.py` wake prompt, step 4: "Commit only files you name. Never git add -A or git add . in a shared checkout, and never push from it straight to main (J7434)." The word-for-word brief test records the change.
- Not core files (`studio-core/CORE_FILES.json` lists none of them), so nothing to sync to history-of-science; the installer copies the guard into each clone's hooks.

SHA-256 (first 16): git_identity.py, git_identity_pre_push.sh = `720c955ac0a2d728 58a16206c53014a6`.

## Tests

`scripts/test_push_content_guard.py` (12, both hooks each time): an address; a network address; allowed addresses and look-alikes (`actions/checkout@v4`, `@types/node`, public IPs, version strings) pass; ww2 skips the address scan but history-of-science does not; lines already at the destination are not rescanned; 101 files refused and 100 pass; 101 files with `STUDIO_BULK_OK=J1234` pass and `=yes` does not; bulk applies to ww2; a merge of main (150 files and a network line already at the destination) passes, as a branch update and as a new branch; an unreadable range (corrupt blob) and an unknown destination refuse; the installed hook blocks a real push and prints no address.
Also green: `test_git_identity.py` + `test_install_git_identity.py` 37, `test_chief_relay.py` + `test_relay_handoffs.py` 183.

Against real history: both hooks refuse the 30 Dec history-of-science commit `8f485bfe14de` (483 new files; 4 files with a private network address; 1 file with an email address: matches the incident). The last 300 orbit-with-ben main commits pass clean. Since 15 Nov the only other bulk commits are three in history-of-science (137, 302, 274 files: they would need `STUDIO_BULK_OK`); none in ww2 or orbit-with-ben.

## Mini install (`install_git_identity.py` per clone; worktrees share their clone's hooks)

Walk with `jobs/reviews/J7434/scan_clones.py` (home, ~/YouTube, ~/_desk, the MiniWork volume, ~/Projects).

| | Before | After |
|---|---|---|
| Studio clones found | 12 (orbit-with-ben 7, ww2-channel 2, studio 2, history-of-science 1) | 12 |
| Checkouts incl. worktrees they serve | 184 | 184 |
| Installed guard `studio_git_identity.py` | 12 on J5587 `4fd1495899ee` | 12 on J7434 `720c955ac0a2` |
| Installer refusals | | 0 |

Probe of the installed history-of-science hook (no push sent): incident commit refused with names and counts only; same-tip update exits 0.

## MacBook (for its worker; the Mini cannot see it)

The Mini holds no list of MacBook checkouts. On the MacBook, after this PR merges: `git pull` the orbit-with-ben checkout, run `python3 jobs/reviews/J7434/scan_clones.py scripts/git_identity.py --paths /tmp/clones.txt` (before count), then `python3 scripts/install_git_identity.py <each path>`, then the scan again (after count), and record both like the table above. The earlier MacBook identity rollout was J5588.
