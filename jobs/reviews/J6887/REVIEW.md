# J6887 — OWB 033 Uranus (`oASsmqZfWU4`): 2-Day Lane & Hook Check (YouTube Data API)

- **Date / time:** `2026-12-24T08:25Z` (3 days before scheduled air: **Sun 27 December 2026, 18:00 London**)
- **Runner:** Gemini (`gemini`, acting Chief covering; PR left open for Chief review/merge)
- **Method:** Read-only official YouTube Data API via `scripts/topic_wave.py` (never `--write`) + read-only companion 14-day hook and 7-day `viewCount` big-channel check through `topic_wave.Client` and `QuotaLedger`.
- **Quota & safety:** **1,524 / 3,000** daily units used (`2026-12-24` Pacific: 913 for `topic_wave.py` + 611 for companion hook & 7-day `viewCount` check; 1,476 remaining for other 24 Dec lane checks). **GBP 0.** Zero video descriptions saved. Zero public videos opened or played. No YouTube schedule or listing changes made.

---

## Verdict

- **27 December launch lane:** **`unknown`** (NOT green — `topic_wave.py` `rivals` coverage is **incomplete**; per Chief `claude` 23 Dec 19:58Z rule, an incomplete read showing under 6/day and no post-17-Dec 100k+ film is called `unknown`, never `green`).
- **Big channel (100,000+ subs) in last 7 days as of 24 Dec 08:25Z:** **1 confirmed — same 17 Dec film already paid for in J6367:**
  - **`ATK1qeG6HSY`** — *Something BAD Is Happening to Uranus's Core — And NASA Is PANICKING* — **BRIGHT SIDE Series** (**393,000 subs**), 57 min (`3,433 s`), published **`2026-12-17T23:00:20Z`** (age **6.39 days** at read time, 1,096 views).
  - Leaves the 7-day window at **`2026-12-24T23:00:20Z`** (`bigChannelUntil: "2026-12-24"`). At the Sun 27 Dec 18:00 London launch it will be **9.79 days old** (outside the 7-day pre-air window; OWB 033 already moved one week from 20 Dec to 27 Dec for this film in J6367).
  - **0 new English Uranus astronomy longs from 100,000+ channels found on 18–24 Dec** in either the `topic_wave.py` `date` slice or the companion 7-day `viewCount` sweep (though `viewCount` buckets also hit `hasMore=true`).
- **Observed English 1,000+ rivals (hand-filtered):** **2** in the observed 21–24 Dec `topic_wave.py` `order=date` slice (~2.54-day long window, ~1.07-day medium window) = **~0.8/day observed** (not a complete 7-day count).
- **14-day hook check (`'knocked onto its side'`):** **Clear** — **1** exact/near title in 14 days (`4uq69CTG020`, 0 subs, 13 min, 21 Dec; exact-phrase query `hasMore=false`). Broader `'knock*'` + `'side/sideways/over'` variants: **5** titles total (1 long on a 0-sub channel + 4 Shorts, largest 18.3k subs).
- **Action:** **Move nothing now.** PR opened with evidence and `scores.json` `laneChecks` + `hookChecks` update for Chief review. Recommend a fresh confirmation check after `2026-12-24T23:00Z` / on launch morning Sun 27 Dec before 18:00 London.

---

## 1. `scripts/topic_wave.py` Read-Only Run (913 units)

Command:
```bash
python3 scripts/topic_wave.py \
  --topic OWB:033 --phrase "uranus" --phrase "uranus planet" \
  --pattern "uranus" --gap-phrase "uranus facts" \
  --out jobs/reviews/J6887/topic_wave_2026-12-24.json
```

- **Pattern vs row phrase check (Chief 23 Dec 19:58Z):** `OWB:033` row phrase is `"uranus facts"`; `--pattern "uranus"` matches `"uranus facts"` (case-insensitive).
- **Saved files:** `topic_wave_2026-12-24.json` / `.md` (raw read) and `topic_wave_2026-12-24_filtered.json` / `.md` (0-quota `--rescore` with the 8 hand-struck-out rival IDs excluded).
- **Rivals coverage — INCOMPLETE:** All four `order=date` 7-day queries hit the 50-result page cap (`hasMore: true`), plus 1 missing-length astrology row (`BKMLkk3favU`, *The Rhyming Sky*, 1 sub, `0 s`). Total unique `raw.rivals` rows: **156** (`103` `lang=en`, `53` `lang=other`, **`0` `lang=unknown`**).

