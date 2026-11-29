# Orbit With Ben: weekly growth audit appendix, 28 Nov 2026

Companion evidence & provenance appendix for `05_Analytics/weekly_audit/OWB_2026-11-28.md` (`J3997`, PR `#1429`, worker `gemini`). £0 spend; no live-video, Studio, schedule, or `AGENTS.md` change; no public playback.

## A1. Full-cut identity & SHA-256 provenance (verified against upload receipts)

Opening perceptual hash (`gate_shorts_open.py` `dhash` near `0.3 s`) is **not** used to establish full-file identity. Every mature row below is matched by YouTube video ID and full-file SHA-256 between its upload receipt, `00_Brand/Channel-Setup/social/UPLOADS.json`, and the measured local `.mp4` on the Mac mini.

| Video ID | Upload receipt (`PACKAGE_UPLOAD_RESULT_*`) | Verified uploaded file | Receipt & `UPLOADS.json` SHA-256 (matched to local file) | Verified `ffprobe` runtime | Cut-list provenance |
|---|---|---|---|---:|---|
| `93JL_IK57EM` (YR4) | `jobs/reviews/J2228/PACKAGE_UPLOAD_RESULT_2026-11-07T04-51-51-259Z.json` | `00_Brand/Channel-Setup/audits/APOPHIS_REPLICATION_TEST_2026-10/06_Final-Exports/owb_ar1_2024_yr4_moon_v06.mp4` | `3e6803ba5630351515333dc51a406d2d7921dcba434bd6e65760e979e9694fd0` | **`19.367 s`** (`19.37 s`) | `assembly_j1468/ar1/cuts.json` (7 cuts, corroborated by `J2415` QA sweep on `3e6803ba` & `scdet` estimate) |
| `2YiV_zDgLJg` (Muons) | `02_Video-Projects/024_What-Happens-If-You-Travel-Near-Light-Speed/10_Shorts/fri06_muons_ground/11_Upload-Package/PACKAGE_UPLOAD_RESULT_2026-11-21T12-59-53-474Z.json` | `02_Video-Projects/024_What-Happens-If-You-Travel-Near-Light-Speed/10_Shorts/fri06_muons_ground/06_Final-Exports/fri06_muons_ground_v06.mp4` | `5c85e4430ccd035adb35532291cf5626a5b1d6a8684d8acda213b24c4c378eee` | **`22.200 s`** (`22.20 s`) | Exact `cuts_v06.json` + `fri06_muons_ground_v06_meta.json` (`sha256` match) |
| `Dm4xsF1Ateg` (Equator) | `02_Video-Projects/027_What-If-Earth-Stopped-Spinning/10_Shorts/lift_equator_weight/11_Upload-Package/v07-J1100/PACKAGE_UPLOAD_RESULT_2026-11-05T23-38-06-882Z.json` | `02_Video-Projects/027_What-If-Earth-Stopped-Spinning/10_Shorts/lift_equator_weight/06_Final-Exports/earth_equator_weight_v07.mp4` *(corrected from `v07_PHONE.mp4`, which is the un-uploaded `0a81bbf3...` proxy)* | `7d07deafbd4e242384aa35ffc8bf10d670c5e1f961c1f0c2ecc2b2159ea9c649` | **`22.967 s`** (`22.97 s`) | `cuts_v05.json` picture lineage (`J1100` `v07` `picture_raw.mp4`), corroborated by `ffmpeg scdet` (threshold 8) estimate on `v07.mp4`: `2.3, 6.1, 9.4, 12.9, 16.2, 19.2, 21.97 s` |
| `_dVWVUnbDzA` (ISS) | `00_Brand/Channel-Setup/audits/APOPHIS_REPLICATION_TEST_2026-10/11_Upload-Package/owb_ar2_iss_2030_deorbit/PACKAGE_UPLOAD_RESULT_2026-11-15T09-59-36-641Z.json` (`J2880` swap superseding `xdurJQcoiGM` `v13`) | `00_Brand/Channel-Setup/audits/APOPHIS_REPLICATION_TEST_2026-10/06_Final-Exports/owb_ar2_iss_2030_deorbit_v14.mp4` *(pre-swap `J2550` meta listed old `xdurJQcoiGM` id with the identical SHA-256)* | `e9f2c5330f4e57c066742e932774bc67d6af87399cd6ea3a53a0f6a085041287` | **`18.400 s`** (`18.40 s`) | Exact `jobs/reviews/J2550/iss_v14/cuts_v14.json` + `owb_ar2_iss_2030_deorbit_v14_meta.json` (`sha256` match) |
| `GbELka8Yu9U` (Moon–Jupiter, **provisional `<48 h`**) | Not registered in `UPLOADS.json` as of 28 Nov | Unverified / pending | Unknown (not matched in this pass) | Unknown (`launch` file says `20 s`; unverified by `ffprobe`) | Excluded from mature cohort; deferred to `J4003` (29 Nov 09:00Z / 1 Dec 09:00Z) |

## A2. Published-cut timing, opening rules & YTA retention breakdown (4 newly matured Shorts)

All ratio-to-time conversions below multiply `elapsedVideoTimeRatio` by each Short's **verified `ffprobe` file runtime** (not rounded seconds or raw VO length). Stayed-to-watch (`studio_ctr.json`, feed swipe rate) is distinct from YTA `audienceWatchRatio` (retention among viewers who started watching).

