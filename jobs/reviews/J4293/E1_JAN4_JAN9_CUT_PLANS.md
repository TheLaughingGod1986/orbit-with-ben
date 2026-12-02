# J4293: OWB Jan 4–9 E1 bridge, cut-plan feasibility (PARTIAL, parked for Chief)

- **By:** `claudecode` (worker), 2026-12-01. £0, no TTS, no Flow/Vertex, no renders, no YouTube writes, no holds touched.
- **Inputs read:** `05_Analytics/tests/SHORTS_TESTS.md` §E1, `jobs/reviews/J4285/CHIEF_RULING.md`.
- **Status:** step 1 of the brief is done, step 2 is partly done (with measurements), steps 3–4 are **not finished**. The 25-min run limit, plus the blocker below, stopped me. **Nothing here is an approved cut.**

## Headline: locked long-form VO mostly cannot pass E1 gate 2 as it stands

E1 gate 2 needs the subject noun **and** a concrete surprise complete by `≤1.20 s`, with first-word onset `≤0.12 s`. I scanned every sentence in the locked-VO word timings that exist on disk (`022`, `023`, `024`, `025`, `026`, `027`, `028`, `029`) and listed the words that end by 1.20 s, with the clip starting 0.04 s before the first word. Long-form narration builds up to its point, so almost no sentence lands noun and surprise inside 1.2 s.

**Gate 3 (no silence `>0.35 s` in 0–6 s) fails on every candidate as cut.** The pauses between sentences in the long VO are 0.8–0.9 s. It can pass only if the assembler closes those pauses to `≤0.30 s` (same words and order, nothing re-voiced). **Chief call needed:** does closing pauses count as "existing locked VO" under E1?

No words.json was found for `021`, `030`, `031`, `032` or `064` (NAS `02_Video-Projects/` or the local checkout). Those films were not scanned.

## Measured candidates (offsets relative to clip in-point = first word start − 0.04 s)

| # | Subject (film) | VO source + in-point | Opening words (timed) | Gate 2 | Gate 3 as cut | Verdict |
|---|---|---|---|---|---|---|
| A | **Earth** (027) | NAS `027_What-If-Earth-Stopped-Spinning/02_Voiceover/words.json` (`earth_spin_vo_v01.mp3`), in 267.58 s | Earth[0.04–0.26] is slowing down[…–1.18] already, right now.[2.58] / The moon pulls on our oceans and raises the tides.[3.42–6.94] / As Earth turns beneath those tides, the water drags…[7.52–12.80] | **PASS** (noun 0.26, surprise "slowing down" 1.18) | max gap 0.84 s @2.58 → **fail unless pauses closed** | Strong candidate |
| B | **Betelgeuse** (029) | NAS `029_Is-Betelgeuse-About-To-Explode/02_Voiceover/words.json` (`betelgeuse_vo_v01.mp3`), in 4.54 s | That star is dying.[0.04–1.16] / So is Betelgeuse about to explode?[2.00–3.94] / And what would you see if it did?[4.48–6.10] / It is called Betelgeuse. One day it will blow itself apart…[7.22–15.4] | **PASS on timing** (surprise "dying" 1.16). The noun is "star"; "Betelgeuse" first lands at 2.86. Chief to rule whether "star" counts as the subject noun | 0.84 s @1.16 → fail unless pauses closed | Candidate, with a ruling needed |
| C | **Mars** (025) | NAS `025_Could-A-Robot-Survive-On-Mars/02_Voiceover/words.json` (`mars_robot_vo_v01.mp3`), in 10.44 s | Mars does not crush[…≈1.20] machines.[≈1.86] / It does not melt them. / It wears them down slowly… | **Borderline** (≈1.20 at the limit; the surprise is only complete at "machines" ≈1.86) | gaps 0.4–0.6 s | Fails strictly |
| D | **Sun** (022) | local `02_Video-Projects/022_Is-the-Sun-Getting-Brighter/02_Voiceover/words.json` (`parts/sun_brighter_vo_v01.wav`), in 0.00 s | The sun is getting[1.16] brighter.[1.76] / Why does it brighten while it runs down?[2.50–4.60] | **FAIL** (surprise complete 1.76) | 0.90 s gap | Fails |
| — | Proxima (026), Venus (023), light speed (024), Gliese (028) | scanned | no sentence has noun + surprise by 1.20 s. Venus would also clash with Rule 35 vs Sat 2 Jan `J4102`. Gliese already used in Test A on 19 Dec | FAIL | — | Not usable |

