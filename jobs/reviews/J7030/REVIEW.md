# J7030: WW2 013 Ghost Army (`SgOLz79Yc6E`), launch-morning rival and listing check

- **Read at:** 2026-12-29T08:08Z (lane), 08:11Z (API listing & Studio `/edit`, `/copyright`, `/editor`). Release: Tue 29 Dec 2026 17:00 London = 17:00Z.
- **Runner:** Gemini (`gemini`), as a specialist worker. This is not a Chief ruling. GBP 0. Read-only: no YouTube change of any kind; no public video opened or played.
- **Files:** `rivals_2026-12-29.json` (every search page's ids and all 448 video rows: title, channel, subscribers, length, language, published time, pattern match; no descriptions). `listing_readback_2026-12-29.json` (FOH schedule, `SgOLz79Yc6E` listing, `gRPEyD3GFkg` absence check, captions, playlist, Studio end screen, info card, disclosure and thumbnail pixel match).

## Verdict

**Lane: GREEN, on a complete 7-day read.** 9 English longs (4 min+) from 1,000+ subscriber channels in 7 days counted to be safe = **1.29 a day** (7 direct Ghost Army / rubber tanks + 2 Fortitude / D-Day fake-army videos). Largest on-topic channel: 28,600 subscribers (`Osorio TV`) / 23,100 (`Unbroken Legacy`). **No on-topic 100k+ channel.** **Listing: all checks pass, nothing changed.** `SgOLz79Yc6E` (v05) is the sole upload scheduled for 29 Dec 17:00Z; superseded `gRPEyD3GFkg` (v04) is absent from the channel (not scheduled).

## Lane (Rule 2/6)

Method: `topic_wave.Client` + `QuotaLedger` (J6848 read path), read-only, never `--write`, daily cap 3,000 untouched. Searches `ghost army ww2` and `ghost army`, newest first (`order=date`), published after `2026-12-22T08:08:44Z` (full 7 days), `medium` and `long`. Both `medium` queries reached 5 pages (250 results) before `2026-12-22T08:08:44Z`, so each was continued cleanly to the exact 7-day cutoff using overlapping `publishedBefore` windows (`2026-12-22T16:05:00Z` and `2026-12-24T13:30:00Z`) until `nextPageToken` was absent (**0 pages left**):

| Search | Window | Pages (results) | More left? |
|---|---|---|---:|
| `ghost army ww2` / `medium` | 22 Dec 08:08Z – 29 Dec 08:08Z | 50 + 50 + 50 + 50 + 50, cont. 25 | no |
| `ghost army ww2` / `long` | 22 Dec 08:08Z – 29 Dec 08:08Z | 22 | no |
| `ghost army` / `medium` | 22 Dec 08:08Z – 29 Dec 08:08Z | 50 + 50 + 50 + 50 + 50, cont. 50 + 50 + 16 | no |
| `ghost army` / `long` | 22 Dec 08:08Z – 29 Dec 08:08Z | 50 + 11 | no |

**448 unique videos**, metadata read for all **448** (`missingMetadata: []`). Hidden subscriber count (4 min+): **0**. Unknown language (1k+ subs, 4 min+): **0**. Rows with missing length: 2 (`6Thej5U7C-g` Hindi 35 subs, `eacEMN4uWVM` Spanish 6 subs — both non-English and <1k). Quota: **1,719 of 3,000** units used today (1,281 remaining).

### Counted (English, 4 min+, 1,000+ subscribers, checked by hand, 9 videos = 1.29/day)

| Id | Published (UTC) | Channel | Subs | Length | Views | Title | Kind |
|---|---|---|---:|---:|---:|---|---|
| `w2fgQz2xzIA` | 12-22 09:43 | Tricked History | 13,200 | 10 min | 11 | The Fake Army That Fooled an Entire Empire | direct / WW2 fake army |
| `t9VNhQq7sPc` | 12-24 11:00 | Angel Sister | 5,150 | 6 min | 13 | The Fake Tanks That Fooled the German Army | direct |
| `q48eB4r_WO0` | 12-25 15:45 | Etched In War | 3,300 | 12 min | 22 | The Fake Army That Won D-Day | related (Fortitude / fake army) |
| `EXCD6w9oCSc` | 12-26 12:00 | Kwento sa Likod (The Story Behind) | 1,190 | 10 min | 20 | The Army That Wasn't There: How 1,100 Artists Fooled the Enemy | direct (caught by hand) |
| `N-u2TQ4Zg_4` | 12-26 16:00 | Fizz of Facts | 10,600 | 10 min | 5 | 1,100 Artists Fooled the German Army With Rubber Tanks! | direct (caught by hand) |
| `azvWO4heeu0` | 12-26 22:00 | Unbroken Legacy | 23,100 | 4 min | 35 | The Ghost Army of WW2 \| How 1,100 Soldiers Impersonated 30,000 | direct |
| `IGXC4WgVwic` | 12-27 11:44 | Turns Out | 22,900 | 13 min | 28 | This Tank Was Just Rubber and Air | direct (caught by hand) |
| `6-gXF1u92KI` | 12-28 13:20 | Unsaid Stories | 1,020 | 8 min | 4 | Patton Had a Gap in His Line. Artists Filled It With Rubber Tanks | direct (caught by hand) |
| `WTSrYJ9VwAY` | 12-28 17:00 | Osorio TV | 28,600 | 8 min | 84 | Hitler Waited Weeks for an Army That Didn't Exist (D-Day) | tangential (Fortitude, counted to be safe) |

- **Strictly Ghost Army / rubber tanks:** 7 videos = **1.00/day**; including both Fortitude / D-Day fake-army videos (`q48eB4r_WO0`, `WTSrYJ9VwAY`): 9 videos = **1.29/day**. Both are well inside the green bar (≤3.0/day).
- **100k+ rows (all 4 across 448 videos, all struck off-topic):** `KPHEuUOdFRw` (OG GTA Hub, 160,000, en, 64 min — *Ghost of Tsushima Gameplay LIVE*), `LRJmrfLPnI8` (139,000, Thai ghost folklore), `fPH37MOfmT8` (139,000, Chinese anime drama), `yL9PvsNmhXE` (133,000, Indonesian comedy/gaming). **Zero on-topic 100k+ channels.**
- **Struck by hand from the remaining English 1k+ 4 min+ rows:** manhwa/anime/fantasy (`ZMmiVceRu68` LC666 Manhwa Recap 30.4k, `-bGc6Vrn1hs` 52.1k, `w_W0mIEwUp0` 30.5k), gaming (`W-iewEku1CQ` GTA 5 4.95k, `3CLk_Po2pmg` Days Gone 4.53k, `b_GWv5LY3T0` Roblox 1.27k), chess (`Fafyc5H3TE8` 1.62k), modern US Army 2nd Cavalry Regiment Ghost Troop (`dmdroH7d-P0` VΛ MILITARY 1.3k), mislabelled non-English (`_NhvS7uJNOg` Tagalog *Hangin na Tangke?* 11.5k, `tO8LIqGnbi4` Chinese drama 2.62k), and broad WW2 listicles/quizzes (`xp7vRsVQrpw`, `RCyFigbkhGY`, `lOXmF07OTOc`, `XSHgR1f0dlk`, `1lDGAoUFo0Y`, `S6tgYEtZFNs`, `ZYu6aI6tABc`, `RRkiMt-3yT8`).
- **Non-English on-topic 1k+ rows (excluded by English rule):** `muB858NFnEA` (8.76k, Thai), `BbDZVd2vY38` (3.91k, Thai).
- **Sub-1k volume note:** 187 regex-matched 4 min+ videos came from channels under 1,000 subscribers (largest 221 subs), matching the 27 Dec observation of heavy sub-1k automated uploads with minimal views.

## Listing readback (`SgOLz79Yc6E` & `gRPEyD3GFkg`)

FOH Data API (channel `UCu94mInMFosxu3W0H6jlI6Q` confirmed) and FOH Studio on CDP 9222 under `studio-9222.lock` (single Studio tab reused, `ytcfg` channel id `UCu94mInMFosxu3W0H6jlI6Q` verified first, `/edit` hard-reloaded, `/copyright` and `/editor` checked):

- **Schedule & no slot clash:** 19 uploads on channel. `SgOLz79Yc6E` (v05, 1,444,643,793 bytes) is **Private**, scheduled for **2026-12-29T17:00:00Z** (`scheduledTimeSeconds: 1798563600`, `SCHEDULED_PUBLISHING_ACTION_SET_PUBLIC`, Studio badge `Scheduled`). Other dated Private uploads: `QiNeRPm4tsI` (2 Jan 17:00Z), `B_5aWvJpdrQ` (5 Jan 17:00Z), `bYbwBevNCek` (9 Jan 17:00Z). **No slot clash.**
- **Old v04 (`gRPEyD3GFkg`) check:** Data API `videos.list(id=gRPEyD3GFkg)` returned no item (`found: false`, not in uploads playlist, not in `PLPPi-oWEDYtA`), and Studio `/video/gRPEyD3GFkg/edit` returned *"Oops, something went wrong."* Total uploads dropped from 20 (J7285) to 19 (alongside other superseded Private uploads `yWXi2WMHj-U` and `eOd1zoUkyTM` no longer on the channel). Confirmed **not scheduled**; only `SgOLz79Yc6E` is set for 29 Dec 17:00Z.
- **Processed HD:** `uploadStatus: processed`, `processingStatus: succeeded`, `definition: hd`, `duration: PT18M56S`.
- **Title, description, tags:** Title equals exact `"The Rubber Tanks Built to Fool Germany"` (API and Studio). Description equals `DESCRIPTION_v03.txt` (J7306, sha256 `dcc57e90cc8d3205f92d4334dc503241e9acc1e9a33db6b655a518d53401fbd8`). Same 10 tags. Default language & audio language `en-GB`. Zero hand edits found.
- **Thumbnail:** Single custom Option A `RUBBER TANK` (`maxresdefault.jpg` 1280×720, sha256 `9e93c7fbe18a829409a7528a8c26aa0ec1a920036da244af571904f1f4c47518`; mean abs pixel diff at 320×180 vs local `thumb_A_v04.png` = **0.392**). **No Test & Compare armed** (`videoCreatorExperiment: {}`).
- **Captions:** `en-GB` standard track `AUieDaZ4rOoxKZcwmQfBAXwqCzygCsoXImfgc9hhiD8AMljm`, `status: serving`, `isDraft: false` (plus YouTube `en` ASR track).
- **Playlist:** `PLPPi-oWEDYtA` at position 14 (of 17 items).
- **Disclosures & copyright:** Studio `VIDEO_HAS_ALTERED_CONTENT_YES: true`, `VIDEO_MADE_FOR_KIDS_NOT_MFK: true`, `VIDEO_AGE_RESTRICTION_NONE: true`; `/copyright` reports *"No claims were found in this video / No copyrighted content was found in your video."*
- **End screen & card:** Reloaded `/editor` (`creator/get_creator_endscreens` + `creator/list_creator_info_cards`):
  - End screen `startMs: 1115958` (18:35.958–18:55.958, 20 s): Liberty Ships `K3N5lNolnPs` (upper-left `left 0.023, top 0.131`), Hobart's Funnies `vmGsNriZV4g` (lower-left `left 0.023, top 0.525`), Subscribe (right `left 0.823, top 0.330`). Both paired videos confirmed Public.
  - Info card: St Nazaire Raid `aW1cF9DPcY8` (Public) at `teaserStartMs: 963002` (16:03), teaser `"Another WW2 deception"`.

## For the Chief

1. Lane **GREEN** on a complete 7-day read (1.29/day, no 100k+ channel); listing **ALL PASS** on `SgOLz79Yc6E`; `gRPEyD3GFkg` absent / not scheduled; nothing changed. No action needed before 17:00Z.
2. Note for records: superseded Private uploads `gRPEyD3GFkg` (013 v04), `yWXi2WMHj-U` (022 v02), and `eOd1zoUkyTM` (028 v02) no longer exist on the channel (likely removed by hand in Studio by Ben, matching 26 Dec); no agent deleted anything.
3. This PR adds `jobs/reviews/J7030/` and the dated `2026-12-29` `laneChecks` entry for `WW2:013` in `05_Analytics/scorecard/scores.json`. Worker reading only; merge is the Chief's call.
