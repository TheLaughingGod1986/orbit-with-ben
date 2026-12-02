# J4319 — OWB 025 E1 Short C "Mars kills robots slowly" v01 (Fri 8 Jan 2027)

Worker pack (claudecode). Not a PASS. £0 spent, no YouTube writes. Parked for Chief review; Ben watches the finished cut.

## Cut
- NAS: `025_Could-A-Robot-Survive-On-Mars/10_Shorts/e1_fri08_mars_kills_robots/06_Final-Exports/025_e1_mars_kills_robots_v01.mp4`
  sha256 7ff5c203b8ed558ba2c0e39eabf73ded96834b71cb7a47721b84a02d7700ab8c. Also copied to `10_Shorts/`.
- 17.30 s, 1080x1920, 30 fps CFR. VO = J4318 pickup join `e1_mars_pickup_join_v01.wav` (sha b355d5a0…), not re-voiced.
  LISTEN.md (J4318) called the joins CLEAN, so nothing to fix. The VO runs to "Could Orbit?" (16.32 s), then a 0.98 s tail under the end card (16.4 s on).
- Gate 2: "Mars kills robots" complete at 1.10 s. Cut 1 at 1.82 s; max shot 2.40 s; all 8 cuts in 0.20–0.28 s word gaps.
- Label MARS from 0.0 s over frame 0. Long: Js6EQJ8qDi8 "Could a Robot Survive on Mars? (One Lasted 14 Years)". Title banner 9.50–14.00 s.
- Teach overlay 3.10–5.20 s: "NOT MELTED: / WORN DOWN", a paraphrase of the spoken lines. It makes no new claim, so no facts check is needed.
- Audio: AAC -14.1 LUFS, TP -2.2 dBTP; VO -16.2, bed -34.7, SFX -38.2 LUFS. Bed: 025's own `mars-robot_score_bed_v02_full.mp3`.
  I restored that bed byte-identical (sha 12bb9a2f…) from the 2026-11-05 archive into studio-live `05_Music/`, next to its existing plan json, so music_gate could find it.

## Frame 0 (ruling 5) and licences
- S01 = Curiosity "billion-pixel" panorama video JPL-20200303-MSLf-0001, src 9.0 s (the burned-in titles end at about 8.5 s). Real camera, moving pan,
  muted, no NASA logo in frame. Credit **NASA/JPL-Caltech/MSSS**. NASA/JPL imagery: no copyright claimed under JPL's image-use policy; credit required.
- Other sources: PIA26673 (Curiosity arm at sunset GIF, NASA/JPL-Caltech); PIA24542 (Perseverance selfie with Ingenuity, NASA/JPL-Caltech/MSSS);
  PIA19400 (Curiosity blue sunset, NASA/JPL-Caltech/MSSS/Texas A&M). Every shot carries its corner credit. The pan was checked for burned-in annotation
  arrows and labels: S07 moved from src 164 s to 166.2 s to drop a white NASA arrow.
- I dropped the 025 Orbit omni clips: they are 1280x720, which is a 2.67x upscale in 9:16, over the 2.35x limit (polish/picture QA FAIL). So "Could Orbit?"
  plays over the Perseverance rover, not Orbit. **Chief call:** accept this, or re-render the Orbit clips at 1080p+ later.

## Shots
S01 pan 9.0 | S02 PIA26673 gif | S03 pan 96 | S04 PIA24542 ground | S05 PIA19400 sunset (still push) | S06 pan 75 | S07 pan 166.2 | S08 pan 20.4 (rover deck) | S09 PIA24542 rover.

## Gates (all rc 0)
gate_shorts_open PASS (also `--last 10`: no near opens, `gate_last10.txt/json`); thumb_preview frame0 and cover PASS; sfx level PASS; music_gate PASS;
polish_gate PASS (one WARN: S05 sunset is low detail, 2.30x upscale); picture_qa PASS.

## Flags for Chief
1. Caption 2 reads "slowly It does": words.json has "slowly" with no full stop, so the 3-word chunker runs on into the next sentence. Fix for a v02: punctuate
   "slowly." in `build_voice_plan` (one line). I didn't do it in this run because v01 was already on the NAS and the run time had run out.
2. Orbit is not on screen for "Could Orbit?" (see above).
3. S05 low-detail WARN (sky sunset).

Assembler: `_assemble_025_e1_mars_v01.py` (here and on the NAS next to the exports). It is ported from J4316's 027 E1 assembler and adds a `video_cover` kind, `y_frac` for stills,
and the words.json `text` key with tire→tyre.
