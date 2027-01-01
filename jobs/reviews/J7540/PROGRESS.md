# J7540: FOH February round — 90-day wave counts (Part 1 of 2, 31 Dec 2026)

Status: **1 of 5 subjects read** (`WW2:idea-fw190`); remaining 4 (`WW2:idea-p40`, `WW2:idea-mig15`, `WW2:idea-willowrun`, `WW2:007`) parked for `2027-01-01T08:05:00Z` after midnight Pacific quota reset (all 4 fit in 1 January's 3,000-unit guard, well ahead of `J7253` on 2 January).

## Quota accounting (31 Dec 2026, Pacific quota day `2026-12-31`)
- Before this run: `2,319 / 3,000` units used (`681` left).
- `WW2:idea-fw190` (`scripts/topic_wave.py --topic WW2:idea-fw190 --out jobs/reviews/J7540/WW2-idea-fw190_2026-12-31.json`, 1 phrase, 1 page): `506` units used (`5` `search.list` + `3` `videos.list` + `3` `channels.list`).
- After this run: **`2,825 / 3,000`** units used (`175` left — under the `512` preflight needed for the next single-phrase topic).
- Planned 1 Jan budget (reset `2027-01-01T08:00:00Z`):
  - `WW2:idea-p40` (`["p-40 warhawk"]`): `512` units
  - `WW2:idea-mig15` (`["mig 15"]`): `512` units
  - `WW2:idea-willowrun`: `512` (1 phrase) or `920` (2 phrases: `"willow run b-24"` + `"willow run"`)
  - `WW2:007` (`["ulithi", "floating dry dock"]`): `920` units
  - Total for remaining 4: **`2,456`–`2,864` units** (fits inside 1 January's single 3,000-unit cap).

## Subject 1: `WW2:idea-fw190` (`fw 190`) — read 2026-12-31T10:42Z

Evidence: `jobs/reviews/J7540/WW2-idea-fw190_2026-12-31.json` and `jobs/reviews/J7540/WW2-idea-fw190_2026-12-31.md`.

### Coverage note
- `fw 190` medium (50 rows, `hasMore: true`, min `2,651` views) and long (50 rows, `hasMore: true`, min `3,504` views). Both pages reach well below 30,000 views, though per J6838 `topic_wave.py` marks `wave` coverage incomplete while `hasMore: true` (so `--write` refuses automatic write).
- `langUnknown`: `0`, `subsUnknown`: `0`.

### Hand vetting of >=30,000-view English longs (4 min+, <=90 days)

**Included — on-topic Fw 190 history/documentary videos (7):**
1. `U5HBTVq76zw` — *Why Fw 190 Pilots Couldn’t Explain How the Spitfire XIV Kept Climbing Away From Them* | Ivan's History | `7,950` subs (<25k) | `343,426` views | 26m | 55.3d
2. `GtEGT_vmPxo` — *Why German Fw 190 Pilots Couldn't Explain Why Spitfires Suddenly Followed Them Above 20,000 Feet* | Ivan's History | `7,950` subs (<25k) | `271,711` views | 23m | 89.5d
3. `p7qFzMt3zoM` — *P-47 vs a Fw 190: What the 1943 Test Reports Actually Said* | History's Back Pages | `2,780` subs (<25k) | `150,928` views | 16m | 54.6d
4. `k1oZ6u4BJ1c` — *Why Fw 190 Pilots Couldn't Explain Why Spitfires Suddenly Had Square Wingtips* | Ivan's History | `7,950` subs (<25k) | `55,357` views | 26m | 85.6d
5. `FnxY7gqjDSY` — *Why Did The Focke-Wulf Have Dark Spots?* | DaveHistory | `18,800` subs (<25k) | `48,887` views | 8m | 6.6d
6. `gHeZPSAQW_0` — *7 Things RAF Test Pilots Found Strange About a Captured Focke-Wulf Fw 190* | War's End Archive | `1,270` subs (<25k) | `45,603` views | 11m | 9.7d
7. `fQjmWHYdqwY` — *German Pilots Were Shocked When Their Fw 190s Couldn’t Outrun the British Typhoon at Low Altitude* | Warframes WW2 | `652` subs (<25k) | `33,556` views | 45m | 12.0d *(missed by current regex `\b(?:fw|ta)[- ]?1[59][02]\b` because of plural `Fw 190s`; found in `unmatched_in_window`)*

**Excluded — clearly off-topic / gaming (2 pattern-matched):**
- `1evJqLaz3II` — *[STOCK] Focke-Wulf from H E L L ...* | Steel Guru (`346,000` subs) | `87,322` views — War Thunder gaming video.
- `_YDOOUbmRE8` — *The Fw 190 D-9 is a BEAST in War Thunder* | WeBe (`83,100` subs) | `36,522` views — War Thunder gaming video.

**Borderline / flagged for Chief clarity (not included in the 7-hit count above):**
- `hL4p7yYs6EA` — *Rare WWII Archives in Color | Air, Sea & Land: Fw 190, Ju 87, S-Boats, Panzers & Artillery* | DroneScapes (`610,000` subs) | `733,010` views | 48m | 51.6d — multi-arm WWII color archive compilation where Fw 190 is only 1 of 5 listed subjects. (If included: `8` hits, `1,682,478` views, `7` small; excluded: **`7` hits, `949,468` views, `7` small**.)
- `GHdcGJ3HqPE` — *The German Who Saluted the Man He Shot Down, Then Landed at a British Base* | War Unbolted (`70` subs) | `40,139` views | 8m | 5.0d — title does not name Fw 190 (likely Armin Faber's Fw 190 capture; left out of title-confirmed count unless verified).

## Config note found during preflight (for 1 Jan run / Chief)
- `WW2:idea-willowrun` has `"phrase": "willow run b-24"` in `05_Analytics/scorecard/scores.json`, while its `topicResearch` (reviewed `2026-12-24`) still has `"phrases": ["willow run"]` and `"gapPhrase": "willow run"`. `topic_wave.py` refuses a reviewed run until `topicResearch.phrases` includes `"willow run b-24"` (error: `config phrases do not include the row's own phrase 'willow run b-24'`). Unless Chief updates `WW2:idea-willowrun.topicResearch` before `2027-01-01T08:05:00Z`, the 1 Jan run can use an exploratory read (`--phrase "willow run b-24" --phrase "willow run" --pattern ... --out ...`) and commit the hand-vetted `wave` entry in the PR for Chief review.
- `WW2:idea-fw190` pattern `\b(?:fw|ta)[- ]?1[59][02]\b|focke[- ]?wulf` misses plural `Fw 190s` (`fQjmWHYdqwY`). Adding optional `s?` before `\b` would catch it on future runs.

## Next step (on 1 Jan after 08:00Z)
Check out branch `gemini/J7540-february-waves`, run `topic_wave.py` for `WW2:idea-p40`, `WW2:idea-mig15`, `WW2:idea-willowrun`, and `WW2:007`, hand-vet all five subjects, fill `wave` on all five rows in `05_Analytics/scorecard/scores.json`, run `pytest`/`test_scorecard.py`, write `jobs/reviews/J7540/REVIEW.md`, and open the OWB PR.
