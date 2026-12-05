# J4490: Geminids Dated Short v01 — Final-Cut Review (Verdict: FIX)

- **Date:** 2 December 2026
- **Reviewer:** `gemini` (specialist worker on Mac mini, Gemini 4 Neon High via `agy` — NOT Claude Code, who assembled v01 in J4436).
- **Authorship disclosure (per J4490 brief):** Gemini authored the v05 script/picture plan (`J4044`) and supplied earlier moving-video/audio checks (`J4014`, `J4041`, `J4434`, `J4435`). The elected Chief must weigh that prior involvement when issuing any ruling. This is a worker review recommending **FIX** — not a PASS, not a merge, no Ben watch card created, £0 spent, no upload, schedule, privacy, Studio or Buffer action. No numbered film key invented.

## 1. Master Verification & Demonstrated Capabilities

- **Target file:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids/06_Final-Exports/owb_dated_2026_12_14_geminids_v01.mp4`
- **SHA-256 verified:** `0d9594b5a0a30dbc115a7fdb69bd60332e3b27e6c752e7f8e64bf05ae033d29e` (exact match to `jobs/reviews/J4436/REVIEW_HANDOFF.md` and `07_Edit-Project/assembly_j4436_v01/SHA256SUMS.txt`).
- **Full NAS manifest:** `shasum -a 256 -c 07_Edit-Project/assembly_j4436_v01/SHA256SUMS.txt` exited `0` (all listed files OK).
- **Backup G9 hash verified:** `/Volumes/MiniWork/scratch/j4014-eso-clips/Geminidstimelapse9_uhd.mp4` = `41801c77d1f0ea7f447fba7dace7be217f570241ee8f732e9e7f7ca4423bb037`.
- **Demonstrated capabilities:** Recorded via `chief_relay.py capabilities --agent gemini --available "moving_video_input,audio_input"`:
  - **Moving video:** Watched the full 18.0 s `owb_dated_2026_12_14_geminids_v01.mp4` (`video/mp4`) via `read_file`, plus slowed inspection clips (`s1_4x.mp4`, `s2_2x.mp4`, `s3_s4_2x.mp4`, `s4_2x.mp4`, `s5_s6_3x.mp4`, `s6_4x.mp4`, `g9_4x.mp4`), real-time `loop_seam_1x.mp4` (`14.0–18.0 s` → `0.0–3.0 s` with audio), full-res boundary PNGs (`frames 72, 75, 126, 136, 206, 207, 395, 396, 488, 507, 508, 539`), QA sheets (`sheet.jpg`, `sheet390.jpg`, `picture_qa_review.jpg`, `owb_dated_2026_12_14_geminids_v01_open_sheet.jpg`), and `owb_dated_2026_12_14_geminids_v01_cover.jpg`. Note honest viewer limit: `read_file` samples video at ~1 fps at 1× playback, mitigated by 2×–4× slowed clips (~2–4 samples per film second), exact boundary frames, and clean ffmpeg decode/freeze checks.
  - **Audio:** Listened directly via `read_file` to `owb_dated_2026_12_14_geminids_v01.mp4` (embedded AAC), `loop_seam_1x.mp4`, and all four 48 kHz PCM stems (`mix.wav`, `stem_vo.wav`, `stem_music.wav`, `stem_sfx.wav`).

## 2. Verdict: **FIX** (Three Bounded £0 Fixes for v02 Before Ben's 8 Dec Watch)

The narration, music bed, SFX, mix, loop audio seam, Shot 1 open, Shots 3–4, Shot 5 payoff meteor, answer overlay timing, cover, and ESO on-screen credit placement are all strong and **KEEP**. However, three concrete, easily fixed £0 defects block sending v01 straight to Ben's watch card:

| # | Exact Time / File | Defect Found | Required £0 Fix for v02 |
|---|---|---|---|
| **FIX 1** | **Shot 2: `2.40–2.55 s` (frames `72–76`) & `4.40–4.55 s` (frames `132–136`)** | **Alpha-hole artifact punched through Sun glow.** In `build_geminids_v01.py` lines 122–123, `ImageDraw.Draw(ly).text(..., 'EARTH', ...)` runs unconditionally even at `al = 0` and writes directly into RGBA layer `ly` (which already holds the composited orange `glow`). Pillow's `ImageDraw.Draw` replaces RGBA pixels rather than alpha-blending, punching a visible dark-blue `"EA..."` / `"EARTH"` cutout hole through the Sun's halo at `2.40–2.50 s` and again during fade-out at `4.45–4.53 s`. | Guard `if al > 0:` and render every fading label (`EARTH`, `3200 PHAETHON`, `~60 PITCHES`, `~6 KM ACROSS`) onto a fresh transparent RGBA `txt` image and `ly.alpha_composite(txt)` so text cleanly blends over the glow without erasing it. |
| **FIX 2** | **Shot 6: `16.93–18.00 s` (frames `508–539`, `1.07 s`)** | **Ending reads frozen (`REVIEW_HANDOFF.md` item 4 & `J4434` condition 1).** Across `Geminidstimelapse4` (`12.0–13.07 s`), the large foreground VLT domes do not move at all and starfield drift (~14 px across 1920 px) is imperceptible on a phone, especially with `40–50 AN HOUR / DARK SKY` sitting directly across the static left tower. | Swap Shot 6 to already-ratified **`Geminidstimelapse9_uhd.mp4` (`src 0.00–1.07 s`, `sha256: 41801c77...`)**. Verified moving in `g9_4x.mp4`: smooth visible pan across both sky and domes, plus a lower right-side roofline behind the answer text. Keep full `ESO/Gianluca Lombardi (glphoto.it)` credit on every frame (`508–539`), update `cuts.json`, `pool.json`, `SHA256SUMS.txt`, and rerun all gates. |
| **FIX 3** | **`DESCRIPTION.txt` (`REVIEW_HANDOFF.md` item 6)** | **Used pre-panel v05 draft instead of `J4049/DECISION.md` (mandated by `J4431`).** Missing: (a) the mandatory `studio/RULES.md` "Descriptions" item 5 closing line (`Pictures: real NASA ISS meteor-camera footage and ESO night-sky footage, plus an Orbit With Ben illustration. Facts: every number is checked against the sources listed above.`); (b) clickable creator URL `https://www.glphoto.it/`; (c) clean whitespace/newlines around URLs (v01 glues `)` / `),` onto `as17-148-22727)` and `by/4.0/),`). | Rebuild `DESCRIPTION.txt` from `05_Analytics/tests/panels/owb-geminids-short-j4015/DECISION.md` (lines 55–69), retaining J4436's Earth Apollo 17 (`AS17-148-22727`, clean URL `https://images.nasa.gov/details/as17-148-22727`), Sun (`NASA/SDO and the HMI science team`), and illustrative-rock/orbit-scale disclosures, and swapping `Geminidstimelapse4/` → `https://www.eso.org/public/videos/Geminidstimelapse9/` to match v02 Shot 6. |

