# J7252: WW2 028 B-17 Ball Turret (`bYbwBevNCek`), 48-hour rival check and move to Saturday 2 January 17:00Z

- **Read at:** `2026-12-31T09:53:12Z` (7-day window from `2026-12-24T09:53:12Z`; 14-day hook window from `2026-12-17T09:53:12Z`).
- **Active video ID:** `bYbwBevNCek` (v03, Ben passed 28 Dec; supersedes `eOd1zoUkyTM`, which is Private with `publishAt: null` and `supersededBy: bYbwBevNCek`).
- **Runner:** Gemini (`gemini`), specialist worker executing Chief claude's 31 Dec 09:50Z ruling. No public video opened or played; nothing deleted; **GBP 0**.
- **Quota:** `topic_wave.Client` + `QuotaLedger`, read-only (never `--write`, cap 3,000 unchanged). Spent **506 units** (`1813` -> `2319` / `3000` on Pacific quota day `2026-12-31`).
- **Evidence files:** `rivals_and_hook_2026-12-31.json` (every search page's ids and all 144 metadata rows using `topic_wave.ROW_KEYS` only — no descriptions — plus hand audit) and `move_readback_2026-12-31.json` (matching `ww2` `02_Video-Projects/028_B-17-Ball-Turret-Gunner/11_Upload-Package/J7252_RESCHEDULE_READBACK.json`).

## Verdict

1. **Rival check: GREEN for Saturday 2 January 2027 17:00Z (on a complete YouTube Data API read).**
   - **6 English longs (4 min+) from 1,000+ subscriber channels in 7 days = 0.86/day** (`<= 3/day`, well below `6/day`) — matching Chief claude's 09:44Z vidIQ list channel-for-channel.
   - **Zero 100,000+ English longs on the B-17 or ball turret after `2026-12-26T17:00:00Z`.** The only 100k+ English B-17 long in the 7-day window is **The American Story - US History Documentaries** (`EbXe2KLgFok`, 140,000 subs, *"B-17 Flying Fortress: Model 299, Zeitz Flak, and Dutch Mercy Drops"*, 43m01s, 1,301 views), posted `2026-12-25T12:00:18Z` — before the `2026-12-26T17:00:00Z` cutoff and over 7 days old by `2027-01-01T12:00:18Z` (>28 hours before release).
   - **Named rival (Chief 29 Dec note):** **Iron Behemoth**, `Cv3BRdH1Jtw`, *"The Scariest Seat on a B-17: Why Its Gunner Had No Room for a Parachute"*, published `2026-12-23T12:33:30Z` (7.89 days old, now outside the 7-day window), **10,800 subs** (<100k), 20m42s, **6,695 views** on 31 Dec (up from 5,871 on 29 Dec). Same machine, different question; not a 100k+ channel.
   - **14-day hook count ("folded" or "curled" into a ball):** **15 titles** in the last 14 days (7 longs >=4 min, **all from tiny <1,000-sub channels**; 8 Shorts, 7 from <1,000-sub channels plus 1 non-English-tagged 7-second Short `R9Epp_NYICw` from a 5.6k channel). Zero English 1k+ longs use our hook. Per Chief claude's 31 Dec ruling, **the title stays (title trial)**.
2. **Schedule move: COMPLETED AND READ BACK.**
   - Pre-move check verified channel `UCu94mInMFosxu3W0H6jlI6Q`, `2027-01-02T17:00:00Z` empty across all 20 FOH uploads, zero Ben hand edits on `bYbwBevNCek`, and `QiNeRPm4tsI` Private with `publishAt: null`.
   - Moved `bYbwBevNCek` `publishAt` from `2027-01-09T17:00:00Z` to **`2027-01-02T17:00:00Z`** via YouTube Data API `PUT videos?part=status` (`privacyStatus: private`, `containsSyntheticMedia: true`, all other fields preserved).
   - Verified after both **Studio CDP 9222 hard reload** (`ignoreCache: true`) and **YouTube Data API read-back (`09:56:46Z`)**: `bYbwBevNCek` is Private, Scheduled `2027-01-02T17:00:00Z`, Premiere unchecked, HD `PT13M6S`, exact title, exact 4,331-char `DESCRIPTION_v02.txt`, 10 tags, single custom thumbnail (no Test & Compare), en-GB standard captions serving, `PLPPi-oWEDYtA` pos 15, and 11:55 St Nazaire info card intact. `QiNeRPm4tsI` confirmed untouched (`Private`, `publishAt: null`).

## Search coverage (complete)

| Search | Window | Pages (ids) | Total ids | More left? | Empty page? |
|---|---|---|---:|---|---|
| `b-17 ball turret` / `medium` | 7 days (from `2026-12-24T09:53:12Z`) | 50 + 43 | 93 | no | no |
| `b-17 ball turret` / `long` | 7 days (from `2026-12-24T09:53:12Z`) | 18 | 18 | no | no |
| `ball turret curled` / `any` | 14 days (from `2026-12-17T09:53:12Z`) | 36 | 36 | no | no |
| `ball turret folded` / `any` | 14 days (from `2026-12-17T09:53:12Z`) | 10 | 10 | no | no |

- **7-day rival pool:** 111 unique IDs; 111/111 metadata fetched; **0 missing fields**, **0 unknown language**, **0 hidden subscriber counts**. (100 `en`, 11 `other`; 103 from `<1,000`-sub channels, 8 from `1,000+`-sub channels.)

## Counted 7-day English 1,000+ longs (6 total = 0.86/day)

| ID | Published (UTC) | Channel | Subs | Length | Views | Kind | Title |
|---|---|---|---:|---:|---:|---|---|
| `EbXe2KLgFok` | `2026-12-25T12:00:18Z` | The American Story - US History Documentaries | 140,000 | 43m01s | 1,301 | general B-17 (100k+, before 26 Dec 17:00Z cutoff; expires 1 Jan 12:00Z) | B-17 Flying Fortress: Model 299, Zeitz Flak, and Dutch Mercy Drops |
| `3_XJNTisKN0` | `2026-12-27T17:57:54Z` | AniExp | 3,690 | 10m51s | 59 | direct (Alan Magee) | The B 17 Gunner Who Fell 20,000 Feet From the Sky and Lived |
| `sP9S89naXJM` | `2026-12-26T15:09:07Z` | Plane Command | 3,280 | 24m36s | 225 | direct (Alan Magee) | What B-17 Crews Really Endured: Alan Maggi Fell 20,000 Feet With No Parachute |
| `k7T7Ztbe8nc` | `2026-12-29T12:29:18Z` | The Navy Way | 2,670 | 8m03s | 1,606 | direct (ball turret) | This is How a Gunner EAT & WORK in a Ball Turret at -45° |
| `HzfIHI8pjEM` | `2026-12-30T19:00:19Z` | Lost Reels | 1,820 | 14m12s | 112 | direct (B-17 crew) | Every B-17 Seat Ranked, Safest to Deadliest (Real 1943 Color) |
| `K8t4LyECbNU` | `2026-12-28T21:39:50Z` | WW2 Uncut | 1,570 | 13m38s | 72 | tangential (B-17) | Two B-17s Crashed in Mid-Air and Kept Flying |

**Excluded non-English 1k+ 7-day rows (2, verified non-English by metadata and title):**
- `E_TkObt2esk` (`2026-12-30T15:31:41Z`, BEBAS MAIDO, 1,220 subs, Indonesian): *SERANGAN JET ME-262: B-17 Skyway Chariot Terbakar di Langit Jerman!*
- `xdBI5CEu380` (`2026-12-30T01:00:35Z`, Frente de Combate, 1,080 subs, Spanish): *EL ARTILLERO QUE CAYÓ CON LA COLA DE UN B-17*

**Named rival outside 7-day window (Chief 29 Dec note):**
- `Cv3BRdH1Jtw` (`2026-12-23T12:33:30Z`, Iron Behemoth, 10,800 subs, 20m42s, 6,695 views on 31 Dec): *The Scariest Seat on a B-17: Why Its Gunner Had No Room for a Parachute*

## 14-day hook check: folded / curled into a ball (15 titles; 0 English 1k+ longs)

Across all 143 unique `<=14d` videos returned by the 7-day rival search and the 14-day `ball turret curled` / `ball turret folded` queries, **15 titles** use the folded/curled-into-a-ball hook (14 explicit `folded`/`curled` + 1 `"Ride Inside a Ball"` `Nse88f_DKzk`; plain `"in a ball turret"` titles excluded):
- **7 longs (`>=4 min`), all from tiny `<1,000`-sub channels:** `SSFzoq035ms` (211 subs), `QxdT44gSTPM` (1 sub), `Dy3tTl8OLuw` (513 subs), `P8tEJNhBZ74` (2 subs), `epEySc7Rznc` (0 subs), `ku3hU9u86UE` (0 subs), `ayjgVC7p7YM` (11 subs, B-24).
- **8 Shorts (`<4 min`):** 7 from `<1,000`-sub channels (`XPErzMomqQY`, `1bG8tHaBze0`, `uMHUxUkT2II`, `gNtQGhhw0-w`, `NYKROex5rMk`, `bc42yU-5Rmo`, `Nse88f_DKzk`) + 1 non-English-tagged 7-second Short (`R9Epp_NYICw`, 5,630 subs).
- **Title decision:** Title stays unchanged (`The Turret Built to Fold a Gunner Into a Ball`) per title trial and Chief claude's 31 Dec ruling.

## Live FOH schedule read-back (2026-12-31T09:56:46Z, 20 uploads)

| Video ID | Film | Privacy | `publishAt` (UTC) | Title |
|---|---|---|---|---|
| `bYbwBevNCek` | 028 | private | `2027-01-02T17:00:00Z` | The Turret Built to Fold a Gunner Into a Ball |
| `B_5aWvJpdrQ` | 022 | private | `2027-01-05T17:00:00Z` | The Battleship Built to Win a Gun Battle |
| `hOJWYgeuKvY` | 024 | private | `2027-01-16T17:00:00Z` | The Fighter Built Around a 37mm Cannon |

- `QiNeRPm4tsI` (019 P-38): verified `private`, `publishAt: null` in both Data API and Studio 9222 hard reload (untouched).
- Saturday 9 January 17:00Z is now empty for P-38 if clear by then.
- Launch-morning check is `J7253` on Saturday 2 January.

## For the Chief

- This OWB PR adds `jobs/reviews/J7252/` and appends the complete YouTube Data API `laneChecks` and `hookChecks` entries for `WW2:028` in `05_Analytics/scorecard/scores.json`.
- Companion `ww2` PR updates `UPLOADS.json`, `028_B-17-Ball-Turret-Gunner/status.json` (`air: 2027-01-02`), and adds `11_Upload-Package/J7252_RESCHEDULE_READBACK.json`.
