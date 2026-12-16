# J6145: frame-exact R02 ESO credit in run_render (J6000 FIX)

Claude Code covering (worker `claudecode`, producer of PR #2015; Codex is elected Chief), 16 December 2026.
Starting head: PR #2015 `b2d8066997a0550e097c11805f6161c45b48c11b`. Review read: PR #2032 head
`bad76140adc8922fff490b8da2861ff9e76040da`, `jobs/reviews/J6000/REVIEW.md` sha256
`dc1a2c271d7a8f4203d8430b239333836cd8427dc4c4bd433612643530d9368a` (matches), plus the J5976 ruling.

No enrolment, merge, master render, NAS write, search, generation, spend, upload or live change. J5302 stays held.
An independent non-producer exact-head re-review is required next.

## What changed (builder only, one function area)

`_build_034_short05_pluto_reclassify_v03.py`:

- `run_render` no longer builds the overlay graph or mux command inline. It calls two new shared functions:
  - `overlay_filtergraph(pic, overlays)`: the production overlay graph.
  - `master_mux_cmd(pic, overlays, cal_wav, out_mp4)`: the exact master ffmpeg command (graph + audio + `shorts_encode_args()` + `-frames:v 710` + `-shortest`).
- The credit entry is now `credit_overlay(png)` = `(png, 74, 140, "frames")` (from `R02_CREDIT` start_frame / end_frame_excl - 1).
- A `"frames"` overlay gets `-loop 1 -framerate 30 -i credit_r02.png` (no `-t`, so no 25 fps finite-loop EOF),
  `[k:v]format=rgba` (no `setpts` offset) and `overlay=0:0:format=auto:shortest=1:enable='between(n,74,140)'`.
  This removes the millisecond rounding (`gte(t,2.467)`) and the EOF dropout. A non-integer or out-of-range frame pair raises.
- Hook, title and caption overlays keep their v03 seconds-based timing byte-for-byte (same strings emitted). v05 render mode stays disabled (`--mode render --cut-version v05` still exits "v05 is preparation only"). The hardcoded v03 render paths are untouched (render-unlock cleanup is out of scope).

## Regression: `jobs/reviews/J5302/test_credit_overlay.py` (5 tests)

Runs the builder's own `master_mux_cmd()` / `overlay_filtergraph()` (not a facsimile) with the overlay list `run_render`
builds: hook, title, a caption across R02, and `credit_overlay(make_credit(...))`. Synthetic inputs only: a 710-frame 30 fps
H.264 `picture.mp4` made by `-c copy` concat of two pieces cut at frame 74 (as `run_render` concatenates; track timescale
30000) and a silent 48 kHz stereo audio stand-in of 23.666667 s. Each frame's credit box is compared with the same command minus the credit.

- credit PNG sha256 = `e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a`
- credit entry is integer frames 74..140, mode `frames`
- graph: `-framerate 30`, no `-t`, no `setpts`, `between(n,74,140)`
- credited and bare masters both decode 710 frames, 30/1, duration 23.6667 s (within half a frame), identical container duration
- credit present (max box diff > 100, white fill > 200) on exactly frames 74..140 = **67/67**; frames 73 and 141 clean (diff ≤ 30); no frame outside 74..140 differs by > 30

```
$ ~/_desk/venvs/owb-cg/bin/python -m unittest jobs/reviews/J5302/test_credit_overlay.py -v
... 5 tests ... Ran 5 tests in 68.247s  OK
```

**Negative control** (`v05c_credit_frame_exact/negative_control.py`): the same frame check with the b2d80669 credit entry
(`74/30 .. 141/30`, mode `none`) fails with `credited frames [75, 76, 77]..[137, 138, 139] n=65`, reproducing J6000's 65/67
(frames 74 and 140 missing). So the test catches the defect it guards. Output: `NEGATIVE_CONTROL_OUTPUT.txt`.

## Unchanged invariants

- All suites: `test_scratch_guard.py` + `scripts/test_terminal_loop.py` + `test_credit_overlay.py` = **Ran 84 tests, OK** (79 existing + 5 new). The terminal-loop suite prints its usual expected picture-QA FAIL lines from fixtures.
- Fresh `--mode prepare-enrollment --cut-version v05` into new exclusive scratch `/Volumes/MiniWork/scratch/J6145-prep` (film store read-only; R02 read copy sha256 `78865c99…0937` verified):
  - `declaration_sha256` `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef` (unchanged)
  - `cuts_sha256` `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8` (unchanged)
  - `credit_r02.png` sha256 `e50c6b9e…434a` (unchanged)
  - `ENROLLMENT_CANDIDATE.json`, `cuts_v05_enrollment.json`, `pool_v05_enrollment.json`, `terminal_loop_v05_unsigned.json` are **byte-identical** to the committed `v05b_eso_credit/` copies (so eight rows / 710 frames, R02 74–140, R03 onsets 242/271, title 9.50 s, loop, floors and thresholds are unchanged).
- Audio/caption/loop code paths are unchanged; no floor threshold touched; budget stays 1 asset / ~4 active minutes of 3 / 20; no search.
- Old media and evidence retained (`v05b_eso_credit/` untouched; earlier scratch untouched).

Builder sha256 at this head: `30ad5be23793810aef9a28ffe4d967f4f094301a8460cb6dfbbae9b402a71f96`. ffmpeg 9.0.1 on the Mini.

## Next (Chief)

Independent non-producer exact-head re-review of this PR head. Then, separately scoped: checksum-verified canonical
source placement on the NAS, render-unlock/path cleanup, registry enrolment review and local Chief merge. J5302 held at 2/3.
