# J6771: HOS 013 Darwin and Wallace: 2-day pre-air lane check (YouTube Data API, 29 Dec 2026)

- **Film:** `HOS:013`, *Evolution: The Letter That Forced Darwin to Publish* (`bJkyjRru668`). Nothing on YouTube was changed: no upload, no spend, no Short scheduling.
- **Lane: GREEN (0.1 a day, no 100k+ channel), and this time the read is complete.** All four rivals searches (`order=date`, last 7 days, medium and long, for both phrases) returned results with no continuation. The `darwin and wallace` long search, which came back empty twice on 24 Dec (J6975), returned 1 video this time (`Gqbp5tYnezc`, Vietnamese). The tool marks rivals coverage `complete: true`. Wave coverage is still bounded (the two medium 90-day viewCount searches have more pages). The wave is not what the lane rule uses.
- **Count:** 1 English long (4 min+) from a 1,000+ subscriber channel in the 7 days to 2026-12-29T09:02:35Z: `F9ecpHFnJZA`, ZornScience (1,180 subs), 28 Dec, 11 min, *Development of Evolutionary Theory / Darwin, Wallace, Lamarck & Mendel*, a classroom survey. That is 0.1 a day, well under 6 a day. **No 100,000+ channel posted in the window**, in any language. The largest channels in the window are Saúde em Quadro (29.2k, Portuguese, generic evolution) and Celal Şengör (13.9k, Turkish).
- **Same-angle note (advisory):** `z9FSoSSmaKM`, Britain Uncovered (104 subs), 25 Dec, uses nearly our title: *Charles Darwin: The Letter That Forced Him to Publish Evolution*. It does not count (under 1k subs). The small story-channel crowd on the 1858 letter angle seen on 24 Dec continues (`T5uov29xzcc`, `srbUUByxsDw`, `NaMfSP5dwIQ`). None counts.
- **Schedule (API readback 2026-12-29T09:03:10Z, `API_READBACK_2026-12-29.json`):** Private, `publishAt` 2026-12-31T18:00:00Z, upload processed, processing succeeded, madeForKids false, captions `en` ASR + `en-GB` standard both serving, in playlist `PLEbpfUzWzcXU`. This matches the J6769 readback the Chief accepted on 23 Dec. The end screen, the two cards and Premiere-off were not re-read in Studio today (the API cannot read them). The accepted J6769 evidence (HOS #1249, merged) stands for them.
- **Read-only, GBP 0.** `scripts/topic_wave.py` on main, no `--write`. No youtube.com page was opened. Quota went from 1,719 to 2,625 of 3,000 (906).

## Method

- Run: `topic_wave.py --topic HOS:013 --phrase "darwin and wallace" --phrase "darwin and wallace evolution" --pattern '\b(darwin|wallace|natural selection|origin of species)\b' --pages 1 --out …`. This is the same exploratory read as J6975, so the results can be compared directly. There is no reviewed topicResearch config, so nothing was written.
- **Pattern vs the film's phrase:** the pattern matches the film's phrase ("darwin and wallace") and its title words ("Darwin"). All 21 videos in the rivals window were read by hand below, including the 3 the pattern did not match (2 are off-topic and 1 is a Portuguese generic evolution summary). The wave's unmatched list was also checked: no 100k+ channel posted in the last 7 days among the 108 wave rows.
- Raw evidence (no descriptions stored, no email addresses): `raw_topic_wave_2026-12-29.json` (sha256 `91e82e3d9ebd22fe208ed3b70313211bc23248ffe65fa24a793841df2d929481`). The tool's own output is in `topic_wave_output_2026-12-29.md`.

## Query coverage (rivals, 7 days)

| Query | Duration | Results | hasMore | Complete? |
|---|---|---:|---|---|
| `darwin and wallace` | medium | 17 | no | yes |
| `darwin and wallace` | long | 1 | no | yes |
| `darwin and wallace evolution` | medium | 12 | no | yes |
| `darwin and wallace evolution` | long | 1 | no | yes |

## All 21 rivals-window videos

| Published (UTC) | Video ID | Channel | Subs | Min | API lang | Title | Counted? |
|---|---|---|---:|---:|---|---|---|
| 2026-12-28T18:20 | `F9ecpHFnJZA` | ZornScience | 1180 | 11 | en | Development of Evolutionary Theory / Darwin, Wallace, Lamarck & Mendel | **counted** (English, 1,180 subs, 11 min) |
| 2026-12-28T13:32 | `YORdsizKSyw` | CurioLógica | 946 | 14 | other | Darwin mediu uma flor e previu um bicho que nunca tinha visto | no: not English (API lang other) |
| 2026-12-27T10:45 | `vK1JVjfqxkE` | Knowledge Horizon One | 3 | 17 | en | Charles Darwin: The Medical School Dropout Who Explained Life | no: under 1k subs (3) |
| 2026-12-27T01:00 | `L7YgQYZjBBE` | Dibalik Catatan | 1 | 5 | other | POV: Suratmu dari Maluku Bikin Darwin Panik, tapi Dia yang Jadi Terken | no: not English (API lang other) |
| 2026-12-27T01:00 | `gOUvKfo23AQ` | Keluarga Radipta | 170 | 8 | en | Surat Wallace yang Mengejutkan Charles Darwin | no: Indonesian title (API says en); under 1k subs (170) |
| 2026-12-26T22:56 | `IkyKiX46rw0` | Canal Além da Imaginação | 35 | 10 | other | Evolução Humana: De Anaximandro a Darwin — 2.400 Anos de uma Ideia | no: not English (API lang other) |
| 2026-12-26T13:51 | `Gqbp5tYnezc` | Sach noi the he moi | 4 | 21 | other | Darwin và Wallace: ai thật sự tìm ra thuyết tiến hóa? | no: not English (API lang other) |
| 2026-12-26T08:09 | `4DDntZPjuMI` | GCSE Science Revision | 12 | 5 | en | Wallace and Speciation / AQA GCSE Biology Revision | no: under 1k subs (12) |
| 2026-12-26T00:04 | `IsQiv-Gj4Zs` | Free Audiobook | 3 | 5 | en | Collins – Super Scientists: For ages 7–11 Audiobook by not specified | no: no pattern match; off-topic (audiobook) |
| 2026-12-25T19:00 | `9JxiMWrx5LQ` | Mundo Biológico | 58 | 13 | other | Wallace: O homem que descobriu a evolução junto com Darwin e foi esque | no: not English (API lang other) |
| 2026-12-25T17:19 | `i7vC2p1HFPA` | Wei-Ping Chan | 4 | 4 | en | Darwin or Wallace: Who Was Right About Colour? / Butterflies by Day, M | no: under 1k subs (4) |
| 2026-12-25T17:00 | `T5uov29xzcc` | The Scientist's Diary | 5 | 18 | en | I Waited Nearly 20 Years to Publish. Then Wallace Wrote. / Charles Dar | no: under 1k subs (5) |
| 2026-12-25T15:32 | `mKQS2QPr3CU` | Biología con Dr. Jorge Alberto | 1 | 15 | other | Darwin y Wallace: la selección natural / Biología 1 secundaria | no: not English (API lang other) |
| 2026-12-25T14:00 | `z9FSoSSmaKM` | Britain Uncovered | 104 | 7 | en | Charles Darwin: The Letter That Forced Him to Publish Evolution | no: under 1k subs (104) |
| 2026-12-25T12:11 | `mP2OxwaVYeU` | I Blame Curiosity | 11 | 9 | en | Could You Predict a Moth from a Flower? | no: no pattern match; off-topic (moth/flower) |
| 2026-12-25T05:44 | `SSAh0htjOTs` | LCM INFO | 301 | 11 | en | GRADE 10 SCIENCE TERM 1 WEEK 9 DAY 3 / Darwin, Wallace, and the Idea o | no: under 1k subs (301) |
| 2026-12-24T12:00 | `iQo05-RiPsg` | Saúde em Quadro | 29200 | 15 | other | TEORIA DA EVOLUÇÃO: RESUMÃO em 15 MINUTOS / Biologia | no: not English (API lang other) |
| 2026-12-23T20:00 | `K8Zt8NpwtmE` | Celal Şengör Anlatıyor | 13900 | 19 | other | Evrimi Kim Buldu: Darwin mi, Wallace mı? Celal Şengör Anlatıyor | no: not English (API lang other) |
| 2026-12-23T17:00 | `srbUUByxsDw` | Lives That Echo World | 19 | 12 | en | Charles Darwin: 20 Years of Work, Then One Letter Changed Everything | no: under 1k subs (19) |
| 2026-12-22T13:30 | `NaMfSP5dwIQ` | Legends Unveiled | 0 | 35 | en | Charles Darwin: The Man Who Waited 20 Years to Change the World / Full | no: under 1k subs (0) |
| 2026-12-22T13:00 | `ILcAJ8i3LfY` | Biology in Plain English | 0 | 14 | en | AP Biology Natural Selection / Biology in Plain English | no: under 1k subs (0) |
