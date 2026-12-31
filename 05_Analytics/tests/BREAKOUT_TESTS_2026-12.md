# Breakout tests, December 2026

Ben, 10 Dec 2026: *"Ok let's do some test"*. This came after `05_Analytics/BREAKOUT_CHANNELS_2026-12-10.md`, which found that new faceless channels break out with one repeated title formula and a curiosity or human hook, not a search phrase.

**Plan in force (Ben, 16 Dec 2026, in chat: *"can we remember this plan and not another"*).** For Field Order History these tests are the plan until the Thu 24 Dec readout. No agent proposes or starts another FOH plan before then; the 19 Dec kickstart check (`J5380`) feeds this readout. Recorded in ww2-channel `studio/RULES.md`.

**Part two (Ben, 16 Dec 2026: yes).** One title formula on six FOH films in a row, from the P-38 film on Tue 29 Dec, with one sharper channel promise; about 25 minutes each (longer films need the voice-plan upgrade, Ben's money call). The 24 Dec readout names the formula (`J5436`); `J6211` applies it; `J6212` reads the run at the end of January (about Tue 26 Jan). The board shows the whole plan at `#plan` (Overview → Plans).

**When the results land (London):**
- Thu 17 Dec, about 17:10: Stuka 48-hour read (`J5092`).
- Sat 19 Dec: Torpedoes 7-day read after the relaunch (`J5075`) and Mosquito's first-week views (`J5380`).
- Mon 21 Dec: Dambusters 48-hour read, if it airs Sat 19 Dec.
- Tue 22 Dec: Stuka 7-day views.
- **Thu 24 Dec: Hobart's Funnies 48-hour read and the full readout to Ben (`J5436`).**
- Later: Dambusters and Hobart's 7-day views (26 and 29 Dec); the storyteller-voice film after the 30 Dec credit reset.

**Question:** do curiosity and human-hook titles, and people-led stories, get our films shown and clicked when search-first titles don't?

**Cost:** £0 beyond credits already on the plans. Dambusters and Hobart's Funnies already have passed narration, so neither needs ElevenLabs credits.

## The tests

| # | Channel | Film | Air (London) | What changes | Control |
|---|---|---|---|---|---|
| 1 | FOH | 018 Stuka `YR4Hbvg5-iw` | Tue 15 Dec 17:00 | Title becomes a curiosity hook. The search phrase moves to description line 1. Thumbnail unchanged. | 006 Mosquito (Sat 12 Dec) keeps its search-led title |
|  2 | FOH | 014 Dambusters `-wX7mzNM4DY` | Sat 19 Dec 17:00 *(public `2026-12-19T17:00:13Z`, `J6268`)* | Held under the 6/6 search rule; released as a person-led hook film about Barnes Wallis (`TITLE_v02` live via `J6282`). **Same-night thumbnail swap (`J6456`, verified `2026-12-19T22:57:54Z` / `14:57:54 PT`):** live single A (`IT BOUNCED`, `79efa88e`, `v=6b23c296`, 0 views 5 h in) swapped to single picked E1 (`60 FEET HIGH`, `IWM FLM 2340`, `a7361763`, `v=6b270bf1`, no Test & Compare; title/description/everything else unchanged; Chief ruling `J6454`, pick `J6455` PR #2143; `20 Dec PT` is the first complete post-swap day; `J6269` reports `19 Dec PT` old-thumb day and `20 Dec PT` new-thumb day separately). | 004 *(Torpedoes `54sAav3iMQw` single-thumbnail swap to T2 `12 HITS` verified 2026-12-19T23:31:36Z, `J6459`, `ww2-channel` PR #520, no Test & Compare, title unchanged; 004's locked 48 h comparison figures unaffected; 7 d post-swap read `J6465`, 20–26 Dec PT)*, 005 *(St Nazaire `aW1cF9DPcY8` single-thumbnail swap to N3 `4 TONS` verified 2026-12-19T23:30:58Z, `J6459`, `ww2-channel` PR #520, no Test & Compare, title unchanged; 005's locked 48 h comparison figures unaffected; 7 d post-swap read `J6464`, 20–26 Dec PT)*, 015 *(Higgins `FY9D-R2ORPo` single-thumbnail swap to D1 `WOODEN BOAT` verified 2026-12-18T10:42:07Z, `J6351`, `ww2-channel` PR #514, no Test & Compare, title unchanged; 015's locked 48 h comparison figures unaffected; post-swap read `J6359`, 19–20 Dec PT)*, Mosquito  |
| 3 | FOH | 010 Hobart's Funnies `vmGsNriZV4g` | Tue 22 Dec 17:00 *(Private, scheduled `2026-12-22T17:00:00Z`, `J5516`/`J5536`)* | Held under the 6/6 search rule; released as a person-led hook film about Percy Hobart. **Pre-launch thumbnail swap (`J6509`, verified `2026-12-20T12:36:07Z` / `04:36:07 PT`):** single portrait A (`FIRED. RECALLED.`, `f73c8fab`, `v=6b1c430c`) swapped to single machine Option B (`43 STEEL CHAINS`, `IWM H 38079` Sherman Crab flail tank, `f00bf431`, `v=6b27cbb7`, maxres PSNR `38.95 dB`, no Test & Compare; title, description, schedule, end screen, captions and Altered=Yes untouched; Chief ruling `claude`, 20 Dec 2026; receipt `J6509_THUMBNAIL_SWAP_READBACK.json`) so the person-led title is the cleaner test variable alongside the machine-led risers. | as above |
| 4 | HOS | 011 Anesthesia | Thu 17 Dec 18:00 (fallback Thu 24 Dec) | The human story behind the discovery as the title hook, taken from the film's own script | HOS 008 to 010 |
| 5 | Orbit | SLEEP01 sleep film | Sat 12 Dec 18:00 | Already the sleep-channel format (The Cosmographer, The Sleepy Space Channel) | Orbit's single-question longs |
| 6 | Orbit | 064 "Solar System Explained: Every Planet in 12 Minutes" | Wed 16 Dec 18:00 | Already the Bluntly Explained format | as above |
| 7 | FOH | 004 Torpedoes `54sAav3iMQw` (live since 30 Nov; 14 impressions and 1 view in its first 11 days) | Packaging reset done Fri 11 Dec, verified 19:39Z (J5080; planned for Sat 12 Dec, run a day early) | A curiosity title from the film's opening, "Why 15 Torpedoes Couldn't Sink One Japanese Tanker" (vidIQ title score 95, against 84 for the live title), plus the Chief-passed '12 HITS' submarine thumbnail. The stalled 3-way test ends under Ben's 30 Nov rule. The description gets a new opening with the search phrase. Ben, 11 Dec, in chat: "Maybe we can work on this one ... trying to adjust the title, maybe thumbnail." | its own first 11 days |
| 8 | FOH | The next Field Order History long narrated after the voice change (J5550; most likely after the 30 Dec credit reset) | its normal slot | Narrated in the **storyteller** voice (Ben's Orbit pick A: the most expressive setting plus delivery cues, words unchanged) instead of FOH's pick D. Ben, 11 Dec, in chat: "Yes add the storyteller test on the next FOH film" | FOH longs narrated in D or today's voice |

Tests 2 and 3 publish films below the FOH 6/6 score rule (Ben, 2 Dec). That is deliberate: the rule's reliance on search demand is one of the things being tested.

## Proposed titles

Each comes from the film's own narration. The listing job confirms them, and they keep the channel's honesty rules: no fear framing, no hedges, and no copied titles.

- **018 Stuka:** "The Dive Bomber Built to Pull Out Even If Its Pilot Blacked Out". Narration: "fly itself back into the sky even if its pilot blacked out at six G". Description line 1 starts "Ju 87 Stuka:".
- **014 Dambusters:** "The Engineer Who Tested a Dam-Busting Bomb With His Children's Marbles". Narration line 25: Wallis "borrowed his children's glass marbles and fired them with a catapult across a tin tub of water".
- **010 Hobart's Funnies:** "Britain Forced Out Its Best Tank General. Then It Needed Him for D-Day". Narration lines 15 and 17: forced into retirement in March 1940, served as a Home Guard lance-corporal, then recalled by Churchill.
- **HOS 011:** "The Dentist Who Proved Anesthesia After Students Called It a Fake" (65 chars; replaces "Anesthesia: The Day Surgery Stopped Hurting"; HOS PR #1025). Locked narration v02 lines 13, 74, 76–80, 101 ("The students in the room called it a humbug. A fake. But Wells's old business partner was in that room. A young dentist called William Morton... walked into the same Boston hospital, carrying a glass globe") and SOURCES_v01.md rows 6, 7, 13. Description v02 line 1 starts "How the first anesthesia was proved in public — and what surgery before anesthesia was really like." vidIQ title score, 31 Dec 2026: new 93, old 83 (10 credits). Locked for the 11 February upload. A search of 25 results found no film with this title; the nearest are about Horace Wells being called a fraud (a 39-second Short, 801 views, and a 10-minute film, 12 views).

## Pass marks (read 48 h after each launch, from Studio)

| Measure | FOH baseline | Pass |
|---|---|---|
| Times shown in 48 h | 6 to 52 (004, 005, 015) | **300+** |
| Click rate in 48 h | 0 to 1.2% | **3%+** |
| Views in 7 days | 10 to 86 | **100+** |

For Orbit and HOS, compare with each channel's median long. Orbit's 48-hour reads run 15 to 60 for recent longs. One pass is a signal, not a verdict. A pass on 2 of the 3 FOH films changes our title and topic rules.

## Correction to tests 2 and 3 (Ben, 22 Dec 2026)

Ben: *"Sounds like the test is a bit off as the title should be related to the film, so future test if we were to try a people led title the video would follow."*

He is right. Tests 2 and 3 fitted a people-led title to a film that was already written about a machine:

| Test | Film | Title's story starts in the film | Fair test of its title? |
|---|---|---|---|
| 1 | Stuka | 0:36 or earlier (pilot blacking out) | Yes |
| 2 | Dambusters | 3:36 (the marbles) | No |
| 3 | Hobart's Funnies | one line at 0:51, properly at 3:02 | Partly |

- **The readout must not say people-led films fail.** Tests 2 and 3 can only show what happens when title and film do not match. Test 1 is the only clean title test on Field Order History.
- **A future people-led test is a people-led film.** The person opens it, carries it, and is in the title and thumbnail, chosen before the script is written. It is compared with a machine-led film of similar topic score, and nothing else changes.
- The readout on 24 December says whether to make that film, and which one. Nothing starts before then.

## Readout

- Test 8 compares viewers still watching at 0:30 and average % viewed (48 h and 7 d retention autopsies) with the FOH films narrated in D or today's voice, at a similar number of views. If it does better, storyteller becomes FOH's voice; if it does worse or the same, FOH stays on D.
- Test 7 is a dead video brought back, not a launch. It passes if YouTube shows it to 300+ people in the 7 days after the reset (J5075 reads this about 19 Dec) with a click rate of 3% or more.
  - Reset recorded: J5080 set the new title, the single '12 HITS' cover and the new description opening, and stopped the shareless launch test, verified in Studio and the Data API at 11 Dec 19:39Z (receipt `ww2-channel/02_Video-Projects/004_.../11_Upload-Package/J5080_PACKAGING_RESET_READBACK.json`). Baseline before the reset, since published: 46 impressions, 2.2% click rate, 1 view (Studio's funnel shows 45 impressions). J5075 reads the 7 completed post-change Pacific days, 12 to 18 Dec, at its 19 Dec 19:00Z hold and notes any analytics lag; 11 Dec is left out so the read never straddles the reset.

- Each launch's first-day and 48-hour checks fill in the results below.
- J5380 (19 Dec) uses the Stuka and Mosquito reads.
- The final readout to Ben is on Thu 24 Dec, with Hobart's Funnies added after its 48 hours if it airs on 22 Dec.

## Blind pre-launch Breakout Scores (recorded 11 Dec 2026, `J5437`)

Scored strictly blind before any 48-hour reads exist (method and validation in `05_Analytics/scorecard/BREAKOUT_SCORE_2026-12.md`; pass mark >= 6/10, strong >= 7/10; shadow score only, not a live gate):

| # | Film | Breakout Score | Blind call | Key drivers / gaps |
|---|---|---:|---|---|
| 1 | Stuka | **7/10** | Strong pass | Famous subject (51.7k), autocomplete, hook title (no colon), clean 168px thumb; misses formula (0/1), >60 chars (63), B&W sat 0 |
| 1c | Mosquito (control) | **6/10** | Borderline pass | Moderate search (15.0k), concise (46ch), clean 168px thumb; loses hook point for colon-prefix search title, no formula, B&W sat 0 |
| 2 | Dambusters | **6/10** *(7/10 w/ thumb B)* | Pass | Famous subject (24.5k), autocomplete, hook title, clean 168px thumb; thumb A nb 26.1% (thumb B 18.9% -> 7/10), 70 chars, sepia sat 12.5 |
| 3 | Hobart's Funnies | **5/10** | Below pass | Good hook title & clean thumb, but low subject fame (<750 vidIQ / 5.0k Wiki), 69 chars, no formula, sepia sat 12.4 |
| 4 | HOS 011 | **3/10*** *(provisional; 6/10 w/ thumb)* | Provisional below pass | Hook title + autocomplete + runtime, but `<750` vidIQ on 'history of anesthesia' (12.5k Wiki on 'Anesthesia'), 65 chars, and thumbnail not built yet (0/3 thumb pts) |
| 5 | SLEEP01 | **7/10** | Strong pass | High search (83.0k), autocomplete, 108m runtime, vibrant clean thumb (sat 169, nb 2.7%, edge 17.6); misses colon prefix, 70 chars, no OWB formula |
| 6 | Every Planet | **8/10** | Strongest pass | High search (82.5k / 109.6k Wiki), autocomplete, concise 50 chars, clean vibrant thumb (sat 172, nb 18.1%, edge 19.3); misses colon prefix & no OWB formula |

## Results

| # | Film | 48 h shown | Click rate | 7 d views | Pass? |
|---|---|---:|---:|---:|---|
| 1 | Stuka `YR4Hbvg5-iw` — "The Dive Bomber Built to Pull Out Even If Its Pilot Blacked Out" (live 11 Dec, `J5430`, WW2 PR #443; `DESCRIPTION_v02` starts "Ju 87 Stuka:"; public Tue 15 Dec 17:00:36Z, `J5091`; single `C` `6-G DIVE` thumbnail unchanged) | 105 *(15–16 Dec PT, 100% Search, `J5092` OWB PR #2085)* | 0% *(0 clicks; 5 Studio Search views, itemized term `"hermann prey"` 3 views, off-target)* | 445 *(Studio 15–21 Dec PT, `J5227`: 1,744 shown, 2.0%, 86.7 h, 54.5% viewed; API now also 445 (24 Dec snapshot; 328 was the count without 21 Dec); lifetime 477 / 370 engaged at 24 Dec 17:09Z, `J6981`)* | **48 h FAIL** (105 < 300, 0% < 3%); **7 d views PASS** (445 ≥ 100). Readout 24 Dec (`J5436`, draft): passes 1 of 3 marks. **Chief ruling `J6343` (`gemini`, 18 Dec):** **(b) HOLD** live single `C` (`6-G DIVE`) thumbnail & curiosity title unchanged through `24 Dec` readout (`J5436`) to keep Breakout Test 1 clean; **Rule 8 48 h CTR swap knowingly deferred** (100% Search on off-target `"hermann prey"`, `p≈0.12` at 105 impr, `15–21 Dec` 7 d window kept clean vs Mosquito control, and direct 168 px visual check confirmed live `C` has stronger feed contrast than pale-sky monochrome alternate `A`). |
| 1c | Mosquito (control) `9YeKm3e2xto` | 50 | 2.0% *(1 click)* | 45 *(7 d: 453 shown, 1.1%; after the 19 Dec thumbnail swap, 20–21 Dec PT: 252 shown, 1.2%, 124 views, `J6402`; lifetime 218 / 200 engaged, `J6981`)* | **FAIL all three** at 7 d. Stuka beat it on every mark except the one-click 48 h rate. |
| 2 | Dambusters `-wX7mzNM4DY` — **person-led hook title launch** `"The Engineer Who Tested a Dam-Busting Bomb With His Children's Marbles"` (`TITLE_v02` set pre-air in `J6282`, 17 Dec; public `2026-12-19T17:00:13Z`, `J6268`, HD `PT22M29S`, en-GB captions serving; supersedes initial `J6256` Private upload search title `"Dambusters: How the Bouncing Bomb Worked"`). **Thumbnail swap (`J6456`, verified `2026-12-19T22:57:54Z`):** single launch Option A (`IT BOUNCED`, `79efa88e`, `v=6b23c296`) swapped to single picked Option E1 (`60 FEET HIGH`, `IWM FLM 2340`, `a7361763`, `v=6b270bf1`, maxres PSNR `41.61 dB`, no Test & Compare; title and description untouched; `J6456_THUMBNAIL_SWAP_READBACK.json`). | 89 *(19–20 Dec PT Studio, `J6269`: Search 46, Browse 31, Suggested 11, Channel pages 1; **19 Dec straddling swap**: 35; **20 Dec complete E1 day**: 54)* | 3.4% *(19–20 Dec PT Studio: Search 2.2%, Browse 3.2%, Suggested 9.1%; **19 Dec**: 2.9% / 5v / 1.0h / 15:14 AVD; **20 Dec complete E1 day**: 3.7% / 12v / 0.4h / 6:10 AVD; 17 views total, 1.4h, 10:42 / 47.6% AVD; search terms `"derwent"` 3v, `"tr 1000"` 1v)* | 30 *(Studio 19–25 Dec PT, `J7216`: 242 shown, 2.1% CTR, 2.5 h, 8:33 / 38.0% AVD; API `detail.json` through 25 Dec: 29 views, 2.43 h, 8:46 / 39.06% AVD, 0 subs)* | **48 h REACH FAIL / CTR PASS / 7 d VIEWS FAIL** (`89 < 300` impr, **`3.4% >= 3.0%` CTR**, `30` Studio / `29` API `< 100` 7 d views; per Ben 22 Dec, not a fair test of people-led films because the marbles beat starts late). Live `J6282` person-led title and single E1 (`60 FEET HIGH`, `v=6b270bf1`, no Test & Compare) verified intact (`J7216`, 27 Dec 06:46Z). Strict dated 7 d read (`19–25 Dec PT`) imported into `channels/ww2/05_Analytics/{studio_read.json,board.json,READS.md}` (`J7216`); Chief-ruled `J6702` direct single title swap stands for `3 Jan 2027`; Rule 12 7 d review queued as `J7217`. |
| 3 | Hobart's Funnies `vmGsNriZV4g` — **person-led hook title launch** `"Britain Forced Out Its Best Tank General. Then It Needed Him for D-Day"` (Private, scheduled `2026-12-22T17:00:00Z`, `J5516`/`J5536`, HD `PT23M37S`, en-GB captions serving). **Pre-launch thumbnail swap (`J6509`, verified `2026-12-20T12:36:07Z`):** single portrait A (`FIRED. RECALLED.`, `f73c8fab`, `v=6b1c430c`) swapped to single machine Option B (`43 STEEL CHAINS`, `IWM H 38079` Sherman Crab, `f00bf431`, `v=6b27cbb7`, maxres PSNR `38.95 dB`, no Test & Compare; title, description, schedule, end screen, captions and Altered=Yes untouched; `J6509_THUMBNAIL_SWAP_READBACK.json`). | 55 *(since published, 24 Dec 17:07Z; 22–23 Dec PT: 53 — Search 36, Browse 11, Suggested 6; `J6981`)* | 0.0% *(0 clicks)* | pending (29 Dec; 9 views at 48 h, 2 engaged, 71.4% viewed) | **48 h FAIL** (55 < 300, 0% < 3%). Partly fair title test (story at 3:02), so no conclusion on people-led films. |
| 4 | HOS 011 — "The Dentist Who Proved Anesthesia After Students Called It a Fake" (HOS PR #1025; vidIQ score pending Claude cloud, 0/10 cr) | — | — | — | **No result**: the film is not made (title job `J5435` held to 31 Dec). Not a fail. |
| 5 | SLEEP01 `13q4_EoLEN4` | 29 | 3.4% *(1 click)* | 8 | **Ordinary for Orbit** (median 15–60 shown in 48 h). No lift; the 3.4% is one click. Lifetime 103 shown, 1.9%, 10 views (24 Dec). |
| 6 | Every Planet `7WOH8YGkPgU` | 32 | 0% *(48 h)*; 8.6% at 7 d *(~11 clicks)* | 13 *(128 shown, 11 engaged, ~45 s average)* | **Ordinary for Orbit** on reach and views; click rate passes only at 7 d on ~11 clicks. |
| 7 | Torpedoes reset (7 d after, not 48 h) `54sAav3iMQw` — "Why 15 Torpedoes Couldn't Sink One Japanese Tanker" + `12 HITS` thumb (reset verified 11 Dec 19:39Z, `J5080`) | 61 in 7 d *(12–18 Dec PT; Suggested 56, Browse 3, Search 2; `J5075`)* | 1.6% *(1 click, from Suggested, 15 Dec)* | 1 *(AVD 2:14, 10.4%)* | **FAIL** (61 < 300, 1.6% < 3%). Before the reset: 46 impressions, 2.2%, 1 view in 11 days since publish (J5080 readback). Reach went from ~4/day to ~9/day, but views stayed at 1 and search gave 2 impressions, 0 views. No search terms itemized. *(Subsequent single-thumbnail swap `J6459` to T2 `12 HITS` torpedo verified `2026-12-19T23:31:36Z`, `ww2-channel` PR #520, no Test & Compare, title unchanged; locked 12–18 Dec PT Test 7 figures unaffected; 7 d post-swap read `J6465`, 20–26 Dec PT.)* |
| 8 | FOH storyteller voice (0:30 retention vs D films) | — | — | — | **Not run**: no film voiced yet (next film after the 30 Dec credit reset). |

Test 8 implementation (J5550): `04_Audio/tools/voice_tests.json` starts with one eligible film remaining. The film worker commits its consumed counter after recording; the take receipt records `J5550 test 8`. Existing legacy films are skipped.
