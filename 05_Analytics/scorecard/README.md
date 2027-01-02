# Score: search, competition and busy

Ben, 30 Nov 2026: *"find a topic with high search, low competition and not too busy"* and *"keep score of how the
current video is going against the score so we have an idea of how well the video should perform and can improve
over time."*

- **`scores.json`** is the ledger: one item per film or idea, with its searched name and raw numbers. The Chief adds
  rows at topic lock and lane checks, and the weekly search research adds candidates (as ideas with no `air`).
- **`scripts/scorecard.py`** grades each item: 2 points each for search (≥10k a month; 5k–10k scores 1),
  competition (≤50; 51–55 scores 1) and busy (≤3 English long videos a day; up to 6 scores 1; a 100k+ subscriber
  channel's long film in the last 7 days scores 0). **Needs 6/6**; 5 only with an angle few others used (Field Order History: 5 when the one missing point is a near score, rule 6, Ben 21 Dec); 4 or
  less is not made. **Audience:** a topic fails whatever its points unless the US, UK, Canada, Australia, Ireland or
  New Zealand is in vidIQ's top three markets, or the US alone searches it 3,000+ times a month (`usMonthly`, vidIQ
  country volume; Ben, 7 Dec: English-speaking viewers pay best). **Can rank (Field Order History rule 2, Ben 9 Dec):**
  a score with `gap` (`phrase`, `weak`, `at`) fails unless 3+ of the title question's signed-out top 10 are old, small or
  off-target. Launched films also show `rankChecks` (where they rank for their phrase), search terms, views by route and
  Suggested + Browse by day 7. The latest lane check's busy number replaces the score's. It then adds each aired video's
  48-hour impressions from the channel's Studio read (or `outcome` in the ledger) and says whether the score
  called it. Run `python3 scripts/scorecard.py` for a terminal table.
- **28-day views (Ben, 2 Dec: "justify that higher score does mean higher views").** Each aired film also gets its
  total views from the tracker's daily snapshot taken in the 24 hours after it had been out 28 days (`views28d`,
  with the snapshot's day in `views28dAt`). Blank when the film is younger or no snapshot covers that moment (they
  start on 6 Oct 2026), never 0 for a missing read. `calibration.correlation` gives the score's rank correlation
  with 48-hour impressions and with 28-day views, each with its film count; under 5 films it stays blank.
