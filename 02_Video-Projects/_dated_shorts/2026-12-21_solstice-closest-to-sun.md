# Dated-event Short: December solstice, 21 December 2026 20:50 UTC (v01)

- **Job:** `J4867` (Backlog OWB: this week's dated-event Short, LEARNINGS rule 16 test). Rule 16 weekly slot kept by the `J4276` Chief review (3 of the first 4 dated Shorts cleared 236 views).
- **Prepared by:** `claudecode` (worker on the Mac mini, 5 Dec 2026). Draft for the Chief. Not a lock, not a PASS.
- **Spend:** £0. No TTS, no picture generation, no Studio, YouTube or publish change.
- **Event:** **December solstice, Monday 21 December 2026, 20:50 UTC** (16 days after this draft, inside the 10-21 day window).

## 1. Pick and overlap check (events 15-26 Dec 2026)

Checked `00_Brand/Channel-Setup/social/UPLOADS.json` (every 2026-12 and later entry), `05_Analytics/kanban/film_briefs.json`, `jobs/queue.json` (incl. AR cohort `J1356`) and `02_Video-Projects/_dated_shorts/`. No Short, open job or brief covers the solstice, perihelion or Earth's seasons. The nearest topic is Uranus's 98° tilt (`033` long `oASsmqZfWU4`, public Wed 9 Dec 18:00; Shorts 2 Jan, 6 Jan, 11 Jan 2027): a different planet, and a natural Related link (see §3).

| Candidate | UTC | Status | Decision |
|---|---|---|---|
| Geminids peak | 14 Dec | Covered: `8A81QH9kNAA`, Thu 10 Dec 11:30 | Skip |
| Ursid meteor shower peak | ~22 Dec | Not covered, but a weak shower (~10/h) and the second meteor Short in 12 days | Skip |
| **December solstice** | **21 Dec 20:50** | Not covered. Biggest search interest of the window; anyone can see the payoff | **Pick** |
| Perihelion | 3 Jan 2027 02:33 | 29 days ahead, outside the window; used inside this script as the surprise | Folded in |

**Why it fits the Apophis mould:** a calendar date everyone knows, a true surprise most people get wrong (Earth is nearly at its *closest* to the Sun when northern winter starts), one everyday scale, and a payoff anyone can check with no kit (their own noon shadow).

## 2. Facts (verified 5 Dec 2026 from official sources)

| ID | Claim used | Source | Readout |
|---|---|---|---|
| F1 | Solstice **2026-12-21 20:50 UTC** | US Naval Observatory seasons API, `https://aa.usno.navy.mil/api/seasons?year=2026` (`"tz": 0`, `"dst": false`) | `Solstice 12/21 20:50`; also `Aphelion 7/6 17:30` (2026) |
| F2 | Perihelion **2027-01-03 02:33 UTC** (13 days after the solstice) | USNO, `https://aa.usno.navy.mil/api/seasons?year=2027` | `Perihelion 1/3 02:33` |
| F3 | Earth-Sun distance at the solstice **147,164,123 km**; at the July 2026 aphelion **152,087,774 km**; at perihelion **147,104,592 km** | NASA/JPL Horizons API (`https://ssd.jpl.nasa.gov/api/horizons.api`, `COMMAND='399'`, `CENTER='500@10'`, vectors, km) at the F1/F2 instants | Solstice is **4.92 million km** (3.24%) closer than July, and only 59,531 km short of the year's closest point. Spoken: "three percent closer than July" |
| F4 | Tilt 23.4°, and tilt causes the seasons | NASA Science, Earth Facts, `https://science.nasa.gov/earth/facts/` | "Earth's axis of rotation is tilted 23.4 degrees with respect to the plane of Earth's orbit around the Sun." "This tilt causes our yearly cycle of seasons." "During part of the year, the northern hemisphere is tilted toward the Sun, and the southern hemisphere is tilted away." |
| F5 | Everyday scale: 3.24% of one metre = **3.2 cm** | Arithmetic on F3 | "three centimetres nearer a fire a metre away" |
| F6 | Longest noon shadow at the December solstice | Follows from F4: the noon Sun is at its lowest of the year for everyone north of the Tropic of Cancer on 21/22 Dec | Northern-hemisphere claim; the description says so (most of the audience is UK/US) |

Not yet checked by Gemini. A `gemini` facts pass on F1-F6 before lock would match the Geminids path (`_v02_GEMINI_FACTS.md`).

## 3. Slot

Live calendar from `UPLOADS.json` (5 Dec): Shorts Mon 14, Wed 16, Fri 18, Sat 19, Mon 21 Dec at 11:30; longs Wed 16 18:00. **Tue 15 and Thu 17 Dec are clear.**

- **Proposed slot: Thursday 17 December 2026, 11:30 UTC (London)**: 4 days 9 h before the solstice (inside 3-7 days). Thursday 11:30 is the dated-event slot used for the Supermoon (19 Nov), Moon-Jupiter (26 Nov) and Geminids (10 Dec), and nothing else on Orbit airs that day. 7 days after the Geminids Short.
- **Alternative (one only, never both):** Tuesday 15 December 2026, 11:30 UTC (6 days 9 h before).
- **Related video:** `oASsmqZfWU4` (*Uranus Facts: Why This Planet Spins on Its Side*, public from 9 Dec): tilt makes seasons, taken to the extreme.
- **Work-back for Chief routing:** Ben's watch by Mon 14 Dec; VO + assembly by Sat 12 Dec; script lock + footage clearance by Wed 9 Dec.
- **Rule 16 readout:** 7 days after publish (Thu 24 Dec), against the same bar (≥236 YouTube views).

## 4. Script and packaging

- **Title (49 chars, plain question, subject + date hook):** `Why Is December 21 Cold If Earth Is Near the Sun?`
- **Frame-0 hook caption (0.0-2.0 s, 3 words, not in title):** `**5 MILLION KM** CLOSER` (yellow: `5 MILLION KM`)
- **Cover text (no title words):** `**3%** CLOSER / STILL COLD?` (yellow: `3%`)
- **One teach overlay (DATA bar, about 5.0-8.5 s):** `JULY: 152 MILLION KM` vs `DEC 21: 147 MILLION KM`

### Spoken script (47 words by `.split()`, 48 hyphen-split tokens)

```
Earth is nearly closest to the Sun as winter starts, December twenty-first.
Only three percent closer than July, like three centimetres nearer a fire a metre away.
Tilt brings the cold: Earth leans, so the north tips away.
Look at your noon shadow: longest of the year.
```

| Line | Words | Est. window | Beat |
|---|---:|---|---|
| 1 | 12 | 0.08-4.2 s | Subject "Earth" at 0.08 s; surprise "nearly closest to the Sun" by ~1.2 s. No meta-promise |
| 2 | 15 | 4.3-9.6 s | The single everyday scale (F3/F5) |
| 3 | 11 | 9.8-13.6 s | **The answer** starts ~9.8 s (by about 13 s) |
| 4 | 9 | 13.8-17.2 s | Look-up payoff, complete sentence; then ~1.0 s tail into frame 0 |

- **Estimated length:** ~18.2 s (47 words at ~2.75 w/s + 1.0 s tail). Re-measure on the VO.
- **Loop:** "...longest of the year." runs back into "Earth is nearly closest to the Sun..." The contrast (longest shadow, yet closest Sun) is the loop.
- **Answer share:** about 54% of runtime. The Geminids lock measured 75.7% against a 16.0-19.0 s gate with a 70% answer bar. This script cannot meet a 70% bar: the answer (tilt) has to come after the surprise and the scale, and the payoff has to come last. Moving it later would mean dropping the noon-shadow payoff. **The Chief should rule which bar applies to a "why" Short whose answer is the middle line.**
- **Pre-approved trims (if VO runs over 19.0 s):**
  - **Trim A (43 words, one under the brief's 44 floor, so fallback only):** line 2 becomes "Only three percent closer than July: three centimetres nearer a fire." (11). The DATA bar still shows both distances.
  - **Trim B (41 words):** also cut "Tilt brings the cold:" to "It's tilt:" (line 3, 9 words).

## 5. Picture plan (£0, existing or public-domain footage only)

All full-bleed 9:16 (`mode: "cover"`, no blur-pad or bars), no labels baked into source frames.

| Shot | Window | Words | Source | Text |
|---|---|---|---|---|
| s01 | 0.0-2.6 | "Earth is nearly closest to the Sun..." | **NASA DSCOVR EPIC natural colour, 2025-12-21** (13 frames, 2048², public domain, `epic.gsfc.nasa.gov/api/natural/date/2025-12-21`, verified 5 Dec), fetched with the 027 tool `02_Video-Projects/027_What-If-Earth-Stopped-Spinning/07_Edit-Project/fetch_epic_v01.py --day 2025-12-21`, sequenced so Earth is turning at frame 0. Solstice lighting: the south pole lit, the Arctic in shadow | Hook caption 0.0-2.0 s |
| s02 | 2.6-4.6 | "...December twenty-first." | NASA SDO Sun motion from the 031 harvest (`031_.../07_Edit-Project/harvest_sdo_motion_v01.py`, already technically checked) | none |
| s03 | 4.6-8.6 | line 2 | Own `code_graphics.py` true-scale orbit (a near-circle, which is the point): Earth at the July and December positions with the Sun. Real NASA Blue Marble (`pool_v01/earth/GSFC_20171208_Archive_e002130.jpg`) | DATA bar (the only overlay) |
| s04 | 8.6-12.2 | line 3 starts | EPIC 2025-12-21 single frame push-in, with an own-drawn thin axis line at 23.4° | Title banner 9.3-12.2 s |
| s05 | 12.2-14.0 | "...the north tips away." | EPIC frame, slow rotation, northern hemisphere toward the dark limb | none |
| s06 | 14.0-18.2 | line 4 + tail | ISS low-Sun limb `pool_v01/iss/iss070e062746.jpg` (NASA JSC). **Gap:** no cleared footage of a real long winter noon shadow is on disk. Footage clearance (next job) should look in NASA/ESA public-domain archives first, else keep the ISS plate. No generated picture | none; tail crossfades (≤0.3 s) into s01 |

Max hold 4.2 s (s06; s03 4.0 s carries the moving DATA bar). Audio: house SFX via `scripts/sfx_kit.py`, an existing own Short bed; VO and music under the next jobs' rules.

## 6. Upload package draft (for the later packaging job; not uploaded)

```json
{
  "type": "short",
  "film": "dated_2026_12_21_solstice",
  "title": "Why Is December 21 Cold If Earth Is Near the Sun?",
  "frame0Caption": "**5 MILLION KM** CLOSER",
  "coverText": "**3%** CLOSER / STILL COLD?",
  "relatedVideoId": "oASsmqZfWU4",
  "schedule": {"publishAt": "2026-12-17T11:30:00Z", "eventUtc": "2026-12-21T20:50:00Z", "leadTimeDays": 4},
  "description": "The December solstice is at 20:50 UTC on Monday 21 December 2026: the shortest day in the northern hemisphere and the longest in the southern. Yet Earth is then about 147 million km from the Sun, nearly 5 million km closer than in July, and only 13 days before its closest point of the year (perihelion, 3 January 2027, 02:33 UTC). Distance changes by about 3 percent across the year. Seasons come from Earth's 23.4-degree tilt: in December the northern hemisphere leans away from the Sun, so the Sun stays low and your noon shadow (north of the tropics) is the longest of the year.\n\nWhat tilt does when it is taken to the extreme: Uranus Facts: Why This Planet Spins on Its Side (https://www.youtube.com/watch?v=oASsmqZfWU4)\n\nSources: US Naval Observatory, Earth's seasons 2026 and 2027 (aa.usno.navy.mil); NASA/JPL Horizons (ssd.jpl.nasa.gov/horizons); NASA Science, Earth Facts (science.nasa.gov/earth/facts/).\n\nImage credits: NASA EPIC Team / DSCOVR; NASA/SDO; NASA Goddard (Blue Marble); NASA JSC (ISS070-E-062746). Pictures: NASA imagery alongside our own scale graphics. Facts: every number is checked against the sources listed above.",
  "tags": ["winter solstice 2026", "december 21 2026", "shortest day of the year", "why is winter cold", "earth closest to the sun", "perihelion", "earth tilt seasons", "solstice", "space", "astronomy", "nasa", "orbit with ben"]
}
```

## 7. Open for the Chief

1. Lock or FIX the 47-word script; rule on the answer-share bar (§4).
2. Confirm Thu 17 Dec 11:30 UTC (or Tue 15 Dec).
3. Route: Gemini facts pass (F1-F6), footage clearance (s06 shadow gap), VO, assembly, Ben's watch by Mon 14 Dec.
