# J7463 Mini repaired push-guard installation receipt

Codex, 30 December 2026. Installation and probes complete; returned for independent elected-Chief review. This receipt grants no PASS, merge or closure of J7458.

Canonical source: merged repair `4f17a4c1f488ccafd5b182ed5b61ba4e0300bdf2`, present in the isolated worker branch's ancestry. Git 2.50.1 meets the 2.36 minimum. Used its canonical installer for every clone, never the retained clones' source.

| Measure | Initial inventory | Verified after installation |
|---|---|---|
| Studio clones | 15 | 15 |
| Orbit / HOS / WW2 / studio clones | 10 / 1 / 2 / 2 | 10 / 1 / 2 / 2 |
| Existing checkouts including worktrees | 209 | 209 |
| Guard hash prefixes | `f1e267efd1bc`: 13; absent: 1; `5dfe7a9942be`: 1 | `5dfe7a9942be`: 15 |
| Registry files | Initial total not recorded | 15 |
| Installer refusals | — | 0 |

Full canonical guard and installer SHA-256 values are in INSTALL_COUNTS.json. Inventory used the approved scan, including retained worker clones, then enumerated each clone's registered worktrees. Private paths remain local. Worktrees share their clone's hooks; worktree-specific identity configuration was refreshed where enabled. The installer preserved existing dispatchers and hook backups and chained the previous protections.

The first post-install inventory helper mistakenly treated an unset optional Git worktreeConfig setting as an error. This was a harness error after installation, not an installer refusal. The corrected idempotent rerun verified all 15 guards and registries, with zero installer refusals. INSTALL_COUNTS.json distinguishes that verification rerun from the initial scan.

## Installed-hook evidence

**120 of 120 checks passed across all 15 installed chains.** Each chain was selected through Git's core.hooksPath in a disposable fixture, retaining its existing chained hook. STUDIO_IDENTITY_GUARD and STUDIO_BULK_OK were unset. Every check used an actual push to a local bare remote; no external probe push or hook bypass was used.

Each chain allowed a clean small push and refused all seven cases: added synthetic email, rename-split synthetic email, private-network content, 101 new files, an empty nested email-bearing filename, and empty email- and network-bearing filenames under the formerly failing parent ending in space plus b. Refused pushes left the remote tip unchanged. Both stdout and stderr were checked for absence of the synthetic matched values in every case.

The preserved HOS history hook correctly refused the first unrelated scratch history. Final fixtures seeded a local bare remote and local object alternates from valid rewritten HOS history before making synthetic commits; the clean push then passed without disabling that hook. Seed setup used only local refs and objects. PROBE_INSTALLED.py reproduces these probes with a private inventory and a valid local HOS seed; PROBE_COUNTS.json contains aggregate results only.

No history rewrite, spend or live-video action. No production hook protection was disabled. The separate MacBook receipt J7464 and independent acceptance of both receipts are still required before J7458 closes.
