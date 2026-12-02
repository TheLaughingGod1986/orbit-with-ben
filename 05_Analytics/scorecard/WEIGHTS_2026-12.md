# Does a higher score mean more views? Orbit and History of Science, 2 Dec 2026

Ben, 2 Dec: *"try to get all the scores for all the past videos ... justify that higher score does mean higher views,
and possibly help us adjust the score."*

**Data.** Every Orbit and HOS long published so far is in `scores.json`, scored after launch in the J4163 backtest
(search and competition from vidIQ on 30 Nov; busy from the YouTube Data API for the 7 days before each air date).
25 have a full score and a 48-hour impressions read. Two are unscored because their topics are searched too little
for vidIQ to measure: *How Long Will Anything in Space Last?* (6 views) and *The Willow Tree That Was Made of Air* (26).
Lifetime views come from the dashboard read of 2 Dec (`05_Analytics/dashboard/data.json`).

## Results

**1. Yes, a higher score means more impressions at launch.** Across the 25 films, rank correlation between score and
48-hour impressions is **+0.52**. A shuffle test puts the chance of that by luck at about 1 in 100. Dropping any one
film leaves it between +0.47 and +0.59.

| Score | Films | Median 48 h impressions | Most |
|---|---|---|---|
| 2/6 | 5 | 6 | 9 |
| 3/6 | 2 | 14.5 | 16 |
| 4/6 | 13 | 16 | 384 (Venus) |
| 5/6 | 4 | 19.5 | 466 (Saturn's Rings) |
| 6/6 | 1 | 37 | 37 (Europa) |

The median rises at every step. All six films that reached 50+ impressions scored 4 or 5: Saturn's Rings, Venus,
What's Inside an Atom, Periodic Table, The Last Star and Mars Robot. No film at 2/6 or 3/6 got past 16.

**2. The score does not predict lifetime views.** Correlation with lifetime views is about 0 (−0.07). Two cautions:
per-day analytics only start on 6 Oct 2026, and older films have had more time. So the score tells us whether YouTube
gives a film a launch test. It doesn't tell us whether the film lasts; packaging and watch time decide that.

**3. Which parts do the work.** Competition is the strongest single part (+0.42 on its own). All six hits had
competition ≤50, and none of the 7 films above 50 got past 16 impressions. Search on its own shows nothing (−0.06).
Two of the six hits were searched too little for vidIQ to count, and the biggest search topics (Fermi Paradox 224k,
Earth Stopped Spinning 529k) flopped because they are crowded. But search helps alongside competition: dropping it
lowers the correlation from +0.52 to +0.42. Busy is weakly positive (+0.31, could be chance). Three of the six hits
launched with a 100k+ channel in the lane. Even so, dropping the 100k+ rule lowers the correlation slightly
(+0.52 to +0.49).

## What to change

- **Keep the weights.** No reweighting tried beat the current score: search + competition + busy with the 100k+ rule.
  With 25 films, changing weights now would chase noise.
- **Change the bar for finished films on Orbit and HOS:** 4/6 or better after renaming keeps its slot, and 2–3/6 is held.
  Ben agreed this on 2 Dec. It keeps all six past hits and drops seven films that all flopped. New topics on every
  channel still need 6/6.
- **Measure lasting views too.** Add each film's 28-day views next to its 48-hour impressions on the Score tab, so the
  next re-tune (about 10 more launches) can test lasting views, not only the launch test.
- **Watch next:** HOS Newton (6/6) airs 3 Dec. It is the second 6/6 long on these two channels.

FOH is judged separately: there the 6/6 and 5/6 pilots got 1,561 and 1,044 impressions, and the two 4/6 films about 10
each. That read is mixed up with YouTube's new-channel Suggested trial, so the 3 Dec St Nazaire read matters.

Method: `scripts/scorecard.py` build plus the dashboard, Spearman rank correlation, 5,000-shuffle test. Analysis
scripts were throwaway and are not kept.