| Field | `93JL_IK57EM` (YR4) | `2YiV_zDgLJg` (Muons) | `Dm4xsF1Ateg` (Equator) | `_dVWVUnbDzA` (ISS) |
|---|---|---|---|---|
| Verified runtime (`ffprobe`) | `19.367 s` | `22.200 s` | `22.967 s` | `18.400 s` |
| Frame 0 source | Composite moving 3D asteroid over translating Apollo 11 Moon still `as11-44-6667.jpg` (`zoom 1.70`, `motion 16.34`, `f0diff 4.95`); hook `HIT THE / MOON?` | Moving video (`Gerst_Earth_timelapses_2017.webm`, `offset 39.0 s`, `upscale 1.765`, `motion 29.49`, `f0diff 6.14`) | Moving video (`ISS_sunrise_to_sunset.ogv`, `offset 28.3 s`, `motion 21.08`, `f0diff 6.10`); hook `0.5% LIGHTER AT THE EQUATOR` | Animated 3D ISS video (`J1849` `opening_1080x1920.mp4`, `motion 31.0`, `f0diff 7.52`); hook `OCEAN CRASH / ~2031` |
| First-word onset (VO / gate) | `0.00 s` `"Asteroid"` (`0.04 s` gate) | `0.10 s` `"Particles"` (`0.08 s` gate; `pause_trim_meta.json`: no trim applied) | `0.06 s` `"Why"` (`v07_meta.json`; `0.03 s` gate; `0.00 s` ASR) | `0.12 s` `"NASA"` (`0.07 s` gate) |
| Subject & surprise onset (distinct from first word) | Subject `"Asteroid 2024 YR4"` `0.00–3.02 s`; surprise/verb `"will skim past the Moon"` **`3.02–4.60 s` (`>1.5 s`)** | `"passing through you"` `1.42–2.34 s`; titled noun **`"Muons"` delayed to `4.82–5.32 s` (`>1.5 s`)** after **`1.08 s` silence** (`3.74–4.82 s`) | `"weigh less"` `0.50–1.08 s`; `"Earth's equator?"` **`1.40–2.24 s` (`>1.5 s`)**, then `0.83 s` pause (`2.24–3.07 s`) | `"plans to crash"` `0.44–1.20 s`; subject noun **`"the space station"` `1.24–2.22 s` (ends `>1.5 s`)** |
| First cut | `2.40 s` (`assembly_j1468/ar1/cuts.json`) | `3.00 s` (`cuts_v06.json`) | `2.30 s` (`cuts_v05.json` + `v07.mp4` `scdet` estimate) | `2.40 s` (`cuts_v14.json`) |
| Longest plate hold | `3.60 s` (`2.40–6.00 s` `e000868` & `11.60–15.20 s` `as11-44-6667`) | `4.00 s` (`18.20–22.20 s` `s06_gerst` end-card shot; body holds `3.80 s`) | `3.80 s` (`2.30–6.10 s` `s02_noaa_earth`) | `3.80 s` (`10.97–14.77 s` `Gerst_Earth_timelapses_2017.webm`; Shots 2–4 `2.40–10.97 s` are 3 pans of one still `e002130.jpg`) |
| Payoff start (& % of runtime) | `"It will miss"` `12.14 s` (**`62.7%`**; `H40` table `12.17 s`; `"21,200 km"` `13.62–15.96 s`) | `"At nearly light speed…"` `11.84 s` (**`53.3%`**; `"clocks run slow"` `13.22 s` = `59.5%`, `"reach the ground."` `15.08 s` = `67.9%`) | Direct answer `"You weigh about half a percent less there."` `3.07 s` (**`13.4%`**; `"half a percent less"` `3.79–5.01 s` meta / `3.50–4.86 s` ASR); bulge reason `16.9–21.97 s` | `"into the empty South Pacific."` `12.98–14.68 s` (**`70.5%–79.8%`**; `ar2_nemo` overlay `10.98–14.68 s`) |
| Meta-promise present? | **No** (verified in `CHIEF_H40_VO_LOCK.md` & `words.json`) | **No** (verified in `words.json`; has spoken full-film CTA `16.90–20.82 s` + end card `16.90–21.05 s`) | **No** (verified in `v07_meta.json` & `v07_AAC_ASR.json`) | **No** (verified in `CHIEF_H40_VO_LOCK.md` & `words.json`) |
| Last line loops into line 1? | **Yes (written loop):** `"Look up knowing…"` (ends `18.06 s`, `1.31 s` tail) → `"Asteroid…"`; `short_c37` visual loop PASS | **No spoken loop:** ends on spoken CTA `"The full film, What Happens If You Travel Near The Speed Of Light?"` (`20.82 s`, `1.38 s` tail) | **No spoken loop:** ends `"The whole planet bulges."` (`21.97 s` meta / `21.64 s` ASR, `1.00 s` tail); `h43-LOOP` visual loop PASS | **Yes (written loop):** `"Look up and watch it cross the sky, because…"` (`words.json` ends `18.32 s`; `gate_v14` `tail_gap 1.24 s` after `"sky"`) → `"NASA plans…"` |
| Steepest YTA single-step drop (verified runtime) | **`0.30→0.31` (`5.81–6.00 s`)**: `100.25% → 96.25%` (`−4.00 pp`); steepest 5-bucket `0.21→0.26` (`4.07–5.04 s`, `−14.50 pp`); ends `48.50%` (`84.30%` rel) | **`0.19→0.20` (`4.22–4.44 s`)**: `114.68% → 108.26%` (`−6.42 pp`); steepest 5-bucket `0.18→0.23` (`4.00–5.11 s`, `−20.19 pp`); ends `35.78%` (`83.14%` rel) | Descriptive only (`35` Studio v `<100`, 13-viewer steps): `0.23→0.24` (`5.28–5.51 s`, `−15.39 pp`); ends `30.77%` | **`0.04→0.05` (`0.74–0.92 s`)**: `148.45% → 142.70%` (`−5.75 pp`); steepest 5-bucket `0.02→0.07` (`0.37–1.29 s`, `−18.37 pp`); ends `58.63%` (`73.38%` rel) |
| On screen & spoken at steepest drop | End of Shot 2 (`GSFC_20171208_Archive_e000868.jpg`, `2.40–6.00 s`, + `ar1_date` `22 DEC 2032` overlay `2.05–7.46 s`) at `6.00 s` cut to `e001939`; VO `"22nd,"` (`5.40–6.48 s`) | `s02_graphic` (`code_graphic_024_fri06_muons_v05_scale.mp4`, `3.00–6.80 s`) during **`1.08 s` VO silence** (`3.74–4.82 s`) between `"here."` and `"Muons"` | Descriptive only (`s02_noaa_earth`, `2.30–6.10 s`, pause after `"there."` `5.27–5.95 s` meta) | `ar2_J1849_opening` (`0.00–2.40 s` animated ISS) while VO speaks `"plans to crash"` (`0.44–1.20 s`) |
| 60% rules check | Breaks surprise `≤1.5 s` (`3.02 s`) & raw-video frame 0 (composite on still); passes onset, Cut 1, hold, no meta-promise | Titled subject `"Muons"` delayed to `4.82 s`, Cut 1 on `3.00 s` boundary, spoken CTA / no loop; passes video frame 0, onset, no meta-promise | Too few (`<100` v); `"equator?"` ends `2.24 s`, early payoff (`13.4%`), no spoken loop; passes video frame 0, onset, Cut 1, hold, no meta-promise | Subject `"space station"` finishes `2.22 s > 1.5 s` & 3D animation frame 0 (not real camera video); passes onset, Cut 1, hold, no meta-promise |

