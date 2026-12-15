# B-29 (RqYjADxvJy8, WW2:003): drop-off read (J5066)

Read 15 Dec 2026, by claudecode (worker). Read-only: no Studio edits, no spend. Everything here is a proposal parked for the Chief.
St Nazaire (aW1cF9DPcY8) still has no retention curve (0 rows on 15 Dec), so it stays out of scope until one appears.

## Inputs
- `retention_autopsy.py inspect RqYjADxvJy8 --window 7d --channel ww2`. The brief's `--window 28d` is not a valid flag (only 48h and 7d exist). The curve comes from the lifetime Analytics read either way.
- Analytics API, WW2 token, 28 Nov to 15 Dec: views by traffic source, the Suggested source videos, and the 100-point `audienceWatchRatio` curve. Evidence: `J5066_evidence/cohort_2026-12-15.json`.
- Three 40 s clips (20 s either side of each drop). They were cut from the NAS master `07_Edit/v01/ww2_003_b29_superfortress_v01.mp4` and mapped through the J3714 Studio trim. Live time t maps to the master like this: t < 93.749 s gives t; t < 322.637 s gives t + 89.315 s; anything later gives t + 121.942 s.
- Gemini 4 Neon High (agy) watched the clips with audio and moving video and reported AUDIO_PERCEIVED and MOTION_PERCEIVED as yes for all three. Its full report is in `J5066_evidence/GEMINI_WATCH.md`. claudecode cannot hear audio or see motion. I checked Gemini's account against the live en-GB captions (the narration lines match) and against stills taken every 2 to 4 s (the shots and hold lengths match). I also confirmed the stuck gold bar at 15:08 on a still.

## Sample size: read this first
There are 20 views in total. The curve's floor step is 0.056, which works out to about 18 retained viewers, so **one viewer is worth about 5.6 pp**. The drops below are counts of people, not trends.

| Cohort (28 Nov-15 Dec) | Views | Avg view | Avg % |
|---|---:|---:|---:|
| Suggested (stranger) | 14 | 5:10 | 21.7% |
| Search (stranger) | 2 | 12:04 | 50.7% |
| Subscriber feed (Browse, subscribers) | 4 | 1:17 | 5.4% |
| Direct / external | 0 | | |

The API does not serve a separate retention curve for each cohort. The `subscribedStatus` filter returns 400. So the curve below is all viewers together, and 16 of the 20 views are strangers.
Suggested came from 8 different videos. The largest was 1m5NZEMsgW8 with 4 views, but those averaged only 1:40. The pilot qfc6EBStOfo sent 1 view, which ran 16:35.
The Subscriber-feed viewers (4 views, 5.4%) leave fastest of any cohort. They are the likeliest cause of the opening drop.

## The real exits
I removed rewatch bumps by taking the running minimum of the curve:

| # | Live time | Loss | Inspect's ranking |
|---|---|---|---|
| 1 | 0:14-0:28 | 6 of 18 viewers (-33 pp) | #1, confirmed |
| 2 | 9:45-10:14 | 3 viewers (0.33 -> 0.17) | #2, confirmed |
| 3 | 15:00-15:28 | **not an exit**: the curve goes 0.11 -> 0.28 -> 0.17 -> 0.11, which is someone rewinding and rewatching | #3 is a rewatch artifact |

After 10:14 the curve stays between 0.11 and 0.17 (2 or 3 viewers) all the way to the end. No other single drop is bigger than one viewer: the one-viewer steps are at 0:42, 1:40, 3:34, 4:02 and 13:20.

## Per drop: what is on screen and in the voice

### Drop 1, 0:14-0:28 (opening; the known issue, baked in)
- **Picture:** the "TWO WARTIME PROGRAMMES" bar chart, dark slate, runs 0:00-0:22. It sits on `PROJECT 1 ? / PROJECT 2 ?` for the first 8 s. The $3 BILLION bar only draws at about 0:19. Then a single B-29 air-to-air photo is held for 16 s (0:23-0:38) with a very slow push.
- **Voice:** "...two secret projects that cost more than any others... One built the atomic bomb. It cost about $1.9 billion. The other built the aeroplane that would carry it. That one cost about three billion. [1.5 s pause] The most expensive weapon America made in the Second World War was not the atomic bomb."
- **Audio:** there is a faint drone and no music, and there are pauses of 1.0-1.5 s between sentences. Gemini calls the delivery flat.
- **Reading:** the first moving aircraft image arrives at 0:23, after the exits have started. The hook line itself is sound; the payoff ("not the atomic bomb") lands at 0:23-0:27, in the middle of the exit window. This matches the J4229/J4884 finding (22 s opening chart), which Rule 1 already covers for new films.

