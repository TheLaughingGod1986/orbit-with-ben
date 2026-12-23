# J6749 correction checkpoint — 22 December 2026

The original implementation and six live reads are preserved on PR #2229. Corrections live on `codex/J6749-fixes`.

- Confirmed counts require declared English. Unknown languages stay in raw evidence and wave uncertainty counts. Unknown rival language, subscriber counts or dates prevent an operational write.
- Coverage is bounded to one page per query/duration band. A full page, next-page token or missing video metadata marks coverage incomplete. Incomplete coverage never writes a lane or score. Raw rows allow offline strike-outs without quota.
- Existing malformed quota ledgers (including empty arrays/objects) fail closed. Endpoint names and costs are validated; reservations are atomic across processes. Four concurrent processes are tested against the shared cap.
- Keep browser-era `score.gap` and `gapWeakMin` unchanged under the existing Chief ruling. API relevance gaps are separately labelled `apiGap` advice. A short duration alone is not a gap flag.
- TOPICS.json supplies candidate configurations for the six fresh reads. Zero now requires aircraft context; explicit exclusions remove the known unrelated languages, cars, anime, film clips and toy unboxing. Catalina explicitly excludes RC builds, model reviews and air-tanker footage. These are title-only screening decisions, not video reviews; fresh results still need a person to inspect every match.

## Workflow entry points

`python3 scripts/topic_research.py --mode due --config jobs/reviews/J6749/TOPICS.json`

This lists the 7-day, 2-day and launch-morning checks from scorecard dates without API calls. It catches missed milestones and orders nearer launch dates first. Verify current dates against the live listing before launch decisions; this tool cannot move a date.

`python3 scripts/topic_research.py --mode weekly --config jobs/reviews/J6749/TOPICS.json --run --out <new-evidence-directory>`

This is the API component of J4776: due lane checks first, then topics without a wave read in seven days. It shares topic_wave's quota ledger, stops at the first budget deferral and records which later topics remain. It neither claims/completes J4776 nor replaces its demand, audience, outlier, season or title work. Rows without reviewed phrases/patterns are listed for configuration instead of using an unsafe word-match default. Configurations can live in each row's `topicResearch` or an external --config file.

Both workflows save evidence for review only. They never write operational scores automatically. Review a complete fresh JSON, then use `topic_wave.py --topic <id> --rescore <file> --write --scores <canonical-scores>` in a clean worktree. API gap stays advisory. --out directories must be new; existing evidence is preserved.

## Remaining before completion

Fresh P-39 medium/long read and fresh tighter Zero/Catalina reads, comparison update, any approved score writes, workflow operational rollout and independent Chief re-review remain. No new API calls this run: the existing ledger reports 2,941/3,000, and Chief required waiting until 23 December 08:00 UTC. No score, schedule or YouTube state was changed.

Validation: 20 offline tests cover counts, strike-outs, quota corruption and concurrency, bounded coverage, uncertainty, workflow deadline ordering and exhausted-budget deferral. Privacy regression suites and diff whitespace checks pass.

Quota accounting remains conservative at 100 internal budget units per search and 1 per metadata call. Google's [current quota documentation](https://developers.google.com/youtube/data/determine_quota_cost) describes a separate 100-search daily bucket; this implementation does not infer or increase the studio project's actual entitlement from that page. At most 30 searches fit the existing internal cap, shared across these workflows. Keep the cap and existing ledger reservations until the project's quota is verified separately.


## 23 December continuation

Fresh comparisons and a two-page Zero follow-up are in COMPARISON.md. Bounded continuation is now available with `--pages 1..5` on both entry points. The default remains one page and a combined completeness guard. The planner quotes the larger worst-case budget for the requested page cap; it cannot spend beyond the shared ledger. Every fetched search page records IDs and a continuation flag. Existing evidence paths are refused by both CLIs. Exact time-window boundaries no longer use rounded ages. Total live internal quota today: 2,434/3,000.

The paging read remains incomplete for waves, so rollout/score writes remain unfinished. Separate coverage per component and bounded-wave semantics need tests and review before rollout. Saved plans show what the weekly and due workflows would select; they have not run or completed the separate weekly job. No operational writes, schedule changes or film approvals.

## 23 December: per-component coverage (Claude Code, from codex checkpoint 671c941353)

Coverage is now judged separately for `wave`, `rivals` and `gap` (`result.coverage.<name>.complete` + notes); `coverageComplete` stays as the all-three flag.

- `write_scores` writes only the components whose coverage is complete and leaves every other existing field untouched: a bounded rival page never becomes a lane check (so never a green lane), a bounded wave page never replaces `wave`, an incomplete gap read never replaces `apiGap`. Browser `gap` / `score.gap` are still never written. Nothing complete = nothing written (CLI exit 4). The CLI prints what it wrote and what it skipped and why.
- Missing metadata is charged to the component whose search returned the id, not to all three.
- Uncertain rivals (unknown language, hidden subscribers or date) block only the rivals component, and the note names the ids. `--rescore --exclude ID` recomputes it, so a person who strikes the uncertain one out can then write the lane.
- Bounded-wave rule: a viewCount page that hits its limit still proves the wave complete if its lowest result is under 10,000 views (`WAVE_FLOOR_PROOF`, a third of the 30k threshold), because anything further down the order has fewer views. The margin exists because search.list's viewCount order is only roughly descending. Evidence from the saved two-page Zero read (`api_runs_2026-12-23/WW2-026-pages2.json`): page 1 has 19 local order inversions in each band, and page 2 held **no** 30k+ video (medium page 2 max 970 views, long page 2 max 3,467), so page 1 already held every qualifying video.
- Saved reads from before this change carry only the overall flag; `coverage_of()` applies it to all three, which fails closed. Their component state was worked out offline below and has **not** been rewritten into them.

Offline derivation for the saved 23 Dec reads (lowest views per duration band, raw wave rows):

| read | medium low | long low | wave under new rule | rivals |
|---|---|---|---|---|
| WW2-024 P-39 | 68 | 136 | complete | complete (no page limit) |
| WW2-026 Zero (1 page) | 344 | 3,084 | complete | bounded (both date pages full) |
| WW2-026 Zero (2 pages) | 109 | 158 | complete | complete |
| WW2-027 Catalina | 397 | 610 | complete | complete |

So under the new rule a fresh one-page read of each topic would be writable for the wave. Zero's rivals need `--pages 2`. Nothing was written to the canonical scorecard, and no API call was made in this step (ledger 2,434/3,000 today, from codex's reads).

Tests: 30 offline (5 new: view-floor proof, near-floor margin, bounded wave skipped while lane/apiGap are written, uncertain rival skips the lane only and rescore clears it, older-read fallback).

Remaining for the Chief: review the per-component write rule and the 10k proof margin; after that, `--write` runs from fresh reads and the J4776 / lane-check rollout.
