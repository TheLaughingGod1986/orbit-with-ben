# J6836: FOH 018 Stuka, Rule-12 review after the seven-day read

Claude Code (claudecode) covering, 23 Dec 2026. Worker review, read-only, £0. No Studio or API reads (this job allows no new data collection) and no live changes. This is not a Chief OK.

## Inputs

- Merged seven-day read: J5227, OWB PR #2248, merged at `c9ad12a575` (`jobs/reviews/J5227/EVIDENCE.md`, `studio_summary_15-21_2026-12-23.json`). Studio window is Custom 15–21 Dec 2026 Pacific, read 23 Dec 08:03:53Z.
- An existing Rule-12 review of the same read: J6821 (macbook-2, done). It is ww2 PR #606, branch `macbook/J6821`, head `c9b73a08c0`, check SUCCESS, OPEN and not merged. It edits `studio/RULES.md` (data notes only, in Rules 1 and 2) and `studio/LEARNINGS.md` (row #63, scored predictions and the full review).
- FOH `studio/RULES.md` (Rules 2, 8 and 12) and the open predictions in `studio/LEARNINGS.md` on ww2 `origin/main` (`b2a3a4c`).

## J6821 checked against the merged J5227 evidence

J6821 used the J6820 read (OWB PR #2246, 06:43Z). J5227 re-read the same window at 08:04Z. The numbers match exactly:

| | J5227 (merged) | J6821 / PR #606 |
|---|---:|---:|
| Total impressions / CTR / Studio views | 1,744 / 2.0% / 445 | 1,744 / 2.0% / 445 |
| Suggested | 1,175 @ 2.6%, 362 v, 56.2% | 1,175 @ 2.6%, 362 v, 56.2% |
| Browse | 422 @ 0.2%, 58 v, 24.0% | 422 @ 0.2%, 58 v, 24.0% |
| Search | 138 @ 1.5%, 7 v, 1.0% | 138 @ 1.5%, 7 v, 1.0% |
| Search term | hermann prey, 3 v (4 views not itemized) | same |
| External / Other impressions | null, with reasons | null |
| API 7d | 328 v, 61.07 h, 787 s, 53.18% | same, kept separate |

Verdict on PR #606: **complete and consistent.** Nothing in it conflicts with the merged evidence. It is the right single Rule-12 record for this read, so I don't write a second, competing LEARNINGS row. One fix is recommended before merge: row #63 cites only `J6820` / OWB PR #2246, which is still unmerged and under its own review (J6837). Add "matches merged `J5227` OWB PR #2248 `c9ad12a575`" next to it, so the row points at evidence that is on main.

## The source discrepancy (kept explicit)

Studio shows 445 views and the API shows 328 for the same 15–21 Dec Pacific window. J5227 records this gap as **unresolved**, and it stays unresolved here. One observation, which J6821 also makes: Studio's daily views for 15–20 Dec (0, 5, 0, 8, 109, 206) add up to exactly 328. The 117 views missing from the API equal Studio's 21 Dec views. That fits the API snapshot missing its last day, but it is not proven. The two totals must not be blended. Treat 445 as the Studio reading and 328 as the API reading.

## The breakout bars (BREAKOUT_TESTS_2026-12.md) and the Rule 8 bars

- **100+ views in 7 days: passed** on both sources (445 Studio, 328 API).
- **300+ impressions in 48 hours: failed** at 48 hours (J5092: 105 impressions, all Search). The 7-day reach (1,744) arrived later, through Suggested.
- **3%+ click rate: failed.** Overall CTR was 2.0%. Strangers made about 34 clicks from 1,735 impressions, about 1.96% (95% interval roughly 1.4–2.7%). Suggested reached 2.6%, Browse only 0.2%.
- **Rule 8's 2% CTR bar:** the overall figure sits exactly on it, and strangers are statistically level with it. **0:30 retention (bar 60%):** passed at 89.1%, from the API curve with n = 253. **Average viewed (bar 25%):** passed at 53.2% on the API and 54.5% on Studio.

The 24 Dec readout (J5436) judges these bars. This review only records them.

## Rule 8: no new same-day fix

The ~1,000-impression trigger fell inside this window and had already been answered. J6553 armed a 3-way thumbnail test (T065) on 22 Dec 20:48Z, after the window. Under Rule 8 that test is the packaging change: the clock restarts, the test stays intact, and only a fresh read of completed Pacific days after the change can judge it. Changing the title would cut across Ben's 16 Dec instruction to keep the breakout plan until J5436 decides title rules. **The running T065 test is preserved, and no live change is proposed.**

## Open predictions this read can test

I re-checked each row on ww2 main. PR #606 scores every row this read can test:

- **Held:** #19 and #27 (retention bars met), #33 (at least 100 impressions plus an unsuppressed curve), #52 (7-day half: reach moved beyond Search, 100+ views), and #53 (J6343 hold, and Suggested/Browse switched on).
- **Already closed:** #26 (rewritten in row #52), and the Stuka halves of #36 and #45 (J5093).
- **Not yet testable:** #35 (28-day geography, due 12 Jan 2027), #59 (a future film written to the recipe), and #60 (post-window T065).

No prediction failed for the second time, so Rule 12 forces no rewrite or deletion.

## Rule-12 outcome

**No substantive rule change today.** PR #606's data-note updates to Rules 1 and 2, plus row #63, are the justified same-day edit. I propose nothing more:

- The one finding that could change a rule is a title formula or breakout pass mark. Ben's 16 Dec plan reserves both for the J5436 readout on 24 Dec, so they wait one day.
- Stuka's seven-day numbers are J5436's input. Breakout Test 1: 100+ views passed, 300+ in 48 hours and 3% CTR failed, reach came through Suggested rather than Search, and the only Search term itemized ("hermann prey") is off-topic.

## For the Chief

1. Merge ww2 PR #606 (J6821), with the row #63 citation added to J5227 / PR #2248 if you agree.
2. Feed the Stuka paragraph above into J5436 on 24 Dec. Keep the 445 / 328 discrepancy labelled as unresolved.
3. Accept or return J6836. It is parked for you, and no other work remains in it.
