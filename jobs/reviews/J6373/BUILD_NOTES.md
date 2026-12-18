# J6373: 032 Titan Short 5 "slow-motion rain", FIX build for the J6372 ruling

Builder: `02_Video-Projects/032_What-Would-Happen-If-You-Landed-On-Titan/10_Shorts/_assemble_032_short5_slow_rain_v05.py`
(a copy of the v03 builder with the fixes below).

## Why the cut is v05, not v04
The first v04 render passed all 7 gates and the builder copied it to the NAS by itself. When I looked at it, S06
(PIA20016, 13.41-15.27 s) was blocky with a mosaic seam, and frame-0 motion was still 9.3. The second render (v05, first try) failed polish and picture_qa: the S02 Earth orb left a gutter, and S06 reused the S01 End_Pan stretch. So the orb now has scale 0.80, and S06 now uses SVS20311 Open @16.0. The builder won't
overwrite a version that is already on the NAS, and we never delete on the NAS. So the fixed cut is v05. The v04 files
on the NAS (`10_Shorts/` and `slow_motion_rain/06_Final-Exports/`) are superseded and should not be used.

## The ruled fixes (J6372 CHIEF_RULING items 1-7)
1. Code graphics: there are only 2 now, never back to back. S07 marble (6.5 vs 9.5 mm, 15.27-18.30 s), then real
   S08 Titan ground (18.30-19.54 s), then S09 race (19.54-22.20 s). The earth_size and earth_fall graphics are gone,
   which also removes the S03 low-detail warn and the 5-6 s mirror warn. The SNOWFLAKE SPEED pill and its tick are
   dropped, so the rain number object is the Short's only Teach-on-screen overlay.
2. Title (9-14 s): no graphic before 15.27 s. Under the title are S04 Earth storm clouds, ending at 9.93 s, and
   S05 PIA21610, ending at 13.41 s. Both are real stills.
3. Swath edges: every still uses a fixed crop inside the clean interior (`crop` = x0, y0, h in source pixels,
   at most 2.33x). PIA21610 is cropped at (300, 110, 860) and PIA21450 at (280, 105, 860). Neither crop has a navy
   corner or a slanted edge.
4. Numbers: the race shows "≈ 9 M/S" against "1.6 M/S", matching the VO. 9.2 is no longer on screen.
5. SRT: `srt_chunks()` builds it from all 67 words (0.11-25.05 s) with UK spellings (millimetres, metres,
   centimetre). Burned-in captions: a chunk that starts within 0.3 s of the title or during it is dropped, so no
   fragment appears after the title. Captions pick up again at 15.49 s on "NEARLY A CENTIMETRE".
6. Frame 0, cover and S05:
   - S01 is SVS20311 End_Pan @1.10 s on the right-hand side (x 1300 to 1436), tilting down from y 0 to y 220
     (crop height 860). It shows haze, dunes and boulders only, with no spacecraft. The tilt lifts frame-0 motion
     from 8.86 to 11.26 (f0diff 3.39). S11_loop returns to the same y 0 band.
   - The old Dragonfly close-up shot is gone. 13.41-16.81 s is now S05 PIA21610 methane clouds, then S06 Titan ground under haze
     (SVS20311 Open @16.0, right-hand side, clear of the lander), then the marble graphic.
   - S08 (18.30-19.54 s, "and drift down") is the Cassini haze-limb still PIA21902, cropped at (470, 100, 860)
     (2.33x). It replaced a second cut from SVS20311 Open, which picture_qa failed as the same stretch as S06.
   - S02-S04 show Apollo 17 Earth (AS17-148-22727) for the "On Earth" lines: the whole globe, then crops of the
     cloud.
7. Every hold is 3.90 s or shorter, and every cut falls in a word gap (the builder checks this). Exports go to NAS
   `032/10_Shorts/` and `slow_motion_rain/06_Final-Exports/` only. Nothing was copied to iCloud UAT.

## Final render (run 2, render8, 18 Dec 2026 17:34 UTC)

All 7 gates pass: gate_shorts_open PASS (motion 11.26, f0diff 3.39, cut1 2.53 s); thumb_preview frame0 and cover
PASS; sfx_kit level PASS; music_gate PASS; polish_gate 0/11 failed; picture_qa 0/11 failed. Warnings left: the
stills are upscaled 2.33x (inside the 2.35x cap), S08 has low detail (a soft haze limb), and the duration of 26.17 s
is outside the 16-19 s band (fixed by the locked VO stretch). Evidence is in `gates/`.
NAS: `10_Shorts/slow_motion_rain/06_Final-Exports/032_short_slow_motion_rain_v05.mp4` SHA-256 fd6fbe114ddcd8e578f2306491162e77563d16c4b797d6f09ca2e3ab5ec79c25.
