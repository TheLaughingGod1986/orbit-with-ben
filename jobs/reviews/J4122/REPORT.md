# J4122 implementation evidence — independent review required

Added an explicit version-3 source policy, `absent_sar_and_dar_pixel_array`. Both SAR and DAR keys must actually be absent; all present values fail. The declaration, opening and return must match strictly. Version 1/2 paths, recipe ordering, scale/crop/type limits, hashes, overlap/body/last-word protections, sampling positions and MAE threshold are retained. No source probe is rewritten. Output still requires explicit square SAR. All four numerical errors are retained even on a failed comparison.

Real encoded fixtures use spatially nonuniform 1280x720 testsrc2 and the actual 3008x1692 -> 952x1692 recipe. ffprobe confirms absent SAR/DAR, explicit-square control and non-square negative. Tests separate source preflight from rendered correspondence and exercise missing/mismatched policy, present malformed/sentinel/null/bool/numeric metadata, output SAR absence/non-square (including encoded fixtures), wrong order/offset/crop/interpolation/fps/dimensions/picture and existing v1/v2 safeguards.

## Unchanged production file: FAIL retained

Both code copies were checked against unchanged J3871 v04 and apple source, with local/NAS video and source/VO/SFX hashes verified. `CORRESPONDENCE.json` and `recheck.py` retain the declarations and reproducible receipts; the original prescription and words hashes are unchanged. Only the in-memory declaration opts into v3. No production evidence or media is rewritten.

Source preflight succeeds. Actual rendered correspondence FAILS at 0.758333 s: four MAEs are **4.7673, 59.4392, 1.1831, 0.4740**, against unchanged maximum 8. Thus eligible_cut is null. No tolerances, sampling positions or media were changed to evade it. Existing picture FAIL, five picture warnings and two unreadable music-comparison warnings from the prior complete rerun remain outstanding. J3871 is not reopened; J3816 and J3872 retain their holds/dependencies, including demonstrated audio/moving-video requirements. No motion or sound was perceived.

## Validation

- 52 terminal-loop tests PASS in each checkout, including encoded v3 fixtures and inherited protections.
- 12 picture-QA tests PASS. Both core checks and rules checks PASS. Whitespace checks PASS.
- HOS `check_all.sh`: ALL CHECKS PASS (including contract/package checks). Broader suites and hosted CI are recorded separately in the handoff; no green CI is inferred here.
- OWB tools suite: 96 run, 2 path-sensitive failures when TMPDIR was on /Volumes; rerunning all 12 gate_upcoming tests with the default local temp path PASSes. Those tests deliberately classify /Volumes paths as NAS-unreadable, unrelated to terminal_loop.

## Core baseline issue requiring reviewer attention

The prescribed full core_sync push exposed two pre-existing publishing-file differences. The canonical upload script calls channel.uploadFor(packageDir), but HOS's channel adapter does not export it. Importing that unrelated file would introduce an upload failure. Its temporary copied changes were removed before committing; no publishing code changes are in this pair. Only terminal_loop.py/test_terminal_loop.py hashes change in either lock, identically. Both local core checks PASS, while full cross-repo parity still reports those same two pre-existing publishing differences. `CORE_SYNC.json` records original and final entries. Do not claim a full-core parity PASS. Resolve or explicitly approve that baseline situation independently before merging; this implementer does not self-approve an exception.

No generation, spend, upload, UAT, production PASS or public metadata change. The paired code PRs are drafts pending independent elected-Chief review, CI and the recorded production correspondence failure. Review must not authorise reopening J3871 while that failure remains.
