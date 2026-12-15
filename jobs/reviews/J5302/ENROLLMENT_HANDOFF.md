# J5302 — exact-cut duration enrollment candidate for independent Chief review

Worker `gemini`, 13 December 2026. Continues open PR #1946 (`macbook/J5302`) from
checkpoint `949a35dad8`. **No production master rendered, no NAS write, no registry
modification, no Short PASS or UAT release.** All v01/v02 assets, manifests,
failed-gate evidence, rejected Short 4 and J4931 remain unchanged.

## What this PR adds for independent Chief enrollment review

1. **Portable standalone v03 builder:**
   `02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py`
   - Resolves existing assets strictly under `--film` (zero hardcoded local or NAS
     paths, zero spend, zero generation).
   - Integrates the exact `FRAMING_V2` recipe (`scale=3456:1944:flags=lanczos`,
     `crop=1080:1920:1180:12`, `setsar=1/1`, `fps=30/1`) identically for `R01`
     (`22.0 s`, 74 f) and `R08` (`21.4 s`, 18 f, `role: "prescribed_terminal_loop"`),
     with no hidden PIL grading or resampling.
   - Integrates the single contiguous 91-frame Lanczos strip for `R02` (frames 0–66,
     pan `x=1180->1080`, source `40.0->42.233 s`) and `R02b` (frames 67–90, held
     `x=1080`, source `42.233->43.033 s`), avoiding any restarted clock or frame replay.
   - Integrates the fully animated composited `R03` Kuiper Belt graphic (frames
     165–278, `5.50–9.30 s`, 114 f) using real NASA discs (`PIA01492.jpg` Neptune at
     30 AU, `PIA20291.jpg` Pluto at 39.5 AU) over the lifted navy starfield, driven
     frame-by-frame by `teaching_component.state`/`draw`. Exits at `9.30 s` before
     the unchanged `9.50–13.50 s` long-title banner.
   - Preserves inherited captions and byte-identical v01/v02 audio stems
     (`stem_vo.wav`, `stem_bed.wav`, `stem_sfx.wav`).
   - Corrects carried-over metadata (`e1_noun` Pluto 1.88–2.36 s, causal payoff
     `reclassified` 17.12 s / 72.3%, `dwarf` 18.74 s / 79.2%, `because` 20.04 s /
     84.7%, native `R08` return, `R03` Kuiper Belt teaching shot, honest inherited
     alignment provenance).
   - `--mode render` fails closed unless `studio/terminal_loop_durations.json`
     contains a matching Chief-reviewed enrollment entry passing `source_preflight`.

2. **Schema-compliant inherited word map (`jobs/reviews/J5302/v03_words.json`):**
   - Copies all 51 inherited words, timestamps, splice envelopes and verbatim text
     verbatim from `v01/v02` (`5300ad6c02995144663bc12d14b5ad1bf1c81043a65470b684779b5bba1b8941`),
     adding `"vo_sha256": "259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb"`
     required by `scripts/terminal_loop.py` (v02 used `stem_vo_sha256`), and
     explicitly recording inherited alignment provenance (no fresh transcription).
   - SHA-256: `0adbb0b138eb34890ed8f3007a7d8b78c49929684885cb975537444cecfab580`.

3. **Enrollment candidate report (`jobs/reviews/J5302/ENROLLMENT_CANDIDATE.json`):**
   - Authorization key: `034_short05_pluto_reclassify_v03`
   - Authorized band: `[22, 27]` (`duration = 710 / 30 = 23.666666666666668 s`)
   - Canonical `declaration_sha256`:
     `814507353968289c76be2f4d3736a5fad729ff6ce5a77b3cd925cb1df18cad50`
   - Canonical `cuts_sha256`:
     `b0973f81b7ca4c4871184bca6b0af2695efbd679456b55b08797e61c06b3a41d`
   - Evidence SHA-256s verified against live inputs:
     - Flyby source: `993979846dcbf0246a34de47af1bc5e7ed96fd10322e235681af8c8df82269ca`
     - Locked VO: `259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb`
     - Locked bed: `1912d276410f12bd1371316f6a8cfd1e89b68e2c78434bcf8414623a15481146`
     - Locked SFX: `89f34bc039e5a98d1f30138187de4fc1fda1c662c758e772ff890c7abe6add37`
     - Inherited v02 words: `5300ad6c02995144663bc12d14b5ad1bf1c81043a65470b684779b5bba1b8941`
     - v03 words (`jobs/reviews/J5302/v03_words.json`): `0adbb0b138eb34890ed8f3007a7d8b78c49929684885cb975537444cecfab580`
     - Prescription (`jobs/reviews/J5302/CHIEF_REVIEW.md`): `d57c21d20aa8847cb627fc97fcbf57c53118c60df580da973d3635cf45b70fc5`

