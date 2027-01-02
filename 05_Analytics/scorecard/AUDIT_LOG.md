# Score audit log

One section per audit (Mon, Wed, Fri). Each records the numbers, the inputs tested, and what changed or why nothing
did. Ben, 2 Dec 2026: *"keep adjusting it dynamically ... we're still getting in the low teens views when we should be
getting hundreds if not thousands. So it can definitely be improved, but I think it's the right direction."*

**How a change is made.** At most one change per audit. A change must raise the score's correlation with 48-hour
impressions by at least 0.05, and still do so when any one film is left out. It needs at least 3 new films with reads
since the last change. It goes through a PR with a test. A dated film whose pass or fail flips is reported to Ben,
never moved silently. The next audit re-checks the change on the newer films and reverts it if they go against it.

## 2 Dec 2026: baseline

25 Orbit and HOS longs (see `WEIGHTS_2026-12.md`).

- **Score vs 48-hour impressions:** +0.52 (shuffle p about 0.01). Median by step: 2/6 6, 3/6 14.5, 4/6 16, 5/6 19.5,
  6/6 37.
- **Score vs lifetime views:** about 0.
- **By part, vs 48-hour impressions:** competition +0.42, busy +0.31, search −0.06 on its own. Search plus
  competition together beat either alone.
- **Alternatives tried:** dropping search, dropping the 100k+ rule, doubling competition. None beat the current score.
- **Change:** no weight change. The bar for finished Orbit and HOS films is now 4/6, agreed with Ben 2 Dec.
- **Next inputs to test:** how often small channels break out on a topic (vidIQ outliers), title and thumbnail score
  at launch, video length, whether a Short linked to the long, and upload hour. Also add 28-day views to the Score
  tab (J4483), so the score can be tested against lasting views as well as the launch.

## 4 Dec 2026: vidIQ title and thumbnail scores tested; no change

- **Benchmark.** Orbit + HOS: 25 longs, unchanged since 2 Dec (no new 48-hour reads): score vs 48-hour impressions +0.52; parts
  competition +0.42, busy +0.31, search -0.06; median impressions by step 2/6 6, 3/6 14.5, 4/6 16, 5/6 19.5, 6/6 37. The 4/6 bar
  keeps all 6 of the top quarter and lets through 10 flops (under 20 impressions) of 18. With FOH's 5 longs pooled: +0.59 (n 30).
  FOH alone: +0.79 (n 5), still mixed up with the pilots' new-channel Suggested trial; St Nazaire (6/6) 28, Mark 14 (4/6) 6.
  28-day views: -0.10 (n 12), still no link.
- **Input tested: vidIQ's own title score and thumbnail score** (Ben, 3 Dec: *"Would it be beneficial to max these all out before
  you post? Or is this just a marketing thing by vidIQ?"*). Every public long with a launch read (31; 310 credits), current title and
  thumbnail, shuffle test 5,000:
  - Thumbnail score vs 48-hour click rate: +0.01 pooled (p 0.95), +0.13 Orbit/HOS. Vs impressions: +0.01. Vs 28-day views: -0.17 (n 13).
  - Title score vs click rate: -0.07; vs impressions: -0.35 (p 0.05, the wrong way); vs 28-day views: -0.48 (n 13, p 0.11).
  - Adding either to the topic score lowers its link with impressions (+0.52 to +0.43/+0.44 at half weight).
  - Examples: our best click rate (Periodic Table, 4.9%) has the lowest thumbnail score (20); What's Inside an Atom (211 impressions)
    scored 22. Medians: title 92, thumbnail 61.
  - One weak hint to watch, not act on: among the 8 films with 50+ impressions (where a click rate means something), title score vs
    click rate is +0.66. Too few films; re-test when 15 have 50+ impressions.
  - Caveats: most films had under 30 impressions, so their click rates are noise; titles and thumbnails changed after launch are
    scored as they are now.
- **Verdict.** vidIQ's scores do not predict our clicks or reach. The rings are box-ticking for these channels: ignore them. Titles
  and thumbnails are still judged by the channel rules and by YouTube's Test & Compare (real clicks).
- **Method fix (not a weight change).** Busy checks now also search 20+ minute videos (README): a medium-only search missed
  Drachinifel's 42-minute Iowa-class film on 2 Dec.
- **Change:** none. Fewer than 3 new Orbit/HOS films read since the 2 Dec change, and the tested inputs made the score worse.
- **Next:** the 2 Dec 4/6 bar on HOS Newton (6/6, aired 3 Dec) and the renamed Betelgeuse (5/6, 6 Dec) and Uranus (5/6, 9 Dec);
  breakout rate (vidIQ outliers) as the next input.

## 7 Dec 2026: two new reads, both against the score; video length tested; no change

- **New reads.** Magnetic Field Flips (OWB 031, 2/6, aired 2 Dec): 29 impressions at 48 h, 3.4% click rate (J4502). Newton (HOS 009,
  6/6, aired 3 Dec): 5 impressions (J4896; read at 43 h, 0 views). Higgins (FOH 015) reaches 48 h at 17:00 today and Pluto (OWB 034)
  tomorrow; both go in Wednesday's audit.
- **Benchmark (27 Orbit + HOS longs).** Score vs 48-hour impressions **+0.33** (shuffle p 0.05), down from +0.52 on the same 25 plus
  these two (the old 25 still give +0.52). Parts: competition +0.29, busy +0.16, search -0.02. Median impressions by step: 2/6 7,
  3/6 14.5, 4/6 16, 5/6 19.5, 6/6 21. The 4/6 bar keeps 7 of the top 8 (29+ impressions) and lets through 11 flops (under 20) of 19.
  Pooled with FOH's 5: +0.42 (n 32). FOH alone unchanged, +0.79 (n 5). 28-day views: -0.10 (n 12), still no link.
