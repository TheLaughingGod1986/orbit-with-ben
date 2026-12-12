# Appendix to OWB_2026-12-12.md (rev 3, J5625)

Rev 1 text is kept verbatim in `APPENDIX_rev1_superseded.md` (superseded where rev 2 differs). Home, NAS and scratch paths in scripts were replaced by `<OWB>`, `<NAS>`, `<scratch>`.

## A. Retention, curves6_2026-12-12.json (YTA audienceWatchRatio, 1 Oct–11 Dec, requested 17:58:37Z)

Method (rev 3, J5625): steepest drop between adjacent `elapsedVideoTimeRatio` rows, times = ratio × duration (`fields.json` `duration_s`; Pluto 23.767 s). Two metrics, kept apart:
- **Full-curve maximum:** steepest adjacent drop anywhere on the curve.
- **Body drop:** steepest adjacent drop ending at ≤95% of length. This metric was chosen in this audit (J5611); it was not preregistered before the original analysis.

| Short | Full-curve max | Where | Body drop (≤95% length) |
|---|---|---|---|
| `71tXqugE-AI` Roman | 4.186–4.368 s, −8.24 pp | body (same as body drop) | 4.186–4.368 s, −8.24 pp |
| `5qw8oW5Pwpc` magnetic | 32.010–32.340 s, −7.11 pp | end tail | 4.950–5.280 s, −4.74 pp |
| `BTuL_QBbEgY` | 4.158–4.389 s, −7.09 pp | body (same as body drop) | 4.158–4.389 s, −7.09 pp |
| `fpc_Z3RkN_U` Pluto | 4.278–4.516 s, −7.75 pp; near-tie 4.516–4.753 s, −7.74 pp | body (same as body drop) | 4.278–4.516 s, −7.75 pp |
| `lsOCcIYCud0` night sky | 22.176–22.407 s, −11.57 pp | end tail | 4.158–4.389 s, −4.44 pp |
| `8A81QH9kNAA` Geminids | no curve | — | no curve |

Three of five full-curve maxima are in the body; two are in the end tail. All five match the Chief's independent recomputation (J5620 review). Body figures are estimates of where viewers leave; they are not gate evidence and show no cause.

## B. Cut fields per row (J5620, uploaded masters SHA-256-matched to `cuts.tsv`)

Method:
- Each SHA-matched master was sampled at 2 fps into a contact sheet. I inspected the stills; there was no motion review.
- Times are ±0.5 s and are **estimates**. Rev 1 used scdet at threshold 10 (`fields.json`); it is a detector, not the cut list.
- First-word times are ASR (`fields.json` words, which run early). RMS onset is mixed audio, not proven VO onset.
- No SHA-matched cut list, words or gate receipt was found for the uploaded versions:
  - The 028 masters are v07; only v01–v05 cut lists exist.
  - Magnetic is v02; the NAS has only v01.
  - Roman, Pluto and Geminids have build cut lists, but they are not tied to the upload SHA.

