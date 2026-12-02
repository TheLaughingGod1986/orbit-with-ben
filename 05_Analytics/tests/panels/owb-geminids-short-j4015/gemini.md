# 2026-11-28 — Gemini (worker, J4047)

**Independent packaging critique:** Geminids dated Short (10 Dec slot, `PACKET.md` from v04, `phone_71.1.png`, `crop_71.1.png`). Only `PACKET.md` and the two frame-0 stills were inspected; no other critic files were opened, and no audio or moving video was reviewed.

---

## Rubric scores & concrete rewrites

### 1. Title — **6/10**
- **Current (45 chars):** `How Many Geminids Can You See on December 13?`
- **What fails:**
  - **Missing familiar noun / primary search words:** `"Geminids"` alone is jargon to casual scrollers. `THUMBNAIL_AND_TITLE_RULES.md` §1 rule 2 asks for a familiar noun in the first four words, and searchers type `"Geminid meteor shower 2026"` or `"Geminid meteors"` — `"meteor"` and `"2026"` are both absent.
  - **Flat FAQ phrasing, weak curiosity gap:** Reads like a dry calendar lookup rather than a reason to tap. The Short's actual tension — headline hype (120/hr) vs. real-world dark-sky count (40–50/hr) — is invisible in the title.
  - **Narrow date anchor:** `"on December 13"` mis-anchors pre-dawn 14 Dec and Southern Hemisphere viewers (where the radiant rises around local midnight into the 14th) and ages faster than `"2026"`.
- **Concrete rewrite (52 chars):** `How Many Geminid Meteors Can You Really See in 2026?`
  *(Puts `"Meteors"` at word 4, adds `"2026"` for seasonal search, keeps one question matching locked VO line 1, and plants the `"Really See"` curiosity gap that lines 4–5 pay off without clickbait.)*

### 2. Thumbnail at phone size (Frame 0 + cover text) — **4/10**
- **Current:** NASA ISS meteor-camera still (`phone_71.1.png` at 168×299, `crop_71.1.png` at 1080×1920) + frame-0 caption `HOW MANY METEORS?` + cover text `DARK SKIES`.
- **What fails (direct visual inspection of `phone_71.1.png` & `crop_71.1.png`):**
  - **Murky, noisy plate with weak subject read at 168 px:** The frame is dominated by heavy ISS low-light sensor grain and grey-blue nadir cloud blotches (`mean_luma=34.6`, `mean_sat=78.0`). At 168 px it reads like noisy night-vision or underwater footage with a tiny violet-white pin and thin green stem (~8×15 px head) rather than a meteor shower in a night sky.
  - **Bad subject placement for UI & 16:9 crop:** The bright bolide sits at `x=644..825` (60–76% across) and `y=1125..1919` (59–100% down). Its green trail runs straight into the bottom-right duration-badge zone and close to the right-side Shorts icon column. In YouTube's 16:9 centre crop (`y=656..1264` on 1080×1920), ~82% of the streak is cut off and the head sits squashed near the bottom edge while the top 75% is empty noisy grey.
  - **`DARK SKIES` is dead cover text:** Zero emotion, zero danger, zero curiosity gap, zero subject. It sounds like a light-pollution PSA and actively clashes with an orbital cloud-top frame that shows no starry sky at all.
  - **Split text role risk:** Carrying both `HOW MANY METEORS?` (burned on frame 0) and `DARK SKIES` (cover text) creates either competing text blocks if overlaid on frame 0 or a weaker search/channel tile if `DARK SKIES` replaces the hook.
- **Concrete rewrite:** Advance or re-crop Shot 1's frame 0 so the rising bolide head and brightest part of its trail sit inside the 16:9 centre band (`y ≈ 42–55%`, slightly left of the right-hand Shorts UI and well clear of the bottom-right duration badge), apply clean denoise + contrast lift so the streak pops against dark space, **drop `DARK SKIES` completely**, and use one unified high-contrast hook in the upper safe zone (8–10% cap height, yellow on `120`, heavy black outline): **`120 AN HOUR?`** *(3 words; never calls the NASA meteor a Geminid.)*

### 3. Title + thumbnail together — **5/10**
- **Current:** `How Many Geminids Can You See on December 13?` + frame-0 `HOW MANY METEORS?` / cover `DARK SKIES`.
- **What fails:**
  - Frame-0 `HOW MANY METEORS?` repeats `"How Many"` verbatim from the title and merely swaps `"Geminids"` for `"METEORS?"` — pure redundancy with zero extra tension.
  - Cover `DARK SKIES` avoids repeating words only by being bland boilerplate that adds no hook to the title's question.
