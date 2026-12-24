# J5678: Chief ruling on the HOS 011 retimed v02 package and the 7 missing opening plates

Chief of Staff review sweep, 24 December 2026, ~17:55 UTC. Decision: **accept the retimed v02 package as a record and merge HOS PR #1338; scope the 7 missing Part 01 opening rows as Route B (kept-still 2-cut slow pushes, 0 Flow credits, GBP 0); keep J5678 held until those plates are made and independently checked.**

## Evidence

- J5678 (macbook-2) was parked for Chief at 17:43Z. It delivered HOS PR #1338 (`macbook/J5678`, head `39d49608edc077e2ea6a5123a59583c2df0ecd45`, supersedes #1050). The PR changes 16 files, all under `02_Video-Projects/011_Surgery-Before-Anaesthesia/`, with no media in git. Checks: no-desk-close, contract, no-media, check, tests and atempo SUCCESS; reopen-desk SKIPPED.
- Derivative VO: NAS `02_Voiceover/J5678/hos_011_vo_v02_j5678.wav` SHA-256 `abb6d94bf8ac8755418b96290a7883f84dfb815885046d8297431e6040c7fbad`, ffprobe duration 518.800 s. Original `hos_011_vo_v01.wav` SHA-256 `d873f1d0...300ae2`, unchanged. `DERIVATIVE_AUDIT_v02.json` records delta -13.920 s, a byte-identical downstream tail and the preserved 0.700 s gap.
- `PICTURE_PLAN_v06_j5678.json`: 89 rows, contiguous 0.00-521.38 s with no gaps or overlaps, max row 8.00 s. 82 rows are BOUND_VERIFIED_FOR_J5669 and 7 are MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED (P1:07a, P1:07b, P1:08, P1:09, P1:10, P1:11, P1:13). I rechecked all 82 bound media files on the NAS: 82/82 exist, 82/82 SHA-256 match the plan, and none has an audio stream.
- `COMPOSITE_FRAME_CHECKS_v02_j5678.json`: 9/9 PASS.
- Spend: GBP 0, 0 credits, no generation.
- Perception honesty: checked from records, hashes, ffprobe and frame counts only. I did not play the video or listen to the audio. Ben's final watch stands.

## Ruling

1. **HOS PR #1338 accepted and merged as a record** at exact head `39d49608` through `safe_pr_merge.py --push`. Merge commit on HOS main: `4a5a468d175a364ad0842a95bd68e652f332574c`. The retimed derivative VO, the 82 bound rows, cue schedule v05, captions v02, description v04 and the music/end-screen retime stand as delivered. This is not a picture PASS or an assembly release.
2. **Missing opening footage: Route B.** Make the 7 rows P1:07a, P1:07b, P1:08, P1:09, P1:10, P1:11 and P1:13 as kept-still 2-cut slow pushes, the same way as the accepted J5668 Step-3 still pushes: one Nano Banana 2 start still per row (0 cr), then an ffmpeg 1920x1080 30 fps locked-off slow push in 2 cuts of 4.00 s or less where the row runs longer than 4 s, silent, covering the row's full window. Each still follows the required visual in `MISSING_OPENING_FOOTAGE_SCOPE_v01.md`: no text, letters, plaques or generated writing; no visible vapour; no third neck on the ether globe; no modern balloon; observers seated quietly with mouths closed; no gore. **Route A (Flow Veo Lite takes) is not authorized.** 0 Flow credits, GBP 0. Do not reuse rejected originals, freeze, stretch or pad.
3. **Optional notes:** P1:01 (`P1_05a_t01`) stays bound. It meets the answer-image gate at or before 5 s, and Warren does not have to be in frame 0. P1:06 (`P1_03a_t01`) stays bound. It is a J4643 KEEP, and the small distant soft-focus objects in the gallery do not read as pocket watches at full frame. Neither row joins the scope.
4. **Each start still and each finished plate gets a non-maker check** (not the agent that made it) before it is bound. A FIX still gets one corrected still, then falls back to the nearest cleared kept still of the same subject if that fails.
5. **J5678 stays blocked** until the 7 plates are made, checked and recorded. Then J5678 binds their exact hashes into `PICTURE_PLAN_v06_j5678.json` as v06b and hands off to J5669 (codex, independent acceptance). J5669, J4643 and J4644 stay held until then.
6. HOS PR #1050 (v01) is superseded by #1338. Leave it open; do not merge it.
