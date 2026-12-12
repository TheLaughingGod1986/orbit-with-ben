# J5570 reconciliation checkpoint

Worker: macbook-2. No approval or deployment claim.

Baseline: J5569 repaired PR #1900 at 70a7f24f77de345001ca2163c470b9e7c68b2eb3.
Reconciles PR #1901 at 7cbc5ab74c7783780808c4abcd65e82a97cfd2d1;
acting-Chief review read from codex/j5568-review.

One shared identity module retains destination-verified outgoing ranges, fail-closed
object reads, all topic-side commits, durable merge attempts and GitHub confirmation.
It requires the exact canonical role or approved cloud identity. The MacBook
installer copies this same module and preserves/chains executable previous hooks.
It refuses disabled hook directories and non-executable existing hooks.
Metadata checks the built outgoing range on every attempt; spend retry and heartbeat
checks from J5569 remain. Both local merge paths re-read owner/source, main base,
head and green checks immediately before push. Generated rules are synchronized
without changing AGENTS.md or the Never rule.

Metadata fixtures use the canonical role, with explicit unsafe-config and built-commit
refusal tests. Installer tests exercise the chained executable hook twice and reject
an arbitrary non-personal outgoing identity before the old hook runs. Merge-builder
regressions cover a changed base, source and newly failed checks.

Validation on the reconciled code:
- Guard, installer, metadata, merge builder, handoffs, sweep and spend: 206 tests PASS
  together (test_git_identity, test_metadata_git, test_safe_pr_merge,
  test_relay_handoffs, test_channel_pr_sweep, test_ai_spend,
  test_ai_spend_writer, test_ai_spend_daily).
- test_chief_relay: 130 PASS in its own process.
- Email ratchet: 8 PASS; private-network gate: 5 PASS.
- sync_rules.py --check and git diff --check PASS.
- A prior single-process combined run reported 23 failures and 4 errors in the
  relay fixture class; the relay-only rerun passed. This is not claimed as a
  passing combined run. Required CI still must confirm its partitioned groups.
Logs are local under the desk, not committed raw.

## Required dependency and remaining rollout

Elected-Chief review and merge of this reconciled PR is required before rollout.
No worker merge approval is granted. Keep J5567 and J5568 held.
After that merge, refresh retained relay and both worker-slot clones without
switching active branches. Independently inventory publishing checkouts; verify
code hashes, effective author/committer roles, effective hook paths, executable
chaining; then make one harmless jobs.py proof per slot and read both identities
back through GitHub. Record only counts, hashes and results. None of that rollout
has been performed by this run; previous 14-checkout evidence remains unverified.

## Chief FIX repair and fresh verification (12 December 2026)

Code head: 734d9b9342. Repaired both findings in review 298b7751d8.
The merge builder now resolves protected numbers from the shared channel registry,
channel desk settings and current/previous studio thread settings. Legacy studio
PR 99 and channel desk 694 remain refused; unreadable settings fail closed. No
ratchet ceiling changed. Merge-test Git environment changes use scoped cleanup,
including setup failure; regressions verify previously set and absent values.

- Combined safe-merge, guard, metadata, handoffs, sweep, spend, Chief relay and
  channel-ratchet order: 352 tests PASS in one process.
- Full partitioned GitHub Rules CI run 48970810219 on 734d9b9342: SUCCESS;
  2,159 tests across all eight groups (including recorded skips). Studio core
  check workflow skipped; its core verification ran and passed inside Rules CI.
- Local rules sync, core hashes (63 files), status generation and diff checks PASS.
- Local full partition run was attempted: macOS temporary-path aliases and
  sandbox process visibility caused five failures and one error in unrelated
  fixtures. Those affected modules passed under a canonical scratch path with
  process access: 67 tests plus the one collector test. Remaining local duplicate
  groups were stopped after the complete hosted suite passed; this is not a claim
  that the initial local partition run passed.

Fresh elected-Chief acceptance and merge are still required. Neither merge nor
rollout was performed. Both-slot deployment inventory, installed hashes, effective
identities/chained executable hooks and two GitHub proof commits remain the exact
unfinished dependency after acceptance. J5567 and J5568 remain held.
