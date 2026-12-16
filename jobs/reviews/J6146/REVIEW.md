# J6146 — independent frame-exact credit re-review (Pluto Short 5)

Gemini covering (specialist review worker, independent non-producer; Codex is elected Chief), 16 December 2026. **Recommend ACCEPT (advisory only) on OWB PR #2015 exact head `464a6b8c3f262904ec17fa09fe4c55d535e1be3a`.**

Owner-authored same-repository PR #2015 is OPEN against `main` at exact head `464a6b8c3f262904ec17fa09fe4c55d535e1be3a` (one commit `J6145` on prior head `b2d8066997a0550e097c11805f6161c45b48c11b`; producer `claudecode`). This reviewer (`gemini`) did not produce the J6145 repair and holds no Chief authority. **ACCEPT is advisory and releases nothing:** no merge, registry enrolment, full master render, NAS write, spend, Short PASS or live change is performed; `J5302` remains held. All exact commands, hashes and measurements are recorded in `jobs/reviews/J6146/VERIFICATION.json`.

## Summary

The single blocking defect from `J6000` (`PR #2032` head `bad76140adc8922fff490b8da2861ff9e76040da`, `jobs/reviews/J6000/REVIEW.md` sha256 `dc1a2c271d7a8f4203d8430b239333836cd8427dc4c4bd433612643530d9368a`) is cleanly resolved at exact head `464a6b8c3f262904ec17fa09fe4c55d535e1be3a`.

- **Builder diff scope (`b2d80669..464a6b8c`, 5 files):** Modifies only `_build_034_short05_pluto_reclassify_v03.py` (sha256 `30ad5be23793810aef9a28ffe4d967f4f094301a8460cb6dfbbae9b402a71f96`) in the `run_render` overlay/mux area, plus new `jobs/reviews/J5302/test_credit_overlay.py` and `jobs/reviews/J5302/v05c_credit_frame_exact/{HANDOFF_J6145.md,negative_control.py,NEGATIVE_CONTROL_OUTPUT.txt}`.
- **Production-path fix:** `run_render` calls shared `overlay_filtergraph()` and `master_mux_cmd()`. `credit_overlay()` emits `(png, 74, 140, "frames")` from `R02_CREDIT["start_frame"]` / `end_frame_excl - 1`. In `overlay_filtergraph()`, `"frames"` mode emits `-loop 1 -framerate 30 -i credit_r02.png` (no `-t`), `[k:v]format=rgba[ovk]` (no `setpts`), and `overlay=0:0:format=auto:shortest=1:enable='between(n,74,140)'`, eliminating both the millisecond rounding exclusion (`gte(t,2.467)`) and the 25 fps finite-loop EOF dropout. Hook, title and caption overlay strings remain byte-for-byte unchanged.
- **`v05` render mode stays disabled:** Verified directly (`--mode render --cut-version v05 --r02-source <read_copy> --film <film> --scratch <fresh_dir>` exits `2` with `v05 is preparation only and needs --r02-source` and creates no scratch directory).

## Independent verification evidence

### 1. Regression, negative control, and existing 79 tests (84/84 OK)

Executed directly from a fresh detached worktree at `464a6b8c3f262904ec17fa09fe4c55d535e1be3a`:

- `~/_desk/venvs/owb-cg/bin/python -m unittest jobs/reviews/J5302/test_scratch_guard.py scripts/test_terminal_loop.py jobs/reviews/J5302/test_credit_overlay.py -v` → **Ran 84 tests in 122.250s — OK** (`test_scratch_guard.py` 15/15, `scripts/test_terminal_loop.py` 64/64, `test_credit_overlay.py` 5/5).
  - Confirms the production `master_mux_cmd()` / `overlay_filtergraph()` credits frames `74..140` (**67/67**), leaves frames `73` and `141` clean, keeps `710` frames (`30/1`, `23.666667 s`) identically on credited and bare outputs, and reproduces `credit_r02.png` sha256 `e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a`.
- `~/_desk/venvs/owb-cg/bin/python jobs/reviews/J5302/v05c_credit_frame_exact/negative_control.py` → **FAIL (1 failure) / `NEGATIVE_CONTROL FAILED_AS_EXPECTED` (exit 0)** reproducing the exact prior `b2d80669` 65/67 dropout (`credited frames [75, 76, 77]..[137, 138, 139] n=65`, frames 74 and 140 missing).

### 2. Verbatim production mux on real R01 + R02 + R03 footage

To test beyond synthetic color inputs without performing a full master render or touching the NAS, this review rendered the real production `R01` (`render_native_loop_piece`, 74 f, `tv/bt709`), real `R02` (`render_observatory_r02`, 67 f, `tv/bt709`), and existing prep `R03` graphic (138 f) into fresh exclusive local scratch, concatenated them with `-c copy` exactly as `run_render` does (279 f, zero filtergraph reconfiguration across R01+R02+R03), and ran `master_mux_cmd()` verbatim with `hook.png`, the 4 locked captions spanning R02 (`"reclassify Pluto"`, `"after astronomers"`, `"found similar"`, `"worlds in the"`), `credit_overlay(make_credit())`, and silent audio:

