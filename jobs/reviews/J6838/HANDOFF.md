# J6838: corrected research-tool handoff, 23 December 2026

Producer: Codex. Continues PR #2229 from `8b29bcf6c41c3ea087475d3a68eff787301f1711`; implements the elected-Chief FIX at comment #7985470002. Independent acceptance remains required. No merge, canonical score writes, new API calls, playback or spend.

## Configuration review and scope

`TOPICS.json` retains the six WW2:024–029 title-screened configurations and all their exclusions from J6749. It also explicitly configures the current deadline subjects after inspecting their canonical scorecard titles, phrases and lane history:

- OWB:029: search `betelgeuse supernova`; named-star matches Betelgeuse / Alpha Orionis. No generic OR of `supernova` with other words; other stars are outside this topic.
- HOS:013: search `darwin and wallace`; match Darwin, Alfred Russel Wallace or natural selection. Bare Wallace is deliberately omitted because it matches unrelated people. This covers the film's evolution-discovery lane, not every biology upload.

These two configurations are reviewed for collection at title level by the correction's producer, not a review of unseen videos or approval of operational results. The independent reviewer must accept this scope with the code. New results still need match inspection/strike-outs. Other rows remain explicitly unconfigured; never infer patterns from title words.

`WEEKLY_PLAN.json` and `DUE_PLAN.json` were generated offline against the current main scorecard, explicitly supplied with `--scores`; using the old PR's default snapshot misses newer rows and dates. Weekly preview: OWB:029 due lane first, HOS:013 weekly; 17 other rows require configuration. Six WW2 configurations are available but their existing wave dates are not yet a week old. Due preview: OWB:029 at seven days before 30 December. These are selection previews, not research results.

## Concrete queue handoff

- **J6749** owns implementation rollout, comparison and final acceptance. It remains held on **J6838** plus independent Chief acceptance. This correction does not close it. Once accepted, merge through the usual reviewed route, refresh current scores/dates and use these entry points for its research-tool work.
- **J4776** remains the separate weekly research job. Its worker uses the weekly plan/API component alongside demand, competition, Anglosphere/adult value, seasonality, small-channel outliers, title/thumbnail candidates and the monthly own-search-terms check. Neither this planner nor an API run completes that job. Keep its existing subscription-credit budgets and other guards; this correction authorises no new calls.
- **J6770** is the HOS:013 seven-day pre-air lane check on 24 December; **J6771** is its 48-hour check on 29 December for 31 December air. Their worker can use the HOS configuration once the implementation/config review is accepted. Verify actual dates and the existing listing through their authorised workflow before a schedule decision. API relevance is advisory and cannot replace their browser gap gate.
- **OWB:029 due now** is identified by the due preview; J6749's acceptance/rollout owner must hand this to the existing pre-air Chief sweep rather than silently declaring a lane green or making a schedule change. Re-read the live queue and date before action; the scorecard's earlier red lane is preserved by this correction.

Review and execution commands after independent acceptance (replace placeholders with the current scorecard and a new evidence directory):

```
python3 scripts/topic_research.py --mode due --scores <current-scores> --config jobs/reviews/J6838/TOPICS.json
python3 scripts/topic_research.py --mode weekly --scores <current-scores> --config jobs/reviews/J6838/TOPICS.json
python3 scripts/topic_research.py --mode due --scores <current-scores> --config jobs/reviews/J6838/TOPICS.json --run --out <new-evidence-directory>
```

Use the same command with `--mode weekly` for the API part of J4776. Due work precedes weekly work; the existing shared ledger/preflight stops at quota and preserves the remaining list. Each saved result includes topic identity, configuration, original observation time, raw rows and page provenance. Inspect every counted match, preserve exclusions, and request the required review before operational writes. Independent complete rivals may be accepted while the wave remains bounded. Never label configured API search exhaustion exhaustive YouTube coverage.

Legacy migration is explicit and offline (`topic_wave.py --migrate-legacy <review-reference> --rescore <source> --topic <id> --config ... --out <new-path>`). It records source hash and review, preserves original bytes and observation time, and cannot write in the same invocation. Source search phrases and gap query must agree with the reviewed topic configuration. Saved pending continuation overrides any old heuristic complete flag. Historical combined-only coverage remains conservative.

## Validation

- `python3 scripts/test_topic_wave.py`: 39 offline tests pass, including bounded low-view pages with an unseen qualifying candidate, independent wave/rival/gap guards, missing metadata, topic mismatch before mutation, shared row/external configuration, exclusion preservation, immutable legacy migration, quota cap/concurrency and pagination.
- `python3 scripts/test_email_ratchet.py`: 8 pass.
- `python3 scripts/test_no_private_network.py`: 5 pass.
- Python compilation and `git diff --check` pass.

No historical raw evidence, canonical scores, browser gap thresholds, schedules or media were changed. No new quota was reserved; no quota wait is needed for these offline corrections. Any later live validation must read the real shared ledger and use a typed quota hold at the next Pacific reset if it cannot fit.
