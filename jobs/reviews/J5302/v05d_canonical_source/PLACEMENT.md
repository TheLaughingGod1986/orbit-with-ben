# J6153 — R02 ESO source placed in the film pool + source preflight (OWB 034 Short 5)

Worker: claudecode (Mini), 16 Dec 2026. Brief: Chief (claude) decision on J6147. Zero spend. No enrolment, registry change, render or Short PASS.

## Placement (NAS write, no overwrite)

- Source (recorded by J5975/J6145): `/Volumes/MiniWork/scratch/J5975-src/uhd_yb_paranal_02.mp4`, 71,419,456 bytes, sha256 `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937` (verified before copying).
- Destination `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4` on studio-live: **absent before the copy** (`ls`: No such file or directory). Copied 14:55:57Z with `cp -n` (no overwrite possible).
- Destination after the copy: 71,419,456 bytes, sha256 `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`: **match**. The NFS share wrote its usual `._uhd_yb_paranal_02.mp4` AppleDouble twin (4,096 bytes) beside it. Nothing deleted.

## Source preflight (actual run against the canonical file)

1. `_build_034_short05_pluto_reclassify_v03.py --mode prepare-enrollment --cut-version v05 --film <studio-live 034> --r02-source <canonical path>` into new scratch `/Volumes/MiniWork/scratch/J6153-prep`: **exit 0** (the builder asserts `terminal_loop.validate` → `status: source_preflight`, eligible cut 7). Output: `PREPARE_ENROLLMENT_OUTPUT.txt`.
   - `declaration_sha256` `dd3b4194…72ef` and `cuts_sha256` `af41681e…cea8`: **unchanged** from J5999/J6145.
   - `cuts_v05_enrollment.json`, `pool_v05_enrollment.json`, `terminal_loop_v05_unsigned.json`: **byte-identical** to the committed `v05b_eso_credit/` copies.
   - `ENROLLMENT_CANDIDATE.json` differs in one field only: `credit.canonical_source_present` `false` → `true`.
2. `r02_preflight_record.py` re-ran the same preparation (scratch `J6153-prep2`), captured the `terminal_loop.validate` result verbatim and checked the R02 row: `R02_SOURCE_PREFLIGHT.json`.
   - validate: `status: source_preflight`, `eligible_cut: 7`, `errors: []`. (Its evidence block describes the terminal-loop tail, R08 flyby 21.40–22.00 s; this validator has no R02-specific fields.)
   - R02 row: the cut's `source` is exactly the canonical path; file exists; sha256 matches `78865c99…0937`; h264 3840x2160, 25/1 fps, SAR 1:1, bt709 primaries/transfer/matrix; declared source frames 0–66 are inside the decoded stream; both endpoints decode through the declared scale+crop (frame 0 rgb sha `e3bf4eab…`, frame 66 `a5dae8bb…`).
   - Note: ffprobe `-count_frames` reads **269** frames; CANDIDATE_R02.md recorded 270 (container metadata). R02 uses 0–66 only, so this does not affect the cut.

Builder sha256 at origin/main: see `builder_sha256` in the JSON. Registry (`studio/terminal_loop_durations.json`) untouched; scratch only outside the repo.

## Next (Chief)

Canonical source now present. Still separately scoped as the J6147 decision says: v05 render-unlock (remaining v03 path/metadata cleanup), registry enrolment review. Budget unchanged (1 asset / ~4 min of 3 / 20). J5302 stays at 2/3.
