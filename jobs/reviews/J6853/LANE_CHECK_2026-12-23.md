# J6853: OWB 029 Betelgeuse — 7-day lane check (YouTube Data API, 2026-12-23)

- **Film:** `OWB:029` — *Betelgeuse Supernova: How Long Does It Have Left?* (`vP1BbqZ_dnM`), scheduled **Wed 30 December 2026, 18:00 London**.
- **Lane verdict:** **RED** — parked for the Chief; **no schedule or Studio change made**.
- **Why RED (both criteria tripped):**
  1. **Three confirmed English on-topic longs (>4 min) from 100,000+ subscriber channels in the last 7 days:** `Oo5356DWKho` (Cosmicus, 104,000 subs, 2026-12-19), `l8w2MLbYtPw` (BRIGHT SIDE Series, 393,000 subs, 2026-12-18), `JffnXZ-dggg` (Fexl, 266,000 subs, 2026-12-17).
  2. **Upload rate above 6/day:** 20 confirmed English on-topic longs (>4 min) from 1,000+ channels observed across the truncated window — 12 medium (4–20 min) in 2.20 days (5.46/day; both medium queries hit the 50-result cap) + 8 long (>20 min) in 7.00 days (1.14/day) = **6.60/day** (**6.6/day** window-normalized; raw observed 7-day lower bound `20 / 7 = 2.86/day`, strictly bounded low because 4.80 days of medium uploads from 16–20 Dec were not reached).
- **Note on `bigChannelUntil`:** The latest observed 100k+ long (`Oo5356DWKho`, Cosmicus, 19 Dec) leaves the 7-day window on **2026-12-26** (4 days before Wed 30 Dec air). However, medium uploads from 16–20 Dec were truncated by the 50-result cap, and the combined daily rate alone is **6.6/day (RED)**.
- **Hook check (`how long ... left`):** 0 of the 125 videos use our title hook (`how long does it have left` / `how long ... left`). Only 2 sub-1k videos use `When Will ... Explode`, and 1 video (Uplift Saga, 8,990 subs) uses *Will You Be Alive to See Betelgeuse Explode?*.

## Method, provenance, and quota

- **Read-only, GBP 0.** No youtube.com page opened, no public video played, `--write` never used.
- **Tooling:** Official YouTube Data API (`search.list`, `videos.list`, `channels.list`) via `scripts/topic_wave.py` `Client` and `QuotaLedger` on `main`.
- **Quota:** Before run `2,434 / 3,000` (566 remaining for quota day `2026-12-23` Pacific). Because a full `topic_wave.py` CLI run (wave + rivals + gap for 2 phrases) requires ~920 units, this job ran the 7-day rivals queries only (`order=date`, `publishedAfter=2026-12-16T10:05:37Z`, `medium` + `long` for `"betelgeuse"` and `"betelgeuse supernova"`): **406 units spent** (4 × 100 `search.list` + 3 `videos.list` + 3 `channels.list`), bringing the shared ledger to **`2,840 / 3,000`** (160 units remaining).
- **Read timestamp:** `2026-12-23T10:04:27Z` (window start `2026-12-16T10:04:27Z`).
- **Raw evidence file:** `jobs/reviews/J6853/raw_youtube_data_api_2026-12-23.json` (`sha256`: `c10fb0660bd788dcb8acec726a5520450f232795fcf592a96d891cdff01fb1ff`).
- **Title pattern used for tagging (`onTopic`):** `\b(?:betelgeuse|alpha\s+orionis)\b` (same as `jobs/reviews/J6838/TOPICS.json`). **All 125 raw videos**, including all 55 pattern non-matches, were inspected by hand.
- **Data completeness:** 125 unique videos fetched, **0 missing metadata**, **0 unknown language**, **0 hidden subscriber counts**.

## Query coverage and truncation

| Query | Duration filter | Results | hasMore | Newest (UTC) | Oldest (UTC) | Span (days) |
|---|---|---:|---|---|---|---:|
| `betelgeuse` | `medium` | 50 | yes | 2026-12-23T09:31:38Z | 2026-12-21T09:00:32Z | 2.04 |
| `betelgeuse` | `long` | 50 | yes | 2026-12-23T08:00:19Z | 2026-12-18T06:15:11Z | 5.16 |
| `betelgeuse supernova` | `medium` | 50 | yes | 2026-12-23T09:00:08Z | 2026-12-21T05:18:01Z | 2.20 |
| `betelgeuse supernova` | `long` | 48 | no | 2026-12-23T09:01:58Z | 2026-12-16T10:05:30Z | 7.00 |

## Confirmed 100,000+ subscriber channels (English, on-topic, >4 min)

| Video ID | Channel | Subscribers | Published (UTC) | Length | Title | Leaves 7d window |
|---|---|---:|---|---|---|---|
| `Oo5356DWKho` | Cosmicus | 104,000 | 2026-12-19T16:43:56Z | 25:57 | Betelgeuse is NOT a Star — It's Something More Terrifying (And It's Bleeding) | 2026-12-26 |
| `l8w2MLbYtPw` | BRIGHT SIDE Series | 393,000 | 2026-12-18T21:00:29Z | 68:12 | Betelgeuse Has Already Exploded — And NASA Announces When It Will HIT Us | 2026-12-25 |
| `JffnXZ-dggg` | Fexl | 266,000 | 2026-12-17T19:28:03Z | 27:08 | Something Really Strange Is Happening to Betelgeuse Again | 2026-12-24 |

## Struck-out 1,000+ rows flagged as `lang=en` by API metadata (including 100k+ exclusions)

| Video ID | Channel | Subscribers | Published (UTC) | Length | API lang (`audio`/`default`) | Title | Reason excluded |
|---|---|---:|---|---|---|---|---|
| `EShN6Nsyj0w` | Volkan Dağcı | 187,000 | 2026-12-23T09:31:38Z | 8:02 | `en`/`en` | Yuuri (優里) - BETELGEUSE (ベテルギウス) / THE FIRST TAKE / REACTION | Off-topic (187k): reaction to Yuuri's Japanese pop song 'BETELGEUSE' on THE FIRST TAKE, not astronomy. |
| `vQBbB3f5kTY` | SISI TERANG | 10,400,000 | 2026-12-21T01:28:30Z | 228:55 | `en-US`/`id` | Akhirnya Kita Tahu Mengapa Betelgeuse Berperilaku Aneh | Non-English (10.4M): Indonesian Bright Side ('SISI TERANG'), defaultLanguage=id, Indonesian title/description (defaultAudioLanguage=en-US is a multi-language/dub tag). |
| `2zzWALcvXUU` | 𝕺𝖗𝖎𝖘𝖍𝖆 𝕻𝖗𝖎𝖊𝖘𝖙𝖊𝖘𝖘 𝕾𝖆𝖓𝖙𝖊𝖗𝖆 𝖄𝖊𝖘𝖘𝖊𝖓𝖎𝖆 𝕽𝖔𝖉𝖗𝖎𝖌𝖚𝖊𝖟 | 18,500 | 2026-12-21T07:58:59Z | 147:26 | `en-US`/`en` | BETELGEUSE👁️ 🚩 | Off-topic (18.5k): live collective tarot reading ('Orisha Priestess · Spellcaster · Santera Yessenia Rodriguez'). |
| `1fWTuRZWjKw` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 2026-12-19T04:48:06Z | 161:11 | `en-US`/`th` | เบเทลจุสหายไปแล้ว! จะเกิดอะไรขึ้นเมื่อแสงมาถึงเรา? | Non-English (27.3k): Thai channel/title/description (defaultLanguage=th; defaultAudioLanguage=en-US is a dub tag; pattern non-match). |

## Per-day count of confirmed English on-topic longs (>4 min, 1,000+ subs)

