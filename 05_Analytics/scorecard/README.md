# Score: search, competition and busy

Ben, 30 Nov 2026: *"find a topic with high search, low competition and not too busy"* and *"keep score of how the
current video is going against the score so we have an idea of how well the video should perform and can improve
over time."*

- **`scores.json`** is the ledger: one item per film or idea, with its searched name and raw numbers. The Chief adds
  rows at topic lock and lane checks, and the weekly search research adds candidates (as ideas with no `air`).
- **`scripts/scorecard.py`** grades each item: 2 points each for search (≥10k a month; 5k–10k scores 1),
  competition (≤50; 51–55 scores 1) and busy (≤3 English long videos a day; up to 6 scores 1; a 100k+ subscriber
  channel's long film in the last 7 days scores 0). **Needs 6/6**; 5 only with an angle few others used; 4 or
  less is not made. The latest lane check's busy number replaces the score's. It then adds each aired video's
  48-hour impressions from the channel's Studio read (or `outcome` in the ledger) and says whether the score
  called it. Run `python3 scripts/scorecard.py` for a terminal table.
- **The board's Score tab** shows it, through `board_publish.add_scorecard`.

**Impression estimate (Ben, 30 Nov: "worth estimating the impressions we will get"):** once 3 launches with the
same verdict have a 48-hour read (same channel first, else all channels), each upcoming film shows "about N
impressions in 48 h" with the range; until then it shows the verdict's range. Each aired launch is checked against
the others' estimate, and the median error appears in the calibration (`estimateErrorPct`).

Re-tune the numbers in `rules` once about 10 scored launches have a 48-hour read; the tab's "Is the score working?"
panel shows how often the score was right.

Rules: `ww2-channel` `00_Brand/PLAYBOOK.md` §7 step 5; HOS and Orbit `studio/RULES.md`.