- **Free daily credits (25 Dec 2026):** the vidIQ connector hands out 50 credits once a UTC day (`vidiq_daily_credits_claim`, costs nothing, does not roll the plan). A sweep that needs vidIQ claims them first, so topic scores and rival checks never wait for the monthly renewal. 50 credits is ten searches.
- **Search-intent check (Chief, 3 Dec, after J4621):** before counting a phrase's searches, look at its top YouTube results. If most are about a different subject (e.g. 'siege of malta' is mostly the 1565 siege), those searches are not demand for our film: use the narrower name's numbers instead.
- **Busy covers every length (Chief, 4 Dec):** a vidIQ search filtered to medium (4-20 min) misses the 20-60 minute documentaries that big channels post (4 Dec: Drachinifel's 42-minute Iowa-class film on 2 Dec would have been missed). Each busy check runs the search twice, medium and long (>20 min), and counts both; the 100k+ rule applies to either.
- **A big channel's long counts only in the 7 days before launch (Chief, 6 Dec):** when a lane check finds a 100k+ channel's on-topic long, record `bigChannelUntil` = that long's date + 7 days. A film launching after that date is not marked crowded by it (Mustang, moved to 12 Dec, showed 'fail' for a 2 Dec film; PR #1777).
- **Recent hits (`wave`, 22 Dec 2026):** how many videos with 30,000+ views came out on the same subject in the last 90 days, their views together, and how many came from channels under 25,000 subscribers. Every new Field Order History topic gets one. It is shown and adds no points: Stuka (14 videos, 11M views), Higgins and Mosquito each had a wave, but so did B-29, which got 21 views. It earns points only if films it was not built from agree. Count only videos really about the subject. Evidence: `ww2-channel` `05_Analytics/search_research/2026-12-22.md`. It is read with the official YouTube Data API, never from YouTube's own search pages. **Fresh test from 23 Dec 2026** (`AUDIT_LOG.md`): the formula, the count and the outcome are fixed in advance, and only films released from 26 December count.
- **Films being made (`making`: 1, 2, 3 …):** a film with no date that is in production, in the order we expect to finish it. The Scores tab lists them under Being made.
- **One promise, every film (Ben, 1 Jan 2027: *"If you think this will have a positive effect, yeah, please go for it"*).** `promises` in `scores.json` holds a channel's one promise and the date it starts. Field Order History: *inside one famous machine, told by the people who used it*, for films from 1 February 2027. Every topic gets `promise` (`ok`, `why`, `at`). Off the promise fails, whatever the topic scored; not marked yet cannot pass. To fit, a film needs one named machine or ship **and** a named person who served in it, flew it or boarded it, with a real record we can quote. The hour film of 7 February keeps its plan. Evidence: 42 of 61 small war channels with one promise usually pass 2,000 views, against 11 of 39 without (`ww2-channel` `05_Analytics/CHANNELS_PAST_2000_2027-01-01.md`). It adds no points.
- **The board's Score tab** shows it, through `board_publish.add_scorecard`.

**Impression estimate (Ben, 30 Nov: "worth estimating the impressions we will get"):** once 3 launches with the
same verdict have a 48-hour read (same channel first, else all channels), each upcoming film shows "about N
impressions in 48 h" with the range; until then it shows the verdict's range. Each aired launch is checked against
the others' estimate, and the median error appears in the calibration (`estimateErrorPct`).

**Re-tune it continually (Ben, 2 Dec: "keep adjusting it dynamically ... every 2 or 3 days we run a full audit, we
benchmark against what the score is currently doing and we try to tweak").** A score audit runs Mon, Wed and Fri: it
benchmarks the score against every aired long, tests one or two new inputs, and changes at most one thing when the
data clearly backs it. Each audit is logged in `AUDIT_LOG.md`; the first baseline is `WEIGHTS_2026-12.md`. The tab's "Is the score working?"
panel shows how often the score was right.

Rules: `ww2-channel` `00_Brand/PLAYBOOK.md` §7 step 5; HOS and Orbit `studio/RULES.md`.

## Two scores for every film, on every channel (Ben, 22 Dec 2026)

Ben: *"once a film is built, we can then qualify the film is correct and improve the film before the film goes live"*, and *"scoring the packaging, the title and research, and scoring the video itself ... apply it to every single channel we got."* Field Order History, History of Science and Orbit all use it.

1. **Topic, title and thumbnail, out of 10:** the topic's 6 points (above), 2 for the title (says plainly what the film is about; carries a hook) and 2 for the thumbnail (reads at phone size; tells the same story as the title).
2. **The film, out of 10:** opening, question held, someone or something to follow, planted and paid off, pictures.

**The cut-off is 8 out of 10 on both (Ben, 23 Dec 2026: *"Ok go with 8 out of 10 for both"*).**
- **First score:** 8 or more, with at least 5 of the topic's 6 points, before a word is recorded. Until the thumbnail is made, mark its idea; mark the real one when it is chosen. A 5 still needs its missing point to be a near miss, and a red lane, a 100,000+ channel's film that week or a failed audience check still stops a topic. A lost title or thumbnail point is fixed, not waived.
- **Film score:** 8 or more with no 0, before Ben's watch. Under that it goes back with its named fixes for at most two rounds; then the Chief decides whether it goes out or waits. Nobody chases a 10: no result yet shows that a 10 beats an 8.
- **Films already recorded or dated on 23 December** keep their dates whatever their first score. The marks still say what to fix, and a cut not yet finished still has to reach its film score.

- **`film_scores.json`** holds what was measured on each cut and its live title and thumbnail; **`scripts/film_score.py`** turns it into points and explains each check.
- **When: three times as the film is built, not once at the end (Ben, 23 Dec 2026: *"it's done iteratively as we build the video"*).** Always by someone other than its builder.
  1. **The script, before a word is recorded.** Opening, question held, someone to follow, and planted and paid off are marked from the script, timed at the narrator's pace, with the second opinion below. It needs 6 of those 8 points and no 0, or it is rewritten and marked again. The recording job waits on this mark (`--after`), from now on: a rewrite costs nothing. This is the mark that matters most: after recording, only cuts, order and pictures can change.
  2. **The title and thumbnail,** when they are chosen, against the script's first 30 seconds.
  3. **The finished cut,** all five checks, before Ben's watch. Below the mark, it goes back with the fixes on its row: a better-matched thumbnail, whole-sentence cuts, a reordered passage or new pictures, never new narration without the voice rules. The new cut is marked again. A row is never changed after launch.
- **The opening is a must-pass, on every channel (Ben, 27 Dec 2026: *"should not all films pass this"*).** The thing the title names is on screen, readable at phone size, by 0:03, and its name is spoken or written on screen by 0:10 (`measured.subjectSeen` and `subjectNamed`, read from the frames, not the shot list). It carries no points, so scores stay comparable: a 10 out of 10 that misses it still goes back. Films marked from 28 December need it to be ready; older marks show "Not checked yet" until read. Why: 109 of Liberty Ships' 448 home-page views stayed, most had not clicked a thumbnail, and The Rubber Tanks film scored 10 with no rubber tank on screen for 19 seconds. **Not proven:** none of our four best films says its subject's name aloud in the first ten seconds, so the naming half is a cheap bet. After six films with it, compare the share of home-page viewers who stay with the films before; if there is no difference, it becomes advice.
- **Loud enough is a must-pass too, on every channel (Chief, 31 Dec 2026).** The finished cut measures between -16 and -13 LUFS with true peaks no higher than -1 dBTP: `python3 scripts/sfx_kit.py mix <cut.mp4>`, entered as `measured.loudness`. It carries no points. Films marked from 1 January 2027 need it to be ready. Why: YouTube turns loud videos down and leaves quiet ones quiet. The Edison and Tesla, Trinity and Accidental Inventions films had passed every check at -19.1, -19.3 and -20.2, about 5 dB under Field Order History's (-14.3 to -15.6), because `sfx_kit.py level` only compares the voice, music and effects with each other. The fix is the volume alone: one gain and a gentle limiter on the finished mix, the picture copied, not re-encoded.
- **Names in the captions match the script, on every channel (Chief, 2 Jan 2027).** Before a cut is marked, `python3 scripts/caption_check.py <locked narration .txt> <captions.srt>` must PASS. It fails on a name spelled another way or a number with another value, and lists every other changed word to look at. Fix the caption, and the words burned into the picture with it, before the film goes to Ben. *(Evidence: a finished film that scored 10 out of 10 spelled its pilot "Burt Ernest" 30 times on screen; he is Bert Earnest. Two scheduled films had the same kind of slip in their caption files.)*
- **Small fixes don't start the checks again (Chief, 31 Dec 2026).** When a checker gives the exact words and the writer only puts them in, the Chief or that same checker compares the two versions, sees that those lines and nothing else changed, and the check is passed. A full new check is only for a rewritten passage or a new fact. Typing in someone else's words does not make a model the writer, so it may still mark the script. Why: the P-40 script waited five hours for three corrected lines, because the writer, the corrector and the one who typed them in had ruled out every worker on the Mini.
- **Independence is by part (Chief, 1 Jan 2027).** A checker may not check what it made itself. It may check what others changed afterwards. Why: the Fw 190's last picture check stood still overnight because every worker had touched some part of the film.
- **When the title is answered, and who is followed, come from a reader who has only the words (Chief, 1 Jan 2027).** Before the finished cut is marked, someone who did not build the film, given only the captions and the title, writes down when the question is asked, when it is answered and which person, if any, is followed. Those go on the row; if ours are kinder, theirs count. No cut-off or point changes. Why: on the Stuka film our row says the answer comes at 16:05 and such a reader put it at 6:53; on the Mosquito, 13:09 and 2:49. Films already marked keep their rows.
- **Second opinion** (`second`): an independent marker reads only the script, with no views and none of our marks, and says out of 10 how much a viewer would want to keep watching. It never changes the score. Where it is 2 or more below ours, trust the lower one and look for the fix it names.
- **What viewers did** (`viewers`, Ben, 27 Dec 2026: *"what can we bring into the score system based on what we know"*). Each mark is a guess about one thing viewers do, so each is read against that thing and not against views, which mostly depend on how often YouTube shows a film:

  | We mark | Viewers answer with |
  |---|---|
  | Title and thumbnail | Share who click when shown it (`clicked`, `shown`) |
  | First look | Share of home-page views that stay (`homeStayed`, engaged views over views, `homeViews`) |
  | Opening | Share still watching at 1:00 (`at1`, `watchers`) |
  | Question held, someone to follow, pictures | Share still watching at 10:00 (`at10`) |

  The score audit fills it from the 48-hour and 7-day Studio reads, dated in `at`. It is the one thing added to a row after launch, and it changes no mark. Under 1,000 showings or 100 viewers it reads "small sample". A check that does not follow its own number across eight films is reworded or dropped.
  **What is normal, read 28 Dec 2026 (`J6850`):** a quarter of home-page views staying is ordinary for us, not a fault: Liberty Ships 118 of 481 (24.5%), Stuka 13 of 71, Higgins Boat 2 of 12, Mosquito 2 of 8 (the last three are very small). Beside other videos, 86 to 93 in 100 stay on all four. So a film is compared with others from the same place: home page with home page, suggested with suggested. Liberty Ships' 53% at one minute against Stuka's 76% mostly reflects that two in three of its watchers came from the home page.
- **Read every morning for every live film** (`watching` in `scripts/scorecard.py`, Ben, 28 Dec 2026): the share still there at 1 and 10 minutes, and the weakest stretch between the first minute and the outro, where the most videos of the same length hold people better. It comes from the daily snapshot, so no Studio read is needed. On the card it replaces the hand-read `at1` and `at10`. Under 100 views it says "small sample" and names no weak stretch.
- **Tested and dropped, 28 Dec 2026: guessing which thumbnail gets the click** (`THUMBNAIL_LINEUP_TEST_2026-12.md`). Two markers chose between 70 pairs of other channels' hits and flops without seeing the views. The best got 37 right; chance is 35 and the pass was 44. So nobody's opinion of a thumbnail, ours included, counts as evidence that it will be clicked. The two thumbnail points say only that it can be read and fits the title. Which one works is settled by real viewers: the launch-night test and `thumb_ledger.py`.
- **Waiting to be tested before it can earn a place:** how soon hits on other channels name their subject and ask their question (`J6703`, 31 December); whether a livelier voice holds more people (WW2 026, 12 January).
- **Sleep films** (`format: calm`) are not marked: they are meant to be slow.
- **Still a theory under test.** The cut-off is set, but the five film checks are not proven. They came from three films that took off and four that did not. Of those three, Mosquito's film scores only 6, and the reach came from where YouTube placed them. Design and back-test: `ww2-channel` `05_Analytics/FILM_SCORE_DRAFT_2026-12-22.md`.
- **Keep improving it:** every film's 7-day and 28-day result goes beside its scores. A mark changes only when films that were not used to set it agree.
- Plain writing is not a check: on our own films it ranks the winners last. `ww2-channel` `scripts/script_score.py` counts it as something to aim for.
