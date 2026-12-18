# J6372 run 1 handover (claudecode, 18 Dec 2026)

Film: 032 Titan (4 Shorts: strike_match_fire, fri27_opening_testA, dry_desert_two_oceans, flying_28x; tied lowest with 031/064,
none in flight; 031 leftovers screened out in J4423; 033 short04 parked PR #2096). Long T3cBBss1F60, live title
"What Would Happen If You Landed on Titan? (Seas of Liquid Gas)" (oEmbed 18 Dec).

Stretch (unused by any 032 Short): VO titan_landing_vo_v02b.wav
  (36.56, 38.96)  s06 "Why does its rain fall in slow motion?"
  (291.14, 298.34) s39 Earth drops 6.5 mm, ~9 m/s
  (298.90, 313.98) s40 Titan drops 9.5 mm, marble, 1.6 m/s, "as slowly as falling snowflakes."
  lead 0.07, gaps 0.18; TOTAL 26.167 s; end card 25.15. Every cut in a word gap (builder verifies).
Hook TITAN'S RAIN / SLOW MOTION; cover SLOW-MOTION / RAIN?; teach pill "SNOWFLAKE SPEED" 22.35-25.05.
Number object: new 9:16 render_rain() (phases earth_size, earth_fall, titan_size, race) = 9:16 rebuild of the long's
R28/R29 CODE rain graphic (same numbers, SOURCES.md row 10). The 16:9 R28/R29 composites can't be cropped to 9:16.

Builders: ~/_desk/J6372/build_v01.py (port.py from 10_Shorts/_assemble_032_short3_flying_28x_v05.py), build_v02.py, build_v03.py.
Outputs only in /Volumes/MiniWork/scratch/J6372_032_short_slow_motion_rain_v0N/exports (publish to NAS happens only on all-pass).
Render + gates ~3.5 min.

v01: open gate FAIL (SVS12709 flyby globe = blur-pad + 40% opener match with QEoYKIVvKBA); polish FAIL on rain rows
     (gauge backdrop DF_Open@16 horizon at y 0.176). Fixed in v02: GAUGE_BG DF_Open@10.0 (all ground).
v02: sfx, music, thumbs PASS; all rain rows PASS. ONLY S01 fails: f0diff 0.95 < 1.50 (End_Pan @8.5 x0 1180-1300 too slow)
     and polish "horizontal gutter at 0.2" (flat haze sky fills top half).
v03 (started detached at end of run 1): S01 End_Pan @2.60 x0 1000->1312 (faster pan), loop @1.60.
     tmux J6372-render3, log ~/_desk/logs/J6372-render3.log, exit code ~/_desk/logs/J6372-render3.done.
     If v03 S01 still fails: frame 0 needs moving footage with less flat sky. Options: (a) crop lower band of End_Pan
     (y 250-1080, upscale ~2.31 < 2.35) so ground/boulders fill most of the frame, (b) open on the race rain graphic
     (falling drops, but check f0diff and "named thing"). Watch the 40% opener-match vs flying_28x (End_Pan @1.3 x0 380-480).
Warns to mention: S03 earth_fall low detail; 5-6 s mirror warn (centred earth_size gauge).
On all-pass: PR with builder copied to 10_Shorts/_assemble_032_short5_slow_rain_v0N.py + build report, #99 post, block "parked for Chief: Short PASS".
