# J6640: Field Order History channel totals read (2026-12-22)

Gemini covering (specialist worker; Codex is elected Chief for Field Order History). Read-only, £0. No public changes.

- **Channel check:** Checked running CDP ports read-only first (`9224` currently holds `UCXp7HkBIl1LgaznXuZHJyRg` [History of Science], left untouched without switching accounts or starting a sign-in). Acquired exclusive `~/_desk/locks/studio-9222.lock` on CDP `9222` and reused the single existing `studio.youtube.com` tab (no new tab; confirmed no enabled Save button before navigating away from `FY9D-R2ORPo/edit`). Verified `ytcfg.get('CHANNEL_ID') === 'UCu94mInMFosxu3W0H6jlI6Q'` before navigating, on Analytics Overview, after selecting Lifetime, and after restoring the tab to `https://studio.youtube.com/channel/UCu94mInMFosxu3W0H6jlI6Q`. Sidebar reads "Field Order History". No account switch, sign-in, or settings save.
- **View:** Channel insights > Overview (`https://studio.youtube.com/channel/UCu94mInMFosxu3W0H6jlI6Q/analytics/hub_overview`), Key metrics period explicitly switched via `More` > **`Lifetime`** (`18 Nov 2026` – `20 Dec 2026`; selected tabs `['Insights', 'Overview', 'Lifetime']`), verified in both DOM text (`~/_desk/J6640/dom_dump.json`) and visual inspection of `~/_desk/J6640/overview_lifetime.png`.
- **Totals (`readAt`: `2026-12-22T06:45:52Z`):**
  - **Total subscribers:** `3` (`Total subscribers` card: `3`; Lifetime `Subscribers` card: `+3`)
  - **Watch time (hours):** `189.0` (all watch time, unchanged from 21 Dec 18:14Z because Lifetime processed window still ends `20 Dec 2026`; separate monetisation-eligible watch hours `11` preserved)
  - Context: Lifetime `Views` `1.8k`; `48-hour views` `577` (Stuka `325`, De Havilland Mosquito `124`, Higgins Boat `115`).
- **Import:** `07_Content-Ops/scripts/field-order-studio-import.ts jobs/reviews/J6640/studio_read_channel_totals_2026-12-22.json` in clean worktree `gemini/J6640-foh-channel-totals-2026-12-22` branched from `origin/main`; rebuilt `channels/ww2/05_Analytics/studio_read.json` and `channels/ww2/05_Analytics/board.json` (`READS.md` unchanged). `vitest run field-order`: 22/22 pass; `git diff --check` clean.
- **Local evidence:** screenshot `~/_desk/J6640/overview_lifetime.png`, DOM dump `~/_desk/J6640/dom_dump.json`, reader `~/_desk/J6640/read.py`.
