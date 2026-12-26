# J6848: WW2 012 Liberty Ships (`K3N5lNolnPs`), launch-morning lane and listing check

- **Read at:** 2026-12-26T08:03Z (lane), 08:04Z (API listing), 08:05Z (Studio). Release: Sat 26 Dec 2026 17:00 London = 17:00Z (Ben, 23 Dec).
- **Runner:** Claude Code (`claudecode`), as a worker. This is not a Chief ruling. GBP 0. Read-only: no YouTube change of any kind.
- **Files:** `rivals_and_hook_2026-12-26.json` (every search page's ids and every row: title, channel, subscribers, length, language, published time, pattern and hook match; no descriptions). `listing_readback_2026-12-26.json` (FOH schedule, listing, captions, playlist, Studio end screen, card, disclosure and thumbnail match).

## Verdict

**Lane: GREEN, on a complete read.** 3 English longs from 1k+ channels in 7 days, counted to be safe = **0.43 a day** (1 on the topic). No on-topic long from a 100k+ channel. **Listing: all checks pass, nothing changed.** Ben's date stands.

## Lane (Rule 2/6)

Method: `topic_wave.Client` + `QuotaLedger` (the J6847 read path), read-only, never `--write`, cap not raised. Searches `liberty ships` and `liberty ship`, newest first, published after 2026-12-19T08:03Z, `medium` and `long`, **every page read until no next page**:

| Search | Pages (results) | More left? |
|---|---|---|
| liberty ships / medium | 50 + 50 + 5 | no |
| liberty ships / long | 38 | no |
| liberty ship / medium | 50 + 50 + 33 | no |
| liberty ship / long | 40 | no |

179 unique videos, metadata read for all 179. Quota: **910 units** (day 0 to 910 of 3,000), in line with the brief's "about 900".

Counted (English, 4 min+, 1,000+ subscribers, kept to be safe as in J6846/J6847):

| Id | Published (UTC) | Channel | Subs | Length | Title | Kind |
|---|---|---|---:|---:|---|---|
| `QDIDD1Ckg6w` | 12-20 17:56 | Forgotten Fleet | 16,700 | 18 min | Where Is America's Ghost Fleet Now | tangential (reserve fleet) |
| `8LN-kRGFfBU` | 12-21 17:00 | Gaslight Catastrophes | 1,120 | 50 min | Texas City 1947: The Ship That Destroyed a City | tangential (*Grandcamp*) |
| `vCS96YPkZ2o` | 12-23 14:00 | Stokehold | 1,930 | 16 min | Why Is a D-Day Liberty Ship Still Steaming Under the Golden Gate in 2026? | direct |

`EhbyNcIiTtQ` (17 Dec) and `HSp-NYvwl0g` (438k, 18 Dec), both in J6847's count, have now left the 7-day window.

**100k+ rows:** only `ro2Vzh53noQ`, *The Creepiest Ghost Ship I've EVER Heard Of: Alkimos* (Into the Fog with Peter, 234,000, 23 Dec), length still not given by the API. The Chief ruled it off topic on 24 Dec 10:18Z (a ghost-ship story, not this topic), so it does not make the lane red.

**Title pattern:** `liberty\s*ships?` matches the film's own phrase. Unmatched English 1k+ 4 min+ rows read by hand and struck as off-topic: Liberty of the Seas / Carnival Liberty cruise videos (`jY8MMALQ6tc`, `OOjjZ14O-Pw`, `DovXY4wPmCs`, `TyRO9wnvrQw`, `P3IbqwOxsNs`, `_qLVQ26NfjY`, `cOE1eH05OJo`), GTA Liberty City (`HFl39nNtI-0`), the last Pearl Harbor warship (`SWS2xLmkt7Y`), the modern US Navy shipbuilding crisis (`EBlxhT6ldhU`, `eyV9jyPPGh8`). 25 title-matched videos in total; all other on-topic ones are from channels under 1,000 (largest 711). No on-topic row in another language or unknown language from a 1k+ channel.

## 14-day title hook: "Built One in 4 Days", still SATURATED

`liberty ship "4 days"`, last 14 days (from 2026-12-12T08:03Z), 1 page, page full (more exist): **41+ titles** with "4 days"/"four days", 15 of them 4 min+, none from a 1k+ channel. The title stays (Chief, 23 Dec 10:49Z). The J6847 hooks stay on file only.

## Listing readback

Data API (channel OAuth, channel `UCu94mInMFosxu3W0H6jlI6Q` confirmed) and FOH Studio on CDP 9222 (channel id read from `ytcfg` first, edit page hard-reloaded):

- **Schedule:** 18 uploads. `K3N5lNolnPs` Private, publishAt **2026-12-26T17:00:00Z**. The only other dated upload is `QiNeRPm4tsI` (P-38 v02b) on 2027-01-02T17:00Z. `ccoolnATNbw` (old P-38) has no date. **No slot clash.**
- **Processed HD:** uploadStatus processed, processingStatus succeeded, definition `hd`, 18:35.
- **Title, description, tags:** equal to `TITLE_v01.txt`, `DESCRIPTION_v01.txt` (with J6979's "a Liberty ship" sentence) and `TAGS_v01.txt` (same 10 tags; the API returns them sorted). No hand edits found. Studio's title suggestions are shown but not applied.
- **AI use Yes** (Studio altered-content Yes checked), **Not made for kids** (API and Studio), age restriction none.
- **Captions:** en-GB standard track "English (United Kingdom)", status serving, not draft (plus YouTube's own en ASR track). Default language and audio language en-GB.
- **Playlist:** in `PLPPi-oWEDYtA` at position 12.
- **Thumbnail:** single Option B: live custom thumbnail vs package files, mean pixel difference 0.16 for B against 94.5 (A) and 80.1 (C). **No test armed** (`videoCreatorExperiment` empty).
- **End screen:** Higgins Boat `FY9D-R2ORPo` upper left, Mulberry `ek9F61FVYqY` upper right, Subscribe lower centre, from 1094.666 s: unchanged from J6846/J6979. **Card:** one video card to Higgins at 15:24 (924006 ms), as J6979.

## For the Chief

1. Lane green on a complete read; listing all pass; nothing changed. No action needed before 17:00Z.
2. J6849 (launch readback and pinned comment) and J6980 (Facebook post 18:00Z) run after release as queued.
3. This PR adds this folder and a dated `laneChecks` and `hookChecks` entry for WW2:012 in `05_Analytics/scorecard/scores.json`. It is a worker reading; merge is the Chief's call.
