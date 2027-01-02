# J7253: WW2 028 B-17 Ball Turret (`bYbwBevNCek`), launch-morning rival and listing check

- **Read at:** `2027-01-02T08:09:58Z` (7-day rival window from `2026-12-26T08:09:58Z`; 14-day hook window from `2026-12-19T08:09:58Z`; red big-channel cutoff `2026-12-26T17:00:00Z`), `2027-01-02T08:11:39Z` (FOH Data API), `2027-01-02T08:11:51Z` / `2027-01-02T08:13:17Z` (FOH Studio CDP 9222 hard reload).
- **Active video ID:** `bYbwBevNCek` (`v03`, Private, scheduled `2027-01-02T17:00:00Z`; `UPLOADS.json` marks `eOd1zoUkyTM` as `supersededBy: bYbwBevNCek` with `publishAt: null`, and Data API lookup confirms `eOd1zoUkyTM` is absent/unscheduled).
- **Runner:** Gemini (`gemini`), specialist worker (not a Chief ruling; merge is the Chief's call). Read-only: no YouTube change of any kind; no public video opened or played; nothing deleted; **GBP 0**.
- **Quota:** `topic_wave.Client` + `QuotaLedger`, read-only (never `--write`, cap 3,000 unchanged). Spent **506 units** (`0` -> `506` / `3000` on Pacific quota day `2027-01-02`).
- **Evidence files:** `rivals_and_hook_2027-01-02.json` (every search page's IDs and all 117 7-day rows + 48 hook-query rows using `topic_wave.ROW_KEYS` only — no descriptions — plus hand audit) and `listing_readback_2027-01-02.json` (FOH Data API + Studio CDP 9222 hard-reload listing, captions, thumbnail diff, schedule, and end screen).

## Verdict

1. **Lane: GREEN, on a complete YouTube Data API read.**
   - **6 English longs (4 min+) from 1,000+ subscriber channels in 7 days = 0.86/day** (`<= 3/day`, well below the `6/day` red bar). Count includes `1Z1az502nH4` (*4 Miles Down: The Impossible True Story of Alan Mage*, All Things HISTORY, 1,130 subs) rescued by hand despite the regex missing `"Alan Mage"`.
   - **Zero 100,000+ channel English longs in the 7-day window or since `2026-12-26T17:00:00Z`.** Largest channel in the entire 7-day pool is `AniExp` at **3,690 subscribers**. The prior 140k documentary (`EbXe2KLgFok`, The American Story, `2026-12-25T12:00:18Z`) has aged out of the 7-day window (`7.84d` old), and `Cv3BRdH1Jtw` (Iron Behemoth, 10.8k, `2026-12-23T12:33:30Z`) is `9.82d` old.
   - **14-day hook count ("a man folded or curled into the ball"):** **13 explicit `folded`/`curled` titles** in the last 14 days (7 longs >=4 min, **all from tiny `<1,000`-sub channels**, max 515 subs; 6 Shorts, 5 from `<1,000`-sub channels plus 1 non-English-tagged 7-second Short `R9Epp_NYICw` from a 5,630-sub channel). **Zero English 1,000+ longs use our hook.** Title stays unchanged per title trial and Chief claude's 31 Dec ruling.
2. **Listing readback (Data API + FOH Studio CDP 9222 hard reload): ALL CHECKS PASS.**
   - Nothing changed on YouTube; **Saturday 2 January 2027 17:00Z stands.**

## Search coverage (complete)

| Search | Window | Pages (IDs) | Total IDs | More left? | Empty page? |
|---|---|---|---:|---|---|
| `b-17 ball turret` / `medium` | 7 days (from `2026-12-26T08:09:58Z`) | 50 + 46 | 96 | no | no |
| `b-17 ball turret` / `long` | 7 days (from `2026-12-26T08:09:58Z`) | 21 | 21 | no | no |
| `ball turret curled` / `any` | 14 days (from `2026-12-19T08:09:58Z`) | 41 | 41 | no | no |
| `ball turret folded` / `any` | 14 days (from `2026-12-19T08:09:58Z`) | 8 | 8 | no | no |

- **7-day rival pool:** 117 unique IDs; 117/117 metadata fetched; **0 missing fields**, **0 unknown language**, **0 hidden subscriber counts**. (108 `en`, 9 `other`; 9 from `1,000+`-sub channels, 108 from `<1,000`-sub channels.)

## Counted 7-day English 1,000+ longs (6 total = 0.86/day)

| ID | Published (UTC) | Channel | Subs | Length | Views | Kind | Title |
|---|---|---|---:|---:|---:|---|---|
| `3_XJNTisKN0` | `2026-12-27T17:57:54Z` | AniExp | 3,690 | 10m51s | 62 | direct (Alan Magee) | The B 17 Gunner Who Fell 20,000 Feet From the Sky and Lived |
| `sP9S89naXJM` | `2026-12-26T15:09:07Z` | Plane Command | 3,280 | 24m36s | 226 | direct (Alan Magee) | What B-17 Crews Really Endured: Alan Maggi Fell 20,000 Feet With No Parachute |
| `k7T7Ztbe8nc` | `2026-12-29T12:29:18Z` | The Navy Way | 2,670 | 8m03s | 1,788 | direct (ball turret) | This is How a Gunner EAT & WORK in a Ball Turret at -45° |
| `HzfIHI8pjEM` | `2026-12-30T19:00:19Z` | Lost Reels | 1,940 | 14m12s | 224 | direct (B-17 crew) | Every B-17 Seat Ranked, Safest to Deadliest (Real 1943 Color) |
| `epCcJVEXn98` | `2026-12-31T20:25:01Z` | Isaac's War Machines | 1,570 | 13m38s | 261 | direct (ball turret; new since J7252) | Why I’d Never Sit in a B-17 Ball Turret |
| `1Z1az502nH4` | `2026-12-27T13:00:29Z` | All Things HISTORY | 1,130 | 9m50s | 5,317 | direct (Alan Magee; hand-rescued) | 4 Miles Down: The Impossible True Story of Alan Mage |

**Excluded non-English 1,000+ 7-day rows (3, verified non-English by API metadata and title):**
- `E_TkObt2esk` (`2026-12-30T15:31:41Z`, BEBAS MAIDO, 1,220 subs, Indonesian): *SERANGAN JET ME-262: B-17 Skyway Chariot Terbakar di Langit Jerman!*
- `Vxp4unxdt9I` (`2026-12-28T12:53:39Z`, Техника и Экипировка, 1,190 subs, Russian): *Почему стрелок воевал лёжа в стеклянном шаре при −50 °C?*
- `xdBI5CEu380` (`2026-12-30T01:00:35Z`, Frente de Combate, 1,080 subs, Spanish): *EL ARTILLERO QUE CAYÓ CON LA COLA DE UN B-17*

## 14-day hook check: folded / curled into a ball (13 titles; 0 English 1k+ longs)

Across all 154 unique IDs in the 7-day rival + 14-day `ball turret curled` / `ball turret folded` pools, **13 titles** in the last 14 days explicitly use the folded/curled-into-a-ball hook (excluding plain `"inside a ball turret"` / `"cramped"` titles):
- **7 longs (`>=4 min`), all from `<1,000`-sub channels:** `Dy3tTl8OLuw` (515 subs), `SSFzoq035ms` (213 subs), `pVEeNulXtac` (185 subs, new 31 Dec), `P8tEJNhBZ74` (5 subs), `QxdT44gSTPM` (1 sub), `epEySc7Rznc` (0 subs), `ku3hU9u86UE` (0 subs).
- **6 Shorts (`<4 min`):** 5 from `<1,000`-sub channels (`gNtQGhhw0-w` 167, `1bG8tHaBze0` 53, `uMHUxUkT2II` 38, `quAZLIEYE8U` 27 [new 1 Jan], `XPErzMomqQY` 21) + 1 non-English-tagged 7-second Short (`R9Epp_NYICw`, CLARA, 5,630 subs, `lang=other`, *He Fought Curled In A Steel Ball! 😱 #shorts*).
- **Title decision:** Title stays unchanged (`The Turret Built to Fold a Gunner Into a Ball`) per title trial and Chief claude's 31 Dec ruling.

## Listing readback (`bYbwBevNCek`)

Confirmed channel ID **`UCu94mInMFosxu3W0H6jlI6Q`** first in both YouTube Data API (`channels.list?mine=true`) and FOH Studio CDP 9222 (`ytcfg.data_.CHANNEL_ID`), with edit page hard-reloaded (`ignoreCache: true`):

- **Schedule & slot check (23 FOH uploads):** `bYbwBevNCek` is `private`, scheduled **`2027-01-02T17:00:00Z`** (Studio `Visibility: Scheduled`, `scheduledTimeSeconds: 1798909200`, `SCHEDULED_PUBLISHING_ACTION_SET_PUBLIC`, `SCHEDULED_PUBLISHING_STATUS_SCHEDULED`). Next scheduled slot is `B_5aWvJpdrQ` on `2027-01-05T17:00:00Z`. **Zero slot clashes.** Superseded `eOd1zoUkyTM` is unscheduled/absent.
- **Processed HD:** `uploadStatus: processed`, `processingStatus: succeeded`, `definition: hd`, `PT13M6S`; Studio `statusSd: RESOLUTION_STATUS_DONE`, `statusHd: RESOLUTION_STATUS_DONE`.
- **Title, description, tags:** Exact match to `TITLE_v01.txt` (`The Turret Built to Fold a Gunner Into a Ball`), exact 4,331-char match to `DESCRIPTION_v02.txt`, exact 10-tag set match to `PACKAGE_MANIFEST_v03.json`. Zero hand edits found.
- **Disclosures & claims:** Studio `VIDEO_HAS_ALTERED_CONTENT_YES: true`, `VIDEO_MADE_FOR_KIDS_NOT_MFK: true` (API `madeForKids: false`, `selfDeclaredMadeForKids: false`), `VIDEO_AGE_RESTRICTION_NONE: true`, 0 copyright claims (`videoHasThirdPartyClaim: false`, `videoHasCommercialBlock: false`).
- **Captions:** `en-GB` standard track (`AUieDaYSF4yeZOWaZjTSBPQAuYE8FpVXx3HuCF0kv7DoFYT4`), `status: serving`, `isDraft: false` (+ YouTube `en` ASR track `serving`; `contentDetails.caption: "true"`, `defaultLanguage: en-GB`, `defaultAudioLanguage: en-GB`).
- **Playlist:** `PLPPi-oWEDYtA` position 15 of 24.
- **Thumbnail:** Single custom thumbnail Option A v02 (`028_J7040_A_v02.png`, 1280×720): live `maxresdefault.jpg` SHA `cc1363a19384294e0adfaa49e6cd828153ce1c34121d92e0e4ba82e289a5187e` (unchanged from J7309), mean abs RGB diff `[1.268, 1.063, 1.576]` (overall `1.302` px, JPEG compression only). **No Test & Compare armed** (`videoCreatorExperiment: {}`, `hasTestRunning: false`).
- **End screen (Studio `get_creator_endscreens`):** `CREATOR_ENTITY_STATUS_OK`, `startMs: 765083` (`12:45.083`), `durationMs: 20000` (to `13:05.083`): Dive Bomber `YR4Hbvg5-iw` (upper-left `0.023, 0.131`), Mosquito `9YeKm3e2xto` (mid-left `0.023, 0.525`), and Subscribe (lower-right `0.823, 0.549`) — exact match to J7480 / `UPLOADS.json`.

## For the Chief

1. Lane **GREEN** on a complete read; all listing checks pass; nothing changed. No action needed before Saturday 2 January 17:00Z launch.
2. This PR adds `jobs/reviews/J7253/` and appends dated `2027-01-02` `laneChecks` and `hookChecks` entries for `WW2:028` in `05_Analytics/scorecard/scores.json`. Worker reading only; merge is the Chief's call.
