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