| Query (`order=date`, after `2026-12-17T08:25Z`) | Duration | Returned | `hasMore` | Observed publish window (UTC) | Span |
|---|---|---:|---|---|---:|
| `"uranus"` | `medium` (4–20 min) | 50 | `true` | `2026-12-23T06:27:16Z` .. `2026-12-24T07:38:21Z` | 1.05 d |
| `"uranus"` | `long` (20+ min) | 50 | `true` | `2026-12-21T22:30:19Z` .. `2026-12-24T08:24:21Z` | 2.41 d |
| `"uranus planet"` | `medium` (4–20 min) | 50 | `true` | `2026-12-23T03:10:50Z` .. `2026-12-24T04:52:15Z` | 1.07 d |
| `"uranus planet"` | `long` (20+ min) | 50 | `true` | `2026-12-21T14:00:11Z` .. `2026-12-24T03:00:06Z` | 2.54 d |

### Hand-filtered English ≥4 min, ≥1,000-sub rivals in `topic_wave.py` (`videos.rivals`, 10 raw rows)

#### Kept on-topic English astronomy longs (2)

| ID | Published (UTC) | Channel | Subs | Length | Views | Title | Notes |
|---|---|---|---:|---:|---:|---|---|
| `Jhmu3N3rLbc` | `2026-12-22T00:37:23Z` | Brain Wire Facts | 1,790 | 138 min | 78 | Why Does Uranus Spin on Its Side? | Direct Uranus astronomy long |
| `e5Bz12hGpY0` | `2026-12-23T21:00:21Z` | Midnight Cosmos | 1,870 | 35 min | 0 | Put This Star Where the Sun Is and Uranus Gets Swallowed | Borderline star-size comparison naming Uranus; conservatively counted |

#### Struck out by hand (8 of 10 `videos.rivals` rows)

| ID | Published (UTC) | Channel | Subs | Length | Title | Reason struck out |
|---|---|---|---:|---:|---|---|
| `LeKMySArt2k` | `2026-12-24T04:15:54Z` | Ezue | 26,000 | 19 min | GLOBAL URANUS NEW BUILD FOR UNLI REGEN AND DAMAGE HACK \| THIS BUILD IS TOTALLY BROKEN - MLBB | Game (Mobile Legends) |
| `oVPHVuBvZ4w` | `2026-12-23T10:49:49Z` | Ezue | 26,000 | 14 min | WHY URANUS IS PERFECT EXP LANE PICK IN SEASON 43! SOLO RANK AUTO WIN STREAK! - MLBB | Game (Mobile Legends) |
| `vILKntHYDaw` | `2026-12-23T13:45:47Z` | Bloodyffx | 1,300 | 13 min | How Uranus Dominates Mythical Glory Lobbies! (Unkillable MID Lane) | Game (Mobile Legends) |
| `dHVFe3UhajY` | `2026-12-24T02:35:49Z` | Gaia Blooming | 5,050 | 9 min | Astro December 24 2026 Sun Inconjunct Uranus Moon Square Saturn Last Day Mercury in Sagittarius | Astrology |
| `SOM_BzakpAo` | `2026-12-23T00:00:29Z` | lifeastrologer | 2,890 | 69 min | When Life Breaks Open: Transits of Uranus, Neptune & Pluto - With Rebekah Hirsch | Astrology |
| `T-ZVTjhCtHs` | `2026-12-22T05:01:10Z` | Dheandra Nicolette | 2,570 | 69 min | BOXCUTTER // What Uranus in Gemini Means for You, Breaking Free From Your Old Identity, and Your Cre | Astrology |
| `5W8QChPAR-g` | `2026-12-23T07:00:37Z` | END Media | 1,360 | 31 min | Lights Out Entertainment presents: Another Night In Uranus | Comedy/pun entertainment, not astronomy |
| `9-FQYrG3yJ0` | `2026-12-22T07:00:30Z` | END Media | 1,360 | 32 min | Lights Out Entertainment presents: One Night On Uranus (A Christmas Special) | Comedy/pun entertainment, not astronomy |

*(All 53 `lang=other` rows in `raw.rivals` — including `mrxx7Bdr_z4` YAKALI TV 243k MLBB game, `95ixYlBezfo` 165k Uzbek finance, `MjlEkfDtvPo` 32.5k Portuguese One Piece, `xheV32rIYr8` 22.9k German astrology — were excluded as non-English and/or off-topic.)*