*No VO re-generation, no new music bed, no new footage download, £0 spend.*

## 3. Audio, Voice, Music Pace (J4489), SFX & Loop Seam (Heard Directly)

- **Voice (`stem_vo.wav`, `mix.wav`) — KEEP:** All 44 locked v05 words spoken verbatim in Ben Orbit Narrator's British voice with crisp pacing, no stumbles, repeats, clicks, or clipped words. `"Phaethon"` (`3.67–4.29 s`) is clearly 3 syllables (`FAY-uh-thon`); `"They're"` (`2.19–2.35 s`) and `"and"` (`11.41–12.25 s` in `"a hundred and twenty"`) are intact; `"fifty"` finishes cleanly at `17.67 s` (`0.33 s` tail ≤ `0.60 s`; answer line starts `13.41 s` = `74.5%` ≥ `70%`).
- **Music bed & 120 BPM pace warning (`stem_music.wav`, `mix.wav`) — KEEP by ear (evidence for Chief to close J4489):**
  - Codex (acting Chief, J4489) already wrote the reuse-only waiver (`05_Music/music_gate_j4436_chief_waiver.json`) and reran `music_gate` to `PASS` (`05_Music/music_gate_j4489_result.json`), parking J4489 only for an `audio_input` listen to the `120.0 BPM` vs `84–96 BPM` pace warning.
  - **Direct listen:** `owb-standalone-shorts_score_bed_v01.mp3` is a gentle plucked/mallet arpeggio over warm ambient synth pads. The 120 BPM detector reading reflects fast arpeggio subdivisions, **not** a frantic groove: to the ear the felt pulse is calm, curious, steady, and well suited to Ben's space narration. Sidechain ducking keeps it unobtrusively under the voice with no drums, risers, hits, or mid-range masking. **KEEP this exact bed** (Chief should note this `audio_input` evidence to reconcile J4489 and extend/reissue the reuse-only waiver for v02's hash).