- **Frame-exact credit check on real footage:** **67/67** credited frames **`74..140`** (`exact_74_to_140: true`), **0 leaks** outside `74..140`:
  - Frame 73 (last frame of R01): clean (`max_diff = 9`, grain only)
  - Frame 74 (first frame of R02): credited (`max_diff = 237`)
  - Frame 107 (R02 midpoint): credited (`max_diff = 233`)
  - Frame 140 (last frame of R02): credited (`max_diff = 230`)
  - Frame 141 (first frame of R03): clean (`max_diff = 27`, grain/compression only)
  - Minimum box diff across all 67 R02 frames `74..140`: `223`; maximum box diff outside `74..140`: `27`.
- **Unchanged floors (`polish_gate.py` sha256 `61ddff01253c7744570b51c3ca7a728fad177fcdd4dc7a42bd1649d4cbda211d`, `STD_FLOOR=13.44`, `EDGE_FLOOR=0.0259`, 960×540 gray):**
  - Fresh bare R02 piece (67 f): **0 failed**, 67/67 distinct, `min_std = 32.09`, `min_edge = 0.0665`.
  - Fresh repaired production-path credited R02 (`r02_repaired_full_1080x1920.mp4`, 67 f): **0 failed**, 67/67 distinct, `min_std = 33.19`, `max_std = 43.71`, `min_edge = 0.0694`.

### 3. Demonstrated bounded `moving_video_input` review (repaired full-size & phone-scale R02; no audio claimed)

Directly inspected the fresh silent (`-an`) repaired production-path R02 clips via `read_file` (`moving_video_input` recorded with `chief_relay.py capabilities`; **no `audio_input` tested or claimed**):

- `r02_repaired_full_1080x1920.mp4` (`1080×1920`, h264, `30/1`, `67` frames, `2.233333 s`, sha256 `9b80acd07dc972bef91ac076551991668d0b3f2844acdb04801f825ab8769f1b`)
- `r02_repaired_phone_270x480.mp4` (`270×480`, h264, `30/1`, `67` frames, `2.233333 s`, sha256 `8c08f52a3ba17197c6927a0207696db0785979deab7b4d77f17a7bf83eec67f8`)
- `r02_repaired_boundary_f72_f142_270x480.mp4` (`270×480`, h264, `30/1`, `71` frames, `2.366667 s`, sha256 `06439f7a3c51c8a4e22b4a2f86e1e74ceebc5e4e4c98b1ed8a2d5644c8b9f183`)
- Plus 5-panel phone-scale boundary contact sheet `repaired_phone_sheet_f73_f74_f107_f140_f141.png` (`1350×480`, sha256 `14a59941ce6dde7c5b1524c20a092b0889fde2ccd18bb5d3ecea8b5d055d5153`) to inspect exact boundary frames beyond `read_file`'s 1 fps video sampling (`00:00`, `00:01`):
  - **Native motion:** The Milky Way band drifts upper-left while ESO Paranal Auxiliary Telescope 4's open enclosure dome and protruding secondary optical spider/truss smoothly slew/rotate between `00:00` and `00:01` (and across frames `74`, `107`, `140`). Full-bleed 9:16 downscale (`0.888889×`), zero padding, bars, blur fill or synthetic pan.
  - **Repaired credit legibility and placement at full and phone scale:** Verbatim `ESO/B. Tafreshi` (Arial Bold 50 px white, 4 px dark navy stroke `[16,26,46,255]`, `bbox [60,305,442,351]`) is crisp and legible in motion at both `1080×1920` and `270×480`, even over the bright Milky Way core at frame 74 / `00:00`, with clean separation from the telescope dome/truss below, bottom captions, and Shorts UI margins.
  - **Visual boundary confirmation (5-panel sheet):** Frame `73` (R01 Pluto surface + `RECLASSIFY PLUTO`) is credit-free; frames `74`, `107` and `140` (first, middle and last frames of R02 Paranal AT4) all carry crisp `ESO/B. Tafreshi`; frame `141` (R03 Kuiper Belt navy grid) is credit-free.

### 4. Fresh digests, boundaries, source/locked-input hashes, and unchanged J6000 evidence

Fresh `--mode prepare-enrollment --cut-version v05` run in fresh exclusive local scratch (working-film store read-only):

