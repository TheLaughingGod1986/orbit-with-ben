# Packaging Panel Critique — OWB 064 Short 2 (`Venus vs Uranus`)

**Date:** 2026-12-03  
**Critic:** Gemini (covering `cursor` panel slot for `J4571`)  
**Reviewed files:**
- `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/07_Upload-Package/PACKAGE_MANIFEST.json`
- `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/06_Final-Exports/064_short02_venus_vs_uranus_v01_cover.jpg` (inspected full-res 1080×1920, 94×168 portrait, 168×94 centre crop, and `thumb_preview.py short` sheet)
- `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/064_short02_venus_vs_uranus_script_v03.md`

*(Scope note: J3904/J4102 already recorded Ben's approval on the v01 cut/title and J4285 locked the 2 Jan 2027 slot; scores and concrete rewrites below judge the package strictly on CTR and viewer pull, flagging which items would require Chief/Ben reopen vs packaging-only edits.)*

---

## 1. Title — **5/10**
- **Current:** `Why Is Venus 464°C While Uranus Drops to −224°C?` (48 chars)
- **What fails:**
  - **Weak curiosity gap:** To any casual scroller, "planet #2 is hot and planet #7 is freezing" sounds completely obvious (*"because Venus is close to the Sun and Uranus is far away — scroll"*). The real surprise buried in the package is that neither planet is the closest or farthest (Venus beats Mercury; Uranus drops colder than Neptune in spots), yet the title hides that paradox behind two raw Celsius figures.
  - **Low search match:** Nobody types `464°C` and `−224°C` into YouTube search. Searchers type `"hottest planet"`, `"coldest planet"`, `"why is Venus so hot"`, or `"Venus vs Uranus"`. Celsius-only numbers also weaken instant gut feel for US viewers.
  - **Half-answered promise:** Asking `"Why ... While Uranus Drops to −224°C?"` promises a reason for Uranus's extreme cold; the script never explains *why* Uranus is that cold, only that −224°C is its air because it has no true surface.
- **Concrete rewrite** *(for reference only unless Ben/Chief reopens the approved title)*:  
  `Why Is Venus Hottest While Uranus Is Coldest?` (45 chars — hits high-volume search terms `"hottest"`/`"coldest"`, keeps the single-question Keeper format, and triggers the real paradox since Mercury is closer and Neptune is farther.)

## 2. Thumbnail at phone size (168×94 / 94×168) — **5/10**
- **Current cover:** Single close-up limb of golden-brown Venus (Parker Solar Probe flyby), blue starfield bottom-left, tiny Parker probe boom poking in from the right edge, centred text `464°C VENUS` (yellow) / `VS −224°C?` (white).
- **What fails at phone size:**
  - **Uranus is missing visually and verbally:** The cover says `464°C VENUS VS −224°C?` over one orange-brown planet. Without Uranus shown or named, the cover literally reads *"Venus vs −224°C?"* — half the comparison is absent, killing cold-vs-hot visual contrast at 168×94 where the centre crop is ~85% muddy orange-brown.
  - **4 tokens and awkward syntax:** `464°C VENUS VS −224°C?` exceeds the 2–3 word target and sticks a `?` on a bare temperature.
  - **Edge clutter touching text:** At 168×94 and 94×168, the Parker Solar Probe boom protruding from the right edge runs straight into the `?` of `−224°C?`, reading like a visual glitch or crack coming off the punctuation.
  - **Contrast:** Yellow `464°C VENUS` sits directly over bright amber-gold Venus clouds, relying completely on the black stroke for legibility; readable, but lower pop than white/yellow over dark space or cold cyan.
  - **Duration badge:** Clean — text sits squarely in the centre safe zone, clear of the bottom-right badge.
- **Concrete rewrite:**  
  Use a split-contrast frame (glowing fiery amber Venus left, icy cyan JWST/Voyager Uranus right, zero spacecraft booms near the text) with 3 crisp centred tokens: **`464°C VS −224°C`** (yellow `464°C`, white `VS −224°C`) — or if paired with the unchanged numeric title below, drop the repeated numbers entirely (see #3).

## 3. Title + thumbnail together — **3/10**
- **Current pair:** `Why Is Venus 464°C While Uranus Drops to −224°C?` + `464°C VENUS VS −224°C?`
- **What fails:** Near-total word repetition. `464°C`, `VENUS`, `−224°C`, and `?` are all duplicated verbatim from the title. The cover adds only `"VS"` while dropping `"URANUS"`, contributing zero new stakes, scale, or visual twist.
- **Concrete rewrite:**  
  Keeping the Ben-approved title `Why Is Venus 464°C While Uranus Drops to −224°C?`, strip the repeated temperatures from the cover and replace the text with **`688°C APART`** (yellow `688°C`, white `APART`) over a Venus-vs-Uranus split image so the title states the two extremes while the thumbnail lands the shocking gap and shows both worlds.

## 4. First 30 seconds / Short hook (script v03) — **4/10**
- **Current script (35 written words, ~18.55 s est.):**
  1. `Why is Venus's surface 464 degrees Celsius, while Uranus's air drops to minus 224?`
  2. `Uranus has no true surface; that's its coldest air.`
  3. `On Venus, thick carbon dioxide air traps heat in a runaway greenhouse.`
- **What fails:**
  - **Slow, title-echoing opener:** Line 1 reads the listing title back verbatim with expanded numbers (*"four hundred and sixty-four degrees Celsius"*, *"minus two hundred and twenty-four"*), taking ~5.5–6 seconds just to finish restating the question already on screen.
  - **Line 2 dodges the "Why":** Spending the entire middle beat on a pedantic qualifier (*"Uranus has no true surface; that's its coldest air"*) never explains why Uranus gets so cold, and leaves out the best verified hook sitting right inside the manifest (`"colder than Neptune in some places"`).
  - **No loop:** Line 3 ends on a full stop (`"...in a runaway greenhouse."`) instead of looping smoothly into line 1.
- **Concrete rewrite** *(for any future recut/sibling Short; do not rebuild Ben-approved v01 without Chief/Ben call)*:  
  `Why does Venus burn at 464 degrees while Uranus hits minus 224—even colder than farther Neptune? Uranus has no true surface; its upper air drops colder than Neptune in spots. Venus is the opposite: thick carbon dioxide traps heat in a runaway greenhouse—and that's...` *(loops cleanly into "Why does Venus burn...")*

## 5. Description first line and chapters — **6/10**
- **Current first two lines:**
  - Line 1: `Every Planet Explained in 12 Minutes (Mercury to Neptune) — https://youtu.be/7WOH8YGkPgU`
  - Line 2: `Why is Venus's surface 464 degrees Celsius while Uranus's air drops to minus 224? As an ice giant, Uranus has no true surface — minus 224.2 °C (49 K) is its coldest atmospheric minimum, colder than Neptune in some places. On Venus, a thick 96.5% carbon dioxide atmosphere traps heat in a runaway greenhouse and bakes its surface to 464 °C (737 K).`
- **What fails:**
  - **Line 1 has zero Short-specific search keywords:** It leads purely with the parent long title (`Every Planet Explained in 12 Minutes`), pushing `"Venus"`, `"Uranus"`, and temperature terms below the fold.
  - **Paragraph 2 spoils the entire Short:** It pastes the full answer word-for-word right at the top instead of creating curiosity, and ironically buries `"colder than Neptune in some places"` in a spoiler paragraph.
  - **Chapters:** None — correct for an ~18 s Short. Sources, NASA/ESA credits, and the honest production disclosure line at the bottom are solid.
- **Concrete rewrite** *(packaging-only edit, zero re-render needed; keeps exact parent long title/link and existing Sources/Credits verbatim below)*:  
  > `Why Venus bakes at 464°C while Uranus drops to −224°C — colder than Neptune in some places — full tour: Every Planet Explained in 12 Minutes (Mercury to Neptune) — https://youtu.be/7WOH8YGkPgU`
  >
  > `One world has no true surface at all; the other hides under a 96.5% carbon dioxide blanket. Watch the full film on @OrbitWithBen: Every Planet Explained in 12 Minutes (Mercury to Neptune)`

---

**Which would you click, and why?**  
I would scroll past the current package because "Venus is hot and Uranus is cold" feels obvious and the Venus-only cover repeats the title's numbers; I would click the Venus-vs-Uranus split cover paired with `Why Is Venus Hottest While Uranus Is Coldest?` because showing both extremes against the "not closest, not farthest" paradox gives an instant reason to stop.

**The single change that would most raise CTR.**  
Replace the Venus-only frame-0 cover (`464°C VENUS VS −224°C?`, which repeats the title verbatim and omits Uranus) with a split fiery-Venus / icy-Uranus frame carrying non-repeating shock text (`688°C APART`) and zero spacecraft boom colliding with the `?` at phone size.
