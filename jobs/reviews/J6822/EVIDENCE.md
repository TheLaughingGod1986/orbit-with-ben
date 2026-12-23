# J6822: Field Order History channel totals, 23 December 2026

Codex covering. Read-only Studio collection; no public changes or spend.

- Verified Field Order History channel identity before navigation and on Analytics Overview. Configured port 9224 held HOS and was untouched. Reused the existing FOH Studio tab on port 9222, consistent with the prior Chief-approved route documented in J6546/J6640. Held the exclusive Studio lock and verified Save was disabled before navigating; no account switch, sign-in or settings save.
- Selected Lifetime: displayed period 18 November–21 December 2026. Read at 2026-12-23T06:50:29Z: Total subscribers **3**; Watch time (hours) **228.3**. Screenshot visually inspected; local evidence at `~/_desk/J6822/overview_lifetime.png` and `read.json`. Returned the tab to its channel dashboard.
- Strict dated importer used from a clean worktree. Earlier video windows, monetisation eligibility and other existing fields preserved. All watch time is distinct from monetisation-eligible watch hours.
- Validation: field-order Vitest suite passed 23/23 tests; preservation comparison passed; `git diff --check` clean. Generated READS.md unchanged.
