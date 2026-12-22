# St Nazaire (aW1cF9DPcY8, WW2:005): drop-off read (J6062)

Read 22 Dec 2026, by gemini (worker). Read-only: no Studio edits, no spend. Everything here is a proposal parked for the Chief.

Corrected 22 Dec 2026 by claudecode (J6685) on the Chief's J6062 FIX ruling: inference wording only. The curve is now described in percentage-point changes; claims about individual viewers' paths, cohort-caused exits and the bottleneck verdict are withdrawn. Observed source averages, shot timings, spoken lines, raw evidence and Gemini's perception findings are unchanged.

## Inputs
- `retention_autopsy.py inspect aW1cF9DPcY8 --window 7d --channel ww2`: RSI vs ch / niche — Showings `—/—`, CTR `—/—`, Views `28↓↓/0↓↓` (9 at 7d snapshot vs 23.5 ch median), Avg% `59↑/51→` (35.77% vs 24.94% ch median / 35.0% niche), 0:30 `59↑/59↑` (84.6% vs 57.9% ch median / 60.0% niche), Subs/1k `—/0↓↓` (0.0). Primary bottleneck flagged by inspect: Step 4 (Mid-film cliffs, because Studio Reach impressions/CTR were not in `studio_ctr.json`), while live Studio Reach below shows low showings and CTR (206 impressions, 1.0%); at this sample size neither reading diagnoses a causal bottleneck.
- FOH Studio read-only on CDP 9222 under `~/_desk/locks/studio.lock` + `studio-9222.lock` (`cdp_tabs.reuse_page`, channel verified `UCu94mInMFosxu3W0H6jlI6Q`), lifetime (`1 Dec 2026, 17:00 – 22 Dec 2026, 12:25`): **206 thumbnail impressions**, **1.0% CTR** (205 impressions in funnel → 2 engaged views, 7:26 AVD from impressions, 0.2 h), **21 views**, **10 unique viewers**, **1.4 h** watch time, **5:17 (35%)** AVD, **0** likes/shares/subs, **1** comment. Duration reads `14:47` (retention axis `0:00 – 7:23 – 14:46`); **zero Studio trims**, so live time maps 1:1 to the NAS master (`live_t = master_t`). Evidence: `J6062_evidence/studio_read_2026-12-22.json`.
- Analytics API, WW2 token (`2026-12-01` to `2026-12-22`): lifetime totals (21 views, 83 min, 5:17 / 35.77%), views by traffic source, Suggested source videos, Search terms, External sources, and the 100-point `audienceWatchRatio` curve. Evidence: `J6062_evidence/cohort_2026-12-22.json`.
- Watch clips cut from the NAS master `/Volumes/data/studio-live/ww2/02_Video-Projects/005_St-Nazaire-Raid-HMS-Campbeltown-Dry-Dock/07_Edit/ww2_005_st_nazaire_v05_mix.mp4` (886.21 s, SHA-256 `d766f537...4bdce`, zero trims): the three steepest drop windows from `inspect` (40 s each, 20 s either side: `0:20–1:00`, `1:04–1:44`, `1:58–2:38`) plus the opening `0:00–0:20`, the last observed drop `3:00–3:40`, and the end-screen window `14:06–14:46`. Watched directly by Gemini with moving video + audio (`AUDIO_PERCEIVED yes`, `MOTION_PERCEIVED yes` on all clips) and verified against `ww2_005_en-GB_v02.srt`, `TIMELINE_RESOLVED_v05_J3746.json`, and ffmpeg scene-cut timestamps. Full clip log: `J6062_evidence/GEMINI_WATCH.md`.

## Sample size: read this first
There are **21 views in total** (10 unique viewers). The 100-point curve moves in steps of **0.0769 (7.7 pp)**. That step size does not establish how many unique viewers the curve is built from or exact exit counts, so the drops below are given only as percentage-point changes. As with B-29, every drop below is one or two 7.7 pp steps on a very small sample, not a trend.

| Cohort (1 Dec–22 Dec, Analytics API) | Views | Share | Watch min | Avg view | Avg % |
|---|---:|---:|---:|---:|---:|
| Suggested (`RELATED_VIDEO`, stranger) | 9 | 42.9% | 75 | 8:36 | 58.2% |
| Browse / subscriber feed (`SUBSCRIBER`) | 4 | 19.0% | 0 | 0:28 | 3.2% |
| External (`EXT_URL` — Yahoo Search 100%) | 4 | 19.0% | 4 | 1:13 | 8.3% |
| YouTube Search (`YT_SEARCH`, stranger) | 3 | 14.3% | 0 | 0:00 | 0.0% |
| Direct / unknown (`NO_LINK_OTHER`) | 1 | 4.8% | 3 | 3:08 | 21.3% |
| **Total** | **21** | **100%** | **83** | **5:17** | **35.8%** |

