# J7169 — WW2:024 P-39: non-maker visual sign-off, diagrams_v02 + ARCHIVE_HARVEST_v02

- Reviewer: `claudecode` (Mac mini, Claude Opus 5.5). Non-maker: the maker was `gemini` (J7164); the J7154 fix list was also `gemini`'s.
- Reviewed: ww2 PR #679 (head `gemini/J7164-024-diagrams-v02`), the six 1920x1080 PNGs on NAS
  `studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/03_Picture/harvest_v01/diagrams_v02/`,
  checked against `03_Picture/HARVEST_v01_REVIEW_J7154.md` (ww2 PR #678, merged).
- Method: each full frame viewed as an image, plus 2-3x zoomed crops of the D1 nose/gearbox and cockpit, plus a pixel column read of the D1 gearbox against the fuselage outline. Harvest JSON checked by script.

## Verdict per diagram

| Diagram | Lines | Verdict |
|---|---|---|
| D1_mid_engine_layout | P11-P12 | **KEEP** |
| D2_turbo_pump | P15 | **KEEP** |
| D3_power_vs_height | P16, P21 | **KEEP** |
| D4_zeros_above | P32-P35, P51 | **FIX** (one change) |
| D5_low_vs_high | P49-P52 | **KEEP** |
| M1_alsib_route | P42 | **KEEP** |

### D1: KEEP
- Spinner is a proper cone. The 37 mm barrel leaves through the spinner tip on the centre line. Blades join the spinner's rear edge above and below the barrel and never cross it.
- `Cannon through hub` pointer (x 260-308) and `Gearbox` pointer (x 487-535) both stay clear of the blades (x 418-445) and of the nose-gear strut.
- Gearbox stays inside the fuselage. Pixel read at x=540: gearbox bottom edge y≈575, outer skin line y≈584-587, so about 9 px of skin between them.
- Pilot: a seated figure with head, torso and bent legs, inside the canopy above the drive shaft, ahead of the engine. Simple but reads as a pilot, and it is labelled. The engine sits behind the pilot, the long drive shaft runs under the cockpit to the nose gearbox, and the nosewheel is there.
- Labels: 6, all 1-3 words, nothing clipped and nothing colliding.

### D2: KEEP
- Compressor impeller and exhaust turbine rotor are clear bladed wheels, both on one straight shaft with two bearings. The inline V-12 has a six-bank cylinder row, block and sump.
- `Squeezed air` ends at x≈505 and the yellow duct passes x≈560 at that height. `Hot exhaust` starts at x≈1417 and the red duct passes x≈1330. Both are clear.
- Labels ≤4 words; nothing clipped.

### D3: KEEP
- The dashed guide at x=828 is clear of `Power starts falling`. The pointer arrow starts at x≈838 and the text at x≈880.
- `Power` ends at x≈232 and the Y-axis is at x=312, so 80 px of padding.
- `Without turbo` (top y≈650) sits about 35 px below the red curve at its right end. Clear.
- Labels ≤4 words.

### D4: FIX
- Done right: the Zero and P-39 side profiles are recognisable (radial cowl vs. spinner nose). The red ceiling bar, `X` and `Cannot climb` replace the upward arrow. Labels ≤4 words and nothing clipped.
- **Fix (one change):** the dashed climb path (x≈1362, y≈537-705) floats about 340 px to the right of the P-39 (x≈725-1020) and is not connected to it, so a viewer cannot tell whose climb is capped. Move it so it rises from the P-39. Either:
  - shift the P-39 silhouette and its `P-39 below` label right until the plane sits directly under the path at x≈1362 (or start the path just above the P-39 canopy); or
  - move the path, cap bar and `X` to x≈880, above the P-39 canopy. Then check that the `X` (y≈450-500) stays clear of `Zeros above` (bottom y≈425) and move `Cannot climb` with it.
  - Change nothing else. Rerun the builder's label, clip and collision checks and the contact sheet.

### D5: KEEP
- Real silhouettes: bomber, two Zeros, the grey P-39 under a capped climb in New Guinea, two diving P-39s and three tanks on the Eastern Front. No text-only rectangles.
- Title `Low war, high war` is 4 words. `High: bombers, Zeros`, `Low: ground support` and `P-39 best below` are each 3 words. The centre label box covers the divider on purpose and cuts no text. The empty sky over the Eastern Front makes the point.

### M1: KEEP
- Natural Earth 1:50m coastlines and admin-0 borders are clipped cleanly to the map frame: Chukotka, the Seward Peninsula, the Alaska Panhandle, Hudson Bay and the US-Canada border.
- Route order is right: Great Falls (south of the 49th-parallel border) → Edmonton → Whitehorse (east of the Alaska border, inland of the Panhandle) → Ladd Field, Fairbanks (interior Alaska) → Nome (Seward coast) → Siberia. Direction arrows point westward. Gold (U.S. pilots) changes to red (Soviet pilots) at Fairbanks, which is historically right.
- Labels sit in boxes. Leader lines touch no other label. Nothing is clipped at the frame. `Ladd Field, Fairbanks` is 3 words and the footnote `Route approximate` is outside the frame.

## ARCHIVE_HARVEST_v02.json + ARCHIVE_PROVENANCE.md: KEEP
- counts `{KEEP 19, SPARE 22, REJECT 9}` over 50 items ✓
- `N10` is removed from the items and logged under `deduplicated_duplicates` as an exact SHA-256 duplicate of Row 1 (`9278d5b4…`) ✓
- `N9` is KEEP, promoted for P43 (NARA 52799 A.C., 4512x3527) ✓
- Rows 8, 32, 35 and 15 are REJECT with J7154 reasons. Row 15 is logged as a 779 px duplicate of N9 and misattributed ✓
- Every item has `licence` populated (none missing) ✓
- Provenance table rows carry the matching `[REJECT — J7154]` and `[Note corrected — J7154]` notes (6, 8, 9, 11, 14, 15, 20, 22, 31, 32, 35…) ✓
- Rule 1: every diagram label is ≤4 words, with no internal IDs and no clipped labels. The only layout defect is the D4 climb path above, which is not a label collision.

## Next
- D4 needs one rebuild (fix above) by a non-`claudecode` maker, then a quick non-maker look at D4 only.
- PR #679 can merge after the D4 fix, or now with D4 held back from the cut. That is the Chief's call. Not merged by this worker.
- GBP 0 spent.
