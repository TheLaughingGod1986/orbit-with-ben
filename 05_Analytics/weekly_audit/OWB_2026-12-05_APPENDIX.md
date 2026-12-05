# Appendix: OWB weekly audit 5 Dec 2026 (J4853 / J4857)

## A. How each figure was read (5 Dec 2026, UTC)

- **Daily coverage (14:11Z):** we called Analytics v2 `reports` with `ids=channel==MINE`, `dimensions=day`, `startDate=2026-09-01`, `endDate=2026-12-04`, and metrics views, estimatedMinutesWatched, subscribersGained and subscribersLost. It returned 93 rows, ending at **2026-12-02**, with no rows for 3 or 4 Dec. The response body is in `evidence_2026-12-05_J4857/daily_0901_1204.json`, and the windows are in `windows.json`. We cross-checked each window total with an aggregate call that has no `day` dimension: views agree; minutes differ by 4 (314 summed vs 318 aggregate), and that minutes gap is why the watch-time quarantine is kept.
- **The draft's figures:** `channel_daily.json` showed 6 rows for 27 Nov–3 Dec, totalling 2,310 views. It labels that period "through 3 Dec", but its last row is 2 Dec. Both readings agree on the days they share, so no tracker output was edited.
- **Retention curves:** `audienceWatchRatio`, `relativeRetentionPerformance` by `elapsedVideoTimeRatio`, `filters=video==<id>`, 1 Nov–4 Dec → 100 rows for each of the 8 cohort Shorts (`curves_2026-12-05.json`, `lab_rows.json`). Largest one-step falls on the new rows: aAUgIGEuPwQ 0.18→0.19 (121.5%→112.7%), xvarZP2aYyE 0.21→0.22 (100.9%→95.6%), BLCuJ4EKic4 0.19→0.20 (81.0%→74.7%).
- **Cohort:** we walked our uploads playlist with the Data API v3 and kept videos that were public, ≤180 s and published 21 Nov–3 Dec 07:08Z (`cohort.json`). 5qw8oW5Pwpc (4 Dec) and BTuL_QBbEgY (5 Dec) are excluded because they were younger than 48 h at the Studio read.
- **Exact uploaded cuts:** see `cuts.tsv`. For each we compared the file's SHA-256 with its `PACKAGE_UPLOAD_RESULT_*.json` (024, 026, 027, 028, 032, Moon–Jupiter) or with the `UPLOADS.json` sha (AR2 v14, AR3 v14). All 8 match. Runtimes come from `ffprobe`.
- **Words at the drop:** we ran local faster_whisper `small.en` with word timestamps on each master and took the words within ±1 s of the drop second (`steep_words.json`). ASR word times run early by about 0.3 s. Frames were grabbed at the same second and looked at as stills. This is not audio or motion review.
- **Traffic, search terms, subscribers, Shorts against longs:** the 28-day window 5 Nov–2 Dec (`traffic_2026-12-05.json`).
- **Competitors (14:17Z):** we used `yt-dlp --skip-download` on each channel's `/videos` tab, stopping at the first upload dated before 2026-11-05 and saving thumbnails (`competitors_2026-12-05.tsv`, `competitors_fetch_log.txt`). The thumbnail JPEGs are kept on the Mini at `~/_desk/J4857/comp/thumb/` and are not committed, because they are third-party images. SEA: `@SEAscience` has no videos tab, and `@SEA` resolves to `UCG9ShGbASoiwHwFcLcAh9EA`. Its first three entries are members-only (`subscriber_only`, with no public date), and the next public video ("The Real Largest Star") is older than the window. **This is a positive read of zero public uploads, not a failed fetch.** melodysheep's newest upload ("THE FIRST SECOND: Official Trailer") also predates the window.

## B. Not done, and why

- The Studio stayed-to-watch figures are lifetime values from the 07:07:40Z read. They cover a different window from the Analytics curves (1 Nov–4 Dec). We took no new Studio read.
- The canonical launch JSON `Done` notes stay empty. Filling them is a tracker write, left to the Chief per the ruling.

## C. Prior partial draft (PR #1730 head 1d46b60, superseded; kept verbatim for provenance)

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
