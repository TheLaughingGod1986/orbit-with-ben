# J5226: FOH 006 Mosquito (9YeKm3e2xto) 48-hour Studio read, 12-13 Dec 2026 Pacific

Claude Code covering (worker). Read-only, £0. No saves, sign-ins, packaging change or merge.

## Collection
- Existing FOH Studio tab on CDP 9222 reused (no new tab, video never played). ytcfg CHANNEL_ID = UCu94mInMFosxu3W0H6jlI6Q asserted on each read.
- Advanced mode, `time_period=1797062400000,1797235200000` (12 Dec 08:00Z to 14 Dec 08:00Z = Pacific midnights); Studio shows "12 – 13 Dec 2026 Custom".
- Read 14 Dec 2026 17:15Z (traffic source) and 17:19Z (search terms). Text dumps in this folder, cut to the analytics table.

## Traffic source (12-13 Dec Pacific)
| Source | Impr | CTR | Views |
|---|---:|---:|---:|
| **Total** | **50** | **2.0%** | **10** |
| YouTube search | 44 | 2.3% | 5 |
| Browse features | 2 | 0% | — |
| Channel pages | 2 | 0% | — |
| Suggested videos | 2 | 0% | 1 |
| Direct or unknown | — | — | 4 |

No External or Other rows: stored null with missing reasons. Channel pages has no `reachBySource` key, so it is only noted.

## YouTube search terms (12-13 Dec Pacific)
5 search views; Studio itemizes 3 (1 view each): "carpenters reaction", "cl 415", "the carpenters reaction". 2 views not itemized. None of the three is a Mosquito query.

## Import status: IMPORTED (15 Dec 2026)
- 15 Dec 06:43Z snapshot: `detail.json` now has the 48h window 2026-12-12..13 for 9YeKm3e2xto.
- The 14 Dec read (readAt 17:19Z) was then refused as "Stale Studio read": an automated 15 Dec 06:47Z read had stored this window all-null ("Configured Studio browser failed CHANNEL_ID verification"), and the importer keeps the newer readAt.
- So the window was re-read, not edited: same tab, same `time_period`, CHANNEL_ID asserted, 15 Dec 07:36:33Z (traffic source) and 07:37:30Z (search terms). Dumps: `studio_traffic_source_12-13_reread.txt`, `studio_search_terms_12-13_reread.txt`.
- Re-read figures match 14 Dec for every imported field (50 impr / 2.0%; search 44 / 2.3%; suggested, browse, channel pages 2 / 0%; same 3 search terms). Only change: Suggested now shows no views (14 Dec: 1); Direct or unknown 5 (14 Dec: 4). Views are not imported.
- Imported `studio_read_9YeKm3e2xto_48h_2026-12-15.json` with `cd 07_Content-Ops && npx tsx scripts/field-order-studio-import.ts ../jobs/reviews/J5226/studio_read_9YeKm3e2xto_48h_2026-12-15.json`; `studio_read.json`, `board.json`, `READS.md` rebuilt. The 14 Dec file stays as evidence.