| Short | Frame 0 content (source type unknown) | First word (ASR, est.) | First cut (stills) | Longest hold (stills) | Payoff | Loop (picture / spoken) |
|---|---|---|---|---|---|---|
| `lsOCcIYCud0` | dome under Milky Way + "3× BRIGHTER THAN SIRIUS" | "What" ~0.0 s | **~2.5 s** (Orion plate; scdet missed it, 10.3 s claim withdrawn; `cuts_v05.json` 2.47 s) | ~4.5 s (2.5–7.0 s, then a dissolve) | "brightest star, three times brighter than Sirius" ~17–20 s | picture returns to frame-0 dome ~22 s / ends "it glows orange", not line 1 |
| `BTuL_QBbEgY` | solar surface + "HOW CLOSE TO THE SUN?" | "How" ~0.0 s | ~2.5 s | ~4 s (2.5–6.5 s; scdet missed a ~6.5 s cut, so its 7.57 s hold is withdrawn) | "more than 100 meters away… a football pitch" ~14–19 s | picture returns to frame-0 sun / "a fifth of a light year" answers line 1 |
| `fpc_Z3RkN_U` | crater field + "PLUTO: A FROZEN FOSSIL?" | "Was" ~0.0 s | ~2.5 s | ~5 s of one animated diagram (4.5–9.5 s); the diagram runs 4.5–14 s with layout changes at ~9.5 and ~11.5 s; scdet's 9.4 s "hold" is an animated graphic, not one static frame | "how active Pluto's surface is today" ~20–23 s | picture returns to frame-0 crater field / spoken does not restate line 1 |
| `5qw8oW5Pwpc` | field-line graphic + "POLES ARE FLIPPING" | "Right" ~0.0 s | ~2.5 s | ~4.5 s (field-line graphic ~11.5–16 s) | "we will survive… life has lived through hundreds of flips" ~17–20 s | field-line graphic + "Full film on the channel" text card in last ~1.5 s / ends on a question, not line 1 |
| `71tXqugE-AI` | Roman render + "100X MORE SKY" | "NASA's" ~0.0 s | ~2.5 s | ~4.6 s (deep-field plate with animated overlay, 4.7–9.3 s) | "yet captures 100 times more sky" ~7–9 s | picture returns to frame-0 render / spoken ends on a CTA |
| `8A81QH9kNAA` | meteor scene + "HOW MANY METEORS?" | "How" ~0.0 s | ~2.5 s | unresolved: 6.5–13 s is ESO/Lombardi sky, possibly one pan (Milky Way, then VLT), ≤6.5 s | "expect 40 or 50" + "40–50 AN HOUR" ~16–18 s | ends on VLT sky with caption, not the frame-0 meteor / spoken ends on the answer |

Limits on these fields (rev 3, J5625):
- **Frame-0 source type is unknown** for all six. 2 fps stills show what is on screen, not whether it is a moving plate or a static image; no SHA-matched cut list says.
- **A still estimate is not a production gate PASS.** Rev 1's rule-3 FAIL for `lsOCcIYCud0` (a 10.3 s first cut from scdet) is **withdrawn**; its first cut is estimated at about 2.5 s, as are the other five. No gate was run on the uploaded masters, so rule 3 is neither passed nor failed here.
- Source responses (`fields.json`, scdet lists, ASR words) are kept unchanged.

## C. Competitor provenance

`fetch.sh` (yt-dlp, public channel pages, `--playlist-end 25`, uploads ≥ 12 Nov) wrote TSVs, logs and thumbnails to a scratch folder outside this evidence folder. Those raw responses are **not** checked in. Rev 1's "every raw response is in the evidence folder" is withdrawn for competitors.

Rev 1 named five channels (Astrum, Kurzgesagt, History of the Universe, SEA, melodysheep; `APPENDIX_rev1_superseded.md`). The current summary keeps only two (Astrum, Kurzgesagt). **All competitor figures, for all five channels, are unverified against raw receipts**: the yt-dlp TSVs and thumbnails were never checked in, and no other retained provenance was found. Treat them as leads, not evidence.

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

- Stayed is a lifetime Studio figure read at each Short's own age; none of these is a settled 7-day control.

This cannot isolate opener syntax.

## E. Prospective design (NOT approved to run; no eligible named cohort)

Rev 3 (J5625) applies the Chief's J5620 review points 3 and 4. Nothing here approves a brief, rule edit, recut, spend or live change.

### Eligibility: no eligible named cohort exists today

The design needs **two genuinely unbuilt, named Short cuts** whose line 1 is not yet fixed. On 12 Dec 2026 ~19:00Z there are not two.

- **J4931 is removed.** It is not an unbuilt slot: its result says built. J4944 reviews an already-built replacement (Short 5, J4936 v02), and J5302 repairs only that Short 5, with "no Short 4 rebuild". Nothing authorises a new Charon Short 4 or a changed VO selection. Its dependency order is J4944 close → J5301 → J5302 → independent review; this audit leaves all four untouched.
- **J5616 (dated-event Short) at most one row, and not assignable.** Rechecked read-only: claimed by `macbook-2` (until 20:43Z), with a draft on PR #1917 (`macbook/J5616` at 4aba09079969, *Solar Orbiter 5th Venus flyby, 24 Dec*), parked for Chief script PASS and slot lock. Its line 1 is already a statement ("Solar Orbiter skims Venus…"), because its own brief requires "subject named + surprise claim inside 1 s". The experiment did not choose that opener, so it is not a treatment assignment. It is also not locked, has no VO and may change at Chief review. This audit does not alter it.
- No other unbuilt named Short slot was found. 029, 033, 064 and Uranus J2895/J2896 Shorts are built or have Ben's OK (excluded as in rev 2).

