# Dated-event Short: Geminid meteor shower, night of 13–14 December 2026 (v03)

- **Job:** `J4011`, the script revision asked for by the J4008 independent review (`jobs/reviews/J4008/REVIEW.md` section 5, commit `2830ccf3d2`).
- **Prepared by:** `macbook-2` (worker, MacBook, 28 Nov 2026). **Revised by:** `macbook` (28 Nov 2026) per the Chief FIX on PR #1432 head `cb919642d8` (codex reopen, 16:04Z): timing arithmetic corrected, answer start brought to ≥70% of the full cut with no exception, cohort kept conditional under J4012, and the clip-4 return at 9.8 s replaced (section 8). **Draft only. Not locked for VO, picture or publication. No PASS claimed. No clip is KEEP.**
- **Earlier versions kept unchanged:** v01 `2026-12-14_geminids-rock-not-comet.md`, v02 `2026-12-14_geminids-rock-not-comet_v02.md`.
- **Spend:** £0. No TTS, no generation, no build, no YouTube, Buffer or Studio change.
- **Lock deadline:** Sat 5 Dec 2026. If the script isn't locked by then, J4005 closes no-go. Don't publish late.
- **Next:** an independent review that checks the changed lines (line 2, description S3 and S4) against JPL SBDB and the JPL 22 Dec 2017 release directly (section 7).

**What I could not do in this run:** this MacBook run had no web access (page fetches and `curl` were refused by the permission mode). So I did not re-open any source myself. Every quote below is copied from the J4008 review (read directly by `claudecode`, 28 Nov) or from the Gemini facts file (`..._v02_GEMINI_FACTS.md`), and each row says which. The successor reviewer must read SBDB, the JPL release and the ESO clip pages directly.

## 1. What changed from v02 (one line per J4008 fix)

| Fix | v02 | v03 |
|---|---|---|
| 1. Line 2 size | "almost fifty football pitches wide" (NASA Science 5.10 km) | **"almost sixty football pitches wide"**: JPL SBDB 6.25 ± 0.15 km from the Arecibo radar shown in shot 2; JPL 22 Dec 2017 release "about 3.6 miles (6 kilometers)". 6,250 m ÷ 105 m ≈ 59.5; 6,000 m ÷ 105 m ≈ 57.1. Same word count. New source S5. |
| 2. Description S3 | "about 5 km across" | **"about 6 km across"** |
| 3. Description S4 | "Look from anywhere dark after mid-evening … the broad peak lasts most of the 14th." | Evening advice scoped to the **Northern Hemisphere**; the Southern Hemisphere line follows IMO ("only around local midnight or so"); peak length now IMO's own words, high rates "over roughly 10–12 hours", with IMO named. |
| 4. Length | 50 words, ≈19.8 s, cited the stale 22–27 s band | **44 words**, ≈17.1 s of speech, tail ≤0.6 s, so the cut is ≈17.7 s, inside the **16.0–19.0 s** gate (`studio/RULES.md`, Ben 19 Nov 2026). Line 1 trimmed; line 3 back to v02's wording; line 6 ("So look up") cut so the answer is the last line; line 4's "Perfect skies" qualifier and the line-5 answer are untouched. Answer-start share: **≈71% of the full cut** (section 3). |
| 5. Shot 2 credit | `NASA/JPL-Caltech/Arecibo Observatory/USRA/NSF` | **`Arecibo Observatory/NASA/NSF`** (PIA22185; 1440×960 still and an animated GIF both exist) |
| 6. Footage | Open gap, no IDs | Exact ESO clip IDs and source intervals for every footage shot (section 5). Still **not KEEP** and still subject to the Chief's ESO credit ruling. |
| 7. IMO page label | "printed pp. 20–21 (PDF pp. 19–20)", quote not captured | Printed pp. 20–21 = **1-indexed PDF pp. 20–21**. IMO quotes pasted (section 6, S3). |
| 8. Shot 7 asset | "Orbit looking up (existing approved Orbit asset)", unnamed | **Replaced with real ESO meteor footage** (`Geminidstimelapse4`, a later stretch, 14.0 s after its first showing; section 5). No Orbit asset is needed, so none has to be named. |

## 2. Rule 16 cohort and slot

