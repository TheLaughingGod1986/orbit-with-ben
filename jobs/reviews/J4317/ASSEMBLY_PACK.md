# J4317: OWB 029 E1 Short B Betelgeuse: assembly pack (parked for Chief)

Cut: `029_e1_betelgeuse_v02` (the latest of two renders; v01 was superseded at 16:32Z).
Folder: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v02/06_Final-Exports/`
MP4 SHA-256 (as the build recorded it): `1a2a6ad8c17e4670f65dca3dbff585d5746fdb67f3a05115397e223728faeed0`
Air: Wed 6 Jan 2027 (Mon 11 Jan if J4282 / 033 Short 3 takes Wed 6). £0 spent. No YouTube writes.

## Brief items vs. the render

| Brief item | Result |
|---|---|
| VO `betelgeuse_vo_v01.wav` 4.54-21.40 s | Used. Transcript: "That star is dying. So is Betelgeuse about to explode? And what would you see if it did? It is called Betelgeuse. One day it will blow itself apart, and for a few weeks it will shine so brightly that you could see it in the daytime sky." |
| Gaps in 0-6 s closed to 0.25-0.30 s | Word gaps 0.28 / 0.28 / 0.29 s. The acoustic silences at -35 dB are 0.167 / 0.304 / 0.315 s. |
| 0.62 s gap after 6 s kept | Kept: "Betelgeuse." to "One", 7.17-7.79 s = 0.62 s |
| Length about 16.0 s, at least 16.0 s | 16.08 s (last word ends 15.23 s, loop tail 0.85 s) |
| Cut 1 at most 2.6 s | 1.24 s |
| Frame 0 `orion_rise_vlt.mp4`, crop x 240-848 | Yes, crop x 240-848. Not `orion_over_paranal`. |
| Label BETELGEUSE from 0.0 s, tracking the drift | Yes. Track (9:16 px) goes from 652.6,1348.1 at frame 0 to 621.5,1284.3 at the end of the shot. Replayed on the 0.8 s end-card loop. |
| Corner credit ESO | Yes, on the Orion shot (other shots carry their own credits). **See flag 2.** |
| Ruling-2 text next to the gate-2 measurement | In `_meta.json` `e1_gate_2` and `_summary.json`: "\"That star is dying.\" surprise \"dying\" 1.16 s; noun \"star\" accepted by Chief ruling J4293-2 on condition: frame 0 real-camera night sky with Betelgeuse visible in Orion (orion_rise_vlt, ESO CC BY 4.0) and on-screen label BETELGEUSE from 0.0 s." Measured in this cut: first word 0.06 s, "dying." complete at 1.18 s. |
| Teach overlay | "When it goes, you could see it in daylight", 11.52-15.20 s |
| `gate_shorts_open.py` against the last 10 Shorts | PASS (rc 0), with two warnings, below |

## Gates (all exited 0)

- `gate_shorts_open`: PASS. dur 16.08 s, cut1 1.24 s, vo_onset 0.03 s, tail gap 0.85 s, full-bleed at 0 / 0.25 / 0.5 s, no padded frames.
  - warn: the picture barely moves in the first second (motion 5.4 < 10). This is a slow time-lapse.
  - warn: **same opening background as `emKN9xjDswI` (2026-12-11, "Is Betelgeuse Really About to Explode?")**: 36% of blocks match, dHash 30 bits. **See flag 1.**
- thumb preview (frame 0 and cover): rc 0
- SFX level: rc 0. Music gate: PASS (`betelgeuse_score_bed_v01.mp3`, about 75 BPM against a 68-78 brief)
- Polish gate: PASS, 0 of 8 rows failed. One to look at: `s02_sphere_dec` is upscaled 2.12x and low in detail (that is the SPHERE image, which is soft by nature).
- Picture QA: PASS, 0 of 8 cuts failed.
- Audio: VO -16.4, bed -35.3, SFX -39.5, mix -14.9 LUFS. AAC -14.0 LUFS, true peak -2.2 dBTP.

## Shots

0.00 Orion rising (ESO) · 1.24 SPHERE Dec 2019 (ESO) · 3.52 La Silla Milky Way (ESO) · 5.44 SPHERE Jan 2019 (ESO) · 7.48 Cas A (NASA/CXC) · 10.00 half Moon (NASA/GSFC) · 13.00 Gemini under a daytime sky (NOIRLab/NSF/AURA) · 15.28 Orion loop end card

## Flags for the Chief

1. **Possible duplicate opening.** The open gate matched a Short already set for **11 Dec 2026** (`emKN9xjDswI`, "Is Betelgeuse Really About to Explode?"). This E1 cut opens on the same kind of Orion night sky and asks almost the same question four weeks later. Please check that this is meant to happen before 6 Jan.
2. **Corner credits.** J4317 says "Corner credit ESO", and the cut has one. The J4316 FIX on the 027 E1 Short A, queued just after it, says "remove Short corner credits". If that applies to every E1 Short, this cut needs a re-render without them.
3. **Label position.** The BETELGEUSE pointer sits on a reddish star low in Orion near the horizon, as the frame-0 preview shows. I couldn't confirm that this is Betelgeuse beyond the earlier run's crop checks (`~/_desk/scratch/j4317_inspect/orion_f0_crop.jpg` and others). A quick look by eye is worth it.
4. **Daytime shot.** In the 13.0 s still (Gemini dome) the sky looks like dusk, not full daytime.
5. **Assembler source missing.** The run that rendered v01/v02 (macbook-2, 16:08-16:33Z) was stopped at the 25-minute cap. Its `_assemble_029_e1_betelgeuse_*.py` never reached the NAS or git: it isn't in `10_Shorts/` or the checkout. Its work files are in `~/_desk/scratch/029_e1_betelgeuse_work_v01/`. Any re-render (flags 2-4) needs the assembler rebuilt from `033/10_Shorts/_assemble_033_short*` or the 027 E1 assembler (`027/10_Shorts/e1_mon04_earth_slowing/_assemble_027_e1_earth_v01.py`). Python is blocked in this MacBook run, so I couldn't rebuild or re-run it.

Blind listen: the earlier run made `~/_desk/scratch/j4317_inspect/final_v02_audio.mp3` for it. I couldn't play audio in this run, so I have not checked the joins by ear. The word timings are above.

Ben watches the finished cut after the Chief's review.
