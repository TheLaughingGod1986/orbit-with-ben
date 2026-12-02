# Packaging panel packet: Geminids dated Short (J4015)

- **Prepared by:** `claudecode` (worker, Mac mini), 28 Nov 2026, for job J4015. This packet only gathers the inputs. It judges nothing.
- **Source:** section 4 ("Script and package") of `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v04.md`, copied word for word from PR #1441 (branch `gemini/j4041-geminids-v04`, commit `b37d6bf18a`). That branch isn't merged yet, so the text is copied here where every critic can open it.
- **Status:** J4042 (PR #1442) ruled the v04 script KEEP for lock: the spoken lines are locked. J4044 is writing v05, which changes footage only: the payoff shot and where the caption sits. If the payoff clip changes, the clip URLs in the description's Credits paragraph will change too. Nothing else in the package changes.
- **This is a Short:** it has no custom thumbnail. Judge rubric item 2 ("thumbnail") as **frame 0 plus the cover text**. Frame 0 is the NASA ISS meteor-camera shot. A 168 px still of it, cropped and graded but with no caption yet, is on the NAS at `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids/panel_j4015/phone_71.1.png`, and the full 9:16 frame is `crop_71.1.png` in the same folder. The caption `HOW MANY METEORS?` will go over it in the upper safe zone. NASA doesn't say this meteor is a Geminid, so no caption may call it one.
- **Fixed rules** (please don't suggest changing these): no pinned comment on a Short; no Related video; 16.0–19.0 s length gate; the spoken lines are locked (J4042), so a title change has to keep matching line 1; one teaching overlay; the full ESO credit has to stay on screen.
- **Also check** (v04 asks the panel for this): would the on-screen credit `ESO/Gianluca Lombardi (glphoto.it)` be readable at phone size, and are the description's credits and its note about the edits complete?
- **Slot:** Thu 10 Dec 2026 11:30 UTC (conditional). The shower peaks on the night of 13–14 Dec.

---

## 4. Script and package

### VO (44 words; ≈17.1 s speech, ≈17.7 s cut; unchanged from v03)

| # | Line | Words | Est. time |
|---|---|---:|---|
| 1 | How many Geminids can you see? | 6 | 0.0–2.2 s (`"Geminids"` is word 3, at ≈0.8 s) |
| 2 | They're grit from asteroid Phaethon, almost sixty football pitches wide. | 10 | 2.4–6.1 s |
| 3 | Earth ploughs through its trail every year. | 7 | 6.3–8.9 s |
| 4 | Perfect skies give a hundred and twenty an hour. | 9 | 9.1–12.4 s |
| 5 | From somewhere dark, the night of the thirteenth, expect forty or fifty. | 12 | 12.65–17.1 s (**answer start ≈12.65 s, 71.5% of cut**); tail ≤0.6 s, hard loop to line 1 |

- Line 1 matches the title's question (`"How many Geminids can you see"`) and names the subject inside ~1 s.
- Line 2 surprise (an asteroid, not a comet) and everyday scale (`"almost sixty football pitches wide"`: `6,250 ÷ 105 = 59.5`; `6,000 ÷ 105 = 57.1`) are **KEEP on source** per the Chief's direct 28 Nov source read (§6 S5).
- Pronunciation notes for VO: say `"a hundred and twenty"` and `"forty or fifty"`; Phaethon is pronounced `"FAY-uh-thon"`.
- No closing call to action (`"So look up"` remains cut): the answer closes the film and loops directly into line 1.

### Packaging (J4013 Fix A & Fix B applied)

- **Title (45 characters):** `How Many Geminids Can You See on December 13?`
- **Frame-0 hook caption (one yellow `#FFE000` keyword):** `HOW MANY **METEORS**?` (upper safe zone, clear of the rising bolide head and flare in Shot 1)
- **Cover text (2 words, none shared with the title):** `DARK SKIES`
- **The one teaching overlay (12.65–16.4 s, at the answer, Shot 5):** `40–50 AN HOUR · DARK SKY` (inside the 16:9 centre band, 11–12% of band height, animates in 0.3–0.5 s)
- **Mandatory on-screen ESO credit (J4012 §2 one-off exception, `studio/RULES.md`):** `ESO/Gianluca Lombardi (glphoto.it)` — full, unaltered, readable at phone size throughout **every ESO footage segment (`6.3–17.7 s`, Shots 3–6) and across the loop seam** (over any loop overlap frames containing ESO footage; clears cleanly on the hard cut back to Shot 1 NASA footage at `0.0 s`). This is a **credit, not the teaching overlay**, kept clear of captions, the `40–50 AN HOUR · DARK SKY` overlay, meteors and Shorts UI. If it cannot fit legibly on any ESO clip at phone size, drop that clip — never omit or abbreviate it.
- **Shot 2 illustration label:** Small house corner label `Illustration` bottom-left during Shot 2 (`2.4–6.3 s`), clear of Shorts UI and captions.
- **Description (no clock time; J4013 Fix B applied):**

  > The Geminids peak on the night of 13–14 December 2026. Under perfect skies observers can see up to 120 meteors an hour; from a dark site, expect about 40 to 50. They come from asteroid 3200 Phaethon, about 6 km across, not from a comet like most showers. In the Northern Hemisphere, look from anywhere dark from mid-evening on; in the Southern Hemisphere the radiant only rises around midnight. The International Meteor Organization expects high rates over roughly 10–12 hours around the peak on the 14th. The Moon is a thin crescent that sets early, so it won't spoil the view.
  >
  > Sources: NASA Science, *Geminids* (rates, parent body, dates); NASA JPL, Small-Body Database and Arecibo radar release of 22 Dec 2017 (Phaethon's size); International Meteor Organization, *2026 Meteor Shower Calendar* (peak, hemispheres, Moon).
  >
  > Credits: Opening meteor footage: NASA / ISS Meteor Camera (NASA ScienceCasts, 288_ISSMeteorGeminids, https://images.nasa.gov/details/288_ISSMeteorGeminids ; ISS Meteor camera: NASA/CASIS/SwRI/Chiba Institute of Technology PERC). Phaethon orbit and scale graphic: Orbit With Ben illustration (based on NASA JPL Small-Body Database data). Night-sky Geminids time-lapse footage: ESO/Gianluca Lombardi (glphoto.it), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), from https://www.eso.org/public/videos/Geminidstimelapse7/ , https://www.eso.org/public/videos/Geminidstimelapse3/ , https://www.eso.org/public/videos/Geminidstimelapse6/ and https://www.eso.org/public/videos/Geminidstimelapse4/ . Edits: ESO footage cropped to vertical (9:16), trimmed, and colour-graded; NASA ISS Meteor Camera footage cropped to vertical (9:16), trimmed, lightly denoised, and colour-graded. No endorsement by ESO, Gianluca Lombardi or NASA is implied.

  *(Build note: if backup `Geminidstimelapse9` is selected for Shot 4 instead of `Geminidstimelapse3`, replace `Geminidstimelapse3/` with `https://www.eso.org/public/videos/Geminidstimelapse9/` in the description so the URLs match the exact final cut.)*

  Sentence support: S3 `"about 6 km across"` = §6 S5 (KEEP on Chief direct read, 28 Nov). S4 northern evening = NASA `"starts around 9 or 10 p.m."` and IMO `"Well north of the equator, the radiant rises about sunset, reaching a usable elevation already from the local evening hours onwards"`; southern = IMO `"In the southern hemisphere, the radiant appears only around local midnight or so."` S5 `"roughly 10–12 hours"` = IMO p. 21. Moon sentence = timeanddate moonsets (accepted by J4008; not spoken).
- **Tags:** `Geminids, Geminid meteor shower, Geminids 2026, meteor shower December 2026, how to see the Geminids, Phaethon, 3200 Phaethon, asteroid meteor shower, shooting stars, night sky, stargazing, Orbit With Ben, space shorts`
- **Social copy:** hook `"Up to 120 an hour? Here's the honest number."`; question `"Are you going out on the night of the 13th?"`; alt `"A bright meteor streaking across Earth's dark atmosphere above night-sky starfields"`.
- **Packaging panel (`J4015`):** must review v04 (including phone readability of the on-screen ESO credit and full description attribution/edits disclosure) before any package PASS. No pinned comment (Short). No Related video until a matching meteor-shower long exists.
