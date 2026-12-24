# J2744 — Post-Airing Verified Cut Provenance, Snapshot/Studio Summary & Mini Handoff

- **Job:** `J2744` (*Readout: 4-6 s drop, stayed-to-watch and APV on the three J2683 Shorts (Supermoon v04, 032 strike-match, 033 Short 2)*)
- **Reference:** Chief ruling [`#6829905842`](https://github.com/TheLaughingGod1986/orbit-with-ben/issues/478#issuecomment-6829905842) (`jobs/reviews/J2683/DECISION.md`), plan `jobs/reviews/J2740/PLAN.md`, pre-air baseline `jobs/reviews/J2744/PRE_AIR_BASELINE.md`, Chief instruction (`claude`, `2026-12-24T10:01Z`: *"Do it now. Two of the three Shorts aired (HXacmpYkXcA, McBNig_XScA) and have settled. The third will not air on YouTube: record that, read the two, close."*)
- **Prepared by:** `macbook-2` (`2026-12-24T10:15Z`), read-only, `£0`. No Studio, YouTube, schedule, visibility, cut, voice or generation change.
- **Why handed off to the Mini:** Pulling the 100-row `audienceWatchRatio` / `relativeRetentionPerformance` curves by `elapsedVideoTimeRatio` and matched-window YouTube Studio stayed-to-watch requires the **Mac mini** (`YT_ANALYTICS_REFRESH_TOKEN_OWB` in `07_Content-Ops/.env` and signed-in Orbit Studio CDP `9223`). On the MacBook, `07_Content-Ops/.env` is absent, `05_Analytics/owb/snapshots/2026-12-24.json` stores `analytics.retention` for longs only (0 Short curves), and the local Orbit Studio Chrome profile redirects to Google sign-in (MacBook never signs in; Chrome was stopped immediately). Everything verifiable without YTA API / signed-in Studio is verified below so the Mini worker only needs to pull the two curves + matched-window Studio figures, append the rows to the preserved `J2683` baseline, write `REVIEW.md` + `sanitized_evidence.json`, and park for the Chief.

---

## 1. Cohort Airing Status (as of `2026-12-24T10:15Z`)

| # | Cohort Short | Labelled Change (`J2683` / `J2740`) | YouTube Status & Publish Time (`UTC`) | Scoring Status (`<100` views = descriptive only) |
|---|---|---|---|---|
| **1** | **Supermoon Dated Short `v04`**<br>`HXacmpYkXcA` (*How Close Will the Supermoon Get on November 24?*) | **Loop tail:** `1.000 s` forward-loop pre-roll (`17.367–18.367 s`; `1.61 s` post-word tail after `"sunset."` at `16.76 s`; no run-on line per Ben's note) | **Public** — aired **`2026-11-19T11:30:24Z`** (`J2883`, `UPLOADS.json`) | **Descriptive only, unscored** (`99` lifetime YTA & Studio views through `2026-12-22`; `98` settled 7-day views `19–25 Nov`; `<100` views in every window) |
| **2** | **`032` Titan Short 1 `v01`**<br>`McBNig_XScA` (*How Would You Light a Fire on Titan?*) | **Second shot:** visibly different visual scale on Shot 2 (`S02_sea` `1.767–4.300 s`, wide Cassini radar hydrocarbon sea plate `PIA20021` vs Shot 1's close-up moving Dragonfly drill `SVS20311`), followed by animated `9:16` code graphic Shot 3 (`S03_airmix` `4.300–7.167 s`, `95% N2 · ~0% O2`) | **Public** — aired **`2026-12-18T11:30:34Z`** (`J3812`, `UPLOADS.json`) | **Scored (sole cohort Short `≥ 100` views)** — **`1,261`** settled YTA views (`18–22 Dec`, 5 reporting days) & `1,261` Studio/public views |
| **3** | **`033` Uranus Short 2 `v02`**<br>`033_short02_ice_giant_surface_v02.mp4` | **Count/scale answer after sentence one:** question in line 1 (`0.08–5.52 s`), first spoken number (`"80%"`) at `~12 s` | **Will NOT air on YouTube.** Built (`J2869`, SHA-256 `279c9531…`, `27.480 s`), reviewed (`J2870`), Ben UAT OK (`15 Nov`), packaged (`J2895`), then Shorts were paused on YouTube by Ben (`22 Dec 2026`). `J2895` updated by `claude` (`2026-12-22T18:04Z`) to `Private, social only, Fri 22 Jan 2027`. | **Did not air on YouTube** — recorded as non-airing; no substitution per J2744 brief and Chief (`2026-12-24T10:01Z`). |

**Effective sample size caveat:** Only **2 of 3** Shorts aired on YouTube (`n = 2` aired, of which only **`n = 1` (`McBNig_XScA`) is scored `≥ 100` views** and `HXacmpYkXcA` at `99` views is descriptive only). Even the full planned `n = 3` could not show cause across differing topics, runtimes (`18.367 s` vs `24.900 s`), slots, and formats; `n = 1` scored Short cannot establish causation for any of the three `J2683` changes, and change #3 (count/scale deferral on `033` Short 2) has **zero YouTube airing observations** from this cohort.

---

## 2. Verified Aired-Cut Hashes, Durations & Cut-Meta Timelines (NAS Verified `2026-12-24`)

### 2.1 File Provenance & SHA-256 Hashes

| Short | Asset | Verified Path (NAS `studio-live`) | Size (B) | Verified SHA-256 | `ffprobe` Duration & Bucket Scale |
|---|---|---|---|---|---|
| **`HXacmpYkXcA`**<br>Supermoon `v04` | Aired MP4 | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-11-24_supermoon/ending_v04_delivery_20261112/06_Final-Exports/owb_dated_2026_11_24_supermoon_v04.mp4` | `45,513,970` | `85eba87339b45a3ec4df6e0396fcbec435c8f0482d84c9e2c39eb665bccc0e68` *(matches `UPLOADS.json`)* | **`18.367000 s`** (`1`b = `0.1837 s`; `5`b = `0.9184 s`; `4.00 s` = `0.2178`; `6.00 s` = `0.3267`) |
| **`HXacmpYkXcA`** | Cut Meta | `…/ending_v04_delivery_20261112/06_Final-Exports/owb_dated_2026_11_24_supermoon_v04_meta.json` | `956` | `05600229f4aee12b4b36e6481147149c11c6ce05bd62df9f93df78caa56fa1c7` | — |
| **`HXacmpYkXcA`** | Cut List | `…/ending_v04_delivery_20261112/07_Edit-Project/assembly_j2478_v04/cuts.json` | `1,789` | `056e8f01dce70e599b37b07c3a52d095ba7bfd48f061c1c91adecb59549ad76c` | — |
| **`HXacmpYkXcA`** | Words JSON | `…/ending_v04_delivery_20261112/02_Voiceover/supermoon_2026_11_24_vo_v02e_words.json` | `2,354` | `ec9b032f5cd46f5e80221ab62357c6f38b7da0e5c1c18c7675d97f74ce1873dd` | — |
| **`McBNig_XScA`**<br>032 Titan `strike_match_fire_v01` | Aired MP4 | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/032_What-Would-Happen-If-You-Landed-On-Titan/10_Shorts/strike_match_fire/06_Final-Exports/032_short_strike_match_fire_v01.mp4` | `28,794,750` | `494f092b857df509e419b2b04967c337acde9af88d362725cd2e94e34acf2386` *(matches `UPLOADS.json`)* | **`24.900000 s`** (`747` f @ `30 fps`; `1`b = `0.2490 s`; `5`b = `1.2450 s`; `4.00 s` = `0.1606`; `6.00 s` = `0.2410`) |
| **`McBNig_XScA`** | Cut Meta | `…/strike_match_fire/06_Final-Exports/032_short_strike_match_fire_v01_meta.json` | `1,987` | `19d9eb8db50f7120ef67bf1bdc3e25920eb3e4185b925384228c874750e0f005` | — |
| **`McBNig_XScA`** | Cut List | `…/strike_match_fire/06_Final-Exports/032_short_strike_match_fire_v01_cuts.json` | `2,623` | `d637ff7f3e88df8d0eaa64429dab0399545162ffdf03241da8fd6c221b18ebb0` | — |
| **`McBNig_XScA`** | Words JSON | `…/strike_match_fire/06_Final-Exports/032_short_strike_match_fire_v01_words.json` | `8,588` | `7c92312d7f58dd558fa04cad6206156fce9dffa97c6c1f1ae62c7ba27930b280` | — |
| **`McBNig_XScA`** | Summary JSON | `…/strike_match_fire/06_Final-Exports/032_short_strike_match_fire_v01_summary.json` | `3,078` | `4c160ca37d9a901f5b53f7bb9be16f09e18eda54f3e4ed60a3736fc7b5c03eca` | — |
| **`033` Short 2 `v02`** *(unaired on YT)* | Unaired MP4 | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short02_ice_giant_surface_v02.mp4` | `25,844,387` | `279c9531f2c89d16fb37e285b6ef981e8db7bf8d2dd1c297b2940bf07daf5468` | **`27.480000 s`** (social-only `J2895`) |
| **`033` Short 2 `v02`** | Cut Meta | `…/10_Shorts/033_short02_ice_giant_surface_v02_meta.json` | `1,432` | `20ea423f8f283675367e440a1ffc099c65760ab7b7293b3f1490a5c44a14ffce` | — |

### 2.2 Actual Aired Cut Timeline for Short 2: `McBNig_XScA` (`032_short_strike_match_fire_v01.mp4`, `24.900 s`)

Supersedes the pre-build `23.64 s` plan in `PRE_AIR_BASELINE.md` §2.3 with the actual aired `v01` cut (`494f092b…`, `73` spoken words, VO onset `0.094 s`, last word `"sky."` ends `23.834 s`, `1.066 s` post-word tail, `1.033 s` forward-loop pre-roll `S10_loop` `23.867–24.900 s`, `0` spoken numbers in the script):

| Timeline Window (s) | Shot Row & Source (`_cuts.json`) | Visual Action & Overlays (`_meta.json` / `_summary.json`) | Spoken Words (`_words.json`) |
|---|---|---|---|
| `0.000–1.767` | `S01_open` (`SVS20311_Dragonfly_Drill_1080.mp4`, video, `1.78×`) | Full-bleed `9:16` moving close-up of NASA Dragonfly surface drill glowing warm orange; hook caption `LAKES OF / METHANE` (`0.00–1.76 s`) | `"Titan"` (`0.094–0.494`), `"has"` (`0.534–0.694`), `"lakes"` (`0.794–1.074`), `"of"` (`1.134–1.234`), `"fuel"` (`1.294–1.614`) |
| **`1.767–4.300`** *(Shot 2 — labelled change; enters `4.0–6.0 s`)* | **`S02_sea`** (`PIA20021_right_panel_1440x1144.jpg`, still, `1.75×`) | Full-bleed Cassini radar wide view of Titan's dark hydrocarbon seas (distinct visual scale from Shot 1's close-up drill) | `"and"` (`1.934–2.114`), `"methane"` (`2.174–2.614`), `"in"` (`2.674–2.734`), `"its"` (`2.774–2.914`), `"sky,"` (`3.014–3.374`), `0.44 s` breath (`3.374–3.814`), `"but"` (`3.814–3.914`), `"almost"` (`3.954–4.234`) |
| **`4.300–7.167`** *(core of `4.0–6.0 s`)* | **`S03_airmix`** (`code_graphic_032_s1_airmix_9x16_v01.mp4`, animated `9:16` code graphic, `1.03×`) | Animated `9:16` gas-composition code graphic + teach overlay **`95% N2 · ~0% O2`** (`4.45–7.05 s`) | `"no"` (`4.374–4.574`), `"oxygen."` (`4.634–5.174`), `0.22 s` breath (`5.174–5.394`), `"Its"` (`5.394–5.574`), `"air"` (`5.674–5.874`), `"is"` (`5.914–6.014`), `"mostly"` (`6.054–6.414`), `"nitrogen."` (`6.454–7.073`) |
| `7.167–11.133` | `S04_rocket` (`SVS20311_Dragonfly_Landed_Closeup.png`, `1.28×`) | Dragonfly landed close-up; title banner `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)` enters at `9.00 s` (`9.00–14.00 s`) | `"If you struck a match or fired a rocket thruster in Titan's atmosphere,"` (`7.294–10.914`) |
| `11.133–13.633` | `S05_haze` (`SVS20311_DF_Open_1080.mp4`, video, `1.78×`) | Moving Titan haze clip; title banner continues through `14.00 s` | `"the fuel around you would not catch fire."` (`11.334–13.534`) |
| `13.633–16.633` | `S06_flip` (`PIA21434.jpg`, `1.67×`) | Cassini Titan plate; title banner clears at `14.00 s` | `"In fact, Titan flips fire backwards."` (`13.754–16.514`) |
| `16.633–18.667` | `S07_titan_sky` (`PIA17177.jpg`, `1.03×`) | Titan atmospheric limb | `"On Titan, if you wanted a flame,"` (`16.734–18.474`) |
| `18.667–21.400` | `S08_o2_tank` (`SVS20311_DF_End_Pan_1080.mp4`, video, `1.78×`) | Moving pan; **payoff starts `18.854 s` (`75.7%` of runtime)** | `"you would have to carry a tank of oxygen on your back"` (`18.854–21.274`) |
| `21.400–23.867` | `S09_methane_sky` (`PIA14922.jpg`, `0.72×`) | Titan sky plate | `"and spray it out into the methane sky."` (`21.554–23.834`) |
| `23.867–24.900` | `S10_loop` (`frame0_return_032_short_strike_match_fire_v01.mp4`, video, `1.78×`) | **`1.033 s`** forward-loop return to Frame 0 (`1.066 s` post-word tail, inside `≤1.2 s` bar) | *(music + visual loop bridge)* |

*(Short 1 `HXacmpYkXcA` cut timeline in `PRE_AIR_BASELINE.md` §2.2 was already verified against the exact uploaded `v04` MP4/meta/cuts/words hashes above; no discrepancies.)*

---

## 3. Existing Snapshot & Studio Summary Figures (as of `2026-12-24`)

From `05_Analytics/owb/snapshots/2026-12-24.json` (`takenAt: 2026-12-24T06:40:10.335Z`, `analytics.through: 2026-12-22`), `05_Analytics/owb/studio_ctr.json` (`readAt: 2026-12-24T07:17:33Z`, lifetime), and `05_Analytics/owb/snapshots/2026-11-25.json` (`through: 2026-11-23`):

| Short | Publish Time (`UTC`) | Matched 5-Day Window (`through: 2026-12-22` parity) | Snapshot YTA (`5 d` / `7 d` / `lifetime`) | Studio Lifetime (`studio_ctr.json`, `2026-12-24T07:17:33Z`) | Traffic Sources (`day1` / `last28`) |
|---|---|---|---|---|---|
| **`HXacmpYkXcA`** *(descriptive `<100`v)* | `2026-11-19T11:30:24Z` | `2026-11-19 .. 2026-11-23` *(5 reporting days)* | **5d snapshot (`2026-11-25.json`):** `69`v, `11 s` AVD, `58.50%` AVP *(re-query settled `19–23 Nov` on Mini)*<br>**7d settled (`J4089`, `19–25 Nov`):** `98`v<br>**Lifetime (`2026-12-24.json`):** `99`v, `9` min, `+1` sub, `13 s` AVD, **`71.70%` AVP** | `99` views, **`40.9%` stayed-to-watch**, `14 s` AVD, **`71.7%` AVP** | **Day 1 (`2026-11-24.json`+):** `YT_SEARCH` `37`, `SHORTS` `23` (`37.7%` — not fed), `YT_OTHER_PAGE` `1` |
| **`McBNig_XScA`** *(scored `≥100`v)* | `2026-12-18T11:30:34Z` | `2026-12-18 .. 2026-12-22` *(5 reporting days; public views flat at `1,261` on 22, 23, 24 Dec)* | **5d & Lifetime (`2026-12-24.json`, `18–22 Dec`):** **`1,261`v**, `169` min, `0` subs, `18 s` AVD, **`73.91%` AVP** | `1,261` views, **`37.3%` stayed-to-watch**, `18 s` AVD, **`73.9%` AVP** | **Day 1:** `SHORTS` `1,199` (`95.8%` — fed), `YT_OTHER_PAGE` `31`, `YT_SEARCH` `19`, `SUBSCRIBER` `2`<br>**Last 28d:** `SHORTS` `1,208`, `YT_OTHER_PAGE` `31`, `YT_SEARCH` `20`, `SUBSCRIBER` `2` |

---

## 4. Exact Remaining Work for the Mac Mini Worker

1. **YouTube Analytics API (`YT_ANALYTICS_REFRESH_TOKEN_OWB` in `07_Content-Ops/.env`):**
   - Check latest settled channel reporting day (`2026-12-22` vs `2026-12-23`) so the matched window length $W$ is the longest settled window both aired Shorts share from their own publish date (5 days: `2026-11-19..2026-11-23` vs `2026-12-18..2026-12-22`; or 6 days if `2026-12-23` is settled).
   - Pull `elapsedVideoTimeRatio`, `audienceWatchRatio`, `relativeRetentionPerformance` (100 rows) + summary metrics (`views`, `estimatedMinutesWatched`, `averageViewDuration`, `averageViewPercentage`, `subscribersGained`) for:
     - `McBNig_XScA`: matched window (`2026-12-18..2026-12-22` or `..23`) and lifetime (`2026-01-01..latest`).
     - `HXacmpYkXcA`: matched window (`2026-11-19..2026-11-23` or `..24`), first 7 full days (`2026-11-19..2026-11-25`), and lifetime (`2026-01-01..latest`).
2. **YouTube Studio read (CDP `9223`, read-only):**
   - Pull matched-window stayed-to-watch (`SHORTS_FEED_IMPRESSIONS_VTR`) and APV for `HXacmpYkXcA` and `McBNig_XScA` (and confirm against lifetime `studio_ctr.json`: `40.9%` / `71.7%` and `37.3%` / `73.9%`).
3. **Compute & Deliver `jobs/reviews/J2744/REVIEW.md` + `jobs/reviews/J2744/sanitized_evidence.json`:**
   - Using exact `ffprobe` durations (`HXacmpYkXcA`: `18.367000 s`; `McBNig_XScA`: `24.900000 s`) and the exact interpolation formula in `PRE_AIR_BASELINE.md` §4:
     - Linearly interpolated `4.00 s → 6.00 s` drop (and rate in `pp/s`) + nearest-bucket `4.0–6.0 s` drop.
     - Steepest 5-bucket drop, bucket span, and exact seconds span.
     - Map both drops onto the verified cut/word timelines in `PRE_AIR_BASELINE.md` §2.2 (`HXacmpYkXcA`) and Section 2.2 above (`McBNig_XScA`).
   - Preserve the `J2683` / `J2741` 9-Short historical baseline table verbatim (do not rewrite it) and append rows for `HXacmpYkXcA` (descriptive `<100`v), `McBNig_XScA` (scored), and `033` Short 2 (did not air on YouTube).
   - State the uncertainty and `n = 1` scored / `n = 2` aired non-causal caveat plainly, archive sanitised raw rows + exact query parameters + UTC retrieval timestamp in `sanitized_evidence.json`, and end parked for the Chief with one `keep` / `drop` / `re-test` recommendation for each of the three changes.
