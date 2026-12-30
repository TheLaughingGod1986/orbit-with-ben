# J7034: WW2 022 Yamato (`B_5aWvJpdrQ`), 7-day rival check

- **Read at:** `2026-12-30T08:43:39Z` (7-day window from `2026-12-23T08:43:39Z`).
- **Active video ID:** `B_5aWvJpdrQ` (v03b, Private, scheduled `2027-01-05T17:00:00Z` per `ww2/00_Brand/Channel-Setup/social/UPLOADS.json`; supersedes `yWXi2WMHj-U`, which is Private with `publishAt: null` and `supersededBy: B_5aWvJpdrQ`).
- **Runner:** Gemini (`gemini`), specialist worker. Not a Chief ruling. Read-only; zero YouTube changes; no public video opened or played. **GBP 0.**
- **Quota:** `topic_wave.Client` + `QuotaLedger`, read-only (never `--write`). Spent **814 units** (`510` -> `1324` / `3000` on Pacific quota day `2026-12-30`, shared with Betelgeuse J7035's 510 units).
- **Evidence file:** `jobs/reviews/J7034/rivals_2026-12-30.json` (all search pages, all 350 metadata rows using `topic_wave.ROW_KEYS` only — no descriptions — plus hand classifications).

## Verdict

**Conservative lane: RED (parked for the elected Chief, zero YouTube changes).**

- **Conservative count (all 1k+ English WW2 documentaries on Yamato, Samar, or multi-ship Pacific/battleship sets, matching Chief's 28 Dec inclusion standard):** **24 longs in 7 days = 3.43/day** (amber on rate) with **1 borderline 100k+ channel** (`aLie15u-uuc`, **Dark Seas**, 468,000 subs, published `2026-12-28T17:00:00Z`, 22m50s, 27,308 views: *"The Dying Destroyer That Bluffed 23 Japanese Warships"* — USS *Johnston* / Battle off Samar against Admiral Kurita's 23-warship *Yamato* Center Force; returned by the `yamato battleship` query, though *Yamato* is not named in the title). Because a worker must not unilaterally dismiss a 468k WW2 Pacific naval documentary returned by the topic query, this read records **RED** with `bigChannelUntil: 2027-01-04` and parks for Chief ruling.
- **Key timing note for Chief:** Even if `aLie15u-uuc` is counted, its 7-day window expires **`2027-01-04T17:00:00Z`**, which is **24 hours before** the scheduled `2027-01-05T17:00:00Z` release.
- **If Chief rules `aLie15u-uuc` off-topic (USS *Johnston* / destroyer focus rather than Yamato):** **23 longs in 7 days = 3.29/day**, `bigChannel: false` -> **AMBER** (within 5/6 near-score range, 3–6/day).
- **Direct Yamato only (excluding Samar-focused and multi-ship compilations):** **15 longs in 7 days = 2.14/day** -> **GREEN** (or **18 = 2.57/day** if including the 3 Samar documentaries naming Yamato in the title).

## Search coverage (complete for 1k+ rivals)

Query: `yamato battleship` (reviewed `WW2:022` `topicResearch.phrases`), `order=date`, `maxResults=50`, `publishedAfter=2026-12-23T08:43:39Z`, `medium` and `long`, every continuation page read until `nextPageToken` absent:

| Search | Pages (ids) | Total ids | More left? | Empty page? |
|---|---|---:|---|---|
| `yamato battleship` / `medium` | 50 + 50 + 50 + 50 + 33 | 233 | no | no |
| `yamato battleship` / `long` | 50 + 50 + 17 | 117 | no | no |

- **Unique IDs:** 350; **metadata fetched:** 350; **missing IDs:** 0.
- **Language & subscriber metadata:** 227 `en`, 123 `other`, **0 `unknown` language**, **0 hidden subscriber counts**. Complete API coverage for this query is not proof of exhaustive YouTube indexing; language follows declared metadata (every `other`-language 1k+ row — 46 rows — was also checked by title and confirmed non-English).
- **Single missing-field row (no impact on 1k+ count):** `OtAZU0MbJ6g` (*"50+ Planes Couldn't Find Yamato"*, `Redraw Lab`, **4 subscribers**, `lang=en`) returned `missing: ["length"]` (`seconds=0`, likely upcoming premiere/stream). At 4 subscribers it cannot affect the 1,000+ count.
- **Regex note:** The saved `topicResearch.pattern` matched 23 of the 54 English 1k+ rows (16 of which were gaming/anime off-topic) and missed 17 real WW2 Yamato/Samar/battleship documentaries (including VEIN Material's 479k-view breakout `H3Cuq1iRqY8` and Dark Seas `aLie15u-uuc`). All 54 English 1k+ rows were therefore audited by hand.

## Counted English 1k+ longs (24 conservative; 23 ex-Dark Seas; 15 direct Yamato)

| ID | Published (UTC) | Channel | Subs | Length | Views | Kind | Title |
|---|---|---|---:|---:|---:|---|---|
| `aLie15u-uuc` | 2026-12-28T17:00 | Dark Seas | 468,000 | 22m50s | 27,308 | samar_borderline_100k | The Dying Destroyer That Bluffed 23 Japanese Warships |
| `xzNU8mOl71I` | 2026-12-25T17:30 | Easy Documentary | 74,200 | 203m12s | 78,049 | tangential | Naval Legends: The Greatest Battles Ever Fought at Sea - Full Documentary |
| `H3Cuq1iRqY8` | 2026-12-25T22:00 | VEIN Material | 33,600 | 32m29s | 478,906 | direct | Yamato's Armor Stopped the Shell but Still Snapped in Half |
| `xc9_wvGuwcs` | 2026-12-23T13:53 | CHRONOS WAR | 20,600 | 7m31s | 213 | direct | YAMATO: The Largest Battleship Ever Built |
| `ne5J1EBX0c0` | 2026-12-28T20:07 | Two Sides of War | 10,100 | 30m01s | 192 | samar | How a U.S. Destroyer Forced Yamato to Turn Away / Battle off Samar |
| `Rtq8R52RXAU` | 2026-12-25T04:20 | Grand Archive Studios | 7,690 | 345m18s | 1,825 | tangential | LIVE: Greatest Naval Battles of the Pacific War / WWII History Marathon |
| `rU5zwSN8-dU` | 2026-12-29T23:30 | military respect classified | 6,260 | 15m00s | 17 | direct | How America Knew Yamato’s Last Mission Before Her Crew Did / WWII Documentary |
| `qEiYOqIdSos` | 2026-12-27T19:50 | Hadalogy | 5,940 | 10m58s | 1,680 | tangential | BISMARCK, HOOD, YAMATO, ARIZONA: How 8 Giant Battleships Went Down.  Full Animation |
| `9Av_VrxyoU0` | 2026-12-25T14:14 | The Grey Dispatch | 3,400 | 34m18s | 1,879 | direct | What Yamato's Survivors Told the Americans About the Worst Afternoon of Their Lives |
| `z3GtD8d04vo` | 2026-12-29T03:20 | สมรภูมิลับ WWII | 3,260 | 33m04s | 6 | samar | Why Did Yamato Turn Away? 13 Small Ships off Samar, 1944 |
| `OSmKXqyMlvM` | 2026-12-27T13:00 | VICTUS | 2,360 | 16m01s | 415 | direct | Inside the Largest Warship in History: How 3,300 Sailors Lived Aboard the Yamato |
| `FwrcnykIv_Y` | 2026-12-28T09:30 | Infinity Clips | 2,170 | 7m35s | 2 | direct | Japan Thought the Yamato Was Unsinkable / Infinity Clips |
| `sJ35wo2LT7U` | 2026-12-28T23:16 | Kleos | 2,160 | 18m47s | 361 | direct | How Japan Lost the World's Biggest Battleship / 3D Animation |
| `RkdHtUOWq6A` | 2026-12-26T14:48 | Known Sequence | 2,140 | 18m40s | 92,399 | direct | This Battleship Has Been Upside Down on Its Own Guns for 80 Years |
| `Sn4y4U57bVI` | 2026-12-23T19:00 | Naval Cutaway | 1,960 | 14m49s | 107,688 | direct | How an 18.1-Inch Battleship Gun Turret Works (Yamato) |
| `JABCq3PJrzE` | 2026-12-23T17:00 | PACIFIC WAR CHRONICLES | 1,720 | 109m46s | 315 | samar | The Battle off Samar Through Japanese Eyes: "We Thought They Were Fleet Carriers" |
| `J7DEhom59Ls` | 2026-12-25T17:00 | PACIFIC WAR CHRONICLES | 1,720 | 152m13s | 1,156 | direct | The U.S. Navy Knew Yamato's Mission Before Her Crew — But Told a Submarine Not to Fire |
| `DqZU2xQtk-8` | 2026-12-29T17:30 | War Lens | 1,690 | 14m52s | 1 | direct | YAMATO: The Biggest Battleship Ever Built — The Untold Story of Its Final Mission |
| `Krzag9Hom14` | 2026-12-23T14:14 | Warfront Stories | 1,390 | 29m19s | 50 | direct | Japan Called Yamato Unsinkable. Then American Planes Filled the Sky |
| `Q0dxZV_xMYs` | 2026-12-27T12:43 | Historywide USA | 1,340 | 15m41s | 738 | tangential | Every Major Type of Japanese Battleship Explained |
| `Q2K8IhETToo` | 2026-12-25T01:46 | War Chronicle X | 1,150 | 23m29s | 114,624 | direct | Inside YAMATO — The World’s Largest Battleship, Deck by Deck |
| `G_rzj1eWlDU` | 2026-12-23T22:13 | Space seeelp storie | 1,140 | 29m40s | 183 | direct | YAMATO—THE LARGEST BATTLESHIP IN HISTORY. HOW DID 3,300 PEOPLE LIVE ON BOARD? |
| `i_-uiT9mwrE` | 2026-12-26T14:53 | GLOBAL FRONTLINES 3D | 1,110 | 11m25s | 14 | samar | The Tiny Ship That Charged Yamato |
| `Eo8k37zMhJQ` | 2026-12-28T21:13 | BEYOUND THE MAP | 1,040 | 13m07s | 1 | direct | Yamato: The Largest Battleship Ever Built / Sunk in 2 Hours |

## Active wave & angle notes

- **Strong recent viewer demand:** Four small/mid English channels broke 90k+ views on Yamato in the last 7 days: `H3Cuq1iRqY8` (VEIN Material, 33.6k subs, **478,906 views**), `Q2K8IhETToo` (War Chronicle X, 1.15k subs, **114,624 views**), `Sn4y4U57bVI` (Naval Cutaway, 1.96k subs, **107,688 views**), and `RkdHtUOWq6A` (Known Sequence, 2.14k subs, **92,399 views**).
- **Angle crowding:** Zero 1k+ channels use our title's exact gun-battle angle (*"The Battleship Built to Win a Gun Battle"*). Only tiny under-100-sub channels (`qRDifdgP2t4` 2 subs, `x03VE7-5AgI` 1 sub, `ZIbSPUzBrV8` 72 subs) touch the 'never fought a battleship / fought ships only once' framing.

## Struck off-topic English 1k+ rows (30 total, all checked by hand)

- **100k+ off-topic (3):** `MB4BMS1wjr0` (Grim Reapers, 468k — *Sea Power* game + Godzilla + Anime Yamato), `AGrwV_sqh3I` (Grim Reapers, 468k — Anime Yamato vs Godzilla/Ghidorah monster battle), `gm6-kM396pk` (Epiic SoNiickzZ, 164k — *Sea Power: Mods* 2050's Anime Super-Yamato). *(Also 1 non-English 100k+ row: `AsRiOpjRjho`, 科学火箭叔, 229k, Chinese general battleship gun physics.)*
- **Video games & game reactions (20):** `lV_6M8Zastc` (92.7k, *Modern Warships*), `RAkyWic08ns` (46.4k, *World of Warships/Tanks* reaction), `IpTLupaIKyU` (45.8k, *Star Trek* USS Yamato), `fhc2m6USC44` (40.8k, *War on the Sea* vs fictional *Kremlin*), `h1ezXdvr8dY` (27.9k, *Modern Warships*), `O8gb8h_ovA8` / `17qw0GxLYbE` / `kdJjW2-McSU` / `V828nA9T7_w` / `ymyjdY1eGx4` (10.8k, 5× *Modern Warships*), `HEvLHwmFgsw` (9.75k, *Modern Warships*), `JR9VDGmIZxU` (4.53k, *World of Warships*), `qlwNmcYQJ4k` / `bGeqBYybQJ0` (3.77k, 2× *Modern Warships*), `mW0syighEEM` (2.52k, *Modern Warships*), `da4n4l-X83c` (2.14k, *Modern Warships*), `DyH_FMSJ3cM` / `8zr8rqA2GtA` (1.43k, 2× *Modern Warships*), `Kjy0HFCUXiI` (1.43k, *World of Warships*), `WymvCwSqZy0` (1.03k, *Super Robot Wars V* live).
- **Anime / sci-fi (2):** `NdgVXUxj8rs` (2.95k), `y7XUVTa2b4o` (2.02k) — *Space Battleship Yamato*.
- **Japanese-language off-topic mis-tagged `en` (3):** `6WwKoKAzzcY` (59.7k, sci-fi AI space battleship), `CtCOBGTOodk` (54.4k, fictional *New Battleship Yamato 2030*), `_1w-dnC3LVA` (3.07k, Hiroshima restaurant gourmet vlog).
- **Unrelated ship / non-battleship (2):** `4JYgXX186Is` (6.23k, USS *Washington* sinking *Kirishima* at Guadalcanal, not *Yamato*), `_Jb-c6CDUBQ` (1.97k, *"Matt Black Yamato"*).

## For the Chief

1. **Rule on `aLie15u-uuc` (Dark Seas, 468k, 28 Dec 17:00Z, *"The Dying Destroyer That Bluffed 23 Japanese Warships"*):** if kept as a tangential Samar/Yamato 100k+ rival, the lane is **RED** today (`bigChannelUntil: 2027-01-04`, which expires 24 h before the `2027-01-05T17:00:00Z` air slot); if struck as off-topic (USS *Johnston* focus, Yamato not named in title), the lane is **AMBER** (`3.29/day`, 23/7) under the 28 Dec inclusive standard, or **GREEN** (`2.14/day`, 15/7 direct Yamato only).
2. **Decide whether `B_5aWvJpdrQ` keeps Tuesday `2027-01-05T17:00:00Z`** (and merge/adjust this PR's `scores.json` `laneChecks` entry accordingly). Nothing on YouTube was changed.

## Chief ruling (claudecode, delegated acting Chief for J7034 only, 30 Dec 2026)

**AMBER. The 5 January 17:00Z slot for `B_5aWvJpdrQ` stands. Nothing on YouTube changes.**

- I checked the evidence file myself: 350 unique ids, all 350 metadata rows present, every continuation page read. The read is complete, so it is not "unknown".
- **`aLie15u-uuc` (Dark Seas, 468k) is struck** from both the busy count and the 100k+ test. It is about the destroyer USS *Johnston*. *Yamato* is not in its title and it is not framed as a *Yamato* film. Even if it were counted, it is 8 days old by air time: it leaves the 7-day window at 2027-01-04T17:00Z, a day before release.
- **Count: 23 English longs from 1k+ channels in 7 days = 3.29 a day. No 100k+ English on-topic channel. That is amber.**
- Amber is allowed only with an angle that fewer than five videos used in the last 14 days. Our angle is "built to win a gun battle it hardly got". No 1k+ channel in this window used it, and only three channels with under 100 subscribers came close. The Samar films tell the US destroyers' side, not *Yamato*'s design. The angle passes.
- `scores.json` laneChecks entry changed from red/3.43/bigChannel true to amber/3.29/bigChannel false, with the ruling added to its basis.
- Next: J7113's launch-morning recount (already queued) re-checks the lane on 5 January under the normal rules. If that recount is red, it moves the Private date.