So from locked VO, **at most 2 subjects (Earth, Betelgeuse) pass gate 2**, and both need gate 3 met by closing pauses. That is short of the 4 the brief asks for.

## Tentative slots, if the Chief accepts A and B

| Slot | Short | Rule 35 |
|---|---|---|
| Mon 4 Jan | A Earth (027): "Is Earth slowing down right now?" (draft title, one question) | No Earth Short in the prior window ✔ |
| Wed 6 Jan (Mon 11 Jan if `J4282` Uranus S3 takes Wed 6) | B Betelgeuse (029): "Is Betelgeuse about to explode?" (draft) | ✔ |
| Fri 8 Jan / Sat 9 Jan | **Unfilled.** Needs a Chief ruling, see options below | — |

Cut 1 `≤2.6 s`: A cuts at 2.58 s ("right now." end), B at 1.16 s ("dying." end). Length 16–19 s: A runs 0–≈18.4 s ("…Every day, a tiny amount of spin is lost." would need to end before 19.0 s; with pauses closed the run through "spinning wheel." fits about 16.5 s). B runs 0–≈15.4 s raw, about 13 s with pauses closed, so it needs the next sentence ("…you could see it in the daytime sky") to reach 16 s. **The assembler must re-measure both after closing the pauses.**

## Not done (the next worker or assembly job must finish these)