## A3. Full 14-day mature (`≥48 h`) cohort vs separate provisional (`<48 h`) reads

**Eligibility threshold:** Mature = public `≥48 h` at `studio_ctr.json` read (`2026-11-28T07:14:24Z`), i.e., published `≤2026-11-26T07:14:24Z` inside the 14-day window (`14–25 Nov`). Judged = mature AND `≥100` Studio views (`<100` = `too few`, descriptive only).

| Cohort group | Video ID | Published (UTC) | Age at read | Studio v | Stayed (60% target) | Avg viewed (70% target) | Lab status |
|---|---|---|---:|---:|---|---|---|
| Prior week (14d) | `RT-ec4_GcOk` | `2026-11-14T11:30Z` | `13.8 d` | 1,270 | 50.7% **WATCH** | 100% **LOOP** | In `LEARNINGS.md` (21 Nov) |
| Prior week (14d) | `aEfdxex__Bo` | `2026-11-16T11:30Z` | `11.8 d` | 481 | 37.4% **MISS** | 150% **LOOP** | In `LEARNINGS.md` (21 Nov) |
| Prior week (14d) | `9q_OvQ1Rd8Y` | `2026-11-17T11:30Z` | `10.8 d` | 281 | 27.7% **MISS** | 104% **LOOP** | In `LEARNINGS.md` (21 Nov) |
| Prior week (14d) | `dH_yCRmzkMo` | `2026-11-18T11:30Z` | `9.8 d` | 27 | 92.3% **too few** | 79% **too few** | In `LEARNINGS.md` (21 Nov) |
| Prior week (14d) | `HXacmpYkXcA` | `2026-11-19T11:30Z` | `8.8 d` | 99 | 40.9% **too few** | 70% **too few** | In `LEARNINGS.md` (21 Nov) |
| **New mature** | `93JL_IK57EM` | `2026-11-20T11:30Z` | `7.8 d` | 1,025 | 42.6% **MISS** | 81% **PASS** | Added (28 Nov) |
| **New mature** | `2YiV_zDgLJg` | `2026-11-21T13:23Z` | `6.7 d` | 283 | 46.1% **WATCH** | 74% **PASS** | Added (28 Nov) |
| **New mature** | `Dm4xsF1Ateg` | `2026-11-23T11:30Z` | `4.8 d` | 35 | 40.6% **too few** | 59% **too few** | Added (28 Nov) |
| **New mature** | `_dVWVUnbDzA` | `2026-11-25T11:30Z` | `67.7 h` | 1,222 | 44.7% **MISS** | 86% **PASS** | Added (28 Nov) |

- **Totals (mature `≥48 h` only):** New this week = **4 mature** → **3 judged** (`0/3` stayed PASS: `1` WATCH, `2` MISS; `3/3` avg viewed PASS, `0` LOOP) + `1` too few. Full 14-day = **9 mature** → **6 judged** (`0/6` stayed PASS: `2` WATCH, `4` MISS; `6/6` avg viewed `≥70%`: `3` LOOP, `3` PASS) + `3` too few.

**Separate provisional `<48 h` observations (EXCLUDED from mature cohort totals; deferred to `J4003`):**

| Video ID | Published (UTC) | Age at `28 Nov 07:14Z` | Studio v | Provisional stayed | Provisional avg viewed | Missing / unknown fields |
|---|---|---:|---:|---|---|---|
| `GbELka8Yu9U` | `2026-11-26T11:30Z` | `43.7 h` (`<48 h`) | 1,162 | 33.9% (ungraded) | 69% (ungraded) | Mature `≥48 h` Studio read, YTA retention curve, verified file runtime/SHA-256/cuts |
| `aAUgIGEuPwQ` | `2026-11-27T11:30Z` | `19.7 h` (`<48 h`) | 197 | 30% (ungraded) | unavailable | Mature `≥48 h` Studio read, avg viewed %, YTA curve |

## A4. Competitors (30-day `yt-dlp` metadata, read 28 Nov 2026; descriptive only)

