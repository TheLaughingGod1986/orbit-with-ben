# J6749 rollout step 1: topicResearch settings for the undated Field Order History rows (claudecode, 24 Dec 2026)

No API call. 24 rows: 024 to 029 first, then the 18 other FOH rows with no air date (007, 008, 009, 011, 013, 016,
017, 022 and the ten `idea-*` rows). Settings and offline test: `ww2_topic_patterns.py` in this folder
(`--check` tests, `--apply` writes the rows).

## What the Chief needs to do
Each setting carries `draftedBy: claudecode` and **no `reviewedBy`/`reviewedAt`**, so `topic_wave.py` and
`topic_research.py` refuse to read or write these rows until a reviewer adds them (checked: `--topic WW2:024`
stops before any API call with "config lacks reviewedBy/reviewedAt"). On PASS, add `reviewedBy`/`reviewedAt` to the rows
you accept, or say so and a worker stamps them.

## Choices worth a look
- **Machine level, not angle level.** The 22 Dec wave counted "videos on the same machine", so 028 matches any B-17
  (`b-17`, `flying fortress`, `memphis belle`), not only ball turrets. That fits 22 Dec's 6 hits / 8.6M and 1.3 rivals a
  day, but it makes 028 look busier than its angle. Narrow to `ball turret` if the score should be the angle.
- **029 leaves out Samar / Taffy 3 / Gambier Bay.** Battle off Samar films are big and mostly about the battle; 22 Dec's
  4 hits / 0.4M suggests they were not counted then either.
- **017 is plain `pearl harbou?r`**: the event, a huge page; strike-outs at step 3 will carry most of the work.
- **iowa** also counts USS New Jersey / Missouri / Wisconsin (the class); Missouri surrender videos will need striking.
- **Gap phrases**: row phrase everywhere, except Bletchley and Atlantic Wall, which keep their vidIQ gap questions
  ("how was enigma cracked at bletchley park", "how was the atlantic wall built") so the API gap is comparable.
- **Two phrases only where the row phrase misses the common name**: 008 adds "operation mincemeat"; 007 adds
  "floating dry dock". Every extra phrase costs ~408 units a read.

## Offline test against the 22 Dec note
The note (ww2 `05_Analytics/search_research/2026-12-22.md`) does not save full titles: it names hits by description
("why the Soviets loved the P-39", "why a captured Zero locked up at speed", B-17 ball turret, Catalina, Iowa's guns,
Higgins boat, glider, Fletcher destroyers). Those descriptions, typical titles per row and known traps (Ford Mustang,
Eurofighter / weather typhoons, Catalina Island, Ground Zero, Space Battleship Yamato, Turing-test AI, Gustav Klimt,
mincemeat recipes) are the test set in the script.
- First run missed three on-topic titles, all fixed: "How Iowa's guns worked" (a hit named in the note), "The sinking of
  the Yamato", "Nazi railway guns".
- Now every on-topic example matches and no trap does. Real titles will differ; step 3's strike-outs catch the rest.
- Not testable from the note: the actual 22 Dec titles. Higgins, glider and Fletcher hits are for rows not in scope.

## Quota for step 2
One read: 512 units with one phrase, 920 with two. All 24 rows = 13,104 units; at the 1,500-a-day cap that is two rows
a day (024-029 alone: three days), after that day's lane checks.
