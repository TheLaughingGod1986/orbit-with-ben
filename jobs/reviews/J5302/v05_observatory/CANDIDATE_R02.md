# J5975: R02 observatory replacement candidate (preparation, NOT enrolled)

Producer: claudecode, 15 Dec 2026. Under the Chief ruling at jobs/reviews/J5957/CHIEF_RULING.md and the J5961 FIX. Successor to the rejected evidence in PR #2010. The producer does not review this.

## Source
- ESO video `uhd_yb_paranal_02`, "Auxiliary Telescope at work at Paranal". Release 9 May 2014. Page: https://www.eso.org/public/videos/uhd_yb_paranal_02/ . File: https://cdn.eso.org/videos/ultra_hd/uhd_yb_paranal_02.mp4
- Credit (verbatim, required): **ESO/B. Tafreshi**. Licence: CC BY 4.0 under ESO's usage terms (https://www.eso.org/public/copyright/): "Unless specifically noted ... licensed under a Creative Commons Attribution 4.0 International License ... provided the credit is clear and visible". The page notes no specific restriction, and it says the material is not AI-generated. Third-party restriction: the credit must be shown clear and readable, with the wording unaltered and not hidden or disassociated from the footage. Do not imply ESO endorses the video.
- File: 3840x2160 H.264, 25 fps, 270 frames, 10.8 s, 71,419,456 bytes, sha256 `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`.
- Already a cleared studio asset: OWB 026 pool_v03.json (`uhd_yb_paranal_02`, "ESO (CC BY 4.0)"). This is a cross-film reuse, so the reviewer should check the 026 appearances against the reuse rules. The pool records "sky brightens toward dawn after ~6 s". This window uses source frames 0-66 (0-2.64 s), before that point.

## What it shows
A real time-lapse of ESO VLT Auxiliary Telescope 4 at Paranal working under the Milky Way. The dome and telescope move, and the sky moves. This is real camera footage, with no still pan and no synthetic motion. It shows astronomers' observing work, behind "after astronomers found similar worlds". It is not Lowell or the Pluto discovery, and no discovery claim, data screen or label is added. The large "4" is the telescope's own painted unit number.

## R02 recipe (replaces R02 only)
- Timeline frames 74-140 (2.466667-4.70 s), exactly 67 frames at 30 fps.
- Source frames 0-66, taken one after another and re-timed 25 to 30 fps (`setpts=N/30/TB`). Every output frame is a unique native frame, so there are no duplicated or blended frames. The time-lapse plays 1.2x faster.
- `scale=3413:1920:flags=lanczos,crop=1080:1920:1600:0,setsar=1/1,fps=30`: a static crop, full-bleed 1080x1920. Scale factor 0.889, which is a downscale (limit 2.35x). No pan, bars, blurred fill, grain, sharpening or contrast change.

## Bare floor, every frame (unchanged std 13.44 / edge 0.0259, fail only if both are below)
67/67 frames measured, **0 failed**. Min std 32.06, max std 40.16, min edge 0.0669. Data: `R02_BARE_FLOOR.json`. Script: `measure_r02.py` (polish_gate.edge_density, the same 960x540 gray basis as check_floor.py).

## Phone check (stills only)
`R02_crop_frames_0_66_phone.jpg` shows frames 0 and 66 at 270x480. The telescope dome and the Milky Way are recognisable at phone size. These are stills only: this session has no moving-video input, so **native motion has not been seen** and must be confirmed by a reviewer with demonstrated moving-video input.

## Composite floor, every frame
67/67 frames measured: the R02 recipe plus the master's `noise=alls=3:allf=t` grain plus the builder's own v03 caption chunks in this window ("after astronomers", "found similar", "worlds in the"; "reclassify Pluto" ends at 2.58 s). **0 failed**. Min std 34.70, min edge 0.0720. Data: `R02_COMPOSITE_FLOOR.json`. Script: `composite_r02.py`. This window has no hook or title (the hook ends at 2.20 s; the title starts at 9.50 s).

## v05 enrolment candidate (prep only, fresh scratch, no render, no NAS write)
- Builder: `_build_034_short05_pluto_reclassify_v03.py --mode prepare-enrollment --cut-version v05 --r02-source <ESO file> --film <film> --out <fresh scratch>`. v05 is v04 with only R02 replaced (kind `native_observatory`). It refuses render mode and checks the source sha.
- Key `034_short05_pluto_reclassify_v05`. **declaration_sha256 `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef`**: unchanged from v04, because the terminal-loop declaration covers only the R01/R08 flyby loop and cut index 7. **cuts_sha256 `42c2d260767ccb2f4283f4981dd8650e83c4bcf4303189770ea8db6487a20680`**.
- source_preflight: eligible_cut 7. Reuse failures on the full cuts: 0. R01 hook and grain MAE 4.9431/1.8670, R08 grain MAE 0.1844/0.2920 (limit 8).
- Contract delta against v04 `cuts_v04_enrollment.json`: 8 rows each. Only R02 differs (source, upscale, framing, note). Frame boundaries: R01 0-74, R02 74-141, R03 141-279, R04 279-366, R05 366-477, R06 477-588, R07 588-692, R08 692-710. So R03 runs 4.70-9.30 s, the number onsets stay at 242/271 inside R03, the title stays at 9.50 s, and the total is 710. The audio, words and caption inputs are the locked hashes that `verify_locked_inputs` checks. The declaration equals v04 after normalising the film path.
- Run on the Mini with the film read-only from the NAS studio-live store. Outputs went to fresh `J5975-prep-02` on MiniWork scratch. `J5975-prep-01` stopped before writing any output, because the first framing had no `offset` key; that was fixed.

## Open points for the independent reviewer and Chief
1. **Source path in the cut digest.** The R02 `source` in `cuts_v05_enrollment.json` is the local MiniWork scratch copy, because the film pool is on the NAS and the brief forbids a NAS write. If J5302 later places the file in the film pool, the cuts digest must be recomputed for that path before registry enrolment.
2. **Moving-video check.** The producer had stills and measurements only. Native motion, phone recognisability in motion, and whether a 1.2x time-lapse reads honestly must be confirmed by a reviewer with demonstrated moving-video input.
3. **Credit.** "ESO/B. Tafreshi" must be on screen or in the description, following the channel credit rules and ESO's terms.
4. **Cross-film reuse.** The same ESO clip was used as night-sky fill in OWB 026. The reviewer should check this against the channel's reuse rules.