### Unmatched in-window titles check (Chief 23 Dec 19:58Z)

Every English `onTopic=False` row in `raw.rivals` (`≥4 min`) was checked by hand. Only 3 came from channels with ≥1,000 subscribers, and all 3 are off-topic:
- `nvo5n5ZLWQ8` (`2026-12-22T19:00:28Z`, Insane Curiosity, 670,000 subs, 21 min): *Something Is Very Wrong Inside Neptune* — Neptune, not Uranus.
- `B28iIHhKvOI` (`2026-12-22T20:45:15Z`, World Astrology Report, 123,000 subs, 20 min): *January 2027: The Planet of War Is About to Go Backwards* — Astrology / Mars.
- `UJ5I8OziTjg` (`2026-12-24T02:00:12Z`, Magnetic Space, 12,700 subs, 180 min): *The REAL Time to Reach Every Planet | Solar System Travel Exposed | 4.2 Billion Miles* — all planets, not Uranus-focused.

All other unmatched English titles in `raw.rivals` are on channels under 1,000 subscribers (largest `z8JZHaKMrsw` DeepQuincy1111 at 478 subs).

---

## 2. Companion 7-Day `viewCount` Big-Channel Sweep (408 units)

Because `topic_wave.py`'s `order=date` page 1 stopped at 21–23 Dec, a companion read-only sweep queried `"uranus"` and `"uranus planet"` (`medium` + `long`, `order=viewCount`, `publishedAfter=2026-12-17T08:26:44Z`, saved to `hook_and_7d_big_check_2026-12-24.json`, zero descriptions).

### 100,000+ subscriber channels surfaced in the 7-day window (17–24 Dec)

| ID | Published (UTC) | Age (d) | Channel | Subs | Length | Lang | Title | Ruling |
|---|---|---:|---|---:|---:|---|---|---|
| **`ATK1qeG6HSY`** | **`2026-12-17T23:00:20Z`** | **6.39** | **BRIGHT SIDE Series** | **393,000** | **57 min** | `en` | **Something BAD Is Happening to Uranus's Core — And NASA Is PANICKING** | **ON-TOPIC 100k+ (same 17 Dec film; leaves 7d window `2026-12-24T23:00:20Z`, 9.8 d old at 27 Dec air)** |
| `nvo5n5ZLWQ8` | `2026-12-22T19:00:28Z` | 1.56 | Insane Curiosity | 670,000 | 21 min | `en` | Something Is Very Wrong Inside Neptune | Struck out (Neptune) |
| `m4jhfyQ8rco` | `2026-12-21T11:07:18Z` | 2.89 | The Astrology Podcast | 281,000 | 200 min | `en` | 2027 Year Ahead Astrology Forecast | Struck out (astrology) |
| `LTtvezjGSjo` | `2026-12-19T15:35:24Z` | 4.70 | moshera mansour | 284,000 | 12 min | `en` (mislabelled Arabic) | بعد نحس💥 ... انتقال كوكب اورانوس | Struck out (Arabic + astrology) |
| `aJgKA8iAxPA` | `2026-12-20T18:05:19Z` | 3.60 | Sunny Melon Friends! | 246,000 | 18 min | `en` | We're Melting Uranus in Roblox 🧊 | Struck out (Roblox game) |
| `B28iIHhKvOI` | `2026-12-22T20:45:15Z` | 1.49 | World Astrology Report | 123,000 | 20 min | `en` | January 2027: The Planet of War Is About to Go Backwards | Struck out (astrology) |
| `B50TWX76F34` | `2026-12-19T10:00:27Z` | 4.93 | Serial Sisi Terang | 291,000 | 51 min | `other` | Uranus BUKAN Planet? Temuan NASA... | Struck out (Indonesian) |
| `kN9DsjF8y5k` | `2026-12-19T00:00:33Z` | 5.35 | Genial Serie | 222,000 | 51 min | `other` | ¿Urano NO es un planeta?... | Struck out (Spanish) |
| `i6pfWyCS40U` | `2026-12-20T00:00:37Z` | 4.35 | Séries do Incrível | 146,000 | 51 min | `other` | Urano NÃO é um planeta?... | Struck out (Portuguese) |
| `H_J-FV501KY` | `2026-12-18T12:00:12Z` | 5.85 | Soi Sáng | 4,150,000 | 121 min | `other` | Hành tinh thứ 9 ngoài Sao Diêm Vương... | Struck out (Vietnamese, Planet 9) |
| `ff4gpMaBgaI` | `2026-12-18T04:00:07Z` | 6.19 | Quiz Pintar | 1,380,000 | 15 min | `other` | Seberapa Jago Kamu soal TATA SURYA?... | Struck out (Indonesian quiz) |
| `uWlonmaNzBQ` | `2026-12-18T11:00:33Z` | 5.89 | Prinnie333 Isaria | 300,000 | 20 min | `other` | ✨ เปิดดวงโดยรวมปี 2027... | Struck out (Thai astrology) |
| `0y2oT9tERpY` | `2026-12-18T04:26:24Z` | 6.17 | Diego San Araujo | 246,000 | 286 min | `other` | AO VIVO: Super Zoom na Lua, Saturno, Netuno, Urano... | Struck out (Portuguese livestream) |
| `TRjnF9-L0L8` | `2026-12-17T21:02:36Z` | 6.48 | Curioso Universo | 107,000 | 11 min | `other` | A Foto de Netuno que enganou o Mundo... | Struck out (Portuguese, Neptune) |

