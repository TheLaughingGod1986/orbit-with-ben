# J4400 run 2 (Claude Code covering, 3 Dec 2026): WIP, not a PASS

v10 = v09 (2288ff3375) with R02/R03/R04 cut at 4.0 and 8.0 s; R03 (4.0-8.0 s) is held moving orbital Earth video from 031 (plate_031_r21_earth_limb_v01.mp4), native motion and no zoom. The tilt graphic stays the only overlay. Opener, tail, VO, stems and mix are v09's. GBP 0.

| Take | R03 | Result |
|---|---|---|
| 1 | 031 r31 DSCOVR EPIC (SVS 12312) | Rejected: frame diff median 44/255, jumps about 30 degrees per frame, would strobe. Its opener highlight knee was also removed: R09 failed the jitter row. |
| 2 | 031 r21, full height | Open gate FAIL: flat sky band read as blur-pad on 4 of 26 samples. Other six gates exit 0. |
| 3 | 031 r21, 826 px crop below the sky band, 2.32x | Rendering in tmux j4400-v10; log and .done in ~/_desk/logs/j4400-v10.*; output /Volumes/MiniWork/scratch/J4400_064_v10/exports. |

Next: read gates; inspect R03 full size for softness; confirm r21's original source ID and hash from 031 records; NAS v10 beside v09 with sha256 manifest; HANDOVER with E1 audit; update PR #1608; queue independent picture review. Known and carried: R01 exposure near 1-2.3 s and 2.34x softness; SFX hits at 4.21/16.1 s are v08's. If take 3 is too soft, report it with r26/r04a as the remaining held moving candidates.
