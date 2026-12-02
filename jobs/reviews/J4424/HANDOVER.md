# J4424: 064 Short 4 Uranus sideways v09 (Claude Code covering, 2 Dec 2026)

v09 candidate, sha256 2bf6eb5cc66242abe55c0d472758bb03c64bd1874a9680fcab1fc6dad87ffa2d, 25.833 s. NAS `06_Final-Exports/v09/`, 41 of 41 hashes OK, beside v08 (untouched). All seven unmodified gates exit 0 on the final take. ebur128 -14.1 LUFS, -2.1 dBFS. VO, bed, SFX stems and the calibrated mix are byte-identical to v08.

| J4422 item | v09 |
|---|---|
| 1 tilt graphic | Dashed upright 0° line, axis turning to 97.77°, clockwise arc from 12 o'clock; text at y=470, off the arc and above captions. Plate pulled back so the rings show. |
| 2 wrong planet | R06 13.08-17.08 s (4.00 s); Earth from 17.08 s. |
| 3 Earth jump cut | One Earth shot 9.46-13.08 s. R01 ends 2.33, R02 4.75, R03 6.92, R04 9.46. An extra Uranus shot was needed: 2.50-9.45 s does not fit two shots that also keep the second cut before 4.8 s and each at 4 s or less. |
| 4 title, grain | Title lines max 756 px (right edge 918 px, 85%). `noise=alls=4:allf=t`; black corners std 0.82-1.09 at 9.0/10.5/17.2 s (were 0.00). |
| 5 frame 0 | weic2332a_hires pull-out: 16% in 1 s, 0.0% pixels below RGB 30 at frame 0 (v08 35.7%). Frame diff 3.34; no near opens found. Max upscale 2.34x, so "may look soft" is still warned. |

**PIA01492, named in the brief as a Uranus plate, is Neptune. Not used.** PIA18182 was tried and rejected (smooth disc, jitter FAIL).

Open for QA and Chief:
- **J4400 4-8 s hold is NOT cleared.** R02-R04 are still stills with a 4% push. The one permitted overlay is the angle graphic, so no size-comparison animation was added. Softness of the opener also remains a judgement.
- **Opener/end jitter reads are sensitive.** The plate is so smooth that polish_gate's centre-patch read is noisy. With the brief's full-frame grain, R01 reads pass (0.086 px on take 1, the same opener). Without grain, the same linear zoom probes 0.77-1.9 px. R09 passes only with a 2% move (0.31 px grain probe). Six earlier takes failed a gate and are kept in /Volumes/MiniWork/scratch/J4424_064_v09/rejected_take1..6 (take 6 cleared polish but failed the open gate). Please judge real smoothness by playback. A 4-8 s moving source would remove the issue.
- R01's light band lifts exposure to the end of the shot; at 1 s the polar cap is near white. Check by eye.
- SFX hit times are v08's, so the 16.1 s hit no longer lands on a cut.
- Stills, gates and measurements only: no hearing or motion perception claimed.
- Rule 35 spacing: 033 Short 3 airs 6 Jan 2027.

No PASS, UAT, upload, schedule or spend.
