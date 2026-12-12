# J5525 — OWB 064 Every Planet: pre-air check (worker report, not a PASS)

**Film:** OWB:064 "Solar System Explained: Every Planet in 12 Minutes", `7WOH8YGkPgU`, Private, scheduled 16 Dec 2026 18:00Z.
**Source checked:** the private master `09_Final-Export/064_every_planet_explained_master_v05.mp4` on studio-live (701.875 s, 1920x1080, 24 fps). I did not play the public or Studio-preview video.
**Method (Claude Code, Mac mini, 11 Dec 2026):** one still per second (702 stills); a timed transcript from faster_whisper small.en on the master's audio (`transcript_v05.json`, segment times run about 0.2 s early); EBU R128 short-term loudness; frame-difference motion on every graphic run over 10 s; cut list `07_Edit-Project/cuts_064_j4298_v04.json`. The v05 patch builds this list, so it is the v05 master's cut list. Studio was read only: the Data API plus a reload of the edit and editor pages on 9223. I changed nothing.

**Bottom line:** I found nothing severe. There is no picture fault in the first 40 s, so I have not parked this for the Chief. One moderate finding (long graphics that build and then sit still) and two minor ones, all listed below. Every listing item matches.

## 1. Opening 0:00-1:05 (`opening_0-65s_1fps.jpg`, `frame0.jpg`)

| Check | Result |
|---|---|
| Frame 0 | Pass. A real MESSENGER enhanced-colour Mercury globe, keyed on navy, with the chapter strip "01/08 · MERCURY". It is striking and on the subject. |
| First concrete answer before 0:30 | Pass. The question comes at 0:00-0:06 ("why does water ice survive 430 degree heat?") and the answer at **0:07**: "The ice hides in polar craters that never see sunlight." |
| Pictures match the words | Pass up to 0:49: polar perspective and craters for "polar craters", the 58 million km sunlight bar for the sunlight line, the "night plunge" −180 °C graphic for the night line, a Colombo caption over Caloris for "In 1965 … Colombo", the 3:2 spin-orbit graphic for "three times … two 88-day orbits", and the globe with "176-DAY SOLAR DAY" for the solar-day line. **Minor at 0:49-0:56** (`still_0m50_blueberry.jpg`): the words say "radius of 2,440 km, a blueberry beside an Earth nickel", but the picture is a close surface crop of PIA17386 with a "BLUEBERRY VS NICKEL" label. No size comparison is shown until the 0:57 core graphic, which shows Mercury alone. This is outside the first 40 s. |
| Repeated plain card | None. All three graphics in 0:15-0:42 share the navy template, but each shows different content and each animates. |
| Tone jolt | None heard in the numbers. Short-term loudness stays between −16 and −14 LUFS across the opening. The film's integrated loudness is −14.4 LUFS with an LRA of 3.9 LU. |
| Slideshow? | **No.** There are 14 shots in 64.3 s, about one every 4.6 s. Every still drifts or pushes: frame difference never falls to a freeze in any second from 0 to 65. Graphics fill 25.1 s of the first 64.3 s (39%), at 0:15 (3.8 s), 0:22 (3.6 s), 0:33 (10.5 s) and 0:57 (7.2 s), each between real MESSENGER plates. The 0:33 resonance graphic keeps moving for its whole 10.5 s: Mercury orbits and the solar-day counter runs 2 → 46 → 116 → 169 → 176. The weakest moment is the **0:57 core graphic**: the core fills by 0:59, then holds for about 5 s. |

## 2. Diagram share and long runs (`share.txt`, `holds.txt`, `graphic_run_4m33_mars.jpg`)

The v05 cut list confirms the brief's numbers: **graphics 195.7 s (28%), stills 427.8 s (61%), moving video 74.7 s (11%)** of 698.2 s covered. The v05 patch only swapped stills in 1:04-1:34, so the graphic share did not change.

There are 10 graphic runs over 10 s. Frame difference sits at a baseline of about 2.7-3.2% of pixels changed per second (star-field drift), with peaks while the foreground builds:

| Start | Length | Graphic | Keeps moving? |
|---|---|---|---|
| 4:33 | 13.2 s | Mars pressure (1,013 vs 6.36 mbar bars) | Builds 4:33-4:35, then **sits still about 10.5 s** |
| 9:14 | 11.0 s | Uranus cold core | Builds about 3 s, then sits still about 8 s |
| 10:53 | 11.0 s | Neptune winds (counter to >2,000 km/h) | Counts about 3 s, then sits still about 8 s |
| 7:58 | 10.9 s | Saturn hexagon (counter 17 → 322 km/h) | Counts about 4 s, then sits still about 7 s |
| 0:33 | 10.5 s | Mercury 3:2 resonance | **Keeps moving throughout** (orbit and counter) |
| 2:56 | 10.5 s | Earth spin bulge | Builds about 3 s, then sits still about 7.5 s |
| 5:34 | 10.5 s | Jupiter scale | Builds about 2 s, then sits still about 8.5 s |
| 6:55 | 10.5 s | Saturn density and rings | Builds about 3 s, then sits still about 7.5 s |
| 8:45 | 10.5 s | Uranus tilt (axis swings to 97.77°) | Swings about 4 s, then sits still about 6.5 s |
| 6:28 | 10.2 s | Jupiter Galileo | Builds about 2 s, then sits still about 8 s |

