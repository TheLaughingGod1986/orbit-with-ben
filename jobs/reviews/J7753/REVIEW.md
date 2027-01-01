# Independent First Score & Pre-Recording Script Mark — `WW2:035` USS *Texas* (`J7753`)

- **Job:** `J7753` (Field Order History / `ww2`, stage `script`)
- **Marker:** `gemini` (specialist worker, non-writer; script `v01` written by `macbook` in `J7751`; facts audit + 33 wording-only fixes run under `codex` in `J7752`)
- **Date:** `2027-01-01`
- **Target File Marked:** `ww2-channel` PR `#872` (`macbook/J7751`), commit `4304ec8127786f7c963835d04c05f0ba1a36caa1`, `02_Video-Projects/035_USS-Texas-At-Cherbourg/01_Script/NARRATION_v02.txt`
- **Exact File Hash (SHA-256):** `a3a7316e7bccdff8ee635307b98aa6c319a074fbaffd784585a2f3f0a2909d9b`
- **Other Inputs Checked:** `orbit-with-ben` `05_Analytics/scorecard/README.md`, `05_Analytics/scorecard/scores.json` (`WW2:035`), `scripts/scorecard.py`, `scripts/film_score.py`, `ww2` `studio/RULES.md`, `studio/FORMULA.md`, `05_Analytics/search_research/2027-01-01_RULINGS.md`, and PR `#872` `SCRIPT.md`, `SOURCES.md`, `TOPIC_REVIEW.md`, `GEMINI_FACTS_J7752.md`
- **Spend / Actions:** `GBP 0`. No second opinion arranged (Chief arranges the fresh reader and locks the script), no recording, no merge, no edit to `ww2` PR `#872`, `scores.json`, or `film_scores.json`.

---

## 1. Exact Counts on `NARRATION_v02.txt`

| Metric | Value | Gate / Budget |
|---|---:|---|
| **Words** | **`2,995`** | `2,600–3,000` (`J7751` target — 5 words below ceiling) |
| **Characters (stripped)** | **`17,510`** | `<= 19,500` (`J7751`) / `<= 21,000` (`RULES.md` §9) |
| **Characters (raw / non-newline)** | `17,511` / `17,310` | Clean headroom (`~2,000` under `19,500`) |
| **Paragraphs / Lines** | `101` / `201` | — |
| **Estimated runtime** | **`19:58`** `@150 wpm` / **`21:23`** `@140 wpm` | `18–25 min` (`FORMULA.md`) |
| **`scripts/script_score.py`** | **`6/6`** (`people 37`, `long words 17`, `sentence 15.3`) | Counts only |

---

## 2. First Score: **`10 / 10`** (**PASS** — needs `>= 8`, with `>= 5` topic points)

