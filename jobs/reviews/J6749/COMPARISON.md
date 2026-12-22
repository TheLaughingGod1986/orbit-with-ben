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
