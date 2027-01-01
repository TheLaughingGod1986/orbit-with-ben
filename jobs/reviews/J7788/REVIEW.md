# J7788: independent script mark, WW2 038 B-17 Tail Gunner, NARRATION_v03.txt

Marker: claudecode (Mini Claude Code, claude-opus-5-5). Not the writer (macbook), the first marker (gemini) or the one who applied the J7764 fixes (codex).
Read: `02_Video-Projects/038_B-17-Tail-Gunner/01_Script/NARRATION_v03.txt` on ww2 PR #877 (branch `macbook/J7763`), and the scorecard rules (OWB `05_Analytics/scorecard/README.md`, `scripts/film_score.py`).
These marks were written before I opened OWB `jobs/reviews/J7765/REVIEW.md`, and I did not change them after reading it.
Timing: 2,723 words at 150 words a minute, about 18:09. Times below are word-count estimates, not measurements of a recording.

## Marks: 6 of 8, no 0. Passes at the floor.

| Check | Mark | Why |
|---|---|---|
| Opening | **1** | The question is asked at about 0:29 (line 7), inside 0:40. But line 5 (about 0:16) gives away which way the answer goes: *"Yet this cold box had its own ways to end a man's war before a bullet ever hit him."* Once a viewer hears that, "what was most likely to take him out?" is already half answered: not the bullet. The rule says the answer must not be given away in the first minute. |
| Question held | **2** | The main answer starts at line 119 (about 12:00, 66%) and the script says plainly that the last part comes with anoxia at line 149–157 (about 14:44–15:27, 81–85%). The summary is at line 159 (about 15:44, 87%). Fully answered at or after 75%. Risk: a tired viewer will feel it is answered at line 125 (about 12:10, 67%). |
| Someone to follow | **1** | Herron frames the film (lines 1–43, 69–87, 161–179), but he is mostly gone from about 3:59 to 6:00 (Stireman), 8:30 to 10:50 (Urice) and 11:26 to 16:10 (medical record: one line at 147). Across the whole answer, the part the title is about, there is nobody to follow. What is at stake for him is never in danger on screen. His closest call is a hole in a cup. "Partly." |
| Planted and paid off | **2** | At least three: the canteen cup (line 31 "Hold on to that cup. It comes back." → 161–179); the windblast (line 41–43 "Keep that windblast in mind." → 135–137); the oxygen line (25, 67 → 151–157). A fourth is sitting unused: the intercom wire (line 21) is what line 157's "interphone checks on isolated gunners" needs (fix 5). |

Must-pass first look (script only): "B-17 tail gunner" is spoken in line 1, about 0:03. The frames still have to be read on the cut.

## Second opinion: 6 out of 10 for wanting to keep watching

**Where I would leave: line 77, about 6:50.** *"On the eighteenth of September, 1944, one hundred and ten B-17s flew the Warsaw supply drop, and one hundred and five continued on to Russia for the night."* After two minutes of Stireman and the roll-call at line 69, this is a third block of numbers with nothing at stake for Herron. It tells me the film has become a mission log, and the question from 0:29 has not come up since 4:01. If I made it past that, the next soft spot is line 87 (Merseburg counts, about 8:18).

What holds: the kneeling quote (15), the twenty empty beds (85), the Williams crew's things being taken away (97), the cup. Those are the best minutes in the film, and all of them come from a person talking.

## Fixes, each with its line and the exact words

1. **Line 5 (opening, worth 1 point).** Replace *"Yet this cold box had its own ways to end a man's war before a bullet ever hit him."* with *"Any one of them could end his war."* The question at line 7 then stays open.
2. **Line 45 (question held).** This gives the answer away at 4:01. Replace *"Ask most people what took a B-17 tail gunner out of the war, and they do not think of wind or cold. They picture enemy fire tearing into the tail."* with *"Ask most people what took a B-17 tail gunner out of the war, and they picture enemy fire tearing into the tail."*
3. **Line 69 (pace).** Cut *"Because Herron and fellow gunner Joe Urice spoke in their nineties, every mission date and loss count here follows the official record."* A note on sources, spoken in the middle of the story, stops it. It can go in the description.
4. **Line 77 (where I leave).** Cut *"On the eighteenth of September, 1944, one hundred and ten B-17s flew the Warsaw supply drop, and one hundred and five continued on to Russia for the night."* and *"The next morning, over ninety B-17s bombed rail yards at Szolnok, in Hungary, then flew to Italy before heading home."* Keep Herron's own sentence: *"Herron recalled flying at ten thousand feet and spending eleven hours and twenty minutes in the air, his longest flight."* Line 79's *"that Warsaw shuttle"* then needs the word "Warsaw" to come into Herron's sentence, or it becomes *"One week before that long flight came a raid that emptied Herron's hut."*
5. **Line 157 (someone to follow and planted and paid off: puts Herron back in the answer without a new fact).** After *"and routine interphone checks on isolated gunners."* add *"For Herron, that interphone was the one wire that tied him to the rest of his crew."* This pays off line 21 ("Only an intercom wire linked him to the rest of his nine-man crew").
6. **Line 133 (someone to follow).** After *"When a suit or circuit failed at height, the heated liner stopped warming the man inside."* add *"Herron's suit was the kind he called an electric blanket."* This uses his quote from line 41 and brings him back into the 11:26–16:10 stretch.

Fixes 1–2 are small, exact-word changes ("Small fixes don't start the checks again"). Fixes 3–4 only cut. Fixes 5–6 add a sentence that rests on quotes already in the script, with no new fact. If they go in, opening should reach 2 and someone to follow could reach 2: 8 of 8 at best, and no worse than 6.

## For the Chief (held J7782)

- Passes the script bar at 6 of 8 with no 0, so recording need not wait on a rewrite. But it passes at the floor: fixes 1 and 2 are cheap, and I recommend they go in before the lock.
- I am not locking the script and not ruling on it. This is evidence for the Chief's lock decision.
- Tool-only: text and word-count timings. No audio exists yet and none was reviewed.

## After writing the marks: J7765 compared (marks unchanged)

J7765 (gemini) marked v02: opening 1, question 2, someone to follow 1, planted and paid off 2, also 6 of 8. We agree on all four marks, but not always for the same reason:
- **Opening:** J7765 took the point off v02 for the bibliography at line 9 and the seat arriving after 1:00. v03 has fixed both: the seat is at about 0:36. I take the point off v03 for something else, the giveaway at line 5, which J7765 did not flag (it recorded `answerGivenAway = false`).
- **Where a viewer leaves:** J7765 left at the start of Urice's biography (v02 line 97). v03 has cut that biography. My leave line, the Warsaw shuttle counts (v03 line 77, about 6:50), comes earlier.
- **Someone to follow:** we agree on "partly", with the same gap: Herron is missing from the medical section.