### Drop 2, 9:45-10:14 (the chapter turn into "The Battle of Kansas and Matterhorn", chapter mark 9:56)
- **Picture:** at 9:33 a 10 s R-3350 nacelle photo, then three factory photos of 4 s each. At 9:55 the picture cuts to a dim, low-contrast "OPERATION MATTERHORN" map. **The map is empty and static for 6 s (9:55-10:01)** before the route draws, then holds again, and a "CODE-NAME" box pops in at about 10:10 that repeats the title. The header spells out the code name and the route before the narrator says them.
- **Voice:** "...And that is the hidden cost of ordering a weapon off the drawing board. Every mistake you find in testing has to be corrected on hundreds of aircraft that already exist. [1.2 s] By early 1944, the plan was to send the B-29 to war that spring..."
- **Reading:** the closing line of chapter 3 makes a natural stopping point, and chapter 4 opens on an empty dark map with no sound cue. The film gives no reason to stay across the chapter turn.

### Window 3, 15:02-15:42 (not an exit, but the picture is the weakest seen)
- **Picture:** 34 s in a row (15:08-15:42) of three dark-slate text and box slides with no photo. "AT 30,000 FEET": **a gold wipe bar stays stuck inside the right edge of the label box (15:08-15:13). This is a render defect, confirmed on a still.** "THE JET STREAM OVER JAPAN" is a frozen hold of about 12 s, and its title gives away the narrator's "Today, we call it the jet stream" 14 s early. "HOW THE JET STREAM WRECKED THE PLAN" opens empty for 2 s, and two-thirds of the frame is still empty after that.
- **Voice:** "...the crews found something nobody had planned for, the wind... routinely 150 miles an hour, and sometimes over 200. Today, we call it the jet stream..."
- **Reading:** the curve does not show anyone leaving here (only 2 or 3 viewers are left). This goes into the lessons for new films, not into a fix.

## Fixes a live film allows (proposals for the Chief)
1. **Studio trim: none.** Neither drop is dead air or repeated material. In both windows the narration runs over the weak picture: the opening is the hook itself, and the empty map at 9:55-10:01 is under "By early 1944...". The 1.0-1.5 s pauses are too short to cut cleanly and would be risky. No trim qualifies under the brief.
2. **Chapters: possible, small.** The 10:00 exit falls on the chapter-4 mark. Renaming "The Battle of Kansas and Matterhorn" so it promises an outcome (for example "Rushed to war: Operation Matterhorn") is a free description edit, but it cannot be measured at this sample size. It is low priority.
3. **End screen: no change.** By the end screen 1 or 2 viewers are left (5.6% at 23:49), so there is nothing to read from it.
4. **Title/thumbnail Test & Compare: not yet.** 55 impressions at 3.64% CTR is below the 100-impression floor. The 3-way thumbnail test already ran and was stopped on 7 Dec, keeping A, "$3 BILLION" (J5113). Revisit once impressions pass about 1,000.
5. **Overall: leave the live film alone.** The bottleneck is reach (55 impressions in 17 days), not the curve. The two real exits come from baked-in picture choices that only a re-cut or a new film can fix.

## Lessons for new films (picture QA, for the Chief to route to WW2 RULES/LEARNINGS)
- **Chapter turns need a picture lift.** Do not open a chapter on an empty or dim schematic. Draw the route within 1 to 2 s of the cut.
- **Never run more than 2 dark text/box slides in a row.** 003 has 34 s at 15:08-15:42, and the 002 pilot had the same problem with flat schematic maps (J4323).
- **Slide headers must not give away the narrator's reveal** (the "JET STREAM" title, and "OPERATION MATTERHORN" plus "CODE-NAME").
- **Add a wipe-artifact check to the graphics gate.** A wipe bar left visible after its animation (g-series "AT 30,000 FEET") passed QA on 003.

## Next
- St Nazaire: run this same read once aW1cF9DPcY8 has a curve. J5066 can stay open on a capability/date hold for that, or the Chief can split it into a new job.
