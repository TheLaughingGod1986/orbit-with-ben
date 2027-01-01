# WW2:035 USS *Texas* — Approved Tightening (`v03`), Verification & Independent Blind Script Read (`J7772`)

- **Job:** `J7772` (Field Order History / `ww2`, stage `script`)
- **Worker:** `macbook` (MacBook worker; Chief ruling by `codex`, `2027-01-01`, thread `8291193771`)
- **Date:** `2027-01-01`
- **Scope & Authority:** Authorised revision (`F1–F6` exact application + `SCRIPT.md` / `SOURCES.md` Section 6 alignment) and independent blind second-opinion read only. **NOT LOCKED. No VO recorded, no merge, no spend (`GBP 0`).**
- **Published Reviewable Candidate (WW2):**
  - **PR:** `TheLaughingGod1986/ww2-channel` PR **#880** (`macbook/J7772`, built directly on WW2 PR `#872` head `4304ec8127786f7c963835d04c05f0ba1a36caa1`)
  - **Head Commit:** `6a53deedcbd7f23a104c9f9aaba4c9cf12d5309e`
  - **Candidate Narration:** `02_Video-Projects/035_USS-Texas-At-Cherbourg/01_Script/NARRATION_v03.txt`
  - **Exact `v03` SHA-256:** `613d75621cb3f61867bc7f8d82a0c1018b408764fc83bfd411efbd51051b7365`
  - **Base `v02` SHA-256 (unchanged):** `a3a7316e7bccdff8ee635307b98aa6c319a074fbaffd784585a2f3f0a2909d9b`
  - **Base `v01` SHA-256 (unchanged):** `86491bc7dfd3e12501b44815fc2f79e37f30fec1d572a300bb9964548f560de3`
- **Blind Read Artifacts (this OWB PR):**
  - `jobs/reviews/J7772/BLIND_INPUT.md` — SHA-256 `cc2cdc5fbc821370542aaa6586687e70fea92684dadc24a4e20c33e193f4f47c` (`17,802` bytes)
  - `jobs/reviews/J7772/BLIND_OUTPUT.md` — SHA-256 `1cfc2eb48b66442f0ffafd14702da7d696e74030ba4cd2a4f9738f8274ca472c` (`6,812` bytes)

---

## 1. Exact `v02` -> `v03` Diff & Counts Verification (`F1–F6` Only, Zero New Facts)

Every replacement and cut from OWB PR `#2529` (`5e323b333f9a6c9033ab444e32e85d8d6f4f93a7`, `jobs/reviews/J7753/REVIEW.md`) was applied verbatim to `NARRATION_v02.txt` (WW2 PR `#872` commit `4304ec81`). Direct `diff -u` confirms **zero other lines changed** and **zero new facts added**:

- **`F1` (`v02 L001`):** `-6` words (`22 -> 16`); `USS Texas` now lands at words `10–11` (`0:04.4` `@150 wpm`).
- **`F2` (`v02 L017`):** `-21` words (`52 -> 31`); tight single-sentence epistemic note preserving `J7752` P09 exact scope.
- **`F3` (`v02 L025, L027, L029, L031 CUT, L033`):** `-51` words net; removes Pointe du Barfleur empty-target detour and folds `L031` onto Spear's `0915` General Quarters watch.
- **`F4` (`v02 L053`):** `-15` words (`52 -> 37`); removes repeated `"two-gun salvos"`, preserves `"protected shore forts"`.
- **`F5` (`v02 L067, L069 CUT`):** `-30` words net (`+3` on `L067`, `-33` on `L069` CUT); impact arrives uninterrupted at `1316`, while `1308`/`1310`/`1316`/`1318` watch-log variance is preserved in `SCRIPT.md` and `SOURCES.md` §2 & §6C.
- **`F6` (`v02 L101, L133, L135 CUT`):** `-36` words net (`+7` on `L101` putting Spear immediately back on the wrecked bridge; `+10` on `L133` merging `206` shells & casemate damage unknown; `-51` on `L135` CUT removing afternoon log sag).

### Measured Actuals vs `J7753` Prediction