| Date (UTC) | Total | Medium (4–20 min) | Long (>20 min) | 100k+ channels | Coverage note |
|---|---:|---:|---:|---:|---|
| 2026-12-23 | 1 | 1 | 0 | 0 | Partial day to 10:05Z; medium & long covered |
| 2026-12-22 | 5 | 3 | 2 | 0 | Full day; medium & long covered |
| 2026-12-21 | 8 | 8 | 0 | 0 | Medium capped at 05:18Z (50-result limit); long covered |
| 2026-12-20 | 0 | 0 | 0 | 0 | Medium NOT reached (truncated at 21 Dec 05:18Z); long covered |
| 2026-12-19 | 1 | 0 | 1 | 1 | Medium NOT reached; long covered (Cosmicus 104k) |
| 2026-12-18 | 3 | 0 | 3 | 1 | Medium NOT reached; long covered (BRIGHT SIDE Series 393k); `betelgeuse [long]` capped at 06:15Z |
| 2026-12-17 | 1 | 0 | 1 | 1 | Medium NOT reached; `betelgeuse supernova [long]` covered (Fexl 266k) |
| 2026-12-16 | 1 | 0 | 1 | 0 | Partial day from 10:05Z; medium NOT reached; `betelgeuse supernova [long]` covered |
| **Observed total** | **20** | **12** (in 2.20d = 5.46/d) | **8** (in 7.00d = 1.14/d) | **3** | **Combined normalized: 6.60/day (RED); 7d raw lower bound: 2.86/day** |

## All 20 confirmed English on-topic longs (>4 min, 1,000+ subs)

| # | Published (UTC) | Video ID | Channel | Subs | Length | Band | Views | Queries | Title |
|---:|---|---|---|---:|---:|---|---:|---|---|
| 1 | 2026-12-23T08:01:47Z | `-kcvX-am16g` | Mesi Spaces | 6,940 | 12:52 | medium | 0 | betelgeuse [medium] | A Star Is Flying Through Betelgeuse |
| 2 | 2026-12-22T13:00:19Z | `k1to96Dzgtw` | Space LoopX | 1,680 | 9:47 | medium | 0 | betelgeuse [medium], betelgeuse supernova [medium] | James Webb Telescope JUST DETECTED a Sudden 250% Increase in the Brightness of Betelgeuse |
| 3 | 2026-12-22T11:46:23Z | `LXSgTy_nPvo` | Inner Arena | 2,410 | 9:11 | medium | 19 | betelgeuse [medium], betelgeuse supernova [medium] | Betelgeuse Isn't Behaving Like a Star Anymore |
| 4 | 2026-12-22T03:48:00Z | `JynZyuXsg8k` | Space Mysteries | 2,150 | 83:32 | long | 48 | betelgeuse [long], betelgeuse supernova [long] | Betelgeuse Is Devouring Its Neighboring Star and Could Trigger a Gigantic Explosion in Space |
| 5 | 2026-12-22T01:00:00Z | `6LLcOMNZcFc` | Space LoopX | 1,680 | 8:27 | medium | 0 | betelgeuse [medium], betelgeuse supernova [medium] | James Webb Telescope Just Detected CHILLING Discovery About Betelgeuse Explosion |
| 6 | 2026-12-22T00:00:14Z | `CdRvHn__RaQ` | Uplift Saga | 8,990 | 122:08 | long | 13 | betelgeuse [long], betelgeuse supernova [long] | Will You Be Alive to See Betelgeuse Explode? |
| 7 | 2026-12-21T23:00:31Z | `cgVwpdIwCLM` | The Cosmic Narrative | 6,020 | 11:18 | medium | 187 | betelgeuse [medium], betelgeuse supernova [medium] | Something Really Strange Is Happening to Betelgeuse Again...Scientists Can't Explain |
| 8 | 2026-12-21T21:00:09Z | `Kl3SU0KzeS4` | Space Nova | 1,180 | 8:23 | medium | 0 | betelgeuse [medium], betelgeuse supernova [medium] | James Webb Telescope Announces First Real Image of Betelgeuse |
| 9 | 2026-12-21T21:00:07Z | `7qFsdjeJWac` | Space LoopX | 1,680 | 10:43 | medium | 1 | betelgeuse [medium], betelgeuse supernova [medium] | James Webb Telescope Announces First Real Image of Betelgeuse |
| 10 | 2026-12-21T16:00:20Z | `wF_5b9w-4Bw` | Chief Question Asker | 24,000 | 6:25 | medium | 120 | betelgeuse [medium], betelgeuse supernova [medium] | What If Betelgeuse Exploded Tonight? |
| 11 | 2026-12-21T11:54:35Z | `GbRWnPVZRAg` | The Learning Lap | 1,050 | 13:03 | medium | 108 | betelgeuse [medium], betelgeuse supernova [medium] | What If Betelgeuse Exploded Tonight? The Warning Before the Light |
| 12 | 2026-12-21T09:00:32Z | `DZA6mAtzmQU` | spaceloop | 3,950 | 9:00 | medium | 1 | betelgeuse [medium], betelgeuse supernova [medium] | James Webb Telescope Announces First Real Image of Betelgeuse |
| 13 | 2026-12-21T07:00:35Z | `3u-J1Zn1a1s` | Discoveria2.0 | 5,210 | 8:27 | medium | 3 | betelgeuse supernova [medium] | James Webb Telescope Just Sent CHILLING Data About the BETELGEUSE Explosion! |
| 14 | 2026-12-21T07:00:25Z | `O-101eohELI` | Hidden Headlines | 26,600 | 10:25 | medium | 34 | betelgeuse supernova [medium] | Betelgeuse Supernova: Spectacular Night Sky Show Visible Worldwide! |
| 15 | 2026-12-19T16:43:56Z | `Oo5356DWKho` | Cosmicus | 104,000 | 25:57 | long | 859 | betelgeuse [long], betelgeuse supernova [long] | Betelgeuse is NOT a Star — It's Something More Terrifying (And It's Bleeding) |
| 16 | 2026-12-18T21:00:29Z | `l8w2MLbYtPw` | BRIGHT SIDE Series | 393,000 | 68:12 | long | 3,685 | betelgeuse [long], betelgeuse supernova [long] | Betelgeuse Has Already Exploded — And NASA Announces When It Will HIT Us |
| 17 | 2026-12-18T11:15:37Z | `77ZkNsnUdzE` | Tactikick | 3,210 | 23:58 | long | 174 | betelgeuse [long], betelgeuse supernova [long] | Betelgeuse’s Strange Behavior Is Back… What Is Happening to This Giant Star? |
| 18 | 2026-12-18T02:00:03Z | `_EyoHbIrWwk` | Bright Side Сosmic Horror | 16,300 | 51:01 | long | 2,616 | betelgeuse supernova [long] | Betelgeuse Is Already DEAD! What Happens When Earth Finally Sees It?! |
| 19 | 2026-12-17T19:28:03Z | `JffnXZ-dggg` | Fexl | 266,000 | 27:08 | long | 27,253 | betelgeuse supernova [long] | Something Really Strange Is Happening to Betelgeuse Again |
| 20 | 2026-12-16T19:03:27Z | `VXj-bFtW5S0` | Things With Feynman | 1,090 | 22:23 | long | 13 | betelgeuse supernova [long] | If Betelgeuse Explodes Tonight: What Happens to Earth? |

## Videos in the raw list NOT matched by the title pattern (55 of 125)

Inspected in full per brief: **0** of these 55 rows are English 1,000+ Betelgeuse longs (12 are English channels under 1,000 subscribers; 43 are non-English, including `1fWTuRZWjKw` which is Thai with `defaultAudioLanguage=en-US`).

