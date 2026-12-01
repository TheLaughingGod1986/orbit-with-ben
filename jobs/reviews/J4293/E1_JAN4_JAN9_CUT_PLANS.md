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
