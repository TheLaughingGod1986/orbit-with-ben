# Appendix: OWB weekly audit 5 Dec 2026 (J4853 / J4857 rev 2 + rev 3)

Evidence folder: `05_Analytics/weekly_audit/evidence_2026-12-05_J4857/`.

## A. Direct reads, request parameters, and provenance (5 Dec 2026 UTC)

- **Daily coverage (`14:11Z`, `daily_0901_1204.json`, `windows.json`):** Analytics v2 `reports` (`ids=channel==MINE`, `dimensions=day`, `startDate=2026-09-01`, `endDate=2026-12-04`, metrics `views,estimatedMinutesWatched,subscribersGained,subscribersLost`) returned 93 rows ending **2026-12-02**; **2026-12-03 and 2026-12-04 were not yet returned**. No zero rows were inserted and no tracker output was edited. Settled complete 7 d (`2026-11-26..2026-12-02`) = **3,118** views vs **2,679** (`2026-11-19..2026-11-25`, **+16.4%**); settled complete 28 d (`2026-11-05..2026-12-02`) = **10,897** vs **7,377** (`2026-10-08..2026-11-04`, **+47.7%**); 28 d net subs = **+4** (+7 gained / −3 lost) vs **+5** prior (**down 1**). Aggregate (no `day` dimension) views match daily sums; 7 d watch minutes differ (314 summed vs 318 aggregate), keeping the 28 Nov watch-time/retention quarantine active alongside `ffYKoNVPoqg` and `iyvWYFP_ETA`.
- **Snapshot reconciliation:** `05_Analytics/owb/channel_daily.json` (5 Dec) labels its window "through 3 Dec" but holds only 6 rows for `2026-11-27..2026-12-02` (2,310 views) and 27 rows for `2026-11-06..2026-12-02` (10,890 views), matching the per-video snapshot sums on the shared days. Comparing that 6-row sum with a 7-day window produced the withdrawn −14% draft figure.
- **All 8 retention curves (`14:40:14Z`, `curves8_2026-12-05.json`, `curves8.py`, `lab2.py`, `lab_rows_v2.json`):** Analytics v2 `reports` queried for every cohort ID (`metrics=audienceWatchRatio,relativeRetentionPerformance`, `dimensions=elapsedVideoTimeRatio`, `filters=video==<id>`, `startDate=2026-10-01`, `endDate=2026-12-04`, `sort=elapsedVideoTimeRatio`), plus matching basic-metric queries (`views,averageViewDuration,averageViewPercentage,subscribersGained`). All 8 returned 100 curve rows; none were unavailable. Earlier 3-ID `curves_2026-12-05.json` is retained unchanged for provenance.
- **Cohort (`cohort.json`, `videos_meta.json`):** Data API v3 walk of uploads playlist filtered to public OWB Shorts (`≤180 s`) published `2026-11-21T00:00Z..2026-12-03T07:07:40Z` (`≥48 h` old at the `2026-12-05T07:07:40.464Z` Studio read). Deduplicated to **8 unique IDs** (rev 2 removed duplicate `aAUgIGEuPwQ` and `xvarZP2aYyE` entries). `71tXqugE-AI` (3 Dec 11:30Z, 43.6 h), `5qw8oW5Pwpc` (4 Dec 11:30Z, 19.6 h), and `BTuL_QBbEgY` (5 Dec) are excluded as `<48 h` old at the read.
- **Traffic, search terms, subs by video, Shorts vs longs (`traffic_2026-12-05.json`):** 28 d settled window `2026-11-05..2026-12-02`. Shorts 10,807 views (1,461 min) vs longs `videoOnDemand` 90 views (102 min). Traffic: `SHORTS` 9,592; `YT_SEARCH` 1,059; `YT_OTHER_PAGE` 111; `NO_LINK_OTHER` 71; `SUBSCRIBER` 27; `EXT_URL` 10; `RELATED_VIDEO` 9; `NOTIFICATION` 7; `YT_CHANNEL` 6; `END_SCREEN` 2; `SHORTS_CONTENT_LINKS` 2; `PLAYLIST` 1.
- **Competitors (`14:17Z`, `competitors_2026-12-05.tsv`, `competitors_fetch_log.txt`):** `yt-dlp --skip-download` on `/videos` stopping before `2026-11-05`. Ten saved third-party thumbnails kept locally at `~/_desk/J4857/comp/thumb/` (not committed) and inspected as stills. SEA: `@SEAscience` has no videos tab; `@SEA` resolves to `UCG9ShGbASoiwHwFcLcAh9EA` with 3 undated `subscriber_only` previews and newest public upload ("The Real Largest Star") before 5 Nov — positive read of 0 public uploads. melodysheep (`UCR9sFzaG9Ia_kXJhfxtFMBA`) newest upload ("THE FIRST SECOND: Official Trailer") also predates 5 Nov.

