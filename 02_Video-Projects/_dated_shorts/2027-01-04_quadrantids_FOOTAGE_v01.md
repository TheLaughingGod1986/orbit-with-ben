# Quadrantids dated Short: footage clearance v01 (J6431)

Short: `2027-01-04_quadrantids-hours-not-days.md`, section 5. Slot Thu 31 Dec 11:30 London.
Done by Claude Code (claudecode), 19 Dec 2026, about 19:53-19:58 UTC. No generation, no spend. Nothing here is KEEP; the Chief rules.

**Outcome: GAP B passes. GAP A (real Quadrantid sky at frame 0) has no clip that clears. GAP C has one weak candidate. Parked for the Chief.**

## Search budget (AGENTS.md "Missing footage fallback")

The draft's search used about 6 minutes. This pass used about 6 more, so about **12 of 20 minutes** are spent on this missing input. Candidates looked at closely: 2 for A (both What's Up episodes), 3 Commons clips (shared by B and C).

## Every candidate

| # | Source | Licence / credit as shown | What it is | Verdict |
|---|---|---|---|---|
| 1 | NASA/JPL *What's Up: January 2024*, `JPL-20240101-WHATSUf-0001-Whats_Up_January_2024` ([images.nasa.gov](https://images.nasa.gov/details/JPL-20240101-WHATSUf-0001-Whats_Up_January_2024)), 1920x1080, 59.94 fps, sha256 `e2f03fa91a99c0f2…` | On-screen credits for the meteor stretch 0:14-0:55: `x_tine via Flickr` (0:16-0:17), `NASA/Bill Ingalls` (0:18-0:21), `Tom Lee` (0:21-0:23, 0:46-0:55), `Jürgen Mangelsdorf` (Moon, 0:23-0:27), `roaming-the-planet via Flickr` (0:27-0:30), `Mike Lewinski` (0:30-0:37), `Starry Earth` (0:37-0:46) | Real sky, but every meteor shot is a **still photo** with a slow push, most inside a blurred pillarbox, and from 0:47 a "JANUARY 2024" calendar graphic is laid over the sky. Nothing says which photos are Quadrantids. | **FAIL for A.** The meteor pictures are third-party photos; NASA's media terms do not license third-party material, so "NASA/JPL-Caltech" is not a valid credit for them. The only NASA-owned meteor still (`NASA/Bill Ingalls`, 0:18-0:21) is a Perseid photo, still, not moving. |
| 2 | NASA/JPL *What's Up: January 2025*, `JPL-20241230-WHATSUf-0001-Whats_Up_January_2025cc`, 1920x1080, 59.94 fps, sha256 `6adae94442c1a377…` | Quadrantid stretch 2:28-3:04: Read clearly: `Starry Earth via Flickr` (2:32-2:37 and about 2:55-3:00), `Tom Lee` (about 3:00), `Mike Lewinski` (about 3:02). Other shots (2:28-2:31 landscape, rooftop Moon, silhouetted couple, field) carry small credits to other named people that were not read at full size; none is NASA | Same pattern: third-party stills with pushes and blurred pillarboxes; burned-in text `QUADRANTID METEOR SHOWER ACTIVE DEC. 28-JAN. 12` over the 2:32-2:37 Starry Earth frame; a clean white fireball at 2:31 has no credit and looks rendered. | **FAIL for A** (third-party licence, stills, burned-in text). |
| 3 | Commons `File:Perseiden.Echtzeit.2020-08-12.webm` ([link](https://commons.wikimedia.org/wiki/File:Perseiden.Echtzeit.2020-08-12.webm)), 1920x1080, 10.2 s, sha256 `ae083f54063cb4ec…` | **CC0**, Bautsch, own work. Credit (courtesy, not required): `Bautsch / Wikimedia Commons, CC0` | Real-time native video of two Perseids, International Dark Sky Park Westhavelland, Germany, 12 Aug 2020. Meteor 1 at about 0.0-0.3 s near (1300,130); meteor 2 at about 5.2-5.8 s near (960-1180, 310-330). Both are short, thin streaks (~30 px at source). Very dark: mean luma 18.7. | **PASS for B** (one real meteor entering the air, native motion, clean licence, no text). Not Quadrantid; say nothing that names the shower over it. |
| 4 | Commons `File:Bright Perseid meteor cuts across Polaris and leaves persistent train on 2024 August 11.webm` ([link](https://commons.wikimedia.org/wiki/File:Bright_Perseid_meteor_cuts_across_Polaris_and_leaves_persistent_train_on_2024_August_11.webm)), 1920x1080, 25 fps, 35.5 s, sha256 `e840672f11f29ea0…` (file ends early in ffmpeg; it decodes to the end) | **CC BY 3.0** via YouTube "Skies of Slovenia"; frames say `© 2024 Javor Kac`. Credit: `Javor Kac / Skies of Slovenia, CC BY 3.0` | Sequence of 13 s exposures (not native motion): a bright Perseid beside Polaris, then its train fading. Large orange caption text 0-13 s and 25-35.5 s; only a small timestamp line top-left in 13.5-25 s. | **Weak candidate for C** (see below). Real north sky, not north-east; August, not winter. Never for A. |
| 5 | Commons `File:03-Perseids 2021 Time-lapse-nX-1.webm`, 1920x1080, 34.1 s, sha256 `cd2074c1522fb71b…` | CC BY-SA 4.0, PsamatheM; burned-in `© 2021 psamathe.net` bottom right and a red title at the start | UK time-lapse, 10 min per second; meteors are single-frame flashes; mean luma 17.4 | **FAIL** (burned-in watermark and title, near-black, meteors not readable on a phone). |

Also tried, not examined in depth:
- images.nasa.gov video search `meteor`, `fireball`, `meteor shower`, `Perseid`, `Orionid`, `Leonid`, `all sky camera`, `meteoroid environment office`: only *What's Up* episodes, LADEE and unrelated KSC clips.
- NASA MEO ASGARD all-sky log (fireballs.ndc.nasa.gov): keeps only the last ~3 weeks (29 Nov-19 Dec 2026), so no Quadrantid event; event pages list stills and orbit text only, movies are 640x480 XviD (about 3.4x upscale to 1920 tall). Not usable.
- Commons search re-run: `Quadrantid`, `Quadrantids`, `fireball`, `meteor shower`, `Leonid` all returned `cirrussearch-too-busy-error` again. Instead, `Category:Quadrantids` lists 8 files, **all stills or diagrams** (Quad2011.107/324/993.JPG, "QUADRANTID meteor on January 3 2009.jpg", radiant chart, symbols): no Quadrantid video on Commons.
- Commons `meteor filetype:video` and `bolide filetype:video` also list CIRA/NOAA GOES lightning-mapper bolide clips (satellite view, not sky) and dash-cam `Bolide 9-22-24.webm` (CC BY 4.0, car dashboard in frame); not looked at closely.
- Not reused, as the brief says: `288_ISSMeteorGeminids`, ESO Geminid time-lapses.

## Recipes for what passes

**s02 / GAP B: candidate 3, `Perseiden.Echtzeit.2020-08-12.webm`**
- In 2.20 s, out 6.00 s (3.80 s, fills 2.79-6.6 with no stretch). Meteor 2 appears at about 3.0-3.6 s into the shot.
- Crop `crop=608:1080:766:0` (x 766-1374, holds both meteors), then `scale=1080:1920:flags=lanczos`. **Upscale 1.776x.**
- The sky must be lifted (source luma ~19) and the streak checked on a phone; it is thin. If it does not read at phone size, the builder reports that rather than sharpening it into something it is not.
- Credit line (optional under CC0, recommended): `Perseid meteor: Bautsch / Wikimedia Commons (CC0)`.
- Honest label: a real meteor; not a Quadrantid. The line under it ("The grit ... hits our air at forty kilometres a second") does not name the shower, so it is fine.

**s05 / GAP C (weak): candidate 4, Polaris clip**
- In 17.00 s, out 21.00 s (4.0 s; trimmed to the 3.74 s window), during the train-fading part with no big caption.
- Crop `crop=608:1080:740:0` (clears the top-left timestamp text, which ends near x 735), then `scale=1080:1920:flags=lanczos`. **Upscale 1.776x.** The builder must confirm on every frame that no timestamp or caption remains.
- Credit: `Perseid meteor near Polaris: Javor Kac / Skies of Slovenia (CC BY 3.0)`.
- Problems for the Chief: it faces north (Ursa Minor), not north-east toward Boötes; it is an August sky; it is a still sequence, not native motion.

## What the Chief needs to decide

1. **GAP A (frame 0) has no cleared real Quadrantid moving footage** from NASA, MEO or Commons. Options under "Missing footage fallback" step 4: (a) open s01 on candidate 3's meteor (real meteor, not Quadrantid, so the frame must not claim "this is a Quadrantid"); (b) a separately scoped generated or own-drawn shot; (c) a genuinely new source in a new bounded pass, e.g. clear the Flickr licence of a named *What's Up* photographer (Starry Earth's 2025 frame is the only one labelled Quadrantid) or the 2009 Commons Quadrantid still. About 8 minutes of the 20-minute budget remain.
2. **GAP C:** accept candidate 4 with its caveats, or use a window of candidate 3 at least 10 s from s01's (not possible if s01 also uses candidate 3: the clip is 10.2 s; its 4x slow-motion twin `Perseiden.2020-08-12.webm`, CC0, 40.8 s, is the same moment).
3. s05 must hard-cut back to the s01 frame for the loop, so the s01 choice fixes s05's limits.

Media and contact sheets stay off git: `~/_desk/J6431/dl2` (What's Up originals), `~/_desk/J6431/cand` (Commons files), `~/_desk/J6431/sheets` (contact sheets and credit crops).