| # | Published (UTC) | Video ID | Channel | Subs | Length | API lang (`audio`/`default`) | Title |
|---:|---|---|---|---:|---|---|---|
| 1 | 2026-12-23T09:01:58Z | `uIquI24g_P0` | 探査機が見た宇宙 | 2,760 | 32:10 | `ja`/`ja` | 【実写】16万年前の超新星爆発を、人類は肉眼で見た｜ハッブルとジェイムズ・ウェッブが撮影した星の最期 |
| 2 | 2026-12-23T09:00:08Z | `bt6QyKG-TJw` | ホントのところ | 119 | 17:36 | `ja`/`ja` | ベテルギウスが、宇宙の時計では『もうすぐ』消える理由 |
| 3 | 2026-12-23T08:00:19Z | `HnsIFFXt9lE` | Weltenrechner | 148 | 21:14 | `de`/`de` | Was wäre, wenn Beteigeuze explodiert? Sekunde für Sekunde |
| 4 | 2026-12-23T06:00:03Z | `EA6pNPGkEzg` | OrbitSail | 4 | 9:01 | `en`/`en` | Could a Supernova Give You Two Shadows? |
| 5 | 2026-12-23T03:44:26Z | `DtaE1B1jwWw` | Faraway Signal | 310 | 11:12 | `en-US`/`en-US` | The Real Distance Where a Supernova Hurts Earth |
| 6 | 2026-12-22T23:00:08Z | `IiHkjRN-FDc` | Science The Giant | 3 | 65:34 | `en`/`en` | What Happens to the Universe in 100 Trillion Years? |
| 7 | 2026-12-22T21:30:27Z | `-IDSf9JT6Ng` | O Lado Desconhecido | 955 | 7:07 | `pt-PT`/`pt-PT` | E se uma ESTRELA explodisse perto da Terra? |
| 8 | 2026-12-22T21:15:06Z | `6yFTRIjhsgc` | Quão Longe | 119 | 12:45 | `pt-BR`/`pt-BR` | Quão perto uma explosão precisa estar para nos matar? |
| 9 | 2026-12-22T20:00:35Z | `O4VZOsc68m4` | O Outro Lado do Universo | 99 | 16:22 | `pt-BR`/`pt-PT` | Como Seria o Céu da Terra se uma Estrela Gigante Explodisse Perto de Nós? |
| 10 | 2026-12-22T17:42:24Z | `UCjq2HgPkVA` | Lightline | 5 | 53:59 | `en`/`en` | The Biggest Stars Can't Hold On to Themselves |
| 11 | 2026-12-22T14:00:28Z | `64Pg-sD3ADk` | Zarrascope | 0 | 11:23 | `en`/`en` | You Are Made of Dead Stars |
| 12 | 2026-12-22T13:39:26Z | `nHu-eiRt-FQ` | Планета Таємниць | 35 | 11:20 | `uk`/`uk` | Друге Сонце на небі: що станеться із Землею після вибуху Бетельгейзе? |
| 13 | 2026-12-22T12:00:14Z | `jTygUJZKvxg` | 星海夜航 | 1,140 | 37:15 | `zh`/`zh-Hant` | 司馬遷記下的黃星，如今可能已經毀滅：飛向550光年外的紅超巨星參宿四 |
| 14 | 2026-12-22T08:30:05Z | `mP1WNW3J5w0` | Veda Time | 40 | 5:23 | `te`/`te` | Arudra Miss Aithe 2028 Lone! Devudi Pedavula Meeda Annam? / Arudra Rahasyam / Veda Time |
| 15 | 2026-12-22T01:00:04Z | `SzKc3b04gC0` | Ciencia Al Día | 884 | 26:42 | `es-MX`/`es-MX` | Las Explosiones Más Violentas del Universo Que Podrían Destruirnos |
| 16 | 2026-12-21T22:16:04Z | `mA8RP7UKikM` | Bigger Than You Think | 25 | 7:05 | `en`/`en` | 764x the Sun — This Star Would Almost Reach Jupiter |
| 17 | 2026-12-21T21:59:52Z | `lXZdtaR7DFg` | Betelgeuse | 122 | 6:59 | `en-US`/`en-US` | One Star in Orion Is Going to EXPLODE. Here's What You'd SEE |
| 18 | 2026-12-21T18:58:25Z | `kz_9Uid0BrY` | Space Xplore | 0 | 12:46 | `en`/`en` | The Biggest Star Ever Found Makes Our Sun Look Like a Dot #space #stars #astronomy #sun |
| 19 | 2026-12-21T16:00:39Z | `v__U90H9kSM` | TerraThauma | 6,520 | 10:16 | `ru`/`ru` | Самое страшное начнётся после того, как звезда погаснет #космос #астрономия #наука |
| 20 | 2026-12-21T15:53:03Z | `j4qaTbbAVGM` | Что если? | 28 | 19:37 | ``/`ru` | Что если Бетельгейзе взорвётся? |
| 21 | 2026-12-21T15:28:20Z | `XovdFCwBNZc` | Cadran Cosmique | 1 | 11:59 | `fr-FR`/`fr` | Bételgeuse va-t-elle exploser ? Sa voisine cachée répond |
| 22 | 2026-12-21T14:31:30Z | `vB6xQImjpIQ` | Starfall Lab | 133 | 4:57 | `en`/`en` | How Big Is the Biggest Star in the Universe? |
| 23 | 2026-12-21T12:23:21Z | `23Xmc8Z9jVU` | VenTube | 89 | 6:36 | `en`/`en` | Orion does not exist from here |
| 24 | 2026-12-21T10:03:14Z | `Qeyz5FN2Ulo` | 우주와인생 | 271 | 16:41 | ``/`ko` | 동짓날 밤하늘과 베텔게우스, 당장 오늘 밤 폭발해도 이상하지 않은 거대 별 |
| 25 | 2026-12-21T06:00:25Z | `TK7nLFoeGvE` | Hiroshi Hayashi | 52,400 | 60:12 | `ja`/`ja` | 4900【00b訂重】２つの太陽が昇るとき、太陽系は終わる？ベテルギウスＷhen Two Suns rises,Solar System is to end？Hiroshi Hayashi JP |
| 26 | 2026-12-21T06:00:01Z | `ubx6VH3FJhs` | Halcyon Observatory | 12 | 8:39 | ``/`en` | The Last Second of a Dying Star (What Really Happens in a Supernova) |
| 27 | 2026-12-20T17:59:34Z | `AMDvy-GfC6M` | Voyages Cosmiques pour Dormir | 10 | 122:11 | `fr`/`fr` | Ce que l’on sait des étoiles qui changent soudainement d’éclat / Cosmos pour Dormir |
| 28 | 2026-12-20T17:38:35Z | `rpDHGqp1pKA` | 잠들기 좋은 우주 여행 | 7 | 120:27 | `ko`/`ko` | 밝기가 갑자기 달라지는 별들에 대해 우리가 아는 것 / 잠들며 듣는 우주 |
| 29 | 2026-12-20T13:34:32Z | `_iNO_xXxc4Q` | Sternenstaub Ambient | 893 | 152:53 | ``/`de` | Was Würde WIRKLICH Passieren, Wenn Du Versuchen Würdest, Beteigeuze Zu Erreichen? |
| 30 | 2026-12-20T11:30:16Z | `G04H19-EnUs` | よるの宇宙ラジオ | 240 | 30:20 | `ja`/`ja` | ベテルギウスは、もう爆発しているのか。オリオン座の肩が消える日 |
| 31 | 2026-12-20T11:09:34Z | `CsqwEgaPw94` | 우주와 별 | 3,140 | 24:26 | ``/`ko` | 베텔게우스에 또다시 매우 이상한 일이 일어나고 있다 |
| 32 | 2026-12-20T10:50:01Z | `5Yx_WejjWI4` | 古卷微光 | 26 | 20:39 | `zh-Hant`/`zh` | 一枚硬币量出的参宿四半径：764倍这个数是怎么算出来的 |
| 33 | 2026-12-20T10:00:07Z | `bljOLk4oypQ` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 50:56 | `th`/`th` | บีเทลจุสตายไปแล้ว! จะเกิดอะไรขึ้นเมื่อโลกเห็นมันในที่สุด?! |
| 34 | 2026-12-20T08:19:46Z | `DCW1xI3emRE` | 深宇宙ノート | 390 | 33:17 | `ja`/`ja` | 【本物の記録】ベテルギウスの本当の姿｜2019年の冬、なぜ急に暗くなったのか |
| 35 | 2026-12-19T21:00:15Z | `ucg2jdrnQBY` | Kosmos zum Einschlafen | 1,390 | 101:17 | ``/`de` | Beteigeuze: Was wirklich passiert, wenn dieser Riesenstern explodiert |
| 36 | 2026-12-19T19:11:21Z | `HdN3HjRMuXE` | What game? | 1,450 | 323:42 | `th`/`th` | RO GGT(Class4)ฟาร์มดัน คืนชีพbetelgeuseดันสุดโหด เม็ดออฟกำลังเเพง |
| 37 | 2026-12-19T18:07:19Z | `-CjZAtjX0j4` | Kosmische Reisen zum Einschlafen | 9 | 133:14 | `de`/`de` | Fakten über Sterne, deren Helligkeit sich plötzlich verändert / Weltraum zum Einschlafen |
| 38 | 2026-12-19T18:00:16Z | `UCSA7-iFFp0` | SONNENSEITE Serie | 14,900 | 53:10 | ``/`de` | Hubble hat Beteigeuze beobachtet – was es sah, erschreckte die NASA |
| 39 | 2026-12-19T18:00:02Z | `G8h6z2CF804` | La Nuit de l'Univers | 517 | 73:41 | ``/`fr` | Bételgeuse : son explosion sera spectaculaire, mais sans danger |
| 40 | 2026-12-19T17:46:07Z | `SPr9cRKLga8` | Viajes Cósmicos para Dormir | 38 | 125:21 | `es`/`es` | Datos sobre estrellas cuyo brillo cambia de repente / Cosmos para Dormir |
| 41 | 2026-12-19T15:39:01Z | `Adui9EhUtC0` | Amt für Weltfragen | 74 | 24:54 | ``/`de` | Was sehen wir, wenn Beteigeuze explodiert? |
| 42 | 2026-12-19T12:30:09Z | `_xor8VZWF1I` | おやすみ宇宙 | 9 | 133:16 | `ja`/`ja` | ベテルギウスはすでに爆発しているのか？｜数百年前から届く赤い光【睡眠】 |
| 43 | 2026-12-19T04:48:06Z | `1fWTuRZWjKw` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 161:11 | `en-US`/`th` | เบเทลจุสหายไปแล้ว! จะเกิดอะไรขึ้นเมื่อแสงมาถึงเรา? |
| 44 | 2026-12-19T01:57:54Z | `mD50BfX6nec` | 우주로 난 창 | 134 | 93:02 | ``/`ko` | 베텔게우스에서 심상치 않은 일이 다시 반복되고 있습니다. |
| 45 | 2026-12-18T17:53:23Z | `SQVNygIUk1Y` | kosmo_history | 42 | 28:36 | ``/`ru` | Взрыв Бетельгейзе: что на самом деле увидели в 2020 году? |
| 46 | 2026-12-18T11:00:38Z | `Vy-JQyWsl6o` | 夜の宇宙案内館 | 120 | 24:16 | `ja`/`ja` | 星の光は、なぜ何百年も消えずに地球へ届くのか｜部屋の明かりは一瞬で消えるのに、光が旅を続けられる理由 |
| 47 | 2026-12-18T10:51:13Z | `PkyrSLmS4dQ` | 우주원정대 | 17,800 | 20:56 | `ko`/`ko` | 오늘 밤 동쪽 하늘의 붉은 별, 또 어두워졌다｜베텔게우스와 숨어 있던 짝별, 망원경이 찍은 실제 사진 |
| 48 | 2026-12-18T08:22:37Z | `pLy8kCSLPag` | Echoes of Cosmos | 21 | 30:45 | ``/`en` | The Life and Death of Stars: From Stellar Nurseries to Supernovae / Space Documentary |
| 49 | 2026-12-18T06:15:11Z | `dnOvbzBC4k4` | Albazo | 2 | 24:20 | ``/`en` | Antikythera Computer's Missing Half Finally Rebuilt by Grok AI — Its Findings Could Turn History Ups |
| 50 | 2026-12-17T18:00:21Z | `UGMGS0XBXzE` | Астронекс | 1,790 | 43:39 | ``/`ru` | Бетельгейзе: неужели мы нашли её звезду-спутника? |
| 51 | 2026-12-17T10:00:10Z | `_neg0lu-B0k` | Голос Космоса | 8,040 | 54:33 | `ru`/`ru` | Мы теперь знаем, как взрывается СУПЕРНОВАЯ |
| 52 | 2026-12-16T17:15:25Z | `SaAr9kiCbHg` | Viator Noctis | 35 | 145:02 | `de`/`de` | Beteigeuze: Warum dieser Stern bald explodiert / Doku zum Einschlafen (keine Werbung in der Mitte) |
| 53 | 2026-12-16T14:09:40Z | `qBxwSLQjgQ8` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 50:04 | ``/`th` | นักดาราศาสตร์พบเบเทลจุสกำลังกินดาวคู่หู—เตรียมเรอครั้งใหญ่ |
| 54 | 2026-12-16T12:45:13Z | `_AJK_LsGeOI` | Тайны Вселенной | 6,230 | 37:13 | ``/`ru` | Что бы НА САМОМ ДЕЛЕ произошло, если бы вы попытались долететь до Бетельгейзе? |
| 55 | 2026-12-16T10:05:30Z | `EnMTFDhexxI` | 本音で語る宇宙博士 | 5,680 | 38:44 | `ja`/`ja` | 【異常】ベテルギウスはいつ爆発する？最新観測で覆った100年の誤解 |