**Selection dependency.** A cohort can exist only after (a) the Chief rules on J5616's script (PR #1917), and (b) a second unbuilt Short is named, most likely the next weekly dated-event Short job after J5616, created by the Chief. Then the Chief makes a separate named-cohort decision with the exact line-1 wording of both cuts. No substitution and no blanket rule waiver (`orbit-build-shorts.mdc` line 1 still asks the title question).

### Protocol, if a cohort is later named (unapproved)

**Treatment.** Spoken line 1 is a sourced factual surprise statement, said by 1.5 s. The title question stays as the frame-0 caption within caption rules. Every other Short rule is unchanged. No old cut changes; no new spend.

**Age-matched comparison.** Historical lifetime percentages (Appendix D) are **not** settled 7-day controls and are not used as the comparator.
- **Comparators:** the question-opener Shorts published in the same weeks as each treatment row, in the same 11:30 UTC slot type, read at the same ages.
- **Metrics, both arms, same ages:** Studio stayed-to-watch and average viewed read at 48 h and 7 d after publish (each read dated); YTA D0–D6 settled views, `averageViewPercentage`, SHORTS feed share, and the body drop (≤95% length) from the D0–D6 curve.
- **Reporting:** every row keeps the existing **60% stayed** and **70% average viewed** grades (PASS/WATCH/MISS/LOOP).

**Floors.** A row counts only with all of: ≥100 Studio views at 7 d; ≥50% SHORTS feed views (D0–D6); same slot type; no Related, privacy or packaging change in the window. Each arm needs at least 2 counted rows.

**Outcomes.**
- **Inconclusive:** any floor unmet, or fewer than 2 counted rows in either arm. Not disproved; Learning 51 stays proposed.
- **Exploratory improvement signal:** both treatment rows ≥44% stayed at 7 d and above every age-matched comparator. This is a signal for a further Chief-approved test only. It is **never** a production PASS, a rule change or proof that syntax causes the difference.
- **Not supported:** floors met and treatment rows at or below the age-matched comparator median.

**Confounders:** topic and date hook; length; cover and title; feed-push timing; the dated-event brief already requiring a statement line 1; traffic spikes such as Gliese/Geminids 7–10 Dec.

## F. Next-film recommendations and ranked ideas (restored from rev 1; proposals only)

None of these is production authority. Each stays subject to the rule-34 pause on new single-question longs (`studio/RULES.md`), the search-led topic method for topics locked from 1 Jan 2027, existing locks, Ben's OKs and Chief review.

**Recommendations tied to films**
1. **OWB:034 Pluto long `jaAIgi5WuSM`:** re-read at day 7; check whether "pluto's heart" / "pluto heart" (7 search views in 28 days) reach it. Read only.
2. **OWB:029 Betelgeuse:** leave its A/B test alone. Astrum-style "UPDATE" packaging is a candidate for a later thumbnail test only (competitor figures unverified, Appendix C).
3. **OWB:029 Shorts** `rXKIOUoZSGg`, `emKN9xjDswI`, `BXSoBnyiTNg`: observational readout only. Record whether line 1 restates the title beside their 48 h stayed.
4. **OWB:031 Related:** `QEoYKIVvKBA` stays with J5621 (J4746 is done). No action here.
5. **J5616:** Chief's script ruling on PR #1917 as normal. This audit asks for no change to it.

**Three video ideas, ranked by evidence**
1. **Gliese 710:** "gliese 710" is the top search term (21 of 269 7-day search views); two Gliese Shorts have 1.1k–1.3k YTA views (`BTuL_QBbEgY` 173.4% viewed). A search-titled Short from finished long 028 fits the pause better than a new long.
2. **Voyager 1 now:** our `9q_OvQ1Rd8Y` at 104% viewed; Astrum's Voyager video (unverified, 3.44M). Unlocked candidate 038.
3. **Neptune / Triton:** Kurzgesagt's Neptune video (unverified, 7.60M). Unlocked candidate 035.
