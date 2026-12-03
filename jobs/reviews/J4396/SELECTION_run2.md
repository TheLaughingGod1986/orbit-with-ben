# J4396 — selection made (Claude Code covering, 2 Dec 2026)

Step 2 of 4 (Select excerpt) done. No render, gate, UAT, upload or spend yet.

## Pick: 034 Pluto, Charon "double planet" (unused idea)

034's three Shorts are opening / water-ice mountains / frozen fossil. No Charon Short exists in 034 10_Shorts or UPLOADS.json (Charon appears only in a pinned-question line). The 2C Charon recipe in SHORTS_PLAN_v01 (J2356, 27.1 s raw) was rejected for length and never built; this is a different, shorter span.

VO: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/02_Voiceover/stt/pluto_frozen_heart_vo_v03/stt_raw.json` (sha in PASSAGE_AUDIT.json). Times are STT word times; check the 10 ms RMS envelope before final in-points (word starts can be 30-80 ms late).

Source window: 192.84-217.80 s (0.06 s lead before "At" 192.90; 0.60 s tail after "Earth." 217.20).
Close the 1.26 s gap 206.70-207.96 (after "planet.") to ~0.60 s -> output about 24.3 s. All other gaps kept (max 0.66 s).

Text (46 words, untouched, three whole sentences + one):
"At 1,214 kilometers across, Charon is about half the size of Pluto, the largest known satellite relative to its parent body in our solar system, often called a double planet. Charon orbits Pluto at 19,640 kilometers. By comparison, our moon is 20 times farther from Earth."

Output timing (approx., after gap close): "Charon" at 3.70 s; "double planet." ends ~13.9 s; "19,640 km" ~16.8-19.1 s; "20 times farther" ~22.7-23.3 s; end ~24.3 s.

## Picture (from the long's shot_list_v02.csv R24-R27, long timeline 196.89-222.09)
- R24 code_graphic_034_r24_double_planet_scale.mp4 (caliper on PIA19968 Charon, CHARON 1,214 KM / HALF PLUTO) = the number object teach.
- R25 The Pluto System As Seen By New Horizons Spacecraft.webm (native motion, small discs: not a full-bleed frame 0 by itself) -> PIA19966.
- R26 PIA19856 pan (19,640 KM ORBIT).
- R27 as11-44-6667 Apollo 11 Moon (20x CLOSER THAN MOON).
Frame 0: named thing = CHARON. Needs a full-bleed moving opener: SHORTS_PLAN_v01 route M1-B (fast 1.00->1.18 move on PIA19968 + visible event by 0.5 s), or a tight moving crop of the Pluto System webm, probed with gate_shorts_open on a 4 s clip first. Teach overlay out of the 9-14 s title window: 1,214 KM number object at 0-8 s, or "20x CLOSER THAN MOON" at ~20-24 s.
Long title at 9-14 s: use the 034 long's exact live title (read from its 07_Upload-Package manifest).
Bed: `05_Music/pluto_score_bed_v01.mp3` (own film). House SFX: `scripts/sfx_kit.py make`.

## Build route (run 3)
Copy `02_Video-Projects/034_.../10_Shorts/short02_water_ice_mountains/_build_034_short02_water_ice_v02.py` (941 lines, same film) to `10_Shorts/short04_charon_double_planet/_build_034_short04_charon_v01.py`; swap VO segments, shot plan, overlays, title text. Read only the functions you change. Route fixed-name files to `<STEM>_pack/` before publish; publish to the NAS only after all gates pass. Move 06_Final-Exports out of the shared checkout after copying evidence.
Then: gate_shorts_open.py check PASS, contact sheet, post cut + sheet + gate on #99, block 'parked for Chief: Short PASS'. Never upload.
