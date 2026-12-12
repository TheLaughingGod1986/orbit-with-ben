# Packaging Panel Critique — Gemini
**Date:** 2026-12-12
**Reviewer:** Gemini (`gemini`, independent critic — J5645)
**Package:** OWB weekly thumbnail audit (12 Dec 2026, J5630 `v01`): three Test & Compare B challengers versus live A for **020 Jupiter (`-jmMROGoZCM`)**, **019 Andromeda (`ojk-dfOpAmw`)**, and **002 Black Hole (`3xrxdmaOwJI`)**.

## Bottom-line verdict on the batch
**Reject all three `v01` B challengers before arming Test & Compare.** None of the three is a distinct visual concept: every B recycles the exact same base plate as live A and swaps only the text — while introducing rule violations or regressions on every single film (a visible background paste seam + 4-word title repeat on Jupiter; banned threat framing + spiral-arm text overlap on Andromeda; 4-word title repeat + smaller text + photon-ring overlap on Black Hole). All three films have 5–6 lifetime views and prior tests that ended `NOT_ENOUGH_DATA`; spending 14-day test slots on text-tweaked copies of A wastes test capacity.

---

## 1. 020 Jupiter — `-jmMROGoZCM`
- **Live title:** `Why You Can't Stand On Jupiter` (31 chars)
- **Live A:** `NO FLOOR?` (left over dark starfield, Jupiter + black parachute-probe clipart on right; `thumb_preview --score`: FAIL `saturation=87.0`, `near_black=6%`)
- **Proposed B (`020_jupiter_B_v01_JUPITER-NO-FLOOR_-jmMROGoZCM.jpg`):** `JUPITER / HAS NO / FLOOR` (3 stacked lines left, same Jupiter + parachute-probe plate right; `thumb_preview --score`: PASS `saturation=102.5`, `near_black=13%`)

1. **Title: 7/10**
   - Uses a proven "body impossibility" shape, short (31 chars), familiar words (`You`, `Jupiter`), no clickbait.
   - Weak curiosity gap: most viewers already assume "because it's a gas giant" and scroll past, and it misses the higher-intent search phrasing (*"fall into Jupiter"*) and Galileo's 58-minute survival clock. Minor polish: lowercase `on`.
   - **Concrete rewrite:** `What Happens If You Fall Into Jupiter? (58 Minutes)` (51 chars).