- **By channel.** Orbit +0.69 (n 19): the score works there. HOS **-0.54** (n 8; -0.47 to -0.49 leaving out any one film except
  Circulation, -0.90 without it): every HOS long scored 4-6, so the score barely separates them, and its two hits, Atom (211) and
  Periodic Table (82), both scored 4/6, while Newton (6/6) got 5. Hint, not a rule: HOS's hits are broad "what is / how did we find"
  science questions, its flops single-discovery stories. Judge HOS apart from Orbit until it has 10+ reads, and weigh this before
  more paid HOS work (Monday 14:41 re-score of HOS 011/013).
- **Input tested: video length** (average view seconds / average % viewed, 25 films). Length vs impressions -0.19 (p 0.38, two-sided).
  Adding it to the score at any weight lifts +0.52 to +0.53 at best (or lowers it). Mixed up with era: the four 16-22 minute films
  are Orbit's first four. Not kept.
- **Method fixes since 4 Dec (not weight changes).** Estimates now leave out the FOH pilots' new-channel trial launches (PR #1722).
  A 100k+ channel's long counts only while launch is within 7 days of it (`bigChannelUntil`, PR #1777).
- **Last change re-checked.** The 2 Dec 4/6 bar: the two new films go against the score as a whole (a 6/6 flop, a 2/6 above median),
  not against the bar itself; going back to 6/6 would have kept Newton and dropped nothing that worked. Bar kept.
- **Change:** none. Two new films since the 2 Dec change (3 needed), and length did not add.
- **Next (Wednesday 9 Dec):** breakout rate (vidIQ outliers: how often small channels beat their own average on the film's searched
  name) on the 27 Orbit/HOS films plus Higgins and Pluto. At 5 credits a call that is about 145 credits, so Wednesday's audit runs it
  as a one-off above the 40-credit cap (1,083 credits left on 7 Dec, renews 30 Dec); if it falls short, stop.

## 9 Dec 2026: three new reads; a linked Short tested; vidIQ credits rationed; no change

