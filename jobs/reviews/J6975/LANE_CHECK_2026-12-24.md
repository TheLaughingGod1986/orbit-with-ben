# J6975: HOS 013 Darwin and Wallace: 7-day pre-air lane check (YouTube Data API, 24 Dec 2026)

- **Film:** `HOS:013`, *Evolution: The Letter That Forced Darwin to Publish* (`bJkyjRru668`, Private, publishAt 2026-12-31T18:00:00Z). Nothing on YouTube was changed. The package is kept as it is.
- **Lane: UNKNOWN (observed busy 0.0/day, no 100k+ channel).** Under the Chief's rule of 23 Dec 19:58Z, an incomplete read that is not red counts as unknown, not green. The read is not red, and more results can only make it busier.
- **Why incomplete:** the rivals search `darwin and wallace` (`order=date`, `videoDuration=long`, last 7 days) came back empty, and a retry at the same window was empty again (`retry_darwin_and_wallace_long_2026-12-24.json`). The narrower `darwin and wallace evolution` long search did return 3 videos (none counted). Both medium searches returned fewer than 50 results (18 and 11, no continuation), so the 4–20 min band is fully read. If the Chief accepts that a repeated empty reply means none, the lane is **green** (0.0/day, at or under 3/day, no 100k+).
- **Count:** 0 English longs (4 min+) from 1,000+ subscriber channels in the 7 days to 2026-12-24T09:39:46Z, so 0.0/day on every day from 17 to 24 Dec. **No 100,000+ channel counted.** The only 100k+ rival in the window is `Y7OnJdR2T1o` (ElShowDelNerd, 156,000 subs, 21 Dec, 6 min), *Darwin y Wallace: el argumento de El origen de las especies*. It is in Spanish, so it is struck out and not counted.
- **Read-only, GBP 0.** `scripts/topic_wave.py` on main, without `--write`. No youtube.com page was opened and no video was played. Quota went from 1,524 to 2,530 of 3,000 (906 for the run, 100 for the retry search; the retry found no ids, so no metadata calls).

## Method

- Run: `topic_wave.py --topic HOS:013 --phrase "darwin and wallace" --phrase "darwin and wallace evolution" --pattern '\b(darwin|wallace|natural selection|origin of species)\b' --out …`, 1 page per query. This was an exploratory read with no reviewed topicResearch config for HOS:013, so nothing can be written from it.
- **Pattern vs the film's phrase:** the pattern matches "darwin and wallace" and "darwin and wallace evolution", and on purpose it also matches titles that name only one of the two. All 21 videos in the rivals window, including the 7 the pattern missed, were read by hand below. The unmatched list from the wave window was also checked: its one big English item, Forrest Galante's Wallace Line video `Zh_nsA0-7js` (3.19M subs), was published 2026-09-26 (88 days ago), well outside the 7-day window.
- Raw evidence (no descriptions are stored): `raw_topic_wave_2026-12-24.json` (sha256 `95eaa6669a375d37e8569b22d3259eae647f4673580fff313802a4e52bc59bcc`) and `retry_darwin_and_wallace_long_2026-12-24.json` (sha256 `362edea8379deda86834f25010515d39fb0bce2be7068e8674ae55c989b24a51`). The tool's own output is in `topic_wave_output_2026-12-24.md`.

## Query coverage

| Query | Duration | Results | hasMore | Complete? |
|---|---|---:|---|---|
| `darwin and wallace` | medium | 18 | no | yes |
| `darwin and wallace` | long | 0 (twice) | no | **empty reply, uncertain** |
| `darwin and wallace evolution` | medium | 11 | no | yes |
| `darwin and wallace evolution` | long | 3 | no | yes |

## Filtered list: all 21 rivals-window videos, struck out by hand (none counted)