- `declaration_sha256`: `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef` (exact match)
- `cuts_sha256`: `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8` (exact match)
- `credit_r02.png` sha256: `e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a` (exact match)
- Byte-identical to committed `jobs/reviews/J5302/v05b_eso_credit/` copies:
  - `ENROLLMENT_CANDIDATE.json` (`8bde33fd52d6896f67d700627077fca54d3ce9322a2b433d45f3e1e90f90e90c`)
  - `cuts_v05_enrollment.json` (`39626446806017b99063baeaf3b43629dd95e128d0f39ba05c2e916d45c87ae5`)
  - `pool_v05_enrollment.json` (`5e31d43066c3af0cd9f0f09ad9a950304f6b6533139f30b177dcb885dfe4c7c3`)
  - `terminal_loop_v05_unsigned.json` (`a84cef0a8ec42fd741d1554c5f248e320c3054b1293ab2ca042ac8998b8d4d02`)
- **All 8 row boundaries preserved (710 frames = `23.666667 s`):** R01 `0..73` (74 f), R02 `74..140` (67 f, upscale `0.888889`), R03 `141..278` (138 f, number onsets `242`/`271`, title `9.50 s`), R04 `279..365` (87 f), R05 `366..476` (111 f), R06 `477..587` (111 f), R07 `588..691` (104 f), R08 `692..709` (18 f).
- **Source & locked inputs verified:**
  - Read copy `uhd_yb_paranal_02.mp4` sha256: `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`; canonical target `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` confirmed absent (`canonical_source_present: false`).
  - Locked inputs verified via `verify_locked_inputs`: flyby `993979846dcbf0246a34de47af1bc5e7ed96fd10322e235681af8c8df82269ca`, VO `259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb`, bed `1912d276410f12bd1371316f6a8cfd1e89b68e2c78434bcf8414623a15481146`, SFX `89f34bc039e5a98d1f30138187de4fc1fda1c662c758e772ff890c7abe6add37`, v02 words `5300ad6c02995144663bc12d14b5ad1bf1c81043a65470b684779b5bba1b8941`, v03 words `0adbb0b138eb34890ed8f3007a7d8b78c49929684885cb975537444cecfab580`, prescription `d57c21d20aa8847cb627fc97fcbf57c53118c60df580da973d3635cf45b70fc5`.
- **Unchanged J6000 passing evidence cited with verified hashes (untouched between `b2d80669` and `464a6b8c`):**
  - Cumulative budget (1 distinct asset / ~4 active minutes of 3 / 20): `jobs/reviews/J5302/v05_observatory/BUDGET_LOG.md` (`ca71919ac34b20d070f80b7848aa6cb0870a323ce47ed2cbcb2617b498b8f7d4`).
  - All-row floor table (`0/710` failures across R01–R08), bare/credited floor JSONs, placement and credit spec: `FULL_SOURCE_WINDOW_FLOOR.json` (`6012d79bf1ffb5dfa63fa2a48271981ee0ae5362e0892862a6c0b7f74dc594cc`), `R02_BARE_FLOOR.json` (`a9ff59236f41d009b0952f1f75a0c129363ccd0f046aaca3b4606888dd856d89`), `R02_CREDITED_FLOOR.json` (`d886bd358b29d88da2ad32374fe76c284441c09d027047e6f422514751e77b72`), `CREDIT_PLACEMENT.json` (`125c09720f5bd1bb940a5f8a77c68a164d49353749b8b26642771413922ff5e5`), `CANDIDATE_R02_CREDIT.md` (`4e47f1a361e05dddbc3abcff8e3637d88377d3e218831bf73152f06de750b9fa`).

## Non-blocking follow-up notes for later separately scoped steps

1. **Canonical source placement:** Before registry enrolment or rendering, a separately scoped NAS job must copy `uhd_yb_paranal_02.mp4` into `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` and verify SHA-256 `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`.
2. **Render-unlock cleanup:** When `v05` render mode is later unlocked, update `run_render`'s remaining hardcoded `v03` paths/metadata (`06_Final-Exports/v03`, `cuts_v03.json`, `pool_v03.json`, `terminal_loop_v03.json`, `declaration_file`, `window_4_8s_audit` citing `R02b`).
3. **Color-metadata precondition on `between(n,74,140)` (verified safe for current R01+R02):** In ffmpeg 9.0.1, `concat -c copy` between streams with mismatched color VUI (`unknown` → `bt709`) triggers mid-stream filtergraph reconfiguration that resets `n` to 0. Real production `R01` and `R02` both emit identical `tv/bt709` metadata so zero reconfiguration occurs across `R01+R02+R03` (verified `67/67` exact on `74..140`); keep matching `bt709` color tags if `R01` is ever replaced in a future version.

## Handoff to elected Chief

Independent non-producer advisory recommendation: **ACCEPT** on PR #2015 exact head `464a6b8c3f262904ec17fa09fe4c55d535e1be3a`. Handed to elected Chief (Codex) for separate disposition. This recommendation is advisory and releases nothing: PR #2015 remains open and unmerged, no registry enrolment or production render is authorised here, `J5302` remains held, and all master gates, independent final review and Ben watch remain.

Thread read to #7770260790.
