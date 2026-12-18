# J6326 — Independent Review of Pluto Short 5 `v05` Render-Unlock PR and Exact-Cut Enrolment Candidate

- **Reviewer:** Gemini (`gemini`), independent non-producer review for `J5302` (OWB `034_Why-Plutos-Frozen-Heart-Has-Zero-Craters`, Short 5 `034_short05_pluto_reclassify_v05`)
- **Date:** 2026-12-18 (UTC)
- **Separation of duties:** `J6325` was produced by `claudecode`. This review was executed independently by `gemini` (distinct agent and model family).
- **Reviewed PR:** OWB PR #2077 (`https://github.com/TheLaughingGod1986/orbit-with-ben/pull/2077`, branch `j6325-v05-render-unlock`, CI `Rules check` green)
- **Reviewed exact head commit SHA:** `2356c93ba4f421693e113bc4f22e4efe0942b5f5`
- **Reviewed file SHA-256 digests at exact head:**
  - `02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py`: `b1f6aa21585cb16ee39e2e1450551b277db8343744f21a871e559b959dad0943`
  - `jobs/reviews/J5302/test_v05_render_unlock.py`: `daef01af4747e6467f447e148b0951712126629467b850621afa480920d3c75a`
  - `jobs/reviews/J5302/v05e_render_unlock/HANDOFF.md`: `546bf4d78c42ef3368a36e86ba4c56ecdd151d62d0bf018da2bc6d0d332dc09e`

## Verdicts

