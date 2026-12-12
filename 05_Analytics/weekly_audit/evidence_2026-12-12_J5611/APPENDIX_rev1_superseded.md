# Orbit With Ben: weekly growth audit, 12 Dec 2026 (J5611)

Worker claudecode. £0 spend. No Studio, publishing, rule or live-video change. Read-only reads on 12 Dec UTC: Analytics API v2 (daily rows, traffic sources, search terms, per-video, retention curves), the daily Studio lifetime read (`studio_ctr.json`, read at 17:11:58Z), upload receipts in `UPLOADS.json` (all 6 new lab files match their SHA-256), and public yt-dlp metadata plus public thumbnails for competitors. Every request, script and raw response is in [`evidence_2026-12-12_J5611/`](evidence_2026-12-12_J5611/).

## Numbers (settled windows only)

Daily Analytics rows came back up to **9 Dec**. 10 and 11 Dec were not returned yet, and no zero rows were added.

| Metric | This window | Matching prior window | Last week's audit |
|---|---:|---:|---:|
| 7-day views (3–9 Dec) | **3,700** | 3,116 · **+18.7%** | 3,118 (+16.4%) |
| 28-day views (12 Nov–9 Dec) | **12,072** | 9,585 · **+25.9%** | 10,897 (+47.7%) |
| Net subscribers, 28 days | **+6** (day sum; aggregate +9 −3) | +5 | +4 |
| Long-video views, 28 days | 96 (0.8%) | | 90 (0.8%) |
| Shorts feed share of views, 7 days | 90.8% | 88.1% | 88% (28 d) |
| Search share of views, 7 days | 7.3% (269) | 10.3% (321) | 9.7% (28 d) |

**What moved:** views are up again week on week (+18.7%) and the 28-day window keeps growing, but more slowly (+25.9% against +47.7%, because the prior window now includes the November Shorts run). Subscribers are flat at single figures. Search fell by 52 views in a week. **"gliese 710"** is now the top search term (21 of 269 search views in 7 days; 23 + 10 "gliese 710 impact" in 28 days). Watch time stays quarantined as it was on 28 Nov: Shorts minutes jumped from 239 to 653 in a week while views rose 22%, and I have not checked why.

## What is working and what is not

- **Long CTR** (lifetime Studio read, longs with 100+ impressions, n=8). Top: `Js6EQJ8qDi8` (025 Mars) 4.8%, **`ileYnHpLLCU` (the calm 600-light-year documentary, 8 Dec) 4.6% on 151 impressions in 4 days**, and `b8-X_FyJnHM` 3.3%. Bottom: `ziKBPJ6FY0U` 1.3%, `VBaYRPp85Sw` 2.0% and `55AEQwvs36g` 2.0%. The documentary is the first new long since Mars to reach 100 impressions in its first week, but viewers watch 35 s of it on average (1.0%). **OWB:034 Pluto** `jaAIgi5WuSM` has 60 impressions, 0 clicks recorded and 8 views at 6 days.
- **Mature Shorts (28 days, 100+ views, public before 3 Dec; n=12).** Best average viewed: `aEfdxex__Bo` 150.7%, `9q_OvQ1Rd8Y` 104.3%, `RT-ec4_GcOk` 100.8%. Worst: `BLCuJ4EKic4` (Titan) 47.2%, `xvarZP2aYyE` (Gliese comets) 62.5%, `2YiV_zDgLJg` (Muons) 73.5%. These are the same top and bottom as last week.

## Shorts lab: 6 new rows, and the 14-day two-target check

New rows (public 48 h+, not yet in the table): `71tXqugE-AI`, `5qw8oW5Pwpc`, `BTuL_QBbEgY`, `fpc_Z3RkN_U`, `lsOCcIYCud0`, `8A81QH9kNAA`. Five curves returned 100 points. Geminids `8A81QH9kNAA` has no Analytics curve or basic row yet (Studio has 483 views), so its drop second is left blank.

| Short (14-day cohort, Studio read 12 Dec 17:11Z) | Length | Studio views | Stayed (60%) | Avg viewed (70%) | Steepest drop in the body (not the end tail) |
|---|---:|---:|---|---|---|
| `MScK2CK2ZFg` eclipse 2027 | 17.1 s | 534 | 30.3% MISS | 76.4% PASS | in table (last week) |
| `xvarZP2aYyE` Gliese comets | 22.2 s | 355 | 32.6% MISS | 62.5% WATCH | in table |
| `BLCuJ4EKic4` Titan | 30.0 s | 647 | 11.8% MISS | 47.2% MISS | in table |
| `71tXqugE-AI` Roman telescope | 18.2 s | 283 | 30.0% MISS | 116.4% LOOP | 4.37 s, −8.2 pp, "…December 7th. / Its mirror matches…" |
| `5qw8oW5Pwpc` magnetic flip (Test A opening) | 33.0 s | 501 | **47.5% WATCH** | 75.8% PASS | 5.28 s, −4.7 pp, "…North Magnetic Pole is racing across" |
| `BTuL_QBbEgY` Gliese how close | 23.1 s | 1,294 | 35.3% MISS | **173.4% LOOP** | 4.39 s, −7.1 pp, "…the sun? / The star will not come…" |
| `fpc_Z3RkN_U` Pluto frozen fossil | 23.8 s | 431 | 33.1% MISS | 70.5% PASS | 4.52 s, −7.75 pp (near-tie −7.74 pp at 4.75 s), "equatorial diameter of 2,377" |
| `lsOCcIYCud0` Gliese night sky | 23.1 s | 1,234 | 39.9% MISS | 95.4% PASS | 4.39 s, −4.4 pp, "…arrives? / Right now, Gliese 710" |
| `8A81QH9kNAA` Geminids | 18.0 s | 483 | 35.3% MISS | 66.4% WATCH | no curve yet |