## Complete raw list (125 unique videos)

| # | Published (UTC) | Video ID | Channel | Subs | Length | Views | Lang (`audio`/`default`) | Pat | Status | Title |
|---:|---|---|---|---:|---|---:|---|---|---|---|
| 1 | 2026-12-23T09:31:38Z | `EShN6Nsyj0w` | Volkan Dağcı | 187,000 | 8:02 | 37 | `en` (`en`/`en`) | Y | EXCLUDED (struck out) | Yuuri (優里) - BETELGEUSE (ベテルギウス) / THE FIRST TAKE / REACTION |
| 2 | 2026-12-23T09:01:58Z | `uIquI24g_P0` | 探査機が見た宇宙 | 2,760 | 32:10 | 8 | `other` (`ja`/`ja`) | N | EXCLUDED (non-EN) | 【実写】16万年前の超新星爆発を、人類は肉眼で見た｜ハッブルとジェイムズ・ウェッブが撮影した星の最期 |
| 3 | 2026-12-23T09:00:08Z | `bt6QyKG-TJw` | ホントのところ | 119 | 17:36 | 0 | `other` (`ja`/`ja`) | N | EXCLUDED (<1k subs) | ベテルギウスが、宇宙の時計では『もうすぐ』消える理由 |
| 4 | 2026-12-23T08:30:56Z | `LDleSC3_Kk8` | 오늘의 과학 | 288 | 7:36 | 0 | `other` (`ko`/`ko`) | Y | EXCLUDED (<1k subs) | 베텔게우스(Betelgeuse) 초신성 — 터지면 대낮에도 보일까 |
| 5 | 2026-12-23T08:01:47Z | `-kcvX-am16g` | Mesi Spaces | 6,940 | 12:52 | 0 | `en` (`en`/`en`) | Y | COUNTED | A Star Is Flying Through Betelgeuse |
| 6 | 2026-12-23T08:00:35Z | `eAKAaJfHPZc` | If It Happened | 266 | 4:27 | 1 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What Would Betelgeuse Look Like at Different Distances? |
| 7 | 2026-12-23T08:00:19Z | `HnsIFFXt9lE` | Weltenrechner | 148 | 21:14 | 25 | `other` (`de`/`de`) | N | EXCLUDED (<1k subs) | Was wäre, wenn Beteigeuze explodiert? Sekunde für Sekunde |
| 8 | 2026-12-23T06:00:03Z | `EA6pNPGkEzg` | OrbitSail | 4 | 9:01 | 1 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | Could a Supernova Give You Two Shadows? |
| 9 | 2026-12-23T03:57:10Z | `aH1gGwkoxnc` | Cosmos Unveiled | 68 | 8:28 | 0 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What If Betelgeuse Exploded Tonight? The Supernova You Could See in Daylight |
| 10 | 2026-12-23T03:44:26Z | `DtaE1B1jwWw` | Faraway Signal | 310 | 11:12 | 8 | `en` (`en-US`/`en-US`) | N | EXCLUDED (<1k subs) | The Real Distance Where a Supernova Hurts Earth |
| 11 | 2026-12-22T23:47:27Z | `llJgJiIghYo` | The Science Frontier | 16 | 15:19 | 15 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What Betelgeuse's Explosion Would Actually Do to Your Body |
| 12 | 2026-12-22T23:00:08Z | `IiHkjRN-FDc` | Science The Giant | 3 | 65:34 | 17 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | What Happens to the Universe in 100 Trillion Years? |
| 13 | 2026-12-22T21:30:27Z | `-IDSf9JT6Ng` | O Lado Desconhecido | 955 | 7:07 | 23 | `other` (`pt-PT`/`pt-PT`) | N | EXCLUDED (<1k subs) | E se uma ESTRELA explodisse perto da Terra? |
| 14 | 2026-12-22T21:15:06Z | `6yFTRIjhsgc` | Quão Longe | 119 | 12:45 | 3 | `other` (`pt-BR`/`pt-BR`) | N | EXCLUDED (<1k subs) | Quão perto uma explosão precisa estar para nos matar? |
| 15 | 2026-12-22T21:00:28Z | `MrAlkmj4Q-g` | Curiosidade Orbital | 31 | 13:18 | 5 | `other` (`pt-BR`/`pt-BR`) | Y | EXCLUDED (<1k subs) | O que você veria no céu se BETELGEUSE explodisse hoje? |
| 16 | 2026-12-22T20:52:14Z | `uEw7Ywi7nZU` | Brink | 46 | 31:01 | 12 | `en` (`en-US`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse Supernova: When Will It Explode, and What Will We See? |
| 17 | 2026-12-22T20:47:05Z | `FJ2QZr2IhYo` | ORBIVEXA | 0 | 12:35 | 0 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse Might Already Be Gone (And We Wouldn't Know) |
| 18 | 2026-12-22T20:10:45Z | `-w2NmNMfYd0` | Scale Unfolded | 75 | 9:09 | 4,844 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | If Earth Were a Marble, How Big Would Betelgeuse Be? |
| 19 | 2026-12-22T20:00:35Z | `O4VZOsc68m4` | O Outro Lado do Universo | 99 | 16:22 | 16 | `other` (`pt-BR`/`pt-PT`) | N | EXCLUDED (<1k subs) | Como Seria o Céu da Terra se uma Estrela Gigante Explodisse Perto de Nós? |
| 20 | 2026-12-22T20:00:06Z | `PND5KgSiZUc` | Scalebound Space | 0 | 7:01 | 1 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What Betelgeuse Would Look Like From Earth at Different Distances? (Simulation) / Unknown Universe |
| 21 | 2026-12-22T19:46:25Z | `u1qY5_3q9FE` | adjo | 0 | 5:05 | 12 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Final Astr 101 - Why Betelgeuse is Not Going Supernova Within 300 Years |
| 22 | 2026-12-22T18:26:22Z | `pDvWtpvbgsE` | ÓRBITA X | 527 | 6:53 | 189 | `other` (`es`/`es`) | Y | EXCLUDED (<1k subs) | ¿Qué pasará cuando BETELGEUSE explote y cómo se vería desde la Tierra? |
| 23 | 2026-12-22T17:42:24Z | `UCjq2HgPkVA` | Lightline | 5 | 53:59 | 30 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | The Biggest Stars Can't Hold On to Themselves |
| 24 | 2026-12-22T17:15:16Z | `p2PKE6_UBN8` | Documentando | 194 | 12:17 | 10 | `other` (`pt-BR`/`pt-PT`) | Y | EXCLUDED (<1k subs) | ELA VAI EXPLODIR - Betelgeuse: a estrela que pode virar uma supernova |
| 25 | 2026-12-22T17:00:05Z | `UWapGbN_GCs` | Among Other Stars | 0 | 21:25 | 1 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What Did Webb Find in Orion, and When Will Betelgeuse Explode? |
| 26 | 2026-12-22T16:33:57Z | `U4ah0ZRk1cg` | Datos Curiosos y Ciencia | 372 | 9:58 | 16 | `other` (`es`/`es`) | Y | EXCLUDED (<1k subs) | Betelgeuse va a explotar: la estrella que brillará como la Luna y se verá de día |
| 27 | 2026-12-22T16:00:31Z | `FtaEvE2v-0A` | Latin_flowRD | 283 | 9:20 | 7 | `other` (`es`/`es`) | Y | EXCLUDED (<1k subs) | ¿Qué pasaría si Betelgeuse EXPLOTA esta noche? (Simulación de la supernova) |
| 28 | 2026-12-22T15:00:28Z | `xN3FTnyBY_o` | What If City | 0 | 10:19 | 0 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse Is Hiding a Second Star… And It's Being Swallowed Alive 🔴 |
| 29 | 2026-12-22T14:00:28Z | `64Pg-sD3ADk` | Zarrascope | 0 | 11:23 | 2 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | You Are Made of Dead Stars |
| 30 | 2026-12-22T13:39:26Z | `nHu-eiRt-FQ` | Планета Таємниць | 35 | 11:20 | 77 | `other` (`uk`/`uk`) | N | EXCLUDED (<1k subs) | Друге Сонце на небі: що станеться із Землею після вибуху Бетельгейзе? |
| 31 | 2026-12-22T13:00:19Z | `k1to96Dzgtw` | Space LoopX | 1,680 | 9:47 | 0 | `en` (`en`/`en`) | Y | COUNTED | James Webb Telescope JUST DETECTED a Sudden 250% Increase in the Brightness of Betelgeuse |
| 32 | 2026-12-22T12:00:14Z | `jTygUJZKvxg` | 星海夜航 | 1,140 | 37:15 | 123 | `other` (`zh`/`zh-Hant`) | N | EXCLUDED (non-EN) | 司馬遷記下的黃星，如今可能已經毀滅：飛向550光年外的紅超巨星參宿四 |
| 33 | 2026-12-22T11:46:23Z | `LXSgTy_nPvo` | Inner Arena | 2,410 | 9:11 | 19 | `en` (`en-US`/`en-US`) | Y | COUNTED | Betelgeuse Isn't Behaving Like a Star Anymore |
| 34 | 2026-12-22T11:21:18Z | `RckpYrxmXZ8` | Wonders of the Universe | 2 | 9:09 | 2 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse May Already Be Dead — and Still Shining Tonight |
| 35 | 2026-12-22T11:11:30Z | `GAHep-Pgmyg` | Stellar Endings | 0 | 6:00 | 24 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse May Have Already Exploded — We Just Can't See It Yet |
| 36 | 2026-12-22T09:09:31Z | `DTKw8c7BI-c` | Beyond Tomorrow | 335 | 6:28 | 51 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What Will We See When Betelgeuse Explodes? |
| 37 | 2026-12-22T08:35:54Z | `ajBkSAasmgU` | Hight Layer9 | 2 | 24:50 | 22 | `other` (`ja`/`en`) | Y | EXCLUDED (<1k subs) | HYPER NOVICE vs BETELGEUSE! 🔥 Can This Class Defeat the Ultimate Boss? / Ragnarok IRO CHAOS SERVER |
| 38 | 2026-12-22T08:30:05Z | `mP1WNW3J5w0` | Veda Time | 40 | 5:23 | 31 | `other` (`te`/`te`) | N | EXCLUDED (<1k subs) | Arudra Miss Aithe 2028 Lone! Devudi Pedavula Meeda Annam? / Arudra Rahasyam / Veda Time |
| 39 | 2026-12-22T08:12:09Z | `8JzggQECGVI` | WhatifLab | 38 | 0:00 | 0 | `en` (`en`/`en`) | Y | EXCLUDED (<4 min) | What If Betelgeuse Exploded Tonight? |
| 40 | 2026-12-22T07:26:25Z | `59EYUViFblc` | @De's Academy | 15 | 7:23 | 16 | `other` (`hi`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse: The Supergiant Star That Could Explode Into a Supernova! / Space Documentary |
| 41 | 2026-12-22T05:56:03Z | `F0QO1IHrMms` | Starlight 8K | 35 | 10:11 | 1,702 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | The Night Sky When Betelgeuse Goes Supernova (Simulation) |
| 42 | 2026-12-22T03:48:00Z | `JynZyuXsg8k` | Space Mysteries | 2,150 | 83:32 | 48 | `en` (`en`/`en`) | Y | COUNTED | Betelgeuse Is Devouring Its Neighboring Star and Could Trigger a Gigantic Explosion in Space |
| 43 | 2026-12-22T01:00:25Z | `TAljO80qnVs` | Dragon City Gallery | 47 | 5:41 | 11 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse: A Great Red Storm Is Gathering / Betelgeuse Day / Happy Day |
| 44 | 2026-12-22T01:00:04Z | `SzKc3b04gC0` | Ciencia Al Día | 884 | 26:42 | 16 | `other` (`es-MX`/`es-MX`) | N | EXCLUDED (<1k subs) | Las Explosiones Más Violentas del Universo Que Podrían Destruirnos |
| 45 | 2026-12-22T01:00:00Z | `6LLcOMNZcFc` | Space LoopX | 1,680 | 8:27 | 0 | `en` (`en`/`en`) | Y | COUNTED | James Webb Telescope Just Detected CHILLING Discovery About Betelgeuse Explosion |
| 46 | 2026-12-22T00:00:14Z | `CdRvHn__RaQ` | Uplift Saga | 8,990 | 122:08 | 13 | `en` (`en-US`/`en-US`) | Y | COUNTED | Will You Be Alive to See Betelgeuse Explode? |
| 47 | 2026-12-21T23:00:31Z | `cgVwpdIwCLM` | The Cosmic Narrative | 6,020 | 11:18 | 187 | `en` (`en`/`en`) | Y | COUNTED | Something Really Strange Is Happening to Betelgeuse Again...Scientists Can't Explain |
| 48 | 2026-12-21T22:16:04Z | `mA8RP7UKikM` | Bigger Than You Think | 25 | 7:05 | 1 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | 764x the Sun — This Star Would Almost Reach Jupiter |
| 49 | 2026-12-21T22:15:32Z | `JGrTuBWcz-w` | Cosmic Lookback | 32 | 12:39 | 69 | `en` (`en-US`/`en`) | Y | EXCLUDED (<1k subs) | A Star Is Trapped Inside Betelgeuse |
| 50 | 2026-12-21T22:00:19Z | `BXBra_F2o4E` | MikaverseEN | 967 | 28:11 | 2,213 | `en` (`en-US`/`en-US`) | Y | EXCLUDED (<1k subs) | Scientists Are Quietly Panicking About Betelgeuse's Companion Star |
| 51 | 2026-12-21T21:59:52Z | `lXZdtaR7DFg` | Betelgeuse | 122 | 6:59 | 11 | `en` (`en-US`/`en-US`) | N | EXCLUDED (<1k subs) | One Star in Orion Is Going to EXPLODE. Here's What You'd SEE |
| 52 | 2026-12-21T21:00:09Z | `Kl3SU0KzeS4` | Space Nova | 1,180 | 8:23 | 0 | `en` (`en`/`en`) | Y | COUNTED | James Webb Telescope Announces First Real Image of Betelgeuse |
| 53 | 2026-12-21T21:00:07Z | `7qFsdjeJWac` | Space LoopX | 1,680 | 10:43 | 1 | `en` (`en`/`en`) | Y | COUNTED | James Webb Telescope Announces First Real Image of Betelgeuse |
| 54 | 2026-12-21T18:58:25Z | `kz_9Uid0BrY` | Space Xplore | 0 | 12:46 | 13 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | The Biggest Star Ever Found Makes Our Sun Look Like a Dot #space #stars #astronomy #sun |
| 55 | 2026-12-21T18:00:01Z | `mhixeLgYeKM` | Cosmo Dossier | 6 | 33:11 | 20 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | In 1572, a New Star Appeared… Betelgeuse Could Be Next |
| 56 | 2026-12-21T17:09:24Z | `gEl2X4SlSyM` | bluenovel | 3,280 | 14:40 | 4 | `other` (`es`/`en`) | Y | EXCLUDED (non-EN) | ¿Qué apagó a Betelgeuse? El misterio sigue abierto |
| 57 | 2026-12-21T16:54:17Z | `tlAVdQyzULc` | COSMO VÉRTIGO | 0 | 10:52 | 0 | `other` (``/`es`) | Y | EXCLUDED (<1k subs) | ¿Cómo Se Vería Betelgeuse Si Explotara Mañana? (Se Vería de Día) |
| 58 | 2026-12-21T16:04:19Z | `nUCxbtimv8w` | Vast and Quiet | 7 | 27:27 | 47 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse Has a Hidden Companion. It Was Brighter Than Anyone Predicted |
| 59 | 2026-12-21T16:00:39Z | `v__U90H9kSM` | TerraThauma | 6,520 | 10:16 | 166 | `other` (`ru`/`ru`) | N | EXCLUDED (non-EN) | Самое страшное начнётся после того, как звезда погаснет #космос #астрономия #наука |
| 60 | 2026-12-21T16:00:20Z | `wF_5b9w-4Bw` | Chief Question Asker | 24,000 | 6:25 | 120 | `en` (`en`/`en`) | Y | COUNTED | What If Betelgeuse Exploded Tonight? |
| 61 | 2026-12-21T15:53:03Z | `j4qaTbbAVGM` | Что если? | 28 | 19:37 | 326 | `other` (``/`ru`) | N | EXCLUDED (<1k subs) | Что если Бетельгейзе взорвётся? |
| 62 | 2026-12-21T15:28:20Z | `XovdFCwBNZc` | Cadran Cosmique | 1 | 11:59 | 1 | `other` (`fr-FR`/`fr`) | N | EXCLUDED (<1k subs) | Bételgeuse va-t-elle exploser ? Sa voisine cachée répond |
| 63 | 2026-12-21T14:31:30Z | `vB6xQImjpIQ` | Starfall Lab | 133 | 4:57 | 7 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | How Big Is the Biggest Star in the Universe? |
| 64 | 2026-12-21T14:00:31Z | `hBFwi7qKNSs` | Hidden Atlas | 19 | 9:12 | 1 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | What If Betelgeuse Exploded Tonight? |
| 65 | 2026-12-21T14:00:04Z | `CmmQvIzxZZA` | The Far Signal | 5 | 11:45 | 7 | `en` (``/`en`) | Y | EXCLUDED (<1k subs) | Did the Webb Telescope Announce a "Disturbing" Discovery About Betelgeuse? |
| 66 | 2026-12-21T12:23:21Z | `23Xmc8Z9jVU` | VenTube | 89 | 6:36 | 10 | `en` (`en`/`en`) | N | EXCLUDED (<1k subs) | Orion does not exist from here |
| 67 | 2026-12-21T11:54:35Z | `GbRWnPVZRAg` | The Learning Lap | 1,050 | 13:03 | 108 | `en` (`en`/`en`) | Y | COUNTED | What If Betelgeuse Exploded Tonight? The Warning Before the Light |
| 68 | 2026-12-21T10:03:14Z | `Qeyz5FN2Ulo` | 우주와인생 | 271 | 16:41 | 4 | `other` (``/`ko`) | N | EXCLUDED (<1k subs) | 동짓날 밤하늘과 베텔게우스, 당장 오늘 밤 폭발해도 이상하지 않은 거대 별 |
| 69 | 2026-12-21T09:00:32Z | `DZA6mAtzmQU` | spaceloop | 3,950 | 9:00 | 1 | `en` (`en-US`/`en`) | Y | COUNTED | James Webb Telescope Announces First Real Image of Betelgeuse |
| 70 | 2026-12-21T07:58:59Z | `2zzWALcvXUU` | 𝕺𝖗𝖎𝖘𝖍𝖆 𝕻𝖗𝖎𝖊𝖘𝖙𝖊𝖘𝖘 𝕾𝖆𝖓𝖙𝖊𝖗𝖆 𝖄𝖊𝖘𝖘𝖊𝖓𝖎𝖆 𝕽𝖔𝖉𝖗𝖎𝖌𝖚𝖊𝖟 | 18,500 | 147:26 | 40,493 | `en` (`en-US`/`en`) | Y | EXCLUDED (struck out) | BETELGEUSE👁️ 🚩 |
| 71 | 2026-12-21T07:00:35Z | `3u-J1Zn1a1s` | Discoveria2.0 | 5,210 | 8:27 | 3 | `en` (`en-US`/`en-US`) | Y | COUNTED | James Webb Telescope Just Sent CHILLING Data About the BETELGEUSE Explosion! |
| 72 | 2026-12-21T07:00:25Z | `O-101eohELI` | Hidden Headlines | 26,600 | 10:25 | 34 | `en` (`en-US`/`en-US`) | Y | COUNTED | Betelgeuse Supernova: Spectacular Night Sky Show Visible Worldwide! |
| 73 | 2026-12-21T06:31:23Z | `dMAH4wNciVE` | The Cosmic things | 20 | 6:47 | 33 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Betelgeuse May Already Be Dead — The Night Orion Explodes 😱 |
| 74 | 2026-12-21T06:00:25Z | `TK7nLFoeGvE` | Hiroshi Hayashi | 52,400 | 60:12 | 67 | `other` (`ja`/`ja`) | N | EXCLUDED (non-EN) | 4900【00b訂重】２つの太陽が昇るとき、太陽系は終わる？ベテルギウスＷhen Two Suns rises,Solar System is to end？Hiroshi Hayashi JP |
| 75 | 2026-12-21T06:00:01Z | `ubx6VH3FJhs` | Halcyon Observatory | 12 | 8:39 | 1 | `en` (``/`en`) | N | EXCLUDED (<1k subs) | The Last Second of a Dying Star (What Really Happens in a Supernova) |
| 76 | 2026-12-21T05:18:01Z | `TG_MYyIVEy8` | Scapatici Tecnologia | 184 | 4:18 | 1 | `other` (`pt-BR`/`pt-BR`) | Y | EXCLUDED (<1k subs) | O Mistério de Betelgeuse: Por Que a Supergigante Quase Desapareceu? |
| 77 | 2026-12-21T01:28:30Z | `vQBbB3f5kTY` | SISI TERANG | 10,400,000 | 228:55 | 9,980 | `en` (`en-US`/`id`) | Y | EXCLUDED (struck out) | Akhirnya Kita Tahu Mengapa Betelgeuse Berperilaku Aneh |
| 78 | 2026-12-20T22:00:31Z | `6Q6Q1UkdY08` | Cosmolento / Dormir nas Estrelas | 27 | 60:01 | 10 | `other` (`pt-BR`/`pt-BR`) | Y | EXCLUDED (<1k subs) | Betelgeuse: a estrela que ficou debaixo do cobertor / História do espaço para dormir · 1 hora |
| 79 | 2026-12-20T17:59:34Z | `AMDvy-GfC6M` | Voyages Cosmiques pour Dormir | 10 | 122:11 | 2 | `other` (`fr`/`fr`) | N | EXCLUDED (<1k subs) | Ce que l’on sait des étoiles qui changent soudainement d’éclat / Cosmos pour Dormir |
| 80 | 2026-12-20T17:38:35Z | `rpDHGqp1pKA` | 잠들기 좋은 우주 여행 | 7 | 120:27 | 1 | `other` (`ko`/`ko`) | N | EXCLUDED (<1k subs) | 밝기가 갑자기 달라지는 별들에 대해 우리가 아는 것 / 잠들며 듣는 우주 |
| 81 | 2026-12-20T15:00:08Z | `55-HCT9UVCY` | If Equation Science | 31 | 24:47 | 9 | `en` (``/`en`) | Y | EXCLUDED (<1k subs) | What If Betelgeuse Exploded Tonight? |
| 82 | 2026-12-20T13:34:32Z | `_iNO_xXxc4Q` | Sternenstaub Ambient | 893 | 152:53 | 306 | `other` (``/`de`) | N | EXCLUDED (<1k subs) | Was Würde WIRKLICH Passieren, Wenn Du Versuchen Würdest, Beteigeuze Zu Erreichen? |
| 83 | 2026-12-20T11:30:16Z | `G04H19-EnUs` | よるの宇宙ラジオ | 240 | 30:20 | 398 | `other` (`ja`/`ja`) | N | EXCLUDED (<1k subs) | ベテルギウスは、もう爆発しているのか。オリオン座の肩が消える日 |
| 84 | 2026-12-20T11:09:34Z | `CsqwEgaPw94` | 우주와 별 | 3,140 | 24:26 | 312 | `other` (``/`ko`) | N | EXCLUDED (non-EN) | 베텔게우스에 또다시 매우 이상한 일이 일어나고 있다 |
| 85 | 2026-12-20T10:50:01Z | `5Yx_WejjWI4` | 古卷微光 | 26 | 20:39 | 30 | `other` (`zh-Hant`/`zh`) | N | EXCLUDED (<1k subs) | 一枚硬币量出的参宿四半径：764倍这个数是怎么算出来的 |
| 86 | 2026-12-20T10:00:07Z | `bljOLk4oypQ` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 50:56 | 3,753 | `other` (`th`/`th`) | N | EXCLUDED (non-EN) | บีเทลจุสตายไปแล้ว! จะเกิดอะไรขึ้นเมื่อโลกเห็นมันในที่สุด?! |
| 87 | 2026-12-20T08:19:46Z | `DCW1xI3emRE` | 深宇宙ノート | 390 | 33:17 | 541 | `other` (`ja`/`ja`) | N | EXCLUDED (<1k subs) | 【本物の記録】ベテルギウスの本当の姿｜2019年の冬、なぜ急に暗くなったのか |
| 88 | 2026-12-19T23:59:24Z | `cTqlizAf3a8` | Professor Adauri Matemática Física Astronomia | 693 | 621:03 | 9 | `other` (`pt-PT`/`pt-PT`) | Y | EXCLUDED (<1k subs) | A supernova de Betelgeuse |
| 89 | 2026-12-19T21:00:32Z | `vGtri1Axj1E` | Bugados | 1,130 | 43:43 | 945 | `other` (`pt-BR`/`pt-BR`) | Y | EXCLUDED (non-EN) | O Dia em que Betelgeuse Riu / REACT RE:ZERO DUBLADO 2x18 |
| 90 | 2026-12-19T21:00:15Z | `ucg2jdrnQBY` | Kosmos zum Einschlafen | 1,390 | 101:17 | 2,611 | `other` (``/`de`) | N | EXCLUDED (non-EN) | Beteigeuze: Was wirklich passiert, wenn dieser Riesenstern explodiert |
| 91 | 2026-12-19T19:11:21Z | `HdN3HjRMuXE` | What game? | 1,450 | 323:42 | 1,255 | `other` (`th`/`th`) | N | EXCLUDED (non-EN) | RO GGT(Class4)ฟาร์มดัน คืนชีพbetelgeuseดันสุดโหด เม็ดออฟกำลังเเพง |
| 92 | 2026-12-19T18:07:19Z | `-CjZAtjX0j4` | Kosmische Reisen zum Einschlafen | 9 | 133:14 | 146 | `other` (`de`/`de`) | N | EXCLUDED (<1k subs) | Fakten über Sterne, deren Helligkeit sich plötzlich verändert / Weltraum zum Einschlafen |
| 93 | 2026-12-19T18:00:16Z | `UCSA7-iFFp0` | SONNENSEITE Serie | 14,900 | 53:10 | 587 | `other` (``/`de`) | N | EXCLUDED (non-EN) | Hubble hat Beteigeuze beobachtet – was es sah, erschreckte die NASA |
| 94 | 2026-12-19T18:00:02Z | `G8h6z2CF804` | La Nuit de l'Univers | 517 | 73:41 | 504 | `other` (``/`fr`) | N | EXCLUDED (<1k subs) | Bételgeuse : son explosion sera spectaculaire, mais sans danger |
| 95 | 2026-12-19T17:46:07Z | `SPr9cRKLga8` | Viajes Cósmicos para Dormir | 38 | 125:21 | 232 | `other` (`es`/`es`) | N | EXCLUDED (<1k subs) | Datos sobre estrellas cuyo brillo cambia de repente / Cosmos para Dormir |
| 96 | 2026-12-19T17:00:03Z | `CCee4WemyWs` | Umbral Cuántico | 24,600 | 30:25 | 120 | `other` (`es`/`es`) | Y | EXCLUDED (non-EN) | Betelgeuse No Es una Estrella: Es Algo Peor (Y Acaba de Despertar) |
| 97 | 2026-12-19T16:43:56Z | `Oo5356DWKho` | Cosmicus | 104,000 | 25:57 | 859 | `en` (``/`en`) | Y | COUNTED (100k+) | Betelgeuse is NOT a Star — It's Something More Terrifying (And It's Bleeding) |
| 98 | 2026-12-19T15:39:01Z | `Adui9EhUtC0` | Amt für Weltfragen | 74 | 24:54 | 929 | `other` (``/`de`) | N | EXCLUDED (<1k subs) | Was sehen wir, wenn Beteigeuze explodiert? |
| 99 | 2026-12-19T12:30:09Z | `_xor8VZWF1I` | おやすみ宇宙 | 9 | 133:16 | 2,205 | `other` (`ja`/`ja`) | N | EXCLUDED (<1k subs) | ベテルギウスはすでに爆発しているのか？｜数百年前から届く赤い光【睡眠】 |
| 100 | 2026-12-19T12:00:14Z | `lwiNylSXBko` | The Cosmic Index | 41 | 32:30 | 11 | `en` (`en-US`/`en-US`) | Y | EXCLUDED (<1k subs) | What Betelgeuse Would Look Like From Different Distances / Explained in 32 Minutes |
| 101 | 2026-12-19T12:00:00Z | `Vgum8ZLsEL8` | Bagaimana Jika? | 474 | 20:03 | 17 | `other` (`id`/`id`) | Y | EXCLUDED (<1k subs) | Betelgeuse Meledak, Langit Malam Jadi Terang Benderang! |
| 102 | 2026-12-19T04:48:06Z | `1fWTuRZWjKw` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 161:11 | 8,264 | `en` (`en-US`/`th`) | N | EXCLUDED (struck out) | เบเทลจุสหายไปแล้ว! จะเกิดอะไรขึ้นเมื่อแสงมาถึงเรา? |
| 103 | 2026-12-19T01:57:54Z | `mD50BfX6nec` | 우주로 난 창 | 134 | 93:02 | 2 | `other` (``/`ko`) | N | EXCLUDED (<1k subs) | 베텔게우스에서 심상치 않은 일이 다시 반복되고 있습니다. |
| 104 | 2026-12-19T01:00:36Z | `fQcclkyHes0` | quiet codex | 26 | 47:51 | 4 | `en` (`en`/`en`) | Y | EXCLUDED (<1k subs) | Why Betelgeuse Grew Dim / Science for Sleep |
| 105 | 2026-12-18T22:00:39Z | `Ji48_mmfnas` | MYSTRA | 73 | 25:32 | 1 | `en` (`en-US`/`en-US`) | Y | EXCLUDED (<1k subs) | Something Really Strange Is Happening to Betelgeuse Again |
| 106 | 2026-12-18T21:00:29Z | `l8w2MLbYtPw` | BRIGHT SIDE Series | 393,000 | 68:12 | 3,685 | `en` (`en`/`en`) | Y | COUNTED (100k+) | Betelgeuse Has Already Exploded — And NASA Announces When It Will HIT Us |
| 107 | 2026-12-18T18:45:31Z | `2WWzKdIVndw` |  | 3 | 24:58 | 677 | `en` (`en-US`/`en-US`) | Y | EXCLUDED (<1k subs) | Astronomers Photographed What's Been Hiding Next to Betelgeuse |
| 108 | 2026-12-18T17:53:23Z | `SQVNygIUk1Y` | kosmo_history | 42 | 28:36 | 127 | `other` (``/`ru`) | N | EXCLUDED (<1k subs) | Взрыв Бетельгейзе: что на самом деле увидели в 2020 году? |
| 109 | 2026-12-18T11:15:37Z | `77ZkNsnUdzE` | Tactikick | 3,210 | 23:58 | 174 | `en` (``/`en`) | Y | COUNTED | Betelgeuse’s Strange Behavior Is Back… What Is Happening to This Giant Star? |
| 110 | 2026-12-18T11:00:38Z | `Vy-JQyWsl6o` | 夜の宇宙案内館 | 120 | 24:16 | 446 | `other` (`ja`/`ja`) | N | EXCLUDED (<1k subs) | 星の光は、なぜ何百年も消えずに地球へ届くのか｜部屋の明かりは一瞬で消えるのに、光が旅を続けられる理由 |
| 111 | 2026-12-18T10:51:13Z | `PkyrSLmS4dQ` | 우주원정대 | 17,800 | 20:56 | 284 | `other` (`ko`/`ko`) | N | EXCLUDED (non-EN) | 오늘 밤 동쪽 하늘의 붉은 별, 또 어두워졌다｜베텔게우스와 숨어 있던 짝별, 망원경이 찍은 실제 사진 |
| 112 | 2026-12-18T08:22:37Z | `pLy8kCSLPag` | Echoes of Cosmos | 21 | 30:45 | 11 | `en` (``/`en`) | N | EXCLUDED (<1k subs) | The Life and Death of Stars: From Stellar Nurseries to Supernovae / Space Documentary |
| 113 | 2026-12-18T06:15:11Z | `dnOvbzBC4k4` | Albazo | 2 | 24:20 | 2 | `en` (``/`en`) | N | EXCLUDED (<1k subs) | Antikythera Computer's Missing Half Finally Rebuilt by Grok AI — Its Findings Could Turn History Ups |
| 114 | 2026-12-18T02:00:03Z | `_EyoHbIrWwk` | Bright Side Сosmic Horror | 16,300 | 51:01 | 2,616 | `en` (``/`en`) | Y | COUNTED | Betelgeuse Is Already DEAD! What Happens When Earth Finally Sees It?! |
| 115 | 2026-12-17T19:28:03Z | `JffnXZ-dggg` | Fexl | 266,000 | 27:08 | 27,253 | `en` (`en-GB`/`en-GB`) | Y | COUNTED (100k+) | Something Really Strange Is Happening to Betelgeuse Again |
| 116 | 2026-12-17T18:00:21Z | `UGMGS0XBXzE` | Астронекс | 1,790 | 43:39 | 294 | `other` (``/`ru`) | N | EXCLUDED (non-EN) | Бетельгейзе: неужели мы нашли её звезду-спутника? |
| 117 | 2026-12-17T15:00:04Z | `gzdu0lGEr6U` | Uzay Tarihi | 27 | 30:43 | 733 | `other` (`tr`/`tr`) | Y | EXCLUDED (<1k subs) | Evrenin En Büyük Yıldızları: Betelgeuse'den Stephenson 2-18'e |
| 118 | 2026-12-17T10:00:10Z | `_neg0lu-B0k` | Голос Космоса | 8,040 | 54:33 | 13,835 | `other` (`ru`/`ru`) | N | EXCLUDED (non-EN) | Мы теперь знаем, как взрывается СУПЕРНОВАЯ |
| 119 | 2026-12-16T19:03:27Z | `VXj-bFtW5S0` | Things With Feynman | 1,090 | 22:23 | 13 | `en` (`en-GB`/`en-GB`) | Y | COUNTED | If Betelgeuse Explodes Tonight: What Happens to Earth? |
| 120 | 2026-12-16T19:00:07Z | `ZxSvkyhSK2g` | Science to Sleep To | 0 | 71:28 | 42 | `en` (`en-US`/`en`) | Y | EXCLUDED (<1k subs) | What If Betelgeuse Exploded Tomorrow (for Sleep) |
| 121 | 2026-12-16T17:15:25Z | `SaAr9kiCbHg` | Viator Noctis | 35 | 145:02 | 158 | `other` (`de`/`de`) | N | EXCLUDED (<1k subs) | Beteigeuze: Warum dieser Stern bald explodiert / Doku zum Einschlafen (keine Werbung in der Mitte) |
| 122 | 2026-12-16T14:09:40Z | `qBxwSLQjgQ8` | ชีวิตสดใสกับความน่าขนลุกของจักรวาล | 27,300 | 50:04 | 2,673 | `other` (``/`th`) | N | EXCLUDED (non-EN) | นักดาราศาสตร์พบเบเทลจุสกำลังกินดาวคู่หู—เตรียมเรอครั้งใหญ่ |
| 123 | 2026-12-16T12:45:13Z | `_AJK_LsGeOI` | Тайны Вселенной | 6,230 | 37:13 | 1,921 | `other` (``/`ru`) | N | EXCLUDED (non-EN) | Что бы НА САМОМ ДЕЛЕ произошло, если бы вы попытались долететь до Бетельгейзе? |
| 124 | 2026-12-16T10:27:28Z | `b75oz9gdftY` | El Universo Oculto | 22,900 | 24:40 | 6 | `other` (`es`/`es`) | Y | EXCLUDED (non-EN) | Betelgeuse va a estallar: la supernova que verás a simple vista #Betelgeuse #Supernova |
| 125 | 2026-12-16T10:05:30Z | `EnMTFDhexxI` | 本音で語る宇宙博士 | 5,680 | 38:44 | 75,712 | `other` (`ja`/`ja`) | N | EXCLUDED (non-EN) | 【異常】ベテルギウスはいつ爆発する？最新観測で覆った100年の誤解 |

**Privacy note (Chief, 23 Dec):** video descriptions were removed from the raw file, because one held a creator's email address. Nothing in the count uses them. The sha256 above is the cleaned file's.
