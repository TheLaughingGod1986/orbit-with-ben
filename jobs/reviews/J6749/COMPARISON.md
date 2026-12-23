# J6749: topic_wave.py vs the Chief's 22 Dec browser read

`scripts/topic_wave.py` was run once on each of WW2:024–029 on 22 Dec 2026 (~21:33Z), using only the official Data API (search.list, videos.list, channels.list). No youtube.com page was read and nothing was played. It used 2,941 of its 3,000-unit day (YouTube quota day, Pacific). **Nothing was written to `scores.json`** (no `--write`). The runs are in `api_runs/` (JSON + Markdown, with every counted video).

024 ran with the first version, where rivals came from one any-duration search. That search filled its 50-result page, mostly with Shorts. 025–029 used the final version: rivals come from separate medium (4–20 min) and long (20+ min) searches.

| Film | Pattern | Wave hits (views), small: browser → API | Rivals/day: browser → API | Gap weak: browser → API |
|---|---|---|---|---|
| 024 P-39 | `p-?39\|airacobra` | 3 (1.0M), 3 → 3 (0.62M), 2 | 0 → 0 (*any-duration search, page full*) | 7 → 8 |
| 025 Typhoon | `typhoon` | 4 (0.8M), 3 → 3 (0.53M), 3 | 0.1 → 0.1 | 6 → 9 |
| 026 Zero | `zero\|a6m\|zeke` | 6 (1.5M), 4 → **20 (2.78M), 14: pattern too loose** | 1.1 → 1.9 (4 of 13 off-topic) | 7 → 7 |
| 027 Catalina | `catalina\|pby` | 7 (0.9M), 4 → 12 (1.08M), 6 | 0.6 → 0.7, **100k+ yes: both 100k+ "rivals" are off-topic** (an RC model, a vintage air-tanker film) | 5 → 9 |
| 028 Ball turret | `ball turret` | 6 (8.6M), 5 → 3 (2.02M), 3 | 1.3 → 0.3 | 6 → 9 |
| 029 Escort carrier | `escort carrier\|jeep carrier\|baby flattop\|casablanca.class` | 4 (0.4M), 4 → 2 (0.13M), 2 | 0.3 → 0 | 7 → 8 |

