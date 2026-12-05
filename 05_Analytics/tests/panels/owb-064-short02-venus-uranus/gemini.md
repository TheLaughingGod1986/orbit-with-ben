# Packaging Panel Critique — OWB 064 Short 2 (Venus vs Uranus)

- **Date:** 2026-12-03
- **Critic:** Gemini (`gemini`, independent review for J4570; no other critic files read)
- **Package reviewed:**
  - `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/07_Upload-Package/PACKAGE_MANIFEST.json`
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/06_Final-Exports/064_short02_venus_vs_uranus_v01_cover.jpg` (inspected full-size 1080×1920, 168 px phone width, and `thumb_preview.py short` 9:16 + 16:9 centre-crop sheet; mean HSV saturation 194.5, near-black 0.0%)
  - `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/064_short02_venus_vs_uranus_script_v03.md`
- **Scope note:** Brief flags preserving the Ben-approved title (`OWB-J3904`) and J4285 slot (`2027-01-02T11:30:00Z`) for v01; rewrites below still score every element bluntly so the Chief can separate zero-cost cover/description fixes from title/script lessons.

## 1. Title — **6/10**

Current: `Why Is Venus 464°C While Uranus Drops to −224°C?` (48 characters)

- **What works:** Under 60 characters, single Shorts Keeper question, familiar planet names (`Venus` is word 3), two exact real numbers, and no fake clickbait.
- **What fails:**
  - **Weak curiosity gap:** Venus is close to the Sun and Uranus is near the edge of the solar system, so "close planet is hot, far planet is cold" reads as an obvious fact rather than a paradox worth clicking. The actual surprise in the script—that Uranus has *no true surface* and Venus's heat is trapped by a runaway CO₂ atmosphere—is missing.
  - **Poor search phrasing:** Almost nobody types exact Celsius figures with a Unicode minus (`464°C`, `−224°C`) into YouTube search; US-heavy Anglosphere viewers also don't instantly feel Celsius extremes the way they do a concrete contradiction or "hottest / coldest" query.
- **Concrete rewrite (for future Shorts or an approved re-test; keep Ben-approved title locked for v01 unless re-cleared):**
  `Why Is Venus 464°C While Uranus Has No Surface at −224°C?` (57 characters — keeps the Keeper question and both verified numbers, stays 100% paid off by v03 Line 2, and injects the actual surprise that stops a scroll.)

## 2. Thumbnail at phone size — **5/10**

Current: `064_short02_venus_vs_uranus_v01_cover.jpg` — Parker Solar Probe golden Venus limb filling ~70% of the frame, dark blue starfield left and bottom-right, centred yellow/white text `464°C VENUS` / `VS −224°C?`.

- **What works:** High saturation (194.5), 0% near-black, strong black outline so the text stays legible at 168 px wide and survives the `thumb_preview.py short` 16:9 centre crop without clipping, and nothing important sits under the bottom-right duration badge.
- **What fails:**
  - **Half the comparison is missing:** Uranus is nowhere in the image and not even named in the text (`VS −224°C?` omits *what* is −224°C). At 168 px it reads like a single-planet Venus video, throwing away the instant fire-vs-ice visual contrast.
  - **Dense numeric clutter + cropped probe artifact:** Four tokens (`464°C VENUS / VS −224°C?`) exceed the 2–3 word target; the `°C` symbols and `−` sign shrink into visual noise at phone size; and the truncated Parker Solar Probe antenna/boom poking in from the right edge collides directly with the `?`, looking like a scratch or stray wire at 168 px.
  - **Yellow text over yellow-orange Venus:** Centring yellow `464°C VENUS` directly across a bright golden-orange planet reduces figure-ground pop compared to placing text over a darker seam.
- **Concrete rewrite:** Build a clean **split-frame cover** pairing the glowing golden-orange Venus limb (left/top) against icy cyan-blue JWST/Voyager Uranus (right/bottom, removing the cropped right-edge probe boom), and place 2 non-repeating words—**`688°C GAP`** (yellow `688°C`, white `GAP`, heavy black outline)—across the dark centre seam inside the 16:9 centre-safe band.

## 3. Title + thumbnail together — **3/10**

- **What fails:** Almost total verbatim duplication. The cover copies `464°C`, `VENUS`, `−224°C`, and `?` straight from `Why Is Venus 464°C While Uranus Drops to −224°C?`, directly violating `THUMBNAIL_AND_TITLE_RULES.md` §2.3 ("The thumb adds to the title. It never repeats it"). Worse, the cover drops `Uranus` both visually and in copy, so the image subtracts clarity instead of adding a second hook.
- **Concrete rewrite (preserving the Ben-approved title):** Keep `Why Is Venus 464°C While Uranus Drops to −224°C?` as the title doing the question and planet-naming work, and pair it with the split Venus/Uranus cover reading **`688°C GAP`**—zero repeated tokens, instant hot-vs-cold visual contrast, and exact arithmetic (`464 − (−224) = 688`) that makes the scale jump off the phone screen.

## 4. First 30 seconds / Short hook — **6/10**

Current (`064_short02_venus_vs_uranus_script_v03.md`, 35 written / 41 expanded words, ~18.55 s estimated):
> Why is Venus's surface 464 degrees Celsius, while Uranus's air drops to minus 224?
> Uranus has no true surface; that's its coldest air.
> On Venus, thick carbon dioxide air traps heat in a runaway greenhouse.

- **What works:** Opens immediately on the title's exact question with zero throat-clearing, stays inside the 16.0–19.0 s duration band, keeps the NASA `"no true surface"` precision, and holds the greenhouse payoff until ~82% runtime.
- **What fails:**
  - **Slow first sentence:** Reading two multi-syllable numbers (`"four hundred and sixty-four degrees Celsius"` and `"minus two hundred and twenty-four"`) plus clunky double possessives (`"Venus's surface"`, `"Uranus's air"`) burns roughly half the Short before a single fact lands.
  - **Only answers half of the "Why":** Line 2 clarifies *where* −224°C is measured (`no true surface; that's its coldest air`), but never explains *why* Uranus is that frigid (or even gives the sourced twist in the description that it drops colder than Neptune in places). Line 3 explains Venus only, then stops flat without a loop beat.