## B. Full 8-Short exact-cut fields, receipts, tied drops, and six 60%-rule checks

Machine-verified evidence: `cuts.tsv` (all 8 MP4 SHA-256 hashes verified against upload receipts/registers in `lab2.py`), `lab_rows_v2.json` (exact `ffprobe` durations vs raw API lengths preserved separately; all 99 single-step and 95 five-step intervals checked for exact ties; `<100` views ungraded), `cutfields.json` (`cutfields.py` scdet/RMS/ASR output; note `scdet=10` missed 4 dark sky cuts on `xvarZP2aYyE`, so authoritative `cuts_v04.json` governs), and `cut_fields_8_summary.json`. Earlier 5 Shorts cite verified `05_Analytics/LEARNINGS.md` rows 175–183; new 3 Shorts (`aAUgIGEuPwQ`, `xvarZP2aYyE`, `BLCuJ4EKic4`) are fully documented in `LEARNINGS.md` rows 184–186 with inspected `f0`/`fend` stills (no audio/motion perception claimed).

| ID (film) | Verified SHA-256 (prefix) & receipt | Frame-0 source / type (zoom if still) | Onset / Cut 1 / Max hold | Payoff (s, %) / Meta-promise / Loop | 1-bkt & 5-bkt steepest drops (exact dur; ties) | Six 60%-rule check (R1–R6) |
|---|---|---|---|---|---|---|
| `2YiV_zDgLJg` (024) | `5c85e443` · `PACKAGE_UPLOAD_RESULT_2026-11-21T12-59-53-474Z.json` + `UPLOADS.json` (row 175) | Moving video `Gerst_Earth_timelapses_2017.webm` (1.765×, motion 29.49) | 0.10 s (0.08 gate) / 3.00 s / 4.00 s (end card; body ≤3.80 s) | 11.84 s (53.3%) / No / **No loop** (spoken CTA + end card 16.9–21.1 s) | 1-bkt: `0.19→0.20` (4.22–4.44 s, −5.94 pp); 5-bkt: `0.18→0.23` (4.00–5.11 s, −20.34 pp) | R1/R3/R4/R6 PASS; **R2 FAIL** (`Muons` 4.82 s); **R5 FAIL** (CTA/end card) |
| `Dm4xsF1Ateg` (027, 38 v too few) | `7d07deaf` · `v07-J1100/PACKAGE_UPLOAD_RESULT_2026-11-05T23-38-06-882Z.json` + `UPLOADS.json` (row 176) | Moving video `ISS_sunrise_to_sunset.ogv` (motion 21.08) | 0.06 s (0.03 gate) / 2.30 s / 3.80 s | 3.07 s (13.4%; bulge 16.9 s) / No / Visual loop PASS, non-grammatical spoken end | **5-way tie** 1-bkt −11.11 pp (`0.01→0.02`, `0.07→0.08`, `0.20→0.21`, `0.23→0.24`, `0.80→0.81`); 5-bkt `0.19→0.24` (4.36–5.51 s, −27.77 pp) | R1/R3/R4/R6 PASS; **R2 FAIL** (`equator` 2.24 s); R5 PARTIAL (ungraded <100 v) |
| `_dVWVUnbDzA` (030 AR2) | `e9f2c533` · `UPLOADS.json` + `PACKAGE_MANIFEST.json` + `J2880` `PACKAGE_UPLOAD_RESULT_2026-11-15T09-59-36-641Z.json` (row 177) | Animated 3D ISS video `opening_1080x1920.mp4` (motion 31.0) | 0.12 s (0.07 gate) / 2.40 s / 3.80 s (3 pans of `e002130.jpg` 2.40–10.97 s) | 12.98 s (70.5%) / No / Spoken + visual loop (`…because…` → `NASA`, tail 1.24 s) | 1-bkt: `0.04→0.05` (0.74–0.92 s, −5.39 pp — **retention decline**, not feed swipe); 5-bkt: `0.02→0.07` (0.37–1.29 s, −17.64 pp) | R1/R3/R5/R6 PASS; R2 PARTIAL (`space station` 2.22 s); R4 18.40 s (16–19 s gate) |
| `GbELka8Yu9U` (dated) | `b0050a0a` · `PACKAGE_UPLOAD_RESULT_2026-11-16T13-09-39-951Z.json` + `UPLOADS.json` (row 179) | Moving composite Juno `PIA22946` + rotating 4K SVS 5587 Moon (motion 10.65) | 0.10 s (0.05 gate) / 2.57 s / 3.17 s | 10.66 s (54.7%; 700M km 71.4%) / No / Visual loop PASS (1.00 s, tail 1.06 s), non-grammatical spoken end | 1-bkt: `0.29→0.30` (5.65–5.85 s, −4.59 pp); 5-bkt: `0.26→0.31` (5.07–6.04 s, −17.39 pp) | R1/R3/R6 PASS; **R2 FAIL** (`Moon` 2.52 s); R4 19.50 s; R5 PARTIAL |
| `aAUgIGEuPwQ` (026) | `228cb06d` · `J1101_v04_swap/PACKAGE_UPLOAD_RESULT_2026-10-28T15-54-09-734Z.json` + `UPLOADS.json` (row 184) | Moving SDO video `GSFC_20160426_SDO_m12224_SolarFlare.mp4` (2.08×, motion 12.93, dark 24.3%, hook `SUN TO A / GRAPEFRUIT?`) | 0.02 s (0.023 gate) / 2.37 s / 3.10 s (all 8 cuts moving video) | 16.49 s (70.5%) / No / Visual loop PASS (`loop_diff 0.61`, zero CTA, tail 0.99 s), non-grammatical spoken end | 1-bkt: `0.18→0.19` (4.21–4.45 s, −8.86 pp); 5-bkt: `0.18→0.23` (4.21–5.38 s, −18.99 pp) | R1/R3/R4/R6 PASS; **R2 FAIL** (`Sun/grapefruit` 2.02–3.23 s); R5 PARTIAL |
| `MScK2CK2ZFg` (030 AR3) | `64e148d4` · `UPLOADS.json` + `J2415_QA_SWEEP_INVENTORY_2026-11-08.json` (row 183 / J4089) | Moving NOAA video `NOAA_sat_eclipse_2024_notext` (hook `MIDDAY TURNS / PITCH BLACK`) | 0.00 s / 2.40 s / 4.50 s (`ar3_03` >4.0 s) | 10.18 s (59.7%; 6m23s 67.7–80.6%) / No / Complete sentence (J2229 dropped loop tail; zero CTA) | 1-bkt: `0.25→0.26` (4.27–4.44 s, −7.50 pp); 5-bkt: `0.24→0.29` (4.10–4.95 s, −27.50 pp) | R1/R6 PASS; **R2 FAIL** (`midday` 2.36–4.44 s); **R3 FAIL** (4.50 s hold); R4 17.07 s; **R5 FAIL** (no spoken loop) |
| `xvarZP2aYyE` (028) | `65e58aea` · `J1102_v04_swap/PACKAGE_UPLOAD_RESULT_2026-10-28T16-00-57-941Z.json` + `UPLOADS.json` + `v04_meta.json` (row 185) | Moving ESO video `eso_lasilla_ntt.mp4` (1.78×, motion 10.73, dark 35.6% >30%, roof edge + sky, hook `10 COMETS / A YEAR`; no comet until 9.00 s) | 0.008 s (0.00 gate) / 2.53 s / 3.40 s tied (`cuts_v04.json`) | 16.26 s (73.1%) / No / Visual loop PASS (`loop_diff 0.80`, zero CTA, tail 0.99 s), non-grammatical spoken end | **single exact max** 1-bkt −5.27 pp (`0.21→0.22` 4.67–4.89 s), with **near-ties −5.26 pp** (within 0.02 pp, not exact ties) at `0.22→0.23` 4.89–5.11 s, `0.33→0.34` 7.34–7.56 s); 5-bkt `0.18→0.23` (4.00–5.11 s, −23.69 pp) | **R1 FAIL** (dark roof 35.6%, not subject); **R2 FAIL** (`Gliese 710` 1.50–2.49 s + 0.34 s gap); R3/R4/R6 PASS; R5 PARTIAL |
| `BLCuJ4EKic4` (032 Test A) | `ea9f4386` · `07_Upload-Package_J3508_v01/PACKAGE_UPLOAD_RESULT_2026-11-24T11-05-14-748Z.json` + `UPLOADS.json` (row 186) | Moving cover video `SVS20311_DF_End_Pan_1080.mp4` (1.78×, motion 14.51, 0/30 padded, hook `STEP OUT / ON TITAN?`) | 0.13 s (0.11 gate) / 2.47 s / 3.70 s (6/11 body cuts static stills incl. 2.47–6.90 s) | 23.46 s (78.2%) / No / **FAIL** (text end card `"Full film on the channel"` 28.93–30.00 s; no spoken loop; tail 1.19 s) | **3-way tie** 1-bkt −6.33 pp (`0.14→0.15` 4.20–4.50 s, `0.19→0.20` 5.70–6.00 s, `0.20→0.21` 6.00–6.30 s); **4-way exact tie** 5-bkt −21.52 pp (`0.13→0.18`, `0.16→0.21`, `0.17→0.22`, `0.19→0.24`; 3.90–7.20 s) plus near-tie −21.51 pp at `0.18→0.23` | R1/R3(timings)/R6 PASS; **R2 FAIL** (`Titan` 3.35–3.83 s + 0.52 s pause); **R4 Test A exempt** (30.00 s); **R5 FAIL** (end card in last 2 s) |

