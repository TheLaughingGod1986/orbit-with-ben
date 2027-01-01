# J7540: FOH February round, 90-day wave counts (finished 1 Jan 2027)

Worker: claudecode (Mini), continuing gemini's branch (part 1, `WW2:idea-fw190`, 31 Dec).
Film 007 was left out on the Chief's 31 Dec ruling, so there are four subjects.
Rule: English videos, 4 min or longer, 30,000+ views, published in the last 90 days, and only ones that are really about the subject. `small` means the channel has under 25,000 subscribers.
The wave is shown on the scorecard and adds no points. Cost: GBP 0.

## Quota
- 31 Dec: fw190, 506 units (gemini; see PROGRESS.md).
- 1 Jan, Pacific day 2027-01-01, starting from 0: p-40 and mig 15 on their reviewed configs, then willow run as an exploratory read. **1,922 / 3,000 units used.** The 3,000-unit guard held.
- The willow run row's phrase is `willow run b-24`, but its reviewed `topicResearch.phrases` is still `["willow run"]`, so the tool refuses a reviewed run. I ran an exploratory read with both phrases (`willow run b-24` and `willow run`), the row's reviewed pattern, and `--gap-phrase "willow run b-24"`. Done on the Chief FIX of 1 Jan: `willow run b-24` is now in that row's `topicResearch.phrases`.
- Every wave search still had a continuation page (`hasMore`), so the tool left coverage incomplete and wrote nothing itself. The values below come from my hand check of the saved reads and were entered in `scores.json` by hand. The raw evidence is in the JSON/MD files in this folder.

## Results written to `05_Analytics/scorecard/scores.json` (`wave`)

| row | at | hits | views | small |
|---|---|---|---|---|
| WW2:idea-fw190 | 2026-12-31 | 7 | 949,468 | 7 |
| WW2:idea-p40 | 2027-01-01 | 8 | 1,037,465 | 5 |
| WW2:idea-mig15 | 2027-01-01 | 5 | 579,608 | 2 |
| WW2:idea-willowrun | 2027-01-01 | 3 | 414,520 | 3 |

### fw190
I kept gemini's hand check as it was: 7 hits. The two War Thunder videos are struck, and the plural "Fw 190s" miss (`fQjmWHYdqwY`) is recovered. The DroneScapes multi-subject compilation and the untitled Faber video were left out. Details are in PROGRESS.md.

### p-40 (`WW2-idea-p40_2027-01-01.*`)
Counted (8): 80CeHDmiyWo (P-40 firing its guns, warbird foundation, 22.6k subs), PM9gCbI5hFc, LnDfolp65n4 (Ivan's History), SshNjJQ3pXs (Showtime112, Horn Island), T9KpBUnaWT0 (Palm Sunday Massacre), Dl2MVeJw-zQ, 53dTpsZbpck. I also added **48ehfxOZB3U** (Showtime112, "Surprise at Lae: How 75 Squadron Smashed a Zero Base", 211,131 views). The pattern missed it, but 75 Squadron RAAF flew Kittyhawks, and the 31 Dec lane check already named it as a video about this aircraft.
Struck: n9xKSqSiZTo (SpruesNBrews Scale Modeling, a P-40B model build).
Left out as unconfirmed: c_pMVqxFOIU (Dark Seas, "32 Fighters On Deck and Not One Could Take Off", 88,146 views). The title does not name the P-40.

### mig 15 (`WW2-idea-mig15_2027-01-01.*`)
Counted (5): qiWLq3ZexdY (Command T flies a MiG-15), OcDevxoPJrc (MiG Alley 1953), 6nU1IUV3Aqw (captured Yak-23 and MiG-15 film), 9_Ew1WX8SrA (the No Kum-sok defection and the USAF tests), bzMIqlVWu0U (MiG-15 vs Corsair).
Struck: -OYzu9e_ceA (DCS simulator), X4JTo1x1mIs (IL-2 VR game), uGwTu9L3NyY (Eduard model kit). Also struck: WDxTSCpztQw (DroneScapes Cold War compilation where MiG Alley is one of five subjects; same ruling as the fw190 compilation).
Unmatched videos in the window: all are about other MiG types or are general jet videos, or are not in English. None were added.

### willow run b-24 (`WW2-idea-willowrun_2027-01-01.*`)
Counted (3): 6u7LOreMVso (Wartime Machine Archives, Ford's Willow Run and B-24 mass production, 59,845 views). I also added **eDFAE_g42I0** (After the Smokestacks, "Why America Tore Down Ford's HUGE Bomber Factory But Left the Floor", 63,368 views, 459 subs). The pattern missed it, but Ford's bomber factory is Willow Run.
Counted on Chief FIX (1 Jan, CHIEF_RULING_2027-01-01.md): **WFLtDYAriCE** (Mr. WWII, "German POWs Laughed At American Factories—Then They Saw This Michigan Plant!", 291,307 views, 1,430 subs). The title does not name Willow Run, but the public description does: "A B-24 Liberator rolls out of Ford's Willow Run bomber plant in Michigan." English, 13.1 minutes, 58.6 days old, so it meets the wave rule and is about the subject. Row is now 3 hits / 414,520 views (59,845 + 63,368 + 291,307) / 3 small; all three channels are under 25,000 subscribers, so scorecard.py reads it as strong. "willow run b-24" is added to topicResearch.phrases beside "willow run", so a later reviewed run of that phrase is not refused.
Also left out: hg9cPdSEPzo (a 1942 war-worker trailer camp; the title does not name Willow Run), VDA9oK1bu94 (the B-24 in combat, not the factory), two DroneScapes bomber compilations, and two Talking Tom game videos.

## Pattern fixes to consider (Chief)
- fw190: add `s?` so "Fw 190s" is matched.
- willowrun: match "Ford's ... bomber factory" (`ford'?s?.{0,30}bomber`). (`willow run b-24` is now in `phrases`, per the Chief FIX.)

## Checks
`pytest scripts/test_scorecard.py scripts/test_topic_wave.py`: 139 passed. `scripts/scorecard.py` runs.
