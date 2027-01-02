# J7685: FOH February round — complete configured-search wave coverage (Part 1 of multi-day Pacific split, 2 Jan 2027)

Status: **1 of 4 subjects read** (`WW2:idea-p40`, `--pages 5`, **wave/rivals/gap coverage complete**). Remaining 3 subjects (`WW2:idea-willowrun`, `WW2:idea-fw190`, `WW2:idea-mig15`) require more preflight units than the `1,379` left on Pacific day `2027-01-02`, so `J7685` is parked on an observable `--type credits` wait until after the next Pacific midnight quota reset (`2027-01-03T08:05:00Z`).

- **Dependency verified:** `J7253` (WW2:028 ball turret launch-morning check) completed at `2027-01-02T08:08Z` (`506/3,000` units used) before any J7685 API call.
- **Film `WW2:007`:** remains excluded.
- **Original evidence & scorecard:** all `jobs/reviews/J7540/*` files remain untouched; `05_Analytics/scorecard/scores.json` is unchanged on Day 1 (no score points, lane verdicts, film approvals, or live listings changed).
- **Cost:** GBP 0 (official read-only YouTube Data API only; zero public playback).

## Quota accounting (Pacific day `2027-01-02`)
- Before J7685 (`J7253` launch check): `506 / 3,000` units used (`2,494` remaining).
- `WW2:idea-p40` (`python3 scripts/topic_wave.py --topic WW2:idea-p40 --pages 5 --out jobs/reviews/J7685/WW2-idea-p40_2027-01-02_p5.json`, reviewed config): **`1,114` units** (`11` `search.list` + `7` `videos.list` + `7` `channels.list`; `506 -> 1,620`).
- Read-only `videos.list` description check for 7 off-title/candidate IDs (`jobs/reviews/J7685/off_title_descriptions_2027-01-02.json`, via `topic_wave.Client(QuotaLedger())`): **`1` unit** (`1,620 -> 1,621`).
- **End of Day 1:** **`1,621 / 3,000` units used (`1,379` remaining)**.
- **Why remaining 3 subjects wait for Pacific reset (`2027-01-03T08:00:00Z`):**
  - `WW2:idea-willowrun` (`["willow run", "willow run b-24"]`, 2 phrases): `--pages 3` (maximum allowed under the 3,000-unit daily cap; `--pages 4` needs `3,368 > 3,000`) requires **`2,552`** preflight units (`> 1,379` remaining today; even `--pages 2` needs `1,736 > 1,379`).
  - `WW2:idea-fw190` (`["fw 190"]`, 1 phrase): `--pages 5` requires **`2,144`** preflight units (`> 1,379` remaining today). Given `p-40` needed 5 pages for `medium` despite only 15–22 7-day medium uploads, running `fw 190` at `--pages 3` (`1,328`) would risk page-cap truncation and waste quota.
  - `WW2:idea-mig15` (`["mig 15"]`, 1 phrase): `--pages 5` requires **`2,144`** preflight units (`> 1,379` remaining today).
- **Recommended multi-day order (respecting other queued rival checks):**
  1. **Day 2 (`2027-01-03`, after `08:00Z`):** run **`WW2:idea-willowrun --pages 3`** (`2,552` preflight) FIRST, because `2027-01-03` has zero other rival/lane checks queued (`3,000` units free), whereas `2027-01-04` has `J7036` (~506 units, leaving ~2,494 < 2,552).
  2. **Day 3 (`2027-01-04`, after `08:00Z` and `J7036`):** run **`WW2:idea-fw190 --pages 5`** (`2,144` preflight; fits in ~2,494 remaining after `J7036`).
  3. **Day 4 (`2027-01-05` or `2027-01-06` after `08:00Z`):** run **`WW2:idea-mig15 --pages 5`** (`2,144` preflight; note `2027-01-05` has `J7037` + `J7113` ~1,012 units, which may leave < `2,144`, in which case `mig15` waits cleanly for `2027-01-06`).

---

## Subject 1 of 4: `WW2:idea-p40` (`p-40 warhawk`) — COMPLETE configured-search coverage

