# J7750: WW2 034 TBF Avenger — First Score and Script Mark (v02)

- **Marker:** `gemini` (Gemini Neon High, specialist worker on the Mini; **not** the Chief, **not** the script writer).
- **Date / Spend:** `2027-01-01` · `GBP 0` (no script lock, no narration, no media generation, no `scores.json` / `film_scores.json` edit, no second opinion arranged).
- **Provenance & independence note:** `NARRATION_v01.txt`, `SCRIPT.md`, and `SOURCES.md` §6 were written by `claudecode` (`J7748`, `ww2` PR #871 commit `ac3aa488`). `J7749` was claimed and coordinated by `codex`, which invoked `gemini` via `agy` (`gemini-4-neon-high`) for the independent facts review (`GEMINI_FACTS_CHECK_v01.md` + `GEMINI_FACTS_AMENDMENT_v01.md`) and mechanically applied the 46 exact replacements and 4 cuts to produce `NARRATION_v02.txt` (PR #871 commit `d5e5a0b5`). Under `05_Analytics/scorecard/README.md` (*Small fixes don't start the checks again* and *Independence is by part*), `gemini` did not write this script; this provenance is noted explicitly for the Chief, who will also arrange a fresh second-opinion reader (not `claudecode`, `codex`, or `gemini`) before locking.
- **Script marked:** `ww2` PR #871 (`origin/j7748-034-script-v01`, head `d5e5a0b5bcf99df1c246b566629ce8d922b3b5fb`), `02_Video-Projects/034_TBF-Avenger-At-Midway/01_Script/NARRATION_v02.txt`
  - **SHA-256:** `f3cb35af75dffc727746c13fda84b33f6697757b007538b0281f1f04c02f8188`
  - **Counts:** **2,489 words**, **13,578 newline-stripped characters** (`13,748` `.strip()` characters, `13,749` raw characters, `13,767` raw UTF-8 bytes; `86` paragraphs on lines `1`–`171`). Well within Ben's 21,000-character voice cap. Length is 11 words below the 2,500-word rough guide, which is explicitly permitted by `studio/FORMULA.md` (*"Only where the story fills it: rule 7 still wins, and a 14-minute film that ends well beats a 20-minute one that wanders"*).
  - **Estimated runtime:** **16:35** (`996 s`) at 150 wpm; **17:46** (`1,067 s`) at 140 wpm.
  - **Automated plainness (`scripts/script_score.py`, counts only):** `6/6` (`people 50`, `long words 11`, `sentence 14.1`).
- **Rules & rulings checked:** `orbit-with-ben` `05_Analytics/scorecard/README.md`, `scripts/film_score.py`, `scripts/scorecard.py`, `05_Analytics/scorecard/scores.json`, `ww2` `studio/RULES.md`, `studio/FORMULA.md`, `05_Analytics/search_research/2027-01-01.md`, `05_Analytics/search_research/2027-01-01_RULINGS.md`, `034_TBF-Avenger-At-Midway/{TOPIC_REVIEW.md,03_Picture/ARCHIVE_PROVENANCE.md}`, and PR #871 `01_Script/{NARRATION_v02.txt,SCRIPT.md,J7749_FACTS_HANDOFF.md,GEMINI_FACTS_CHECK_v01.md,GEMINI_FACTS_AMENDMENT_v01.md}`.

---

## Summary Verdict

| Check | Mark | Pass Bar | Status |
|---|---|---|---|
| **First score** (Topic + Title + Thumbnail idea) | **10 / 10** | ≥ 8 / 10, with ≥ 5 topic points | **PASS** (topic 6/6, title 2/2, thumb idea 2/2) |
| **Script mark** (4 checks, pre-recording) | **7 / 8 (no 0)** | ≥ 6 / 8 and no 0 | **PASS** (opening 1, question 2, people 2, payoff 2) |
| **First-look check (words only)** | `TBF Avenger` spoken at words 20–21 (`~0:08` @150 wpm / `~0:09` @140 wpm) | Machine seen ≤ 0:03 (at edit), named ≤ 0:10 | **Words pass** (picture checked at cut) |
| **Second opinion** | Not run (per brief) | Chief arranges fresh reader before lock | **Left for Chief** |

**Parked for the Chief.** Both scores pass cleanly on `NARRATION_v02.txt`, and the narrative spine is strong: one aircraft, two named crewmen followed from the first sentence to the last, five genuine plants paid off late, and zero post-1942 wandering. However, the v01→v02 facts edits left a clear **minute-10 repetition stall** (`L101`–`L103` repeating Earnest's trim-tab move three times in 35 seconds, followed by a second repeat loop across `L113`–`L127`), a **53-word bibliography stall at 1:00** (`L013`, pushing `"Start in the front."` to `1:22`), an **83-word hydraulic-plumbing block at 3:47** (`L041`), and a glaring spoken homophone clash (`"Manning his own 30-caliber tunnel gun... saw that Manning had been hit"` at `L063`). Applying the six exact zero-new-facts fixes (`F1`–`F6`) below trims 188 words (projected `v03`: **2,301 words / 12,545 newline-stripped chars**, ~15:20 @150 wpm / ~16:26 @140 wpm, `6/6` on `script_score.py`), pulls `"Start in the front."` up to **0:59** (lifting **Opening** from `1/2` to `2/2`, projected **8/8**), removes the `L103` drop-off, and preserves every J7749 factual boundary intact.

---

## 1. First Score: 10 / 10 (Topic 6/6 + Title 2/2 + Thumbnail Idea 2/2)

| Part | Points | Evidence & Basis |
|---|---:|---|
| **Topic** (`scores.json` `WW2:034`, `scorecard.py`: `6/6 pass`) | **6 / 6** | Phrase `"tbf avenger"` (`2027-01-01`, Chief `claude` vidIQ US keyword research): **17,710** monthly searches (down 54%, ≥ 10k → **2/2**), competition **36** (≤ 50 → **2/2**), green lane check **0** English longs/day from 1k+ channels in 25 Dec–1 Jan (medium and long) and `bigChannel: false` (**2/2**). Audience: `topMarkets: "none"` (`audience: "unknown"` — per `2027-01-01.md` and `scorecard.py`, vidIQ lists no top countries, which is unknown rather than a fail). Can-rank gap passes (**10 of 10** weak on page one, `need: 3`). One-promise check passes (`promise.ok: true`: *"one aircraft, told by its radioman and its pilot"*). |
| **Title** (`2027-01-01_RULINGS.md` locked) | **2 / 2** | **`TBF Avenger: What It Was Like to Survive Midway`** (`47` chars, ≤ 50). `titlePlain = true` (1): exact searched name `TBF Avenger` first, plainly states what the film is about, fits `FORMULA.md`'s February `"What It Was Like..."` shape, avoids the four live `"Six Took Off / One Came Back"` clones (including `pLs9mRd1fPk` 5 days prior), and obeys the ruling banning `"No Elevator"`. `titleHook = true` (1): concrete survival stake paired directly with the opening 30 seconds (`L001`–`L009`). |
| **Thumbnail idea** (`TOPIC_REVIEW.md` Option A + `ARCHIVE_PROVENANCE.md` #17/#18, idea only) | **2 / 2** | Close-crop of Earnest's actual shot-up **`8-T-1` on Midway (`80-G-11637`, `5566×4174`, #17)** — or close-crop of its shattered dorsal turret (`TBF turret Midway 1942.jpg`, `5595×4455`, #18) if verified readable as an aircraft at 168 px — normal/bright grade, solid dark top band **`STICK WENT LIMP`** (or **`70 HOLES INSIDE`**; 3 words, no `?`, ≤ 1 arrow, Rule 13 clean). `thumbReads = true` (1): single high-res archive aircraft/damage photo + 3 bold high-contrast words read cleanly at 168 px. `thumbSameStory = true` (1): Earnest's real Midway survivor (`#17` is literally frame 0) + `STICK WENT LIMP` (`L007` verbatim quote) tells the exact story of the title and opening 30 seconds. **Caveats for thumbnail build:** (1) never use `"NO ELEVATOR?"` (explicitly banned by `2027-01-01_RULINGS.md`); (2) keep `#17`/`#18` as primary over spare `#2` (`80-G-415477`, Kenneth Bratton on USS *Saratoga* Nov 1943, which is not Midway and not Earnest's crew — the person-in-the-thumbnail test moved to `037` M18 Hellcat); (3) mark the real thumbnail once built. |

---

## 2. Script Mark: 7 / 8, No 0 (Measured on `NARRATION_v02.txt`)

Timings below are calculated from cumulative word counts at **150 wpm** (and **140 wpm** in parentheses) across 2,489 words.

| Check | Mark | Measured Evidence & Reasoning |
|---|---:|---|
| **Opening** | **1 / 2** | Strong cold open: dated concrete moment at `0:00` (`L001`), `TBF Avenger` spoken at words 20–21 (`~0:08` / `~0:09`), all three seats named by `0:26`, crisis and Earnest's quote (`"The stick went limp in my hands..."`) by `0:42`, no answer spoiled (`answerGivenAway = false`), and no spec/figure list in the first three minutes. **Why it loses 1 point:** (1) the locked question (`L009`, `0:42–0:49` / `0:45–0:52`) finishes slightly past `RULES.md` #3's `0:45` promise mark; and (2) **`L013` (`1:00–1:22` / `1:05–1:27`) drops a 53-word bibliography and 2009-blog-hosting block**, delaying `"Start in the front."` (`L015`) and the actual cockpit seat tour (`L017`) to **`1:22` (`1:27`)** — missing `RULES.md` #3 (*"main story by 1:00"*) and `2027-01-01_RULINGS.md` (*"Be in the person's seat by 1:00"*). **Fixed by F1** (pulls `L015` to `0:59`). |
| **Question held** | **2 / 2** | Locked question asked verbatim at `L009` (`4.3%–4.9%`, `0:42–0:49`) and restated at `L119` (`70.2%–70.6%`, `11:38–11:42`). A second question (whether the torpedo dropped) opens at `L089` (`52.3%–53.2%`) before Part 1 of the answer lands. The answer unfolds in three linked stages without spoiling the finish early: (1) trim-tab pull-up over the sea (`L093`–`L103`, `54.3%–61.7%`, leaving navigation and landing unresolved); (2) compass-less sun, Kure Island, and Midway smoke navigation (`L121`–`L131`, `70.6%–77.3%`); (3) **final landing on one wheel after two wave-offs** (`L133`–`L143`, **`77.3%–84.8%`**, `12:50–14:04` / `13:45–15:04`), torpedo confirmation (`L145`, `84.8%–85.9%`), and explicit answer summary (`L147`, **`85.9%–87.5%`**, `14:14–14:31` / `15:15–15:33`). Cleanly ≥ 75% (`film_score.py` → 2/2), followed by a 2-minute coda (`L149`–`L171`) and a clean stop with zero post-1942 tour. |
| **Someone to follow** | **2 / 2** | **`"all through"`**. Bert Earnest (paired with 17-year-old Harry Ferrier inside the exact same aircraft) is followed continuously from `L001` (`0:00`) to `L171` (`16:35`). No cutaway crew biographies, no multi-minute macro-history essays, and every brief mechanical beat (hydraulics, elevator, trim tab) ties straight back to what the plane did to Earnest and Ferrier in their seats. |
| **Planted and paid off** | **2 / 2** | Five distinct plants pay off late (≥ 2 → 2/2), plus the Midway photo bookend (`L011` → `L169`): (1) **Catalina patrol pilots / no navigator** (`L025`, `14.3%`) → compass-less sun return (`L115`–`L125`, `68.0%–73.6%`); (2) **single shared hydraulic system** (`L041`–`L043`, `22.8%–26.6%`) → tail wheel blocking Harry's gun (`L071`–`L077`), open bomb doors on flight home (`L127`), and right wheel stuck retracted (`L133`, `77.3%–80.6%`); (3) **two-dollar bill on the runway** (`L051`, `28.6%`) → still in Earnest's billfold years later (`L171`, `99.0%–100.0%`); (4) **four Army B-26s** (`L055`–`L057`, `31.1%–36.0%`) → two wrecked B-26s on Midway's runway (`L137`–`L141`, `81.6%–84.2%`); (5) **torpedo inside the belly** (`L045`, `L087`–`L089`) → blood-smeared window (`L129`), wave-off guess (`L137`), confirmed gone on the ground (`L145`, `84.8%–85.9%`). *(Only flaw: four heavy-handed teacher signposts at `L025`, `L043`, `L073`, `L089` — cleaned in F2.)* |

---

## 3. Tired-Stranger-on-a-Phone Read: Where I Would Leave

- **Primary leave line: Line 103 (`P52`, `9:59` at 150 wpm / `10:42` at 140 wpm):**
  > `"By Earnest's own account, he had not planned to fly on trim—he was preparing to ditch and rolling in trim as he would for a normal landing, a move Ferrier later called instinctive. That routine saved them."`
  - **Why:** This lands dead inside `FORMULA.md`'s 8-to-12-minute sag window, immediately after the script's best action beat. At `9:36` (`L099`), Earnest says in his own words that he rolled in up elevator trim as in a normal landing and the plane shot up. At `9:47` (`L101`), the narrator pauses to tell me Harry confirmed the plane was heavy on the controls (citing Navy aerodynamic tests) and that Earnest instinctively rolled in elevator trim while preparing to ditch. Then at **`9:59` (`L103`)**, the narrator repeats the exact same point a **third** time in 35 seconds — almost word for word (`"preparing to ditch"`, `"rolling in trim as he would for a normal landing"`, `"a move Ferrier later called instinctive"`). On a phone at minute 10, that triple loop reads like padding or a stalled draft — and if I stay past `L103`, `L113`–`L127` (`10:54–12:28`) immediately hits a second repetition loop (re-stating the hurt radioman 10 seconds after `L111`, `"heavy on the controls"` 60 seconds after `L101`, `"sun sat low in the east"` one sentence after Earnest's quote `"Sun which was still low in the East"`, and `"elevator control shot away and the stick limp for pitch"` for the fourth time).
- **Secondary early danger point: Line 13 (`P07`, `1:00` at 150 wpm / `1:05` at 140 wpm):**
  > `"Years later, both Bert Earnest and Harry Ferrier gave speeches about that morning, and the text of both was posted online in 2009. The Navy also left its own narrative of the battle. Together, those records let us sit inside this aircraft, in each of its three seats, for the flight that followed."`
  - **Why:** Right after the cold-open hook, a tired viewer on a phone gets 22 seconds of bibliography and 2009 website hosting notes before entering the cockpit at `1:22`.
- **Secondary pre-action stall: Line 41 (`P21`, `3:47` at 150 wpm / `4:03` at 140 wpm):**
  > `"There is one more thing back here worth knowing about. Inside the fuselage, forward of the turret, sat the main panel of the aircraft's hydraulic system—holding the fluid reservoir, the pressure valves, and the accumulator that kept the system under pressure..."`
  - **Why:** Almost four minutes in, before dawn on 4 June has even begun (`L047`, `4:31`), an 83-word textbook plumbing list (`fluid reservoir, pressure valves, accumulator`) tests a phone viewer's patience when all the story needs is that one hydraulic system ran the doors, main wheels, and tail wheel.

---

## 4. Named Fixes by Line (Cuts, Moves & Exact Wording Only — Zero New Facts)

Every fix below uses **only facts already verified in `NARRATION_v02.txt` and `GEMINI_FACTS_AMENDMENT_v01.md`**, preserves every J7749 factual boundary (including no `"alone"` on elevator trim, no unverified cable/linkage routing, no `S3`/`S4` restoration, and no `"wartime"` imprint on `S2`), and adds zero new facts. Under `scorecard/README.md`'s small-fix rule, applying `F1`–`F6` verbatim to produce `NARRATION_v03.txt` requires only a diff check, not a new full facts audit.

### F1 — Cut the 1:00 bibliography stall and tighten the opening so the cockpit seat begins by 1:00 (Lines 1, 3, 11, and 13)
*Pulls `"Start in the front."` (`L015`) from `1:22` (`1:27` @140) up to **`0:59`** (`1:03` @140) and trims the locked question end (`L009`) from `0:49` to `0:46` while keeping `TBF Avenger` at `0:07–0:08` and keeping the one-time source attribution cleanly in place.*
- **Line 1 — replace** `"The fourth of June, 1942, a little after seven in the morning. Ensign Bert Earnest is flying a Grumman TBF Avenger, the Navy's new torpedo bomber, low over the Pacific, straight at the Japanese fleet."` **with:**
  > `June fourth, 1942, just after seven in the morning. Ensign Bert Earnest is flying a Grumman TBF Avenger, the Navy's new torpedo bomber, low over the Pacific, straight at the Japanese fleet.`
- **Line 3 — replace** `"Behind him, in a small glass turret, is his gunner, Jay Manning. Below them both, in a cramped tunnel in the belly, is his radioman, Harry Ferrier. Harry is seventeen."` **with:**
  > `Behind him, in a small glass turret, sits his gunner, Jay Manning. Below them, in a cramped belly tunnel, is his seventeen-year-old radioman, Harry Ferrier.`
- **Line 11 — replace** `"This is the aircraft. It was photographed back on Midway after the battle. Six Avengers took off from that island that morning. This is the one that came back."` **with:**
  > `This is the aircraft, photographed on Midway after the battle. Six took off that morning; this one came back.`
- **Line 13 — replace** `"Years later, both Bert Earnest and Harry Ferrier gave speeches about that morning, and the text of both was posted online in 2009. The Navy also left its own narrative of the battle. Together, those records let us sit inside this aircraft, in each of its three seats, for the flight that followed."` **with:**
  > `Earnest and Ferrier both spoke about that morning, and the Navy left its own narrative.`

### F2 — Trim the 83-word hydraulic plumbing jargon and strip the four formulaic rubric signposts (Lines 25, 41, 43, 73, and 89)
*Cuts 54 words of plumbing jargon and teacher-prompting while keeping every plant, payoff, and open question intact.*
- **Line 25 — replace** `"On that flight out, two Catalina patrol pilots flew along as navigators to guide the six Avengers across the sea. On the morning of the fourth of June, Earnest would have no navigator at all. Remember that. It will matter."` **with:**
  > `On that flight out, two Catalina patrol pilots flew along as navigators to guide the six Avengers across the sea. On the morning of the fourth of June, Earnest would have no navigator at all.`
- **Line 41 — replace** `"There is one more thing back here worth knowing about. Inside the fuselage, forward of the turret, sat the main panel of the aircraft's hydraulic system—holding the fluid reservoir, the pressure valves, and the accumulator that kept the system under pressure. Driven by a pump on the engine and directed by valves in the cockpit, that single hydraulic system opened and shut the bomb doors in the belly, raised and lowered the main wheels, and retracted the little tail wheel under the back."` **with:**
  > `Inside the fuselage, forward of the turret, sat the main panel of the aircraft's hydraulic system. Driven by a pump on the engine and directed by valves in the cockpit, that single system opened and shut the bomb doors in the belly, raised and lowered the main wheels, and retracted the little tail wheel under the back.`
- **Line 43 — replace** `"One hydraulic system tied all three together. Keep that system in mind."` **with:**
  > `One hydraulic system tied all three together.`
- **Line 73 — replace** `"Think back to that hydraulic system. When the hydraulics failed, the tail wheel dropped down into the path of Harry's gun, leaving the one man who could still shoot behind them unable to fire."` **with:**
  > `When that shared hydraulic system failed, the tail wheel dropped down into the path of Harry's gun, leaving the one man who could still shoot behind them unable to fire.`
- **Line 89 — replace** `"So here is a second question, and it will stay open for a while. Was the torpedo still in the belly or not?"` **with:**
  > `Was the torpedo still in the belly, or had it gone? Neither man knew.`

### F3 — Fix the spoken `"Manning ... Manning"` homophone clash and drop the lingering `"wartime"` label on `S2` (Lines 57 and 63)
*Prevents a confusing spoken stumble at Jay Manning's death and aligns `L057` with J7749's `P7`/`P78` amendment dropping `"wartime"` pending the unfetched 1943 `S2` imprint page.*
- **Line 57 — replace** `"They found the Japanese fleet a little after seven. The Navy's wartime account gives the time as five past seven, with the Army bombers arriving at the same moment. The leader of the Army bombers, Captain Collins, caught sight of the six Navy torpedo planes as both groups flew into heavy antiaircraft fire and Japanese fighters. After that, the same account says, there was no chance to watch how the attack went."` **with:**
  > `They found the Japanese fleet a little after seven. The Navy's account gives the time as five past seven, with the Army bombers arriving at the same moment. The leader of the Army bombers, Captain Collins, caught sight of the six Navy torpedo planes as both groups flew into heavy antiaircraft fire and Japanese fighters. After that, the same account says, there was no chance to watch how the attack went.`
- **Line 63 — replace** `'Harry remembered: "He fired a few rounds from the 50 cal. machine gun and then went silent." Manning his own 30-caliber tunnel gun, Harry glanced back over his shoulder and saw that Manning had been hit and was dead.'` **with:**
  > `Harry remembered: "He fired a few rounds from the 50 cal. machine gun and then went silent." At his own 30-caliber tunnel gun, Harry glanced back over his shoulder and saw that Manning had been hit and was dead.`

### F4 — Fix the primary leave cliff at Line 103: merge the double-repeated trim-tab explanation (Lines 101 and 103)
*Eliminates the triple repetition after Earnest's `L099` quote (-32 words) while keeping every verified `S1`/`S6` fact intact.*
- **Line 101 — replace** `"Harry later confirmed the Avenger was heavy on the controls—a handling flaw Navy aerodynamic tests also recorded—and that Earnest had instinctively rolled in elevator trim while preparing to ditch."` **with:**
  > `Harry later confirmed the Avenger was heavy on the controls—a handling flaw Navy aerodynamic tests also recorded—and called Earnest's move instinctive. Preparing to ditch, Earnest had not planned to fly on trim. That routine saved them.`
- **Line 103 — cut the entire line** (`"By Earnest's own account, he had not planned to fly on trim—he was preparing to ditch and rolling in trim as he would for a normal landing, a move Ferrier later called instinctive. That routine saved them."`).

### F5 — Cut the 90-second repetition loop in the homeward navigation setup (Lines 113, 125, and 127)
*Removes back-to-back echoes of the hurt radioman (`L111`→`L113`), heavy controls (`L101`→`L113`), low east sun (`L123`→`L125`), and limp elevator stick (`L113`→`L127`) (-49 words), keeping J7749's exact `"on elevator trim"` wording (never `"alone"`).*
- **Line 113 — replace** `"Think about what he had. He still had rudder and ailerons to bank and turn the plane. For pitch, with his elevator cables shot away, he was relying on the elevator trim—in an aircraft Ferrier called heavy on the controls. He could not see his crew. His radioman was hurt. And he had no compass."` **with:**
  > `He still had rudder and ailerons to bank and turn the plane, and elevator trim for pitch. He could not see his crew behind him, and he had no compass.`
- **Line 125 — replace** `"It was still early in the morning, and the sun sat low in the east. To avoid flying back through the Japanese fleet, Earnest first steered south until he felt clear, then turned east toward the rising sun, climbing above a layer of cloud to look for Midway."` **with:**
  > `To avoid flying back through the Japanese fleet, Earnest first steered south until he felt clear, then turned east toward the rising sun, climbing above a layer of cloud to look for Midway.`
- **Line 127 — replace** `"With his elevator control shot away and the stick limp for pitch, Earnest flew the damaged bomber on elevator trim, making slow progress across the open ocean with no way to close the bomb-bay doors or retract the tail wheel."` **with:**
  > `Flying the damaged bomber on elevator trim, he made slow progress across the open ocean with no way to close the bomb-bay doors or retract the tail wheel.`

### F6 — Unblock the landing climax by moving the B-26 damage note ahead of Earnest's quote (Lines 139 and 141)
*Zero words rewritten; lets `"I said to hell with it, and brought her in."` (`L139`) land straight into `"Earnest brought the Avenger down on one wheel."` (`L143`) instead of pausing for an 11-second B-26 footnote.*
- **Move Line 141** (`"Of the four Army bombers, two had made it back—one had crashed on landing, and both were so badly shot up they were unfit for duty."`) verbatim to **immediately after Line 137** (`"...and he could see two wrecked B-26s on the runway."`) and **immediately before Line 139** (`'"I said to hell with it, and brought her in."'`) — swapping the order of Lines 139 and 141.

---

## 5. Non-Spoken Build-Alignment & Handover Notes for Chief

1. **Projected `v03` counts after `F1`–`F6`:** `85` paragraphs, **2,301 words** (delta `-188`), **12,545 newline-stripped characters** (`12,713` `.strip()` characters), **15:20** at 150 wpm / **16:26** at 140 wpm, `script_score.py`: `6/6` (`people 52`, `long words 11`, `sentence 14.2`). Projected script mark: **8 / 8 (no 0)** (`opening 2`, `question 2`, `people 2`, `payoff 2`).
2. **Rule 4 end-screen line still missing (`J7749_FACTS_HANDOFF.md`):** `NARRATION_v02.txt` ends on the $2-bill line (`L171`) with no final 10–15 s spoken line naming the paired next film and subscribe reason (plus the `FORMULA.md` family-service comment question if carried on February films). Append and check that line before VO recording; it will add ~35–50 words (~220–300 chars), keeping the script well under the 21,000-character voice cap.
3. **`SCRIPT.md`, `SOURCES.md` §6, and diagrams alignment (`J7749_FACTS_HANDOFF.md`):**
   - `SCRIPT.md` and `SOURCES.md` §6 on `ww2` PR #871 still carry `v01`'s 90-paragraph numbering, the removed departure-smoke plant (`P29–P30` / `P69`), the unverified `S3` citation cue (`P78–P79`), and `"BuNo 00380, Midway, 24 June 1942"` on-screen captions (`P6`, `P89`). Re-index and align `SCRIPT.md` to the final locked narration before `03_Picture`.
   - Diagram **`D1`** must match Fresh `S5` Ch. 9 (panel forward of turret: reservoir, filter, pressure regulator, main relief valve, accumulator; engine pump and cockpit selector valves separate).
   - Diagram **`D2`** must show the elevator and trim tab **functionally only** (neither `"separate cable"` nor `"separate linkage"` unless an opened TBF-1 manual confirms routing).
   - Verify the direct NARA caption for `#17` (`80-G-11637`) before placing `BuNo 00380` or `24 June 1942` on screen.
4. **VO pronunciation note:** Check `"50 cal."` (`L063` inside Harry's verbatim quote `F04`) during ElevenLabs prep so the period after `cal.` does not force a sentence stop or awkward read (`"fifty cal"` vs `"fifty caliber"`).
5. **Not done here:** No second opinion arranged (per brief: Chief gets a fresh reader — not `claudecode`, `codex`, or `gemini` — and then locks), no `NARRATION_v03.txt` written, no `ww2` PR #871 edits, no `scores.json` or `film_scores.json` edits, no merges, no spend (`GBP 0`).