So 9 of the 10 long runs are a short build followed by a 6.5-10.5 s static hold with only the star field drifting. This matches Ben's "quite a lot of diagrams" note, and **4:33 Mars (about 10.5 s static)** is the worst.

## 3. Chapter joins (`loud.txt`)

Short-term loudness was taken 5 s before and 5 s after each of the 7 chapter cards:

| Card | Change |
|---|---|
| Venus 1:21.9 | −0.8 LU |
| Earth 2:38.4 | +0.2 LU |
| Mars 4:11.8 | +1.6 LU |
| Jupiter 5:24.8 | +0.1 LU |
| Saturn 6:47.4 | −0.1 LU |
| Uranus 8:17.0 | +1.5 LU |
| Neptune 9:45.0 | +0.2 LU |

There is no jump over 2 LU. Each card dips about 1-2 LU for its 2.4 s, then recovers. Across the film after 0:10, the 5 s readings span −21.4 to −12.2 LUFS. **Pass.**

## 4. Outro (`outro_11m20-11m41.jpg`)

- The last spoken words are "…a 1,000-kilometer nitrogen ice heart with no craters." They end at **about 11:24.0**: transcript 683.8 s, and a −30 dB silence scan shows the voice gone by 684.1 s.
- The film ends at 11:41.9, so there are **about 18 s without words**. That tail is not dead. A quiet music bed plays at about −38 LUFS short-term, roughly 24 LU under the body of the film, over moving pictures: the exploration timeline graphic (1610-2024, building rows) from 11:25, then Pluto plates. True silence (below −50 dB) is only the last 2.1 s, from 11:39.8 to 11:41.9.
- The transcript has **no goodbye and no subscribe ask** (I searched it for subscribe, goodbye, "see you" and "thanks for watching": 0 hits).
- **Minor:** the end screen covers 11:21.8-11:41.8 (20 s), so it appears about 2 s before the last line ends. The bed after the voice is very quiet, which could read as "it's over" to some viewers. This is only a note: the end screen needs the time, and the picture keeps changing.

## 5. Studio read (Data API plus a fresh load of the edit and editor pages, 11 Dec 2026)

| Item | Read | Result |
|---|---|---|
| Title | "Solar System Explained: Every Planet in 12 Minutes" | Pass |
| Privacy / schedule | Private; scheduled public 2026-12-16T18:00:00Z (status SCHEDULED) | Pass (not touched) |
| Description line 1 | "Solar system explained: every planet in 12 minutes — a fact-checked tour of all eight worlds from Mercury's hidden polar ice to Neptune's supersonic winds, built with real NASA, ESA, and spacecraft imagery alongside clear scale comparisons." | Pass |
| Chapter stamps vs master cards | 0:00, 1:22 (card at 1:21.9), 2:38 (2:38.4), 4:12 (4:11.8), 5:25 (5:24.8), 6:47 (6:47.4), 8:17 (8:17.0), 9:45 (9:45.0) | Pass. Every stamp is within 0.2 s of its card, so no corrected text is needed. |
| Captions | en-GB "English (UK)" standard track **serving**, plus auto en ASR; default language and audio language en-GB | Pass |
| End screen | Subscribe plus video `jaAIgi5WuSM` (034), fixed, playbackStartMs 0; startMs 681833, 20,000 ms (11:21.8-11:41.8). It does not point inside this film. | Pass |
| Altered content | `VIDEO_HAS_ALTERED_CONTENT_YES` | Pass |
| Playlist | "Real Worlds: Solar System, Moons and Alien Planets Explained" | Pass |
| T045 (Test & Compare) | Experiment 1: 3 arms, thumbnails only (no titles); state INITIALIZED; ineligibility reason NOT_PUBLIC, so it starts when the video goes public. Read only, not touched. | As expected |

## Fix list

**Severe:** none.

**Moderate**
1. **Long static graphic holds (4:33, 9:14, 10:53, 2:56, 5:34, 6:28, 6:55, 7:58, 8:45).** After a 2-4 s build, the graphic sits still for 6.5-10.5 s; 4:33 Mars is the longest at about 10.5 s. Fixing this means re-rendering those graphics (for example, a slow push, or bars that keep counting) or cutting to a real plate partway through. Either way it is a new master, which means a new upload, Ben's watch again and a new date. **This is for the Chief to decide.** My recommendation is to air as is, then carry the rule into the next long film: no graphic sits still for more than about 5 s, and switch to a real picture halfway through any graphic over 8 s.

**Minor**
2. **0:49-0:56 "blueberry beside an Earth nickel".** The picture is a surface crop with a label only, with no scale image. It is outside the first 40 s. A Studio trim cannot fix it, so leave it.
3. **Outro.** There are about 18 s without words after 11:24 under a quiet bed (about −38 LUFS), and the end screen starts 2 s before the last line ends. There is no dead or silent tail over 3 s and no goodbye or subscribe ask. No action needed. A Studio trim of the last 2.1 s of silence is possible but not worth it, because it would also shorten the end-screen window.

**Listing:** no faults, so there is no corrected text to give.

Files in this folder: `frame0.jpg`, `opening_0-65s_1fps.jpg`, `still_0m50_blueberry.jpg`, `graphic_run_4m33_mars.jpg`, `outro_11m20-11m41.jpg`, `share.txt` (cut-list shares and runs), `holds.txt` (per-second motion for each long run), `loud.txt` (R128 at the chapter joins and the tail), `transcript_v05.json`. Scripts are in `~/_desk/J5525cc/` on the Mini.