Unchanged from v02 and the J4008 review (sections 3 and 4 there). **The cohort is conditional:** it is not passed until the Chief's rule 16 readout under **J4012** at the **1 Dec 2026** checkpoint. Nothing in this file counts as that readout. Recommended slot for the Chief: **Thu 10 Dec 2026, 11:30 UTC**; fallback Tue 8 Dec 11:30 UTC. No slot lock here. If the 1 Dec readout fails, this candidate closes no-go.

## 3. Length and answer-start share (recorded against the 16.0–19.0 s gate)

- **Correction to the first v03 draft (Chief FIX):** it gave 46 words as "≈17.9 s". The right sum is 46 ÷ 2.7 = 17.04 s + five 0.2 s pauses = **18.04 s** before any tail, so a 1.0 s tail would have made 19.04 s, outside the gate. That version is gone.
- **Words now:** 44 (6 + 10 + 7 + 9 + 12), counted by whitespace. Five lines, four pauses.
- **Estimate:** 44 ÷ 2.7 words/s = 16.30 s of speech + four 0.2 s pauses = **17.10 s** to the end of "fifty". Tail after "fifty" **≤0.6 s**, then the hard loop to line 1, so the full cut is **≈17.7 s**.
- **Gate:** 16.0–19.0 s (warns outside). Under the 40 s Never line. The old 22–27 s band is no longer cited. A slower take still fits: at 2.5 words/s the speech runs 18.40 s and the cut 19.0 s, so on a slow take shorten the tail first.
- **Answer start (rule 6), against the full cut:** 32 words before line 5 = 11.85 s + four pauses = **12.65 s**. 12.65 ÷ 17.70 = **71.5%** (≥70%, no exception asked for). It holds at any reading speed because the answer is now the last line: at 2.5 words/s it is 13.60 ÷ 19.00 = 71.6%. It drops under 70% only if the tail passes about 0.97 s at 2.7 words/s, so the ≤0.6 s tail is a lock condition. Measure on the VO take and record the measured share. No PASS claimed.
- **How 70% was reached (no payoff exception):** the answer line is unchanged. "So look up" (3 words of tail-end call to action) is cut, so the answer closes the film and loops straight into the question. Line 3 goes back to v02's "Earth ploughs through its trail every year." (+1 word before the answer, already reviewed in J4008).

## 4. Script and package

### VO (44 words; ≈17.1 s of speech, ≈17.7 s cut; measure at lock)

| # | Line | Words | Est. time |
|---|---|---|---|
| 1 | How many Geminids can you see? | 6 | 0.0–2.2 s ("Geminids" is word 3, at about 0.8 s) |
| 2 | They're grit from asteroid Phaethon, almost sixty football pitches wide. | 10 | 2.4–6.1 s |
| 3 | Earth ploughs through its trail every year. | 7 | 6.3–8.9 s |
| 4 | Perfect skies give a hundred and twenty an hour. | 9 | 9.1–12.4 s |
| 5 | From somewhere dark, the night of the thirteenth, expect forty or fifty. | 12 | 12.65–17.1 s (**answer start ≈ 12.65 s, 71.5% of the cut**); tail ≤0.6 s, hard loop to line 1 |

