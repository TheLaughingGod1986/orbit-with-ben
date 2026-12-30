# Familiar thing in danger

Standing strategy for every new Orbit film, locked 23 Sep 2026. Fill the blanks. Do not invent a second shape.

The lane is a familiar thing, and what space does to it. Moon leaving. A star you could not stand on. The last star going out. Wonder, not dread. Abstract cosmology, conspiracy, leaked-file disclosure, astrology, and celebrity tags stay off the channel.

## The week

The weekly numbers and dates are in `AGENTS.md` → *Locked weekly targets*, never here. Today: Orbit's new long films rest until 2 February 2027, then at most one a month, and Shorts go to social only (Ben, 22, 23 and 30 Dec 2026).

What stays true whenever a Short is made: it promotes the film it is about, and films that already won stay in the mix.

## Short hook

Same two-line shape every time. New words for each film. No greeting. No buildup.

Line 1 is the title's one question (Keeper score, 26 Oct 2026: *Could a Robot Survive Touching the Sun?* 883 views, *Why Does a Day on Mercury Last Two of Its Years?* 849; statement titles like *Saturn's Rings Are on a Clock* got 12). The familiar thing in danger. Spoken in the first second. **The danger fills the frame and is already moving at 0 seconds. Orbit is not in the 0-second frame.** (Changed 24 Sep 2026, per `audits/CHANNEL_AUDIT_2026-09-24/AUDIT.md`. The two Orbit-first opens measured so far got 0% Shorts-feed traffic. `gate_shorts_open.py` fails Orbit at 0 s.)

Line 2 is the stay line. What they get if they stay. Orbit arrives from about 1.5 seconds, caught up in the danger (pulled, tipping, freezing), and reacts while it is said. Orbit caught in the danger is the reason to stay. Orbit looking at the camera over a still frame reads as a channel ident.

### The first two seconds (added 24 Sep 2026)

Stayed-to-watch is decided in the first second of the feed, not at the end. On 10 Sep the moving plume open (*Europa Sprays Its Ocean*) held **46%**. Still globe or ice plates with a caption (*Hiding*, *Ice Scars*, *Recycling*) held **15–17%**. The channel was at **31.7%**. Aim for more than 45% in four weeks, then 60%.

1. **Start mid-action.** Veo and other generated clips ease in: the camera starts slow and the event builds. Trim the first 0.5–1 s of every generated clip so frame 0 is already at the peak. The gate warns when the picture barely changes in the first second.
2. **The thing the title names is on screen at frame 0, moving.** "Can't stand on a neutron star" opens on the star with something being crushed or pulled, not a slow drift over a planet.
3. **The first words are the title's question or claim, not a setup.** "Could a robot survive touching the Sun?" "You could never stand on this star." Never "Imagine a place…".
4. **Something visibly changes by about 1 s:** a hit, a crack, a zoom, a flash. Put a short sound effect (whoosh or impact) on frame 0. A quiet start reads as a slow video.
5. **The text on frame 0 is the hook, big and centred, 3–5 words** ("IT'S LEAVING US"). Never a caption that describes the picture ("Europa's icy surface").
6. **Orbit comes in about a second later, caught up in the danger** (pulled, tipping, freezing). Never Orbit looking at the camera over a still frame.

Before upload, look at the 0 s and 1 s frames on the contact sheet `gate_shorts_open.py` writes, with the sound off. Would a stranger stop scrolling for them? If not, re-cut the opening, not the whole Short.

Two days after posting, read the Short's retention graph in Studio:

- a cliff in the first 1–2 s means the opening failed;
- a steady slope means the middle is slow, so cut words;
- an end above 100% means the loop works.

Change one thing at a time, and log the stayed-to-watch number next to the 0 s frame.

The Moon week lines, not to be rewritten:

> The Moon is leaving us.
> Stay here and I will show you what Earth looks like without it.

Picture: Orbit looking up as the Moon drifts back.

Then one hard fact. The film that Short promotes is named on screen around 9–14 seconds. The last 4 seconds return to the opening picture so the Short loops. The end card points at that film.

