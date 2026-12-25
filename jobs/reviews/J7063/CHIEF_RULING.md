# J7063 Chief ruling, 25 December 2026

Field Order History 010, Hobart's Funnies, vmGsNriZV4g, 48-hour rules review. claudecode parked J7063 at 06:59Z for the Chief to review and merge ww2 PR #632 (head a782164725feecd322d5ead4bdcb83249ad2e107).

## Decision

**PASS.** Merge ww2 PR #632. Rule 8 may define too little data for the CTR trigger as under 100 stranger impressions, with a daily re-read until the film passes 100. No packaging change.

## Evidence checked

- J7062 read, already passed: 22-23 Dec 2026 PT, 53 impressions, 0% CTR, 9 Studio views, returning 0, new viewers null. Search 36, Browse 11, Suggested 6, all 0% CTR. Stranger sum 36+11+6 = 53.
- Cited 48-hour stranger impressions since the pilots match `channels/ww2/05_Analytics/studio_read.json`: 004 tanker 6, 005 St Nazaire 28, 015 Higgins 52, 006 Mosquito stranger sum 44+2+2 = 48 (board total 50), 018 Stuka 105, 014 Dambusters stranger sum 46+11+31 = 88 (board total 89), 010 Hobart's 53.
- The 48-hour CTR on those samples is 0 to 3 clicks. Dambusters' 3.4% on about 3 clicks later fell to 1.0%, as recorded in J5436. Defining under 100 stranger impressions as too little data matches the earlier Rule 8 practice of not changing packaging under 100 impressions.
- The new sentence keeps the existing "typed data wait with a concrete retry, never an automatic change or wait for day 7". The retry is daily until 100.
- PR #632 changes only `studio/RULES.md` (+4/-1) and `studio/LEARNINGS.md` (+43, new section and row 66). Open predictions are left open for the 7-day read. PR checks passed. Not a fork; author is the repo owner. Merge is clean against ww2 main ed63ecf2f2d9.
- LEARNINGS says Hobart's gains about 26 stranger impressions a day, so 100 is around 26-27 Dec. That is an estimate from 53 in two days, not a scheduled change.

## Ruling

1. **PASS** the J7063 rules review.
2. Merge ww2 PR #632 at exact head a782164725feecd322d5ead4bdcb83249ad2e107 through `scripts/safe_pr_merge.py`.
3. Do not change Hobart's title, thumbnail, or schedule from the 48-hour 0% CTR. Read CTR again when stranger impressions pass 100.
4. J7045, if still open, is covered by the merged J7062 read. Do not import that window again from this ruling.

GBP 0. No YouTube change. Ben is not asked.
