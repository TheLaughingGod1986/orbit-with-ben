# J6749 rollout step 1: topicResearch settings for the undated Field Order History rows (24 Dec 2026)

No API call. 24 rows: 024 to 029 first, then the 18 other FOH rows with no air date (007, 008, 009, 011, 013, 016,
017, 022 and the ten `idea-*` rows). Settings and offline test: `ww2_topic_patterns.py` in this folder
(`--check` tests, `--apply` writes the rows). Initial draft by `claudecode`; tightened in `J6949` (`gemini`) against
Chief FIX review #8015683402 and all saved API titles in `api_runs/` and `api_runs_2026-12-23/`.

## What the Chief needs to do
Each setting carries `draftedBy: gemini` / `draftedAt: 2026-12-24` and **no `reviewedBy`/`reviewedAt`**, so
`topic_wave.py` and `topic_research.py` refuse to read or write these rows until a reviewer stamps them (checked:
`--topic WW2:024` stops before any API call with "config lacks reviewedBy/reviewedAt"). On PASS, a non-maker Chief
stamps `reviewedBy`/`reviewedAt` and merges PR #2270.

## Confirmed scope rulings (Chief review #8015683402)
- **`WW2:028` (B-17 Ball Turret):** machine-level B-17 matching (`ball turret|\bb[- ]?17(?![0-9])|flying fortress`)
  with its single search phrase `["b-17 ball turret"]`. **`memphis belle` dropped** (1990 movie clips/trailers stay
  off-topic unless the title also names `B-17`, `Flying Fortress`, or `ball turret`).
- **`WW2:029` (Escort Carriers):** Samar / Taffy 3 / Gambier Bay stay excluded; **`\buss casablanca\b` added** so saved
  top-10 gap hit `6WSd0ZJuRHg` (*USS Casablanca - Guide 351*, 289,858v) matches.
- **24 undated FOH rows, gap phrases (`idea-bletchley`, `idea-atlanticwall`) and two-phrase choices (`008`, `007`)**
  kept as confirmed.
- **`017` (Pearl Harbor)** stays `pearl harbou?r`; **`idea-iowa`** keeps the Iowa-class sister ships (Missouri
  surrender videos struck out at step 3).

## J6949 pattern fixes applied (per #8015683402)
1. **`WW2:025` (Hawker Typhoon):** full-pattern `^(?!.*eurofighter).*` guard, plural `typhoons?` everywhere, and
   symmetric before/after WW2/RAF/Tempest/Hawker/Napier/Sabre/Normandy/Panzer/rocket/tank-buster/Falaise context.
   Now matches all 11/11 real Typhoon titles in `api_runs/WW2-025.json` including `r3AicEjUXmU` (274k), `a9Mf8u6J4rI`
   (150k), and `e8siayS_NeE` (104k), while rejecting `RAF Eurofighter Typhoon QRA` and weather typhoons.
2. **`WW2:026` (Japanese Zero):** dropped broad `japan(ese)?.{0,60}zero`; added `a6m\w*`, `\bzeke\b`, `\bakutan\b`,
   adjacent `(?:mitsubishi|japanese|imperial|captured|koga'?s?|super[- ]?|japan'?s) ?zeros?`, plural/possessive
   `zeros?(?:['’]s)?`, symmetric WW2 aviation context (guarding `(?<!street )\bfighters?` and avoiding bare `engine`
   false matches like *Zero Engine Damage* / *Zero Check Engine Light*). Against all 318 unique saved titles in
   `api_runs/WW2-026.json` and `api_runs_2026-12-23/WW2-026*.json`: matches 81/81 genuine WW2 Zero videos (including
   `N979FpIDumA` 642k, `_NyVMr5U-HU` 271k, `Dflf1iFQj3c` 135k) and **0** off-topic rivals (all *Japanese from Zero*,
   *Zero Motivation*, *Zero Chaos*, *Zero Fatalities*, *Zero Engine Damage*, *Zero Tearout*, and *Street Fighter*
   traps rejected).
3. **Plural & variant-suffix fixes:** `WW2:024` `\bp[- ]?39(?![0-9])` (now matches `P-39s`, `P-39N`, `P-39Q-25`),
   `WW2:011` `\bp[- ]?51(?![0-9])` + plural `mustangs?` + symmetric WW2 aviation context, `WW2:028` `\bb[- ]?17(?![0-9])`,
   `WW2:idea-willowrun` `\bb-?24(?![0-9])` in both branches, `WW2:idea-i400` `\bi-?400s?\b`, and `WW2:007` `\babsds?\b`.
4. **`WW2:027` (PBY Catalina):** `\bpby(?:[a-z]|-?\d\w*)?\b`, `\bcanso\b`, plural `catalinas?`, and symmetric
   aviation/WW2 context. Matches saved hits `l9bioK7PAbU` (266k), `AgK1nsxs_WA`, `G2nmEWDqmDg`, `YG4wMZaeLIg`,
   `9NmXw2GyYHU`, `D7T_ju6GgtY`, and `5vRsrpOPxqI` while keeping travel traps excluded.
5. **Remaining undated rows:**
   - `WW2:013` (Ghost Army): removed bare `special troops`; requires `23rd headquarters(?: special troops)?`.
   - `WW2:022` (Yamato): full-pattern `^(?!.*space battleship).*` guard and reverse-order `battleships?.{0,40}\bmusashi\b`.
   - `WW2:008` (Mincemeat): symmetric WW2/Sicily/Hitler/deception/corpse context before and after `mincemeat`.
   - `WW2:009` (Pedestal): added `\bmalta\b.{0,40}\bohio\b`.
   - `WW2:016` (Bulge): added symmetric `\b(?:1944|offensive|ww ?2|wwii|battle)\b.{0,40}\bardennes\b`.
   - `WW2:idea-iowa`: added `battleships?.{0,20}\biowa\b`.
   - `WW2:idea-norden`: optional space `norden (?:bomb ?)?sight`.
   - `WW2:idea-gustav`: added `heavy gustav`.

## Offline regression verification
`ww2_topic_patterns.py --check` tests all 24 rows against the 22 Dec descriptions, the real missed hits and real
off-topic traps from `jobs/reviews/J6749/api_runs/` and `api_runs_2026-12-23/`, and the explicit traps (`Space
Battleship Yamato Guns`, `Special Troops Battalion`, `RAF Eurofighter Typhoon QRA`). Zero API calls, no `--write`,
no merge.

## Quota for step 2
One read: 512 units with one phrase, 920 with two. All 24 rows = 13,104 units; at the 1,500-a-day cap that is two rows
a day (024-029 alone: three days), after that day's lane checks.
