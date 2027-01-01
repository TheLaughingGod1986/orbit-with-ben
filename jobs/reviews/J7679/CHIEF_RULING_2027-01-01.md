# J7679: FIX P-40 harvest plan before assembly

Chief review sweep, 1 January 2027, about 08:35 London. WW2 PR #842 head ec41edea6d3679fb201a2462254ffe7a623f0fae is not merged. WW2 PR #848 head da44dd8628e113a41b06d09aef5d6bbdf222c00b is the independent review and is not merged.

## Verdict

FIX. Keep the audited archive pool as a harvest base. Do not treat PR #842 as ready for assembly, and do not merge it yet.

The Gemini review is upheld on the points checked here:

- Coverage opens at 0.00-11.84 s on P28, the North Africa B-25 Mitchells, and P2, Hall's 99th P-40L, starts at 11.84 s.
- Paragraph 7, 56.86-61.10 s, the Davis name reveal, is a GAP. P1 is used later, at 68.97-76.84 s.
- D2, subtitled as the Pantelleria six-into-pairs account, is on paragraph 17 at 193.34-205.28 s and on paragraph 61 at 739.268-750.148 s. Paragraph 14, 138.54-151.52 s, the Pantelleria paragraph, is a GAP.
- Paragraph 53 puts D2 on the first slot, 632.58-642.06 s, and leaves 642.06-651.54 s as a GAP.
- Paragraph 34 shows P1 at 406.78-418.67 s and D4 at 418.67-430.56 s. D4 has no state file recorded.
- Paragraph 57 labels both A6 and A2 "Anzio build-up, January 1944".
- Paragraph 18 slot 1, 205.28-213.07 s, uses P4, a February 1944 Anzio group, on the July 1943 deaths.
- Unmatched paragraph boundaries remain 7, 53 and 70.
- status.json picture stage still says "Detached J7672 harvest" and points at COVERAGE_J7672_v01.json and HARVEST_J7672.md.
- MAP-A: the Tunisia pointer runs through the word Tunisia.
- MAP-E: pointers run through Rome, Anzio, Naples and Foggia, and the coastline is coarse, with Sicily drawn as a simple wedge.
- Spare sheet 1: P19 and P20 are the same tent group, moments apart.

Keep: repaired W1_v03, P3_v02 and P27_v02; A2, A3 and A6 with their date limits; diagrams D2-D5 as assets; the F1/F2 film quarantine; A4, P43 and P14 uncounted; no proxy faces; no blank cards. Honest gaps may remain where no audited picture fits.

## Required correction

On PR #842, GBP 0, no new narration:

1. Open on P2 at 0.00 s. Move P28 to the bomber-escort beat. Put P1 on paragraph 7 so the Davis reveal is not a gap in the first 60 seconds.
2. Remove D2 from paragraph 17 and paragraph 61. Use D2 on paragraph 14. On paragraph 53, put D2 on the formation-criticism slot and do not leave that slot empty if D2 fits.
3. Record which D4 file belongs to paragraph 34 (D4_committee.png) and paragraph 47 (D4_file_waits.png). Swap paragraph 34 so the committee diagram comes before the Davis photo.
4. Restore the specific captions: A6 is 18 January 1944 LST loading at Naples, NARA 271813566 p.53; A2 is the 22 January 1944 German air attack on the Anzio invasion force, US Navy 80-G-223449. Neither is 27 January.
5. Replace P4 on paragraph 18 slot 1 with neutral aircraft or sky context, keeping the 60 s separation.
6. Rebuild MAP-A and MAP-E so pointer lines stop outside the label text. Rebuild MAP-E from Natural Earth 50m or 10m land, not 110m.
7. Replace spare P20 with a distinct unused audited still, preferably A3. P19 may stay.
8. Break the back-to-back diagram runs at 275.16-302.58 s and 468.82-494.52 s by putting an archive photo between the graphics, where an audited photo fits.
9. Resolve the paragraph 7, 53 and 70 end times from the retained v03 alignment before locking edit cuts.
10. Update status.json so the picture stage points at HARVEST_HANDOVER_J7672.md, COVERAGE_ORDERED_J7672_v02.json, GAPS_J7672_v02.md and SPARES_J7672_v02.json.

Do not gather new pictures unless a remaining gap cannot be covered honestly from the audited pool. Do not clear F1/F2. Do not render a cut. Return the updated PR #842 for Chief review. Do not merge PR #842 or PR #848 in the correction run.