| Metric | `NARRATION_v02.txt` | `J7753` Predicted `v03` | **Measured `NARRATION_v03.txt`** | Budget / Gate |
|---|---:|---:|---:|---|
| **Words (whitespace)** | `2,995` | `2,836` | **`2,836`** (`-159`, exact match) | `2,600–3,000` (`J7751`) — **PASS** |
| **Characters (stripped)** | `17,510` | `16,635` | **`16,635`** (`-875`, exact match) | `<= 19,500` / `<= 21,000` — **PASS** |
| **Characters (raw / non-newline)** | `17,511` / `17,310` | `16,636` / — | **`16,636`** / **`16,441`** (`16,672` UTF-8 bytes) | Clean headroom |
| **Paragraphs / Lines** | `101` / `201` | — | **`98`** / **`195`** | — |
| **`scripts/script_score.py`** | `6/6` (`37`, `17`, `15.3`) | `6/6` (`37`, `18`, `15.8`) | **`6/6`** (`people 37`, `long words 18`, `sentence 15.8`) | Exact match |
| **Estimated runtime** | `19:58` `@150` / `21:23` `@140` | `18:54` `@150` / `20:15` `@140` | **`18:54.4`** `@150` / **`20:15.4`** `@140` / **`21:00.4`** `@135` / **`21:48.9`** `@130` | `18–25 min` (`FORMULA.md`) — **PASS** |

---

## 2. Timing Verification & Slower-Delivery Flag (`L007` Locked Question)

| Checkpoint (`NARRATION_v03.txt`) | Words | % | `@150 wpm` | `@140 wpm` | `@135 wpm` | `@130 wpm` | Gate / Flag |
|---|---:|---:|---:|---:|---:|---:|---|
| `"USS Texas"` spoken (`L001`) | `10–11` | `0.4%` | `0:04.4` | `0:04.7` | `0:04.9` | `0:05.1` | **PASS** (`<= 25` words / `<= 0:10` at all speeds) |
| Shell bursts beneath bridge (`L003`) | `17–45` | `0.6–1.6%` | `0:06.4–0:18.0` | `0:06.9–0:19.3` | `0:07.1–0:20.0` | `0:07.4–0:20.8` | **PASS** (concrete moment `<= 0:30` at all speeds) |
| Floor blows 4 ft up / 11 hit (`L005`) | `46–82` | `1.6–2.9%` | `0:18.0–0:32.8` | `0:19.3–0:35.1` | `0:20.0–0:36.4` | `0:20.8–0:37.8` | Concrete impact beat complete |
| **Title echo + Locked Question (`L007`)** | `83–109` *(Q: `93–109`)* | `2.9–3.8%` | **Onset `0:36.8`, End `0:43.6`** | **Onset `0:39.4`, End `0:46.7`** | **Onset `0:40.9`, End `0:48.4`** | **Onset `0:42.5`, End `0:50.3`** | **FLAG — see below** |
| In Spear's seat (`L009` intro / `L011` watch) | `110–122` | `3.8–4.3%` | `0:43.6–0:48.8` | `0:46.7–0:52.3` | `0:48.4–0:54.2` | `0:50.3–0:56.3` | **PASS** (`<= 1:00` at all speeds) |
| First enemy fire `1229` (`L033`) | `547–552` | `19.3–19.5%` | `3:38.4` | `3:54.0` | `4:02.7` | `4:12.0` | `30 s` earlier than `v02` `@150` |
| `1316` Hit (`L065`) | `997–1,005` | `35.1–35.4%` | `6:38.4` | `7:06.9` | `7:22.7` | `7:39.7` | `37 s` earlier & uninterrupted |
| Second question opens (`L113`) | `1,585–1,629` | `55.9–57.4%` | `10:33.6–10:51.6` | `11:18.9–11:38.1` | `11:44.0–12:04.0` | `12:11.1–12:31.8` | Opens before Answer Pt 1 (`L115`) |
| Payoff #1: `1447` live 240 mm shell (`L135–L143`) | `1,840–2,008` | `64.8–70.8%` | `12:15.6–13:23.2` | `13:08.1–14:20.6` | `13:37.3–14:52.4` | `14:08.8–15:26.8` | Plant #1 paid off cleanly |
| **Last answer (`1517` phone conn `L161`, `Q08` `L165`, explicit `L167`)** | `2,178–2,280` | **`76.8–80.4%`** | `14:30.8–15:12.0` | `15:33.0–16:17.1` | `16:07.6–16:53.3` | `16:44.8–17:32.3` | **PASS** (squarely in `75%–87%`) |
| End screen (`L195`, `34` words) | `2,803–2,836` | `98.8–100.0%` | `13.6 s` | `14.6 s` | `15.1 s` | `15.7 s` | Fits `10–15 s` end-screen window (`@140–150`) |

