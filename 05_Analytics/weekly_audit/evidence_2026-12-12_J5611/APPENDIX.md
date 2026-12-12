# Appendix to OWB_2026-12-12.md (rev 2, J5620)

Rev 1 text is kept verbatim in `APPENDIX_rev1_superseded.md` (superseded where rev 2 differs). Home, NAS and scratch paths in scripts were replaced by `<OWB>`, `<NAS>`, `<scratch>`.

## A. Retention, curves6_2026-12-12.json (YTA audienceWatchRatio, 1 Oct–11 Dec, requested 17:58:37Z)

| Short | Body drop (≤95% length) | Full-curve max |
|---|---|---|
| `71tXqugE-AI` Roman | 4.19–4.37 s, −8.24 pp | not re-read in rev 2 |
| `5qw8oW5Pwpc` magnetic | 4.95–5.28 s, −4.74 pp | 32.01–32.34 s, −7.11 pp (Chief figure) |
| `BTuL_QBbEgY` | 4.16–4.39 s, −7.09 pp | not re-read in rev 2 |
| `fpc_Z3RkN_U` Pluto | 4.28–4.52 s, −7.75 pp | not re-read in rev 2 |
| `lsOCcIYCud0` night sky | 4.16–4.39 s, −4.44 pp | 22.176–22.407 s, −11.57 pp (Chief figure) |
| `8A81QH9kNAA` Geminids | no curve | no curve |

## B. Cut fields per row (J5620, uploaded masters SHA-256-matched to `cuts.tsv`)

Method:
- Each SHA-matched master was sampled at 2 fps into a contact sheet. I inspected the stills; there was no motion review.
- Times are ±0.5 s and are **estimates**. Rev 1 used scdet at threshold 10 (`fields.json`); it is a detector, not the cut list.
- First-word times are ASR (`fields.json` words, which run early). RMS onset is mixed audio, not proven VO onset.
- No SHA-matched cut list, words or gate receipt was found for the uploaded versions:
  - The 028 masters are v07; only v01–v05 cut lists exist.
  - Magnetic is v02; the NAS has only v01.
  - Roman, Pluto and Geminids have build cut lists, but they are not tied to the upload SHA.

| Short | Frame 0 (still) | First word (ASR, est.) | First cut (stills) | Longest hold (stills) | Payoff | Loop (picture / spoken) |
|---|---|---|---|---|---|---|
| `lsOCcIYCud0` | dome under Milky Way + "3× BRIGHTER THAN SIRIUS" | "What" ~0.0 s | **~2.5 s** (Orion plate; scdet missed it, 10.3 s claim withdrawn; `cuts_v05.json` 2.47 s) | ~4.5 s (2.5–7.0 s, then a dissolve) | "brightest star, three times brighter than Sirius" ~17–20 s | picture returns to frame-0 dome ~22 s / ends "it glows orange", not line 1 |
| `BTuL_QBbEgY` | solar surface + "HOW CLOSE TO THE SUN?" | "How" ~0.0 s | ~2.5 s | ~4 s (2.5–6.5 s; scdet missed a ~6.5 s cut, so its 7.57 s hold is withdrawn) | "more than 100 meters away… a football pitch" ~14–19 s | picture returns to frame-0 sun / "a fifth of a light year" answers line 1 |
| `fpc_Z3RkN_U` | crater-field still + "PLUTO: A FROZEN FOSSIL?" | "Was" ~0.0 s | ~2.5 s | ~5 s of one animated diagram (4.5–9.5 s); the diagram runs 4.5–14 s with layout changes at ~9.5 and ~11.5 s; scdet's 9.4 s "hold" is an animated graphic, not one static frame | "how active Pluto's surface is today" ~20–23 s | picture returns to frame-0 crater field / spoken does not restate line 1 |
| `5qw8oW5Pwpc` | field-line graphic + "POLES ARE FLIPPING" | "Right" ~0.0 s | ~2.5 s | ~4.5 s (field-line graphic ~11.5–16 s) | "we will survive… life has lived through hundreds of flips" ~17–20 s | field-line graphic + "Full film on the channel" text card in last ~1.5 s / ends on a question, not line 1 |
| `71tXqugE-AI` | Roman render + "100X MORE SKY" | "NASA's" ~0.0 s | ~2.5 s | ~4.6 s (deep-field plate with animated overlay, 4.7–9.3 s) | "yet captures 100 times more sky" ~7–9 s | picture returns to frame-0 render / spoken ends on a CTA |
| `8A81QH9kNAA` | meteor video + "HOW MANY METEORS?" | "How" ~0.0 s | ~2.5 s | unresolved: 6.5–13 s is ESO/Lombardi sky, possibly one pan (Milky Way, then VLT), ≤6.5 s | "expect 40 or 50" + "40–50 AN HOUR" ~16–18 s | ends on VLT sky with caption, not the frame-0 meteor / spoken ends on the answer |

Rule-3 (first cut ≤3 s) holds on all six by stills. No rule-3 FAIL stands.

