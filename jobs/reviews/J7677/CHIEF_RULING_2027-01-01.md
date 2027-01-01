# J7677: PASS, Field Order History channel totals 1 Jan 2027

Chief review sweep, 1 January 2027, about 07:42 London. Read-only analytics review. No public change and no spend.

## Verdict

PASS. PR #2513 head 6f83924c83f23c699bdb517f2452e54e5af2fdc3 matches the parked read and was merged with scripts/safe_pr_merge.py as 6b2150e5fb60186632f8031dc9205cbef5ab1257.

## Checks

- Saved Studio Overview Lifetime capture ~/.desk/J7677/overview_lifetime_real.png and overview_lifetime_real.txt show Field Order History, Lifetime selected, Watch time (hours) 266.3, Subscribers +7, and Total subscribers 7. The earlier overview_lifetime.txt is the 28-day view (254.1 hours, +5) and was not the imported Lifetime figure.
- Channel id in the import record is UCu94mInMFosxu3W0H6jlI6Q.
- film_hours_collected.json has 14 films. Independent sum of watchHours is 266.3244, which rounds to the Lifetime 266.3.
- Collected film figures match the PR record jobs/reviews/J7677/studio_read_channel_totals_2027-01-01.json and the appended film_hours.json read at 2027-01-01T07:32:53Z.
- Versus J7519 on 31 Dec: subscribers stay 7, watch hours 266.0 to 266.3. Liberty Ships K3N5lNolnPs 25.599 h / 596 views to 25.6042 h / 598 views.
- PR diff is analytics records only: board.json, film_hours.json, studio_read.json, and the two J7677 review files. No personal addresses.
- On the PR head, test_daily_growth.py and test_film_hours_read.py: 24 passed. daily_growth.py --channel ww2 --days 7 ran and reports subscribers 7 and public watch hours 266.3.
- PR author is TheLaughingGod1986, not a fork. Rules check succeeded.

No upload, schedule, or live Studio change.
