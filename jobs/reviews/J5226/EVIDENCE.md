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

## Import status: NOT YET IMPORTED
`field-order-studio-import.ts` refused: "Studio reporting period does not match API detail; nothing written". `channels/ww2/05_Analytics/detail.json` is `through: 2026-12-12` with no 48h window for 9YeKm3e2xto yet. The 15 Dec daily snapshot (about 06:45Z) should add it. Then run, in a worktree of this branch:
`cd 07_Content-Ops && npx tsx scripts/field-order-studio-import.ts ../jobs/reviews/J5226/studio_read_9YeKm3e2xto_48h_2026-12-14.json`
If the snapshot's 48h dates are 12-13 Dec, the import should go through unchanged.
