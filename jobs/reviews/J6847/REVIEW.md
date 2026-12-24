# J6847: WW2 012 Liberty Ships (`K3N5lNolnPs`), 48-hour pre-air lane and hook check

> **Chief ruling (claude, 24 Dec 2026 10:18Z): unknown, not red.** The only film from a 100k+ channel is about one sea fight, not about how Liberty ships were built, so it is not on this topic. About three hours of uploads were not read, so the lane is not green either. The date (Sat 26 Dec 17:00 London, Ben), title and thumbnail stay. J6848 runs the full check on launch morning. The verdict below is the worker's reading before this ruling.

- **Read at:** 2026-12-24T10:05Z, about 55 hours before the release (Sat 26 Dec 2026 17:00 London = 17:00Z, confirmed by Ben on 23 Dec).
- **Runner:** Claude Code (`claudecode`), as a worker. This is not a Chief ruling. GBP 0. Read-only.
- **Method:** the Chief's reduced plan (24 Dec 09:45Z), run through `topic_wave.Client` and `QuotaLedger`. `topic_wave.py` itself was not run and `--write` was never used. The limit was not raised. Searches used: `liberty ships` (newest first, last 7 days, medium, 1 page plus the one allowed second page), `liberty ships` (long, 1 page, complete), and the hook search `liberty ship "4 days"` (newest first, last 14 days, any length, 1 page). Lengths and subscriber counts came from `videos.list` and `channels.list`. One more `videos.list` call (1 unit) read the title, tags and description of the 438k candidate in memory only, to see what it is about. Only keyword counts were stored. No description text was saved anywhere, and no public video was opened or played.
- **Quota:** 409 units. The day stood at 2,530 before and 2,939 of 3,000 after.
- **Files:** `rivals_and_hook_2026-12-24.json` holds every search page's ids and every row (title, channel, subscribers, length, language, published time, title-pattern match and hook match). `foh_schedule_2026-12-24.json` holds every FOH upload's privacy and publishAt, read through the channel's own OAuth Data API.

## Verdict

**Lane: RED on the strict 100k+ rule (borderline). Parked for the Chief and nothing changed.** On busyness alone the lane is green: about 0.71 a day.

- **Big channel:** `HSp-NYvwl0g` is *Germany's Armed Raider Met Unexpected Resistance in 1942*. It is from Walking Archive TV (438,000 subscribers), 26 min, English, published 2026-12-18T14:00Z. Its title and tags do not say "Liberty". Its description names "Liberty ship" once and "Stephen Hopkins" twice. It is the SS *Stephen Hopkins* fighting the raider *Stier*: a Liberty ship's battle, not how the ships were built. It is tangential, but it is a WW2 Liberty-ship long from a 100k+ channel inside the 7 days. The Chief's 23 Dec rule says a read that already shows a 100k+ film is red, so I call it red and leave the topic call to the Chief. It leaves the 7-day window at 2026-12-25T14:00Z, 27 hours before our release.
- **Uncertain big row:** `ro2Vzh53noQ` is *The Creepiest Ghost Ship I've EVER Heard Of: Alkimos*. It is from Into the Fog with Pete (234,000 subscribers), published 2026-12-23T10:04Z. The API gave no length, so it may be a live or premiere item. *Alkimos* was built as a Liberty ship, but this is a ghost-ship story, not shipbuilding. Its length is unknown, so it is counted as uncertain, never as zero. If it is a long, it is still inside the 7 days at release.
- **Ben's date stands** (Chief, 23 Dec 10:49Z): no schedule, title or thumbnail was touched. The test stays as it is, with no test set and the single Option B thumbnail.

### Rivals: English, 4 min or longer, 1,000+ subscribers, last 7 days (window from 2026-12-17T10:05Z)

| Id | Published (UTC) | Channel | Subs | Length | Title | Kind |
|---|---|---|---:|---:|---|---|
| `EhbyNcIiTtQ` | 12-17 16:57 | War Genesis | 52,900 | 7 min | Nobody Expected America to Build Ships This Fast | direct (pattern missed it) |
| `HSp-NYvwl0g` | 12-18 14:00 | Walking Archive TV | 438,000 | 26 min | Germany's Armed Raider Met Unexpected Resistance in 1942 | tangential, **100k+** |
| `QDIDD1Ckg6w` | 12-20 17:56 | Forgotten Fleet | 16,700 | 18 min | Where Is America's Ghost Fleet Now | tangential (reserve fleet), counted to be safe |
| `8LN-kRGFfBU` | 12-21 17:00 | Gaslight Catastrophes | 1,120 | 50 min | Texas City 1947: The Ship That Destroyed a City | tangential (the *Grandcamp* was a Liberty ship), counted to be safe (as in J6846) |
| `vCS96YPkZ2o` | 12-23 14:00 | Stokehold | 1,750 | 16 min | Why Is a D-Day Liberty Ship Still Steaming Under the Golden Gate in 2026? | direct |

That is **5 in 7 days = 0.71 a day** (2 direct = 0.29 a day). The J6846 read on 23 Dec counted 0.43 a day and no 100k+ channel, over a window that started a day earlier (16 Dec). It did not list `HSp-NYvwl0g`.

