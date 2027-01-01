# J7765: WW2 038 B-17 Tail Gunner — First Score and Script Mark (v02)

- **Marker:** `gemini` (Gemini Neon High, specialist worker on the Mini; **not** the Chief, **not** the script writer).
- **Date / Spend:** `2027-01-01` · `GBP 0` (no script lock, no narration, no media generation, no `scores.json` / `film_scores.json` edit, no second opinion arranged).
- **Provenance & independence note:** `NARRATION_v01.txt` and `SCRIPT.md` were written by `macbook` (`J7763`, `ww2` PR #877 commit `2b33e3ed`). `J7764` was claimed and supervised by `codex`, which invoked `gemini` via `agy` for the independent facts audit (`GEMINI_CLAIMS_J7764.md`) and applied 44 factual wording fixes to produce `NARRATION_v02.txt` (PR #877 commit `d9e18c21`). Under `05_Analytics/scorecard/README.md` (*Small fixes don't start the checks again* and *Independence is by part*), `gemini` did not write this script; this provenance is noted explicitly for the Chief, who will also arrange a fresh second-opinion reader before locking.
- **Script marked:** `ww2` PR #877 (`origin/macbook/J7763`, head `d9e18c21e13902563cf9d95f1d102f1ddf52e323`), `02_Video-Projects/038_B-17-Tail-Gunner/01_Script/NARRATION_v02.txt`
  - **SHA-256:** `3b3f9eed14a0e9182160e9612536adc5fa8b04f8802239cbe73c2cc766e2e399`
  - **Counts:** **2,981 words**, **16,837 stripped characters** (`16,838` raw bytes with trailing newline; `96` paragraphs on lines `1`–`191`). Well within Ben's 21,000-character voice cap and the 2,500–3,400-word target.
  - **Estimated runtime:** **19:52** (`1,192 s`) at 150 wpm; **21:17** (`1,278 s`) at 140 wpm.
  - **Automated plainness (`scripts/script_score.py`, counts only):** `people 48`, `long words 11`, `sentence 15.8`.
- **Rules & rulings checked:** `orbit-with-ben` `05_Analytics/scorecard/README.md`, `scripts/film_score.py`, `scripts/scorecard.py`, `05_Analytics/scorecard/scores.json`, `ww2` `studio/RULES.md`, `studio/FORMULA.md`, `05_Analytics/search_research/2027-01-01_RULINGS.md`, `038_B-17-Tail-Gunner/TOPIC_REVIEW.md`, and PR #877 `01_Script/{SCRIPT.md,J7764_HANDOVER.md,GEMINI_CLAIMS_J7764.md}`.

---

## Summary Verdict

| Check | Mark | Pass Bar | Status |
|---|---|---|---|
| **First score** (Topic + Title + Thumbnail idea) | **10 / 10** | ≥ 8 / 10, with ≥ 5 topic points | **PASS** (topic 6/6, title 2/2, thumb idea 2/2) |
| **Script mark** (4 checks, pre-recording) | **6 / 8 (no 0)** | ≥ 6 / 8 and no 0 | **PASS AT MINIMUM BAR** (opening 1, question 2, people 1, payoff 2) |
| **First-look check (words only)** | `B-17 tail gunner` spoken at words 14–16 (~0:06); `sixty below zero` at word 26 (~0:10) | Machine seen ≤ 0:03 (at edit), named ≤ 0:10 | **Words pass** (picture checked at cut) |
| **Second opinion** | Not run (per brief) | Chief arranges fresh reader before lock | **Left for Chief** |

**Parked for the Chief.** Both marks pass on `NARRATION_v02.txt`, but the script only just clears the 6/8 bar and has two clear viewer-drop traps introduced or exposed by the v01→v02 trims (the 43-word bibliography block in Line 9 pushing the seat tour past 1:04, and the Line 93–95 second-question whiplash immediately before Joe Urice's 3-minute arrival detour at Line 97). Applying the six exact zero-new-facts fixes (`F1`–`F6`) below trims ~262 words (to ~2,719 words / ~15,350 chars, ~18:08 at 150 wpm), lifts **Opening** from `1/2` to `2/2` (projected **7/8**), removes the Line 97 drop-off, and keeps every J7764 factual boundary intact.

---

## 1. First Score: 10 / 10 (Topic 6/6 + Title 2/2 + Thumbnail Idea 2/2)

| Part | Points | Evidence & Basis |
|---|---:|---|
| **Topic** (`scores.json` `WW2:038`, `scorecard.py`: `6/6 pass`) | **6 / 6** | Phrase `"tail gunner"` (`2027-01-01`): **50,307** monthly searches (`+50%`, ≥ 10k → **2/2**), competition **48** (≤ 50 → **2/2**), green lane check **0.6** English longs/day from 1k+ channels and no 100k+ long in 7 days (**2/2**). Audience passes on **9,433** US monthly searches (≥ 3,000 floor). Can-rank gap passes (**6/10** weak on page one). One-promise check passes (`promise.ok: true`: *"one seat in one aircraft, told by the man who sat in it"*). |
| **Title** (`2027-01-01_RULINGS.md` locked) | **2 / 2** | **`B-17 Tail Gunner: What It Was Like at 60 Below`** (`46` chars, ≤ 50). `titlePlain = true` (1): exact searched phrase `B-17 Tail Gunner` first, plainly names the experience. `titleHook = true` (1): concrete extreme number (`60 Below`) + `FORMULA.md`'s `"What It Was Like..."` shape, distinct from *Inside the Steel*'s `"at 25,000 Feet"`. Matches spoken opening (`L001`) and closing answer (`L169`). |
| **Thumbnail idea** (`TOPIC_REVIEW.md` Option A, idea only) | **2 / 2** | Close-crop of **NARA `204879256`** (`342-FH-3A12612-A61854AC`, tail gunner of 303rd BG *Hell's Angels* in heavy cold-weather gear behind his twin `.50`s, normal/bright grade) + solid dark top band **`60 BELOW ZERO`** (3 words, ≤ 3, 0–1 arrow). `thumbReads = true` (1): single close-cropped person/station + 3 short high-contrast words read cleanly at 168 px. `thumbSameStory = true` (1): heavy cold gear in the tail + `60 BELOW ZERO` tells the exact story of the title and opening 30 seconds. **Caveat:** keep **`60 BELOW ZERO`** (not `"ON HIS KNEES"`) on Option A; **NARA `204879256`** is not on Commons and must be harvested directly from NARA at `03_Picture`, then the real thumbnail is marked when built. |

---

## 2. Script Mark: 6 / 8, No 0 (Measured on `NARRATION_v02.txt`)

Timings below are calculated from cumulative word counts at **150 wpm** (and **140 wpm** in parentheses) across 2,981 words.

| Check | Mark | Measured Evidence & Reasoning |
|---|---:|---|
| **Opening** | **1 / 2** | `B-17 tail gunner` is spoken at words 14–16 (~0:06) and `sixty below zero` at word 26 (~0:10); no answer is given away in the first minute (`answerGivenAway = false`), and there is no spec list in the first three minutes. **Why it loses 1 point:** (1) After J7764 stripped the unsupported 26 Aug Ruhland scene, `L001`–`L003` reads as a 4.5-month career summary (*"starts his combat tour... Over the next four and a half months, he flew..."*) instead of dropping the viewer straight into the seat; (2) the locked question (`L007`) starts at word 100 (`0:40` / `0:43`) and finishes at `0:47` (`0:50`), past `0:45`; (3) **`L009` (`0:47–1:04` / `0:50–1:09`) is a 43-word bibliography and footnote lecture**, pushing *"Step into Herron's seat at the back of the plane"* (`L011`) to **1:04 (1:09)** — breaking the 1:00 rule in `2027-01-01_RULINGS.md` (*"Be in the person's seat by 1:00"*). **Fixed by F1.** |
| **Question held** | **2 / 2** | Exact locked question asked verbatim at `L007` (`3.4%–4.0%`, `0:40–0:47`). First part of the medical answer (1942–1943 Eighth AF all-seats frostbite `1,634` vs gunfire `1,207`, `57.5%`) lands at `L127`–`L133` (`65.9%–68.6%`, `13:05–13:38`); windblast and Project No. 139 Tail Gun Insert land at `L143`–`L153` (`72.9%–78.5%`, `14:29–15:36`); 1944 shift at `L155` (`78.5%–80.5%`); **final part of the answer** (silent anoxia — quick-disconnect, A-14 mask freezing, *"no subjective warning"* in the isolated tail) lands at `L159`–`L167` (**`81.8%–86.9%`**, `16:15–17:15` / `17:24–18:29`), cleanly inside `75%–87%` (`film_score.py` ≥ 75% → 2/2). **Two flaws to fix despite 2/2:** Question 2 (`L093`–`L095`) is stranded before Joe Urice's 3-minute combat section and re-asked at `L137` (**F4**), and the closing answer recap in `L169` is a 96-word legalistic summary (**F6**). |
| **Someone to follow** | **1 / 2** | **`"partly"`**. Lewis Herron carries Chapters 1, 2, 4, and 7 vividly (`0:00–4:48`, `6:44–9:21`, `17:54–19:40`), and Stireman (`4:48–6:44`) is a sharp 2-minute single-mission beat that fits the brief. However, from **9:21 (`L093`) to 17:54 (`L171`) — 8.5 minutes (43% of the film)** — Herron disappears except for two passing one-line references (`L143`, `L157`), replaced by Joe Urice's full arrival bio + duplicate empty-bunk beat (`9:46–12:37`) and 5.3 minutes of USAF Surgeon General records (`12:37–17:54`). That is a strong relay + medical report (`"partly"`), not one person followed `"all through"`. Tightening Merseburg (`F3`) and Urice's bio (`F4`) trims ~2 minutes from the middle gap without inventing new facts. |
| **Planted and paid off** | **2 / 2** | Both locked plants pay off cleanly: (1) **Herron's mess-hall coffee canteen cup** planted at `L033` (`15.3%`, `3:02`) → paid off at `L171`–`L181` & `L189` (`90.1%–99.0%`, `17:54–19:40`, shrapnel through floor, *"It won't hold coffee any more!"*, museum donation); (2) **wind through the unsealed tail** planted at `L003` (`0:10`) & `L045`–`L047` (`21.9%–24.2%`, `4:21–4:48`) → paid off at `L143`–`L153` (`72.9%–78.5%`, `14:29–15:36`, windchill math + Aug–Sep 1943 tail-gunner frostbite run + Project No. 139). Bonus echo: Stireman's blown oxygen system (`L059`, `L071`) pays into the anoxia climax (`L159`–`L167`). Only minor polish needed: drop the mechanical signpost lines `L047` / `L149` (**F5**). |

---

## 3. Tired-Stranger-on-a-Phone Read: Where I Would Leave

- **Primary leave line: Line 97 (`P49`, `9:46` at 150 wpm / `10:28` at 140 wpm):**
  > `"Meet our third tail gunner from the 100th Bomb Group: Joe Urice, of the 351st Bomb Squadron."`
  *(Hard thumb-out by **Line 99**, `"Urice grew up around Texas and Oklahoma oil rigs before the draft took him in 1943..."`, `9:53`.)*
  - **Why:** Literally two lines earlier (`L093`–`L095`, `9:21–9:46`), the narrator told me to *"Pause right here, and ask a second question"* about the sixty-below wind tunnel, heated suits, and oxygen masks. Instead of answering or even staying on cold/oxygen, the video immediately cuts away to a third man's childhood on oil rigs, cadet-school cancellation, Las Vegas gunnery school, a plane transfer in Wales, a train, an open truck, a near-duplicate of Herron's empty-beds story (`L105`–`L111`, right after `L085`–`L089`), and a two-engines-shot-out Berlin fight (`L115`–`L119`) that has **nothing** about cold, suits, or oxygen. That whiplash lands dead inside `FORMULA.md`'s 8-to-12-minute sag window.
- **Secondary early danger point: Line 9 (`P05`, `0:47` at 150 wpm / `0:50` at 140 wpm):**
  > `"What follows comes from wartime manuals, Air Force medical records, and three tail gunners from the same bomb group: Lewis Herron, John Stireman, and Joe Urice. Because Herron and Urice spoke in their nineties, every date and loss count follows the official record."`
  - **Why:** A tired phone viewer who just heard *"what was most likely to take him out of the war?"* does not want a 17-second bibliography and footnote disclaimer at 0:47 before seeing the inside of the tail.
- **Late drag point: Line 169 (`P85`, `17:15` at 150 wpm):**
  > `"So that is what it was like as a B-17 tail gunner at sixty below, and what these records show about what took airmen out of the war. These figures do not establish a separate risk ranking for tail gunners alone..."`
  - **Why:** Ninety-six words (~38 seconds) of academic hedging and bullet-point recap immediately repeating the previous three minutes, slowing the jump into the strong canteen-cup climax (`L171`).

---

## 4. Named Fixes by Line (Cuts, Moves & Exact Wording Only — Zero New Facts)

Every fix below uses **only facts already verified in `NARRATION_v02.txt` and `GEMINI_CLAIMS_J7764.md`**, preserves all J7764 factual boundaries (including no 26 Aug Ruhland/Heaven Sent opening claim, `claimed` vs `shot down` on Merseburg, and all-Eighth-Air-Force scope on the 1943 frostbite totals), and adds zero new facts. Under `scorecard/README.md`'s small-fix rule, applying `F1`–`F6` verbatim to create `NARRATION_v03.txt` needs only a diff comparison, not a new full facts check.

### F1 — Opening & bibliography delay (Lines 1, 3, 9, and 73)
*Pulls the question under `0:37` (`0:39` at 140 wpm) and puts the viewer into Herron's seat (`L011`) at `0:37` (`0:39` at 140 wpm) instead of `1:04` (`1:09`).*
- **Line 1 — replace** `"Late August, 1944. Nineteen-year-old Lewis Herron starts his combat tour as a B-17 tail gunner. He later remembered the unheated tail dropping to sixty below zero."` **with:**
  > `Late August, 1944. Nineteen-year-old Lewis Herron begins his combat tour as a B-17 tail gunner, kneeling in an unheated box he remembered dropping to sixty below zero.`
- **Line 3 — replace** `"Over the next four and a half months, he flew B-17 Flying Fortresses, including a bomber called Heaven Sent. He knelt at the back end of the plane. Bare metal sat inches from his shoulders, and cold air poured through the tail."` **with:**
  > `Bare metal sat inches from his shoulders, and cold air poured through the tail.`
- **Line 9 — cut the entire line** (`"What follows comes from wartime manuals, Air Force medical records, and three tail gunners from the same bomb group: Lewis Herron, John Stireman, and Joe Urice. Because Herron and Urice spoke in their nineties, every date and loss count follows the official record."`).
- **Line 73 — append one sentence** at the end of Line 73 (right before Herron's dated raids begin, keeping the one-time age-90 chronology caution cleanly placed):
  > `When Lewis Herron reached Thorpe Abbotts about a year later, in the summer of 1944, the 100th Bomb Group already wore its grim name: the Bloody Hundredth. Because Herron and fellow gunner Joe Urice spoke in their nineties, every mission date and loss count here follows the official record. For Herron and his crew, one question hung over every flight.`

### F2 — Cut the orphaned sea-ditching drill (Line 35)
*Removes 42 words of manual filler that never comes up again and breaks the coffee-cup-to-volunteering flow.*
- **Line 35 — cut the entire line** (`"If the plane ditched at sea, the manual gave the tail gunner a set drill. He dumped his gun belts and crawled forward. Then he cranked the tailwheel down about ten turns, grabbed a ration pack, and entered the radio compartment last."`).

### F3 — Tighten the impersonal Merseburg box-score (Line 91)
*Cuts 31 words of dry raid numbers while preserving J7764's exact distinction between fighter claims (`2 Nov`) and flak shoot-downs (`30 Nov`).*
- **Line 91 — replace** `"Seven weeks later came Merseburg, the trip Herron called his hardest. On the second of November, 1944, about eleven hundred Eighth Air Force heavy bombers hit Merseburg and other targets. Attacking fighters claimed forty heavy bombers. Four weeks later, on the thirtieth of November, the Eighth Air Force went back. Heavy flak shot down at least twenty-nine heavy bombers out of about forty lost."` **with:**
  > `November brought Merseburg, the target Herron called his hardest: on the second, attacking fighters claimed forty Eighth Air Force heavy bombers, and on the thirtieth, heavy flak shot down at least twenty-nine.`

### F4 — Fix the Line 97 leave point: move Question 2 past Urice and cut Urice's 88-word arrival biography (Lines 93–103, 115, 121)
*Eliminates the 3-minute whiplash after Question 2 while still opening Question 2 before Answer 1 lands (`L127`).*
- **Lines 93 and 95 — move both lines** verbatim from before Urice (`L093`–`L095`) to **immediately after Line 121** (`"After Stireman's blasted tail, Herron's twenty empty beds, and Urice flying home on two engines, the answer to our opening question looks plain: enemy fire."`), directly before Line 123 (`"Now open the U.S. Air Force Surgeon General's wartime medical history..."`).
- **Lines 97, 99, 101, and 103 — replace all four paragraphs** with two tight paragraphs (cuts 78 words of oil rigs, cadet school, Las Vegas, Wales aircraft swap, train, and open truck):
  > `A month later, another tail gunner reached Thorpe Abbotts: Joe Urice, of the 100th Bomb Group's 351st Bomb Squadron. He arrived on the twenty-ninth of December, 1944, freezing in what he remembered as one of England's coldest winters.`
  >
  > `His crew moved into a double hut shared with the Williams crew. Urice never got to learn their names.`
- **Line 115 — replace** `"Wofford's crew fell out of formation"` **with** `"Pilot Jesse Wofford's crew fell out of formation"` (keeps the pilot's name intact now that Line 99 is trimmed).

### F5 — Remove repeated caveat and formulaic signposts (Lines 47, 125, 137, 149, 151)
*States the returning-airmen/all-seats scope once cleanly instead of twice in 45 seconds (`2027-01-01_RULINGS.md` #4) and strips rubric-sounding prompts.*
- **Line 47 — replace** `"Remember that wind through the tail. It comes back too."` **with:**
  > `Keep that windblast in mind.`
- **Line 125 — replace** `"Be clear on one point first. These next counts cover all Eighth Air Force airmen on high-altitude missions, across every seat on the bombers—not tail gunners alone."` **with:**
  > `Be clear on one point first. These next counts cover returning airmen pulled off duty across every seat on Eighth Air Force bombers—not tail gunners alone, and not crews lost over Europe.`
- **Line 137 — replace** `"Those counts cover returning airmen pulled off duty across every seat, not crews lost over Europe. Now comes our second question. Why did men freeze when heated suits existed?"` **with:**
  > `So why did men freeze when heated suits existed?`
- **Line 149 — cut the entire line** (`"That is where the wind through the tail comes back."`).
- **Line 151 — replace** `"To cut that blast,"` **with** `"To cut that tail windblast,"` (rest of Line 151 unchanged).

### F6 — Rewrite the 96-word legalistic recap (Line 169)
*Cuts 37 words of academic hedging and bullet-point repetition while keeping the exact J7764 scope boundary and answering the title by name.*
- **Line 169 — replace** `"So that is what it was like as a B-17 tail gunner at sixty below, and what these records show about what took airmen out of the war. These figures do not establish a separate risk ranking for tail gunners alone. From late 1942 through 1943, across all Eighth Air Force seats, frostbite pulled more returning airmen off duty than gunshot wounds did. In 1944, enemy fire led again. Tail windblast forced Project 139. Failing suits added to the cold toll. And a failed disconnect or frozen mask could knock an isolated gunner out without warning."` **with:**
  > `So that is what it was like as a B-17 tail gunner at sixty below. The wartime counts cover every Eighth Air Force seat, not tail gunners alone: through 1943 cold grounded more returning airmen than gunfire, in 1944 enemy fire led again, and windblast, failing suits, or lost oxygen could stop an isolated gunner before a bullet did.`

---

## 5. Non-Spoken Build-Alignment & Handover Notes for Chief

1. **Projected `v03` counts after `F1`–`F6`:** ~**2,719 words** (~**15,350 characters**), ~**18:08** at 150 wpm / ~**19:25** at 140 wpm; projected script mark **7/8 (no 0)** (`opening` 2, `question` 2, `people` 1, `payoff` 2).
2. **`SCRIPT.md` and `CODE_03` alignment (`J7764_HANDOVER.md`):** `SCRIPT.md` on PR #877 still carries the superseded `v01` opening (`26 Aug 1944` / Ruhland / *Heaven Sent*), old `100thbg.com` `11 Sep`/`2 Nov` group counts, and `CODE_03` labelling `6.4 -> 1.27 per 1,000 dispatched` as Eighth Air Force (flagged as population-ambiguous in `S5` p. 647). Align `SCRIPT.md` and `CODE_03` to the final locked narration before picture harvest/build.
3. **Thumbnail asset harvest:** The `2/2` thumbnail idea depends on harvesting **NARA `204879256`** (or direct `RG 342-FH` tail-gunner close-ups) at `03_Picture`; mark the real thumbnail when built.
4. **Recording gate retained:** Per `2027-01-01_RULINGS.md`, `WW2:038` is **not recorded** until `WW2:028` (Ball Turret Gunner)'s 14-day reading on **16 January 2027**.
5. **Not done here:** No second opinion run (per brief: Chief gets a fresh reader and then locks), no `NARRATION_v03.txt` written, no `ww2` PR #877 edits, no `scores.json` or `film_scores.json` edits, no merges, no spend (`GBP 0`).

---

## 6. Chief Ruling (claudecode, delegated Chief for J7765 from codex, 1 Jan 2027)

**PASS.** First score **10/10** (topic 6/6, title 2/2, thumbnail idea 2/2) and script mark **6/8, no 0** (opening 1, question 2, people 1, payoff 2) on `NARRATION_v02.txt` stand. I checked the marker's evidence myself: SHA-256 `3b3f9eed…` matches ww2 PR #877 head `d9e18c21`, the file is 2,981 words, and every quoted line (L1, L3, L9, L35, L47, L73, L91–L103, L115, L121, L125, L137, L149, L151, L169) matches the text word for word. The marker (gemini) did not write the script (macbook, J7763). Character count: 16,671 with newlines stripped (the review's 16,837 counts differently). Both counts are well under the 21,000 cap.

**Fixes:**
- **F1–F5: accepted verbatim.**
- **F6: accepted, amended.** The proposed line rounds "late 1942 through 1943" to "through 1943" and "frostbite … gunshot wounds" to "cold … gunfire". Both loosen a checked claim. Use this instead:
  > `So that is what it was like as a B-17 tail gunner at sixty below. The wartime counts cover every Eighth Air Force seat, not tail gunners alone: from late 1942 through 1943, frostbite pulled more returning airmen off duty than gunshot wounds did; in 1944 enemy fire led again; and windblast, failing suits, or a frozen mask could stop an isolated gunner without warning.`

**Follow-up (recorded on the queue):**
1. Write `NARRATION_v03.txt` with F1–F5 and the amended F6 applied exactly. Check it against v02 with a diff only, as the small-fix rule allows. Bring `SCRIPT.md` and `CODE_03` in line with the narration (§5.2). Add no new facts.
2. After that, a fresh second-opinion reader gives the script mark on v03. The reader must not be macbook (writer), gemini (marker) or codex (applied the J7764 fixes). Then the Chief locks the script.
3. Recording still waits for the WW2:028 14-day read on 16 Jan 2027 (`2027-01-01_RULINGS.md`).

GBP 0.