- **Slower-Delivery Flag (`L007` vs `0:45` rule):**
  - Question **onset** (`"With"`, word `93`, after `92` words) stays inside `0:45` at every plausible narrator pace down to **`123 wpm`** (`0:36.8` `@150`, `0:39.4` `@140`, `0:40.9` `@135`, `0:42.5` `@130`).
  - Question **completion** (`"out?"`, word `109`) clears `0:45` at `150 wpm` (`0:43.6`), but **crosses `0:45` below `145.3 wpm`**: `+1.7 s` at `140 wpm` (`0:46.7`), `+3.4 s` at `135 wpm` (`0:48.4`), and `+5.3 s` at `130 wpm` (`0:50.3`).
  - **Action for Chief / VO gate:** If the `0:45` gate is enforced on question *onset* (matching the `033 P-40` `LOCK_v03.md` convention), `v03` clears with margin; if enforced on *completion* at `135–140 wpm`, either trim ~`10` words in `L003–L007` before lock or measure actual onset/completion directly in the VO check and flag if late.

---

## 3. First 300 / First 1,200 Words, `SCRIPT.md` & `SOURCES.md` Alignment, and Rule-6 Beat Audit

- **First 300 words (`L001–L021` mid-paragraph, `0:00–2:00` `@150 wpm`):** Ends at `"...with only thin plating beneath their feet. Directly under those floor"`. Zero technical spec list (no tonnage, length, boilers, armour thickness, or gun tables). Every early number is tied to human stakes (`25 June 1944`, `just after one o'clock`, `three sections`, `four feet up`, `eleven men`, `eight` to `four`). Note: the blind reader below still flagged `L011` (watch hours/officer roll call) and `L017` (30-word source disclosure) as early friction points inside the first 300 words.
- **First 1,200 words (`L001–L085`, `0:00–8:00` `@150 wpm`):** Ends inside the `1316` blast right after Baker's `Q02` (`"Ship Control from the bridge immediately ceased to exist..."`). First enemy fire (`1229`) arrives at word `547` (`3:38` `@150`) and the `1316` hit arrives uninterrupted at word `997` (`6:38` `@150`). No figure runs and no Pointe du Barfleur detour.
- **Rule-6 source/diagram per beat (`SCRIPT.md`):** Verified programmatically across all **`27 / 27`** beats (`Ch. 1` through `Ch. 7`): every beat cites verified Rule-5 archive photos (`#1`–`#54`), verified US Navy RG 428 reels (`F1`–`F5`/`F7`), or planned code drawings (`D1`–`D5`), paired with exact primary source rows (`S1`–`S5`, `S7`, `END-012`). First `60 s` uses full-bleed archive photographs only; non-*Texas* context photos carry explicit honesty notes.
- **`SCRIPT.md` & `SOURCES.md` Section 6 alignment (`J7752` + `F1–F6`):**
  - Synced all 8 stale items flagged in `J7753` Section 6 and all 33 `J7752` factual corrections (`11` hit by `1316` shell; Cabanillas/talkers not placed beside Spear on bridge; dropped `"narrow slits"`, `"concrete"`, `"O'Brien's smoke"`, `"nine minutes"`, `"gun tower"`, `"Ens."` before Sturdevant, `"no handbook"`, `"underway north"`, `"to rebuild her bridge"`; shell wedged first to inspect, then taken **ashore** to steam out explosive; removed Bryant portrait cue `#2` from Beat 3.1 where `F3` trimmed his spoken mention).
  - **Source uncertainties explicitly preserved** in both `SCRIPT.md` (Pre-handoff audit §5 + Table B) and `SOURCES.md` (§2 + new §6C): `1308`/`1310`/`1316`/`1318` Hit #1 watch-log variance, `280 mm AP` vs `240 mm`/`8 in.` Hit #1 caliber variance, unknown exact time of Hit #2 (`240 mm` dud), unknown exact German casemate damage, undated/unlocated own-gun concussions (`Underwood`, `Barek`), `0330`/`0340` departure variance, `206`/`208` round count, and omitted Sturdevant rank.
