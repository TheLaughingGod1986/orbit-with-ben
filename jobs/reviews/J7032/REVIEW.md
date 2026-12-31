# J7032: WW2 019 P-38 (`QiNeRPm4tsI`, scheduled Sat 2 Jan 2027 17:00Z), 48-hour rival check

Worker reading by `gemini`, not a Chief ruling. Read-only, GBP 0, no YouTube or Studio change, no public video opened or played.

## Verdict

**Lane: RED — parked for the Chief at once.**

- **100,000+ channel trigger:** `DroneScapes` (**610,000 subscribers**) published `NPglYNd6weU` on **2026-12-30T14:20:00Z** (79m57s, 32,039 views, English): *"Restored WWII History: From the Cockpit: Gunless P-38 Recon Sorties and Pappy Boyington's Corsairs"*. It remains inside the 7-day window until **2027-01-06** (`2027-01-06T14:20:00Z`), four days past the scheduled `2027-01-02T17:00:00Z` release.
- **Volume rate:** 15 English longs (4 min+) from channels with 1,000+ subscribers in 7 days = **2.1 a day** (12 naming `P-38` in the title = 1.7/day, plus 3 Yamamoto/Glacier Girl P-38 longs kept to be safe as in J7031).
- **Pagination completeness note:** `'p-38' (medium)` returned 50 + 50 results down to `2026-12-24T10:30:56Z` (matching `'p-38 lightning'` medium's oldest item) and then page 3 returned `0` ids (`hasMore=False, empty=True`). Under J6838/J6870 an empty continuation page prevents certifying green; here it cannot clear the already-confirmed RED trigger (`NPglYNd6weU`), and is recorded transparently.

## Method

`scripts/topic_wave.py` `Client` and `QuotaLedger` (read-only, never `--write`, cap unchanged), same method as J6848 and J7031. Read at **2026-12-31T08:15:40Z**. YouTube Data API `search.list` newest first, `publishedAfter` `2026-12-24T08:15:40Z` (7 days), English relevance, `medium` (4–20 min) and `long` (20+ min), plus two 14-day hook queries (`publishedAfter` `2026-12-17T08:15:40Z`, 1 page each):

| Phrase | Duration | Window | Pages (results) | Oldest item (UTC) | More left? / Empty? |
|---|---|---|---|---|---|
| `p-38 lightning` | medium | 7 d | 50 + 33 | 2026-12-24T10:30:56Z | no / no |
| `p-38 lightning` | long | 7 d | 27 | 2026-12-24T17:00:19Z | no / no |
| `p-38` | medium | 7 d | 50 + 50 + 0 | 2026-12-24T10:30:56Z | no / **page 3 empty** |
| `p-38` | long | 7 d | 40 | 2026-12-24T17:00:19Z | no / no |
| `"p-38" controls` | any | 14 d | 11 | 2026-12-17T13:00:30Z | no / no |
| `"p-38" dive` | any | 14 d | 11 | 2026-12-18T22:15:14Z | no / no |

144 unique 7-day rival videos + 21 unique 14-day hook videos = **162 unique videos**; metadata read for all 162 (`missingMetadataIds: []`, 0 missing lengths/titles/dates, 0 hidden subscriber counts, 0 unknown language). Quota: **907 units** (day 906 -> 1,813 of 3,000). Raw rows (no descriptions): `rivals_and_hook_2026-12-31.json`.

## 100,000+ channel rows seen

| Id | Published (UTC) | Channel (subs) | Lang | Length | Views | Title | Disposition |
|---|---|---|---|---:|---:|---|---|
| `NPglYNd6weU` | 2026-12-30 14:20 | DroneScapes (610,000) | en | 79m57s | 32,039 | Restored WWII History: From the Cockpit: Gunless P-38 Recon Sorties and Pappy Boyington's Corsairs | **COUNTED — RED TRIGGER** (until 2027-01-06) |
| `CiGas5xW2hQ` | 2026-12-29 18:45 | powerfulukltd (183,000) | en | 15m17s | 8,533 | Oh no our Project Range Rover P38 Breaks Down we EAS Fault We Investigate Using Nanocom Diagnostics | Struck off-topic (Range Rover P38 car) |
| `mY5SorXiC0k` | 2026-12-30 09:00 | Maghze Baaz (121,000) | other | 17m35s | 5,398 | ترسناک‌ترین جنگنده آمریکا در جنگ جهانی دوم که هیچ‌کس برای رویارویی با آن آماده نبود | Excluded (non-English, Persian) |

Context for Chief: `DroneScapes` (then 605k subs) previously triggered RED for `WW2:011` P-51 Mustang on 20 Dec 2026 (*"Rare WW2 Original Color Film: Dive-Bomber Mustangs & the Liberation of Sicily"*, 42 min, 15 Dec -> red until 22 Dec). Here `NPglYNd6weU` is a dual-topic restored-footage compilation (P-38 recon sorties and Boyington's Corsairs), not the compressibility-dive story.

## Counted 7-day rivals (English, 4 min+, channel 1,000+ subs, on topic)

| Published (UTC) | Id | Channel (subs) | Length | Views | Title | Angle |
|---|---|---|---:|---:|---|---|
| 2026-12-30 16:01 | `bw_JH3F8Dgg` | Live Fire Film (1,030) | 26m02s | 8,167 | What P-38 Pilots Actually Saw Over Germany \| Real WW2 Footage | direct (ETO) |
| 2026-12-30 14:20 | `NPglYNd6weU` | **DroneScapes (610,000)** | 79m57s | 32,039 | Restored WWII History: From the Cockpit: Gunless P-38 Recon Sorties and Pappy Boyington's Corsairs | **100k+ big channel** (dual-topic recon/Corsairs) |
| 2026-12-30 09:00 | `sBH-2HeEkls` | Iron Soul WW2 (3,350) | 61m09s | 20 | Japanese Were Shocked When American Pilots Shot Down Admiral Yamamoto | kept to be safe (Yamamoto P-38 mission) |
| 2026-12-29 16:00 | `esMY73YPqqE` | Buffalo Airpark (3,270) | 6m21s | 250 | Lockheed P-38 Lightning: The Stories You Rarely Hear | direct (general) |
| 2026-12-29 12:06 | `Jnm_imF9Q-Y` | WW2 Prison Camps (3,130) | 35m58s | 2,408 | Japanese Zero Pilots Were Ordered to Run From One P-38 in December 1943 | direct (Pacific combat) |
| 2026-12-28 13:55 | `zT4JOClOm7k` | B-Series Facttz (2,130) | 10m28s | 45 | Buried 268 Feet Under Ice for 50 Years, This WW2 Plane Flew Again! \| Glacier Girl Story | kept to be safe (Glacier Girl P-38) |
| 2026-12-27 23:15 | `dYoaRrbR5qM` | Inside How Things Work (2,760) | 6m36s | 3 | Aircraft Restoration: How a Wrecked Warbird Like Glacier Girl Becomes Airworthy | kept to be safe (Glacier Girl P-38) |
| 2026-12-27 22:00 | `uDTXY024j14` | Rivet & Spar (1,210) | 12m15s | 15 | P-38 Lightning: Where Did the Rest of the Airplane Go? | direct (airframe — nearest angle) |
| 2026-12-27 14:30 | `vc1lbk26-PQ` | When America Fought (9,150) | 11m02s | 225 | Yamamoto's Navy Asked How 16 P-38s Found Him. It Settled on Luck | direct (Yamamoto) |
| 2026-12-27 14:08 | `A5LMZgy1D6o` | Plane Command (3,280) | 30m45s | 43 | Nobody Feared Quiet Farm Boy Richard Bong, Until His P-38 Shot Down 40 Japanese Planes | direct (Richard Bong) |
| 2026-12-27 12:05 | `ZM4PinEoa08` | WW2 Prison Camps (3,130) | 31m06s | 5,128 | Japanese Pilots Stunned by the P-38 Lightning Over the Solomons: 12 Shot Down, Zero Lost | direct (Pacific combat) |
| 2026-12-26 19:00 | `WsYGNKnbyf8` | Super Transports (4,350) | 23m17s | 74 | Richard Bong: The P-38 Pilot With 40 Victories They Couldn't Risk Losing | direct (Richard Bong) |
| 2026-12-26 14:00 | `3UgOgA0JHVw` | Frontline Files (2,370) | 9m21s | 65 | The Twin-Boom Fighter That Ruled the Pacific \| P-38 Lightning | direct (general/Pacific) |
| 2026-12-25 18:00 | `DgyIVfC4l4k` | All Out Aviation (3,720) | 23m17s | 966 | Tommy McGuire’s Last Fight: P-38 Pudgy, Manila, and a Hidden Enemy | direct (McGuire; also in J7031) |
| 2026-12-25 12:06 | `K8HrIo6WsnM` | WW2 Prison Camps (3,130) | 38m24s | 31,323 | Japanese Zero Pilots Stunned When They Could Not Outrun or Outclimb the P-38 Lightning | direct (Pacific combat; also in J7031) |

Total: **15 in 7 days = 2.1 a day** (12 naming `P-38` in the title = 1.7/day). None of the 15 uses the compressibility-dive / locked-controls angle.

## Struck by hand (off-topic 1k+ English rows)

- `CiGas5xW2hQ` (powerfulukltd, 183k) — Range Rover P38 EAS fault diagnostics
- `LECxTlT98EY` (StockInvest.us, 75.8k) — TSM stock "38% P/E Compression"
- `fpmQXZWWzNI` (Lost Cause Ranch, 42k) — P38 Range Rover
- `oUCkeDFdoO0` (DanTheWolfman, 40.9k) — `.38+P` firearm recoil test
- `InUQW0zimYc` (Biggsy, 7.75k) — Shuttleworth / Flying Bulls airshow clip
- `IBrwLBvAUCw` (The Airshow Channel, 6.53k) — F-22 Heritage Flight airshow moments
- `s34C7zZ2O7c` (BROWNER 70, 3.48k) — Airshow London 2026 heritage flight footage
- `wg6CR_96NtE` (ARS TV plastic model, 2.53k) — Tamiya 1/48 plastic kit build
- `PEP2kGk8ekM` (قناة الفجر التعليمية, 2.44k) — Arabic Grade 5 workbook p.38–48 (channel mislabeled `lang=en`)

Also excluded (non-English `lang=other`, 11 rows at 1k+ subs): `mY5SorXiC0k` (121k, Persian), `5r4-tXF4-Ak` (65.6k, Spanish), `OXgbOZj9fN0` (45.1k, Portuguese), `XNcoUcBqm7U` (28.2k, electrical), `XFq57G5D3VA` (13.1k, Korean math), `cS-Kw6AJumA` (5.46k, Thai), `oGqXPKfR3Bk` (1.93k, Spanish), `9FriW9YPl0w` (1.14k, French), `76Vj1Bv8S6w` (1.07k, Spanish), `5YZU0t-MUGY` (1.03k, Japanese), `q6itmfsWZU4` (1.00k, Japanese). All remaining 109 rival-search rows are from channels under 1,000 subscribers.

## 14-day title hook check (Rule 2 at 48 hours)

Live scheduled title: `"The Fighter Built Too Fast for Its Own Controls"` (part of the `J6211` six-film title-formula trial). Searches `"p-38" controls` and `"p-38" dive` (14 days, since `2026-12-17T08:15:40Z`, `any` duration, 11 results each, no `hasMore`) found **6 videos** using the compressibility-dive / locked-controls angle — all from tiny channels (1–21 subscribers, **0 from 1k+ channels**):

1. `_l3hcH1JjTE` (29 Dec, 53s Short, Empire Anatomy, 1 sub, 1 view): *"The P-38's Fatal Dive: The Flaw That Locked Its Controls"*
2. `CP-6eslG8sI` (29 Dec, 54s Short, Empire Anatomy, 1 sub, 14 views): *"The P-38's Fatal Dive: How One Flaw Almost Killed the Lightning"*
3. `Rwm_Uhfca-c` (29 Dec, 37s Short, The War Blueprints, 11 subs, 1,616 views): *"Why Couldn't This WWII Fighter Pull Out of Its Own Dive?! #shorts"*
4. `eKcI5Bdgdzw` (22 Dec, 30m42s, Wartime Iron, 3 subs, 3 views): *"What 30,000 Feet and Locked Controls Did to Pilots Inside the P-38 Lightning"*
5. `_ilnETNee54` (19 Dec, 13m45s, The BattleFiles, 21 subs, 11 views): *"P 38 Lightning Killed Its Own Pilots in Dives — Until Engineers Found Why?...."*
6. `7sKQ2ALH_a4` (18 Dec, 12m04s, Hangar Guy, 9 subs, 118 views): *"Why the P-38 Froze in High-Speed Dives"*

(Companion Short `1eBBzXa195s`, 20 Dec, 34s, The BattleFiles, 21 subs, *"This Plane Killed Its Own Pilots #Shorts #P38lightning"* makes 7 if included. `AdIscRbp4GA` "Deep Dive into Its Internal Design", `M4BnVh9ICSU` cockpit cold, and `Jiqw3snxg0c` Portugal internment are unrelated angles.)

## For the Chief

1. **Red lane ruling required before Sat 2 Jan 2027 17:00Z:** `DroneScapes` (610k subs) posted `NPglYNd6weU` (*Gunless P-38 Recon Sorties and Pappy Boyington's Corsairs*, 80 min, 32k views) on 30 Dec 14:20Z, counting until **6 Jan 2027**. Decide whether `QiNeRPm4tsI` moves off 2 Jan (e.g. after 6 Jan) or whether the dual-topic compilation / non-dive angle warrants an explicit Chief exception (noting the 20 Dec `WW2:011` DroneScapes precedent).
2. **Hook note:** 6 tiny-channel (1–21 subs, 0 from 1k+) dive/controls videos appeared in 14 days; `QiNeRPm4tsI` is in the `J6211` title-formula trial so no title change was made.
3. **Nothing changed on YouTube or Studio.** This PR adds `jobs/reviews/J7032/` and the dated `2026-12-31` `laneChecks` and `hookChecks` entries on `WW2:019` in `05_Analytics/scorecard/scores.json`. Merge and schedule ruling are the Chief's call.
