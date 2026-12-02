# Dated-event Short (LEARNINGS rule 16 test): Geminid meteor shower peak, 13–14 December 2026

- **Job:** `J4005` (Backlog OWB: this week's dated-event Short, script + packaging, park for Chief)
- **Prepared by:** `claudecode` (worker, Mac mini, 28 Nov 2026). **Draft only. Parked for Chief: script PASS and slot lock.**
- **Event:** Geminid meteor shower peak, night of **13–14 December 2026**. Predicted maximum **05:44 UTC, Monday 14 December 2026** (EarthSky). NASA lists the peak as Dec 13–14. That is 16 days after 28 Nov, inside the 10–21-day window.
- **Spend in this job:** £0. No TTS, no picture generation, no Studio or publish change.

## 1. Why this event, and the overlap check

The Roman Telescope note (`2026-12-07_roman-telescope-first-images.md`, J3299) put the Geminids off to this week's job (*"prime candidate for next week's dated-event job"*).

I checked for overlap on 28 Nov 2026 in `00_Brand/Channel-Setup/social/UPLOADS.json`, `05_Analytics/kanban/film_briefs.json`, `05_Analytics/owb/snapshots/2026-11-28.json`, the three earlier `_dated_shorts/` notes, and `00_Brand/Channel-Setup/audits/APOPHIS_REPLICATION_TEST_2026-10/` (AR cohort J1356). No open, scheduled or live Short covers the Geminids or any meteor shower. `OWB:087` (*Every Meteor Shower Explained in 10 Minutes*) is only a topic brief for a long, waiting in WIP. It does not clash, and this Short can feed into it later.

| Candidate, 8–19 Dec 2026 | Decision |
|---|---|
| **Geminid peak, 13–14 Dec** | **Pick.** IMO calls it one of *"the three strongest annual shower peaks in 2026"*, with a moon-free peak night. People can see it with their own eyes, and it fits the "look up" payoff. |
| Jupiter–Regulus, 12 Dec | Skip. The 26 Nov dated Short already covers Jupiter. |
| Asteroid 2016 NV flyby, 8 Dec | Skip. Too faint to see, the name is obscure, and we have run two asteroid Shorts recently (J3299 note). |
| BepiColombo separation, 9–10 Dec | Skip. No exact public UTC time. |
| Ursids, 22 Dec | Skip. Outside the window, and IMO says conditions are poor this year. |

**The surprise in the script:** almost every meteor shower comes from a comet, but the Geminids come from an asteroid. This is NASA's own framing (S1).

## 2. Official sources and fact table (verified live, 28 Nov 2026)

| ID | Claim used | Source | Verbatim quote |
|---|---|---|---|
| S1 | The parent body is an asteroid, not a comet | NASA Science, *Geminids*, https://science.nasa.gov/solar-system/meteors-meteorites/geminids/ | "Unlike most meteor showers which originate from comets, the Geminids originate from an asteroid: 3200 Phaethon." |
| S1 | Phaethon is 5.10 km wide, used for the "almost fifty football pitches" line (5.10 km ÷ 105 m pitch = 48.6) | same | "Phaethon is a small asteroid – its diameter measures only 3.17 miles (5.10 kilometers) across." |
| S1 | 35 km a second | same, Fast Facts | "22 miles (35 kilometers) per second" |
| S1 | "Up to 120 an hour" | same | "During its peak, 120 Geminid meteors can be seen per hour under perfect conditions." (Realistic rate under dark skies, Fast Facts: "Expect 40 to 50 meteors per hour".) |
| S1 | The trail of grit is the pieces that break off Phaethon | same | "the bits and pieces (2-3 gm/cc) that break off to form the Geminid meteoroids" |
| S1 | Peak dates and active window | same, Fast Facts | "Dec. 4 to Dec. 17, 2026 (Peak Dec. 13-14)" |
| S2 | Exact peak time | EarthSky, *Geminid meteor shower 2026*, https://earthsky.org/astronomy-essentials/everything-you-need-to-know-geminid-meteor-shower/ | "is predicted for 5:44 UTC on December 14, 2026." / "A waxing crescent moon — about 18% illuminated — will have minimal impact on meteor watching." |
| S3 | "No Moon in the way" | IMO, *2026 Meteor Shower Calendar*, https://www.imo.net/files/meteor-shower/cal2026.pdf (introduction) | "For the three strongest annual shower peaks in 2026, we find the Quadrantid peak at Full Moon and moon-free nights for the peaks of the Perseids and the Geminids." |
| S4 | New Moon on 9 Dec, first quarter on 17 Dec | Time and Date, UTC moon phases 2026, https://www.timeanddate.com/moon/phases/timezone/utc?year=2026 | "New Moon on Wednesday, 9 December 2026, 00:51" / "First Quarter on Thursday, 17 December 2026, 05:42" |

**Open fact flag for Chief:** I could not extract the text of the IMO calendar's Geminid section (its maximum time, solar longitude and ZHR) on this machine; no PDF text tool was installed. The 05:44 UTC time comes from EarthSky. Other secondary sources give 08:00 UTC or 14:00 UTC. **The script never says a clock time.** It says only "the thirteenth", meaning the night of 13–14 Dec, which NASA, EarthSky and IMO all support. Any description or pinned comment that gives a time should say "around 05:44 UTC on 14 Dec (predicted)", or a Gemini facts check should read the IMO table first.

## 3. Target slot (3–7 days before the event)

Short slots around the peak, from snapshot `2026-11-28.json` and `UPLOADS.json`:

- Mon 7 Dec 11:30: `rXKIOUoZSGg` (029 Short)
- Tue 8 Dec: no Short (long `ileYnHpLLCU` at 18:00)
- Wed 9 Dec 11:30: `lsOCcIYCud0` (028 Short)
- **Thu 10 Dec 11:30 UTC: no Short. This is the proposed slot.**
- Fri 11 Dec 11:30: `emKN9xjDswI` (029 Short)

**Proposed slot: Thursday 10 December 2026, 11:30 UTC.** That is about 3.6 days before the 05:44 UTC 14 Dec maximum, and 3.5 days before the evening of the 13th, so it is inside the 3–7-day window. It keeps the Thursday 11:30 dated-event slot used on 19 Nov, 26 Nov and 3 Dec. Nothing else airs as a Short that day, so it keeps to one Short a day. Fallback: Tue 8 Dec 11:30 UTC (5.7 days ahead, no Short that day).

- **Production runway:** 12 days (28 Nov → 10 Dec) for Chief review, VO, build, Ben's watch and upload.
- **Related video:** none on the channel yet. When `OWB:087` ships, point the Short at it.
- **Rule 16 readout (17 Dec 2026):** PASS if YouTube views at 7 days are at least 236 (2× the 118 October non-dated Short median, the same bar as J3299), or if it breaks out on Facebook/IG through the Buffer mirror.

## 4. Script and packaging (Apophis mould)

### Packaging
- **Title (45 characters, a plain question naming the subject and the date hook):** `How Many Geminids Can You See on December 13?`
  - Alt (search-led): `Where Do the Geminids Come From? (Peak Dec 13)`
- **Frame-0 hook caption (3 words, one yellow `#FFE000` keyword):** `**ROCK**, NOT COMET`
- **Cover text (2 words, none shared with the title):** `NO MOON`
- **Social copy:** hook "The Geminids aren't comet dust."; question "Are you going out on the 13th?"; alt "Geminid meteors streaking across a dark winter sky".

### VO script (51 words, about 19 s at Ben's pace of about 2.7 words a second)

| # | Line | Words | Approx. time |
|---|---|---|---|
| 1 | The Geminids come from a rock, not a comet. | 9 | 0.0–3.0 s ("Geminids" by about 0.6 s, "rock" by about 1.0 s) |
| 2 | Asteroid Phaethon, almost fifty football pitches wide, leaves a trail of grit. | 12 | 3.0–7.6 s |
| 3 | Every December, Earth ploughs through that trail at thirty-five kilometres a second. | 12 | 7.6–12.0 s |
| 4 | On the thirteenth, up to a hundred and twenty an hour, with no Moon in the way. | 13 (written "120") | 12.0–16.8 s |
| 5 | So look up, and remember: | 5 | 16.8–18.8 s, then loops to line 1 |

- **Subject and surprise inside 1 s:** "The Geminids … rock", with a moving meteor at frame 0 and no meta-promise (rules 2 and 8).
- **Everyday scale:** "almost fifty football pitches wide" (5.10 km).
- **Answer by about 13 s:** the date and rate start at about 12.0 s. The "120" number lands at about 13.5 s, which is about 72% of the runtime, so it also passes the rule 6 ≥70% start check.
- **Payoff and loop:** "So look up, and remember:" runs straight into "The Geminids come from a rock, not a comet." The loop tail is ≤1.5 s, with no end card or CTA (rule 3).
- **Spoken-number notes:** say "thirty-five kilometres a second". Phaethon is spoken "FAY-uh-thon".

### Picture plan (existing or free-licensed only, no generation)

Every shot is ≤4 s, and Cut 1 goes to a distinct scene by 2.8 s (rules 3 and 40).

| Time | Shot | Source and licence |
|---|---|---|
| 0.0–2.6 s | Real Geminid fireballs streaking across an all-sky or wide-field night camera, moving at frame 0. Caption `ROCK, NOT COMET`. | NASA Meteoroid Environment Office all-sky camera Geminid clips (NASA, public domain), or NASA SVS *Geminid Meteor Showers 2017*, https://svs.gsfc.nasa.gov/20271 (NASA, public domain) |
| 2.6–5.5 s | Asteroid Phaethon: radar images rotating (Arecibo, Dec 2017) | NASA/JPL-Caltech/Arecibo Observatory/USRA/NSF (NASA release, credit line required) |
| 5.5–7.6 s | Scale graphic: a row of football pitches beside a 5 km bar, Orbit pointing | In-house graphic or existing Orbit asset (no generation) |
| 7.6–10.0 s | Phaethon's orbit and debris stream with Earth's orbit crossing it | NASA SVS Geminid / Phaethon orbit animation (public domain) |
| 10.0–12.0 s | Meteoroid streak entering the atmosphere | NASA MEO or SVS clip, a different clip from the 0.0 s shot |
| 12.0–16.8 s | Dark winter sky with Gemini rising and meteors; caption `DEC 13 · UP TO 120/HR` | NASA MEO/SVS footage, or ESA Geminid timelapse (check the CC BY-SA credit) |
| 16.8–18.8 s | Orbit looking up at a streaking sky, then a hard cut back to the frame-0 fireball for the loop | Existing Orbit asset plus the frame-0 clip |

Exact clip IDs and credit lines still need choosing at build time and go in the film's credits/SOURCES as the playbook requires.

## 5. What Chief needs to decide
1. Script PASS, or edits to the five lines.
2. Slot lock: Thu 10 Dec 11:30 UTC (fallback Tue 8 Dec 11:30 UTC).
3. Whether to send the IMO exact-time read to a Gemini facts check before any description gives a clock time.