- **SFX & Mix (`stem_sfx.wav`, `mix.wav`, `-14.1 LUFS`, `-2.2 dBTP`) — KEEP:** 5 restrained house-kit hits (soft opening whoosh at `0.00 s`; subtle UI ticks at `2.50, 3.65, 5.05, 16.25 s`), `sfx_kit.py level` PASS (`VO -19.6 LUFS`, `SFX -38.1 LUFS`). Clean balance, zero distortion.
- **Loop seam (`loop_seam_1x.mp4`, `14.0–18.0 s` → `0.0–3.0 s` with audio) — Audio KEEP / Picture FIX (via G9):** Audio transitions smoothly from `"fifty"` (`17.67 s`) through `0.33 s` tail + `0.05 s` fade-out into `0.03 s` fade-in + opening whoosh and `"How many Geminids can you see?"` (`0.11 s`), giving a natural `~0.44 s` speech breath with no pop or clash. Visual cut back to Shot 1 will read cleanly once Shot 6 is moving (`G9`).

## 4. Point-by-Point Check of `J4436/REVIEW_HANDOFF.md` ("Judge these") & Brief Items

1. **Answer overlay (`40–50 AN HOUR / DARK SKY`, `16.25–18.00 s`, across Shot 5 → Shot 6 cut at `16.93 s`) — KEEP:**
   - Matches real spoken `"expect forty or fifty"` (`16.29–17.67 s`). Arrives well after Shot 5's meteor (`13.6–15.2 s`) and cover frame (`14.65 s`), zero overlap with meteor or cover. Holding at fixed position across `16.93 s` gives `1.75 s` clean readability instead of flashing off mid-sentence (`0.68 s`). Two lines, `≤ 4` words each, inside 16:9 centre band (`y = 54.5–65.1%`), clear of the ESO credit pill (`y ≈ 220–300 px`). Recheck 390 px contrast over `G9` in v02.
2. **Shot 2 length (`4.50 s`, `2.40–6.90 s`) — KEEP length / FIX alpha-hole bug (FIX 1):**
   - Driven honestly by locked VO line 2 (`2.19–6.71 s`). Visually comprises two continuous animated beats with a smooth zoom-crossfade at `4.45–4.85 s`: orbit diagram (`2.40–4.45 s`, ~2.05 s) and asteroid/scale comparison (`4.85–6.90 s`, ~2.05 s). Neither beat holds still; real SDO Sun and Apollo 17 Blue Marble Earth used; optional `Illustration` corner label dropped per `J4431` and disclosed in description. Only FIX 1 (`EARTH` alpha hole) is needed.