Thumbnails were **not** inspected this run (titles, lengths, upload dates, views, and age-adjusted views/day only). Observations are descriptive and do not establish causal effects of title framing.

| Channel | Upload date · Video ID · Title · Length · Views · Views/day | Descriptive note |
|---|---|---|
| Astrum | `2026-11-26` `oe7ot4_DI1I` *Scientists Just Announced There Could Be Life on Venus* `28:50` · `1.15M` · `574k/d`<br>`2026-11-24` `cldstYb9RaA` *We Finally Saw a Supernova Exploding…* `51:45` · `864k` · `216k/d`<br>`2026-11-18` `NiVGpee8M7s` *What Voyager 1 Found Beyond the Edge of Our Solar System* `31:25` · `2.94M` · `294k/d`<br>`2026-11-11` `MS8eLbSvb3c` *1000s of Our Galaxy's Pulsars Are Missing…* `23:21` · `518k` · `30k/d`<br>`2026-11-04` `aCZosHTmyPY` *We Found a Chemical on Titan…* `29:10` · `1.60M` · `67k/d` | Highest velocity on Venus life and Voyager 1; recent-discovery phrasing is common in this month's top uploads (descriptive only). |
| History of the Universe | `2026-11-27` `Wp8cvXLdKyw` *What Happens If You Just Keep Going?* `58:29` · `115k` · `115k/d` (prior upload 8 Oct, outside 30 d) | Single upload in 30 d; journey-scale shape parallels `J01`. |
| SEA | No public upload in 30 d (newest public: `2026-10-25` `-nIsOi-tVKM` *The Real Largest Star* `30:14` · `382k` · `11k/d`; newest item members-only) | Nothing new in window. |
| Kurzgesagt | `2026-11-10` `fEjvSbI_PT4` *Dying Is Complicated* `14:00` · `6.68M` · `371k/d` (27 Oct upload outside 30 d) | Non-space upload this month. |
| melodysheep | `2026-11-04` `XfXdF53wtBE` *THE FIRST SECOND: Official Trailer* `2:07` · `720k` · `30k/d` (prior 16 Jun) | Trailer only. |

## A5. Quarantined metrics & `J4003` follow-up bounds

- **Query bounds:** YTA `last7` = `2026-11-19` to `2026-11-25` (snapshot `2026-11-27`, settled to `25 Nov`); YTA `last28` = `2026-10-29` to `2026-11-25`; Studio `studio_ctr.json` = lifetime read at `2026-11-28T07:14:24Z`.
- **Quarantined rows:** `ffYKoNVPoqg` (`last7`: `5 v / 1,045 min / 330,002%`; `last28`: `115 v / 1,054 min / 6,786%`; Studio: `115 v / 6,785% / 1,289 s`) and `iyvWYFP_ETA` (`5 v / 2,243%`). Channel 7d sum (`2,687` v) vs per-video 7d sum (`1,512` v) remains unreconciled.
- **Follow-up (`J4003`, dependent on `J3997`):** First read-only refresh at `2026-11-29T09:00Z` for a timestamped `≥48 h` `GbELka8Yu9U` Studio read and settled check of quarantined metrics; retry `2026-12-01T09:00Z` alongside Learning 40 if still unavailable.

## A6. Detailed weekly findings retained from the worker report

