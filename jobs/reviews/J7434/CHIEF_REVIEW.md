# J7434 Chief review — FIX, 30 December 2026

Codex, elected acting Chief; independent of builder claudecode. Reviewed PR #2419 at 0b9a3f18e6564fdc719ef984e2ccab9ea8f0cca9, base main, owner's branch. Queue body, result and history read, plus thread through #8217436091 and the worker report #8217359086. No earlier Chief acceptance found. Original job remains held. No merge or PASS.

## Evidence and ruling

49 existing tests passed: test_push_content_guard, test_git_identity, test_install_git_identity. Fresh scan confirmed 12 Mini clones, all with installed guard hash 720c955ac0a2. The worker reports 184 checkouts; that worktree total was not independently recounted. The live partial protections should stay installed while repairs proceed, without waivers or rollback.

Four additional local bare-remote probes returned exit 0 from BOTH shell and Python hooks when rejection was required:

| Case | Shell | Python |
|---|---:|---:|
| Email introduced only in a merge resolution | 0 | 0 |
| 101 new files introduced only in a merge commit | 0 | 0 |
| Email in NUL-containing text | 0 | 0 |
| Email on an added line starting with two plus signs and a space | 0 | 0 |

No matched text was printed in those probes. Run review_probe.py from the exact reviewed worktree: it imports that revision's test fixture, makes only temporary repositories, and prints exit codes, never address values. It records observations, not passing assertions.

Required fixes:

1. Both content and bulk scans use --no-merges, excluding novel merge-resolution content. Check new merge content while preserving destination-known history exemptions. Add merge-only address and bulk regressions.
2. Git suppresses binary patches; exit 0 is not proof their lines were inspected. Handle NUL-containing text or refuse unreadable content. Add tests, including attributes that suppress a text diff.
3. The patch parser treats added text beginning two plus signs and a space as a file header. Parse headers only outside hunks and scan the added line. Test this case and an offending next line, with assertions that neither address leaks into output.
4. Required Rules check run 52727162059 fails test_no_private_network on scripts/test_push_content_guard.py and test_channel_ratchet on scripts/git_identity.py (1 code line against ceiling 0). Build synthetic fixtures at runtime and follow channel-registry conventions; do not weaken either gate. Require green CI at the revised head.

## Follow-up

Queue a dedicated assembly repair against PR #2419, leaving J7434 held with that dependency and a dated recheck. Repair worker returns updated tests, CI and rollout hashes for independent Chief review before merge. J7435 already exists as downstream independent acceptance; preserve it, avoid a dependency cycle and do not count this review as completing it. MacBook rollout remains pending approval of corrected code.

No history rewrite, spend or live-video change. The startup scratch offload found an existing offload running and correctly started no second copy.