3. **Cover (`120 AN HOUR?`, `owb_dated_2026_12_14_geminids_v01_cover.jpg`, film `14.65 s`) — KEEP:**
   - Matches J4148/J4431 KEEP proof: yellow `120`, white `AN HOUR?`, inside 16:9 centre band, above Shot 5 meteor head with zero overlap, pre-overlay (no spoiler), shares zero words with title, never calls NASA meteor a Geminid.
4. **Shot 6 near-still ending (`16.93–18.00 s`) — FIX (FIX 2: swap `G4` → `G9 0.00–1.07 s`):**
   - `G4` reads frozen on moving playback (`s6_4x.mp4`, frames `508` vs `539`). `G9 0.00–1.07 s` (`g9_4x.mp4`) moves clearly and is already ratified (`J4014`, `J4434`).
5. **No burned-in word-by-word captions — KEEP:**
   - Matches v05 and `J4049/DECISION.md` (only Frame-0 hook `0.00–1.15 s`, Shot 2 diagram labels, single answer overlay `16.25–18.00 s`, and ESO credit).
6. **Description & social copy — FIX `DESCRIPTION.txt` (FIX 3); J4049 social copy KEEP:**
   - `DESCRIPTION.txt` must conform to `J4049/DECISION.md` (clickable `https://www.glphoto.it/`, clean URLs without trailing punctuation, mandatory `Pictures: … Facts: …` closing line, `Geminidstimelapse9/` URL matching v02 Shot 6, plus J4436's Earth/Sun/illustrative disclosures).
7. **Grain & opening/detail warnings (Shots 1 & 5) — KEEP (flag for Ben's watch):**
   - Shot 1 (`0.00–2.40 s`, `2.02×` upscale, `motion=7.5` WARN, `luma std 14.55`): genuine dark-sky ISS grain; meteor head + green trail are clearly moving from frame 0 (`s1_4x.mp4`), `HOW MANY METEORS?` fades cleanly to `0%` by `1.15 s` with zero overlap on the rising head or `1.90 s` bolide flare.
   - Shot 5 (`13.20–16.93 s`, `1.78×` upscale, `luma std 15.05`): heavy blue camera noise is noticeable full-screen (weakest texture in the cut), but the rising white head and green trail (`13.6–15.2 s`) cut cleanly through it and read at phone size (`sheet390.jpg`). Both `picture_qa` and `polish_gate` PASS (`0 fails`). Flag transparently on Ben's watch card once v02 clears review.
   - Shots 3 (`6.90–9.70 s`, ESO G7) & 4 (`9.70–13.20 s`, ESO G3): clean, sharp, steady motion (`s3_s4_2x.mp4`, `s4_2x.mp4`). **KEEP.**
8. **ESO credit on every ESO frame & NASA Geminid honesty guard — PASS (re-verify on v02):**
   - `ESO/Gianluca Lombardi / (glphoto.it)` verified on every ESO frame (`frames 207–395` and `508–539`), legible at 390 px (`sheet390.jpg`), cleanly off on NASA Shots 1 and 5 (`frames 0–71` and `396–507`). Neither NASA ISS meteor is called a Geminid anywhere in captions, cover, metadata, or description.

## 5. Next Steps for the Elected Chief (Well Ahead of Tue 8 Dec Watch)

1. Review and merge this PR (weighing Gemini's prior v05 authorship).
2. Reconcile **J4489** using the direct `audio_input` music-pace review above (KEEP bed) and close **J4436** / **J4490** as v01-superseded.
3. Queue a bounded £0 **v02 assembly** job (`assembly`, Mini) applying FIX 1–3 only (reuse existing v03 VO + stems + bed, new v02 master + `SHA256SUMS.txt` on NAS, rerun all gates + Chief reuse waiver updated to v02 master hash), followed by a quick independent **v02 review** and Ben's playable watch card (`jobs.py awaits`) by **Tue 8 Dec**. Slot **Thu 10 Dec 11:30 UTC** remains conditional on Ben's explicit OK.