No additional on-topic English 1k+ Uranus astronomy longs appeared in the 7-day `viewCount` sweep (all other English ≥1k rows were MLBB Ezue/benedettzeYT, Jan Terri music video, Persona 3 gaming, Proxy Play card game, Sims 4, astrology/tarot, or generic "every planet" lists).

---

## 3. 14-Day Hook Check: `'knocked onto its side'` (203 units)

Queries (`order=date`, `duration=any`, `publishedAfter=2026-12-10T08:26:44Z`, saved to `hook_and_7d_big_check_2026-12-24.json`):
1. `'"knocked onto its side"'` — **7 results total, `hasMore: false` (complete)**
2. `'uranus "onto its side"'` — **50 results, `hasMore: true`** (52 unique rows combined)

### Counts (14 days: 10–24 Dec 2026)

- **Exact / near `'knocked [...] onto its side'` in title:** **1** (well below the ≥5 bar):
  - `4uq69CTG020` (`2026-12-21T17:00:09Z`, Aureonova, **0 subs**, 803 s / 13 min): *Something Knocked Uranus Onto Its Side*
- **All `'knock*'` + `'side/sideways/over'` variants in title:** **5** (only 1 long, 4 Shorts; largest channel 18.3k on a 39 s Short):
  1. `4uq69CTG020` (`2026-12-21T17:00:09Z`, Aureonova, 0 subs, 803 s): *Something Knocked Uranus Onto Its Side*
  2. `nQWkOFYp7H4` (`2026-12-18T17:30:36Z`, ParkerZen, 18,300 subs, 39 s): *Something Knocked Uranus Over… But What? #briancox #science*
  3. `-COpUd6f7Do` (`2026-12-16T00:00:13Z`, laughing planet, 14 subs, 11 s): *Uranus Rolls Sideways — The Planet Knocked on Its Side! #shorts*
  4. `eFAOdB6Qv1g` (`2026-12-12T07:51:45Z`, Deep Space Atlas, 14 subs, 42 s): *Something Knocked an Entire Planet Sideways (97.77° Tilt) #shorts*
  5. `r9hzHvadesU` (`2026-12-10T21:30:13Z`, DeepSpace-X, 180 subs, 85 s): *How a Giant Protoplanet Knocked Uranus Almost Sideways*
- **Broader generic Uranus + `'on/onto its side'` / `'sideways'` titles in the 52-row sample:** **15** (mostly tiny <200-sub Shorts and "What If Earth Tilted Sideways Like Uranus?" comparisons).

**Hook verdict:** `'knocked onto its side'` is **clear** (1 exact/near title in 14 days; no retitle needed).

---

## 4. `scores.json` Update & Verification

- Appended `2026-12-24` `laneChecks` entry to `OWB:033` with `lane: "unknown"`, `busyRealPerDay: null`, `bigChannel: true`, `bigChannelUntil: "2026-12-24"`, `daysBefore: 3`, `source: "topic_wave"`.
- Appended `2026-12-24` `hookChecks` entry for `'knocked onto its side'` (`count14d: 1`).
- Verified zero `"description"` keys and zero email/private-network leaks across all files in `jobs/reviews/J6887/`.