2. **Thumbnail at phone size (168×94) — B vs Live A: 4/10 (FAIL)**
   - **Visible compositing defect:** Covering live A's text left a hard vertical seam and a reddish-brown smudged rectangular patch running straight down Jupiter's left limb (visible even at medium size).
   - **Word count, sizing & subject collision (§2.B.2, §2.A.3):** `JUPITER / HAS NO / FLOOR` is **4 words across 3 oversized lines** (~16–18% frame height each instead of 11–12%), crowding the left half so the right edges of `R`, `O`, and `R` touch/overlap Jupiter's limb and outer glow.
   - **Same plate & clipart scale cue:** Reuses live A's exact Jupiter crop and flat black parachute-probe icon with a white halo; at 168×94 the parachute reads like a pasted black clipart balloon rather than the Galileo probe.
   - **Grade barely passes:** `saturation=102.5` clears the 100 floor (improving on A's 87.0 FAIL) but sits well below the 120 target. Bottom-right duration badge area is clear (Great Red Spot sits safely above it).
   - **Concrete rewrite:** Rebuild from a clean, freshly graded high-res NASA Juno/Hubble Jupiter close-up (no paste seam, `saturation ≥ 125`, `near_black ≤ 20%`) filling the lower/right two-thirds, add a crisp realistic Galileo probe entering a storm band for true scale, and place **2 words** in a clean top band off the planet at 11–12% height: **`58`** (yellow) **`MINUTES`** (white).

3. **Title + thumbnail together: 3/10**
   - Direct §2.3 repetition: `Why You Can't Stand On Jupiter` + `JUPITER HAS NO FLOOR` repeats both the planet name and the exact premise (`can't stand` = `has no floor`). It answers its own title instead of opening a curiosity gap.
   - **Concrete rewrite:** Pair `Why You Can't Stand On Jupiter` (or the rewritten title) with **`58 MINUTES`** on the thumbnail so the title states the physical impossibility and the image adds an immediate unexplained countdown.

4. **First 30 seconds / Short hook: N/A (not provided)**
   - Only `01_Script/SOURCES.md` is present in the repo checkout; neither the 020 narration script nor the cut was supplied for this panel.

5. **Description first line and chapters: 5/10**
   - First line (*"What would you see if you fall into Jupiter? The colour is a cloud deck, not a surface..."*) mismatches the live title, spoils the payoff in sentences 2–3 (*"not a surface... metal dark with no floor"*), and omits **Watch next**, **Sources**, **Image credits**, the honest AI-production line, and 1–3 hashtags (`studio/RULES.md`). Chapters are solid story beats (`0:37 The Cloud Deck` … `8:25 What Else Has No Floor?`), aside from lowercase `0:00 The fall`.
   - **Concrete rewrite:** Replace the opening paragraph with: *"Why you can't stand on Jupiter starts with a 1995 spacecraft that plunged straight into the clouds and never hit ground. For 58 minutes, NASA's Galileo probe fell through storms, crushing pressure, and total darkness — measuring what actually waits beneath Jupiter's colourful bands."* Capitalise `0:00 The Fall` and add **Watch next**, **Sources**, **Image credits**, the AI-production line, and 1–3 hashtags.

---

## 2. 019 Andromeda — `ojk-dfOpAmw`
- **Live title:** `What Happens During the Milky Way Andromeda Collision?` (54 chars)
- **Live A:** `THIS IS ANDROMEDA` (top band over tilted Andromeda spiral; `thumb_preview --score`: PASS `saturation=130.9`, `near_black=6%`)
- **Proposed B (`019_andromeda_B_v01_ANDROMEDA-IS-COMING_ojk-dfOpAmw.jpg`):** `ANDROMEDA IS COMING` (single line across top over zoomed copy of the same Andromeda spiral; `thumb_preview --score`: PASS `saturation=117.7`, `near_black=9%`)

1. **Title: 6/10**
   - Captures the real search phrase (`Milky Way Andromeda collision`), under 60 chars, accurate.
   - Bland textbook phrasing (`What Happens During the...`) with zero twist or contradiction — ignoring OWB's own Andromeda-week evidence (`THUMBNAIL_AND_TITLE_RULES.md` §1.1) where *"Why Stars Don't Crash When Galaxies Meet"* beat generic/threat Andromeda titles.
   - **Concrete rewrite:** `Milky Way Andromeda Collision: Why Stars Don't Crash` (52 chars).

2. **Thumbnail at phone size (168×94) — B vs Live A: 3/10 (HARD FAIL)**
   - **Breaks OWB's core "Wonder, not threat" rule (§1.9 & §2.7):** `ANDROMEDA IS COMING` uses the exact doom/threat cliché explicitly banned in §2.7 (*"No threat framing. The Andromeda thumb COMING FOR US? fails this"*) and directly contradicts the film's thesis (*"Not a Hollywood smash… Stars almost never hit"*).
   - **Text overlaps the subject (§2.B.2):** B reuses the exact same galaxy image as live A, zoomed/shifted upward so `IS COMING` sits straight across the bright top-right spiral arm, hurting contrast on `COMING`.
   - **Undersized text at 168×94:** Jamming 19 characters (`ANDROMEDA IS COMING`) onto one line shrinks cap height to ~7–8% of frame height (below §2.A.3's 11–12%), making it the weakest phone-size read on `J5630_Bs_168.png`.
   - **Still no scale/collision cue (§2.A.5) and lower saturation than A:** Still a lone spiral in blue space — visually indistinguishable from live A at a glance — and saturation actually **dropped** from `130.9` (A) to `117.7` (B, below the 120 target). Bottom-right duration badge area is clear.
   - **Concrete rewrite:** Replace the lone-galaxy plate with a vivid future-Earth night-sky horizon scene showing a dark silhouetted landscape/observer beneath both the Milky Way band and a massive glowing Andromeda spiral filling the sky (true scale + collision context, `saturation ≥ 125`, `near_black ≤ 20%`), with large 3-word top-band text cleanly above the galaxy at 11–12% height: **`NO`** (yellow) **`STARS HIT`** (white).

3. **Title + thumbnail together: 4/10**
   - `What Happens During the Milky Way Andromeda Collision?` + `ANDROMEDA IS COMING` repeats `Andromeda`, injects banned threat framing instead of the film's real surprise, and fails to sharpen the collision hook.
   - **Concrete rewrite:** Pair the live collision title with **`NO STARS HIT`** over a dual-galaxy night sky — "Collision" in the title versus "NO STARS HIT" on the thumbnail creates an immediate, honest curiosity gap.

4. **First 30 seconds / Short hook (`andromeda_collision_script_master_v03.md`): 5/10**
   - Lines 3–5 start well (*"A second Milky Way is already in the sky — and it's getting closer. Not tomorrow. Not a Hollywood smash..."*), **but line 9 falls into an explicit table-of-contents agenda** (*"We ride the timeline: how the night changes first · what 'collision' actually means for stars and planets · why Earth might live through it · and what galaxy we're left inside when the dust settles"*), violating `studio/RULES.md` Lesson 7 ("no agenda or meta-promise"). No concrete number lands before the first chapter card.
   - **Concrete rewrite:** Delete line 9 and replace lines 7–9 with a concrete payoff beat before 0:20: *"Andromeda is closing at 110 kilometres a second from 2.5 million light-years away — yet when a trillion stars pass through our galaxy, almost none will ever touch."*

5. **Description first line and chapters (`11_Upload-Package/description.txt`): 5/10**
   - Opens with the search phrase (`Milky Way Andromeda collision`), but spoils the twist (*"don't smash into fireworks"*) in sentence 1, lists an agenda in sentence 2 (*"This film walks..."*), uses a threat-toned `0:00 Andromeda is already coming` chapter (mismatching the script's `The Second Spiral`), and omits **Watch next**, **Sources**, **Image credits**, and the honest AI-production line (`studio/RULES.md`).
   - **Concrete rewrite:** Rewrite the opener to: *"What happens during the Milky Way Andromeda collision? Already visible as a faint smudge 2.5 million light-years away, our neighbouring spiral galaxy is closing at 110 km/s — and over billions of years, gravity will rewrite Earth's entire night sky."* Change `0:00` to `0:00 A Second Spiral in the Sky` and add **Watch next**, **Sources**, **Image credits**, and the AI-production line.

---

## 3. 002 Black Hole — `3xrxdmaOwJI`
- **Live title:** `What Happens If You Fall Into a Black Hole?` (43 chars)
- **Live A:** `NO WAY OUT` (large 3-word top band cleanly above the glowing accretion/photon ring; `thumb_preview --score`: PASS `saturation=127.6`, `near_black=17%`)
- **Proposed B (`002_blackhole_B_v01_INSIDE-A-BLACK-HOLE_3xrxdmaOwJI.jpg`):** `INSIDE A BLACK HOLE` (single line across top over zoomed copy of the same AI black hole plate; `thumb_preview --score`: PASS `saturation=123.6`, `near_black=18%`)

1. **Title: 7/10**
   - Strong, high-volume search query, under 60 chars, familiar words (`You`, `Black Hole`), honest promise.
   - Zero differentiation in the most crowded space-YouTube query; a small channel gets buried behind million-view incumbents without a concrete hook in the tail.
   - **Concrete rewrite:** `What Happens If You Fall Into a Black Hole? (Time Freezes)` (58 chars).

2. **Thumbnail at phone size (168×94) — B vs Live A: 4/10 (FAIL — regression vs live A)**
   - **Word count & colour-rule violations (§2.B.2, §2.5):** `INSIDE A BLACK HOLE` is **4 words** (over the 2–3 word cap) with **two yellow words** (`BLACK HOLE`) instead of one yellow hook word.
   - **Smaller, cramped read vs A:** Packing 19 characters onto one line shrinks the text markedly compared to live A's bold, spacious 10-character `NO WAY OUT` at 168×94.
   - **Text overlaps subject (§2.B.2):** B zooms the exact same soft AI black hole upward so `INSIDE A BLACK HOLE` cuts straight across the top arc of the glowing photon ring and side flares (live A kept `NO WAY OUT` cleanly in dark headroom above the ring).
   - **Exact same plate, still no scale reference (§2.A.5), slightly lower saturation than A:** `saturation=123.6` vs A's `127.6` (`near_black=18%` vs `17%`); still no falling probe/astronaut silhouette to give scale or danger. Bottom-right duration badge clips only outer glow.
   - **Concrete rewrite:** Build from a sharper, higher-contrast black hole plate (graded gravitational-lensing ring with crisp horizon edge, `saturation ≥ 130`, `near_black ≤ 25%`) shifted lower-right, add a small high-contrast falling astronaut or probe silhouette near the outer glow for scale (§2.A.5), and set **2 words** in a clean dark top band completely clear of the ring at 11–12% height: **`TIME`** (white) **`STOPS`** (yellow).

3. **Title + thumbnail together: 2/10**
   - Textbook §2.3 failure: `What Happens If You Fall Into a Black Hole?` + `INSIDE A BLACK HOLE` repeats both `BLACK HOLE` and the exact premise (`Fall Into` = `INSIDE`), adding zero tension or new information. Live A (`NO WAY OUT`) is strictly stronger as a pair.
   - **Concrete rewrite:** Pair `What Happens If You Fall Into a Black Hole?` with **`TIME STOPS`** on the thumbnail so the title names the scenario and the image delivers the physics shock.

4. **First 30 seconds / Short hook (`blackhole_narration_only_v01.txt`): 3/10**
   - Severe retention killer (breaks `studio/RULES.md` Lesson 7): lines 1–9 stack six rhetorical questions and pure meta-promises (*"Today, Orbit is going to find out. This is black holes explained — not as a dry lecture, but as a cosmic journey with real emotional stakes..."*) with zero concrete facts, numbers, or payoff hints — and the actual fall doesn't begin until line 75.
   - **Concrete rewrite:** Open cold with a concrete physics surprise inside 8 seconds: *"If you fell into a supermassive black hole, you could cross the point of no return without feeling a single bump — and yet from that instant, no light or signal could ever leave you again."*

5. **Description first line and chapters (`blackhole_long_description_v01.txt`): 3/10**
   - Reads like keyword-stuffed SEO copy (*"on a black holes explained cosmic journey... In this space documentary we explore..."*), carries **12 hashtags** (rules cap at 1–3), omits **Watch next**, **Sources**, **Image credits**, and the honest AI-production line (`studio/RULES.md`), and lists **15 generic textbook chapters** (`What is a black hole?`, `Event horizon explained`, `Time dilation`) that do not match the 7 chapters in the live YouTube snapshot (`[0, 40, 170, 394, 537, 892]`).
   - **Concrete rewrite:** Rewrite the opener to: *"What happens if you fall into a black hole? Near a stellar-mass black hole, gravity shreds you before you reach the edge — near a supermassive one like Sagittarius A*, you could cross the event horizon without feeling a jolt at all."* Sync chapters to the actual live timestamps as story beats (`0:00 Crossing the Invisible Edge`, `0:40 Not a Cosmic Vacuum`, etc.), trim to 1–3 hashtags, and add **Watch next**, **Sources**, **Image credits**, and the AI-production line.

---

## Summary scores
| Film | Title | Thumb B (168px) | Title + Thumb B | Hook (0–30s) | Desc & Chapters | Ship B? |
|---|---:|---:|---:|---:|---:|---|
| 020 Jupiter (`-jmMROGoZCM`) | 7 | 4 | 3 | N/A | 5 | **NO** |
| 019 Andromeda (`ojk-dfOpAmw`) | 6 | 3 | 4 | 5 | 5 | **NO** |
| 002 Black Hole (`3xrxdmaOwJI`) | 7 | 4 | 2 | 3 | 3 | **NO** |

**Which would you click, and why?**
Live A on 002 Black Hole (`NO WAY OUT`, `3xrxdmaOwJI`) — none of the three proposed Bs beat their live A, and live A `NO WAY OUT` is the only thumbnail in the set with bold, non-repetitive 3-word copy sitting cleanly off an unmistakable subject at 168×94.

**The single change that would most raise CTR.**
Reject all three plate-recycled `v01` Bs and rebuild each challenger from a genuinely distinct, high-contrast plate with a real scale cue and a 2–3 word non-repetitive curiosity hook cleanly off the subject (`58 MINUTES`, `NO STARS HIT`, `TIME STOPS`).