- **Concrete rewrite:** Pair **`How Many Geminid Meteors Can You Really See in 2026?`** with **`120 AN HOUR?`** on frame 0 / cover. Zero shared words; the title supplies the searchable question + skepticism while the visual text drops the famous headline claim right onto the meteor streak.

### 4. First 30 seconds / Short hook (17.7 s cut, locked VO) — **7/10**
- **Current:** Locked 5-line VO (44 words, ~17.7 s): subject `"Geminids"` at 0.8 s, asteroid Phaethon surprise + 60-football-pitches scale at 2.4–6.1 s, 120/hr at 9.1–12.4 s, honest 40–50/hr answer held to 12.65 s (71.5%), hard loop to Line 1.
- **What fails (within locked VO — no spoken-word changes proposed):**
  - **Weak visual/text bridge into the Line 2 detour:** Line 1 asks *"How many Geminids can you see?"* over a single tiny streak and the redundant caption `HOW MANY METEORS?`, then Line 2 pivots immediately to asteroid Phaethon (`2.4–8.9 s`) for 6.5 seconds before returning to numbers at `9.1 s`. Without a sharp number hook (`120 AN HOUR?`) planted at `0.0 s`, impatient feed viewers have less reason to wait through the origin beat.
  - **Teaching overlay enters ~2.5 s before the spoken number:** `40–50 AN HOUR · DARK SKY` enters at `12.65 s` (`"From somewhere dark..."`) rather than on `"expect forty or fifty"` (~`14.6 s`), spoiling the spoken answer early and running slightly wordy (5 tokens with a middot) against `studio/RULES.md`'s word-for-word timing rule.
- **Concrete rewrite (respecting locked VO):** Open frame 0 (`0.0–2.2 s`) with **`120 AN HOUR?`** to lock in the count-vs-reality tension before the `2.4 s` Phaethon beat, and reveal the single teaching overlay at **`14.6–17.1 s`** (in sync with `"expect forty or fifty"`) tightened to **`40–50 AN HOUR`**.

### 5. Description first line and chapters — **5/10**
- **Current first two sentences:** `"The Geminids peak on the night of 13–14 December 2026. Under perfect skies observers can see up to 120 meteors an hour; from a dark site, expect about 40 to 50."`
- **What fails:**
  - **Spoils the entire payoff above the fold:** Sentence 2 gives away both numbers (`120` and `40 to 50`) in the search/preview snippet, killing any reason to watch the 17.7 s Short to the 12.65 s answer.
  - **Misses `"meteor shower"` in sentence 1:** First sentence says `"The Geminids"` without `"meteor shower"`, weakening exact-phrase search match.
  - **Chapters:** Correctly omitted for a 17.7 s Short.
  - **Missing required house production line:** `studio/RULES.md` (Reference lessons → Packaging rules §2.5) requires one honest closing line stating how the film was made.
- **Concrete rewrite (opening paragraph + closing line):**
  > `The 2026 Geminid meteor shower peaks on the night of 13–14 December — but the headline hourly rate isn't what most stargazers actually see. Unlike almost every other annual shower, the Geminids come from asteroid 3200 Phaethon, roughly 6 km across, rather than a comet. In the Northern Hemisphere, look from anywhere dark from mid-evening on; in the Southern Hemisphere, the radiant rises around local midnight. The International Meteor Organization expects peak activity to hold for roughly 10–12 hours around 14 December, and an early-setting thin crescent Moon won't wash out the sky.`
  >
  > *(Keep `Sources:` and updated `Credits:` below, then end with:)*
  > `How this Short was made: real NASA and ESO sky footage plus an Orbit With Ben orbital illustration; every number is checked against the sources listed above.`

---

## Extra checks requested by v04 (`PACKET.md`)