## C. Competitor provenance

`fetch.sh` (yt-dlp, public channel pages, `--playlist-end 25`, uploads ≥ 12 Nov) wrote TSVs, logs and thumbnails to a scratch folder outside this evidence folder. Those raw responses are **not** checked in. Rev 1's "every raw response is in the evidence folder" is withdrawn for competitors.

## D. Learning 51 comparators (J5620)

Sources:
- Published dates: Data API `videos.list` (`comparators_J5620.json`).
- Stayed: Studio lifetime read 12 Dec 17:11:58Z.
- Views and traffic: YTA 12 Nov–9 Dec, settled (`traffic_mix_J5620.json`, via `mix.py` and `pub.py`).

| Short | Published (UTC) | In 9-row cohort? | Opener | Studio stayed | YTA views 28 d | SHORTS feed | YT search |
|---|---|---|---|---:|---:|---:|---:|
| `5qw8oW5Pwpc` | 4 Dec | yes | statement (Test A) | 47.5% | 497 | 442 (89%) | 44 |
| `2YiV_zDgLJg` muon | 21 Nov | **no** | statement | 46.2% | 285 | 234 (82%) | 40 |
| `_dVWVUnbDzA` ISS | 25 Nov | **no** | statement | 44.4% | 1,228 | 1,177 (96%) | 20 |
| `MScK2CK2ZFg` | 28 Nov | yes | statement | 30.3% | 534 | 423 (79%) | 111 |
| `71tXqugE-AI` | 3 Dec | yes | statement | 30.0% | 283 | 239 (84%) | 41 |
| `lsOCcIYCud0` | 9 Dec | yes | title question | 39.9% | 1,105 | 1,043 (94%) | 42 |
| `BTuL_QBbEgY` | 5 Dec | yes | title question | 35.3% | 1,285 | 1,195 (93%) | 73 |
| `8A81QH9kNAA` | 10 Dec | yes | title question | 35.3% | none in window | none | none |
| `fpc_Z3RkN_U` | 7 Dec | yes | title question | 33.1% | 427 | 423 (99%) | 1 |
| `xvarZP2aYyE` | 30 Nov | yes | title question | 32.6% | 355 | 316 (89%) | 32 |
| `aAUgIGEuPwQ` | 27 Nov | no | title question | 29.1% | 278 | 257 (92%) | 18 |

Limits:
- Ages at read run from 2 to 21 days, a mixed-age set.
- Topics and lengths differ.
- The Studio and YTA windows differ.
- Every statement comparator is below 60%.

This cannot isolate opener syntax.

## E. Prospective design (no spend; proposed, needs separate Chief approval before any brief or rule edit)

**Eligible candidates.** None is yet a named film. Two production slots are genuinely unbuilt:

1. **J5616, this week's dated-event Short.** It is open and unclaimed: no event picked, no script, no VO. Its brief already asks for "subject named + surprise claim inside 1 s". The dependency is J5616's event pick, which names the film.
2. **The next J4931 lift from a locked long.** It is blocked; the memory pick is 034 Charon short04. The dependency is J5301 and J5302, then the J4944 close and an independent Short PASS. A lift uses existing VO, so the treatment must be *choosing* a stretch whose first spoken line is a factual surprise statement. No new VO.

Excluded:
- 029 Shorts `rXKIOUoZSGg`, `emKN9xjDswI`, `BXSoBnyiTNg`: uploaded and scheduled. Observational readout only.
- Uranus J2895/J2896 v02: built.
- 064 Shorts: built.
- 033 Shorts: Ben's OK.

**Treatment.**
- Spoken line 1 is a sourced factual surprise statement, said by 1.5 s.
- The title question stays as the frame-0 caption, within current caption-length rules.
- Every other Short rule is unchanged.

**Comparator.** Question-opener cohort rows:
- `lsOCcIYCud0` 39.9%
- `BTuL_QBbEgY` 35.3%
- `8A81QH9kNAA` 35.3%
- `fpc_Z3RkN_U` 33.1%
- `xvarZP2aYyE` 32.6%

Median 35.3%, maximum 39.9%. For J5616, the nearest same-type comparator is the dated Short `8A81QH9kNAA`.

**Metrics.**
- Studio stayed-to-watch and average viewed at 48 h and at 7 d, settled.
- At 7 d, the YTA body drop (≤95% length) at 4–5.5 s versus the comparators.

**Floors.** A row counts only with all of:
- ≥100 Studio views
- ≥50% SHORTS feed views
- the same 11:30 UTC slot type
- no Related, privacy or packaging change during the window

**Decision.** Learning 51 earns an extended test of 4 more Shorts only if both treatment rows clear the floors and both reach ≥44% stayed at 7 d, above every question-opener comparator. Otherwise it closes as not supported. n=2 cannot approve a rule on its own.

**Confounders:**
- topic and date hook
- length
- cover and title
- feed-push timing and age at read
- the J4931 lift's constrained VO choice
- the 7 Dec–10 Dec Gliese/Geminids traffic spike