The API does not serve a separate retention curve per cohort (`subscribedStatus` filter returns HTTP 400). Source-level averages cannot establish individual viewers' paths or which cohort caused which step in the aggregate curve. What the API does show, per source:
- **Suggested source videos (9 views).** Average view duration by source video: `wnizjpX1f-I` (The Sun, spy ship drone attack — 2 views, 886 s avg), `Yy5ojK_0Rxk` (Suchomimus, Kerch Strait drones — 1 view, 886 s avg), `fSlnriVvM5c` (World War Explainer, France 6 weeks — 1 view, 886 s avg), `tMmKZhqoNXk` (Conflict & Canvas, Ostend Raid WW1 — 1 view, 886 s avg), `QI6tlLzLULw` (WW2 Roadtrips, Exercise Tiger — 2 views, 9 s avg), `FY9D-R2ORPo` (FOH Higgins Boat — 1 view, 6 s avg), and `VUxkHSo5Ffw` (Ships of War, HMS Campbeltown — 1 view, 53 s avg).
- **Other sources:** Subscribers (4 views, 0:28 avg), External Yahoo Search (4 views, 1:13 avg), Search (3 views, 0:00 avg: `st nazaire raid` 1, `top gun inside the raf` 1, unattributed 1), Direct/unknown (1 view, 3:08 avg). These short averages are consistent with the curve's early drops, but they do not show that these cohorts caused any particular step.

## The observed drops
The curve is monotonically non-increasing (zero rewatch bumps or artifacts). **Every drop in the observed aggregate curve falls in the first 3:24; from 3:24 (`at=0.23`) to 14:46 (`at=1.00`) the observed aggregate curve stays flat at 30.8%.**

| # | Live time | Curve step | Change | Inspect's ranking |
|---|---|---|---|---|
| 0 | 0:09–0:27 | `0.01 → 0.03` (`1.00 → 0.85`) | -15.4 pp (two -7.7 pp steps) | Opening context (not in top-3 gap) |
| **1** | **0:35–0:44** | **`0.04 → 0.05` (`0.85 → 0.69`)** | **-15.4 pp** | **#1, confirmed** |
| — | 0:53–1:11 | `0.06 → 0.08` (`0.69 → 0.54`) | -15.4 pp (two -7.7 pp steps across ch 1→2 turn at 1:01) | Adjacent to #1 / #2 |
| **2** | **1:20–1:29** | **`0.09 → 0.10` (`0.54 → 0.46`)** | **-7.7 pp** | **#2, confirmed** |
| **3** | **2:13–2:22** | **`0.15 → 0.16` (`0.46 → 0.38`)** | **-7.7 pp** | **#3, confirmed** |
| 4 | 3:15–3:24 | `0.22 → 0.23` (`0.38 → 0.31`) | -7.7 pp (at ch 2→3 turn 3:25) | 4th drop (last observed drop) |
| — | 3:24–14:46 | `0.23 → 1.00` (`0.31 → 0.31`) | **0 pp** | Observed aggregate curve flat at 30.8% to the end |

## Per drop: what is on screen and in the voice

### Opening context (`0:00–0:20`; -15.4 pp across `0:09–0:27`)
- **Picture:** Strong 7.0 s full-bleed archival opener (`IWM A 952`, Campbeltown 1940 refit, `0:00.0–0:07.0`), then a hard cut to a **completely static dark-navy map (`G1`, `WHERE THE DOCK SITS / FRANCE'S ATLANTIC COAST`, `0:07.0–0:19.8`) held for 12.83 s** — breaching both Rule 1's ≤8 s opening-schematic cap and ≤12 s static-hold cap (baked in on 25–26 Nov before the 1 Dec Rule 1 tightening).
- **Voice & audio:** Strong hook ("In the early hours of 28 March 1942, an old destroyer flying a German flag steamed up the estuary of the River Loire at almost twenty knots. Her bow was packed with more than four tons of high explosive, set on fuses that could not be stopped."). Slow orchestral string bed enters at `0:11`. Clean delivery, no dead air.