| Component | Points | Basis (`scores.json` `WW2:035`, `2027-01-01_RULINGS.md`, `TOPIC_REVIEW.md`) |
|---|---:|---|
| **Topic (`scores.json`)** | **`6 / 6`** | `scripts/scorecard.py` prints `WW2:035 6/6 pass`: phrase `'uss texas'` `45,745`/mo (`>= 10k` -> `2/2`; note museum repair makes this a ceiling), competition `50` (`<= 50` -> `2/2`), busy lane `0.7`/day from 1k+ channels with `bigChannel: false` (`<= 3` -> `2/2`), gap `6` weak (`>= 3`, PASS), US keyword research (`>= 3k/mo`), `promise.ok: true` (*"one ship, told by the officers on her bridge in the reports they wrote that week"*). |
| **Title (`46` chars)** | **`2 / 2`** | **`USS Texas: What It Was Like When the Shell Hit`** — `titlePlain: true` (`1/1`: starts with exact searched name `USS Texas`, uses February `"What It Was Like…"` promise, states plainly what the film covers, `<= 50` chars, avoids saturated `"flooded herself"` and `"dud shell"` lanes, 0 live videos on this hook); `titleHook: true` (`1/1`: visceral turn hook `"When the Shell Hit"` puts the viewer aboard at impact). |
| **Thumbnail idea** | **`2 / 2`** | Lead idea (`TOPIC_REVIEW.md` / `SCRIPT.md`): close-crop of verified US Federal PD `#21` **`80-G-244210`** (`6118×4940`, shell exploding beside USS *Texas* off Cherbourg, `25 June 1944`; or NARA `Enclosure (D)` wrecked Pilot House / bridge crew still at harvest), normal/bright grade, solid dark top band **`BRIDGE GONE`** (`2` words, statement matching statement title, `<= 1` arrow). `thumbReads: true` (`1/1`: single real photo + 2-word dark band, clean at 168 px, Rule 13 clean); `thumbSameStory: true` (`1/1`: tells the exact title moment in fresh non-repeating words without mismatching a question onto a statement title). |
| **Total First Score** | **`10 / 10`** | **PASS.** *(Harvest note: when NARA `Enclosure (D)` wrecked-bridge / crew stills are pulled, test one beside `80-G-244210` so the final cover also competes on `FORMULA.md`'s person-in-the-place / inside-view framing if readable at 168 px.)* |

---

## 3. Script Mark: **`7 / 8`**, no `0` (**PASS** — needs `>= 6/8` and no `0`)

Measured strictly against `orbit-with-ben` `scripts/film_score.py` and `05_Analytics/scorecard/README.md` on `NARRATION_v02.txt` (`2,995` words; `1,198 s` `@150 wpm` / `1,283 s` `@140 wpm`):

| Check | Points | Measured (`NARRATION_v02.txt`) | Rationale |
|---|---:|---|---|
| **Opening (`opening`)** | **`2 / 2`** | `storyStarts = 0 s` (`L001`), `answerGivenAway = false`. `USS Texas` spoken at word `15` (`~0:06`), hit on `L003–L005` (`0:08–0:35`), title echoed and locked question asked at `L007` (`0:35–0:46` `@150` / `0:37–0:49` `@140`). Planned `firstLook`: `#21 80-G-244210` at `0:00` (`<= 0:03`), name spoken at `~0:06` (`<= 0:10`). | Concrete dated moment from second 0; visceral steel-floor blast by `0:35`; zero spoiling of Conning Tower, Plotting Room, telephone conn, or dud shell. (`F1` trims 6 words on `L001` so `L007` finishes inside `0:45` at `150 wpm`.) |
| **Question held (`question`)** | **`2 / 2`** | `questionAsked = true` (`L007`: *"With the bridge wrecked under them, how did they keep the ship fighting, and get her out?"*). Second question opens at `L117` (`56.8%–58.3%`, `11:20–11:38` `@150`) **before** Part 1 (`keep fighting`) lands at `L119–L131` (`58.3%–62.9%`). Full answer (`"get her out"` via `1455` flank-speed record `L157–L159` `74.3%–76.3%` + `1517` Spear telephone conn `L165–L171` `77.6%–80.8%` + explicit answer by name `L173` **`80.8%–81.4%`**, `16:07–16:15` `@150` / `17:16–17:25` `@140`). | `answeredAt / length = 80.8% >= 75%` (`2/2`), squarely inside `FORMULA.md`'s `75%–87%` window. Both halves of the opening question stay alive across the middle act, and the script stops cleanly at Devonport (`L195`) with no tour of later battles. |
| **Someone to follow (`people`)** | **`1 / 2`** | `followed = "partly"`. Lead carrier **Lt. Cdr. Louis Spear** is promised at `L009` (`0:46`) and vivid through `L023` (`2:49`), then vanishes for **`3.9 min`** (`L029` `17%` -> `L069` `37%`, where he appears only as a clock citation), vanishes through the entire `1316` hit (`L069–L103`, **`2.5 min`**), reappears briefly at `L103–L105` (`49%–52%`), vanishes again for **`4.9 min`** (`L105–L159`, `51%–75%`), returns at `L165–L181` (`78%–86%`), and gives way to **Sturdevant & Ford** (`L185–L195`). | USS *Texas* and her crew stay on-mission throughout (keeping this solidly above `0`), and Baker is cited across the film (`15` lines), mostly as an after-action report writer. Because `21` of `101` paragraphs open with deck-log clock stamps (`At three forty...`, `At nine fifteen...`, `At two sixteen...`) while Spear disappears for 4- and 5-minute blocks, the human throughline is **partly** held (`1/2`), not `all through` (`2/2`). |
| **Planted and paid off (`payoff`)** | **`2 / 2`** | `2` genuine early plants, both paid off late: **(1) Armoured Conning Tower under thin bridge floor** planted at `L019–L023` (`10.4%–14.1%`, `2:04–2:49`) -> pays off at `L119–L129` (`58.3%–62.7%`) and `L165–L175` (`77.6%–83.3%`, phone conn down to Conning Tower); **(2) `1234` `"no damage other than considerable lost paint"` near miss** planted at `L041–L049` (`23.0%–27.2%`, `4:35–5:26`) -> pays off at `L141–L149` (`66.7%–72.4%`, live `240 mm` shell in Room No. 4) and resolves at `L183–L193` (`87.7%–95.9%`, striker already against primer). | Both payoffs are organic, surprising, primary-source verified, and directly tied to the central survival stakes. |
| **Total Script Mark** | **`7 / 8`** | **PASS (`>= 6/8`, no `0`).** | Passes the recording floor on `v02` as-is; applying the six zero-new-facts tightening fixes `F1`–`F6` below removes the main phone-swipe cliffs and trims `v02` from `2,995` to `2,836` words (`16,635` stripped chars). |

### Ruling & Policy Compliance Check (`2027-01-01_RULINGS.md` & `studio/FORMULA.md`)
- **Eddleman restriction (`S6`):** Clean. Zero quotes or paraphrases from his 2014 `CC BY-NC-ND 4.0` interview; named solely via Cdr. Cabanillas's PD Battle Report (`L103–L105`) and explicitly noted uninjured.
- **Christensen death time:** Clean (`L181`, `16:35`, not at once on the bridge).
- **Unexploded shell held late:** Clean (`L141–L149`, `66.7%–72.4%`, resolved `L183–L193`).
- **No `"flooded herself"` / no later-war tour / no spec run in first 3 minutes / no repeated cautions / standard end screen (`L199` family question + `L201` `012 Liberty Ships`, `34` words = `13.6 s` `@150` / `14.6 s` `@140`):** All clean.

---

## 4. Tired-Stranger-With-a-Phone Read: Where I Would Leave

- **Primary leave line:** **`L029`** (`3:26` `@150 wpm` / `3:41` `@140 wpm`, `17.3%`):
  > *"At nine fifteen, Spear sent the crew to General Quarters. Off Pointe du Barfleur, planes checked her first two targets and saw no life at the first, and only dead German soldiers at the second."*
  - **Why I swipe off here:** At `0:08–0:35` you promised a steel floor blowing four feet up under the crew's boots, and at `0:46–1:43` you put me beside Spear with water breaking over the bridge. Then **`L017`** (`1:43`) slams the brakes for 52 words of source-methodology disclaimer (*"What we know of this battle comes from..."*). Then **`L025`** (`2:49`) rewinds 9.5 hours to 3:40 AM in Portland and reads a roll call of two admirals (`Bryant`, `Deyo`), four other ships, Seventh Corps, cancelled orders, and then at **`L029`** (`3:26`) two empty targets off Pointe du Barfleur where nothing happens. Three and a half minutes into the film, not a single shot has been fired and Spear has already faded out. A tired viewer on a phone assumes this is a slow chronological textbook and leaves.
- **Secondary drag / cliff lines:**
  1. **`L017` (`1:43`, `8.6%`):** 52-word archival-sources essay note right inside the opening bridge scene.
  2. **`L053` (`5:46`, `28.9%`):** Dense tactical-log summary (*"At twelve thirty-eight, Texas steadied north... Her aft turrets, Four and Five..."*) that repeats `"two-gun salvos"` twice in two sentences.
  3. **`L069` (`7:17`, `36.6%`) — sharpest single momentum kill:** Immediately after the Act-1 payoff line **`L067`** (*"Two minutes later, the shell hit."*), **`L069`** freezes the explosion mid-air for a 33-word watch-log discrepancy footnote (*"Spear logged one ten, and Cabanillas wrote about one eighteen. Baker's full report fixes it at one sixteen."*). That belongs in `SOURCES.md`/provenance, never right on top of the shell impact.
  4. **`L135` (`12:46`, `64.0%`):** Afternoon deck-log filler (`Around one forty... At two sixteen... At two twenty-seven...`) that summarises `"Across the day, Texas fired two hundred and six fourteen-inch shells... some shore guns fired to the end"` *before* the `14:47` live-shell reveal, deflating the climax right in `FORMULA.md`'s minute 8–13 sag zone.

---

## 5. Exact Line-by-Line Fixes (`F1`–`F6`, Zero New Facts)

Every fix below uses **only** facts already verified in `NARRATION_v02.txt` and `GEMINI_FACTS_J7752.md` (zero new facts, dates, names, causes, or motives — so applying them verbatim requires only a diff check, not a fresh facts check, per `scorecard/README.md` 31 Dec rule).

### `F1` — `L001` (Tighten opening by 6 words so `USS Texas` lands at word `11` / `0:04` and `L007` question finishes at `0:43` `<= 0:45`)
- **Current `L001` (`22` words):**
  `Sunday, the twenty-fifth of June, 1944. Off the French coast east of Cherbourg, the battleship USS Texas steams into heavy German shellfire.`
- **New `L001` (`16` words, `-6`):**
  `Sunday, June twenty-fifth, 1944. East of Cherbourg, the battleship USS Texas steams into heavy German shellfire.`

### `F2` — `L017` (Cut the 52-word source-methodology speed bump down to one tight 31-word sentence; preserves J7752 P09 exact scope)
- **Current `L017` (`52` words):**
  `What we know of this battle comes from what Spear, Baker, Cabanillas, and their fellow officers wrote in the Navy's reports, deck log, and war diary. Where Spear was not in the room—inside the fire control tower, below decks, or after his watch ended at four—the other officers' records carry the story.`
- **New `L017` (`31` words, `-21`):**
  `Where Spear was not in the room—inside the fire control tower, below decks, or after his watch ended at four—Baker, Cabanillas, and their fellow officers' Navy records carry the story.`

### `F3` — `L025`, `L027`, `L029`, `L031`, `L033` (Fix primary leave zone `L029`: cut the Pointe du Barfleur empty-target detour and compress the 3:40 AM rewind by 51 words so first fire arrives 30 seconds sooner)
- **Current `L025` (`47` words):**
  `At three forty that morning, USS Texas left Portland, England, carrying Rear Admiral Carleton Bryant. Beside her steamed the battleship Arkansas and destroyers Barton, O'Brien, and Laffey. Ashore, Seventh Corps troops were closing on Cherbourg, and Texas was sent to shell German forts on the eastern flank.`
- **New `L025` (`35` words, `-12`):**
  `Hours earlier, at three forty, Texas had left Portland, England, with the battleship Arkansas and destroyers Barton, O'Brien, and Laffey to shell German forts east of Cherbourg for Seventh Corps troops closing in ashore.`
- **Current `L027` (`46` words):**
  `Before they reached France, the orders changed. Troops ashore moved so fast that neither ships nor spotting planes knew the front line. Rear Admiral Morton Deyo cancelled all planned firing. Texas was told not to shoot unless the Army asked, or a German gun fired first.`
- **New `L027` (`42` words, `-4`):**
  `Before they reached France, Rear Admiral Morton Deyo cancelled all planned firing: troops ashore moved so fast that neither ships nor spotting planes knew the front line, and Texas could shoot only if the Army asked or a German gun fired first.`
- **Current `L029` (`35` words):**
  `At nine fifteen, Spear sent the crew to General Quarters. Off Pointe du Barfleur, planes checked her first two targets and saw no life at the first, and only dead German soldiers at the second.`
- **New `L029` (`42` words, `+7`; folds `L031` directly onto Spear's watch):**
  `At nine fifteen, Spear sent the crew to General Quarters. For over two hours, Texas held her fire—and Baker later noted the German batteries seemed to wait too, letting the ships steam inside range of two or more heavy forts.`
- **Current `L031` (`35` words):**
  `Texas held her fire for over two hours. Baker later noted that the German batteries seemed to hold their fire too, waiting until the ships were well inside range of two or more heavy forts.`
- **Action on `L031`:** **`CUT`** (`-35` words; merged into `L029`, dropping the dead Pointe du Barfleur detour).
- **Current `L033` (`36` words):**
  `After eleven, Bryant led the group west down Channel Four behind the sweepers toward Cape Levi. A strong current pushed the sweepers off track and put the group behind schedule as Texas followed at ten knots.`
- **New `L033` (`35` words, `-1`):**
  `After eleven, the group entered Channel Four behind the sweepers, heading west toward Cape Levi. A strong current pushed the sweepers off track and put the group behind schedule as Texas followed at ten knots.`

### `F4` — `L053` (Tighten `12:38` turret-salvo log sentence; removes repeated `"two-gun salvos"`)
- **Current `L053` (`52` words):**
  `At twelve thirty-eight, Texas steadied north and fired back. Her aft turrets, Four and Five, fired mostly two-gun salvos under orders to save shells while swinging hard to dodge bursts. Baker later wrote that knocking out protected shore forts took direct hits, which two-gun salvos from a twisting ship made highly unlikely.`
- **New `L053` (`37` words, `-15`):**
  `At twelve thirty-eight, Texas fired back with her rear turrets, Four and Five—mostly two-gun salvos to save shells while twisting hard to dodge bursts, which Baker noted made direct hits on protected shore forts highly unlikely.`

### `F5` — `L067` & `L069` (Stop freezing the shell impact for a clock-discrepancy footnote; keep `1310`/`1316`/`1318` variance in `SOURCES.md`)
- **Current `L067` (`6` words):**
  `Two minutes later, the shell hit.`
- **New `L067` (`9` words, `+3`):**
  `Two minutes later, at one sixteen, the shell hit.`
- **Current `L069` (`33` words):**
  `In the chaos of the hit, the ship's own logs put the minute slightly apart: Spear logged one ten, and Cabanillas wrote about one eighteen. Baker's full report fixes it at one sixteen.`
- **Action on `L069`:** **`CUT`** (`-33` words; straight from impact on `L067` to the `280 mm AP` shell on `L071`).

### `F6` — `L101`, `L133`, `L135` (Bring Spear back onto the wrecked bridge immediately at `L101`, and cut the afternoon log-entry sag right before the `14:47` live-shell reveal)
- **Current `L101` (`13` words):**
  `Yet the men on the bridge who could still stand did not freeze.`
- **New `L101` (`20` words, `+7`; verified in `S3` p. `-2-` & `S4`):**
  `On that wrecked bridge, Louis Spear was still on his feet—and the men who could stand did not freeze.`
- **Current `L133` (`34` words):**
  `For nearly two more hours, Texas stayed in the fight. Around one forty, enemy fire stopped for over half an hour as she cleared the forts' arc of fire. Texas circled and kept shooting.`
- **New `L133` (`44` words, `+10`; merges `206` shells & single casemate caveat without spoiling `"fired to the end"`):**
  `For nearly two more hours, Texas stayed in the fight—firing two hundred and six fourteen-inch shells across the day. Planes reported direct hits on the casemates, though exact damage remained unknown, and enemy guns kept shooting when she circled back into range.`
- **Current `L135` (`51` words):**
  `At two sixteen, shells fell close from an unseen battery. At two twenty-seven, she checked fire briefly for Arkansas, then resumed. Across the day, Texas fired two hundred and six fourteen-inch shells. Exact damage to the casemates was unknown; planes saw direct hits, yet some shore guns fired to the end.`
- **Action on `L135`:** **`CUT`** (`-51` words; net `-41` words across `L133–L135`).

### Projected `v03` Simulation (Verified by Python on `NARRATION_v02.txt` + `F1`–`F6`)
- **Words:** **`2,836`** (`-159` words; safely mid-band inside `2,600–3,000`).
- **Characters:** **`16,635` stripped** (`16,636` raw; `-875` chars).
- **Runtime:** **`18:54`** `@150 wpm` / **`20:15`** `@140 wpm`.
- **`script_score.py`:** **`6/6`** (`people 37`, `long words 18`, `sentence 15.8`).
- **Key timings (`@150 wpm`):** `L007` locked question `0:32–0:43` (`<= 0:45`); `12:29` first fire `3:38` (`30 s` earlier); `13:16` hit `6:38` (`37 s` earlier, uninterrupted); 2nd question `L117` `55.9%–57.4%`; Payoff #1 dud shell `L141` `64.9%–65.9%`; `15:17` telephone conn + explicit answer `L171–L173` **`79.0%–80.4%`** (`14:56–15:12`, squarely inside `75%–87%`).

---

## 6. Stale `SCRIPT.md` Alignment Note for Chief (from `J7752` `v01` -> `v02`)

`J7752` updated `NARRATION_v02.txt` without touching `SCRIPT.md` or `SOURCES.md` Section 6 on PR `#872`. Before picture/edit lock, sync `SCRIPT.md` to match `v02` (or `v03`):
1. Beat `1.2`: `"thirteen men hit"` -> `"eleven men hit"` (`S1`/`S3`: 11 hit by the 1316 shell, 2 by own-gun concussions).
2. Beat `2.1`: remove implication Cabanillas & talkers stood beside Spear on the Navigation Bridge (`J7752` P06).
3. Beat `2.3`: drop `"narrow slits"` in Fire Control Tower (`J7752` P11).
4. Beats `4.1` & `6.2`: `"concrete forts/casemates"` -> `"protected shore forts / casemates"` (`J7752` P27/P68).
5. Beat `4.3`: `"O'Brien's smoke"` -> `"a smoke screen"` (`J7752` P33).
6. Beat `5.3`: `"nine minutes"` / `"gun tower"` -> `"by 1325"` / `"Fire Control Tower"` (`J7752` P53).
7. Beat `7.1`: drop `"Ens."` before Sturdevant and fix `"explosive steamed out"` so it reflects taking the shell ashore (`J7752` P93/P97).
8. Update `SCRIPT.md` word/char/timing table to final locked narration (`v02` or `v03`).

---

## 7. Handover to Chief

- **First score:** **`10 / 10`** (`6` topic + `2` title + `2` thumbnail idea) — **PASS**.
- **Script mark (`NARRATION_v02.txt`, `2,995` words, `17,510` stripped chars):** **`7 / 8`**, no `0` (`opening 2`, `question 2`, `people 1`, `payoff 2`) — **PASS**.
- **Leave line:** **`L029`** (`3:26` `@150 wpm`), with secondary cliffs at `L017`, `L053`, **`L069`**, and `L135`.
- **Next step for Chief:** Arrange a fresh second-opinion reader (not arranged here per brief), decide whether to apply exact zero-new-facts fixes `F1`–`F6` (`v03`: `2,836` words / `16,635` stripped chars) and sync `SCRIPT.md` on PR `#872`, then lock the script before recording. `GBP 0`.
