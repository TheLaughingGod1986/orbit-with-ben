# J7045: import Field Order History 010 48-hour read and qualified watch hours

Cursor covering. Records only, GBP 0, no Studio visit, no YouTube change.

## 48-hour window (already on main)

J6981 saved `jobs/reviews/J6981/studio_read_vmGsNriZV4g_48h_2026-12-24.json` (readAt 2026-12-24T17:09:22Z) for vmGsNriZV4g, 22-23 Dec 2026 PT: 53 impressions, 0% CTR, returning viewers 0, new viewers null.

The 25 Dec 06:40Z snapshot made `channels/ww2/05_Analytics/detail.json` run through 2026-12-23, so the reporting period now matches. A fresh import of the J6981 file was refused: `Stale Studio read; nothing written`. Current `studio_read.json` readAt is later (J7064, 2026-12-25T06:48:11Z).

J7062 already imported the same 22-23 Dec window from a newer read (readAt 2026-12-25T06:44:38Z). PR #2290 merged. Chief J7063: J7045, if still open, is covered by the merged J7062 read; do not import that window again.

On this worktree, `studio_read.json` still holds vmGsNriZV4g 48h: start 2026-12-22, end 2026-12-23, impressions 53, CTR 0, returning 0, new null, search 36 / browse 11 / suggested 6. That window was left unchanged.

## Qualified watch hours

J6981 Earn page text (`~/_desk/J6981/monetization.txt`, read 2026-12-24T17:09:53Z): `Showing data as of: 19 Dec 2026`, `81 qualified watch hours` last 365 days. Same figure on the 500 and 1,000 subscriber milestones. J6981 EVIDENCE.md records the same 81.

The tracker still had `eligibleWatchHours: 18` from J6546 (Earn read 2026-12-22T20:13:12Z, data as of 17 Dec 2026). This job's brief asks to set 81 from the J6981 evidence.

Imported `jobs/reviews/J7045/studio_read_eligible_watch_hours_2026-12-25.json` with `07_Content-Ops/scripts/field-order-studio-import.ts`:
- `eligibleWatchHours` 18 -> 81
- `channelTotals` kept {subscribers 3, watchHours 235.8}
- all 10 existing video windows kept, including vmGsNriZV4g 48h
- `board.json` rebuilt with eligibleWatchHours 81

The importer stamps `readAt` and `eligibleWatchHoursReadAt` with the import file time (2026-12-25T08:21:19Z). The Earn page itself was read on 24 Dec; this job did not open Studio.

## Out of scope

No title, thumbnail, schedule, or privacy change. No merge.
