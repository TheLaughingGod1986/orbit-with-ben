# DECISION: Geminids dated Short package (J4049)

- **Written by:** `claudecode` (worker, Mac mini), 29 Nov 2026, for job J4049. The Chief's PASS stands on this file; this is a worker's decision, not a PASS.
- **Critiques read:** `codex.md` (J4046) and `gemini.md` (J4047). The Cursor critique (J4048) was **cancelled** in the queue and never written, so this decision uses the two that exist, as the brief allows.
- **What is reviewed:** the package in `PACKET.md` (v04 section 4). The v05 script (PR #1443, branch `gemini/j4044-geminids-v05`, not merged) changes Shot 5 to a second NASA ISS meteor and drops ESO `Geminidstimelapse6` from the credits. **The base text for every field below is v05**, with the changes listed here.
- **How the critics' views were weighed:** where both critics agree, this file acts on it. Where only one wants a change, the field stays as it is, with two exceptions: a fact I checked myself (the alt text), and a written house rule (the line on how the film is made, `studio/RULES.md` "Descriptions" item 5).
- **My own look:** I checked `crop_71.1.png` (frame 0, 1080×1920) reduced to 640 px. The meteor head sits about 60% of the way down and its green trail runs off the bottom edge. The background is night-side cloud seen from orbit, with no visible stars.

## Summary

| Field | Verdict | Agreement |
|---|---|---|
| Title | **KEEP** | Codex keep (8); Gemini change (6). No majority, and Gemini's rewrite would break the word-for-word match with locked VO line 1. |
| Frame-0 caption | **KEEP** `HOW MANY **METEORS**?` (v05 FIX 2 layout and fade) | Codex keep; Gemini change. No majority. |
| Frame-0 framing | **CHANGE**: reframe Shot 1 so the head and more of the trail sit inside the 16:9 centre band | **Both agree** (Codex: "single change that would most raise CTR"; Gemini: ~82% of the streak is lost in the centre crop) |
| Cover text | **CHANGE** `DARK SKIES` → `120 AN HOUR?` | **Both agree** to drop `DARK SKIES` for the 120 number |
| Cover picture | **CHANGE**: use a still from the Shot 5 payoff meteor, not frame 0 | Follows from the two items above, and from THUMBNAIL_AND_TITLE_RULES §Shorts "use a different picture from frame 0" |
| Thumbnail Test & Compare B | **None** (a Short has no custom thumbnail and can't run Test & Compare). No `thumb` job; no THUMB_LEDGER row. | n/a |
| Teaching overlay | **KEEP** v05: `40–50 AN HOUR · DARK SKY`, in at 14.70 s | Gemini's timing point is already met by v05 (14.70 s against its 14.6 s). Its shorter wording has one critic only. |
| On-screen ESO credit | **KEEP** the full wording; **readability not yet shown**: it must be proved on rendered frames | **Both agree**: not demonstrated, keep every character, prove it at phone size |
| Description opening | **KEEP** | Codex keep (8); Gemini change (5). No majority. |
| Description links | **CHANGE**: clean, clickable URLs, plus the creator's site as a link | **Both agree** the links must be clickable (Codex: creator site; Gemini: punctuation breaks links) |
| Description "how made" line | **ADD** | House rule `studio/RULES.md` "Descriptions" item 5 (raised by Gemini) |
| Tags | **KEEP** | Codex keep; Gemini tweak. No majority. |
| Social hook | **CHANGE** | **Both agree** to change it (both put "Geminids" first; Codex: "honest" implies the 120 figure is dishonest) |
| Social question | **CHANGE** | **Both agree**: name the date in full |
| Social alt text | **CHANGE** | Gemini flagged a factual error. I confirmed it on `crop_71.1.png`: there are no starfields in frame 0. |

## Exact texts

### Title: KEEP
`How Many Geminids Can You See on December 13?` (45 characters)

### Frame-0 caption: KEEP
`HOW MANY **METEORS**?`. Use the v05 FIX 2 layout: two stacked lines, `METEORS?` in yellow `#FFE000`, full opacity 0.00–0.95 s, fading out over 0.95–1.15 s. The caption must never call the NASA meteor a Geminid.

### Frame-0 framing: CHANGE (build)
In v05, Shot 1 is cropped `534×950` at `x=940, y=0` (2.02×), which puts the head at `y ≈ 58.5%`, near the bottom of the 16:9 centre band (34–66%). **Change:** move the crop window down the source, up to `y = 130` (the source is 1080 px tall). Keep the same size and scale, so the upscale stays at 2.02×. A small `x` shift is allowed if it keeps more of the trail. The aim is the head at about `y ≈ 45–50%`, with a visible length of green trail above the bottom of the centre band, clear of the bottom-right duration corner. Do not enlarge or invent the meteor; keep within the existing source and upscale limits. The meteor now starts higher in the frame, so it reaches the caption band sooner. **Re-time the caption fade and re-measure clearance** against the head and flare, using v05's method (frames 1.15, 1.6, 1.9, 2.3 s and wherever the head crosses 23.5%). If no `y` keeps both the head in the band and clear caption timing (with the caption fully on screen at least 0.00–0.80 s), keep v05's `y=0` and say so.

### Cover text: CHANGE
`DARK SKIES` → **`120 AN HOUR?`**, with `120` in yellow `#FFE000` and the rest white, heavy dark outline.
- Why this rather than Codex's `120 OR 50?`: 120 is a number the VO says ("a hundred and twenty an hour"), while "50" is only half of the spoken "forty or fifty". Both critics lead with 120.
- It shares no word with the title (§2.3). It must sit inside the 16:9 centre band (THUMBNAIL_AND_TITLE_RULES §Shorts rule 6) and be checked with `thumb_preview.py short`.

### Cover picture: CHANGE
Use a frame from Shot 5 (the NASA ISS payoff meteor, `src 115.80–119.55 s`, 1.78×, centred at `x = 47–53%`). Pick the frame around **film 13.6–14.2 s** where the white head and the longest green trail are both inside the centre band. It must be **before the teaching overlay comes in at 14.70 s**, so the cover carries no answer. If Studio only offers frame picks plus text, choose the nearest frame. No caption may call this meteor a Geminid.

### On-screen ESO credit: KEEP wording, PROVE readability
The credit stays `ESO/Gianluca Lombardi (glphoto.it)`, every character, on every ESO frame: Shots 3–4 (6.3–12.65 s), Shot 6 (16.4–17.7 s) and across the loop seam.
- **Layout:** one line, at least 34 px cap on 1080×1920. White sans with a 2–3 px dark outline or a translucent dark pill.
- **Placement:** in the upper band (about `y = 220–300 px`, `x = 55–860 px`), below the top Shorts icons and clear of the right-hand icon column. Never bottom-left, where the channel name, Subscribe and title cover it. No ESO shot carries the frame-0 caption or the teaching overlay (both are on NASA shots), so the upper band is free.
- If one line won't fit at 34 px or more, use two lines: `ESO/Gianluca Lombardi` / `(glphoto.it)`.
- **Proof required before the package PASS:** rendered frames from Shots 3, 4 and 6 and the loop seam, scaled to 390 px wide with a Shorts UI mask. If any clip can't carry the credit legibly, drop that clip (J4012).

### Description: opening KEEP; links CHANGE; add the line on how it's made
Keep the v05 first paragraph and `Sources:` paragraph word for word. Replace the `Credits:` paragraph with this, and add the closing line:

> Credits: ISS meteor footage (opening and payoff): NASA / ISS Meteor Camera, NASA ScienceCasts 288_ISSMeteorGeminids: https://images.nasa.gov/details/288_ISSMeteorGeminids
> ISS Meteor camera: NASA/CASIS/SwRI/Chiba Institute of Technology PERC.
> Phaethon orbit and scale graphic: Orbit With Ben illustration (based on NASA JPL Small-Body Database data).
> Night-sky Geminids time-lapse footage: ESO/Gianluca Lombardi (glphoto.it), https://www.glphoto.it/ , licensed under CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
> ESO clips used:
> https://www.eso.org/public/videos/Geminidstimelapse7/
> https://www.eso.org/public/videos/Geminidstimelapse3/
> https://www.eso.org/public/videos/Geminidstimelapse4/
> Edits: ESO footage cropped to vertical (9:16), trimmed, and colour-graded; NASA ISS Meteor Camera footage cropped to vertical (9:16), trimmed, lightly denoised, and colour-graded. No endorsement by ESO, Gianluca Lombardi or NASA is implied.
>
> Pictures: real NASA ISS meteor-camera footage and ESO night-sky footage, plus an Orbit With Ben illustration. Facts: every number is checked against the sources listed above.

- I checked `https://www.glphoto.it/` resolves (glphoto.it redirects there, HTTP 200, 29 Nov).
- **URL match is a build check (both critics):** the ESO list must match the final cut exactly. If backup `Geminidstimelapse9` replaces `…3` in Shot 4, swap that line. If the reframe or any later version changes clips, update the list.
- The altered-content disclosure stays on.

### Tags: KEEP
`Geminids, Geminid meteor shower, Geminids 2026, meteor shower December 2026, how to see the Geminids, Phaethon, 3200 Phaethon, asteroid meteor shower, shooting stars, night sky, stargazing, Orbit With Ben, space shorts`

### Social copy: CHANGE
- **Hook:** `Geminids: up to 120 an hour? Here's what you'll really see.`
- **Question:** `Are you going out on the night of 13–14 December?`
- **Alt text:** `A bright meteor with a green trail streaking over Earth's night-side clouds, filmed from the International Space Station, then the night sky over ESO's Paranal telescopes.`

## Not adopted (one critic only), for the record
- Gemini's title `How Many Geminid Meteors Can You Really See in 2026?` (it no longer matches VO line 1 word for word).
- Gemini's frame-0 caption `120 AN HOUR?` (the number goes on the cover instead).
- Gemini's spoiler-free description opening, and its tag edits.
- Gemini's longer "Edits" list (Codex judged the disclosure complete, and CC BY 4.0 asks only that changes are indicated).
- Gemini's shorter overlay `40–50 AN HOUR`.
- **For the build, not a package change:** Gemini notes that the bottom-left Shorts area (about `y ≥ 1380 px`) sits under the channel name and title. If the Chief keeps the Shot 2 `Illustration` corner label (J4042 open question), it must sit above that.

## Jobs this needs
- **One build job** (**J4086**, queued with this decision): reframe frame 0, re-time the caption, make the cover still with `120 AN HOUR?`, and run the ESO credit phone proof. It also renders 168 px stills of the captioned frame 0 (portrait and 16:9 centre crop) and of the cover, for the Chief. It runs after the v05 footage KEEP review and before the 5 Dec lock.
- **No Studio job now.** The cover, description, tags and social copy are applied by the upload/package job for the 10 Dec slot. That job must use this file's texts.
- **No `thumb` job or THUMB_LEDGER row** (a Short can't run Test & Compare).