### Drop 1, `0:35–0:44` (watch `0:20–1:00`; -15.4 pp; followed by two -7.7 pp steps at `0:53–1:11`)
- **Picture:**
  - `0:19.8–0:37.8` (**17.92 s**): Busy, high-contrast black-and-white RAF overhead reconnaissance photo (`IWM C 2351`, St Nazaire) held nearly 18 s (exceeding 12 s) with slow zoom and **no callout or highlight** showing which dock or gate in the maze is the 35-foot steel gate.
  - `0:37.8–0:41.8` (4.00 s): Hard cut right inside the drop window to a **completely static navy map (`G3`, `THE THREAT / NORWAY · THE ATLANTIC · ONE DOCK`)** showing two motionless dots (`TIRPITZ, NORWAY` and `ST NAZAIRE`) with no route line or animation.
  - `0:41.8–0:48.4` (6.67 s): `IWM A 22631` (snowy Alten Fjord aerial recon, tiny distant speck).
  - `0:48.4–0:55.4` (7.00 s): `NH 98510` (USS Buchanan 1936 crisp side profile).
  - `0:55.4–1:01.6` (6.17 s): Static flat geometric cross-section (`G2`, `THE ONLY DOCK BIG ENOUGH / A BATTLESHIP IN DRY DOCK`) with yellow `KEEL BLOCKS` — **shown 48 seconds before the narration ever mentions dry blocks (`1:43`)**.
- **Voice & audio:** "Her target was not a ship. It was a door. The door was a steel gate, thirty-five feet thick... Britain had decided that wrecking that one gate was worth risking more than six hundred men, because of a single German battleship sitting a thousand miles away in a Norwegian fjord. This is the story of how one old ship was turned into a bomb, and why the Royal Navy thought it had to close a dock to keep a battleship out of the Atlantic." Gentle orchestral string/piano pad runs cleanly under the narration; ~0.8–1.0 s sentence pauses, no splices or audio faults.
- **Reading:** The viewer gets **30.75 s** across `0:07–0:38` of a frozen map (12.8 s) and an unannotated aerial grid (17.9 s), then another motionless map (`G3`) right as the narrative steps back from the raid hook to the strategic thesis (`0:48–1:01`) and Chapter 2 (`1:01`).

### Drop 2, `1:20–1:29` (watch `1:04–1:44`; -7.7 pp)
- **Picture:**
  - `1:01.6–1:08.7` (7.12 s): `IWM A 22634` (Tirpitz in Kaafjord, aerial smoke-shrouded fjord).
  - `1:08.7–1:14.7` (6.00 s): `IWM A 19624` (bright overexposed Alten Fjord aerial print covered in 5+ large black wartime intelligence arrows pointing at tiny specks — the third aerial snowy Norwegian fjord shot in 33 s).
  - `1:14.7–1:24.6` (9.92 s): `IWM A 7322` (HMS Renown profile, 10 s slow push).
  - `1:24.6–1:37.9` (**13.25 s**): `IWM A 7900` (HMS Victorious flight deck with parked Albacore biplanes, handwritten archive edge mark `0/3/...` on far left) held **13.25 s** (exceeding 12 s) straight across the drop window while Churchill's memo is read.
  - `1:37.9–1:50.4` (12.50 s): `NARA 80-G-13065` (USS Yorktown in Pearl Harbor dry dock — strong, clear photo, though also 12.5 s).
- **Voice & audio:** Strategic context on Tirpitz moving to Norway and Churchill's January 1942 minute ("...the destruction or even crippling of this ship was the greatest event at sea at the present time..."). Same calm string/piano bed, steady British narration, clean audio.
- **Reading:** A single -7.7 pp step here; the visual pacing slows onto a 10 s ship profile + 13.3 s dark flight-deck hold during a quoted memorandum rather than action.

### Drop 3, `2:13–2:22` (watch `1:58–2:38`; -7.7 pp)
- **Picture:**
  - `1:55.9–2:25.5` (**29.62 s**): Return of the **exact same unannotated `IWM C 2351`** overhead reconnaissance photo (78 s after its first use ended), held unbroken for **nearly 30 seconds** with barely perceptible slow zoom and **still no callout or highlight showing where the Normandie dock is** in the aerial clutter!
  - `2:25.5–2:57.3` (**31.83 s**): Hard cut to a **completely motionless flat blue-rectangle diagram (`G5`, `NORMANDIE DOCK / ABOUT 350 METRES BY 50`)** with two yellow `CAISSON` bars and three box labels (`WINDING HOUSE`, `PUMPS`, `WINDING HOUSE`). Zero animation for 31.83 s even while the narrator explains how the caisson rolled sideways on rails out of a recess (no recess, rails, or motion are drawn).
- **Voice & audio:** Explains the Normandie dock's 1930s construction, 350 m × 50 m dimensions, dual dry-dock/lock role, and caissons. Gentle orchestral string swell builds at `2:18–2:38` over the frozen diagram; clean narration, ~0.8–1.0 s pauses.
- **Reading:** **61.45 seconds (`1:55.9–2:57.3`) covered by just two shots** — 29.6 s on a repeated unannotated aerial maze followed by 31.8 s on a frozen rectangle. Checking `TIMELINE_RESOLVED_v05_J3746.json` reveals the exact cause: v05 dropped a planned `80-G-13065` cutaway to prevent a 51 s repeat violation, leaving `G5` as one uninterrupted 31.8 s block.