- **WW2 PR privacy check (`scripts/pr_checks.py`):** **`clean: 7 files, privacy scan clean`** on PR `#880` head `6a53deed`.

---

## 4. Independent Blind Script Read (Second Opinion)

### Isolation & Reader Provenance
- **Claude Code check (MacBook):** Attempted `claude -p --no-session-persistence --tools ""` first; `claude` exited `1` with `Failed to authenticate: this login reached its time limit and cannot be renewed` (MacBook worker never signs in).
- **Eligible fresh reader used:** **Codex (`codex exec -m gpt-6-astra`, `codex-cli 0.178.0`)** — independent of both the `J7751` script writer (`macbook` / Gemini) and the `J7753` first marker (`gemini`).
- **Strict blind isolation verified:** Executed in an empty working directory (`/tmp/j7772_blind_cwd`) with `--ephemeral --ignore-user-config --ignore-rules --sandbox read-only --skip-git-repo-check --json` (thread `01a2d328-8339-76b0-a7b0-f2e15f393819`). Event log verified **`0` tool calls / `0` file reads**.
- **Blind input (`jobs/reviews/J7772/BLIND_INPUT.md`, SHA-256 `cc2cdc5f...`):** Contained **ONLY** the tired-viewer blind prompt, the exact title (`USS Texas: What It Was Like When the Shell Hit`), and the verbatim text of `NARRATION_v03.txt` (`613d7562...`). Zero job IDs, zero film numbers, zero prior marks, zero `F1–F6` notes, zero channel rules.
- **Blind output (`jobs/reviews/J7772/BLIND_OUTPUT.md`, SHA-256 `1cfc2eb4...`):** Saved completely verbatim.

### Summary of Blind Read Result
- **Desire to keep watching:** **`6 / 10`**
  - **IMPORTANT (`scorecard/README.md` second-opinion rule):** `6/10` sits **2.75 points below** `J7753`'s `7/8` (`8.75/10` equivalent). Under `05_Analytics/scorecard/README.md` (*"Where it is 2 or more below ours, trust the lower one and look for the fix it names"*), Chief must weigh these findings explicitly before deciding whether to lock `v03` or run one bounded tightening pass (`v04`).
- **Leave lines identified:**
  - **First attention drop:** `L011` — *"Spear was Officer of the Deck, on watch from eight that morning through the fight until four o'clock."* (emergency stops for shift hours and officer roll call).
  - **Primary swipe-off line:** `L017` — *"Where Spear was not in the room—inside the fire control tower, below decks, or after his watch ended at four—Baker, Cabanillas, and their fellow officers' Navy records carry the story."* (feels like a research methodology disclaimer while viewer waits to learn how they steer).
  - **Secondary drags:** `L025` (*"Hours earlier, at three forty..."* — another rewind reset after intros + ship layout), turret-collision mechanical aftermath (`L059`), `L107–L113` recap right before the answer, and `L167–L169` (*"That is how they kept USS Texas fighting..."* — reads as a false ending before casualties, EOD disposal, Devonport, and a second closing recap).