- **Concrete rewrite (for future re-cut/pattern only; v01 cut is already Ben-approved):**
  > Why does Venus bake at 464 degrees Celsius while Uranus drops to minus 224?
  > Uranus has no true surface—its air falls colder than Neptune in places.
  > On Venus, thick carbon dioxide traps heat in a runaway greenhouse.
  (37 written words; cuts the clunky double possessives, sharpens the opening verb, stays 100% backed by the existing manifest NASA sources, and delivers a real Uranus surprise before the Venus payoff.)

## 5. Description first line and chapters — **6/10**

Current first lines:
> `Every Planet Explained in 12 Minutes (Mercury to Neptune) — https://youtu.be/7WOH8YGkPgU`
> `Why is Venus's surface 464 degrees Celsius while Uranus's air drops to minus 224? As an ice giant, Uranus has no true surface — minus 224.2 °C (49 K) is its coldest atmospheric minimum, colder than Neptune in some places. On Venus, a thick 96.5% carbon dioxide atmosphere traps heat in a runaway greenhouse and bakes its surface to 464 °C (737 K).`

- **What works:** Chapters are correctly omitted (N/A on an ~18–19 s Short), the parent long link (`7WOH8YGkPgU`) is present, and the `Sources:`, `Image credits:`, and `Pictures:/Facts:` lines follow `studio/RULES.md` §2.2 cleanly.
- **What fails:**
  - **Line 1 wastes the search snippet:** Leading with the parent long title + URL puts zero `Venus`, `Uranus`, `464°C`, `−224°C`, or `hottest planet` keywords in the opening 120 characters, and duplicates the parent-long CTA repeated two lines later (`Watch the full film on @OrbitWithBen...`).
  - **Paragraph 2 spoils the entire Short:** It gives away both answers (`no true surface`, `96.5% carbon dioxide`, `runaway greenhouse`) upfront instead of teasing searchers to watch.
- **Concrete rewrite (zero-cost metadata edit; keep `Sources:`, `Image credits:`, and `Pictures:/Facts:` unchanged):**
  ```text
  Why is Venus 464°C while Uranus plunges to −224°C? Compare the hottest planet in the solar system with an ice giant colder than Neptune in places—and see what actually drives the 688°C gap in real NASA and ESA imagery.

  Watch the full film on @OrbitWithBen: Every Planet Explained in 12 Minutes (Mercury to Neptune) — https://youtu.be/7WOH8YGkPgU
  ```

---

**Which would you click, and why?**
I would skip the current v01 cover in search/Related because its Venus-only frame and title-repeating `464°C VENUS VS −224°C?` copy look like a routine Venus clip, and I would click a split orange-Venus / icy-cyan-Uranus cover reading `688°C GAP` because the hot-vs-cold contrast instantly sells the comparison.

**The single change that would most raise CTR.**
Replace the Venus-only v01 custom cover (which omits Uranus, repeats the title verbatim, and clips a stray probe boom behind the `?`) with a split glowing-orange Venus / icy-cyan Uranus plate carrying 2-word non-repeating text (`688°C GAP`) inside the 16:9 centre-safe band.
