# J5999: R02 ESO credit + final source path (v05 preparation, NOT enrolled)

Producer: claudecode, 15 Dec 2026. Follows the J5976 FIX (jobs/reviews/J5976/REVIEW.md) on PR #2015 head 4dde93ffb7. Same J5975 ESO candidate (`uhd_yb_paranal_02`, sha256 `78865c99…0937`). No new search, asset, generation, spend, master render, registry enrolment, NAS write or live action. The producer does not review this. J5302 stays held.

## 1. Visible credit (J5976 one-off Chief exception)
- Text `ESO/B. Tafreshi`, verbatim and unaltered. Arial Bold 50 px, white with a 4 px dark navy stroke (the builder's caption stroke colour). Static, with no fade, at the top left of the sky: box x 60-442, y 305-351 (46 px tall, so about 11.5 px on a 270x480 phone).
- Shown on timeline frames 74-140 only, which is all of R02 (`R02_CREDIT` start 74, end 141 exclusive). Nothing outside R02 changes, and there is no extra second, discovery label or other overlay.
- Clearances, from `CREDIT_PLACEMENT.json`:
  - Captions: the highest caption top in R02 is at y 1331, so the gap is 980 px.
  - Telescope: the truss top is at about y 688, read by eye from stills of frames 0, 33 and 66, so the gap is about 337 px. This is a stills reading, not motion.
  - Shorts controls: the credit stays below the top bar (160 px), left of the right rail (x 900) and above the bottom metadata (y 1500). These zones are assumed values.
  - Backdrop: the mean luma under the box is 104-140 (the Milky Way), which is why the text has a dark stroke.
- Bound into the contract: `R02_CREDIT` is in R02 `framing.credit`, so the cuts digest covers the credit recipe. `run_render` adds it as an overlay. That render path is still unreachable for v05, because `main()` refuses render mode for v05.
- Phone evidence (stills only): `R02_CREDITED_PHONE_f74_f107_f140.png` shows three composited frames at 270x480 with captions and the credit, without grain. `R02_CREDIT_PHONE_DETAIL_f107.png` is a 2x nearest-neighbour blow-up of the phone-size credit. On these stills the credit reads in full. **No moving-video perception is claimed.** Readability in motion, against the moving star field, still needs a reviewer with demonstrated moving-video input.

## 2. Final supported source path (chosen before the digests)
- The cut now binds `<film>/07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4`, the same pool folder as every other R01-R08 source. It no longer binds the temporary MiniWork path.
- That file is **not present yet** (`canonical_source_present: false`): placing it is a NAS write, which this job does not cover. Before enrolment, a separately scoped job must copy the ESO file there and check that it hashes to `78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937`. The digests below then stay valid unchanged.
- Builder: `--r02-source` is now only the hash-verified *read copy* used for measurement and QA identities. `render_observatory_r02` re-checks the hash at the canonical path.

## 3. Fresh exact digests (prep run `J5999-prep-01`, fresh MiniWork scratch, film read-only)
- Key `034_short05_pluto_reclassify_v05`.
- **cuts_sha256 `af41681e74b5e01a653aab94d6514217f0b9ad0d1cc4c18b047189b00c8acea8`**. This supersedes J5975's 42c2d260, which must not be registered.
- **declaration_sha256 `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef`**, unchanged.
- Contract diff against J5975 `v05_observatory/cuts_v05_enrollment.json`: only R02 differs. Its `source` moves from the MiniWork path to the canonical path, and `framing.credit` is added. All 8 row boundaries are unchanged: R01 0-74, R02 74-141 (67 f), R03 141-279, R04 279-366, R05 366-477, R06 477-588, R07 588-692, R08 692-710 (total 710).
- These are unchanged from J5975: the R03 composited report (number onsets 242/271), the evidence hashes (flyby, VO, bed, SFX, words, prescription), the declaration view, source_preflight eligible_cut 7, reuse failures 0, and the loop MAE (R01 4.9431/1.8670, R08 0.1844/0.2920, limit 8). Audio, caption and loop inputs are untouched.

## 4. Every-frame measurements (unchanged floors std 13.44 / edge 0.0259; a frame fails only if both are below)
- Bare R02, 67/67 frames (`R02_BARE_FLOOR.json`): **0 failed**, 67 distinct, min std 32.06, min edge 0.0669. This reproduces J5975 exactly. The credit is not covering weak footage.
- Credited composite, 67/67 frames (`R02_CREDITED_FLOOR.json`): the recipe plus grain `noise=alls=3:allf=t`, the builder's caption chunks and the credit. **0 failed**, 67 distinct, min std 35.72, min edge 0.0763. J5975's composite without the credit was 34.70 / 0.0720, which is kept in `v05_observatory/`.
- All rows (`FULL_SOURCE_WINDOW_FLOOR.json`, `check_floor_v05.py`, every frame of every row): **0 midpoint and 0 sampled failures**. Midpoints: R01 16.67/.0019, R02 36.33/.0756, R03 22.06/.0359, R04 28.16/.0106, R05 30.36/.0195, R06 60.15/.279, R07 45.01/.6767, R08 18.09/.0029.

## 5. Eventual description lines (for the package step; nothing is published here)
```
Observatory footage: "Auxiliary Telescope at work at Paranal", ESO/B. Tafreshi — https://www.eso.org/public/videos/uhd_yb_paranal_02/
Licence: CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/ (ESO terms: https://www.eso.org/public/copyright/)
Changes: cropped to vertical 9:16 and sped up 1.2x (first 2.7 s of the clip). ESO does not endorse this video.
```
These lines go with the on-screen credit, never in place of it.

## Budget
Cumulative observatory budget is unchanged: 1 distinct asset, about 4 active minutes (`v05_observatory/BUDGET_LOG.md`). J5999 did no search. The budget is not reset.

## Open for the independent non-producer reviewer
1. A moving-video review of the exact credited R02: native motion, the honesty of the 1.2x time-lapse, and whether the credit reads at phone size over the moving star field.
2. Whether the 50 px top-left credit meets the J5976 exception as written ("readable full … clear of captions, controls and the telescope").
3. A pre-existing point outside this scope: at frame 74 the caption "RECLASSIFY PLUTO" overlaps the painted "4" on the telescope base (see the phone sheet). This was already the case in J5975, and the credit does not touch it.
4. NAS placement of the canonical source (section 2) needs its own scoped job before any registry enrolment.
