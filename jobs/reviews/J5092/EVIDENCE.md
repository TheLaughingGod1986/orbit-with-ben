# J5092: Field Order History 48-hour Studio read, YR4Hbvg5-iw (WW2 018 Stuka)

Window: 15-16 Dec 2026 Pacific (time_period 1797321600000,1797494400000; Pacific midnight = 08:00Z). The video went public 2026-12-15T17:00:36Z.
Read: 2026-12-17T17:13-17:17Z on FOH Studio CDP 9222. Every page asserted ytcfg CHANNEL_ID UCu94mInMFosxu3W0H6jlI6Q. The watch page was never played. No saves.

| Field | 15-16 Dec PT | Source |
|---|---|---|
| Impressions / CTR | 105 / 0% | Advanced mode, traffic source table (studio_src_15-16.txt) |
| YouTube search | 104 impr, 0% CTR, 5 views, 0.0 h, 100% of views | same |
| Channel pages | 1 impr, 0% | same (no reachBySource key) |
| Direct or unknown | no impressions, 0 views | same |
| Suggested / Browse / External / Other | no row: null with reason | same |
| Views | 5 (all 16 Dec) | studio_aud_15-16.txt |
| Returning / new viewers | total 0 but dashes on the day rows / dashes: null | same |
| Retention, AVD | Not enough data; 0:00 (0%) since published | Engagement tab |
| Search terms | hermann prey 3 views (of 5 search views; 2 not itemized) | studio_terms_15-16.txt |
| Thumbnail | single C launch image "6-G DIVE" live (i.ytimg maxres); A/B testing shows no running test | Details page |

Live title is now "The Dive Bomber Built to Pull Out Even If Its Pilot Blacked Out" (the breakout title test). The brief's working title is out of date.

Rule 8 (for J5093): there were 104 search impressions at 0% CTR in the first 48 h, and Suggested and Browse were absent. Search is showing the film but nobody clicks. Shared with J5093 for a single-fix recommendation; this read-only job changes no live packaging.

Import status: `field-order-studio-import.ts` validates this file, then refuses with "Studio reporting period does not match API detail". detail.json is through 2026-12-15 (taken 17 Dec 06:40Z), so the 48h window 15-16 Dec appears after the 18 Dec morning snapshot. The job is date-held to import then. If the importer says "Stale", re-read the same window and import the fresh file; never edit readAt.
