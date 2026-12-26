# J7031: WW2 019 P-38 (`QiNeRPm4tsI`, airs Sat 2 Jan 2027), 7-day rival check

Worker reading by claudecode, not a Chief ruling. Read-only, GBP 0, no YouTube change, no public video opened.

## Method

`scripts/topic_wave.py` client and quota ledger (as J6848), run after J6848 had used its 910 units. YouTube Data API `search.list`, newest first, `publishedAfter` 2026-12-19T08:32:18Z (7 days), English relevance, medium and long:

| Phrase | Duration | Pages | Left |
|---|---|---|---|
| p-38 lightning | medium | 50 + 15 | none |
| p-38 lightning | long | 13 | none |
| p-38 | medium | 50 + 36 | none |
| p-38 | long | 28 | none |

Every result page was read, so the read is **complete**. 118 unique videos, 606 units. Raw rows: `rivals_2026-12-26.json`.

## Counted (English, 4 min+, channel 1k+ subs, on topic)

| Published | Channel (subs) | Title | Views |
|---|---|---|---|
| 20 Dec | Hidden H (5.9k) | Japanese radio operators heard P-38s shoot down Yamamoto | 53 |
| 21 Dec | War Monger (6.7k) | Admiral in the second plane, P-38s and Yamamoto | 2,577 |
| 21 Dec | The Monochrome Archive (3.2k) | Yamamoto met the P-38 Lightning | 662 |
| 23 Dec | Relic Compass (1.1k) | WWII fighter 268 ft under Greenland's ice (Glacier Girl) | 285 |
| 25 Dec | WW2 Prison Camps (3.1k) | Zero pilots could not outrun the P-38 | 9,425 |
| 25 Dec | All Out Aviation (3.7k) | Tommy McGuire's last fight: P-38 Pudgy | 106 |
| 25 Dec | The Bent Wing (1.8k) | Inside the P-38 Lightning: the fighter built in three pieces | 1 |

7 in 7 days = **1.0 a day**. Largest on-topic channel 6.7k. **No 100k+ channel.** The Bent Wing is the nearest angle (the airframe), not the dive.

## Struck by hand (off topic)

Range Rover P38 (Lost Cause Ranch 41k, Turbo Tamizhan 11k), the P-38 can opener on dog tags (Military Decoded), RC flights (Pooley, bobbarlow1), Tamiya kit build, IL-2 game, Flying Bulls airshow, Axis Testimony's "which plane was a mistake" (no P-38 in the title), and every non-English or non-aviation "38" hit.

## Same angle, small channels

Two sub-100-subscriber channels posted the dive / locked-controls angle in the window: The BattleFiles (`_ilnETNee54`, 21 subs, 19 Dec, "Killed its own pilots in dives") and Wartime Iron (`eKcI5Bdgdzw`, 3 subs, 22 Dec, "30,000 feet and locked controls"). Neither is a 1k+ channel, so neither counts, but the angle is not empty.

## Result

**Lane GREEN** on a complete read (3 a day or fewer from 1k+ channels, no 100k+ channel). Remaining rival checks for this film: 31 Dec and 2 Jan.

This PR adds this folder and a dated `laneChecks` entry for WW2:019 in `05_Analytics/scorecard/scores.json`. Merge is the Chief's call.