- **Evidence:** `jobs/reviews/J7685/WW2-idea-p40_2027-01-02_p5.json`, `jobs/reviews/J7685/WW2-idea-p40_2027-01-02_p5.md`, `jobs/reviews/J7685/off_title_descriptions_2027-01-02.json`.
- **Read timestamp:** `2027-01-02T08:22:15Z` (reviewed `topicResearch` config from `scores.json`).
- **Search pagination provenance (all continuation flags cleared genuinely by API exhaustion):**
  - `p-40 warhawk | viewCount | medium`: pages 1–5 (`50, 50, 50, 50, 25` = 225 IDs, `hasMore: false`, `empty: false`)
  - `p-40 warhawk | viewCount | long`: pages 1–3 (`50, 50, 16` = 116 IDs, `hasMore: false`, `empty: false`)
  - `p-40 warhawk | date | medium`: page 1 (`22` IDs, `hasMore: false`, `empty: false`)
  - `p-40 warhawk | date | long`: page 1 (`11` IDs, `hasMore: false`, `empty: false`)
  - `p-40 warhawk | relevance | any`: page 1 (`10` IDs)
- **Tool coverage:** `coverage.wave.complete = true`, `coverage.rivals.complete = true`, `coverage.gap.complete = true`, `coverageComplete = true`, `langUnknown = 0`, `subsUnknown = 0`, missing fields = `0`.
  *(Note: complete configured-search coverage for `"p-40 warhawk"` is not exhaustive YouTube coverage.)*

### Exact counted-ID audit (`WW2:idea-p40`, English, >=4 min, <=90 days, >=30,000 views)

**Pattern-matched on-topic hits (7):**
1. `80CeHDmiyWo` — *WWII P-40 Warhawk Fires Its Machine Guns – RAW AUDIO* | Soaring by the Sea Foundation | `22,600` subs (<25k) | `189,846` views | 12m | 64.4d | `en`
2. `PM9gCbI5hFc` — *Why Japanese Pilots Couldn't Explain How 'Obsolete' P-40s Kept Beating Them Over China* | Ivan's History | `8,000` subs (<25k) | `182,958` views | 27m | 89.9d | `en`
3. `SshNjJQ3pXs` — *Inexperienced P-40 Pilots vs. Zeros: The First Air Battle Over Horn Island (March 1942)* | Showtime112 | `91,200` subs | `162,854` views | 15m | 20.7d | `en`
4. `LnDfolp65n4` — *Why P-40 Pilots Were Told to Wait for the Stukas to Dive — The Flaw Built Into Every Ju 87* | Ivan's History | `8,000` subs (<25k) | `135,051` views | 25m | 85.0d | `en`
5. `T9KpBUnaWT0` — *The Palm Sunday Massacre: When the P-40 Became the Luftwaffe's Nightmare* | World War 2 in Colour | `42,700` subs | `92,671` views | 9m | 28.1d | `en`
6. `Dl2MVeJw-zQ` — *When 64 Japanese Planes Attacked One P-40 — This Pilot's Solution Left Everyone Speechless* | Arven | `4,950` subs (<25k) | `32,526` views | 15m | 50.5d | `en`
7. `53dTpsZbpck` — *The Curtiss P-40 Warhawk: Stories You Probably Haven't Heard* | Buffalo Airpark | `3,270` subs (<25k) | `32,437` views | 8m | 52.7d | `en`
- **Pattern-matched clean subtotal (excluding scale-model hit):** `7` hits | `828,343` views | `5` small (<25k).

**Off-title inclusion verified via official read-only Data API description (1):**
8. `48ehfxOZB3U` — *Surprise at Lae: How 75 Squadron Smashed a Zero Base (Port Moresby Air War)* | Showtime112 | `91,200` subs | `215,149` views | 17m | 6.7d | `en`
   - Verified in `off_title_descriptions_2027-01-02.json`: *"75 Squadron RAAF immediately takes the fight to the Japanese. Their target: the airfield at Lae, packed with Zeros and bombers. The first pass is a complete surprise. But when the Kittyhawks turn back for a second run, the raid begins to unravel."*
