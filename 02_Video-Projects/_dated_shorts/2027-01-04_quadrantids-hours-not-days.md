# Dated-event Short (LEARNINGS rule 16 test): Quadrantid meteor shower peak, night of 3–4 January 2027

- **Job:** `J6421` (Backlog OWB: this week's dated-event Short, script + packaging, park for Chief)
- **Prepared by:** `claudecode` (worker, Mac mini, 19 Dec 2026). **Draft only: not locked, no KEEP, no PASS.** Parked for Chief: script PASS and slot lock.
- **Event:** Quadrantid maximum **03:25 UT, Monday 4 January 2027** (IMO 2027 Meteor Shower Calendar; timing uncertain by about 2.5 hours). NASA gives the peak night as **3–4 January 2027**. That is 15–16 days after 19 Dec, inside the 10–21-day window.
- **Spend:** £0. No TTS, no picture generation, no Studio, YouTube, Buffer or publish change. Text, API and metadata only: no audio heard, no motion seen, no footage watched.
- **Evidence folder:** `2027-01-04_quadrantids_evidence/`. It holds the IMO calendar text extracts (the PDF's SHA-256 is in `pdf_sha.txt`), the NASA page text, the USNO Moon JSON, the London–Paris arithmetic, the timing estimate, and the Quadrantid lines from two JPL *What's Up* transcripts.

## 1. Why this event, and the overlap check

I checked for overlap on 19 Dec 2026. I searched `00_Brand/Channel-Setup/social/UPLOADS.json`, `05_Analytics/kanban/film_briefs.json`, `05_Analytics/owb/snapshots/2026-12-19.json`, every earlier `_dated_shorts/` note and `00_Brand/Channel-Setup/audits/APOPHIS_REPLICATION_TEST_2026-10/` (AR cohort J1356) for "Quadrantid" and "meteor". Nothing mentions the Quadrantids. The only meteor Short is the Geminids one (`8A81QH9kNAA`, aired 10 Dec, 489 views on 19 Dec). That Short's surprise was "from an asteroid, not a comet". The Quadrantids also come from an asteroid, so **this script deliberately leaves that angle alone** and uses the short peak instead.

| Candidate, 29 Dec 2026 – 9 Jan 2027 | Decision |
|---|---|
| **Quadrantid peak, 3–4 Jan** | **Pick.** IMO lists it as one of the three strongest annual peaks, with "Conditions are perfect concerning the moonlight" in 2027. People can see it with their own eyes, and it has a clear "look up" payoff. |
| Perihelion, 3 Jan 02:33 UTC | Skip. The solstice dated Short (`2026-12-21_solstice-closest-to-sun_v03.md`) already uses perihelion as its contrast. |
| Last-quarter / new Moon (30 Dec, 7 Jan) | Skip. Not an event. |

**The surprise:** most showers peak for about two days, but the Quadrantid peak lasts "only a few hours" (NASA, S2).

## 2. Official sources and fact table (read live, 19 Dec 2026)

| ID | Claim used | Source | Verbatim quote |
|---|---|---|---|
| S1 | Maximum 4 Jan 2027 03:25 UT; active 28 Dec–12 Jan; ZHR 80 (60–200); V∞ 41 km/s; timing uncertain by about 2.5 h | IMO, *2027 Meteor Shower Calendar*, ed. J. Rendtel, https://www.imo.net/files/meteor-shower/cal2027.pdf (p. 4 and Table 5) | "Active: December 28–January 12; Maximum: January 4, 03h25m UT (λ⊙ = 283.°15), ZHR = 80 (can vary ≈ 60−200) … V∞ = 41 km/s" / "an uncertainty of about 0.°1 (i.e. about 2.5 hours) for the peak timing" |
| S1 | Moon not in the way | same, p. 4 and introduction | "Conditions are perfect concerning the moonlight." / "we find the Quadrantid peak shortly before New Moon" |
| S2 | **Peak lasts hours, not days** (line 1) | NASA Science, *Quadrantids*, https://science.nasa.gov/solar-system/meteors-meteorites/quadrantids/ | "Most meteor showers have a two-day peak … The Quadrantids peak, on the other hand, is much shorter — only a few hours." |
| S2 | **Why: Earth crosses a thin stream at right angles** (line 4) | same | "The reason the peak is so short is due to the shower's thin stream of particles and the fact that the Earth crosses the stream at a perpendicular angle." |
| S2 | "one small asteroid" | same | "Unlike most meteor showers which originate from comets, the Quadrantids originate from an asteroid: asteroid 2003 EH1." / "2003 EH1 is a small asteroid — its diameter measures only about two miles (three kilometers) across." (NASA adds it may be a "dead comet" or "rock comet"; the description says so.) |
| S2 | "forty kilometres a second" | same, Fast Facts | "25 miles (40.4 kilometers) per second" (IMO gives 41 km/s; "forty" is right for both) |
| S2 | Peak night 3–4 Jan 2027 | same, Fast Facts | "Dec. 28, 2026 to Jan. 12, 2027 (Peak night: Jan 3-4, 2027)" |
| S2 | Where it can be seen | same | "best viewed in the Northern Hemisphere (this shower can also be seen at latitudes north of 51 degrees south) during the night and predawn hours" |
| S2 | Lost constellation (description only) | same | "an obsolete constellation called 'Quadrans Muralis.' French astronomer Jerome Lalande created this constellation in 1795 … When the International Astronomical Union (IAU) created a list of recognized modern constellations in 1922, Quadrans Muralis was left off the list." |
| S3 | Moon phases: last quarter 30 Dec 18:59, new Moon 7 Jan 20:24 UTC | USNO, https://aa.usno.navy.mil/api/moon/phases/year?year=2026 and `?year=2027` | JSON in evidence |
| S3 | From London on 4 Jan the Moon is a 10% waning crescent that rises at 05:43 UTC, after the 03:25 peak | USNO, https://aa.usno.navy.mil/api/rstt/oneday?date=2027-01-04&coords=51.48,0.00&tz=0 | `"curphase": "Waning Crescent", "fracillum": "10%"`, Moon rise 05:43 |
| C1 | London to Paris in under nine seconds | Own arithmetic, `londonparis.txt`: haversine distance between the city centres is 343.6 km; 343.6 ÷ 40.4 = 8.50 s; ÷ 41 = 8.38 s | (Straight-line distance between city centres; nobody travels it at that speed; it is an analogy.) |

**Not claimed in speech:** any hourly rate, any clock time, the parent body's name, "dead comet", or anything about the Southern Hemisphere.

**Fact flags for the Gemini facts check:**
1. "Look up on January third" stands for NASA's "peak night Jan 3-4". The IMO maximum is 03:25 UT on **the 4th**: before dawn on the 4th in the UK and Europe, and the late evening of the 3rd on the US East Coast (22:25 EST), when the radiant is still low. Is the spoken "January third" acceptable, given that the title and description say "Jan 3–4" and give the UTC time?
2. "Earth cuts straight across the thin stream" paraphrases NASA's "crosses the stream at a perpendicular angle". Please confirm.

## 3. Target slot (3–7 days before the event)

Short and long slots around the event, from `05_Analytics/owb/snapshots/2026-12-19.json`:

- Mon 28 Dec 11:30: `Q-6vXGaL5TA` (Short)
- **Tue 29 Dec 11:30: no Short** (fallback)
- Wed 30 Dec 11:30: `Png9OaUZjg8` (Short); 18:00: `vP1BbqZ_dnM` (long)
- **Thu 31 Dec 11:30 UTC: no Short. Proposed slot.**
- Fri 1 Jan 11:30: `pFLlK5T4ABk`; Sat 2 Jan 11:30: `EGSkSBCdQX8`

**Proposed slot: Thursday 31 December 2026, 11:30 UTC.** That is 3 d 15 h 55 min before the 03:25 UT maximum, and about 3.3 days before the evening of the 3rd, so it sits inside the 3–7-day window. It keeps the Thursday 11:30 dated-event slot (19 Nov, 26 Nov, 10 Dec) and keeps to one Short a day.
- **Fallback:** Tue 29 Dec 11:30 UTC, 5 d 15 h 55 min ahead, also with no Short that day.
- **Chief call:** 31 Dec is New Year's Eve. If you expect thin traffic that day, take the 29 Dec fallback. Either slot makes 30 Dec–2 Jan (or 28–30 Dec) a run of consecutive Short days.
- **Runway:** 12 days to 31 Dec (10 to 29 Dec), across Christmas, for facts, lock, VO, build, Ben's watch and upload.
- **Related video:** none on topic. The Geminids Short `8A81QH9kNAA` is a meteor neighbour. The publishing job decides.
- **Rule 16 readout (7 Jan 2027):** PASS if views at 7 days are at least 236 (the J3299/J4005 bar: 2× the October non-dated Short median), or if it breaks out on Facebook/IG through the Buffer mirror. Context: the Geminids Short has 489 views and the Moon–Jupiter Short has 1,205 (snapshot of 19 Dec).

## 4. Script (Apophis mould)

### Spoken script (46 words by `.split()`)

| # | Line | Words | Est. window at 2.7 w/s |
|---|---|---:|---|
| 1 | Quadrantid meteors peak for hours, not days. | 7 | 0.00–2.59 s |
| 2 | The grit, from one small asteroid, hits our air at forty kilometres a second: that's London to Paris in under nine seconds. | 22 | 2.79–10.94 s |
| 3 (question) | So why so brief? | 4 | 11.14–12.62 s |
| 4 (**answer** + payoff) | Earth cuts straight across the thin stream. Look up on January third, because | 13 | **12.82**–17.64 s; tail ≤0.6 s; hard loop to line 1 |

- **Length:** about 18.24 s, inside 17–20 s. I estimated this the same way as the Geminids and solstice locks: 2.7 words a second, 0.2 s at each of the three line breaks, and a 0.6 s tail.
- **Answer start:** about 12.82 s, which is **70.3%** of the runtime and under 13.0 s. **Honest margin:** the share stays at 70.2–70.3% for any steady pace from 2.6 to 2.9 words a second. At 2.6 words a second, though, the answer starts at 13.29 s, which misses the 13 s target (`timing_estimate.txt`). The real word timestamps decide. A take that fails is re-read; it is never padded or relabelled.
- **Subject and surprise inside 1 s:** the subject "Quadrantid" is spoken at 0.0–0.6 s. The surprise words "hours, not days" land at **about 1.3–2.6 s**, so the surprise is *not* spoken inside 1.0 s. The frame-0 caption `**HOURS**, NOT DAYS` shows it from 0.0 s, with a moving meteor sky (rule 8). The lock reviewer rules on this, as for the solstice opening.
- **Everyday scale:** "London to Paris in under nine seconds" (343.6 km at 40.4 km/s).
- **Payoff and loop, read as one passage:** "…Look up on January third, because / Quadrantid meteors peak for hours, not days." Line 1 also works as a standalone opener. No end card, no CTA, loop tail ≤1.5 s (rule 3).
- **Pronunciation:** "QUAD-ran-tid" (kwod-RAN-tid is also heard; Ben should pick one and keep it). Read "January third" exactly as written: "January *the* third" adds a word and pushes the answer start later. Say "kilometres", British.

## 5. Picture plan (existing or free-licensed only; nothing is KEEP; every shot ≤4 s; 1080×1920)

| Shot | Window | Words under it | Source and licence | Status |
|---|---|---|---|---|
| s01 | 0.00–2.59 | "Quadrantid meteors peak for hours, not days." | **Real Quadrantid footage needed: GAP A.** Candidates, metadata only (nothing watched): NASA/JPL *What's Up: January 2024* (`JPL-20240101-WHATSUf-0001-Whats_Up_January_2024`, Quadrantid segment about 0:15–0:51 by its transcript) and *What's Up: January 2025* (`JPL-20241230-WHATSUf-0001-Whats_Up_January_2025cc`, about 2:31–3:00), on images.nasa.gov. NASA/JPL media, credit NASA/JPL-Caltech. The builder must confirm that the window shows real sky with meteors, **not a labelled chart** (labelled assets failed J2369), and that it is not presenter footage. Caption `**HOURS**, NOT DAYS` (3 tokens). | To find and check |
| s02 | 2.79–6.6 | "The grit, from one small asteroid, hits our air at forty kilometres a second:" | One meteor streak entering the atmosphere. **Do not reuse** `288_ISSMeteorGeminids`: the Geminids Short used it three weeks earlier and its title names a different shower. Look for an MEO all-sky fireball clip or a different ISS meteor clip. | GAP B |
| s03 | 6.6–10.94 | "that's London to Paris in under nine seconds." | Own `code_graphics.py` scale graphic: a straight line from London to Paris on a plain real-Earth plate (Blue Marble, NASA/GSFC/Reto Stöckli), with a dot crossing it in sync. **DATA bar** (the one teaching overlay): `344 KM IN 8.5 S`. | Own graphic, to build |
| s04 | 11.14–14.5 | "So why so brief? Earth cuts straight across the thin stream." | Own orbit graphic: a thin stream crossed at right angles by Earth's orbit, unlabelled. Plain own-drawn Sun disc. The 2003 EH1 orbit is from the JPL Small-Body Database (to read at build). | Own graphic, to build |
| s05 | 14.5–18.24 | "Look up on January third, because" + tail | A real dark winter sky looking north-east, with meteors if possible. This must be a **different asset from s01**, or a window at least 10 s away from it. Then a hard cut back to the s01 frame for the loop. Orbit looking up (existing Orbit asset) can open the shot. | GAP C (same search as A) |

**Footage search log (bounded):** images.nasa.gov `q=quadrantid` and `description=quadrantid`: only the three JPL *What's Up* January episodes (2022, 2024, 2025). `q=meteor camera` and `q=fireball all sky`: 0 video hits. ESO video search "quadrantid": 0. Commons file search "Quadrantid" with filetype:video: no Quadrantid file. A second Commons search returned `cirrussearch-too-busy-error`, so it was **not completed**. The ESO Geminid time-lapses used on 10 Dec are the wrong shower for s01 and s05. This search took about 6 minutes, leaving about 14 of the usual 20-minute budget for the build job.

## 6. Packaging (for the later independent panel; no PASS)

- **Title (44 characters, a plain question naming the subject and the date hook):** `Why Is the Quadrantid Peak So Short? Jan 3–4`
  - Alt (visibility-led): `Can You See the Quadrantids on January 3–4?`
- **Frame-0 caption (3 tokens, shares no word with the title, yellow `#FFE000` keyword):** `**HOURS**, NOT DAYS`
- **Cover text (shares no word with the title):** `BLINK AND **MISS IT**`
- **Title banner:** about 9.0–12.2 s, ending 0.6 s before the answer at about 12.82 s.
- **Teaching overlays:** the DATA bar in s03 only. **No on-screen credits**; credits go in the description.
- **Social copy:** hook "Most meteor showers peak for two days. This one: a few hours."; question "Are you up before dawn on 4 January?"; alt "Meteors streaking across a dark winter sky".

### Description draft (not uploaded)

> The Quadrantid meteor shower peaks on the night of 3–4 January 2027. The International Meteor Organization predicts the maximum at about 03:25 UTC on 4 January, give or take about 2.5 hours. That is before dawn in the UK and Europe, and late on the evening of 3 January on the US East Coast, when the radiant is still low. Most showers have a peak about two days long. The Quadrantids' peak lasts only a few hours, because their stream of particles is thin and Earth crosses it at right angles. They hit the atmosphere at about 40 km a second. Their parent is the small asteroid 2003 EH1, about 3 km across, which may be a dead comet. In 2027 the Moon is a thin crescent that rises after the peak, so it won't spoil the view. The shower is named after Quadrans Muralis, a constellation created in 1795 and left off the IAU's official list in 1922. Its stars lie between Boötes and Draco, near the end of the Big Dipper's handle. Best from the Northern Hemisphere.
>
> Sources: International Meteor Organization, *2027 Meteor Shower Calendar*; NASA Science, *Quadrantids*; US Naval Observatory (Moon).
>
> Credits: [filled at build from the cleared clips].

### Upload package draft (provisional)

```json
{
  "type": "short",
  "film": "dated_2027_01_04_quadrantids",
  "version": "v01",
  "title": "Why Is the Quadrantid Peak So Short? Jan 3–4",
  "frame0Caption": "**HOURS**, NOT DAYS",
  "coverText": "BLINK AND **MISS IT**",
  "relatedVideoId": "UNSET (publishing job decides; 8A81QH9kNAA Geminids is the meteor neighbour)",
  "schedule": {"publishAt": "PROVISIONAL 2026-12-31T11:30:00Z", "fallback": "2026-12-29T11:30:00Z", "eventUtc": "2027-01-04T03:25:00Z"},
  "tags": ["quadrantids 2027", "quadrantid meteor shower", "meteor shower january 2027", "january 3 2027", "meteor shower tonight", "2003 EH1", "space", "astronomy", "orbit with ben"]
}
```

## 7. What the Chief needs to decide

1. Script PASS, or edits to the four lines. The two honest weak points are the surprise landing at about 1.3–2.6 s, carried at 0.0 s by the caption, and the 70.3% answer start, which has thin margin.
2. Slot lock: Thu 31 Dec 11:30 UTC, or the Tue 29 Dec fallback because of New Year's Eve.
3. Send the two fact flags in §2 to a Gemini facts check (`agy`) before the lock.
4. Queue the footage search for GAPs A–C before VO, because a Quadrantid-specific frame 0 is the one shot not yet cleared.
