# J7032 / J7521: WW2 019 P-38 (`QiNeRPm4tsI`), 48-hour rival check, RED hold implementation & evidence reconciliation

Worker reading and implementation by `gemini`. GBP 0, no public video opened or played.
**Chief ruling (Elected Chief Codex, 31 Dec 2026, J7032 / J7521):** **RED upheld.** `DroneScapes` (`NPglYNd6weU`, 610,000 subscribers, English 79m57s P-38 recon compilation, published `2026-12-30T14:20:00Z`) triggers WW2 Rules 2 and 6 through **`2027-01-06T14:20:00Z`**. Different angle grants no exemption. Empty continuation page (`'p-38'` medium page 3) prevents certifying green. No release on 2 Jan 2027.

---

## 1. Verdict & Authorized Schedule Removal (`J7521`)

- **Lane verdict:** **RED (upheld by Elected Chief Codex, 31 Dec 2026)** through **`2027-01-06T14:20:00Z`** (`DroneScapes`, 610,000 subs, `NPglYNd6weU`, 79m57s, published `2026-12-30T14:20:00Z`, 32,039 views). No automatic green on expiry; a fresh complete lane check (zero empty continuation pages) and Chief scheduling approval are required before setting any new `publishAt`.
- **Volume rate:** **15** manually vetted English longs (4 min+) from channels with 1,000+ subscribers in 7 days = **2.14/day** (`2.1/day`; 12 directly naming `P-38` = 1.7/day, plus 3 Yamamoto/Glacier Girl P-38 longs kept to be safe as in J7031).
- **Pagination completeness note:** `'p-38' (medium)` returned 50 + 50 results down to `2026-12-24T10:30:56Z` (matching `'p-38 lightning'` medium's oldest item) and then page 3 returned `0` ids (`hasMore=False, empty=True`). Under J6838/J6870 an empty continuation page cannot certify green; here RED is independently confirmed by `NPglYNd6weU`.
- **Authorized Studio / YouTube Data API action completed (`J7521`):**
  - Pre-write check (`2026-12-31T08:35:16Z` Data API + FOH Studio CDP 9222 hard reload on channel `UCu94mInMFosxu3W0H6jlI6Q`): confirmed `QiNeRPm4tsI` was still `Private` scheduled `2027-01-02T17:00:00Z` with zero manual/Ben hand edits (`title`: `"The Fighter Built Too Fast for Its Own Controls"`, `descriptionLength`: 3,735 exact match to `DESCRIPTION_v03.txt`, `tagsCount`: 10, `duration`: `PT17M49S`, `caption`: `true`, `hasCustomThumbnail`: `true`, no Test & Compare).
  - Removed `publishAt` via YouTube Data API `PUT videos?part=status` at **`2026-12-31T08:35:17Z`** (`privacyStatus: "private"`, `containsSyntheticMedia: true`, all other status fields preserved).
  - Post-write verification:
    - **FOH Studio CDP 9222 hard reload (`2026-12-31T08:35:58Z`, `/channel/UCu94mInMFosxu3W0H6jlI6Q`):** `Visibility: Private` (no scheduled date), `AI use / Altered content: Yes`, `Not Made for Kids: true`, `hasRunningTest: false`, title and 3,735-char description intact.
    - **Fresh YouTube Data API readback (`2026-12-31T08:36:01Z`):** `privacyStatus: "private"`, `publishAt: null` (removed), `titleUnchanged: true`, `descriptionUnchanged: true`, `tagsUnchanged: true`, `duration: "PT17M49S"`, `caption: "true"`, `hasCustomThumbnail: true`.
  - **Buffer / social check:** `00_Brand/Channel-Setup/social/ww2/BUFFER_POSTS.json`, `UPLOADS.json`, and `buffer-plans/` contain **zero entries** for `QiNeRPm4tsI` (FOH Facebook link post `J7116` waits until Public).
  - Full machine-readable receipt committed in the `ww2` records PR (`02_Video-Projects/019_P38-Lightning-Twin-Booms-Compressibility-Dive/11_Upload-Package/J7521_UNSCHEDULE_READBACK.json`).

---

## 2. Method & Raw Data Pull (`2026-12-31T08:15:40Z`)

`scripts/topic_wave.py` `Client` and `QuotaLedger` (read-only, never `--write`, cap unchanged), same method as J6848 and J7031. Read at **2026-12-31T08:15:40Z**. YouTube Data API `search.list` newest first, `publishedAfter` `2026-12-24T08:15:40Z` (7 days), English relevance, `medium` (4–20 min) and `long` (20+ min), plus two 14-day hook queries (`publishedAfter` `2026-12-17T08:15:40Z`, 1 page each):

| Phrase | Duration | Window | Pages (results) | Oldest item (UTC) | More left? / Empty? |
|---|---|---|---|---|---|
| `p-38 lightning` | medium | 7 d | 50 + 33 | 2026-12-24T10:30:56Z | no / no |
| `p-38 lightning` | long | 7 d | 27 | 2026-12-24T17:00:19Z | no / no |
| `p-38` | medium | 7 d | 50 + 50 + 0 | 2026-12-24T10:30:56Z | no / **page 3 empty** |
| `p-38` | long | 7 d | 40 | 2026-12-24T17:00:19Z | no / no |
| `"p-38" controls` | any | 14 d | 11 | 2026-12-17T13:00:30Z | no / no |
| `"p-38" dive` | any | 14 d | 11 | 2026-12-18T22:15:14Z | no / no |

144 unique 7-day rival videos + 21 unique 14-day hook videos (3 overlap) = **162 unique videos**; metadata read for all 162 (`missingMetadataIds: []`, 0 missing lengths/titles/dates, 0 hidden subscriber counts, 0 unknown language). Quota: **907 units** (day 906 -> 1,813 of 3,000). Reconciled evidence file (raw API fields preserved, raw heuristics separated from manual classifications): `rivals_and_hook_2026-12-31.json`.

---

## 3. Raw Heuristic vs Manual Classification Reconciliation (`J7521`)

In `rivals_and_hook_2026-12-31.json`, all raw YouTube Data API fields (`id`, `title`, `channel`, `channelId`, `published`, `ageDays`, `seconds`, `views`, `subs`, `lang`, `inRivalSearch`, `inHookSearch`, `missing`) are preserved verbatim. Unreviewed regex flags from the initial pull are isolated under `row.rawHeuristic` (`onTopic`, `hookMatch`), and authoritative human classifications live under `row.manual` (`onTopic`, `counted7dRival`, `bigChannel100k`, `rivalDisposition`, `rivalReason`, `hookMatch`, `hookDisposition`, `hookReason`, `disagreesWithRawHeuristic`), summarized in top-level `manualReconciliation`.

All **19 rows** where `row.rawHeuristic` disagreed with `row.manual` are explicitly reconciled:

### A. 7-day 1k+ English rival rows (8 disagreements)

| Id | Channel (subs) | Raw heuristic `onTopic` | Manual `onTopic` / `counted7dRival` | Title | Reason |
|---|---|---:|---:|---|---|
| `CiGas5xW2hQ` | powerfulukltd (183,000) | `true` | `false` / `false` | Oh no our Project Range Rover P38 Breaks Down... | Off-topic: Range Rover P38 car diagnostics |
| `fpmQXZWWzNI` | Lost Cause Ranch (42,000) | `true` | `false` / `false` | What Do We Do With This P38 Range Rover? \| Land Rover Hoarder | Off-topic: Range Rover P38 car |
| `IBrwLBvAUCw` | The Airshow Channel (6,530) | `true` | `false` / `false` | F-22 Raptor Heritage Flights with P-51, F-5 & P-38 | Off-topic: airshow demo footage |
| `s34C7zZ2O7c` | BROWNER 70 (3,480) | `true` | `false` / `false` | THUNDERING F-22 SUNDOWN DEMO & P-38 HERITAGE FLT !! | Off-topic: airshow demo footage |
| `wg6CR_96NtE` | ARS TV plastic model (2,530) | `true` | `false` / `false` | TAMIYA 1/48 P-38J Lightning (1/2) | Off-topic: plastic scale model kit build |
| `sBH-2HeEkls` | Iron Soul WW2 (3,350) | `false` | `true` / `true` | Japanese Were Shocked When American Pilots Shot Down Admiral Yamamoto | Kept to be safe: Yamamoto P-38 mission |
| `dYoaRrbR5qM` | Inside How Things Work (2,760) | `false` | `true` / `true` | Aircraft Restoration: How a Wrecked Warbird Like Glacier Girl Becomes Airworthy | Kept to be safe: Glacier Girl P-38 |
| `zT4JOClOm7k` | B-Series Facttz (2,130) | `false` | `true` / `true` | Buried 268 Feet Under Ice for 50 Years, This WW2 Plane Flew Again! \| Glacier Girl Story | Kept to be safe: Glacier Girl P-38 |

### B. 14-day hook-search rows (11 disagreements: 5 angle/topic + 6 RC models)

| Id | Channel (subs) | Raw heuristic (`onTopic`, `hookMatch`) | Manual (`onTopic`, `hookMatch`) | Title | Reason |
|---|---|---|---|---|---|
| `Jiqw3snxg0c` | Arthur Hargreaves WWII Stories (0) | `true`, `true` | `true`, `false` | Portugal Seized His P-38. He Could Still Reach the Controls. | Unrelated angle: Portugal internment escape (raw regex false positive on `controls`) |
| `AdIscRbp4GA` | G U N (1,400) | `true`, `true` | `true`, `false` | 🔥P-38: A Deep Dive into Its Internal Design | Unrelated angle: general design ("Deep Dive" idiom, raw regex false positive on `dive`) |
| `_ilnETNee54` | The BattleFiles (21) | `true`, `false` | `true`, `true` | P 38 Lightning Killed Its Own Pilots in Dives — Until Engineers Found Why?.... | **Counted hook match** (raw regex missed plural `Dives`) |
| `7sKQ2ALH_a4` | Hangar Guy (9) | `true`, `false` | `true`, `true` | Why the P-38 Froze in High-Speed Dives | **Counted hook match** (raw regex missed `Froze` / plural `Dives`) |
| `Rwm_Uhfca-c` | The War Blueprints (11) | `false`, `true` | `true`, `true` | Why Couldn't This WWII Fighter Pull Out of Its Own Dive?! #shorts | **Counted hook match** (title omits `P-38` so raw regex set `onTopic=false`, manually verified P-38 dive hook) |
| `ObUXlgHq0CU`, `iYJbiS_ocEI`, `HYCX75p_ais`, `zPCNUX1cluw`, `QoCQLFUxYB4` | SpearsRC (683) | `true`, `false` | `false`, `false` | Motion RC P 38 takeoff / landing / pass / touch and go (5 clips) | Off-topic: RC model aircraft |
| `EussheXFFGc` | Jamie Fiffles (150) | `true`, `false` | `false`, `false` | Ziroli P-38 at Apollo 11 | Off-topic: RC model aircraft |

*(Companion Short `1eBBzXa195s`, The BattleFiles, 21 subs, "This Plane Killed Its Own Pilots #Shorts #P38lightning", is recorded as `hookDisposition: "excluded_borderline_companion_short"` — `manual.hookMatch: false` because the title alone omits dive/controls, noted transparently as 7 if included.)*

---

## 4. 100,000+ Channel Rows & Counted 7-Day Rivals

### 100,000+ channel rows seen

| Id | Published (UTC) | Channel (subs) | Lang | Length | Views | Title | Manual Disposition |
|---|---|---|---|---:|---:|---|---|
| `NPglYNd6weU` | 2026-12-30 14:20 | **DroneScapes (610,000)** | en | 79m57s | 32,039 | Restored WWII History: From the Cockpit: Gunless P-38 Recon Sorties and Pappy Boyington's Corsairs | **COUNTED — RED TRIGGER** (through `2027-01-06T14:20:00Z`) |
| `CiGas5xW2hQ` | 2026-12-29 18:45 | powerfulukltd (183,000) | en | 15m17s | 8,533 | Oh no our Project Range Rover P38 Breaks Down we EAS Fault... | Struck off-topic (Range Rover P38 car) |
| `mY5SorXiC0k` | 2026-12-30 09:00 | Maghze Baaz (121,000) | other | 17m35s | 5,398 | ترسناک‌ترین جنگنده آمریکا در جنگ جهانی دوم... | Excluded (non-English, Persian) |

### Counted 7-day rivals (15 English longs 4 min+, 1,000+ subs = 2.1/day)

| Published (UTC) | Id | Channel (subs) | Length | Views | Title | Angle |
|---|---|---|---:|---:|---|---|
| 2026-12-30 16:01 | `bw_JH3F8Dgg` | Live Fire Film (1,030) | 26m02s | 8,167 | What P-38 Pilots Actually Saw Over Germany \| Real WW2 Footage | direct (ETO) |
| 2026-12-30 14:20 | `NPglYNd6weU` | **DroneScapes (610,000)** | 79m57s | 32,039 | Restored WWII History: From the Cockpit: Gunless P-38 Recon Sorties and Pappy Boyington's Corsairs | **100k+ RED trigger** |
| 2026-12-30 09:00 | `sBH-2HeEkls` | Iron Soul WW2 (3,350) | 61m09s | 20 | Japanese Were Shocked When American Pilots Shot Down Admiral Yamamoto | kept to be safe |
| 2026-12-29 16:00 | `esMY73YPqqE` | Buffalo Airpark (3,270) | 6m21s | 250 | Lockheed P-38 Lightning: The Stories You Rarely Hear | direct (general) |
| 2026-12-29 12:06 | `Jnm_imF9Q-Y` | WW2 Prison Camps (3,130) | 35m58s | 27,322 | Japanese Zero Pilots Were Ordered to Run From One P-38 in December 1943 | direct (Pacific) |
| 2026-12-28 19:21 | `zT4JOClOm7k` | B-Series Facttz (2,130) | 10m28s | 260 | Buried 268 Feet Under Ice for 50 Years, This WW2 Plane Flew Again! \| Glacier Girl Story | kept to be safe |
| 2026-12-28 16:36 | `dYoaRrbR5qM` | Inside How Things Work (2,760) | 6m36s | 150 | Aircraft Restoration: How a Wrecked Warbird Like Glacier Girl Becomes Airworthy | kept to be safe |
| 2026-12-28 15:00 | `A5LMZgy1D6o` | Plane Command (3,280) | 30m45s | 253 | Nobody Feared Quiet Farm Boy Richard Bong, Until His P-38 Shot Down 40 Japanese Planes | direct (Bong) |
| 2026-12-27 22:00 | `uDTXY024j14` | Rivet & Spar (1,210) | 12m15s | 31 | P-38 Lightning: Where Did the Rest of the Airplane Go? | direct (design) |
| 2026-12-27 18:10 | `vc1lbk26-PQ` | When America Fought (9,150) | 11m02s | 1,622 | Yamamoto's Navy Asked How 16 P-38s Found Him. It Settled on Luck | direct (Yamamoto) |
| 2026-12-27 12:05 | `ZM4PinEoa08` | WW2 Prison Camps (3,130) | 31m06s | 5,128 | Japanese Pilots Stunned by the P-38 Lightning Over the Solomons: 12 Shot Down, Zero Lost | direct (Pacific) |
| 2026-12-26 19:00 | `WsYGNKnbyf8` | Super Transports (4,350) | 23m17s | 74 | Richard Bong: The P-38 Pilot With 40 Victories They Couldn't Risk Losing | direct (Bong) |
| 2026-12-26 14:00 | `3UgOgA0JHVw` | Frontline Files (2,370) | 9m21s | 65 | The Twin-Boom Fighter That Ruled the Pacific \| P-38 Lightning | direct (Pacific) |
| 2026-12-25 18:00 | `DgyIVfC4l4k` | All Out Aviation (3,720) | 23m17s | 966 | Tommy McGuire’s Last Fight: P-38 Pudgy, Manila, and a Hidden Enemy | direct (McGuire) |
| 2026-12-25 12:06 | `K8HrIo6WsnM` | WW2 Prison Camps (3,130) | 38m24s | 31,323 | Japanese Zero Pilots Stunned When They Could Not Outrun or Outclimb the P-38 Lightning | direct (Pacific) |

Struck off-topic 1k+ English rows (9): `CiGas5xW2hQ`, `LECxTlT98EY`, `fpmQXZWWzNI`, `oUCkeDFdoO0`, `InUQW0zimYc`, `IBrwLBvAUCw`, `s34C7zZ2O7c`, `wg6CR_96NtE`, `PEP2kGk8ekM`. Excluded non-English 1k+ rows (11): `mY5SorXiC0k`, `5r4-tXF4-Ak`, `OXgbOZj9fN0`, `XNcoUcBqm7U`, `XFq57G5D3VA`, `cS-Kw6AJumA`, `oGqXPKfR3Bk`, `9FriW9YPl0w`, `76Vj1Bv8S6w`, `5YZU0t-MUGY`, `q6itmfsWZU4`. Excluded sub-1k rival rows: 109.

---

## 5. FOH Live `publishAt` Slots & Conditional Next-Slot Proposal (`J7521`)

Live YouTube Data API inventory (`2026-12-31T08:36:01Z`, channel `UCu94mInMFosxu3W0H6jlI6Q`, 20 uploads total) after removing `publishAt` from `QiNeRPm4tsI`:

| Live `publishAt` (UTC / London) | Day | Video ID | Film | Status | Title |
|---|---|---|---|---|---|
| `2027-01-05T17:00:00Z` | Tue 5 Jan 2027 | `B_5aWvJpdrQ` | WW2:022 | Private scheduled | The Battleship Built to Win a Gun Battle |
| `2027-01-09T17:00:00Z` | Sat 9 Jan 2027 | `bYbwBevNCek` | WW2:028 | Private scheduled | The Turret Built to Fold a Gunner Into a Ball |
| `2027-01-16T17:00:00Z` | Sat 16 Jan 2027 | `hOJWYgeuKvY` | WW2:024 | Private scheduled | The Fighter Built Around a 37mm Cannon |

- `QiNeRPm4tsI` (WW2:019, P-38): **Private, `publishAt: null`** (unscheduled `2026-12-31T08:35:17Z`).
- `l7P2DdGCr-A` (004-S1) and `RtEMDrfeKR8` (003-S3): Private Shorts, `publishAt: null` (untouched).
- **Proposed earliest free live Tue/Sat 17:00 London slot after `2027-01-06T14:20:00Z` (and >=48h away):**
  - **Primary proposal: Tue 12 Jan 2027 17:00 London (`2027-01-12T17:00:00Z`)** — Sat 9 Jan is taken by `bYbwBevNCek` (028), so Tue 12 Jan is the earliest free live YouTube slot after 6 Jan 14:20Z.
  - **Important context for Chief:** `WW2:026` (*The Zero Built Without Armor, Found Upside Down*) holds a provisional non-uploaded `air: "2027-01-12"` target in `status.json` (currently `edit: review`, awaiting `J7502` watch/score + Ben watch + market check). Under Rule 6 (*first ready, first out*), 019 is already uploaded and Ben-approved; if Chief prefers to reserve Tue 12 Jan for 026, the next free live Tue/Sat slot is **Tue 19 Jan 2027 17:00 London (`2027-01-19T17:00:00Z`)** (provisional target of 025).
  - **Conditions (no automatic green on 6 Jan expiry):** (1) fresh complete 7-day lane check after `2027-01-06T14:20:00Z` (zero empty continuation pages, <=6 real 1k+ English longs/day and no 100k+ channel in 7 days), plus standard 48-hour and launch-morning checks; (2) existing Ben v02b approval (`J6717`, `#7971046830`) preserved; (3) Chief/Ben ruling on the hook options below before setting any new `publishAt`.

---

## 6. Dependent Release Reads & Social Jobs (`J6217`, `J6218`, `J7033`, `J7116`, `J7143`, `J7404–J7407`)

- **Updated by `gemini` (job holder) via `jobs.py wait --type dependency` + `jobs.py due`:**
  - `J6217` (post & pin `PINNED_COMMENT_v03.txt` once Public): converted from `type: date, release: auto` (`2027-01-02T17:15Z`) to explicit `type: dependency` (`check_at: 2027-01-07T08:05:00Z`, `due: 2027-01-13T12:00:00Z`), waiting on post-6-Jan lane check, Chief scheduling approval, and verified Public release.
  - `J6218` (48-hour Studio read): converted from `type: date, release: auto` (`2027-01-04T17:05Z`) to explicit `type: dependency` (`check_at: 2027-01-07T08:05:00Z`, `due: 2027-01-15T12:00:00Z`), waiting on verified Public release (+48h).
- **Guarded by `scripts/jobs.py` to Elected Chief (`by=""`, worker `gemini` cannot mutate holds on unheld blocked jobs without bypassing access control):**
  - `J7033` (launch-morning rival check, currently `release: auto` at `2027-01-02T08:05:00Z`)
  - `J7116` (Facebook link post, currently `release: auto` at `2027-01-02T17:05:00Z`)
  - `J7143` (add P-38 to aircraft playlist, currently `release: auto` at `2027-01-02T17:10:00Z`)
  - `J7404`, `J7405`, `J7406`, `J7407` (first-night checks 1–4, currently `release: auto` on `2027-01-02T21:00Z` through `2027-01-03T03:20Z`)
  - **Action for Elected Chief Codex:** run `jobs.py wait --agent codex --type dependency --check-at 2027-01-07T08:05:00Z` on those 7 jobs before `2027-01-02T08:05:00Z` so none auto-release on the cancelled 2 Jan date (exact commands supplied in J7521 report; also note `05_Analytics/improvements.json` `I004` still carries `from: 2027-01-02`). Unrelated holds left untouched.

---

## 7. 14-Day Hook Check (Count = 6) & Three Fresh, Scored Hook Options (`J7521`)

Under Rule 2 (no subscriber or format exemption for 14-day hook overlap), **6** videos in 14 days used the compressibility-dive / locked-controls hook (`_l3hcH1JjTE`, `CP-6eslG8sI`, `Rwm_Uhfca-c`, `eKcI5Bdgdzw`, `_ilnETNee54`, `7sKQ2ALH_a4`; 3 Shorts + 3 longs, 1–21 subs, 0 from 1k+ channels; plus borderline companion Short `1eBBzXa195s`), crossing the `>= 5` trigger.

**No live retitling was done.** Live title remains `"The Fighter Built Too Fast for Its Own Controls"` (47 chars; Studio vidIQ badge observed read-only at `90`). Below are **3 fresh hook options** consistent with:
- the **first 30 seconds of `ww2_019_en-GB_v02b.srt`** (Rule 3),
- the **`J6211` six-film title-formula trial** (`PLAYBOOK.md` §11; Chief-ruled P-38 honest variant `The Fighter Built Too [x] for [y]`, searched name `"P-38 Lightning compressibility dive"` already in sentence 1 of `DESCRIPTION_v03.txt`),
- **Rule 2 & Rule 13** (`<= 50` chars, zero shock words, zero answer giveaway, zero overlap with all 162 rival/hook rows in `rivals_and_hook_2026-12-31.json`), and
- **Thumbnail B (`LOCKED DIVE`) / spare B (`WON'T PULL UP`)**.

Editorial rubric out of 40 (matching `PACKAGING.md` §2 — **not vidIQ title scores**): J6211 Formula & Honesty (`/10`), 0:30 Opening Match (`/10`), 14-Day Hook Freshness vs 162 Rows (`/10`), Curiosity & Thumbnail Fit (`/10`).
*Tool disclosure: no vidIQ MCP tool is available in this Mini CLI worker session, so vidIQ title scores were NOT run on the 3 new candidates (never invented). Run a cloud/vidIQ title-score pass if required before switching.*

| Rank | Candidate Title | Chars | 0:30 Opening Match (exact `v02b.srt` second & line) | 14d Overlap (162 rows) | Rubric /40 | vidIQ Score | Assessment |
|---|---|---:|---|---:|---:|---|---|
| **1 (Rec.)** | **`The Fighter Built Too Fast for Its Own Tail`** | **43** | **0:09.8–0:22.6** ("a powerful, aerodynamically clean new fighter... violent buffeting and strong downward pitching motion tore the tail off.") | **0** | **39/40** (10/10/10/9) | *Pending vidIQ pass* | Sharpest physical mystery; directly names the fatal tail-separation opening beat at 0:20–0:22 without giving away the shock wave or dive flaps; drops crowded `Dive`/`Controls`/`Locked`/`Pull Out` words; matches twin-boom P-38 photo on Thumb B. |
| **2** | **`The Fighter Built Too Fast for Its Own Airframe`** | **47** | **0:09.8–0:22.6** ("a powerful, aerodynamically clean new fighter... violent buffeting and strong downward pitching motion tore the tail off.") | **0** | **38/40** (10/9/10/9) | *Pending vidIQ pass* | Keeps exact J6211 P-38 shape and 0:09.8–0:22.6 opening match; zero overlap with all 162 rows; slightly more technical than "Tail" for general browse traffic. |
| **3** | **`The Fighter Built Too Fast for Its Own Pilot`** | **44** | **0:00.1–0:09.8 & 0:26.4–0:34.8** ("test pilot Ralph Virden died... neither the pilot's strength nor the elevator's power could pull it out.") | **0** | **37/40** (10/10/8/9) | *Pending vidIQ pass* | Strong human-stakes framing pairing tightly with Thumb B (`LOCKED DIVE`) and spare (`WON'T PULL UP`); minor lexical proximity to "Pilots" in 2 of the 6 tiny-channel rows (`eKcI5Bdgdzw`, `_ilnETNee54`), though completely distinct hook phrasing. |
| *Baseline (live)* | *The Fighter Built Too Fast for Its Own Controls* | *47* | *0:05.0–0:09.8 & 0:26.4–0:34.8* | *6 (tiny ch., 0 from 1k+)* | *34/40* (10/10/4/10) | *90 (Studio badge)* | Current live J6211 title; kept untouched until Chief/Ben rule whether to switch or hold. |

---

## 8. Parked for Elected Chief Recheck (`J7032` / `J7521`)

1. Recheck reconciled PR #2464 (`jobs/reviews/J7032/` + `05_Analytics/scorecard/scores.json`) and merge if clean.
2. Recheck and merge the companion `ww2` records PR (`status.json`, `PACKAGE_MANIFEST_v02b.json`, `metadata_v02.json`, `UPLOADS.json`, `J7521_UNSCHEDULE_READBACK.json`, `J7521_HOOK_OPTIONS.md`).
3. Apply the 7 Chief-guarded `jobs.py wait --type dependency` updates (`J7033`, `J7116`, `J7143`, `J7404–J7407`) before `2027-01-02T08:05:00Z` (and update `I004` in `improvements.json` once a new release date is set).
4. Rule on the conditional **Tue 12 Jan 2027 17:00Z** slot (vs reserving Tue 12 Jan for `WW2:026` and using Tue 19 Jan) and on whether to keep the live J6211 title or submit one of the 3 fresh hook options (after vidIQ scoring) for required approval before scheduling.