## Why they differ
1. **The title pattern is the topic.** The browser read was checked by eye. The tool counts any title that matches the pattern. "zero" matched Japanese lessons, cars and anime (026). "pby/catalina" matched RC-model and air-tanker videos (027). Those two need a tighter pattern or `--exclude` strike-outs before any `--write`. This is why the tool lists every video it counted.
2. **The API's search is not browser search.** It returns different and usually fewer results, at most 50 per query and duration band. Ball turret (028) found 3 hits against the browser's 6. The 8.6M browser total probably includes B-17 videos whose titles don't say "ball turret". A wider phrase list (`--phrase` can be repeated) would close part of that.
3. **API relevance top 10 is not page one.** Gap came out 1–4 higher on 5 of 6 films (more small or new channels in the API's top 10). The gap gate (`gapWeakMin` 3) is therefore easier to pass on API reads. **Chief call:** keep browser-era gaps, recalibrate, or accept.
4. **Views are today's totals.** Ages are exact (the browser showed rounded "1 month ago"). Subscriber counts are today's.
5. **Language:** every counted video had an audio/default language set, so no counted video relied on the unknown-language rule.

## Limits and what's next
- Today's saved runs came before `raw` rows were kept, so they can't be rescored offline. From now on `--out` saves every row it read. `--rescore FILE --pattern ... --exclude ...` then re-applies a tighter topic without spending quota.
- One topic costs about 510 units (5 searches + metadata), so a 3,000-unit day covers 5 topics. Weekly research (J4776) and the 7-day / 2-day lane checks must be planned within that. They are **not wired in yet**; that is a follow-up once the Chief accepts the tool and the gap reading.
- Fixture tests: `python3 scripts/test_topic_wave.py` (8 tests, no network).

## Correction status, 22 December 2026

The table above is historical output from the original implementation, before the Chief's FIX review. It is not operational evidence: the original code counted undeclared language as English and 024 had incomplete rival coverage. The corrected tool excludes unknown language, records uncertainty, refuses incomplete writes, and preserves the browser gate as separate from advisory API gap. Earlier files lack full raw rows and must not be treated as corrected by offline rescoring. Fresh bounded reads with the final duration logic and TOPICS.json exclusions remain due after 23 Dec 08:00 UTC. Exact set reconciliation against the browser aggregates is impossible because the browser report contains no video IDs. No claim is made that all differences are explained.

## Fresh corrected reads, 23 December 2026

Three new official-API reads are saved in `api_runs_2026-12-23/`, with all raw rows. They used **1,521/3,000** shared internal quota units after the Pacific reset. No scorecard or live state was written.

| Film | Browser 22 Dec: hits / views / small | Corrected API 23 Dec: hits / views / small | Rivals/day browser → API observed | Gap browser → API |
|---|---|---|---|---|
| 024 P-39 | 3 / 1.0M / 3 | 3 / 623,604 / 2 | 0 → 0 | 7 → 8 |
| 026 Zero | 6 / 1.5M / 4 | 6 / 1,098,323 / 5 | 1.1 → 0.1 | 7 → 7 |
| 027 Catalina | 7 / 0.9M / 4 | 10 / 999,272 / 6 | 0.6 → 0.3 | 5 → 8 |

Catalina's fresh initial read had 11 hits / 1,043,418 views. Title/channel inspection identified `dPm2RVZJYCE` as a War Thunder official-channel game video, not a documentary competitor. Its removal is saved separately as `WW2-027-reviewed.json`; the original is preserved. The other counted titles were inspected as title-level matches only, with no playback. Zero's twin-boom-fighter comparison is left visible as an ambiguous topic-boundary case, not silently removed.

**Coverage blocks rollout.** All three reads have further wave pages. Zero also has further rival pages in both duration bands, so its observed 0.1/day is a lower bound and cannot establish a green lane. P-39 and Catalina returned no rival-page warning, but the current combined completeness guard conservatively refuses their writes too. These are API observations, not exhaustive totals. The initial P-39 any-duration rival problem is replaced by the medium/long query pair; that does not fix bounded wave coverage.

The refined Zero pattern and exclusions explain much of the earlier inflated 20-hit result; Catalina removes the earlier RC/air-tanker rivals and the new gaming hit. Browser aggregates have no IDs, so exact reconciliation remains impossible. Different relevance rankings, dates and current counts remain possible causes, not proven explanations. API gap remains advisory and browser `score.gap` remains untouched.

**Next implementation requirement:** bounded continuation-page retrieval with quota reservation and saved page provenance, plus separate wave/rival/gap coverage, so an incomplete wave cannot masquerade as a complete wave and does not unnecessarily prevent a genuinely complete lane check. Add offline tests for page exhaustion, page-cap/budget stops and independent write guards before more live reads. Then use reviewed configurations through the weekly/due planner and request independent review. Do not merge PR #2229 or write operational scores yet.

This run also fixes exact age boundaries (rounding 90.01 or 7.01 days must not include an out-of-window video) and refuses overwriting either JSON or Markdown evidence before any API call. **22 offline tests pass.**

### Bounded pagination follow-up

Added `--pages 1..5` to the tool and weekly/due planner. It reserves requests through the same ledger, preflights the larger worst-case plan, preserves page-by-page video IDs and continuation flags (never credentials or tokens), and keeps relevance to ten results. A page-limit stop remains incomplete; exhausting the last page no longer fails just because an earlier page held 50 results.

A two-page Zero read (`WW2-026-pages2.json`) used another 913 units, bringing today to **2,434/3,000**. It found **two** confirmed rivals (0.3/day), up from one on the first page, and exhausted both rival query streams. This directly demonstrates why the initial 0.1/day must not have been written. Wave remains bounded in both bands, so the combined write guard still rejects the result. Wave hits stayed 6 / 1,098,323 / 5 small. No further live reads this run. The comparison table's Zero rival figure is the initial one-page observation, superseded by this saved two-page evidence.

Pagination now exists and has offline exhaustion, page-limit and budget-preflight tests. Remaining work is separate component coverage/write guards, complete or explicitly lower-bound wave handling, operational workflow rollout and independent review. The new saved weekly and due plans are previews, not completion of J4776 or approval of any lane. The due plan identifies OWB:029 without reviewed configuration; it was not silently given a guessed pattern. **25 offline tests pass.**

## J6838 correction: no view-floor proof

The later implementation's claim that a minimum fetched count under 10,000 proves completeness is withdrawn. No such guarantee follows from search ordering: a continuation may still contain a qualifying result after a low result. Every saved wave above with a pending continuation remains a bounded observation, including the two-page Zero wave. Counts stay visible for comparison; none replaces a canonical complete wave. The two-page Zero rival stream exhausted and may be reviewed independently, subject to explicit identity/config migration and Chief acceptance. Existing raw evidence is unchanged.

Direct and workflow commands share explicit reviewed topic configurations; saved evidence is topic-bound and cross-topic writes fail before file mutation. Browser gap gates remain unchanged; API gaps remain advisory. Workflow handoff and regression evidence: `jobs/reviews/J6838/HANDOFF.md`. Planner output is preparation, never completion of J4776.
