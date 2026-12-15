2026-12-15 — gemini

# Packaging Panel Critique: J5819 Jupiter (020) and Andromeda (019) Thumbnail B Candidates

Scope: thumbnail-only Test & Compare B candidates (`020_jupiter_B_J5818_v01.jpg` and `019_andromeda_B_J5818_v01.jpg`) judged against their live A thumbnails, `phone168_badge.png` (168×94 with bottom-right `20:00` duration badge), prior Andromeda challenger `019_andromeda_package_A_v02_ojk-dfOpAmw.jpg` (T031 draw), and `THUMBNAIL_AND_TITLE_RULES.md`. Live titles and descriptions stay unchanged and are not under review.

## Verdicts

- **OWB 020 Jupiter (`-jmMROGoZCM`, `020_jupiter_B_J5818_v01.jpg`): FIX**
- **OWB 019 Andromeda (`ojk-dfOpAmw`, `019_andromeda_B_J5818_v01.jpg`): FIX**

Neither B candidate is ready to arm. Both pass `thumb_preview.py --score` grade checks, and both clear the bottom-right duration badge, but both fail the 168×94 phone-size test by turning a YouTube thumbnail into a cluttered lecture slide stuffed with unreadable fine print, weak/off-topic insets, and shrinking the hero subject.

---

## Objective Grade & Pixel Metrics (`thumb_preview.py --score`)

| File | Grade check | Saturation | Near-black | Words on frame |
|---|---|---:|---:|---:|
| 020 live A (`-jmMROGoZCM_live.jpg`) | **FAIL** (`< 100`) | 87.3 | 7% | 2 (`NO FLOOR?`) |
| 020 candidate B (`020_jupiter_B_J5818_v01.jpg`) | **PASS** | 135.5 | 5% | **29** (`GALILEO'S LAST MINUTES` + `1995 PROBE` + `Illustration • not to scale` + 2-line NASA/OPAL credit) |
| 019 live A (`ojk-dfOpAmw_live.jpg`) | **PASS** | 130.9 | 6% | 3 (`THIS IS ANDROMEDA`) |
| 019 prior T031 (`019_andromeda_package_A_v02_ojk-dfOpAmw.jpg`) | **PASS** | 158.3 | 7% | 4 (`STARS RARELY HIT` + `NASA/JPL-Caltech`) |
| 019 candidate B (`019_andromeda_B_J5818_v01.jpg`) | **PASS** | 144.4 | 10% | **12** (`STARS RARELY HIT` + `GALEX UV VIEW` + `Not to scale` + `NASA/JPL-Caltech • composite`) |

---

## Detailed Scores (1–10) & Concrete Rewrites

### 1. Title
- **N/A (unchanged, not under review per J5965 brief).**
- Context for pairing only: Jupiter live title `'Why You Can't Stand On Jupiter'` (31 chars, body-impossibility shape); Andromeda live title `'What Happens During the Milky Way Andromeda Collision?'` (54 chars, search-question shape).

### 2. Thumbnail at phone size (168×94 with `20:00` duration badge)

#### OWB 020 Jupiter — Live A: **6/10** vs Candidate B: **4/10** (**FIX**)
- **What live A gets right and wrong:** At 168×94 (`phone168_badge.png` row 1 left), live A reads instantly: huge Jupiter on the right, giant high-contrast `NO FLOOR?` on the left, clean separation from the `20:00` badge. Its real flaws are a failing washed-out grade (`sat=87.3`), a cartoon black vector parachute pasted massively out of scale over the clouds, and slight hook overlap with the title.
- **Why candidate B fails at 168×94 (`phone168_badge.png` row 1 right):**
  1. **29 words of textbook clutter (violates §2.2 & §2.B.2):** Beyond `GALILEO'S LAST MINUTES`, the bottom-left piles up `1995 PROBE`, `Illustration • not to scale`, and a two-line 20-word NASA/ESA/STScI/OPAL credit paragraph. At 168×94, the disclaimer and credit block collapse into illegible white lint. NASA/STScI/OPAL credits belong in the description, never smeared across a 168×94 thumbnail.
  2. **The probe inset becomes an unrecognizable orange blob:** Cropping the orange-on-orange NASA painting into a dark-feathered oval turns the probe and parachute into a muddy brown egg floating next to Jupiter at 168×94. It also splits the frame into two competing round shapes and shrinks Jupiter compared to live A (§2.1: one subject, big).
  3. **Hook ambiguity without the fine print:** Without decoding `1995 PROBE`, `"GALILEO'S LAST MINUTES"` reads at a glance as Galileo Galilei the 17th-century astronomer rather than NASA's 1995 Jupiter probe.
  4. **Duration badge:** The `20:00` badge clears all text and the Great Red Spot cleanly (clips only Jupiter's dark lower-right curve).
- **Concrete rewrite (Jupiter B):** Strip every word except the main hook (delete `1995 PROBE`, `Illustration • not to scale`, and the 2-line credit block; keep credits in the description). Scale the graded OPAL Jupiter up to live A's size on the right/lower frame so it dominates at 168×94. Replace the murky oval with a crisp, high-contrast **white-bordered circular zoom callout** (thin white ring + clean pointer line to Jupiter's cloud deck—communicating "inset, not to scale" visually without fine-print disclaimers) featuring a brightly lit, clearly silhouetted probe. Change the headline to **`FELL 58 MINUTES`** (`FELL` white, `58 MINUTES` yellow) in the top-left/top band.

