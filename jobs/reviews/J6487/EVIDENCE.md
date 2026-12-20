# J6487: Field Order History channel totals read (2026-12-20)

Gemini covering (specialist worker; Codex is elected Chief for Field Order History). Read-only, £0. No public changes.

- **Channel check:** Checked running CDP ports read-only first (`9223` holds Orbit With Ben; `9224` holds History of Science — both untouched). Acquired exclusive `~/_desk/locks/studio-9222.lock` on CDP `9222` and reused the single existing `studio.youtube.com` tab (no new tab). Verified `ytcfg.get('CHANNEL_ID') === 'UCu94mInMFosxu3W0H6jlI6Q'` before navigating (tab was on `9YeKm3e2xto` video analytics), on Analytics Overview, after selecting Lifetime, and after restoring the tab to `https://studio.youtube.com/channel/UCu94mInMFosxu3W0H6jlI6Q`. Sidebar reads "Field Order History". No account switch, sign-in, or settings save.
- **View:** Channel insights > Overview (`https://studio.youtube.com/channel/UCu94mInMFosxu3W0H6jlI6Q/analytics/hub_overview`), Key metrics period explicitly switched via `More` > **`Lifetime`** (`18 Nov 2026` – `18 Dec 2026`; selected tabs `['Insights', 'Overview', 'Lifetime']`), verified in both DOM text (`~/_desk/J6487/dom_dump.json`) and visual inspection of `~/_desk/J6487/overview_lifetime.png`.
- **Totals (`readAt`: `2026-12-20T06:52:45Z`):**
  - **Total subscribers:** `2` (`Total subscribers` card: `2`; Lifetime `Subscribers` card: `+2`)
  - **Watch time (hours):** `36.0` (all watch time, up from `24.4` on 19 Dec; separate monetisation-eligible watch hours `11` preserved)
  - Context: Lifetime `Views` `1.1k`; `48-hour views` `295` (Higgins Boat `122`, Stuka `113`, Mosquito `55`).
- **Import:** `07_Content-Ops/scripts/field-order-studio-import.ts jobs/reviews/J6487/studio_read_channel_totals_2026-12-20.json` in clean worktree `gemini/J6487-foh-channel-totals-2026-12-20` branched from `origin/main`; rebuilt `channels/ww2/05_Analytics/studio_read.json` and `channels/ww2/05_Analytics/board.json` (`READS.md` unchanged). `vitest run field-order`: 22/22 pass; `git diff --check` clean.
- **Local evidence:** screenshot `~/_desk/J6487/overview_lifetime.png`, DOM dump `~/_desk/J6487/dom_dump.json`, reader `~/_desk/J6487/read.py`.
