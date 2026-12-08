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