- **Vetted complete-pagination total (`7` pattern-matched + `1` description-verified off-title):** **`8` hits | `1,043,492` views | `5` small (<25k)**. (Reproduces J7540's exact 8 video IDs, now with zero pending continuation pages; pages 2–5 contained no additional >=30k P-40 hits.)

**Excluded (`>=30,000` views in `raw.wave`, not counted):**
- `n9xKSqSiZTo` — *This Pearl Harbor Survivor was LOST for Nearly 50 Years… | P-40B Tomahawk* | SpruesNBrews Scale Modeling (`143,000` subs) | `72,906` views | 22m | 28.7d | `en` — **kept excluded per J7540/J7685 models exclusion rule** (scale modeling channel; official description shows Part 1 museum walkaround of Wheeler Field P-40B leading into Part 2's 1/48 scale diorama build — noted transparently for Chief).
- `c_pMVqxFOIU` — *32 Fighters On Deck and Not One Could Take Off* | Dark Seas (`468,000` subs) | `88,218` views | 19m | 88.6d | `en` — **kept excluded** (official description confirms USS Langley seaplane-tender sinking while ferrying 32 assembled P-40E Warhawks as deck cargo to Java; primarily a USS Langley ship story, flagged for Chief visibility).
- Non-English (`lang=other`, `>=30k`): `8apc2DsZRIc` (Spanish Nitecore P40 flashlight, `186,605` views), `YtheC1qr6VI` (Russian Nvidia P40 GPU, `62,575` views), `g-stU0Zydno` (Polish Nitecore P40 flashlight, `32,948` views).

### Guard note on why `scores.json` was NOT written on Day 1
- Although `WW2:idea-p40` passed `coverage.wave.complete = true`, its reviewed `topicResearch.exclude` in `scores.json` is currently `[]`.
- Running `topic_wave.py --write` directly on the unexcluded read would include `n9xKSqSiZTo` (scale modeling) in `wave` (and write 5 off-topic diecast/model-kit/RC/watch videos — `kttGTiOBRBA`, `hVRhBrz_mLM`, `j0wPHeMySqo`, `yazl-k-ufCU`, `MkAARD0w2aU` — into `laneChecks` at `0.7/day`), while `topic_wave.py --rescore --exclude ... --write` is refused until Chief reviews `topicResearch.exclude`.
- No manual writes to `scores.json` were performed; all final write/config decisions await completion of the remaining 3 subjects and elected Chief review.

---

## Off-title description pre-check for remaining subjects (`off_title_descriptions_2027-01-02.json`)
Fetched in the same 1-unit read-only `videos.list` batch (no public playback):
- `GHdcGJ3HqPE` (War Unbolted, `WW2:idea-fw190` candidate): description explicitly confirms Focke-Wulf 190 (*"That same day, a Focke Wulf 190 lowered its wheels over a Royal Air Force field in Wales... This is how Armin Faber's plane ended up in British hands"*).
- `WFLtDYAriCE` (Mr. WWII, `WW2:idea-willowrun` prior Chief inclusion): description explicitly confirms *"A B-24 Liberator rolls out of Ford's Willow Run bomber plant in Michigan"*.
- `eDFAE_g42I0` (After the Smokestacks, `WW2:idea-willowrun` candidate): description explicitly confirms *"During the war, Ford's Willow Run plant in Michigan built a B-24 bomber about once an hour"*.
- `hg9cPdSEPzo` (The Trailer Court, `WW2:idea-willowrun` candidate): description confirms *"in the trailer camps around Ford's Willow Run bomber plant near Ypsilanti"* (war-worker trailer camp focus, not the bomber factory itself).

## Resume instructions (after Pacific reset `2027-01-03T08:00:00Z`)
1. Confirm quota reset via `python3 scripts/topic_wave.py --quota`.
2. Check out branch `origin/gemini/J7685-february-waves` in a clean worktree.
3. Run `WW2:idea-willowrun --pages 3` first on `2027-01-03` (`--out jobs/reviews/J7685/WW2-idea-willowrun_2027-01-03_p3.json`).
4. Split `WW2:idea-fw190 --pages 5` and `WW2:idea-mig15 --pages 5` across subsequent Pacific reset days within the 3,000-unit guard (never overriding the cap or erasing continuation flags).
5. When all 4 subjects are complete (or bounded/unknown limits documented), run `pytest scripts/test_scorecard.py scripts/test_topic_wave.py`, write `jobs/reviews/J7685/REVIEW.md`, open OWB PR, and park for elected Chief review.
