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

## J7436 repair (Chief FIX on 0b9a3f18e6, 30 December 2026)

Worker: Claude Code (`claudecode`) on the Mini. No PASS, merge or closure claimed; parked for independent Chief re-review. J7434 stays held; J7435 untouched. GBP 0, no history rewrite, no direct main push.

Fixes in both hooks (every J5567/J5569 identity check unchanged):

1. Merges: `--no-merges` replaced by `--diff-merges=remerge` for both the bulk count and the line scan. Only what a merge itself adds beyond re-merging its parents is read, so merging main in (destination-known) still passes, while content or files new in a merge resolution are caught. A merge with more than two parents refuses (fail closed). Needs git 2.36 or later; an older git makes `git log` fail, which refuses the push.
2. Binary and NUL text: `--text` (beats `-diff`/`binary` attributes), `--no-textconv`, `--no-ext-diff`; NUL bytes are dropped before the scan (so UTF-16 text is read too). The shell hook reads the patch through a temp file, never a shell variable. Any remaining "Binary files" or binary-patch line refuses.
3. Parser: headers are read only between hunks; each hunk's lines are counted from its `@@` header, so an added line beginning `++ ` is scanned as content. Anything that does not parse refuses. A file whose own name holds an address is reported as "(a file whose name holds an address)".
4. CI: the test fixture builds its version-string look-alike at runtime (test_no_private_network). `git_identity.py` no longer names a channel: the scanned repos come from the registry (`studio.push_content_scan` in channels/channels.json, read by `channels.push_content_repos()`); the installer writes them beside the hook copy as `studio_git_identity.json`; when neither can be read, every destination is scanned (fail closed). The shell hook keeps its literal pattern (not a Python engine script).

Tests: `test_push_content_guard.py` 22 (10 new: merge-only email, merge-only 101 files with and without STUDIO_BULK_OK, NUL text, `-diff binary` attribute, UTF-16, `++ ` line, header-like line then an offending line with no matched text or `+++` in output, file named with an address, parser refusals, unknown scan list). The 10 new tests fail on 0b9a3f18e6 (8 fail, 3 error, counting the installed-hook test). The Chief's review_probe.py now gives exit 1 from both hooks on all 4 cases, with no matched text printed. Also green: test_git_identity + test_install_git_identity, and test_no_private_network, test_channel_ratchet, test_email_ratchet, test_channels, test_chief_relay, test_relay_handoffs (279). Required CI `check` passed at df4dfbe4aa (run 52729908709).

SHA-256 (first 16) at df4dfbe4aa: git_identity.py `f1e267efd1bca707`, git_identity_pre_push.sh `47fd12ea575b297d`.

| Mini | Before | After |
|---|---|---|
| Studio clones found | 13 (orbit-with-ben 8, ww2-channel 2, studio 2, history-of-science 1) | 13 |
| Installed guard | 12 on `720c955ac0a2`, 1 (a newer OWB clone) on J5587 `4fd1495899ee` | 13 on `f1e267efd1bc`, each with `studio_git_identity.json` |
| Installer refusals | | 0 |

Probe of the installed hooks (no push sent): orbit-with-ben same-tip update exits 0; history-of-science still refuses the 30 Dec incident commit with names and counts only.

MacBook, after approval and merge: same steps as above (scan, install each path, scan again, record both counts). Check `git --version` is 2.36 or later first.