- **New reads.** Pluto (OWB 034, 4/6, aired 6 Dec): 60 impressions at 48 h, 0 clicks, 5 views, 6 s average. The 29 Nov star film
  (OWB 028, 2/6): 53 at 48 h, 0 clicks; both sat in their first-day check files and never reached the tab (fixed, PR #1836).
  Higgins Boat (FOH 015, 6/6): 52 at 48 h (51 from search, 0 clicks). The Journey film (J01) aired 8 Dec; its 48-hour read lands
  10 Dec, so it goes in Friday's audit.
- **Benchmark (29 Orbit + HOS longs).** Score vs 48-hour impressions **+0.27** (shuffle p 0.08), down from +0.33; +0.20 to +0.38
  leaving out any one film. Parts: competition +0.25, busy +0.25, search **-0.15** (was -0.02). Median impressions by step: 2/6 8,
  3/6 14.5, 4/6 17, 5/6 19.5, 6/6 21, still rising step by step. The 4/6 bar keeps 7 of the top 8 (53+) and lets through 11 of 18
  flops (under 20). Orbit +0.58 (n 21, p 0.005), was +0.69; HOS -0.54 (n 8, no new read); FOH +0.68 (n 6), was +0.79. All three
  pooled +0.37 (n 35). 28-day views -0.07 (n 13): still no link.
- **What the new Orbit reads say.** Both scored 0 for search (their phrases are under 750 searches a month), yet both got more
  impressions than most, and neither got a click. Impressions are not views: Pluto made 5. If the next reads repeat this, the audit
  also benchmarks against 48-hour views, not impressions alone.
- **Input tested: a linked Short near launch** (a Short whose Related video is the long, public from 3 days before to 2 days after;
  UPLOADS.json and the daily snapshots, 28 films, no credits). Against impressions -0.08; those Shorts' day-2 views +0.09 (n 16).
  Adding it at any weight lowers +0.31 to +0.25-0.29. Not kept. (025 had 1,025 Short views near launch and 53 impressions; 026 had
  307 and 9.)
- **Breakout rate not run.** vidIQ had 833 credits on 9 Dec (1,083 on 7 Dec; the 7 Dec full re-score of every film cost about 175,
  the daily lane and search checks about 50 a day). At that pace it runs out before the 30 Dec renewal, and the search-first rank
  and gap checks (FOH rules 2 and 8) need them first. Audits use no vidIQ credits until the renewal; breakout rate is the first test
  after it.
- **Method fix.** The Score tab now reads each long's 48-hour first-day check (PR #1836): Studio read first, then the first-day
  check nearest 48 h, then the ledger. Video ids added for OWB 031, J01, the sleep film and Stuka.
- **Last change re-checked.** The 2 Dec 4/6 bar: Pluto (4/6) passed and landed in the top quarter; the star film (2/6) failed and
  landed there too. One each way. Bar kept.
- **Change:** none. Three new reads since the change, but the input tested did not add 0.05.
- **Next (Friday 11 Dec):** the Journey film's 48-hour read; a no-credit test of whether a title that states a number or the stakes
  (LEARNINGS rules 15 and 26) goes with more impressions and clicks.

## 11 Dec 2026: one new read; stakes words in the title look promising; no change

- **New read.** The Journey film (OWB J01, 5/6, aired 8 Dec): 19 impressions at 48 h, 0% click rate, 6 views. That is below the 5/6
  median. By about day 3, Ben's Studio screenshot showed 47 impressions at 6.4% click rate, but average view duration was 0:25 of 58:23.
  The J5398 autopsy traced the early exits to the cold open, and J5489 trims it in Studio Editor. No other long aired since 9 Dec.
  The HOS compilation (10 Dec) reads 12 Dec.
- **Benchmark (30 Orbit + HOS longs with a score and a 48 h read).** Score vs 48 h impressions **+0.27** (shuffle p 0.07), unchanged
  from 9 Dec; +0.21 to +0.38 leaving out any one film. By channel: Orbit +0.56 (n 22), HOS -0.54 (n 8), FOH +0.68 (n 6); all three
  pooled +0.37 (n 36). By part: competition +0.25, busy +0.24, search -0.14. Median impressions by step: 2/6 8, 3/6 14.5, 4/6 17,
  5/6 19, 6/6 21. The 4/6 bar keeps 7 of the top 8 (53+) and lets through 12 of 19 flops (under 20). 28-day views -0.08 (n 14):
  still no link.
- **Input tested: the title states a number or the stakes** (LEARNINGS rules 15 and 26; no credits).
  - *A number in the title:* 2 films, too few to judge (+0.18 alone; adding it gives +0.28 to +0.29).
  - *Stakes words in the title:* the frozen list is `survive, lost, left, die(s), stop(s), flip(s), explode, melt(s), kill, danger,
    disappear, never, impossible, zero, beat, fail(ed)`. Five films have one: Last Star (76), Saturn's rings (466), robot on Mars
    (53), magnetic field flips (29) and Pluto (60). Median 60 against 13 for the other 25. Alone it scores +0.50 against impressions
    and +0.28 against 48 h click rate. Adding 1 point gives **+0.40** (from +0.27), a gain of +0.11 to +0.15 leaving out any one film.
  - *Caution:* the word list was written after looking at our titles and covers only 5 films, so this is a candidate, not proof. It
    matches the breakout-channel study (05_Analytics/BREAKOUT_CHANNELS_2026-12-10.md): the winners sell stakes or a story, not a
    subject label.
- **Breakout Score (J5437, MacBook, PR #1872, open).** It is a 10-point format score built on 645 longs from 14 breakout channels,
  weakly predictive on the held-out channels (mean r +0.09, AUC 0.56). On our own 39 longs it separates nothing, because none broke
  out. The Chief reviews it before Monday. It stays a shadow score; its blind scores for the December test films are in
  05_Analytics/tests/BREAKOUT_TESTS_2026-12.md.
- **Last change re-checked.** The 2 Dec 4/6 bar: J01 (5/6) passed and landed below the median. Bar kept.
- **Change:** none. Only one new read since the last change (3 needed). The stakes-word candidate is frozen as written above and
  tested forward, unchanged, on the next launches: Mosquito, the sleep film, Stuka, Every Planet, HOS 011, Dambusters and Hobart's
  Funnies. If it still adds 0.05 or more with 3+ new reads, it becomes the next change, through a PR to `scorecard.py`.
- **Next (Monday 14 Dec):** the Mosquito and sleep-film 48 h reads; the stakes-word forward check; the Monday re-score at the 14:41 sweep.

## 14 Dec 2026: no new scored reads; the Breakout Score reviewed and kept as a shadow score; no change

- **New reads.** None among scored films since 11 Dec.
  - The HOS compilation (`uAomPaOBrM8`, aired 10 Dec) read 4 impressions and 0 views at 48 h. It is not a topic-scored film, so it is outside the benchmark.
  - Mosquito (FOH 006, 6/6, aired 12 Dec) had 11 impressions and 5 views at 6 h. Its 48 h read lands tonight at 17:00Z.
  - The sleep film's 48 h read lands at 21:00Z.
- **Benchmark.** Unchanged from 11 Dec: Orbit + HOS **+0.27** (n 30), all three channels pooled +0.37 (n 36), 28-day views -0.08 (n 14).
- **Stakes-word forward check.** No film on the frozen forward list has a 48 h read yet. The first are Mosquito and the sleep film tonight, Stuka on 17 Dec and Every Planet on 18 Dec. None of their titles uses a word from the frozen list, so for now they only fill the "no stakes word" side.
- **Breakout Score (J5437, MacBook, PR #1872): reviewed, merged as a shadow score, not a gate.**
  - **Data.** A 10-point pre-publish score built on 606 aged longs from 14 breakout channels: 8 to build it, 6 held out unseen.
  - **Training channels:** within-channel r +0.19, p 0.001.
  - **Held-out channels:** r +0.09, p 0.10, AUC 0.56, right direction on 5 of 6. Films scoring 8-10 broke out 62.5% of the time, against 24.4% at 0-3.
  - **Our own 39 longs:** it separates nothing, and neither does the 6/6 score, because none of our films has broken out.
  - **Signals that held up on unseen channels:** subject fame, the subject appearing in YouTube autocomplete, a hook rather than a "Subject: Subtitle" label, a channel title formula, and a concise title.
  - **Signals that did not hold up:** runtime, saturation and near-black thumbnails.
  - **The colon finding** runs against our search-first title rule (LEARNINGS 26). It is being tested live: Stuka (curiosity title, no colon) against Mosquito (colon search title), Breakout Test 1.
  - The blind December scores are in `05_Analytics/tests/BREAKOUT_TESTS_2026-12.md` and are read on 24 Dec (J5436).
  - Kept as written. The leaner 5-signal version is not adopted until that readout, so the blind test stays honest.
- **Input tested.** None new. The audits spend no vidIQ credits until the 30 Dec renewal, and breakout rate is still the first test after it.
- **Picture rule added (not a score change).** LEARNINGS rule 53: a code graphic keeps moving, or is on screen for 6 s or less. Evidence: J5525, where 9 of 10 long graphic runs in Every Planet sat still for 7-10.5 s.
- **Last change re-checked.** The 2 Dec 4/6 bar: no new reads to check it against.
- **Change:** none. There were no new reads.
- **Next (Wed 16 Dec):**
  - the Mosquito and sleep-film 48 h reads;
  - the stakes-word forward check;
  - a no-credit test of video length against 48 h impressions, using the launch files' seconds.

## 16 Dec 2026: two new reads; video length is a confounded candidate; no change

- **New reads (48 h).**
  - The sleep film (OWB SLEEP01, 6/6, `13q4_EoLEN4`): 29 impressions, 3.4% click rate, 3 views. That is the 6/6 median.
  - Mosquito (FOH 006, 6/6, `9YeKm3e2xto`): 50-52 impressions, 1.9-2% click rate, 10 views. FOH is judged apart.
  - Not yet read: Stuka (aired 15 Dec; reads 17 Dec) and Every Planet (airs 16 Dec; reads 18 Dec).
- **Benchmark (`scorecard.build`, 32 Orbit + HOS longs with a score and a 48 h read).**
  - Score vs 48 h impressions **+0.27** (shuffle p 0.07), unchanged; +0.21 to +0.36 leaving out any one film.
  - By channel: Orbit +0.55 (n 23), HOS -0.30 (n 9), FOH +0.60 (n 7); all three pooled +0.38 (n 39).
  - By part: competition +0.21, busy +0.19, search -0.04.
  - Median impressions by step: 2/6 8, 3/6 14.5, 4/6 16, 5/6 19, 6/6 29.
  - The 4/6 bar keeps 7 of the top 8 (53+) and lets through 13 of 20 flops (under 20).
  - 28-day views -0.11 (n 15): still no link.
- **Stakes-word forward check (frozen list, 11 Dec).** Neither new title uses a listed word, so both fill the "no stakes word" side. On the full set the candidate still lifts the score to +0.40, a gain of +0.10 to +0.14 leaving out any one film. But that rests on the same 5 back-catalogue films. The forward list has only one Orbit/HOS read so far (the sleep film). It is still a candidate.
- **Input tested: video length (no credits; seconds from launch files and snapshots, all 32 films).**
  - Length against 48 h impressions -0.13; against 48 h click rate -0.27.
  - Films over 12 min: median 6 impressions (n 7), against 16 for 12 min or less (n 25).
  - A -1 point for over 12 min lifts the score to **+0.37**, a gain of +0.06 to +0.11 leaving out any one film.
  - *Confounded:* the 7 long films are the first four Orbit longs (001-004, from the channel's low-reach first weeks) plus the three long-format tests (J01, SLEEP01, HOS 099). Those tests are judged by their own readouts on 22, 26 and 30 Dec (Rule 34). A length penalty now would pre-judge the format test. So it is a candidate, re-checked after those readouts and on new films only.
- **Last change re-checked.** The 2 Dec 4/6 bar: both new reads are 6/6 passes and landed at or above the 6/6 median. Bar kept.
- **Change:** none. Neither candidate has 3+ forward Orbit/HOS reads since it was frozen.
- **Next (Fri 18 Dec):**
  - the Stuka and Every Planet 48 h reads;
  - the stakes-word forward check;
  - video length on new films only.

## 18 Dec 2026: no new Orbit or HOS reads; search-first and short titles tested; no change

- **New reads.**
  - Stuka (FOH 018, 6/6, `YR4Hbvg5-iw`) 48 h: 105 impressions, all Search, 0% click rate. FOH is judged apart.
  - FOH now: score against 48 h impressions +0.54 (n 8), with the new-channel pilots still in it.
  - No new Orbit or HOS 48 h read. Every Planet (OWB 064, 6/6) had 32 impressions at about 37 h; its 48 h read is due 18 Dec 18:05Z. HOS 011 did not air: moved to 11 Feb 2027, picture not ready.
- **Benchmark (`scorecard.build`, 32 Orbit + HOS longs): unchanged.**
  - Score against 48 h impressions **+0.27** (shuffle p 0.07). Orbit +0.55 (n 23), HOS -0.30 (n 9), all three pooled +0.40 (n 40).
  - By part: competition +0.21, busy +0.19, search -0.04.
  - Median impressions by step: 2/6 8, 3/6 14.5, 4/6 16, 5/6 19, 6/6 29.
  - 28-day views -0.11 (n 15).
- **Input tested 1: the title starts with the plain search phrase (rule 26 search-first; no credits).**
  - Only 3 of 32 titles start with it (median 8 impressions, against 16 for the rest).
  - Adding a point lowers the score's link to **+0.20**, a change of -0.08 to -0.01 leaving out any one film. Rejected.
  - Caveat: titles are as they are now, and several were retitled after launch.
- **Input tested 2: a short title, 40 characters or fewer.**
  - Lifts the link to +0.33, but the gain is only +0.02 to +0.07 leaving out any one film. That is under the 0.05 bar.
  - All 7 short titles launched before 9 Nov, when the search-first titles began. Within the early films the link is +0.32; there are none late.
  - Confounded with time. Kept as a candidate for new films only.
- **Seen in passing.** The four biggest 48 h launches were Saturn 466, Venus 384, Atom 211 and Periodic Table 82. All four are short, plain questions about one famous subject. Saturn and Venus were Home-feed trials that converted at 2% (`05_Analytics/owb/HOME_TRIALS_SATURN_VENUS_2026-12-18.md`).
- **Re-scores (10 credits):**
  - Hobart's (FOH 010, airs 22 Dec, breakout test): under 750 searches a month, competition 54, top markets none.
  - Atlantic Wall (FOH idea, film 021, for J5476/J5477): 58,457 searches a month (-43% trend), competition 51, top markets BD 22%, NL 17%, DE 11%. No English-speaking market in the top 3, and vidIQ gave no US monthly figure. The film's market check fails unless US demand of 3,000+ a month is shown.
- **Last change re-checked (2 Dec 4/6 bar):** no new Orbit/HOS read against it. Kept.
- **Change:** none.
- **Next (Mon 21 Dec):**
  - the Every Planet 48 h read;
  - Dambusters (19 Dec) and Uranus (20 Dec) 48 h reads;
  - stakes words and short titles on new films only;
  - the format-test readouts on 22, 26 and 30 Dec.

## 20 Dec 2026 (note for the Mon 21 Dec audit): what the FOH surge says about the score

Ben, 20 Dec: *"What's this do to the score system"*. This is a note, not a change.

- **The surge (public views, 06:40Z 20 Dec):** every FOH film that took off on 19-20 Dec scored 5 or 6:
  - Higgins 6/6: 111 views (Studio 182).
  - Stuka 6/6: 65 (130).
  - Mosquito 5/6: 65 (82).
  - Dambusters 5/6: a good start, 2.7% at 16 h.

  The two 4/6 films are the weakest: Torpedoes 2 and B-29 21. So the score worked as a **floor**. It did not separate films inside 5-6: Mulberry (6/6) has 48 views and St Nazaire (5/6) has 21.
- **The engine was Suggested, not search.**
  - Higgins: 90% Suggested, 5% Search. Over half came from one maritime-history video (a 1976 tanker wreck) and 14% from a PT-boat video.
  - The score's strongest part is search demand, which paid little.
- **The 48 h outcome missed both late risers:**
  - Higgins at 48 h: 51 impressions, all Search, 0 clicks.
  - Stuka at 48 h: 105, all Search, 0%.
  - Both took off at day 5-14, so a 48 h-only outcome labels them flat.
- **To test on Monday (leave-one-out, adopt only at +0.05 or more):**
  1. Record a **14-day and 28-day outcome** (impressions and Suggested share) next to the 48 h one. This is data only and changes no score.
  2. A candidate **Suggested-fit** input: count the high-view videos from the last 12 months on neighbouring subjects that ours could sit beside (ship, aircraft and engineering history for FOH). Higgins' referrers suggest it matters.
  3. Keep packaging out of the topic score. The thumbnail lessons go to FOH Rule 2 at the 24 Dec readout (J5436).
- **Watch:** Hobart's Funnies (3/6, airs 22 Dec as breakout Test 3, launching with the tank thumbnail J6509) tests whether the floor holds for a low-search, person-led film.

## 21 Dec 2026: FOH later views follow the score; Suggested-fit test waits for vidIQ credit; no change

- **New reads since 18 Dec:** Every Planet (OWB 064, 6/6) 48 h = 32 impressions, worse than predicted (busy 11.3 at launch). HOS 011, Dambusters and Uranus have no 48 h read yet: the Mini's relay has been down since 20 Dec 22:41Z, so Studio reads are waiting.
- **Benchmark (scorecard.py):** score against 48 h impressions +0.41 (41 films, same as 20 Dec); against 28-day views +0.04 (17 films; was -0.11 on 15).
- **Test 1 (from the 20 Dec note): a later outcome for FOH.** These are public views at 08:55Z today (vidIQ read made for Ben, no extra credits). Films 001-006, 015 and 018; Dambusters is too young.

  | Film | Score | 48 h impr | Age (days) | Views now |
  |---|---|---|---|---|
  | 018 Stuka | 6 | 105 | 6 | 318 |
  | 015 Higgins | 6 | 52 | 16 | 255 |
  | 006 Mosquito | 6 | 50 | 9 | 131 |
  | 002 Atlantic | 5 | 1,044 | 27 | 88 |
  | 001 Mulberry | 6 | 1,561 | 29 | 49 |
  | 005 St Nazaire | 6 | 28 | 20 | 21 |
  | 003 B-29 | 4 | 11 | 23 | 21 |
  | 004 Torpedoes | 4 | 6 | 21 | 2 |

  - Score against views now: **+0.64** (n 8; leave-one-out +0.45 to +0.80), and **+0.74** without the two pilots (which rode the new-channel trial). The newest films have the most views, so this is not just older films having had more time.
  - **Correction to the 20 Dec note:** without the pilots, 48 h impressions rank later views almost exactly (+0.99, n 6). The late risers were small at 48 h but already ahead of the films that stayed flat. So the 48 h outcome ranks FOH films correctly, even though its numbers are small; late growth (Suggested) multiplies them.
  - **Reading:** on FOH the score is a working floor and a fair ranker; 4/6 films stay flat. This supports Ben's 21 Dec rule 6 change (5/6 with one near point may publish) and gives no reason to lower the bar further.
- **Test 2 (Suggested-fit): not run.** It needs a vidIQ outlier search per film (about 45 credits for 9 films), and 68 credits are left until the 30 Dec renewal, kept for lane checks and Monday re-scores. First test after the renewal, with the 24 Dec readout's results.
- **Change:** none to scorecard.py. README notes FOH's new 5/6 allowance (a rule change by Ben, not a score change).
- **Next (Wed 23 Dec):** the 48 h reads for HOS 011, Dambusters and Uranus, once the Mini is back; Hobart's (22 Dec) at 48 h; the 24 Dec readout (J5436) rebuilds the score with the shadow Breakout Score.

## 23 Dec 2026: no change; "recent hits" gets a fair test from Saturday; five records corrected

- **New reads since 21 Dec:** Dambusters 48 h = 89 impressions, 3.4% click rate (17 views at 3 days). The two pilots reached 28 days: Mulberry 49 views, Atlantic 88. Hobart's 48 h read is due 24 Dec 17:00Z.
- **Benchmark, re-derived by an independent reader with their own code (same figures):**

  | Topic score against | Films | Rank correlation | One film left out |
  |---|---|---|---|
  | 48 h impressions | 42 | +0.43 | +0.40 to +0.50 |
  | 7-day views | 28 | +0.39 | +0.33 to +0.47 |
  | 28-day views | 18 | +0.13 | +0.02 to +0.28 |

  By channel, 48 h: Orbit +0.55, Field Order History +0.49, History of Science -0.30 (9 films). Of the 17 films with 10 views or fewer in their first week, the 5-or-more bar would have stopped 14. It keeps 5 of the 7 best.
- **Test 1, the independent story mark (9 Field Order History films):** adds nothing to 48 h impressions (alone -0.17) and makes the 7-day fit worse. It does better on later views and minutes watched. The 48 h figure mostly shows whether YouTube displayed the film, before anyone could judge the story. It stays in the film score, not the topic score.
- **Test 2, recent hits (popular videos on the same subject):** fails on 48 h impressions. On later views, half a point for 1 or 2 hits and one point for 3 or more lifts the correlation a lot: 7-day views +0.62 to +0.84, views so far +0.48 to +0.73, and it holds with any one film left out.
- **Why that is not a change yet:** a second reader tried 60 formulas on 10 outcomes. Random marks on nine films pass the same rule about one time in three. The hits were counted on 22 December, after all nine films were out, and include videos that came after ours. 897 of the nine films' 1,125 views arrived between 18 and 23 December, almost all on three films, so it may be one event for the channel rather than nine results. On views as they stood on 18 December the formula fails.
- **The fair test, fixed now:**
  - **Formula:** topic score, plus 0.5 for 1 or 2 hits, plus 1 for 3 or more. No other version will be tried on these films.
  - **Count:** videos with 30,000+ views on the same subject in the 90 days before release, off-topic ones struck out by hand, recorded before the film goes public (`wave`).
  - **Outcome:** public views 14 days after release.
  - **Films:** Field Order History longs released from 26 December. First read after four of them, and it becomes part of the score only if it beats the topic score alone on those new films.
  - **What it predicts so far:** Liberty Ships (5 hits), P-38 (6) and Yamato (6) gain a point; Ghost Army (0) gains nothing, so it should come last of the four for its topic score.
- **Records corrected:** Uranus was still down as released on 20 December (it is private for 27 December). Anesthesia was still down as released on 17 December (now 11 February). Torpedoes went public on 30 November, not 1 December. Liberty Ships has its confirmed date and today's green rival check. P-38 and Evolution have their video ids. The three History of Science films for 7, 14 and 21 January were missing and are added with their November search numbers; Edison and Tesla's exact phrase has only 4,071 searches a month.
- **Change:** none to `scorecard.py`. No dated film's verdict flipped.
- **Next (Fri 25 Dec, or the first audit after):** Hobart's 48 h read, the 24 December readout (`J5436`), and Uranus's 2-day rival check. After the vidIQ renewal on 30 December: re-score 024 to 029 and the three January History of Science films.

## 25 Dec 2026: no change; one new read, and too few films to test the two scores together

- **New reads since 23 Dec:** Hobart's Funnies at 48 h, 53 impressions, 0% click rate (topic score 3, a deliberate people-led test; the score expected under 300). Stuka reached 7 days with 1,744 impressions, 2.0% and 459 views. No long has aired since 22 December. A change needs three new films, so none was possible today.
- **Benchmark, same method as 23 Dec:**

  | Topic score against | Films | Rank correlation | One film left out | 23 Dec |
  |---|---|---|---|---|
  | 48 h impressions | 43 | +0.40 | +0.36 to +0.46 | +0.43 |
  | 7-day views | 29 | +0.39 | +0.34 to +0.48 | +0.39 |
  | 28-day views | 20 | +0.14 | +0.03 to +0.28 | +0.13 |

  By channel, 48 h: Orbit +0.55 (24), Field Order History +0.34 (10), History of Science -0.30 (9). Of 17 films with 10 views or fewer in their first week, a bar of 5 would have stopped 14; it keeps 5 of the 7 best.
- **Parts:** search is the only part that follows 7-day views (+0.42, 29 films). Competition does not (-0.08). How busy the topic is follows 48 h impressions (+0.31), not later views.
- **Input tested, the two scores together:** cannot be judged. Only four films already out have both marks. Two pass both (Higgins Boat, 253 views; Stuka, 478). Two do not (Mosquito, film 6 of 10, 221 views; Hobart's, topic 3, 9 views at three days). Mosquito would have been held back by the film mark and is our third best film, so the film mark is not yet shown to pick winners. The next four launches are the test.
- **Recent-hits test (fixed on 23 Dec):** starts tomorrow with Liberty Ships. Its forecast was written before release: about a 1 in 4 chance of 200 views in 14 days (`ww2-channel` `05_Analytics/forecasts/LIBERTY_SHIPS.md`).
- **A lead, not a test:** that forecast's list found *Why America's Best WWII Carriers Had Wooden Decks*, 108,509 views in five days from a channel with 217 subscribers (read 25 Dec 08:04Z). It is next door to our planned film 029, escort carriers. To score once vidIQ renews on 30 December (`J6542`).
- **Change:** none to `scorecard.py`. No dated film's verdict flipped.
- **Next (Mon 28 Dec):** Liberty Ships at 48 h, Dambusters at 7 days, the sleep film's test result. vidIQ checks return on 30 December.

## 26 Dec 2026: what each score is judged on (note, no change to either score)

Ben asked whether the film score can be checked quickly against clicks and watch length. From the next audit, each score is read against the thing it can affect:

- **Topic, title and thumbnail:** showings and click rate. No reading under 100 showings; a fair one needs about 1,000. Recent films had 50 to 105 in their first 48 hours.
- **The film:** share still watching at 1:00 and 10:00, and average share viewed. No reading under about 100 views. Views and clicks do not judge it.
- **So far (22 Dec curves, 69 to 129 viewers each):**

  | Film | Film score | At 1:00 | At 10:00 |
  |---|---|---|---|
  | Higgins | 9 | 91% | 68% |
  | Stuka | 8 | 72% | 49% |
  | Mosquito | 6 | 80% | 68% |

  The best mark held best at 1:00, but the lowest mark beat the middle one. The film checks were drawn partly from these three films, so this is not a test. Liberty Ships is the first fair one.

## 26 December 2026: what would count as proof (written before the results; Ben asked)

- **A hit** is 200 public views in 14 days. Before Liberty Ships, 3 of 10 Field Order History longs had one, so luck alone gives about 3 in 10.
- **The recipe works** if 5 or more of the eight films from Liberty Ships (26 Dec) to Typhoon (19 Jan) are hits. By luck alone that happens about 1 time in 17. Two or more of the first four happens by luck about 1 time in 3, three or more about 1 in 12: encouraging, not proof.
- **The scores work** is a separate question: the higher-scored films must also beat the lower-scored ones. All eight were passed at about 8 or more, so there is little spread to test, and eight hits would still not show it.
- Films out between 26 Dec and 2 Jan are read as slightly flattered by the holiday. Read on 2 February (J6212).

## 28 Dec 2026: what we learnt, and what it changed (Ben: "how are we improving our two score systems based on what we have learnt")

- **Added, film score:** the first look, a must-pass with no points. Read on seven dated films: three passed, four failed (WW2 013, 022, 028, OWB 029), all four marked 9 or 10 out of 10 before it. Their openings are being changed.
- **Added, both scores:** each mark sits beside the viewer number it should move (`viewers`).
- **Tested and dropped, first score:** guessing the better thumbnail blind (`J7265`, 37 of 70, chance 35).
- **Not changed:** the points, the 8 out of 10 cut-offs, and the 2 February reading. No single film moves a mark; eight films decide.
- **To test at the next audit: YouTube's own search suggestions.** How many ways YouTube finishes the subject's name when it is typed. It was the signal that held up best on the six channels our rules were not built from (+0.165, five of six), and the score does not use it. Already recorded for six Field Order History films in `BREAKOUT_SCORE_2026-12.json` (Higgins 10, B-29 10, Atlantic 10, Mulberry 6, St Nazaire 3, Mark 14 3); add the later films. B-29 had 10 and still flopped, so it earns points only on the usual test.

## 28 Dec 2026, 11:32: search suggestions tested; no change to either score

- **New reads since 25 Dec:** Dambusters reached 7 days with 34 views. The B-29 (21) and Franklin's kite (26) reached 28 days. No new 48-hour read: Liberty Ships gets its own at 17:00Z today, Uranus tomorrow. A change needs three new films, so none was possible today.
- **Liberty Ships** had 550 views at 38 hours, so it is a hit by the rule written on 26 December (200 in 14 days). That is 1 of 1 towards the 5 of 8. It was marked 10 for the topic, title and thumbnail and 9 for the film.
- **Benchmark, same method as 25 Dec:**

  | Topic score against | Films | Rank correlation | One film left out | 25 Dec |
  |---|---|---|---|---|
  | 48 h impressions | 43 | +0.40 | +0.36 to +0.46 | +0.40 |
  | 7-day views | 30 | +0.42 | +0.38 to +0.50 | +0.39 |
  | 28-day views | 22 | +0.18 | +0.08 to +0.32 | +0.14 |

  By channel, 48 h: Orbit +0.55 (24), Field Order History +0.34 (10), History of Science -0.30 (9). Search is still the only part that follows 7-day views (+0.43). Competition does not (-0.06).
- **Input tested, YouTube's search suggestions** (how many ways YouTube finishes the subject's name; counts already on file from 11 December, nothing read today). Three ways of adding it were tried; one point for 6 or more did best:

  | Against | Films | Now | With it | One film left out | A shuffled column does as well |
  |---|---|---|---|---|---|
  | 48 h impressions | 43 | +0.40 | +0.46 | +0.04 to +0.08 better | 1 time in 40 |
  | 7-day views | 30 | +0.42 | +0.49 | +0.05 to +0.08 better | 1 time in 33 |
  | 28-day views | 22 | +0.18 | +0.22 | +0.02 to +0.06 better | 1 time in 4 |

- **Why it is not added:** (1) It mostly repeats the search point. Seven films have fewer than 6 suggestions, and six of those already get 0 for search. (2) With one film left out, the gain drops under the 0.05 we ask for. (3) On ten other channels, subjects with 6 or more did better on only six, no better than a coin. (4) Thirty of our 43 films have the full 10, B-29 included, so it cannot tell our good topics apart. **Dropped.** What it does confirm: a subject hardly anyone searches for starts with almost nothing (6 impressions in 48 h at the middle, against 28).
- **Viewer numbers:** nothing new is ready. Liberty Ships' retention graph comes with its 48-hour read tonight (`J6850`), the first fair test of an opening mark.
- **Corrected:** the README said Stuka's film scores 6. It is 8; Mosquito's is 6.
- **Change:** none to `scorecard.py` or `film_score.py`. No dated film's verdict flipped. 0 vidIQ credits.
- **Next (Wed 30 Dec):** Liberty Ships at 48 h beside its marks, the Rubber Tanks' first night, Every Planet at 14 days. vidIQ renews that night. **To test then:** whether search should count for more and competition for less, since only search follows later views; fixed in advance as search out of 3 and competition out of 1, against 7-day views, and changed only if films from 26 December agree.

## 30 Dec 2026, 11:32: search up, competition down passes on the old films; it waits for new ones

- **New reads since 28 Dec:** Liberty Ships at 48 hours (5,240 impressions), Uranus at 48 hours (10), Stuka at 14 days (492 views). Rubber Tanks had 2 views at its first night. Every Planet reaches 14 days at 18:00Z tonight (`J6916`).
- **Benchmark, same method as 28 Dec:**

  | Topic score against | Films | Rank correlation | One film left out | 28 Dec |
  |---|---|---|---|---|
  | 48 h impressions | 45 | +0.44 | +0.41 to +0.51 | +0.40 |
  | 7-day views | 31 | +0.38 | +0.33 to +0.46 | +0.42 |
  | 14-day views | 30 | +0.39 | +0.34 to +0.48 | +0.34 |
  | 28-day views | 24 | +0.21 | +0.13 to +0.32 | +0.18 |

  By channel, 48 h: Orbit +0.57 (25), Field Order History +0.40 (11), History of Science -0.30 (9). Search follows later views (+0.39 at 7 days, +0.46 at 14, +0.33 at 28). Competition follows none of them (-0.08, -0.02, +0.03). Busy only follows the first 48 hours (+0.35).
- **Change tested, fixed on 28 December before looking:** search out of 3 and competition out of 1, busy still out of 2.

  | Against | Films | Now | Changed | One film left out |
  |---|---|---|---|---|
  | 7-day views | 31 | +0.38 | +0.46 | +0.05 to +0.11 better |
  | 14-day views | 30 | +0.39 | +0.50 | +0.08 to +0.14 better |
  | 28-day views | 24 | +0.21 | +0.34 | +0.09 to +0.18 better |
  | 48 h impressions | 45 | +0.44 | +0.40 | 0.02 to 0.06 worse |

  Orbit gains most (7-day +0.29 to +0.45). Field Order History barely moves (+0.47 to +0.48), because its films mostly have full marks for both.
- **Why it is not made today:** the idea came from these same films, so doing well on them proves little. The rule set on 28 December was that films from 26 December must agree, and none of them is a week old. Ben was also told that points and cut-offs stay as they are until the title trial is read on 2 February.
- **What decides it.** The two versions disagree on films already dated, which makes a fair test:

  | Film | Out | Now | Changed |
  |---|---|---|---|
  | The Fighter Built Too Fast for Its Own Controls | 2 Jan | 4, fails | 5, passes |
  | His Hawker Typhoon Lost Its Tail at 27,000 Feet | 19 Jan | 5, passes | 4.5, fails |

  Written before either is out: the change is made on 2 February if the 7-day gain over every film with a 7-day read, those from 26 December included, is still 0.05 or more with any one film left out, and the first film beats the second at 7 days. Otherwise it is dropped. It would also let two parked subjects through (Operation Pedestal, the Catalina that found the Bismarck).
- **New input noted, not testable here:** today's study of 100 small war channels (ww2 `05_Analytics/SMALL_CHANNEL_BREAKOUTS_2026-12-30.md`) found films told through somebody's eyes break out 41% of the time against 16% for the same channels' other films. None of our own aired titles is that kind, so there is nothing to benchmark. It runs as a film test, not a score point.
- **Change:** none to `scorecard.py` or `film_score.py`. No dated film's verdict flipped. 0 vidIQ credits.
- **Next (Fri 1 Jan):** Every Planet at 14 days, Rubber Tanks at 48 hours, and the February subjects scored tonight, with both versions shown side by side.

## 1 Jan 2027, 11:32: how often small channels break out on our subject tells us nothing; no change

- **New reads since 30 Dec:** Every Planet at 14 days (24 views), Rubber Tanks at 48 hours (152 impressions, 3 views), and the magnetic field (14) and Newton's Moon (5) at 28 days. Liberty Ships has 597 views at five and a half days; its 7-day read is on 3 January. That is one new launch read since the last audit, and a change needs three.
- **Benchmark, same method as 30 Dec:**

  | Topic score against | Films | Rank correlation | One film left out | 30 Dec |
  |---|---|---|---|---|
  | 48 h impressions | 46 | +0.45 | +0.42 to +0.52 | +0.44 |
  | 7-day views | 31 | +0.38 | +0.33 to +0.46 | +0.38 |
  | 14-day views | 31 | +0.42 | +0.37 to +0.50 | +0.39 |
  | 28-day views | 26 | +0.11 | +0.02 to +0.20 | +0.21 |

  By channel, 48 h: Orbit +0.57 (25), Field Order History +0.33 (12), History of Science -0.30 (9). The fall at 28 days is mostly Newton's Moon, which scored 6 and had 5 views. On History of Science the score has never pointed the right way.
- **What the pass mark of 5 does, by 14-day views (31 films):**

  | Topic score | Films | Middle film, 14-day views |
  |---|---|---|
  | 0 to 3 | 5 | 12 |
  | 4 | 14 | 8.5 |
  | 5 | 4 | 51.5 |
  | 6 | 8 | 33.5 |

  It keeps six of the best seven and lets through three of the worst sixteen. So it is good at stopping weak subjects and poor at ranking the ones it passes.
- **Input tested, the breakout rate** (waiting since 7 December): how often films on our subject reached three times their own channel's usual views. Counted for free in the 2,497 films from 118 war channels we already hold, for the 12 Field Order History films that are out.

  | Against | Films | Breakout rate | Topic score | Score with a breakout point |
  |---|---|---|---|---|
  | 48 h impressions | 12 | -0.12 | +0.33 | +0.18 |
  | 7-day views | 10 | -0.07 | +0.47 | +0.51 |
  | Views to date | 12 | +0.16 | +0.73 | +0.72 |

  **Dropped for the score.** It adds nothing. It is also thin: nine of our twelve subjects appear in six or fewer of those 2,497 films. The two with the most, U-boats (55 films) and the B-29 (18), gave us 92 and 21 views. Counting how rare a subject is on those channels does no better (+0.04 with views to date). Paying vidIQ for the same number is not worth it.
- **Search out of 3, competition out of 1** (waiting for February): still ahead on the old films, +0.08 at 7 days, +0.10 at 14 and +0.14 at 28, and 0.04 behind on 48-hour impressions. No film from 26 December has a 7-day read yet. The first of the two films it is judged on, *The Fighter Built Too Fast for Its Own Controls*, moved from 2 to 9 January, so its 7-day read is 16 January and the Typhoon's is 26 January. Both still land before 2 February, and the rule written on 30 December stands.
- **February's subjects score the same both ways:** the Fw 190, Willow Run, the P-40 and the MiG-15 are 6 under either version, so the choice of version holds nothing up.
- **Records mended:** ten dated films had no video number in `scores.json`, or an old one, so their launch numbers could not reach the Score tab. Rubber Tanks' 48-hour read now counts.
- **Change:** none to `scorecard.py` or `film_score.py`. No dated film's verdict flipped. 0 vidIQ credits.
- **Next (Mon 4 Jan):** Liberty Ships at 7 days, the ball turret's first 48 hours. **To test then:** whether History of Science needs its own reading of the score, since it runs backwards there on nine films.

## 1 Jan 2027, 13:30: both scores tried on other channels' hits and flops (Ben's audit)

Ten hits and ten flops from five small war channels, beside Field Order History's first 12 films. Full table with the number behind every check: ww2-channel `05_Analytics/BREAKOUTS_SCORED_2027-01-01.md`.

| Hit against flop, same channel, 20 pairs | Hit better | Flop better | Tie or no number |
|---|---|---|---|
| Topic score | 11 | 6 | 3 |
| Big channel on the subject | 6 | 0 | 14 |
| Lower competition | 11 | 5 | 4 |
| More searches | 7 | 11 | 2 |
| Film score (without pictures, of 8) | 8 | 8 | 4 |

- **Topic score:** leans the right way on channels it was never built on. On our 12 films it is +0.80 against views to date.
- **Film score:** no link with views, there (8 each) or here (0.00). It is read against how long people stay, and only that.
- **For 2 February:** this is evidence against giving searches more weight and competition less, which the older films favour. Settle it on both sets, not one.
- **Audience rule:** it gives the KV-2 film 0 (Germany, Pakistan, Ukraine lead the searches). That film has 75,601 views. One case; brought up on 2 February.
- **Answer times:** a blind reader puts the Stuka's answer at 6:53 and the Mosquito's at 2:49, where our rows say 16:05 and 13:09. Rows are not changed after launch. On the next eight films our times and the reader's agree within three minutes, six of them within 90 seconds. Yamato and the P-38 are marked as following someone; the reader found no one person in either.
- **Change:** none to either score.