## 0. First-day checks (`launch_check.py report`, 28 Nov)
- 18 OWB videos checked; **6 weak on `main` → 5 weak after record repair** (`ffYKoNVPoqg`, `B1z2dv7m7Vk`, `uhZSRcvngvE`, `dH_yCRmzkMo`, `HXacmpYkXcA`). Shared by 3+: **`stage: not shown` on 5/5 weak vs 0/13 others** (same pattern as last week; covered by Rule 35 & Learning 40; no new rule proposed). No weak start has an empty `Done` line.
- **`Dm4xsF1Ateg`** (*Why Do You Weigh Less at Earth's Equator?*, 23 Nov, 35 Studio v): **it was fed** (`27/30 = 90.0%` first-day Shorts feed, `J3444`, 26 Nov; low volume, not absent feed distribution). Its stale Related fault (repaired `J3439`, verified `J3444`) is moved to `resolvedFaults` (`Dm4xsF1Ateg.json`), changing its launch status from `fault` to `usual`. `93JL_IK57EM` already had no active fault (resolved 21 Nov).
- Strong 6 h starts: `_dVWVUnbDzA` ISS **906 v** (typical 210), `GbELka8Yu9U` Moon–Jupiter **528 v**, `2YiV_zDgLJg` Muons **236 v**, `93JL_IK57EM` YR4 **179 v**.

## 1. What moved (read-only YTA settled through 25 Nov; Studio `2026-11-28T07:14Z`)
| Metric | This week | Prior | Change / note |
|---|---:|---:|---|
| 7d views (19–25 Nov) | **2,687** | 2,577 (12–18 Nov) | **+4.3%** (per-video sum `1,512`; denominator gap unreconciled) |
| 7d watch min / AVD | 1,426 min (**quarantined**) | 542 min / 28 s | **Withdrawn:** `1,045` min sit on `ffYKoNVPoqg` (`5` v); `1,426 / 2,687 = 31.8 s`, not `76 s`; ex-`ffYKoNVPoqg` ≈ `381` min (**no retention gain shown**) |
| 28d views (29 Oct–25 Nov) | **10,595** | 5,080 (1–28 Oct) | **+109%** (prior week's 28d: `10,967`, window shifted); Nov 1–25 vs Oct 1–25: `8,855` vs `3,077` (**+188%**) |
| 28d watch min / subs | 2,733 min (**quarantined**) · +10/−5 subs | 776 min · +6/−2 subs | `1,054` min sit on `ffYKoNVPoqg` (`115` v); net **+5 subs** (7d `+3/−1`) |
- **Shorts vs longs (28d):** Shorts `10,500` v (`99.1%`), `+10` subs. Longs **`95` v**, `145` min, `0` subs, `22.0%` avg viewed (`7d`: `34` v). Recent longs remain near-invisible: `027` `6bbbvfCx6zY` `10` Studio v / `16` impr / `0%` CTR; `032` `T3cBBss1F60` `5` v / `16` impr / `0%` CTR.
- **Data quarantine (`J4003` refresh 29 Nov 09:00Z / retry 1 Dec 09:00Z):** `ffYKoNVPoqg` reads `5 v / 1,045 min / 330,002%` (YTA 7d), `115 v / 1,054 min / 6,786%` (YTA 28d), and `6,785% / 1,289 s` in Studio; `iyvWYFP_ETA` (`5 v / 2,243%`) is also implausible. All affected aggregates stay quarantined.
- **Traffic & search (28d):** SHORTS `9,467` (`89.4%`), YT_SEARCH `873` (`8.2%`, up from `776`), other `255`. Top/new terms (tiny 2–8 view samples): `shooting stars` 8, `pluto heart/pluto's heart` 6, `pluto projector` 5, `live moon today from earth` 4, `jupiter robot` 4, `supermoon` 3, `moon 2040` 3, `titan moon of saturn` 3, `where is voyager 1 right now 2026` 3, `2024 yr4` 2, `2032 asteroid` 2, `earth vs venus` 2.

## 2. Shorts lab + two-target check (mature threshold: `≥48 h` at `28 Nov 07:14Z`, judged `≥100` Studio v)
**All 4 newly matured Shorts verified by upload receipt + local SHA-256 (exact full-cut identity; see appendix).** Stayed-to-watch (feed swipe metric) is tracked separately from YTA audience retention (`audienceWatchRatio`, viewers who started watching; times converted with verified `ffprobe` runtimes).

| Mature Short (pub date · verified dur) | Studio v | Stayed (60%) | Avg viewed (70%) | Steepest YTA drop (verified runtime) & content |
|---|---:|---|---|---|
| `93JL_IK57EM` YR4 (20 Nov · `19.37 s`) | 1,025 | 42.6% **MISS** | 81% **PASS** | `0.30→0.31` (**`5.81–6.00 s`**, `−4.00 pp`): Shot 2 Moon still `e000868` + `22 DEC 2032` overlay at `6.00 s` cut, VO `"22nd,"` (`5.40–6.48 s`) |
| `2YiV_zDgLJg` Muons (21 Nov · `22.20 s`) | 283 | 46.1% **WATCH** | 74% **PASS** | `0.19→0.20` (**`4.22–4.44 s`**, `−6.42 pp`): `s02_graphic` during **`1.08 s` silence** (`3.74–4.82 s`) after `"here."` before `"Muons"` |
| `Dm4xsF1Ateg` Equator (23 Nov · `22.97 s`) | 35 | 40.6% **too few** | 59% **too few** | Descriptive only (`<100` v; 13-viewer curve, `5.28–5.51 s`); fed `90.0%` d1 (`J3444`) |
| `_dVWVUnbDzA` ISS (25 Nov · `18.40 s`) | 1,222 | 44.7% **MISS** | 86% **PASS** | `0.04→0.05` (**`0.74–0.92 s`**, `−5.75 pp`): `J1849` animated ISS open (`0–2.4 s`), VO `"plans to crash"` (`0.44–1.20 s`) |

- **Mature cohort totals (excluding `<48 h` provisionals):**
  - **This week's 4 newly matured (`20–25 Nov`):** **3 judged (`≥100` v)** + `1` too few (`Dm4xsF1Ateg`). Judged: stayed **0/3 PASS** (`1` WATCH, `2` MISS); avg viewed **3/3 PASS** (`0` LOOP).
  - **Full 14-day mature (`14–25 Nov`, 9 Shorts):** **6 judged (`≥100` v)** + `3` too few (`HXacmpYkXcA` 99 v, `Dm4xsF1Ateg` 35 v, `dH_yCRmzkMo` 27 v). Judged: stayed **0/6 PASS** (`2` WATCH, `4` MISS); avg viewed **6/6 ≥70%** (`3` LOOP, `3` PASS). Zero reached 60% stayed (5 weeks running).
- **Separate provisional `<48 h` reads (excluded from mature totals; deferred to `J4003`):** `GbELka8Yu9U` Moon–Jupiter (pub `26 Nov 11:30Z`, `43.7 h` at `28 Nov 07:14Z`; `1,162` v, `33.9%` stayed, `69%` viewed; YTA curve & cut provenance unknown/pending); `aAUgIGEuPwQ` (`19.7 h`; `197` v, `30%` stayed, avg viewed unavailable).
- **Opening-rules & hypothesis read:** All 4 verified cuts have fast VO onset (`0.00–0.12 s`) and zero meta-promise, **but none satisfied every 60% subject/surprise or raw-video rule**: `93JL_IK57EM` puts `"will skim past the Moon"` at `3.02–4.60 s` (`>1.5 s`) over a composite-on-still open; `_dVWVUnbDzA` finishes `"space station"` at `2.22 s` (`>1.5 s`) on a 3D animation; `2YiV_zDgLJg` delays `"Muons"` to `4.82 s` (`>1.5 s`, Cut 1 `3.00 s`, spoken CTA, no loop). Topic/promise and opening framing remain **hypotheses** — not proven causes — and timing effects (including small Cut-1 shifts) are neither proven nor ruled out here. No re-cut proposed (all Shorts through 30 Nov are public or locked).
- **Longs working/not working:** No long reached `100` new impressions this week; prior rankings stand (`b8-X_FyJnHM` `3.5%` CTR, `VBaYRPp85Sw` `25.2%` AVD; `Mo93x0fxB1Q` `0.0%`).

## 3. Competitors (30 d `yt-dlp` metadata, 28 Nov; descriptive only, thumbnails uninspected)
- **Astrum:** 5 uploads; highest velocity on recent-discovery topics — `oe7ot4_DI1I` Venus life (`574k/d`, `28:50`), `NiVGpee8M7s` Voyager 1 (`294k/d`, `31:25`), `cldstYb9RaA` Supernova (`216k/d`, `51:45`). **HOTU:** 1 upload `Wp8cvXLdKyw` *What Happens If You Just Keep Going?* (`115k/d`, `58:29`). **Kurzgesagt:** 1 non-space upload `fEjvSbI_PT4` (`371k/d`, `14:00`). **melodysheep:** 1 trailer `XfXdF53wtBE` (`30k/d`, `2:07`). **SEA:** 0 public uploads in 30 d. Descriptive only; table does not prove framing causes velocity.

## 4. Production suggestions (advisory only) & Learnings
- **Suggestions (non-authorising; `034`/`J01` scheduled, `064` locked; search counts 2–8/term):** (1) `028` (`F-jImX5h7ws`, 29 Nov) Shorts: keep `J3121` spacing (Rule 35); (2) `064` (16 Dec): note small-sample search terms (`earth vs venus`, `titan moon of saturn`), keep Rule 38 no-agenda open; (3) `034` (13 Dec): keep `"Pluto's Heart"` early (`6` searches); (4) Dec dated Shorts (`2026-12-07` Roman+): keep moving frame 0, early subject+surprise, and `<0.4 s` pre-payoff silences (Learning 39); (5) `J01` (8 Dec): note HOTU's `"keep going"` journey shape.
- **3 unlocked ideas (Jan 2027 search method & Rule 34 pause apply):** (1) *Where Will the ISS Crash, and When?* long; (2) *What Voyager 1 Found at the Edge*; (3) *Could There Be Life on Venus?*.
- **Learnings (`LEARNINGS.md` updated):** **Learning 42 marked `dropped`** per Chief ruling (`REVIEW_02.md`): overlapping, unregistered proposal with no eligible unbuilt Shorts; no causal claim about a `0.4 s` cut difference; descriptive observations retained; no speculative `J01`/`064` Shorts created. **Learnings 39–40 preserved intact** (`2YiV_zDgLJg`'s `1.08 s` silence at `3.74–4.82 s` adds descriptive context to Learning 39).

---

## A7. `J4003` mature Moon–Jupiter & anomaly refresh (29 Nov 2026, 09:55–09:59Z)

Read-only follow-up to `J3997` (`worker: macbook-2`; £0 spend; zero Studio writes, live-video edits, public playback, rule promotions, or raw account exports; compact channel-only evidence in `jobs/reviews/J4003/EVIDENCE_2026-11-29.json` & `EVIDENCE_2026-11-29.md`). Verified channel: Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`). All 28 Nov baseline rows in Sections A1–A6 — including the `28 Nov 07:14Z` `43.7 h` provisional `GbELka8Yu9U` row — remain preserved separately above.

### A7.1 `GbELka8Yu9U` verified full-cut provenance & mature `≥48 h` read

- **Full-cut identity (corrects A1's 28 Nov "not registered in `UPLOADS.json`" note):**
  - Upload receipt: `02_Video-Projects/_dated_shorts/2026-11-30_moon-jupiter/11_Upload-Package/PACKAGE_UPLOAD_RESULT_2026-11-16T13-09-39-951Z.json` (`platformPostId: GbELka8Yu9U`, `uploadJob: J2942`).
  - Registered in `00_Brand/Channel-Setup/social/UPLOADS.json` (`registeredAt: 2026-11-16T13:09:39.856Z`).
  - Verified uploaded file: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-11-30_moon-jupiter/06_Final-Exports/owb_dated_2026_11_30_moon_jupiter_v01.mp4`.
  - **Triple-matched SHA-256** (receipt = `UPLOADS.json` = `v01_meta.json` = measured NAS `.mp4`): `b0050a0a3e3a83da004dc62f23fd220d2a7fdd316020b2c9b24b66fdedc11344`.
  - **Verified `ffprobe` runtime:** **`19.500 s`** (`19.500000 s`, `585` frames at `30 fps`, `1080×1920`, `49,678,743` bytes).
  - **Cut-list & VO provenance:** `assemble_j2916.py` (`SHOT_BOUNDS`, 9 cuts), `owb_dated_2026_11_30_moon_jupiter_v01_meta.json`, `moon_jupiter_2026_11_30_vo_v02_words.json` (`47` words, `18.480 s` VO + `1.020 s` forward-loop tail).

| Field | `GbELka8Yu9U` (Moon–Jupiter — mature `≥48 h` at `29 Nov 09:55Z`) |
|---|---|
| Published (UTC) & age at read | `2026-11-26T11:30:39Z` · **`70.4 h`** at live Studio read (`2026-11-29T09:55:08Z–09:55:19Z`; corroborated at `67.7 h` by `studio_ctr.json` `07:13:35Z`: `1,169 v / 34.1% / 15 s / 79%`) |
| Preserved `<48 h` provisional read (separate) | `2026-11-28T07:14:24Z` (`43.7 h < 48 h`): `1,162` Studio v, `33.9%` stayed, `69%` viewed (`13 s` AVD), ungraded |
| Mature Studio read (`Since published`) | **`1,170` views** (`1,165` at exact `48.0 h`), **`399` engaged views** (`34.10%` of views; `395` at `48.0 h`), **`34.2%` stayed** (`65.8%` swiped; **MISS** vs `60%`), **`79%` avg viewed / `0:15` AVD** (**PASS** vs `70%`), `2.1 h` watch time displayed, `6` likes, `0` subs, `96.4%` Shorts feed (**FED**), `3.2%` search, `0.4%` other |
| Settled YTA (`2026-11-29.json`, `through 2026-11-27`) | Partial Day 1 (`2026-11-26` populated; `27–28 Nov` pending settlement): `762` views, `73` min, `0` subs, `13 s` AVD, `69.17%` APV (`731` `SHORTS` = `95.9%`, `28` `YT_SEARCH`, `3` `YT_OTHER_PAGE`) |
| Frame 0 source | Full-bleed Juno Jupiter cloud bands still (`PIA22946`) composited with rotating 4K SVS 5587 Nov 30 Moon (`motion 10.65`, `f0diff 3.25`, hook `FORTY TIMES WIDER` `0.00–2.00 s` — composite on still, not raw camera video) |
| First-word onset & subject/surprise timing | First word `"Jupiter"` `0.10 s` (`0.05 s` gate); `"Jupiter passes one"` `0.10–1.44 s` (`≤1.5 s`), `"finger from the Moon"` `1.56–2.52 s` (`>1.5 s`), `"on November 30th."` `2.70–4.00 s`; all pre-payoff VO silences `≤0.38 s` (`<0.4 s`, Learning 39 compliant) |
| First cut & longest hold | Cut 1 **`2.567 s`** (`≤2.8 s`, distinct scene `s01` `PIA22946`+Moon → `s02` `moon.8001` craters); longest hold **`3.167 s`** (`10.500–13.667 s` `s06` `GSFC_20171208_Archive_e001939`, `≤4.0 s`) |
| Payoff, meta-promise & loop | Payoff *"Yet Jupiter sits two thousand times farther…"* starts **`10.66 s`** (`54.7%` of `19.50 s`; `"over 700 million kilometers away."` `13.92–16.44 s` = `71.4%–84.3%`); **no meta-promise**; **no spoken grammatical loop** (complete-sentence ending *"Look south in the morning sky."* `16.82–18.44 s`, `1.06 s` tail gap; `1.000 s` forward-loop visual crossfade `18.50–19.50 s`, `short_c37` visual loop PASS) |
| Steepest retention drop (`Studio 100-pt curve`) | Studio `hub_engagement` 100-bucket curve (`29 Nov 09:55:14Z`, `399` engaged views, `0.00–19.50 s`; note: not YTA API `audienceWatchRatio`, which `analytics-snapshot.ts` fetches only for longs): starts `140.97%`, holds `131.55%` at `2.95 s`, ends `43.51%`. **Steepest 1-bucket drop:** `idx 28→29` (`5.52–5.71 s`): `101.02% → 96.44%` (`−4.58 pp`). **Steepest 5-bucket drop:** `idx 25→30` (`4.92–5.91 s`): `111.20% → 93.64%` (`−17.56 pp`). |
| On screen & spoken at steepest drop | `s03` (`4.200–5.733 s`, NASA Blue Marble Earth `e002130`, zero overlay) cutting at `5.733 s` to `s04` (`PIA26077` + `11:1` Earth disc) while VO speaks *"a grape,"* (`4.88–5.58 s`), `0.28 s` pause (`5.58–5.86 s`), *"Jupiter"* (`5.86–6.24 s`). Retention drop tracks retained viewers, not feed swipes. |
| 60% rules check | Passes VO onset (`0.10 s`), Cut 1 (`2.567 s`), hold (`3.167 s`), no meta-promise, and `<0.4 s` pre-payoff silences; breaks raw-video frame 0 (composite on still) and finishes `"finger from the Moon"` at `2.52 s > 1.5 s`; descriptive only. |

### A7.2 Updated mature (`≥48 h`) cohort totals & remaining provisionals (`29 Nov 09:59Z`)

- **J3997 audit week with `GbELka8Yu9U` promoted (`20–26 Nov` newly matured):** **5 mature** (`93JL_IK57EM`, `2YiV_zDgLJg`, `Dm4xsF1Ateg`, `_dVWVUnbDzA`, **`GbELka8Yu9U`**) → **4 judged** (`≥100` v) + `1` too few (`Dm4xsF1Ateg`, `35` v). Judged: stayed **0/4 PASS** (`1` WATCH, `3` MISS); avg viewed **4/4 PASS** (`0` LOOP).
- **Cumulative audit-window mature cohort (`14–26 Nov`, 10 mature Shorts):** **7 judged** (`≥100` v) + `3` too few (`HXacmpYkXcA` `99` v, `Dm4xsF1Ateg` `35` v, `dH_yCRmzkMo` `27` v). Judged: stayed **0/7 PASS** (`2` WATCH, `5` MISS); avg viewed **7/7 ≥70%** (`3` LOOP, `4` PASS).
- **Rolling 14-day mature window as of `29 Nov 09:55Z` (`15–27 Nov` published `≤ 27 Nov 09:55Z`, rolling off `14 Nov` `RT-ec4_GcOk` at `14.9 d`):** **9 mature** → **6 judged** (`0/6` stayed PASS: `1` WATCH, `5` MISS; `6/6` avg viewed `≥70%`: `2` LOOP, `4` PASS) + `3` too few.
- **Still provisional `<48 h` as of `29 Nov 09:59Z` (excluded from mature totals):**
  - `aAUgIGEuPwQ` (pub `2026-11-27T11:30:05Z`, **`46.5 h < 48 h`**; matures `29 Nov 11:30:05Z`): `279` Studio v (`79` engaged), `29.2%` stayed (ungraded), `77%` avg viewed (`0:18` AVD, ungraded).
  - `MScK2CK2ZFg` (pub `2026-11-28T11:30Z`, **`22.5 h < 48 h`**; matures `30 Nov 11:30Z`): `413` Studio v (`133` engaged), `30.9%` stayed Overview / `30.8%` Engagement (ungraded), `0:14` AVD, avg % viewed & retention curve not ready yet.

### A7.3 Anomaly refresh (`ffYKoNVPoqg`, `iyvWYFP_ETA`), query bounds & denominators

- **Query bounds:**
  - Settled YTA `05_Analytics/owb/snapshots/2026-11-29.json` (`takenAt: 2026-11-29T06:40:11.295Z`, API `through: 2026-11-27`, last settled calendar day in `channel_daily.json`: `2026-11-26`): `last7` = `2026-11-21..27` (populated `21–26 Nov`); `last28` = `2026-10-31..27` (populated `31 Oct–26 Nov`).
  - Live Studio CDP 9223 (`2026-11-29T09:55:06Z–09:59:24Z`): per-video `Since published` windows and channel 28d Overview (`2026-10-31..2026-11-27`, all 28 calendar days populated including `27 Nov = 648` views).
- **`ffYKoNVPoqg` (Titan Short) — RECONCILED / CLEARED:** YouTube scrubbed the `24 Nov` `5`-view / `1,045`-min / `330,002%` spike across both YTA and Studio. YTA `last7` (`21–27 Nov`) is now `None` (`0` views); YTA `last28`/lifetime = **`110` views, `9` min, `9 s` AVD, `52.02%` APV**; `channel_daily.json` `2026-11-24` revised from `39 v / 1,049 min` → **`34 v / 4 min`** (exact `−5 v / −1,045 min`); live Studio (`09:55Z`) = **`110` views, `48` engaged views** (`43.6%`), `46.9%` stayed, `0.2 h` WT, **`0:09` AVD, `52%` APV**, with `0` on `24 Nov` in the daily AVD chart (max `11.28 s`).
- **`iyvWYFP_ETA` (Mars Night Short) — PERSISTS ON 23 NOV, KEEP QUARANTINED:** YTA `last7` (`21–27 Nov`) still reports **`5` views, `9` min, `583 s` AVD, `2,242.75%` APV** (`last28`/lifetime: `1,079` v / `147` min / `17 s` / `67.60%`). Live Studio (`09:55Z`: `1,079` views, `441` engaged views [`40.9%`], `38.9%` stayed, `2.5 h` WT, `0:17` AVD, `67%` APV) isolates the exact hourly step at **`2026-11-23T14:30:10Z` (`+5` views / `+1` engaged view)** and still shows **`583,116 ms` (`583.1 s`)** in the daily AVD chart. All watch-minute / AVD / APV aggregates covering `23 Nov` (`19–25 Nov`: revised from `1,421` to `376` min [`~367` min ex-23 Nov `iyvWYFP_ETA`]; `21–26 Nov`: `306` min; `31 Oct–26 Nov`: `1,643` min; `iyvWYFP_ETA` lifetime `147` min) **remain quarantined** pending independent review / Chief clearance.
- **Channel vs per-video view sum reconciliation (100% resolved):** J3997's `2,687` channel 7d vs `1,512` per-video 7d discrepancy came from comparing `28 Nov` `channel_daily` (including `25 Nov = 1,175` views) against `2026-11-27.json` `06:40Z` `last7` (missing `25 Nov`): `2,687 − 1,175 = 1,512` exact. In `2026-11-29.json`, `channel_daily` and per-video sums match to the exact view: `21–26 Nov` **`2,416 = 2,416`** (`306` vs `300` min integer rounding) and `31 Oct–26 Nov` **`10,760 = 10,760`** (`1,643` vs `1,638` min). Adding Studio's `27 Nov` (`648` views) gives `10,760 + 648 = 11,408`, matching Studio's channel 28d total (`11,408`) to the exact view.
- **Views vs engaged-view denominators:** Shorts `views` count every playback start (including swipes); `engaged views` count retained starts (`GbELka8Yu9U` `399/1,170 = 34.1%`; `ffYKoNVPoqg` `48/110 = 43.6%`; `iyvWYFP_ETA` `441/1,079 = 40.9%`); `stayedToWatch` (`34.2%`, `46.9%`, `38.9%`) is Shorts-feed impressions VTR only. AVD and APV use **`engaged views`** as the denominator — directly proven by `iyvWYFP_ETA` `23 Nov` (`+5` views / `+1` engaged view / `583.116 s` → reported AVD `583 s`, not `116.6 s`).

### A7.4 Learning 40 coordination (no test changes, no rule promotion)

- Learning 40 (`05_Analytics/LEARNINGS.md` row 40) remains **unchanged** (`test`, readout `2026-12-01`): `_dVWVUnbDzA` (25 Nov, mature `1,226 v / 44.2% / 86%`), `GbELka8Yu9U` (26 Nov, now mature `70.4 h`, `1,170 v / 34.2% / 79%`, distinct Cut 1 `2.567 s`), and `MScK2CK2ZFg` (28 Nov, provisional `22.5 h`, `413 v / 30.9%`, matures `30 Nov 11:30Z`).
- No dedicated `2026-12-01` Learning 40 readout job is currently in `jobs/queue.json` (`J4005` holds until `2026-12-03T18:00:00Z` for Rule 16). Flagged for Chief / review lane: a `2026-12-01 09:00Z` read-only pass can score Learning 40 once `MScK2CK2ZFg` matures and re-verify `iyvWYFP_ETA` (23 Nov spike) plus `GbELka8Yu9U` full settled YTA (`26–28 Nov`). Independent review required before any rule promotion or un-quarantine.