## Bounded sample verification (local scratch only; still-image observations only)

Ran `--mode prepare-enrollment` into a new local scratch directory:
- `terminal_loop.validate(cuts, decl, video=None)` passed `source_preflight`
  (`eligible_cut = 8`) under an in-memory test registry; the tracked registry
  `studio/terminal_loop_durations.json` remains empty `{}`.
- `picture_qa.reuse_checks` on the complete 9-row cuts list (`R01, R02, R02b,
  R03, R04, R05, R06, R07, R08`) returned `0` reuse failures.
- Bounded `R01` (with `WHY RECLASSIFY / PLUTO?` hook overlay + `noise=alls=3:allf=t`)
  and `R08` (with `noise=alls=3:allf=t`) stayed well under the unchanged `MAE <= 8`
  threshold:
  - `R01` hook+noise: `0.0 s -> 4.9431`, `2.426667 s -> 1.8670`
  - `R08` noise: `0.0 s -> 0.1844`, `0.56 s -> 0.2920`
- Standalone scratch `R03` composited graphic passed `polish_gate.py` (`0` fails,
  `0` warnings: `std=22.06`, `mean=65.39`, `p95=80.0`, `edge=0.0359`, `seams=[]`,
  `jitter max_off_trend_px=0.002`, `reversals=0`). Bounded `R01`/`R08` frame metrics
  passed with `0` fails and `0` warnings (`R01`: `std=26.75`, `mean=149.98`;
  `R08`: `std=18.05`, `mean=138.37`).
- Full-size composited `R03` PNGs inspected at frames `165, 241, 242, 270, 271, 278`:
  - `165` & `241`: Sun, ecliptic axis, Neptune real disc, animated cyan progress
    beam, `KUIPER BELT` (92 px -> 67 px actual glyph height, 11.03% of centre band,
    painted bounds `[230.5, 1044, 849.5, 1123]`), **no number shown early**.
  - `242` (`8.067 s`, within 1 frame of aligned `30` at `8.08 s`): yellow `30 AU`
    appears cleanly above `KUIPER BELT` (`[416.5, 941, 663.5, 1014]`).
  - `270` (`9.000 s`): Kuiper Belt band and real Pluto disc sweep to `49.31 AU`;
    label remains `30 AU` (**no early `50`**).
  - `271` (`9.033 s`, within 1 frame of aligned `50` at `9.02 s`) & `278` (`9.267 s`):
    yellow `30–50 AU` (`[346.5, 941, 733.5, 1014]`) cleanly centered over `KUIPER BELT`,
    clear of both diagram above and captions below.
- These are still-image and numeric checks only; no audio or moving-video
  perception is claimed.

## How independent Chief can verify and enroll

1. Run from the repo root against the shared working-film store:
   `python3 02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py --mode prepare-enrollment --film <working_film_dir> --out <new_scratch_dir>`
2. Confirm exact reproduction of `declaration_sha256` and `cuts_sha256` and inspect
   the composited `r03_composited_f*.png` stills and `ENROLLMENT_CANDIDATE.json`.
3. If approved, author an independent Chief enrollment review under
   `jobs/reviews/J5302/`, add `034_short05_pluto_reclassify_v03` to
   `studio/terminal_loop_durations.json` referencing that review's path and SHA-256,
   merge, and reopen J5302 for step 3 (v03 production render, all seven unmodified
   gates, E1/caption/splice/phone/fresh-parent-title/full-decode/NAS-hash checks,
   and independent non-producer media review; Ben's final watch covers sound/motion).