- **0 of 9 reach 60% stayed** (8 MISS, 1 WATCH). **Average viewed: 7 of 9 reach 70%** or more, 2 of them LOOP.
- **All 5 new curves have their steepest body drop at 4.37–5.28 s**, as did 7 of last week's 8. In 4 of 5 it falls where sentence 1 ends and sentence 2 begins. ASR finds a gap of 0.44–0.66 s there on BTuL, lsOC and fpc (ASR word times run early by about 0.3 s).
- **Which of the six 60% rules the misses break:** every MISS breaks **rule 2** (the surprise is said after 4 s, not by 1.5 s), and BTuL, lsOC and fpc also break the "no pause over 0.15 s inside sentence 1" part. Every first cut lands at 2.3–2.5 s (rule 3 holds), except lsOC, whose first cut is at 10.3 s (a 10.3 s hold, which breaks rule 3).
- **Why rule 2 keeps failing:** BTuL, lsOC, fpc and 8A81 open by reading the title question aloud. The brief requires that ("Line 1 asks the title's one question", `orbit-build-shorts.mdc`), and it costs 1.6–3.7 s before anything surprising is said. The three best stayed reads with 100+ views do **not** open on the title question: `5qw8oW5Pwpc` 47.5% ("Right now the invisible magnetic shield around our planet is weakening"; Test A openings are exempt from the question line 1), `2YiV_zDgLJg` 46.2% ("Particles from space are passing through you") and `_dVWVUnbDzA` 44.4% ("NASA plans to crash the space station into…"). No Short with 100+ views that opens on its title question reaches 40% (`Dm4xsF1Ateg` does, at 45.7%, but on 38 views). Two Shorts that open on statements are also low (`MScK2CK2ZFg` 30.3%, `71tXqugE-AI` 30.0%), so the opener alone does not explain it.
- **No re-cuts proposed.** Every Short graded here is already public. The 029 Shorts (14 Dec onward) and Pluto `Eb3FWvyzLys` are uploaded and scheduled, and 033's two Shorts carry Ben's OK.

## First-day checks

8 weak starts. Their shared differences are "stage: not shown" (5 of 8, 0 of 26 others; that is the verdict itself, not a cause) and "opener-strong" (6 of 8; a strong opener is not what they lack). **Neither is a rule.** One weak start has an empty `Done` line: **`QEoYKIVvKBA`** (031 Short 2, live today), which is a FAULT for a missing Related video. That is the same fault as `5qw8oW5Pwpc` (031 Short 1), whose repair is still held by J4746's sign-in hold. J5608 (blocked) owns the 6-hour check.

## Competitors (12 Nov–12 Dec, public metadata; thumbnails checked as stills)

- **Astrum** posted 6 videos. The two fastest are both **"UPDATE"** thumbnails on subjects people already know: *What Voyager 1 Found Beyond the Edge of Our Solar System* (3.44M, ~143k a day) and *Scientists Just Announced There Could Be Life on Venus* (1.72M, ~107k a day).
- **Kurzgesagt:** *Something Is Very Wrong Inside Neptune* is at 7.60M (6.14M last week).
- **History of the Universe** posted 1 video (58 min, 525k). **SEA** posted 1 public video, *Cosmic Super Structures* (31 min, 190k in 6 days); 3 more were members-only. **melodysheep** posted none.

## Proposals tied to films (Chief's call; none approves a rule, recut, spend or live change)

1. **Shorts line 1 (test, Learning 51):** the next Shorts built after 033 (none is cut yet) open with the surprise as a spoken statement, and the title question stays on screen as the caption. Today's brief requires the question as line 1, so this needs the Chief's go. Readout only on the already-uploaded 029 Shorts `rXKIOUoZSGg`, `emKN9xjDswI`, `BXSoBnyiTNg`: record whether line 1 restates the title, next to their 48 h stayed.
2. **OWB:031 Related fault:** `QEoYKIVvKBA` and `5qw8oW5Pwpc` both lack Related → `G5uMANXHtNU`. Decide whether J4746's sign-in hold still blocks a Studio-only fix.
3. **OWB:034 Pluto long** `jaAIgi5WuSM`: 60 impressions and 0 recorded clicks at 6 days. At its 7-day read, check whether "pluto's heart" / "pluto heart" (7 search views in 28 days) reach it.
4. **OWB:029 Betelgeuse** (airs 13 Dec 18:00Z): leave its A/B test alone. Astrum's "UPDATE" packaging is a candidate for a later thumbnail test, not for this one.

**Three video ideas, ranked by evidence** (each stays behind the January topic gate): (1) **Gliese 710**: top search term two weeks running, and two Gliese Shorts at 1.2k–1.3k views (`BTuL_QBbEgY` 173% viewed). A search-titled Short follow-up beats a new long. (2) **Voyager 1 now**: Astrum 3.44M in 24 days, and our `9q_OvQ1Rd8Y` at 104% viewed (unlocked candidate 038). (3) **Neptune**: Kurzgesagt 7.6M in 11 days (unlocked Triton candidate 035).