## C. Descriptive CTR/retention rankings and explicit 28 Nov comparison (`rankings_2026-12-05.json`)

- **CTR source note:** YouTube Analytics v2 API does not expose video impressions or impressions CTR; Studio lifetime `05_Analytics/owb/studio_ctr.json` (`2026-12-05T07:07:40.464Z`) is the sole CTR read. It is a single lifetime read, so no 7-day impression change is measured or claimed (J4857 rev3 removed an unsupported 7-day impressions claim).
- **Longs CTR (`≥100` lifetime impressions, `n=7` of 21):** `Js6EQJ8qDi8` 4.7% (256 imp, 30 v, 15.7% APV); `b8-X_FyJnHM` 3.4% (118 imp, 17 v, 3.4%); `REXYxuLOBoI` 2.4% (207 imp, 48 v, 26.2%); `Yk1tLh23rko` 2.2% (268 imp, 16 v, 2.8%); `VBaYRPp85Sw` 2.0% (1,329 imp, 232 v, 24.0%); `55AEQwvs36g` 2.0% (1,281 imp, 218 v, 15.2%); `ziKBPJ6FY0U` 1.3% (155 imp, 41 v, 20.0%). **Tiny recent long samples excluded from ranking:** `rVqgtkBV3jc` (64 imp, 1.6%, 4 v), `c5AdqQsnnys` (57, 3.5%, 15 v), `6bbbvfCx6zY` (30, 6.7%, 12 v), `T3cBBss1F60` (22, 0%, 5 v), `F-jImX5h7ws` OWB:028 (57, 0%, 5 v), `G5uMANXHtNU` OWB:031 (32, 3.1%, 4 v).
- **Mature 28 d Shorts (`2026-11-05..2026-12-03T07:07:40Z`, `≥100` Studio views, `n=14` non-quarantined; 28 Nov quarantined `ffYKoNVPoqg` 52.0% & `iyvWYFP_ETA` 67.6% excluded from retention):**
  - *Viewed % top 3:* `aEfdxex__Bo` 150.7% (481 v, moving ESO sky + question), `9q_OvQ1Rd8Y` 104.3% (281 v, 16.4 s seamless forward loop), `RT-ec4_GcOk` 100.8% (1,270 v, Mars helicopter concrete number hook). *Bottom 3:* `BLCuJ4EKic4` 47.5% (635 v, 30 s slow setup + static stills 2.47–6.90 s + end card), `xvarZP2aYyE` 60.0% (353 v, dark observatory roof open, delayed comets to 9 s), `T9fVlG3CCzU` 66.3% (1,286 v, static still open + meta-promise + 3 s silent tail).
  - *Stayed % top 3:* `B1z2dv7m7Vk` 52.7% (110 v, moving rover + `14 YEARS`), `RT-ec4_GcOk` 50.7% (1,270 v, `72 FLIGHTS`), `T9fVlG3CCzU` 49.8% (1,286 v, `NOT A STAR`). *Bottom 3:* `BLCuJ4EKic4` 11.7% (635 v, 5.2 s sentence-1 question), `9q_OvQ1Rd8Y` 27.7% (281 v, static still + calendar dateline open), `aAUgIGEuPwQ` 29.1% (278 v, scale metaphor completes 3.23 s).
