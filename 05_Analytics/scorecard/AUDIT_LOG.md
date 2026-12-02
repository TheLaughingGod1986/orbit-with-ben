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