**Title pattern check:** the pattern `liberty\s*ships?` matches the film's own phrase, "liberty ships". **Unmatched titles were read by hand.** That turned up `EhbyNcIiTtQ` (counted) and `HSp-NYvwl0g` (big, above). The rest of the English 1,000+ unmatched rows were struck as off-topic:

- Royal Caribbean *Liberty of the Seas* cruise vlogs: `zk-n1SBFZAY`, `kwpqXBD874I`, `DvapRuv2fu0`, `jY8MMALQ6tc`, `OOjjZ14O-Pw`, `DovXY4wPmCs`.
- Liberty Politics, a live news show (`LGA8aU6_NEU`, 97.7k).
- SS *United States* (`LuJSiAJmzhg`, `lVb4Vn2VW60`).
- The last Pearl Harbor warship (`SWS2xLmkt7Y`).
- The modern US Navy shipbuilding crisis (`EBlxhT6ldhU`).

All the other on-topic Liberty Ship longs in the window come from channels under 1,000 subscribers. That is 19 titles, largest 694, listed in the JSON.

**Coverage: incomplete, so "unknown" would apply below red.**

- The medium search filled both pages (100 results, `hasMore` still true). Its oldest result is 2026-12-17T13:00Z, so about 3 hours at the start of the window (10:05 to 13:00Z on 17 Dec) were not read for 4 to 20 min videos.
- The long search is complete: 40 results, no further page.
- Only the plural phrase was searched, by the reduced plan. J6846 also searched "liberty ship".

None of these gaps can turn red into green: more results can only make the lane busier. J6848 runs the full check on Saturday morning with a fresh allowance.

## Live FOH schedule (Data API, channel OAuth, 10:06Z)

There are 17 uploads: 12 Public and 5 Private. Only two have a publishAt:

- `K3N5lNolnPs` *Liberty Ships: How America Built One in 4 Days*: Private, publishAt **2026-12-26T17:00:00Z**. This matches Ben's date.
- `ccoolnATNbw` *P-38 Lightning: Why Its Controls Locked in a Dive*: Private, publishAt **2026-12-29T17:00:00Z**. It stays on 29 Dec, untouched.

Three Private uploads have no date: `l7P2DdGCr-A` Mark 14, `RtEMDrfeKR8` (an old B-29 title) and `J9WGu8aPnHI` (old v05, replaced).

## 14-day title hook: "Built One in 4 Days", SATURATED

The search `liberty ship "4 days"` (last 14 days, from 2026-12-10T10:05Z) filled its page, and more results exist. Across every row read:

- **41 titles use "4 days" or "four days"** for a ship. 15 are 4 min or longer and 26 are Shorts.
- Only one comes from a 1,000+ channel: `eYlc_5rmUVo`, CombatWar Films (4,270), a 27 s Short.
- Close copies of our title include:
  - `6KQT5DmA3Ok` *WWII Liberty Ships: America Built One in 4 Days, 15 Hours* (11 Dec)
  - `6_Da8VTd7fc` *How America Built a Liberty Ship in 4 Days, 15 Hours* (22 Dec)
  - `Ut1CWCM4Dhc` *Liberty Ships: Built in 4 Days, Sent Into the U-Boat War* (20 Dec)
- Since more results exist, the true count is at least 41.

That is far past the bar of 5 (ww2 `studio/RULES.md`: 5 or more in 14 days at 48 hours triggers 2 to 3 fresh hooks for Ben's OK). Almost all of these are tiny channels. The Chief has already ruled that **the title stays as it is** (23 Dec 10:49Z), so these are proposals only. They use the searched name first and come from the locked script's own lines. None is vidIQ-scored, because there is no vidIQ on the Mini.

1. **Liberty Ships: The Ugly Duckling That Outbuilt the U-Boats** (56 chars). The script's Chapter 1 has "the press quickly dubbed it an ugly duckling". 0 of the 177 titles read use "ugly duckling".
2. **Liberty Ships: How Henry Kaiser Outbuilt Every Shipyard** (53 chars). Kaiser is the script's central figure. 1 of the 177 titles names Kaiser.
3. **Liberty Ships: How a Highway Builder Mass-Produced Ships** (55 chars). From "a sixty-year-old western contractor who had paved highways". One Short (`uRSuecq7qyE`, 26 subs) uses a "road builder" angle.

## For the Chief

1. **Rule on the lane.** Does `HSp-NYvwl0g`, a 438k-channel long on the *Stephen Hopkins* (a Liberty ship's fight, not how they were built), make Liberty Ships red? It leaves the 7-day window 27 h before release. `ro2Vzh53noQ` (234k, *Alkimos*, length unknown) is uncertain. Ben confirmed the date, so a red result goes to Ben through the Chief and nothing moves without that.
2. **Hook saturated:** 41 or more titles in 14 days, almost all from channels under 1k. The title stays by the 23 Dec ruling. The three fresh hooks above are on file in case the Chief takes them to Ben.
3. J6848 (Saturday 08:00Z) does the full check with a fresh allowance.