| Published (UTC) | Video ID | Channel | Subs | Min | API lang | Pattern | Counted? |
|---|---|---|---:|---:|---|---|---|
| 2026-12-23T20:00 | `K8Zt8NpwtmE` | Celal Şengör Anlatıyor | 13400 | 19 | other | match | no: Turkish |
| 2026-12-23T17:00 | `srbUUByxsDw` | Lives That Echo World | 17 | 11 | en | match | no: under 1k subs (17) |
| 2026-12-22T13:30 | `NaMfSP5dwIQ` | Legends Unveiled | 0 | 35 | en | match | no: under 1k subs (0) |
| 2026-12-22T13:00 | `ILcAJ8i3LfY` | Biology in Plain English | 0 | 14 | en | match | no: under 1k subs (0); AP Biology lesson |
| 2026-12-21T23:38 | `Y7OnJdR2T1o` | ElShowDelNerd | 156000 | 6 | other | match | no: Spanish (156k channel, not counted) |
| 2026-12-21T20:03 | `pAn8OI2j97w` | Vidas que cambiaron todo | 0 | 5 | other | match | no: Spanish |
| 2026-12-21T19:57 | `hZLkUooJxcI` | Atlas Unclaimed Earth | 383 | 4 | en | match | no: under 1k subs (383) |
| 2026-12-21T17:00 | `UpwintrO2h0` | Never Too Late Today | 5 | 21 | en | no match | no: under 1k subs (5) |
| 2026-12-21T15:00 | `Mzgsht3-zI8` | Mo Chronos AR | 100 | 6 | other | no match | no: Arabic |
| 2026-12-21T08:28 | `ts38qcuEEF4` | Sciendara | 7 | 9 | other | no match | no: API lang not English; under 1k subs (7) |
| 2026-12-21T04:30 | `dPfU6d7PWJ4` | MyScienceAcademyNet | 1 | 21 | en | no match | no: under 1k subs (1); GCSE lesson |
| 2026-12-20T14:07 | `CGsZ8KnovvQ` | Wild and Artificial Intelligence | 1 | 10 | en | match | no: under 1k subs (1); AI topic |
| 2026-12-20T12:48 | `TYgC4aQ7fjo` | Dunia Dalam Kliping | 2130 | 10 | other | match | no: Indonesian |
| 2026-12-20T12:00 | `zG19fKVcUhs` | Tarihten Notalar | 1920 | 12 | other | match | no: Turkish |
| 2026-12-19T17:00 | `NXYmu968Bik` | Mas Bejo si Kepo | 44 | 15 | other | no match | no: Indonesian |
| 2026-12-18T20:41 | `QAgEHsMD-BQ` | TopGradesAI | 13 | 10 | en | no match | no: under 1k subs (13); GCSE lesson |
| 2026-12-18T19:00 | `oVTrN9RgUrI` | Mundo Biológico | 47 | 15 | other | match | no: Portuguese |
| 2026-12-18T15:00 | `FDjtvX2Plxw` | Footnote Giants | 1 | 12 | en | match | no: under 1k subs (1) |
| 2026-12-18T12:00 | `syBV8j0psRc` | Forgotten Nusantara | 4 | 13 | en | match | no: under 1k subs (4) |
| 2026-12-17T22:30 | `oOwz5eSIsuY` | Bipokids | 141 | 5 | en | match | no: under 1k subs (141) |
| 2026-12-17T11:23 | `p7aCc1XIATc` | Lensa Bumi | 13 | 11 | other | no match | no: Indonesian |

The 7-day pool is full of small story channels (all under 1k subs) on the same 1858 letter angle as our title: `srbUUByxsDw`, `hZLkUooJxcI`, `FDjtvX2Plxw`, `NaMfSP5dwIQ`. Another 13.4k and 1.9k channel cover it in Turkish. None of these counts under the rule.

## Gap (advisory, API relevance, not browser page one)

10 of the top 10 for `darwin and wallace` can be beaten (old or small). The newest is from 2025-03 (AMALearning, 12.5k).