1. **Frame-0 real-camera clips and their licences are not verified for any cut.** I have not opened each film's `04_Footage`/source manifest. Needed: A, native moving Earth footage (e.g. an ISS/NASA real-camera Earth-rotation clip already in 027's sources). B, a real-camera Orion/night-sky clip (e.g. an ESO time-lapse already in 029's sources), not a still push. Check `gate_shorts_open.py` against the last 10 Shorts' openings.
2. Confirm each words.json matches the **final locked** master VO, not an earlier take (the 022 file is dated 4 Oct; the masters may use pickups such as `sun_pickup_*_TAKE.json`).
3. The Teach-on-screen overlay text and exact cut lists.

## Options for the Chief (Fri 8 / Sat 9 Jan)

1. Authorise a **single short pickup line per Short** (TTS spend, so it needs the Chief, and Ben if it costs money) that opens with noun + surprise, e.g. "Mars kills robots slowly." or "The Sun is brightening." That makes C and D pass.
2. Accept closed-pause edits and the "star" noun for B. Leave Fri 8 and Sat 9 empty, or fill them with non-E1 Shorts (they would fall outside the E1 cohort, so the readout runs on n=2).
3. Have someone scan the films whose words.json is missing (`021` Saturn, `030` Apophis, `031` magnetic field, `032` Titan, `064`) once those files are found or re-transcribed (local Whisper costs £0).

## J4310 results (claudecode, 1 Dec 2026, under `CHIEF_RULING.md`)

£0. No TTS, no renders, no YouTube writes. Local faster-whisper (small.en) only. Measurements: clip in-point = first word start − 0.04 s. "Closed" = gaps between sentences set to 0.28 s (ruling 1); gaps inside a sentence are kept as they are.

### A Earth (027), Mon 4 Jan: exact cut plan

- **VO and words.json check (ruling 5): PASS.** The final long master VO is `earth_spin_vo_v02order.wav`, a span re-cut of the same `earth_spin_vo_v01` take (`_reorder_vo_v02order.py`; no new voice). The E1 lines are the same audio: v01 267.62 s = v02order 250.10 s (`words_v02order.json`). Cut from `earth_spin_vo_v01.wav` using `02_Voiceover/words.json` (v01 times).
- **Frame-0 real-camera clip (ruling 5): DSCOVR EPIC whole-Earth spin**, NASA public domain, corner label `NASA` (same as the long film's hook, `_corner_credits_v01l.py`). The earlier render `/private/tmp/owb027_epic_v01/epic_spin_v01.mp4` is **gone**. The assembler rebuilds it for £0 with `07_Edit-Project/fetch_epic_v01.py --day 2025-06-21` and then `epic_spin_v01.py --out <scratch>/epic_spin_v01.mp4` (NASA EPIC API). Rejected: `pool_v01/iss/Five_Minutes_in_Orbit.webm` (NASA, PD). It is a night pass, frame 0 is almost black (fails the textured-frame-0 rule), and ffmpeg reports the file is truncated.
- **Cut list (closed):**

| Cut t (s) | VO source (v01 s) | Line | Picture |
|---|---|---|---|
| 0.00–2.58 | 267.58–270.16 | Earth is slowing down already, right now. | EPIC spin from 0.0 s, full disc, no fade, no title. Cut 1 at 2.58 s (≤2.6) |
| 2.86–6.38 | 271.00–274.52 | The moon pulls on our oceans and raises the tides. | Real Moon (`as11-44-6667`, NASA) → tide graphic |
| 6.66–14.72 | 275.10–283.16 | As Earth turns beneath those tides, the water drags a little against the seabed, … | Long film's tide-drag code graphic / ocean plates |
| 15.00–18.08 | 284.12–287.20 | Every day, a tiny amount of spin is lost. | Return to EPIC spin (loop back to frame 0) |
| 18.08–18.6 | — | music tail | hold |

- **Length: about 18.6 s** (16–19 ✔). Gate 3: largest silence in 0–6 s is 0.30 s (inside line 1) ✔. Gate 2: Earth 0.26 s, "slowing down" 1.18 s ✔.
- **Teach overlay (on screen, 2.9–6.4 s):** `The Moon's pull is braking Earth's spin`. At 15.0 s: `Days grow ~1.8 ms longer per century`. This needs the Gemini/facts check against `01_Script/SOURCES.md` before burn-in. If it is not checked, use only the first line.
- **Pack fields:** title (draft, one question) `Is Earth slowing down right now?`; label `EARTH` from 0.0 s; credit `NASA`; film `027`; E1 cohort `yes`; gate-2 measurement `noun 0.26 s / surprise 1.18 s`.

### B Betelgeuse (029), Wed 6 Jan (Mon 11 Jan if `J4282` takes Wed 6): exact cut plan

- **VO and words.json check (ruling 5): PASS.** The master is built from `betelgeuse_vo_v01.wav` + `02_Voiceover/words.json` (`_assemble_029_full_rough_v03.py` lines 93–94; status.json: `betelgeuse_vo_v01, 515.2 s, Scribe 99.2%`). It is the only take, with no pickups.
- **Frame-0 real-camera clip (ruling 2): PASS with `harvest_v01/orion_rise_vlt.mp4`.** ESO/B. Tafreshi (twanight.org), CC BY 4.0, <https://www.eso.org/public/videos/vlttimelapseorion/> (licence page saved as `harvest_v01/ESO_LICENCE.html`; `SOURCE_POOL_v03.json` re-read 16 Oct). Real-camera time-lapse, 1920×1080, 6.85 s. Betelgeuse is visible in Orion from frame 0: the orange star at about (608, 761) px on the 1920×1080 frame, drifting to about (515, 558) by the last frame (Rigel, the Belt and M42 are also in frame). **9:16 crop x = 240–848** keeps Betelgeuse in frame for the whole clip. The `BETELGEUSE` label points at it from 0.0 s and tracks the drift. Corner credit `ESO`. **Rejected:** `orion_over_paranal.mp4` (135 mm). It shows the Belt, M42 and the Horsehead, but **Betelgeuse is not in frame**, so it fails ruling 2.
- **Cut list.** Gaps in 0–6 s are closed. The gap after 6 s stays at its raw 0.62 s, so the cut reaches 16 s without the next 14 s sentence.

| Cut t (s) | VO source (s) | Line | Picture |
|---|---|---|---|
| 0.00–1.16 | 4.54–5.70 | That star is dying. | `orion_rise_vlt` from 0.0 s, crop x 240–848, label `BETELGEUSE` from 0.0 s. Cut 1 at 1.16 s |
| 1.44–3.38 | 6.54–8.48 | So is Betelgeuse about to explode? | `sphere_dec` (ESO/Montargès, CC BY) |
| 3.66–5.28 | 9.02–10.64 | And what would you see if it did? | `lasilla_mw` (ESO real sky) |
| 5.58–7.16 | 11.76–13.34 | It is called Betelgeuse. | `sphere_jan` tight crop |
| 7.78–15.22 | 13.96–21.40 | One day it will blow itself apart, and for a few weeks it will shine so brightly … | Daytime-sky plate from the long film's pool, then back to `orion_rise_vlt` |
| 15.22–16.0 | — | music tail | hold on Orion (loop to frame 0) |

- **Length: about 16.0 s** (16–19 ✔, at the floor; if the assembler's measured VO comes out under 15.9 s, hold the tail to 16.3 s). Gate 3: largest silence in 0–6 s is 0.30 s ✔.
- **Gate 2 + ruling 2 (write into the pack next to the measurement):** `"That star is dying." surprise "dying" 1.16 s; noun "star" accepted by Chief ruling J4293-2 on condition: frame 0 real-camera night sky with Betelgeuse visible in Orion (orion_rise_vlt, ESO CC BY 4.0) and on-screen label BETELGEUSE from 0.0 s.`
- **Teach overlay (on screen, 7.8–15.2 s):** `When it goes, you could see it in daylight`. It restates the spoken line, so no new claim.
- **Pack fields:** title (draft) `Is Betelgeuse about to explode?`; label `BETELGEUSE` 0.0 s; credit `ESO`; film `029`; E1 cohort `yes`.

### Fri 8 / Sat 9 Jan: ruling 4.1 scan results

| Film | Locked VO scanned | Best opener (offsets from in-point) | Gate 2 | Note |
|---|---|---|---|---|
| 021 Saturn | `saturn_rings_vo_v03b_tightened_LOCK.wav` (archive), local Whisper small.en, exit 0 | "Every half hour, Saturn's rings lose…" → "Saturn's" ends 1.94 s. "It's raining into the planet right now." → "planet" 1.14 s, but the subject is not named (Saturn first lands at 1.94 s) | **FAIL** (strict) | It could only pass under a ruling-2-style condition (label `SATURN`, real-camera frame 0). Not claimed. Even then, only one film would pass |
| 030 Apophis | none | — | **not scannable** | No long-form VO on the NAS (studio-live `02_Voiceover` has only a README; the archive has only the Short v13a) |
| 031 magnetic field | Scribe stt v02 (v02a copies v02's stt) | no sentence lands noun + surprise by 1.20 s | **FAIL** | |
| 032 Titan | Scribe stt v02 (v02b copies v02) | "But Titan's rain is rare." → "rare" after 1.20 s | **FAIL** | |
| 064 every planet | Scribe stt v01 | "Why is Venus hotter?" → "hotter" 1.28 s | **FAIL** | Venus would also clash with Rule 35 vs Sat 2 Jan `J4102` |

**Fewer than two pass, so ruling 4.2 applies:** one pickup line per Short from the existing ElevenLabs plan credits, ≤60 credits each, no top-up, Ben Orbit Narrator `kDch6ACCIpqgQ0NsU9kk`, `eleven_v3`.

| Slot | Film | Pickup line (chars ≈ credits) | Joins to locked VO at | Picture frame 0 |
|---|---|---|---|---|
| Fri 8 Jan | 025 Mars | `Mars kills robots slowly.` (25) | `mars_robot_vo_v01` "It does not melt them. It wears them down slowly…" (after the old opener) | Real-camera Mars rover footage/stills from 025's pool, licence to verify at assembly |
| Sat 9 Jan | 022 Sun | `The Sun is getting brighter.` (28), read fast enough to end by 1.20 s | `sun_brighter_vo_v01` "Why does it brighten while it runs down?" | SDO real-camera Sun (NASA PD) |

Each pickup needs `vo_check`, a blind listen on the join, and a new words.json covering pickup + locked VO (ruling 5). If a take does not land noun and surprise by 1.20 s inside the 60-credit cap, there are no retakes past the cap: the slot falls to ruling 4.3 (an ordinary Short outside the E1 cohort, decided by 18 Dec). Rule 35 for Mars and Sun against the Jan 2–9 slate is to be checked by the vo job before it records.