- Line 1 now matches the title's words exactly ("How many Geminids can you see"), and still names the subject inside about 1 s. "really" and "this December" are cut; line 5 carries the date.
- Line 3 keeps v02's "ploughs through" (the first v03 draft's "crosses" is undone to put one more word before the answer).
- No closing "So look up": the answer ends the film, and the loop goes from "forty or fifty" straight back to "How many Geminids can you see?".
- Line 2 surprise (an asteroid, not a comet) stays as the reason the shower exists.
- Everyday scale: "almost sixty football pitches wide" (6.25 km ÷ 105 m ≈ 59.5; at the release's rounded 6 km, ≈57.1). Both round to "almost sixty".
- Say "a hundred and twenty" and "forty or fifty". Phaethon is said "FAY-uh-thon".

### Packaging (unchanged from v02 except the description)

- **Title (45 characters):** `How Many Geminids Can You See on December 13?`
- **Frame-0 hook caption (one yellow `#FFE000` keyword):** `HOW MANY **METEORS**?`
- **Cover text (2 words, none shared with the title):** `DARK SKIES`
- **The one teaching overlay (12.65–16.4 s, at the answer):** `40–50 AN HOUR · DARK SKY`
- **Description (no clock time):**

  > The Geminids peak on the night of 13–14 December 2026. Under perfect skies observers can see up to 120 meteors an hour; from a dark site, expect about 40 to 50. They come from asteroid 3200 Phaethon, about 6 km across, not from a comet like most showers. In the Northern Hemisphere, look from anywhere dark from mid-evening on; in the Southern Hemisphere the radiant only rises around midnight. The International Meteor Organization expects high rates over roughly 10–12 hours around the peak on the 14th. The Moon is a thin crescent that sets early, so it won't spoil the view.
  >
  > Sources: NASA Science, *Geminids* (rates, parent body, dates); NASA JPL, Small-Body Database and radar release of 22 Dec 2017 (Phaethon's size); International Meteor Organization, *2026 Meteor Shower Calendar* (peak, hemispheres, Moon).
  >
  > Credits: Meteor footage: ESO/Gianluca Lombardi (glphoto.it), CC BY 4.0. Radar images of Phaethon: Arecibo Observatory/NASA/NSF.

  Sentence support: S3 "about 6 km" = S5. S4 northern evening = NASA "starts around 9 or 10 p.m." and IMO "Well north of the equator, the radiant rises about sunset, reaching a usable elevation already from the local evening hours onwards"; southern = IMO "In the southern hemisphere, the radiant appears only around local midnight or so." S5 "roughly 10–12 hours" = IMO p. 21. Moon sentence = Gemini's timeanddate moonsets (accepted by J4008; not spoken). The ESO credit line here is a proposal only: whether a description credit satisfies ESO is the **Chief's ruling** (section 5).
- **Tags:** `Geminids, Geminid meteor shower, Geminids 2026, meteor shower December 2026, how to see the Geminids, Phaethon, 3200 Phaethon, asteroid meteor shower, shooting stars, night sky, stargazing, Orbit With Ben, space shorts`
- **Social copy:** hook "Up to 120 an hour? Here's the honest number."; question "Are you going out on the night of the 13th?"; alt "Geminid meteors streaking across a dark night sky" ("winter" dropped: the ESO clips are from Paranal, Chile, in December, which is southern summer).
- **Packaging panel:** queue after v03 lock, before any package approval. No package PASS before it. No pinned comment (Short). No Related video until a real meteor-shower long exists.

## 5. Picture plan (real footage only; no generation; nothing is KEEP)

Every shot ≤4 s; cut 1 to a different scene by 2.8 s (rule 40); one overlay only; every shot must fill 9:16 (crop and scale, never a band over blur).

| Film time | Shot | Source (exact ID and source interval) |
|---|---|---|
| 0.0–2.4 s | Real Geminid time-lapse over Paranal, meteors moving at frame 0, caption `HOW MANY METEORS?` | ESO `Geminidstimelapse4`, src 0.0–2.4 s (clip 17 s) |
| 2.4–6.3 s | Asteroid Phaethon radar images, Arecibo, Dec 2017 | NASA Photojournal **PIA22185**, credit `Arecibo Observatory/NASA/NSF`. Animated GIF preferred (motion), else the 1440×960 still with a smooth push. Check the 9:16 upscale against the 2.35× limit at build: a 1440×960 frame cropped to 9:16 is 540×960, and filling 1080×1920 needs 2.0×: inside the 2.35× FAIL line, at the 2× WARN line. Measure at build. |
| 6.3–9.1 s | Second real meteor time-lapse, a different clip from frame 0 | ESO `Geminidstimelapse7`, src 0.0–2.8 s (clip 12 s) |
| 9.1–12.65 s | Wide real night-sky time-lapse with meteors | ESO `Geminidstimelapse8`, src 0.0–3.55 s (clip 10 s) |
| 12.65–16.4 s | Real sky with meteors, with the one overlay `40–50 AN HOUR · DARK SKY` | ESO **`Geminidstimelapse10`**, src 0.0–3.75 s, https://www.eso.org/public/videos/Geminidstimelapse10/ (same 13-clip ESO series, credit and CC BY 4.0 licence per the Gemini facts file; **its page has not been read by anyone yet**, so the footage review confirms it runs ≥4 s and shows meteors in that interval). Replaces the first draft's `Geminidstimelapse4` return 9.8 s after frame 0 (Chief FIX). If clip 10 fails, use another unused series clip (1–3, 5, 6, 9, 11–13) after reading its page. Not 4, 7 or 8 here: each was shown less than 10 s earlier. |
| 16.4–17.7 s | Last real meteor shot (replaces v02's unnamed Orbit asset, FIX 8); cut back to frame 0 on the loop | ESO `Geminidstimelapse4`, src 12.0–13.3 s: a different stretch, **14.0 s** after its first showing ended (2.4 s), so it clears the "footage back within 10 s" FAIL line; clip 4 appears in 2 stretches (limit 5). Tail after "fifty" ≤0.6 s |

**Footage-return check (`studio/RULES.md` FAIL line: footage back within 10 s of a stretch already shown, or in more than 5 stretches):** clip 4 at 0.0–2.4 and 16.4–17.7 (gap 14.0 s); clips 7, 8 and 10 once each; PIA22185 once. The first v03 draft also brought `Geminidstimelapse7` back 7.6 s after its first stretch (5.4–8.4, then 16.0); that return is gone too.

**What is known about the clips** (from the J4008 review and the Gemini facts file, not re-read by me):
- `Geminidstimelapse4`: "On 14–16 December 2012 the Geminids meteor shower made a spectacular appearance over ESO's Paranal Observatory." Credit "ESO/Gianluca Lombardi (glphoto.it)". Duration 17 s (both review and Gemini read the page).
- `Geminidstimelapse7`: 12 s; `Geminidstimelapse8`: 10 s (Gemini read the pages; same series and credit).
- All 13 in the series: real-camera 4K UHD, 30 fps, CC BY 4.0. 4K 16:9 gives a 1215×2160 9:16 crop, so resolution is fine on paper.
- 4, 7 and 8 are the three whose pages someone has actually read. `Geminidstimelapse10` is added only for shot 5 (to stop clip 4 coming back early) and is unread. The other nine are not used.

**Still open (not solved by naming IDs):**
1. **Chief ruling (protected call):** `studio/RULES.md` says Shorts carry no corner credit labels; ESO requires a credit that is "clear and visible" and "not hidden or disassociated from the image footage". The Chief rules whether the description credit above is enough, whether ESO footage gets an on-screen credit exception, or whether ESO is out. If ESO is out and no other real clip clears by 5 Dec, the Short is no-go.
2. **Footage review (needs moving-video input):** watch the three named clips, check that meteors are visible at frame 0 and inside each source interval, the 9:16 crop framing (Paranal telescopes in or out of frame), time-lapse motion, and rule KEEP per clip. Adjust source intervals there; keep the film times.
3. **Fallback:** a NASA Meteoroid Environment Office clip needs an exact URL and a NASA-made check; none is named. Don't swap in an animation and call it footage.

## 6. Official sources and fact table (direct quotes)

| ID | Claim | Source | Quote | Read by |
|---|---|---|---|---|
| S1 | Parent body is an asteroid | NASA Science, *Geminids*, https://science.nasa.gov/solar-system/meteors-meteorites/geminids/ | "Unlike most meteor showers which originate from comets, the Geminids originate from an asteroid: 3200 Phaethon." | J4008 review |
| S1 | 120/hour only in perfect conditions | same | "During its peak, 120 Geminid meteors can be seen per hour under perfect conditions." | J4008 review |
| S1 | 40–50/hour (the answer) | same, Fast Facts | "Observed Under Dark Skies Expect 40 to 50 meteors per hour" | J4008 review |
| S1 | Dates | same, Fast Facts | "Active Dec. 4 to Dec. 17, 2026 (Peak Dec. 13-14)" | J4008 review |
| S1 | Northern evening start | same | "starts around 9 or 10 p.m." | J4008 review, Gemini |
| S1 | 5.10 km (**no longer used**; superseded by S5) | same | "its diameter measures only 3.17 miles (5.10 kilometers) across." | J4008 review |
| S5 | **Phaethon ≈ 6 km (line 2, description S3)** | JPL SBDB API, https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=3200&phys-par=1 | diameter `6.25`, sigma `0.15` (km); ref "Taylor et al, Arecibo Radar Observations of near-Earth asteroid (3200) Phaethon…" | J4008 review. **Successor must re-read directly.** |
| S5 | same | NASA JPL news release, 22 Dec 2017, on the Arecibo radar images of 3200 Phaethon | "about 3.6 miles (6 kilometers)" | J4008 review. **Successor must re-read directly and record the URL.** |
| S6 | Radar image credit (shot 2) | NASA Science page caption; Photojournal PIA22185 | "Credit: Arecibo Observatory/NASA/NSF" | J4008 review, Gemini |
| S3 | Maximum | IMO, *2026 Meteor Shower Calendar*, https://www.imo.net/files/meteor-shower/cal2026.pdf, printed p. 20 = PDF p. 20 | "Active: December 4–20; Maximum: December 14, 14h UT (λ⊙ = 262.2°); ZHR = 150;" and "broad moon-free maximum on December 14 centred at 14h UT." | J4008 review |
| S3 | Hemispheres (description S4) | same, p. 20 | "Well north of the equator, the radiant rises about sunset, reaching a usable elevation already from the local evening hours onwards. Observing locations at middle and northern latitudes are best suited. In the southern hemisphere, the radiant appears only around local midnight or so. It culminates near 02h local time." | Gemini (review quotes the southern sentence) |
| S3 | Peak window and plateau (description S4) | same, printed p. 21 = PDF p. 21 | "2026 December 13, 21h to December 14, 18h UT" and "The Geminids are known for their broad maximum, producing ZHR of 100 and more over roughly 10–12 hours." | J4008 review, Gemini |
| S3 | Moon-free peak | same, p. 1 | "moon-free nights for the peaks of the Perseids and the Geminids." | J4008 review |
| S4 | Moon sets early on 13 Dec | timeanddate | London 20:02 GMT, New York 20:42 EST, Los Angeles 21:00 PST; ~18–20% crescent | Gemini (accepted by J4008; not spoken) |
| S7 | ESO footage identity and licence | https://www.eso.org/public/videos/Geminidstimelapse4/ ; https://www.eso.org/public/copyright/ | "On 14–16 December 2012 the Geminids meteor shower made a spectacular appearance over ESO's Paranal Observatory." "Credit: ESO/Gianluca Lombardi (glphoto.it)"; "licensed under a Creative Commons Attribution 4.0 International License … provided the credit is clear and visible"; "The credit should not be hidden or disassociated from the image footage." | J4008 review |

**Discrepancy kept on record:** EarthSky gives 05:44 UTC on 14 Dec; IMO gives a broad maximum centred on 14h UT. Public copy gives no clock time. NASA's "nearly 24-hour broad maximum" is not used; the description uses IMO's 10–12 hours.

## 7. Handoff

- **Independent review (next):** check the changed lines against the sources directly, not against this file: line 2 "almost sixty football pitches wide" and description S3 "about 6 km" against SBDB (6.25 ± 0.15 km) and the JPL 22 Dec 2017 release ("about 3.6 miles (6 kilometers)", record its URL); description S4 against IMO pp. 20–21; the 44-word count, the 17.10 s speech estimate, the ≤0.6 s tail and the 71.5% answer-start share of the full ≈17.7 s cut. Rule KEEP or FIX with exact files. (J4013.)
- **Chief:** rule 16 readout under J4012 (1 Dec checkpoint), ESO credit placement (section 5, item 1), slot and cadence. No rule-6 exception is asked for.
- **Footage review (moving-video input, J4014):** ESO `Geminidstimelapse4` (two stretches), `7`, `8` and the unread `10` at the intervals above, plus PIA22185 GIF vs still.

## 8. Revision log (Chief FIX on PR #1432, 28 Nov 2026)

| Chief FIX | Done in this revision |
|---|---|
| Correct the 46-word timing (18.037 s plus tail, not 17.9) | Section 3 records the error. The script is now 44 words: 17.10 s of speech + ≤0.6 s tail ≈ 17.7 s. |
| No payoff exception; answer start ≥70% of the full cut, naturally | "So look up" cut, so the answer is the last line; line 3 back to v02 wording. 12.65 ÷ 17.70 = 71.5%. Answer line unchanged. No exception asked for. |
| Cohort stays conditional under J4012, 1 Dec checkpoint | Section 2 reworded; nothing here claims the cohort passed. |
| Replace the clip-4 return after 9.8 s | Shot 5 is now `Geminidstimelapse10` (page unread, flagged for J4014). The clip-7 return 7.6 s after its first stretch is also removed; the end shot is clip 4 again, 14.0 s after its first showing. |

Unchanged: description, sources, credits, packaging other than the overlay timing. v01 and v02 untouched. No spend, VO, build or public change. J4005 stays held (1 Dec 12:00Z check, 5 Dec no-go deadline).
- **Not queued here:** VO and build wait for v03 lock, footage KEEP and the Chief's rulings. Packaging panel after lock.
