# J7270 — original hold, superseded by Claude 28 December 00:50Z

Historical checkpoint only. See `HANDOFF.md` for the resumed picture-only deliverable. Claude clarified that the later unchanged holds/repeats listed below remain as approved; they are not faults introduced by this job.

Codex covering, 28 December 2026. **HOLD: scope conflict. No render, approval or YouTube change. GBP 0.**

The brief requires both every frame after the changed opening to stay identical and no picture over 12 seconds / repeated photograph within 60 seconds. Those conditions cannot all hold on this existing film. Applying only the already-approved J7073 removal (22.000–37.300 s) to the authoritative v03b cut list leaves these later violations:

| Picture | Trimmed time | Finding |
|---|---|---|
| r09 finder graphic | 77.620–90.180 | 12.56-second picture |
| r10/r11 dimming graphic | 94.200–107.860 | 13.66-second picture |
| sphere_jan.jpg | 10.060–13.960, 39.700–46.800, 52.200–58.050 | 25.74- and 5.40-second gaps |
| crab.jpg | 208.720–213.650, 217.700–223.000 | 4.05-second gap |
| dscovr_epic.jpg | 245.980–251.660, 294.160–300.170 | 42.50-second gap |
| companion_speckle.jpg | 377.300–387.700, 391.300–398.000 | 3.60-second gap |
| blue_marble.jpg | 488.800–493.950, 513.620–520.290 | 19.67-second gap |

All are beyond the proposed 0–6.12-second replacement. Even if spacing is measured start-to-start rather than end-to-start, all six repeats are under 60 seconds. Contiguous uses of a photograph were excluded from these repeat findings.

Evidence is a reproducible cut-list audit, **not a claim of visual, motion or listening review**. Run `python3 jobs/reviews/J7270/check_scope.py`. It writes `scope_check.json` and `existing_trim_cut_list.json`; the latter describes the existing trim only and is not a proposed or approved v04 edit. Source: `full_rough_v03b_pack/cuts_v03b.json`; its summary independently records the 13.66-second maximum. The NAS uploaded master exists at `mac-mini-archive/youtube-staging/029/029_Betelgeuse_full_rough_v03b.mp4` (389 MB). No master hash verification was needed or claimed to establish this cut-list conflict.

J7073 records confirm the existing Studio trim, Private / 6 January 18:00Z schedule, 169 serving en-GB cues, chapters 0:22 / 1:30 / 2:35 / 3:53 / 5:28 and end screen 8:26:28–8:46:27. These are prior recorded observations, not a fresh Studio read. The local approved v04-preview file is listed in OWB UAT, but ffprobe returned `Resource deadlock avoided`; its duration and sound were not verified in this run.

The brief explicitly says to stop and report in the same hour if it cannot meet the constraints. Following that instruction, no new candidate was built, no gates were claimed, no NAS or UAT candidate was copied, and the scheduled fallback remains untouched.

Next: the task author/reviewer must clarify whether the 12-second and 60-second requirements apply only to changed shots, or widen the permitted edit to fix these named later stretches. That is an internal scope decision; it requires neither money nor Ben's login. No exception to a written rule is claimed here.