- **Blind Question & Person Check (Chief 1 Jan rule, `scorecard/README.md`):**
  - **Question asked:** `L007` (*"With the bridge wrecked under them, how did they keep the ship fighting, and get her out?"*).
  - **Early partial answer signalled:** `L021` & `L023` (*"Directly under those floor plates sat an armoured room: the conning tower, with thick steel walls, a second wheel, and backup engine controls."* / *"Keep that armoured room in mind. Soon, the whole ship will depend on it."*) — blind reader noted this telegraphs the steering solution early and reduces suspense.
  - **Operational answer:** `L117` (`57.8%–59.6%`, Conning Tower backup wheel) and `L121` (`60.0%–61.1%`, Plotting Room radar shoot).
  - **Full answer:** `L161` (`76.8%–78.5%`, Spear conning by telephone down to the conning tower) — confirms full answer lands inside `75%–87%` even on a strict blind reading.
  - **Person followed:** *"Nobody consistently from start to finish... I felt I was following Texas and her crew collectively, with Spear as an intermittent anchor."* (Independently corroborates `J7753`'s `people = 1/2` `"partly"`.)
- **Blind Reader's 17 Exact Fixes (`BLIND_OUTPUT.md` §4) — Chief Triage Note:**
  - **Fixes conflicting with locked studio/ruling constraints (do NOT adopt blindly):**
    - `#1` rewrites the Chief-locked question wording (`2027-01-01_RULINGS.md`).
    - `#4` cuts the required single epistemic disclosure (`J7751` brief: *"Where they were not there, say so once"* — though moving/shortening it later is a Chief option).
    - `#10` cuts verbatim quote `Q07` (Cabanillas's praise of Spear, Moody, and Eddleman).
    - `#11` cuts the second question (`L113`) which `FORMULA.md` requires before the first answer lands.
    - `#13` & `#17` cut the explicit answer by name (`L167`) and closing title echo (`L191`).
  - **Fixes compatible with all locks if Chief opts for a bounded `v04` pass (zero new facts):**
    - `#2` & `#3`: trim `L011` shift hours/roll call and `L015` duplicate control inventory.
    - `#5` & `#7`: drop the heavy-handed telegraphing lines (*"Keep that armoured room in mind. Soon, the whole ship will depend on it."* and *"Remember that lost paint. It returns at the worst hour of the day."*) so both plants land naturally without spoiling the steering answer early.
    - `#6`: compress `L025–L031` morning rewind further into one tight paragraph so first fire arrives sooner.
    - `#8`, `#12`, `#14`, `#15`, `#16`: tighten Turret 1/2 mechanical aftermath, trim `1451` powder hoist interruption after the live-shell reveal, tighten `L173` tally / `L185–L187` EOD prose, or trim `L189` Devonport transit (note: check `2,600` word floor if cutting heavily — `v03` is `2,836` words, so headroom above `2,600` is `236` words).

---

## 5. Handover to Chief (Ready for Exact-Version Lock Decision)

- **Candidate:** WW2 PR **#880** (`macbook/J7772`, commit `6a53deedcbd7f23a104c9f9aaba4c9cf12d5309e`), `01_Script/NARRATION_v03.txt` SHA-256 `613d75621cb3f61867bc7f8d82a0c1018b408764fc83bfd411efbd51051b7365` (`2,836` words, `16,635` stripped chars, `6/6` `script_score.py`, `SCRIPT.md` & `SOURCES.md` §6 aligned, `pr_checks.py` clean).
- **Blind Second Opinion:** **`6 / 10`** (`codex exec -m gpt-6-astra`, isolated zero-tool ephemeral session; full input/output in `jobs/reviews/J7772/BLIND_INPUT.md` & `BLIND_OUTPUT.md`).
- **Chief Decision Needed (on `J7753`):**
  1. Either **lock `v03` (`613d7562`)** as-is (accepting `10/10` first score, `7/8` script mark, blind full answer at `76.8%`, and `0:45` onset timing with VO pace check for completion), **OR**
  2. Scope one bounded zero-new-facts **`v04`** pass taking the compatible blind fixes (especially removing the `L023`/`L047` telegraphing lines, trimming `L011` roll call / `L025–L031` rewind / `L107` recap / `L145` hoist, and pulling `L007` completion inside `0:45` at `140 wpm`) while keeping all `2027-01-01_RULINGS.md` locks intact.
- **No lock applied, no VO recorded, no PR merged. `GBP 0`.**