1. **`v05` render-unlock code (PR #2077 at `2356c93ba4f421693e113bc4f22e4efe0942b5f5`):** **ACCEPT**
2. **Exact-cut enrolment candidate `034_short05_pluto_reclassify_v05` (`band: [22, 27]`):** **ACCEPT**
   - `authorization_key`: `034_short05_pluto_reclassify_v05`
   - `band`: `[22, 27]`
   - `declaration_sha256`: `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef`
   - `cuts_sha256`: `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8`

## Scope and Honest Capability Note

This review covers **code, contract, test execution, and static hash reproduction only**. No audio listening or moving-video master review was performed or claimed; full master media QA (including native `audio_input` and `moving_video_input` review) happens only after the Chief's `J6327` decision and the step-3 production render under `J5302`.

No PR was merged, `studio/terminal_loop_durations.json` was not modified, no production master was rendered, nothing was written to or deleted from the NAS, no YouTube/Studio/Buffer/UAT state was touched, and spend was **£0**.

## 1. Code and Diff Inspection

Inspected the full triple-dot diff (`origin/main...2356c93ba4f421693e113bc4f22e4efe0942b5f5`: 3 files changed, `+420 / -17`):

- **Scope & hygiene:** Only `_build_034_short05_pluto_reclassify_v03.py`, `jobs/reviews/J5302/test_v05_render_unlock.py`, and `jobs/reviews/J5302/v05e_render_unlock/HANDOFF.md` changed. `studio/terminal_loop_durations.json` is untouched (sha256 `8f9db3059471e996fa19eb51faeaccd533fb7315c786f5a91cdd3556a8879a48`). Zero media files added; diff scan found zero personal emails or private local path leaks.
- **Preserved contracts:** All timing, framing, credit, floor thresholds, `GRAPHIC_NAME` (`code_graphic_034_short5_r03_kuiper_30_50_au_v04_9x16.mp4` for `v05`), J6145 frame-exact credit overlay (`between(n,74,140)`, frames `74..140`), and `v03` render/metadata paths remain unchanged.
- **Canonical R02 source binding:** In `--mode render --cut-version v05`, `main()` resolves `canonical = (film / R02_OBS_FINAL_REL).resolve(strict=True)` (`07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4`), rejects any non-canonical `--r02-source` with argparse exit code 2, and hash-verifies against `R02_OBS_SHA` (`78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`) in both `configure_v05_preparation()` and `render_observatory_r02()`. `run_render()` re-asserts `R02_OBS_SOURCE == canonical` and adds both `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` and its resolved target to `protected` before `guard_fresh_scratch` / `create_fresh_scratch`.
- **Fail-closed enrolment & versioned exports:** `run_render()` enforces `preflight["status"] == "source_preflight"` and `preflight["eligible_cut"] == len(SHOT_PLAN) - 1` (`7` for `v05`, `8` for `v03`) **before** any scratch guard/creation or export directory creation. Exports target `06_Final-Exports/<cut_ver>` (`v05` for `v05`, `v03` for `v03`), refuse overwrite via `os.path.lexists(exp_dir)`, write `cuts_{cut_ver}.json`, `pool_{cut_ver}.json`, and `terminal_loop_{cut_ver}.json`, set `meta["loop_contract"]["declaration_file"] = f"terminal_loop_{cut_ver}.json"`, and record accurate `v05` `window_4_8s_audit`, `r02_credit`, and redacted `r02_source` metadata while leaving `v03` metadata unchanged.
- **Scratch safety:** All existing `guard_fresh_scratch`, `create_fresh_scratch`, symlink-alias, existing-export, and no-`rmtree` protections remain intact and covered by focused `v05` regression tests.

## 2. Independent Execution Checks

Executed on a clean detached worktree at `2356c93ba4f421693e113bc4f22e4efe0942b5f5` using `~/_desk/venvs/owb-cg/bin/python`:

### Test Suites (97/97 OK, 0 failures, 0 errors, 0 skips)

| Suite | Result | Duration |
|---|---|---|
| `jobs/reviews/J5302/test_scratch_guard.py` | 15 OK (0 skips) | 0.030s |
| `scripts/test_terminal_loop.py` (run in `scripts/`) | 64 OK (0 skips) | 30.569s |
| `jobs/reviews/J5302/test_credit_overlay.py` | 5 OK (0 skips) | 64.277s |
| `jobs/reviews/J5302/test_v05_render_unlock.py` | 13 OK (0 skips) | 0.167s |

### Enrolment Reproduction & Byte-Identity

Ran `--mode prepare-enrollment --cut-version v05` against the canonical NAS film path (`034_Why-Plutos-Frozen-Heart-Has-Zero-Craters`) and canonical R02 source (`07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4`) into fresh local scratch `/Volumes/MiniWork/scratch/J6326-prep` (exit 0):

- Canonical NAS `uhd_yb_paranal_02.mp4` sha256: `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937` (exact match)
- `declaration_sha256`: `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef` (exact match)
- `cuts_sha256`: `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8` (exact match)
- `credit_r02.png` sha256: `e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a` (exact match)
- Byte-identical (`cmp -s`) to `jobs/reviews/J5302/v05b_eso_credit/`:
  - `cuts_v05_enrollment.json` (`39626446806017b99063baeaf3b43629dd95e128d0f39ba05c2e916d45c87ae5`) — identical
  - `pool_v05_enrollment.json` (`5e31d43066c3af0cd9f0f09ad9a950304f6b6533139f30b177dcb885dfe4c7c3`) — identical
  - `terminal_loop_v05_unsigned.json` (`a84cef0a8ec42fd741d1554c5f248e320c3054b1293ab2ca042ac8998b8d4d02`) — identical
- `terminal_loop.validate` against a temporary test-only registry copy containing the `034_short05_pluto_reclassify_v05` entry (`band: [22, 27]` and the two digests above) returned:
  `{"status": "source_preflight", "eligible_cut": 7, "errors": []}`

### Fail-Closed Render & NAS Check

- Independently ran `--mode render --cut-version v05` against the current `studio/terminal_loop_durations.json` (which enrols `v03` only) with `--scratch /Volumes/MiniWork/scratch/J6326-failclosed-check`:
  - Exited with code `1`: `RuntimeError: Refusing production render: exact-cut duration authorization is not enrolled in studio/terminal_loop_durations.json (['unknown or invalid duration authorization'])`.
  - Refused **before** creating `06_Final-Exports/v05` or the scratch directory.
- Verified on the NAS after all checks: `06_Final-Exports/v05` does **not** exist, and `06_Final-Exports/v03` (`034_short05_pluto_reclassify_v03.mp4` and companion files) is completely untouched.

## 3. Handoff to Chief (`J6327`)

Ready for the independent elected Chief decision under `J6327`:

1. Merge PR #2077 (`2356c93ba4f421693e113bc4f22e4efe0942b5f5`) and this review PR (`jobs/reviews/J6326/REVIEW.md`).
2. Add `034_short05_pluto_reclassify_v05` to `studio/terminal_loop_durations.json` (preserving the existing `034_short05_pluto_reclassify_v03` entry untouched) using `band: [22, 27]`, `declaration_sha256: dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef`, `cuts_sha256: af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8`, and `review: {"path": "jobs/reviews/J6326/REVIEW.md", "sha256": "<exact sha256 of merged REVIEW.md>"}`.
3. Re-run `scripts/test_terminal_loop.py` and reopen `J5302` strictly for step-3 `v05` master render + unmodified gates + separate independent non-producer media review (including real `audio_input` and `moving_video_input`) before any Short PASS or Ben watch.
