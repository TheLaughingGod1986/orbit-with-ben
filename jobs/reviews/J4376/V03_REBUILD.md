# J4376 v03 rebuild (claudecode, 2 Dec 2026, run 3)

Assembler: `02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/10_Shorts/lift_scholz_70k/_assemble_028_scholz_70k_v03.py`
Excerpt: as locked in EXCERPT_LOCK.md (61 words, 22.80 s with a 1.0 s loop; opens "Is this the first time a star has come this close?"; no Gliese 710).

All gates PASS: gate, dark_run (worst run 0), OCR every third frame (0 hits), SFX, music, polish (0/9 fail), picture QA (0/9 fail), cover.
Published as new v03 names to the NAS working folder and staging; v01/v02 untouched. Media is not in git.

## Run 3 fixes after the run 2 render failed
- dark_run FAIL (11 dark frames at 1.10-1.37 s): the SDO source fades to black from 45.5 s and has a hard cut at 43.67 s.
  Frame 0 now uses the only clean flare stretch, 43.72-45.50 s, slowed 1.25x (minterpolate blend).
- Frame 0 / loop upscale 2.53x (limit 2.35x): crop raised from 760 to 840 px tall (2.29x, WARN only).
- r15/16 path graphic dropped: its grey band tripped the split-panel seam check and its label turns to "1/5 light-year"
  inside the shot, which this excerpt never says.
- Label check by yellow-pixel scan of the 9:16 centre window: r09 is label-free 0-4.1 s, so the old s07 cut (r09 from 2.5 s
  for 1.98 s) would have flashed "Drift slowly sideways" at its end; r20 is label-free 9.0-14.6 s, so 11.7 s + 3.34 s overran.
  New plates: s02 r09 @0.0 (3.10 s), s04 r20 @11.2 (3.34 s), s07 r04 shower shell @4.5 (1.98 s; a red star passing the sun,
  over "every few million years, one of them"). All label-free at those offsets.

## For the independent reviewer to look at
- 0:01-0:02 the flare core is blown out with a thin dark outline. That outline is in the NASA SDO source (detector
  saturation, checked at source 44.85 s); it is not a render artifact.
- Frame 0 and loop are SDO at 2.29x upscale (polish WARN "may look soft"). Duration 22.80 s is outside the 16-19 s band (WARN).
- The long-film title card "What Happens When a Star Enters Our Solar System?" sits at about 10.5-16 s, carried over from v02.
- Planned title "Has a Star Come This Close Before?" (recommendation; Chief's call). No air date in meta.

Nothing uploaded, scheduled or spent. PR 1598 stays unmerged. No UAT approval.
