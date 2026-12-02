# J4319: OWB 025 E1 Short C (Mars), pre-assembly checks (ruling 5)

- **By:** `claudecode` (worker), 2026-12-01 ~16:20Z. **This is not a PASS. The Chief decides.** £0. No YouTube writes.
- **Status:** ruling 5 checks are done (below). The assembler and render are **not started**: one 25-minute run could not fit adapting the 1,278-line `_assemble_033_short2_v01.py` and rendering it. The next run starts at step 2.

## 1. LISTEN.md (J4318)

Gemini's blind listen says **CLEAN** (moderate confidence). It calls no join audible. The only pickup/locked splice (1.64–1.86 s) sounded continuous to it. Its "most likely" point, 13.3–13.7 s, is a closed pause inside the locked VO, and it judged that point not a defect. **Nothing to fix. Nothing re-voiced.**

## 2. words.json vs the master VO

- Master VO: NAS `025…/02_Voiceover/e1_mars_pickup_join_v01.wav`, sha256 `b355d5a03874c34fd931d445dbfa0f8c9a03966d126b8ba9b060a7f718a2341f`. I re-hashed it this run and it matches the brief and `PICKUP_GATE.md`.
- words.json: `e1_mars_pickup_join_v01_words.json`, 16.379 s, 47 words, segment map included. **It is on branch `claudecode/j4318-e1-pickups` (commit `817beacf04`) and is NOT on the NAS.** Only the .wav is in `02_Voiceover/`, and that branch is not merged. The assembler should read it from that commit, or the Chief merges J4318 first.
- Independent check: I ran local faster-whisper small.en (£0, `whisper_check.py` here) on the master. It heard the same 47 words in the same order. The one difference is spelling: words.json has **"tire"**, the audio and script say "tyre". **Captions must use the British spelling "tyre".** I did not finish the timing comparison because the strict text match stopped on that spelling. Gate 2 timing ("robots" ends 1.10 s) is the Scribe value in `PICKUP_GATE.md`.

## 3. Frame 0: real-camera moving Mars clip and its licence

| | Pick: **Curiosity billion-pixel Mastcam panorama video** | Alternative: Perseverance descent/touchdown onboard cameras |
|---|---|---|
| NASA id | `JPL-20200303-MSLf-0001` ("NASA's Curiosity Mars Rover's 1.8 Billion-Pixel Panorama") | `JPL-20210222-M2020f-0001` |
| From 025's own sources | Yes: `07_Edit-Project/nasa_pool_v01.json` (gale_desert). The binary is archived at `/Volumes/data/mac-mini-archive/2026-11-05/YouTube/orbit-with-ben/02_Video-Projects/025_Could-A-Robot-Survive-On-Mars/07_Edit-Project/nasa_pool_v01/gale_desert/JPL-20200303-MSLf-0001.mp4` | same archive, `launch_edl/` |
| sha256 | `fb4814ba727cb7515f23648689ae733e1bedf722fba917b2ca9861f0cc44e6c2` (matches `SHA256SUMS_OWB025.txt`) | `85a50c53…0abe` |
| Specs | 1920×1080, 30 fps, 189.3 s | 1920×1080, 30 fps, 205 s. The camera view is a small centred window, so a 9:16 crop is soft |
| Real camera, moving | Yes. A slow pan across real Mastcam images of Gale Crater, with Curiosity's own deck coming into view | Yes. Descent camera, with dust at touchdown (src ~160–170 s) |
| Usable stretch | **src 9.0–11.5 s**: clean Gale landscape. 0–8.5 s carries the burned-in title and the "Voice of Ashwin Vasavada" lower third, **so don't use it**. From ~11.5 s the rover deck enters on the right, with black mosaic edge at bottom right from ~12 s. Crop the 9:16 window left of the black. See `frame0_candidate_pan_7-19s.jpg` (1 fps, src 7–18 s) | — |
| Credit | NASA/JPL-Caltech/MSSS | NASA/JPL-Caltech |

**Licence:** NASA imagery and video are generally not subject to US copyright. Under NASA's Images and Media Usage Guidelines, they may be used in commercial and educational media without permission if (a) NASA/JPL is credited, (b) nothing implies NASA endorsement, and (c) no NASA insignia or logo is used as a graphic. So: **mute the clip's audio** (it carries Vasavada's VO and music; the pool rule is "mute VO/music"). **Never show the NASA meatball end slate or the JPL title card.** Credit "NASA/JPL-Caltech/MSSS" in the pack and description. The pool's `credit` field already records this.

**Label:** MARS on screen from 0.0 s (ruling 5), over the src-9.0 s frame. The frame is textured edge to edge (crater floor plus rocks), which meets the textured-frame-0 rule.

## 4. Next run (step 2 onward)

1. Copy `033…/10_Shorts/_assemble_033_short2_v01.py` (newest; the J4306 caption ≤0.66·W and footage-under-title fixes are in its family). Set VO to the join wav (no lifts and no re-cut gaps: the join is already closed to 0.28 s). Use `VO_LEAD_S` 0.04. Set the end inside 16–19 s: last word "Orbit?" at 16.38 s, plus about 0.9 s of music tail, so **TOTAL ≈ 17.3 s**. Set a real AIR_DATE of `2027-01-08`.
2. Use the src copies in `/Volumes/MiniWork/scratch/J4319/src/` (pan mp4, descent mp4, PIA26673 arm-at-sunset GIF). Put cuts in the 0.28 s gaps (segment `out_in` times: 1.82, 3.10, 5.20, 7.34, 9.46, 11.14, 13.54, 15.60). Lines map to the 025 pool sections: dust (windscreen), frost/dusk_plain (cold battery), wheel PIA21486/17751 ("tyre that finally splits"), then Orbit for "Could Orbit?". Those stills are in the same 2026-11-05 archive.
3. Run polish_gate and `gate_shorts_open.py` against the last 10 Shorts. Copy the master to NAS `025…/10_Shorts/e1_c_mars_kills_slowly/06_Final-Exports/` plus OWB UAT, check its sha256, and park for the Chief.