- **Comparison vs 28 Nov audit (`OWB_2026-11-28.md`):** 7 d views 3,118 vs 2,687 (+16.0%; +16.4% vs matched 2,679); 28 d views 10,897 vs 10,595 (+2.9%; +47.7% vs matched 7,377); net subs +4 vs +5 (down 1); longs 90 vs 95; launch checks 26/8 weak (5 "not shown") vs 18/5 weak (5 "not shown"); mature fortnight Shorts judged cohort 0/7 stayed ≥60% & 5/7 viewed ≥70% vs 0/6 stayed & 6/6 viewed on 28 Nov.

## D. Canonical launch notes reconciled (`scripts/launch_check.py note`)

Recorded in `05_Analytics/owb/launch/` via `scripts/launch_check.py note` (Chief-authorised in `jobs/reviews/J4857/REVIEW.md`; no manual tracker edits; J4746 hold untouched):
- `71tXqugE-AI`: J4599 reconciled — accepted behind/small-pool start (81 vs 110 typical at 6 h); no live repair.
- `G5uMANXHtNU`: J4502 reconciled (PR #1718) — 48-hour read USUAL (3 views, 29 impressions, 3.4% CTR, no setup faults), superseding 6-hour small-pool read; 7-day read due 9 Dec 2026 after 18:00Z.
- `5qw8oW5Pwpc`: J4764 reconciled — missing Studio Related link fault remains open; **J4746** is sole repair owner under its existing Google reauthentication hold (unchanged; repair not done).

## E. Prior partial draft (PR #1730 head `1d46b60`, superseded; kept verbatim for provenance)

> # Orbit With Ben: weekly growth audit, 5 Dec 2026 (J4853, partial)
> 
> Worker claudecode. £0 spend; no Studio, publish or live-video change; no public playback. Sources: `05_Analytics/owb/channel_daily.json` and snapshot `2026-12-05.json` (YouTube Analytics through **3 Dec**, read-only tracker), `studio_ctr.json` (Studio read 5 Dec 07:08Z), `launch_check.py report` (5 Dec), yt-dlp public metadata (5 Dec).
> 
> ## What moved (vs 28 Nov audit)
> 
> | | This week | Last audit | Move |
> |---|---:|---:|---|
> | 7-day views (27 Nov–3 Dec) | **2,310** | 2,687 (19–25 Nov) | **−14%** (−32% vs 20–26 Nov, 3,386) |
> | 28-day views (6 Nov–3 Dec) | **10,890** | 10,595 | +2.8% |
> | 7-day watch minutes | 217 | (quarantined) | — |
> | Net subs, 28 d | +4 (21 total) | +5 | flat |
> | Longs, 28 d views | **90** of 10,890 | 95 | longs still ~1% |
> 
> Shorts carry the channel (7 d: 2,301 Shorts / 9 longs). Week-on-week fall: no Short this week matched ISS (1,126) or Moon–Jupiter (1,203); best was Titan `BLCuJ4EKic4` at 635.
> 
> **Longs, impressions CTR (Studio):** 032 Star-enters `F-jImX5h7ws` 57 impressions, 0% CTR, 5 views; `G5uMANXHtNU` (Magnetic flip long) 32 impressions, 3.1%. Still too small for a packaging verdict; the long problem is reach (impressions), not CTR.
> 
> ## First-day checks (launch_check, 26 OWB checked, 8 weak)
> 
> Shared by 3+ weak starts: **stage "not shown" 5 of 8 weak vs 0 of 18 others** (same pattern as last week, covered by Rules 35/40 — no new rule proposed); "opener-strong" 5/8 vs 4/18 (looks like a label artefact, not a cause — flag for Chief); reupload 4/8 vs 8/18; length 3/8 vs 4/18. New this week: **Magnetic-flip Short `5qw8oW5Pwpc` is `fault`** and long `G5uMANXHtNU` + Roman `71tXqugE-AI` are "behind, small pool". Not checked here whether their `Done` lines are filled — Chief to confirm.
> 
> ## Shorts lab: new mature rows (Studio 5 Dec 07:08Z)
> 
> | Short | Len | Studio views | Stayed / 60% | Viewed / 70% | Feed share (YTA 28 d) |
> |---|---:|---:|---|---|---|
> | Cherry/Cairo · `aAUgIGEuPwQ` (27 Nov) | 24 s | 278 | 29.1% MISS | 74.5% PASS | 257/278 SHORTS |
> | Gliese comets · `xvarZP2aYyE` (30 Nov) | 23 s | 353 | 32.4% MISS | 60.0% WATCH | 316/353 SHORTS |
> | Titan step · `BLCuJ4EKic4` (2 Dec, 67.6 h) | 31 s | 635 | **11.7% MISS** | **47.5% MISS** | 579/610 SHORTS |
> 
> Not yet done (run ended at the 25-min limit): retention-curve steepest drop and on-screen/VO at that second (the 5 Dec snapshot holds no `audienceWatchRatio` curve for these three; needs an API pull), frame-0 / first-word / first-cut / meta-promise fields, and LEARNINGS.md rows. 14-day cohort so far: **0 of 5 judged new Shorts reach 60% stayed** (Moon–Jupiter 35.2%, Eclipse 30.1%, plus the three above); 3 of 5 reach 70% viewed.
> 
> **Titan `BLCuJ4EKic4` is the outlier:** 31 s (longest Short this fortnight, vs 17–24 s for the rest), 11.7% stayed — the lowest OWB stayed-to-watch on record in this table — yet the feed still gave it 579 views. Candidate test for the Chief: **cap OWB Shorts at ≤25 s** (Titan 31 s: 11.7%/47.5%; Eclipse 17 s: 30.1%/77.1%; Moon–Jupiter 20 s: 35.2%/77.7%).
> 
> ## Competitors (public yt-dlp metadata, uploads since 5 Nov)
> 
> - **Astrum:** 6 uploads, 20–52 min. *Voyager 1 Found Beyond…* 3.28M (~194k/d), *Life on Venus* 1.63M (~181k/d), *Universe's Biggest Mystery Just Got Closer to Home* 583k (4 d), *Quantum Theory… We Just Proved It* 429k (3 d). "Scientists just …/We finally …" discovery framing continues.
> - **Kurzgesagt:** *Something Is Very Wrong Inside Neptune* (1 Dec, 14 min) **6.14M in 4 days (~1.5M/d)**; two non-space uploads.
> - **History of the Universe, melodysheep:** 0 uploads in window. **SEA:** yt-dlp reports no videos tab for `@SEAscience` (handle needs checking).
> - Thumbnails not inspected.
> 
> ## Changes for next films (proposals for the Chief)
> 
> 1. **Next OWB Shorts in production:** keep ≤25 s; Titan at 31 s is the worst stayed-to-watch read we have.
> 2. **Planet "something is wrong inside X" angle:** Kurzgesagt Neptune (1.5M/d) and Astrum Venus show inner-planet mystery framing travelling now; a Neptune/Uranus interior Short fits our Shorts-first reach.
> 3. **Longs:** reach, not CTR, is the gap (57 and 32 impressions); keep each long's Shorts pointing at it on go-public day (Rule 17).
> 
> **Ideas ranked by evidence:** (1) Neptune's interior mystery Short (Kurzgesagt 1.5M/d, 4 days); (2) Voyager 1 beyond the heliopause (Astrum 3.28M + our own Voyager Short 213 first morning); (3) ISS-style "where will it fall/hit" dated Shorts (our ISS 1,126 and Moon–Jupiter 1,203 are the two best of the month).

## F. Full rev 2 summary text (moved from the one-page audit in J4857 rev 3)

The Chief's rev 2 ruling asked for a one-page summary (the rev 2 page was 1,367 words). Rev 3 moved the full rev 2 text here, with only two wording fixes the same ruling required: the Gliese drop is labelled as a single exact maximum with near-ties, and the unsupported 7-day impressions claim is replaced. The original rev 2 text is at PR #1730 head `a8d3a45700`.

Workers claudecode + gemini (J4857 rev 2, resolving Chief FIX rulings `d0defe3047` and `fa85f5cbe0`). £0 spend; no Studio, publish, rule, or live-video change; no public playback. Direct read-only reads on 5 Dec 2026 UTC: YouTube Analytics API v2 (14:11Z daily/traffic; 14:40Z all 8 curves), Data API v3, Studio lifetime read `studio_ctr.json` (07:07:40Z), verified upload receipts/cut lists, and yt-dlp public competitor metadata (14:17Z). Full tables, exact cuts, rankings, and prior partial draft (`1d46b60`) verbatim: [appendix](OWB_2026-12-05_APPENDIX.md).

### Coverage, settled windows, and comparison with 28 Nov audit

Direct Analytics daily pull (1 Sep–4 Dec) returned 93 rows ending **2 Dec**; **3–4 Dec are not yet returned** (normal lag; no zero rows inserted; no tracker file edited). Every window below is complete and matched:

| Metric | Settled window (all days present) | Prior matching window | vs 28 Nov audit (`OWB_2026-11-28.md`) |
|---|---:|---:|---|
| 7 d views | **3,118** (26 Nov–2 Dec) | 2,679 (19–25 Nov) · **+16.4%** | +16.0% vs 2,687 (19–25 Nov snapshot) |
| 28 d views | **10,897** (5 Nov–2 Dec) | 7,377 (8 Oct–4 Nov) · **+47.7%** | +2.9% vs 10,595 |
| Net subs, 28 d | **+4** (+7 gained / −3 lost) | +5 (prior 28 d) · **down 1** | down 1 vs +5 (not flat) |
| Longs, 28 d views | **90** (0.8%; Shorts **10,807**) | — | 95 (0.9%) on 28 Nov |

The partial draft's **−14%** (6-row 2,310 vs 7-day 2,687) is withdrawn. **Watch-time and retention quarantine remains in force:** 28 Nov anomalies (`ffYKoNVPoqg`, `iyvWYFP_ETA`) stay excluded, and 7 d daily minutes sum to 314 vs 318 aggregate. **28 d traffic:** Shorts feed 9,592 (88.0%), YT search 1,059 (9.7%), other YT pages 111. **Top search terms:** *shooting stars* 8, *gliese 710 impact* 5, *pluto projector* 5, *live moon today from earth* / *muon* / *shooting star* / *star shooting* / *titan moon* / *titan moon of saturn* 4 each. **Subs by video:** max +2 (`RT-ec4_GcOk`); 5 videos gained ≥1, none net negative (too small to rank).

### Descriptive rankings (Studio 5 Dec 07:07:40Z; Analytics v2 has no impressions/CTR)

- **Longs CTR (`≥100` lifetime impressions, `n=7` of 21; one lifetime Studio read, no 7-day impression change measured):** Top 3 — `Js6EQJ8qDi8` (025 Mars) **4.7%** (256 imp), `b8-X_FyJnHM` **3.4%** (118 imp), `REXYxuLOBoI` **2.4%** (207 imp). Bottom 3 — `ziKBPJ6FY0U` **1.3%** (155 imp), `VBaYRPp85Sw` **2.0%** (1,329 imp) tied `55AEQwvs36g` **2.0%** (1,281 imp). Recent longs (`c5AdqQsnnys` 57 imp / 3.5%, `6bbbvfCx6zY` 30 / 6.7%, `T3cBBss1F60` 22 / 0%, `F-jImX5h7ws` **OWB:028** 57 / 0% [corrected from draft's 032], `G5uMANXHtNU` **OWB:031** 32 / 3.1%) are too small to rank; low impressions are observed only — **packaging quality and reach-vs-CTR causality remain unknown**. Long retention (`≥30` v, `n=5`; only 2 longs `≥100` v): `REXYxuLOBoI` 26.2% (48 v), `VBaYRPp85Sw` 24.0% (232 v) vs `55AEQwvs36g` 15.2% (218 v), `Js6EQJ8qDi8` 15.7% (30 v).
- **Mature 28 d Shorts (`n=14` non-quarantined ≥100 v; `ffYKoNVPoqg`/`iyvWYFP_ETA` excluded):** Top 3 viewed — `aEfdxex__Bo` **150.7%** (481 v), `9q_OvQ1Rd8Y` **104.3%** (281 v), `RT-ec4_GcOk` **100.8%** (1,270 v); Bottom 3 — `BLCuJ4EKic4` **47.5%** (635 v), `xvarZP2aYyE` **60.0%** (353 v), `T9fVlG3CCzU` **66.3%** (1,286 v). Top 3 stayed — `B1z2dv7m7Vk` **52.7%**, `RT-ec4_GcOk` **50.7%**, `T9fVlG3CCzU` **49.8%**; Bottom 3 — `BLCuJ4EKic4` **11.7%**, `9q_OvQ1Rd8Y` **27.7%**, `aAUgIGEuPwQ` **29.1%**.

### Mature fortnight Shorts lab (8 unique IDs, all SHA-verified, all 8 raw 100-pt curves)

Eligibility: public OWB Shorts published 21 Nov 00:00Z–3 Dec 07:07:40Z (`≥48 h` old at 5 Dec 07:07:40Z read). All 8 cuts hash-match `cuts.tsv` receipts; all 8 Analytics curves (`2026-10-01..2026-12-04`) returned 100 rows. Studio reads are lifetime and separate from Analytics curve windows.

| Short (film) | ffprobe (API) | Studio v | Stayed / 60% | Viewed / 70% | Steepest 1-bkt drop (exact dur) | Key 60%-rule breaks (full table: App. B) |
|---|---:|---:|---|---|---|---|
| `2YiV_zDgLJg` Muons (024) | 22.20 s (23) | 285 | 46.2% **WATCH** | 73.5% **PASS** | 4.22–4.44 s (−5.94 pp) | R2 (`Muons` 4.82 s), R5 (CTA/end card) |
| `Dm4xsF1Ateg` Equator (027) | 22.97 s (23) | 38 | 45.7% *(too few)* | 51.3% *(too few)* | 5-way tie −11.11 pp (38 v) | R2 (`equator` 2.24 s), R5 partial |
| `_dVWVUnbDzA` ISS (030 AR2) | 18.40 s (19) | 1,228 | 44.4% **MISS** | 86.2% **PASS** | 0.74–0.92 s (−5.39 pp, **ret. decline**) | R2 partial (`space station` 2.22 s) |
| `GbELka8Yu9U` Moon–Jup (dated) | 19.50 s (20) | 1,203 | 35.2% **MISS** | 77.7% **PASS** | 5.65–5.85 s (−4.59 pp) | R2 (`Moon` 2.52 s), R5 partial |
| `aAUgIGEuPwQ` Cherry/Cairo (026) | 23.40 s (24) | 278 | 29.1% **MISS** | 74.5% **PASS** | 4.21–4.45 s (−8.86 pp) | R2 (`grapefruit` 3.23 s), R5 partial |
| `MScK2CK2ZFg` Eclipse (030 AR3) | 17.07 s (18) | 531 | 30.1% **MISS** | 77.1% **PASS** | 4.27–4.44 s (−7.50 pp) | R2 (`midday` 4.44 s), R3 (4.5 s hold), R5 |
| `xvarZP2aYyE` Gliese (028) | 22.23 s (23) | 353 | 32.4% **MISS** | 60.0% **WATCH** | 4.67–4.89 s (−5.27 pp; near-ties −5.26 pp at 4.89/7.34 s) | R1 (dark roof 35.6%), R2 (`710` 2.49 s) |
| `BLCuJ4EKic4` Titan (032 Test A) | 30.00 s (31) | 635 | **11.7% MISS** | **47.5% MISS** | 3-way tie −6.33 pp (4.20/5.70/6.00 s) | R2 (`Titan` 3.83 s + 0.52 s pause), R5 (end card); R4 Test A exempt |

**Cohort summary:** **0 of 7** judged Shorts (`≥100` v) reach 60% stayed (Muons 46.2% WATCH, 6 MISS); **5 of 8** total and **5 of 7** judged reach 70% viewed (down from 6/6 on 28 Nov due to Gliese 60.0% WATCH and Titan 47.5% MISS). Equator (`38` v) is ungraded/descriptive. ISS `0.74–0.92 s` is a **retention decline on the retained-viewer curve, not a feed swipe** (retained-viewer curves cannot locate swipes). Every miss breaks R2 (subject/surprise finishes `2.2–5.2 s > 1.5 s`). **The draft's ≤25 s cap proposal is withdrawn:** existing 16–19 s gate stands; three different subjects/edits do not isolate duration. Full cut fields and tied drops added for `aAUgIGEuPwQ`, `xvarZP2aYyE`, and `BLCuJ4EKic4` in `05_Analytics/LEARNINGS.md` (no new Learning rule added).

### First-day checks & competitors

**Launch checks (26 checked, 8 weak; 5/8 "not shown" vs 0/18 others, up from 18/5 on 28 Nov):** Canonical notes reconciled via `scripts/launch_check.py note` (Chief-authorised): `71tXqugE-AI` (J4599 accepted small pool, no repair); `G5uMANXHtNU` (J4502 PR #1718 48 h USUAL 3 v / 29 imp / 3.4% CTR, no faults; 7 d read due 9 Dec after 18:00Z); `5qw8oW5Pwpc` (J4764 confirmed missing Related link; **J4746 remains sole repair owner under unchanged Google reauth hold** — never marked done).

**Competitors (5 Nov–5 Dec public metadata; 10 saved thumbnails inspected as stills; hypotheses only):** Astrum (`UC-9b7aDP6ZN0coj9-xFnrtw`, 6 uploads: `NiVGpee8M7s` 18 Nov 31 m 3.28M "VOYAGER UPDATE", `oe7ot4_DI1I` 26 Nov 1.63M "VENUS UPDATE", `FareRA_7MRE` 1 Dec 583k — 1–2 word discovery headlines over one object); Kurzgesagt (`UCsXVk37bltHxD1rDPwtNM8Q`, 3 uploads / 1 space: `or7HNFrK3Lg` 1 Dec 14 m 6.14M "WHAT NASA FOUND" Neptune); HotU (`UCtRFmSyL4fSLQkn-wMqlmdA`, 1: `Wp8cvXLdKyw` 27 Nov 58 m 447k); melodysheep (`UCR9sFzaG9Ia_kXJhfxtFMBA`, 0 in window); SEA (`@SEA` `UCG9ShGbASoiwHwFcLcAh9EA`, **0 public** in window + 3 undated members-only previews — positive read, replacing wrong `@SEAscience` handle).

### Proposals tied to active films (no new rule, spend, recut, test, or live change approved)

1. **`OWB:033` Uranus Shorts 1–2 (`J2896`/`J2895`, approved, unuploaded, conditional Jan 2027):** audit R2 subject/surprise timing (`≤1.5 s`) and R1 frame-0 subject match in their review records before any new versioned package (observation only; no recut authorised).
2. **`OWB:034` Pluto (`jaAIgi5WuSM`, airs 6 Dec 18:00Z):** *pluto projector* already draws search clicks (5 in 28 d); check at the 7-day read whether the long or its Shorts capture Pluto search queries.
3. **`OWB:029` Betelgeuse (`vP1BbqZ_dnM`, airs 13 Dec 18:00Z):** leave running A/B test untouched; compare readout against Astrum's 1–2 word discovery headline hypothesis only after the test finishes.

**Ranked unlocked video ideas (evidence hypotheses only; January search-led topic gate and December format-test pause remain in force):** (1) Neptune interior anomaly (Kurzgesagt `or7HNFrK3Lg` 6.14M in 4 d; overlaps unlocked `OWB:035` Triton candidate's planet); (2) Voyager beyond the heliopause (Astrum `NiVGpee8M7s` 3.28M + own Voyager Short search traction); (3) dated sky events (Moon–Jupiter 1,203 v, ISS 1,228 v, *shooting stars* search terms 8+4+4).
