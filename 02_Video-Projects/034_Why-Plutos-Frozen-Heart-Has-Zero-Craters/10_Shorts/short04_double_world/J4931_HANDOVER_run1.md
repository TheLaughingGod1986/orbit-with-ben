# J4931 run 1 handover (Claude Code covering, 6 Dec 2026)

Done: step 1 of 4 (film + stretch picked) and stage 1 of the build (VO stem + word map). No picture,
no gates, no UAT, no upload, nothing spent.

## Pick: 034 Pluto, Short 4 "double world" (Charon discovery)
- Film counts (local + studio-live 10_Shorts): 024 7, 026 7, 027 6, 028 6, 029 6, 031 2, 032 4, 033 3,
  034 3, 064 4. 031's leftover VO was already screened out (J4423, cancelled 6 Dec 01:21Z), so 034 is
  the pick.
- This idea is unused: 034 Shorts are opening / water-ice mountains / frozen fossil. It is NOT the
  Charon stretch Codex rejected in J4396 run 3 (192.84-217.80, statement opener "At 1,214 km ...").
  This one opens on the long's own question line.

## VO (built, locked master v03, whole windows, no speed change)
| Slice | Source (s) | Text |
|---|---|---|
| S1 | 152.38-158.74 | Why did a secret 19,000 kilometers away turn Pluto into a double world? |
| S2 | 161.70-172.14 | At the Naval Observatory in Flagstaff, six miles from Lowell Observatory, astronomers refining Pluto's orbit notice images of Pluto look elongated. |
| S3 | 172.74-178.88 | The bulge cycles back and forth over 6.39 days, Pluto's rotation period. |
| S4 | 179.44-181.06 | They have discovered Charon, |
"June 1978." is dropped (it is its own sentence). In and out points are set on the 10 ms RMS envelope.
Lead 0.06 s, joins 0.18 s, tail 0.607 s. **773 frames = 25.767 s.**

Output times: "secret" 0.96 s, "19,000 km" 1.70 s, "Pluto" 4.36 s, "double world" 5.46 s, title window
9-14 s falls inside S2, "6.39 days" 19.80-21.26 s, answer "Charon" 24.60 s (95.5%). Loop: "...They have
discovered Charon, / Why did a secret...".

Files (NAS): `studio-live/.../034_.../10_Shorts/short04_double_world/06_Final-Exports/`
`034_short04_double_world_v01_stem_vo.wav` (sha 8453369c...) and `_words.json` (E1 record). The script
is beside them: `10_Shorts/short04_double_world/_build_034_short04_double_world_vo_v01.py`. Copy in ~/_desk/J4931/.

Open points for the Chief:
1. S4 is a clause ending on a comma ("Charon,"). It sits in a 0.46 s pause before "the largest...". J4396 run 3 set a precedent for clause lifts.
2. 50 tokens / 54 spoken words, just under the 55-65 E1 guide. "June 1978." would add 2 but push it to about 27.6 s.
3. The noun "secret" lands at 0.96 s and the surprise "19,000 km" at 1.70 s (onset convention as in J4117).

## Stage 2 (next run): picture, overlays, audio, gates
Port `short03_frozen_fossil/_build_034_short03_frozen_fossil_v01.py` (509 lines). It imports the short02 v02
helpers, so don't copy them. Set STEM/EXP_DIR to short04_double_world, TOTAL_FRAMES 773, and choose a real ISO AIR_DATE
placeholder. Proposed shot plan (output s):
- R01 0-2.5 frame 0: M1-B opener on **PIA19968** (Charon, 2000x2000). Use a tight 9:16 crop inside the disc so the
  subject is at least 60% and the sky at most 30%. Push at least 15% (1.00->1.18) in 1 s plus a light sweep by 0.5 s (adapt s2
  `render_r01_open_9x16`). Hook caption, for example "PLUTO'S 19,000 KM SECRET?" (named thing). Don't open
  on the LORRI flyby video: short01, short02 and short03 already open on it, so the open gate's same-background check would fail.
- R02 2.5-6.6 "turn Pluto into a double world": PIA19966 (Charon + Pluto composite) or the PIA19856
  true-scale pair. Watch the black gap between the discs (sky share).
- R03 6.6-~12 Naval Observatory: native motion is needed in 4-8 s (no static crop-zoom, per the J4396 FIX).
  Options: The Pluto System webm or the LORRI Pluto+Charon orbit webm (burned-in labels and tiny discs, so
  crop and check), or an own animated treatment.
- R04 ~12-17 "images of Pluto look elongated": File_Charon_Discovery.jpg (1416x1072, the 1978 USNO plate).
- R05 17.2-23.4 TEACH: a "6.39 DAYS" bulge-cycle number object (animated bulge rotating on a day counter
  0->6.39), placed outside 9-14 s. Two lines, no box, width at most 0.6 W.
- R06 23.5-25.77 "They have discovered Charon": PIA19932 / PIA19968, then a loop into frame 0 (same
  source and crop as R01, per the short03 terminal-loop contract).
Exact long title at 9.5-13.5: "Why Pluto's Frozen Heart Has Zero Craters". Bed: own 05_Music bed (as in
short03). House SFX kit_v01. Run all seven gates, then publish (after the gates pass), contact sheet, #99, block
"parked for Chief: Short PASS". Move 06_Final-Exports out of the shared checkout if the render writes there.