#### OWB 019 Andromeda — Live A: **5/10** | Prior `A_v02`: **7/10** | Candidate B: **4/10** (**FIX**)
- **Distinct-test check vs previously tested `019_andromeda_package_A_v02` (T031 draw):** **NO — not a distinct test, and visually worse than `A_v02`.** Candidate B reuses the exact same 3-word hook (`STARS RARELY HIT`), exact same yellow word (`RARELY`), exact same top-band layout, and the exact same GALEX UV Andromeda plate—merely rotated flatter and shrunk ~25–30% smaller to cram in a bottom-left `GALEX` satellite inset. Note that T031 paired `A_v02` with a changed title and ended `NOT_ENOUGH_DATA` (so `STARS RARELY HIT` was never decisively defeated on a thumbnail-only test), but candidate B neither tests a fresh visual/hook hypothesis nor improves on `A_v02`.
- **Why candidate B fails at 168×94 (`phone168_badge.png` row 2 right):**
  1. **Off-topic compliance prop (`GALEX UV VIEW`):** The video is about the Milky Way–Andromeda collision, night-sky rewrite, and whether stars/Earth survive—not the GALEX UV telescope. At 168×94, the circular cutout of a spacecraft over Earth's glowing limb looks like a random orange-and-blue sticker or unrelated planet. It adds zero truthful collision context and forces Andromeda itself to shrink.
  2. **12 words of jargon and pixel lint (violates §2.2 & §2.B.2):** `GALEX UV VIEW` is niche jargon that turns soft at 168×94; `Not to scale` and `NASA/JPL-Caltech • composite` become unreadable white noise at bottom-left.
  3. **Duration badge:** The `20:00` badge sits harmlessly in empty navy space at bottom-right.
- **Concrete rewrite (Andromeda B):** Remove the GALEX satellite circle and all three bottom-left text lines (`GALEX UV VIEW`, `Not to scale`, `NASA/JPL-Caltech • composite`). To run a **genuinely distinct** thumbnail-only test from both live A (`THIS IS ANDROMEDA`) and prior `A_v02` (`STARS RARELY HIT`), build an **Earth night-sky horizon** composition—dark silhouetted foreground horizon at the bottom (a truthful, story-relevant viewer-perspective cue directly matching chapter `4:17 When the Night Sky Rewrites` and `7:11 Would We Survive?`, with zero fake spacecraft scale) beneath a huge, richly graded Andromeda filling the sky—paired with **`EARTH SURVIVES?`** (`EARTH` white, `SURVIVES?` yellow) in the top band. *(If Chief instead specifically wants a clean thumbnail-only retest of `STARS RARELY HIT` on the unchanged live title, re-run `019_andromeda_package_A_v02` with its tiny bottom-left credit removed—never this cluttered GALEX version.)*

### 3. Title + thumbnail together
- **Jupiter Live A: 6/10** — `NO FLOOR?` reinforces `Why You Can't Stand On Jupiter` cleanly, though "stand on" and "no floor" overlap conceptually.
- **Jupiter B: 5/10** — `GALILEO'S LAST MINUTES` avoids repeating title words, which is the right instinct, but forces a split-second decode ("wait, the astronomer or the probe?") and hides the actual no-surface payoff behind the tiny `1995 PROBE` label. **Concrete rewrite:** `Why You Can't Stand On Jupiter` + **`FELL 58 MINUTES`** bridges directly from the question to the shocking real-world proof with zero ambiguity.
- **Andromeda Live A: 4/10** — `THIS IS ANDROMEDA` repeats the title's main noun and acts as a flat catalogue label with zero curiosity gap.
- **Andromeda B: 6/10** — `STARS RARELY HIT` creates a strong counter-intuitive tension against `What Happens During the Milky Way Andromeda Collision?`, but `GALEX UV VIEW` clashes with the promise by making the video look like a space-telescope profile. **Concrete rewrite:** `What Happens During the Milky Way Andromeda Collision?` + **`EARTH SURVIVES?`** over an Andromeda-in-Earth's-night-sky frame adds immediate personal stakes and a completely distinct test angle from `A_v02`.

### 4. First 30 seconds / Short hook
- **N/A** (no script or cut under review; thumbnail-only Test & Compare panel).

### 5. Description first line and chapters
- **N/A** (unchanged and explicitly not under review per J5965 brief).

---

## Which would you click, and why?
- **Jupiter:** I would still click **live A** over B because huge Jupiter + `NO FLOOR?` hits instantly at 168×94 while B reads like a cramped slide with an unrecognizable brown oval and four layers of fine print; **Andromeda:** I would click **prior `A_v02`** over both (and between live A and B, **barely live A** for clean hero presence, because B shrinks the galaxy and distracts with an off-topic GALEX sticker).

## The single change that would most raise CTR
Strip every secondary label, disclaimer, and credit line from both B thumbnails, replace Andromeda's recycled `STARS RARELY HIT` + off-topic GALEX inset with a clean Earth-horizon `EARTH SURVIVES?` frame, and replace Jupiter's muddy oval + `GALILEO'S LAST MINUTES` with an oversized Jupiter, crisp framed probe callout, and `FELL 58 MINUTES`.