### A. On-screen ESO credit phone readability (`ESO/Gianluca Lombardi (glphoto.it)`)
- **Length & geometry:** `34 characters` on a `1080×1920` vertical canvas.
- **Pass/fail condition:** It is **readable on a real phone Shorts player (~360–390 CSS px wide) ONLY IF** all four layout constraints are enforced; otherwise it will fail either legibility or ESO's visible-credit rule (J4012):
  1. **Do NOT place it bottom-left.** YouTube's Shorts UI buries `y ≈ 1380–1920 px` on the left under `@OrbitWithBen`, Subscribe, title, and audio ticker. Bottom-left placement would hide the credit completely.
  2. **Safe placement:** Place it in a dedicated **upper-left safe band (`y ≈ 200–260 px`, `x ≈ 55–860 px`)** below top Shorts icons and well clear of centre-band captions, the `40–50 AN HOUR` overlay (`y = 656..1264`), meteors, and right-side Shorts icons (`x > 880 px`). (Alternative: `y ≈ 1280–1340 px`, strictly above the bottom Shorts UI and below the 16:9 centre band — verify zero caption collision.)
  3. **Minimum size & contrast:** Render at **`34–38 px`** on `1080×1920` (~670 px wide on one line; ~12–14 CSS px on a 390 px phone screen) in crisp white sans-serif with a **2–3 px black outline or translucent dark backing pill** — never faint grey, and never shrunk below `32 px`. (Note: at 168 px thumbnail width it won't be readable, which is acceptable because ESO footage only runs `6.3–17.7 s`, not frame 0.)
  4. **Mandatory build verification:** Inspect an actual rendered frame from Shots 3–6 (plus the loop seam) scaled to 390 px wide with the Shorts UI mask overlaid before any cut PASS. If any clip's meteors collide with the credit band, drop that clip per J4012.

### B. Description credits & edits disclosure completeness
- **Mostly strong, three specific fixes required before PASS:**
  1. **CC BY 4.0 modification disclosure is incomplete:** `Edits:` currently lists only `"cropped to vertical (9:16), trimmed, and colour-graded"` for ESO and `"cropped to vertical (9:16), trimmed, lightly denoised, and colour-graded"` for NASA. Add **on-screen text/captions, credit overlay, narration/music/SFX audio, and any speed change or loop crossfade** actually applied in the final v05 cut so CC BY 4.0 §3(a)(1)(B) is fully satisfied.
  2. **URL sync with J4044 (v05):** Because J4044 is changing the payoff shot, verify at upload-manifest lock that the listed ESO URLs match the exact clips in the final cut (no leftover unused clip URL, no missing replacement URL). Clean up the inconsistent spaces before punctuation (`288_ISSMeteorGeminids ;`, `Geminidstimelapse7/ ,`) by listing URLs cleanly (e.g. parenthesised or newline-separated) so punctuation never breaks clickable links.
  3. **Sources check for Moon sentence:** Confirm that the IMO *2026 Meteor Shower Calendar* entry explicitly supports `"a thin crescent that sets early"` (PACKET notes timeanddate moonsets backed it); if not, add timeanddate to `Sources:` so every description claim is covered.

### C. Tags & social copy
- **Tags:** Solid core (~227 chars, no competitor names). **Change:** drop generic `space shorts`, and add `Geminid meteors per hour`, `Geminids peak 2026`, and `December 2026 meteor shower`.
- **Social copy:**
  - **Hook** (`"Up to 120 an hour? Here's the honest number."`): Strongest line in the whole package — add `"Geminids:"` at the front so feed scrollers know the subject in word 1 (`"Geminids: up to 120 an hour? Here's the honest number."`).
  - **Question** (`"Are you going out on the night of the 13th?"`): Slightly narrow; rewrite to `"Watching the Geminids on Dec 13–14 — dark sky or city glow?"` to pull replies from both dark-site and urban viewers.
  - **Alt text (`"A bright meteor streaking across Earth's dark atmosphere above night-sky starfields"`): Factual error vs. `crop_71.1.png`.** Frame 0 is an ISS nadir view over Earth's dark cloud-covered atmosphere with **no visible starfields**. Rewrite to: `"A bright meteor streaking across Earth's dark cloud-covered atmosphere viewed from orbit, followed by night-sky Geminid meteors over dark horizons."`

---

**Which would you click, and why?**
I would click the rewritten **`How Many Geminid Meteors Can You Really See in 2026?`** + **`120 AN HOUR?`** (with the bolide recropped to centre) over the current package, because the current `HOW MANY METEORS?` / `DARK SKIES` pair repeats a flat FAQ title over a noisy lower-right streak while the description spoils the 40–50 answer before play.

**The single change that would most raise CTR.**
Replace the redundant `HOW MANY METEORS?` / bland `DARK SKIES` text and low-right frame-0 crop with **`120 AN HOUR?`** over a centred, denoised bolide paired with **`How Many Geminid Meteors Can You Really See in 2026?`**.
