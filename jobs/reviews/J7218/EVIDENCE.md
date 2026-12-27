# J7218: Field Order History channel totals, 27 Dec 2026

Gemini covering. Read only, GBP 0, no public changes. Checked configured CDP port 9224 first (saw channel id UCXp7HkBIl1LgaznXuZHJyRg; did not touch account or settings), then reused the existing Studio tab on CDP port 9222 (`studio-9222.lock` held); channel id `UCu94mInMFosxu3W0H6jlI6Q` (Field Order History) asserted before, on Channel insights > Overview, after selecting Lifetime, and after restoring the tab to the channel dashboard. No account switch, sign-in or settings save.

- Lifetime (18 Nov to 25 Dec 2026 as Studio shows), read `2026-12-27T06:55:50Z`:
  - Total subscribers: 5 (real-time Total subscribers card on Overview; lagged Lifetime Subscribers period card through 25 Dec still shows +3 before 26 Dec's +2 settles)
  - Watch time (hours): 235.8
  - Views 2.0k (rounded by Studio), 48-hour views 543 (Liberty Ships at 508 in first 13h 55m)
- Watch hours are +1.2 above the 26 Dec read (234.6, J7083), back to the 25 Dec level (235.8, J7064). Total subscribers rose from 3 to 5 (+2). Recorded exactly as Studio shows them.
- Imported as `channelTotals {subscribers: 5, watchHours: 235.8}` with the strict dated importer `07_Content-Ops/scripts/field-order-studio-import.ts`; rebuilt `channels/ww2/05_Analytics/studio_read.json` and `board.json` (`READS.md` unchanged).
- Raw page text and screenshot: `~/_desk/J7218` (`dom_dump.json`, `overview_lifetime.png`, `dashboard_dump.json`, `dashboard.png`).
