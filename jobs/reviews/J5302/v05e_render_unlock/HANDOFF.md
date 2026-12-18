# J6325: Short 5 v05 render-unlock path (fail-closed until enrolled)

Claude Code (worker) for J5302. Code and tests only: no render, no NAS write, no registry edit, £0 spend.

## Builder change
`_build_034_short05_pluto_reclassify_v03.py`: sha256 `30ad5be2…1f96` → **`b1f6aa21585cb16ee39e2e1450551b277db8343744f21a871e559b959dad0943`**

- `main`: `--mode render --cut-version v05` is now allowed. It binds the canonical source `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` and checks its sha256 `78865c99…0937` (through `configure_v05_preparation`) before anything else runs. You don't need `--r02-source` in render mode. If you pass it, it has to resolve to the canonical file or the builder exits with code 2. The prepare-enrollment, v03 and v04 paths behave as before.
- `run_render`:
  - Enrolment gate is now `eligible_cut != len(SHOT_PLAN) - 1`, so 8 for v03 and 7 for v05. It still runs before any scratch or export dir is created.
  - Export dir is `06_Final-Exports/<cut_ver>` (`cut_ver` = STEM suffix). An existing dir is refused.
  - Contract files are `cuts_/pool_/terminal_loop_<cut_ver>.json`, and `loop_contract.declaration_file` is `terminal_loop_<cut_ver>.json`.
  - For v05 only, the meta records the correct `window_4_8s_audit` (R02 ESO/B. Tafreshi Paranal AT 2.467-4.70 s + R03 Kuiper 4.70-9.30 s), `r02_credit` (= `R02_CREDIT`, frames 74-140) and a redacted `r02_source` path + sha.
  - v03 meta is unchanged.
  - The canonical R02 path and its resolved target are added to the protected list for the scratch guard.
  - `credit_overlay` and `master_mux_cmd` are unchanged.
- `GRAPHIC_NAME` for v05 stays `code_graphic_034_short5_r03_kuiper_30_50_au_v04_9x16.mp4`.

## Tests (`~/_desk/venvs/owb-cg/bin/python -m unittest …`, 0 skips)
| Suite | Result |
|---|---|
| `jobs/reviews/J5302/test_scratch_guard.py` | 15 OK |
| `scripts/test_terminal_loop.py` (run from `scripts/`) | 64 OK |
| `jobs/reviews/J5302/test_credit_overlay.py` | 5 OK |
| `jobs/reviews/J5302/test_v05_render_unlock.py` (new, sha256 `daef01af…c75a`) | 13 OK |

The new suite uses a fake film in a temp dir, stubbed media helpers and a temp test-only registry. The stubbed `loop.validate` keeps the real `loop.duration_band` registry gate. It covers:
- fail-closed against the real registry, both direct and via the CLI (no scratch guard call, no `v05/`, no scratch)
- the unlocked v05 contract (eligible 7, `v05/` written, `v03/` untouched, versioned files, meta, credit, protected canonical R02)
- scratch refusals on v05: existing `v05/`, film root, symlink alias to the film, symlink alias into the R02 source dir
- hash mismatch, both direct and via the CLI
- a non-canonical `--r02-source` in render mode
- the v03 path and meta unchanged
- the v05 frame-exact credit `between(n,74,140)`

## Reproduced digests
Fresh run: `--mode prepare-enrollment --cut-version v05 --film /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_… --r02-source <film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4 --out /Volumes/MiniWork/scratch/J6325-prep`. Exit 0.
- `declaration_sha256` `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef` (unchanged)
- `cuts_sha256` `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8` (unchanged)
- `credit_r02.png` `e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a` (unchanged)
- `cuts_v05_enrollment.json`, `pool_v05_enrollment.json` and `terminal_loop_v05_unsigned.json` are byte-identical to `jobs/reviews/J5302/v05b_eso_credit/` (`cmp`)
- `git diff origin/main -- studio/terminal_loop_durations.json` is empty. No media files are tracked.

## Next (Chief)
1. Independent review of this PR.
2. Enrol `034_short05_pluto_reclassify_v05` in `studio/terminal_loop_durations.json` with the digests above.
3. Release the J5302 render. Until step 2 is done, `--mode render --cut-version v05` refuses.