### Last observed drop, `3:15–3:24` (bonus watch `3:00–3:40`; -7.7 pp) and end screen (`14:06–14:46`)
- **Picture (`3:00–3:40`):** Three straight repeats before Chapter 3 (`3:25`): `IWM A 19624` (`2:57.3–3:05.3`, 8.0 s) → static `G3` Atlantic map (`3:05.3–3:18.1`, **12.75 s**, where another `C 2351` cutaway was dropped in J3746) → `IWM A 22634` (`3:18.1–3:25.7`, 7.6 s). At `3:25.7`, `IWM C 2351` returns for a **third time** — finally with a yellow `NORMANDIE DOCK` callout box — and holds for **31.83 s** (`3:25.7–3:57.5`). The last observed drop falls on the `3:15–3:24` Chapter 2→3 transition.
- **End screen (`14:06–14:46`):** `IWM C 2352` → `NH 98510` → static map `ONE OLD DESTROYER / THE DOCK TIRPITZ NEVER USED` (`14:17–14:37`, 20 s) → `IWM C 3317A` (fade to black at `14:45`). No spoken next-video handoff or subscribe line (built 25–26 Nov before Rule 4's 7 Dec rule). The observed aggregate curve stays flat at **30.8%** through `14:46`.

## Fixes a live film allows (proposals for the Chief)
1. **Studio trim: none.** Fails all three AGENTS retention-trim gates:
   - *Volume:* 21 views / 206 impressions is below the ~100+ views or 300+ impressions bar.
   - *Shape:* no single isolated dead-air cliff — drops are 7.7–15.4 pp steps across `0:09–3:24`, and the observed aggregate curve is flat at 30.8% after 3:24 (Suggested average viewed 58.2%).
   - *Narration:* continuous core story runs over every long hold (`G1` carries the 4-ton explosive hook; `C 2351` carries the 35-foot gate and Normandie dock specs; `A 7900` carries Churchill's quote; `G5` explains the caissons). No whole-sentence trim removes dead air without gutting the story.
2. **Thumbnail / title: do not touch now.** Single thumbnail `N3` (`4 TONS`, LoC `fsa.8e00843` bow crop) was just deployed on **19 Dec 2026 23:30Z** (J6459), with no Test & Compare running, and its 7-day post-swap read is already queued as **J6464** (`20–26 Dec PT`, check-at `2026-12-27T19:00Z`). Also held under the active December breakout plan (`J5436` readout Thu 24 Dec). Wait for J6464 before any packaging change.
3. **Chapters / description: no urgent edit.** Description line 1 already leads with `St Nazaire Raid` (J4632) and the 9 chapter titles are clear. Leaving them untouched avoids confounding J6464.
4. **End screen & card: no change.** Already paired in J5072 (7 Dec) to `qfc6EBStOfo` (Atlantic Black Pit) + Best for Viewer + Subscribe at `14:26–14:46`, with an info card at `13:17` (`797 s`) pointing to `qfc6EBStOfo`.
5. **Overall: leave the live film alone and let J6464 evaluate the 19 Dec N3 swap.** With 21 views and 206 impressions there is **insufficient evidence to diagnose a causal bottleneck**. Observed: reach is low (206 impressions, 1.0% CTR, 2 engaged views from impressions over 21 days); the aggregate curve drops 69.2 pp by 3:24 and is then flat at 30.8%; Suggested views average 58.2% viewed.

## Lessons for new films (for the Chief to verify against WW2 RULES/LEARNINGS)
- **Existing Rule 1 already catches the main holds** (`≤8 s` opening schematic, `≤12 s` single-photo/schematic holds, `≥60 s` repeat gap) — 005 was cut on 25–26 Nov before those caps took effect on 1 Dec.
- **Re-run the ≤12 s hold gate *after* repeat-gap fixes.** In `TIMELINE_RESOLVED_v05_J3746.json`, deleting repeat cutaways without substituting fresh photos or animated diagram beats turned `G5` into a 31.8 s frozen block and `G3` into a 12.8 s static hold. A repeat-gap fix must replace, never merely merge into a >12 s hold.
- **Annotate dense aerial reconnaissance on its *first* appearance.** `IWM C 2351` appeared unannotated for 17.9 s (`0:20`) and 29.6 s (`1:56`) before finally receiving its `NORMANDIE DOCK` pointer at `3:25`.
- **Sync diagram reveals to the exact narration beat.** `G2` (`KEEL BLOCKS`) appeared at `0:55`, 48 s before keel blocks were spoken (`1:43`), and `G5` never animated the sideways-rolling caissons while the voice described them moving on rails.