The spoken Short is 22–27 seconds. The two lines are the opening. They are not stretched into a minute.

Captions cover every line. Studio Related points at the long that Short is promoting, once that film has an id. A Moon Short points at the Moon film. A Neutron Short points at the Neutron film. No new Short pin. No `/go/`. The thumb is the picture, yellow on the hook words and white on the rest. Orbit is not on the thumb.

The voice is Ben Orbit Narrator. The video model does not speak.

## Long hook

The first 30 seconds use the same first sentence, then name the payoff. Why it is happening, what it was like before, and what happens next.

The Moon week line:

> The Moon is leaving us. In this film I will show you why it is drifting, what Earth was like when it was close, and what happens when it is gone.

The first 3 seconds of picture are the danger itself. No title card. Orbit enters on the reaction beats, not in that opening, and not on every shot. Chapter cards use the script’s own act titles. One phone-readable name per beat, so the story still reads with the sound off. Cards are a soft starfield, with about 1.5 seconds of breath and the music still playing.

The end is a moving picture. Music fades. No baked subscribe at the end. The last line hands off to the next film. The one subscribe ask sits mid-film, right after the first payoff (`STUDIO_PLAYBOOK.md` §3, `templates/SUBSCRIBE_BEAT_LINES.md`, added 25 Sep 2026).

## Packaging

The title is one concrete promise. A higher score does not win if the title is fear or a conspiracy. The description opens on the real subject. Tags are search terms for this film.

- No hashtags in titles. They go in the description.
- Never give a new upload the title of an existing public video, even for a "part 2". Two identical titles compete for the same search and look like a re-upload.
- The long title is the phrase people search, in the question shape that worked (*What Happens When the Last Star Dies?*). Not *Everything you need to know about…*.
- The long thumbnail makes the same promise as its title, in the channel's own lane: wonder, not a threat.
- Longs go out as a normal publish, never a Premiere.

## Measure

- Record stayed-to-watch for every Short at 48 hours, next to its first frame. Aim for more than 45%, then 60%. The 10 Sep 2026 channel figure was 31.7%.
- A Short under 35% gets a note on its first two seconds. It is not re-uploaded or remade.
- Views are the result, not the target.
- Nothing already public is re-uploaded, remade or replaced. Fix it before it goes out. The four silent Moon Shorts re-uploaded on 24 Sep got 2–6 views, against 100–290 for the Moon Shorts that went out with a voice.

The four-week Shorts test (12 Oct – 6 Nov 2026), the Orbit-first test and the September week plan are finished. Their wording is kept in `_archive/00_Brand/Channel-Setup/FAMILIAR_DANGER_STRATEGY_2026-09-23.md`, and the readings in `could-orbit-survive/TEST_LOG.md`.

## Before anything is filmed

Every Short export passes `python3 00_Brand/Channel-Setup/tools/gate_shorts_open.py check <mp4> --air-date YYYY-MM-DD` before upload: narrator audible (a silent file fails), no Orbit at 0 s, a different opening frame from the last 14 days, warns outside 16.0–19.0 s (Ben, 19 Nov 2026), hard-fails at 40 s and over. Then watch it once on a phone with the sound on.

A long script scores at least 90. A 22–27 second Short is not padded to chase that long-film score. The reviewer caps a Short this size below 90. QA watches the moving picture. UAT watches the open voiceover. Then it can be uploaded. A live film is not remade by swapping the file.

The Monday Moon script now lives with its film: `02_Video-Projects/013_Why-The-Moon-Is-Slowly-Leaving-Us/10_Shorts/monday_moon_cover/MONDAY_MOON_SHORT_ONLY_THE_MOON_CAN_COVER_THE_SUN.md`. How to build and ship any film: `STUDIO_PLAYBOOK.md`.

## Fill-in for the next film

1. Name the familiar thing and the danger.
2. Write line 1 in 5 to 7 words.
3. Write the stay line.
4. Pick the film each Short will promote. Include past videos that already won.
5. Write the long’s first 30 seconds, with the payoff named.
6. Each Short names its own film on screen.
