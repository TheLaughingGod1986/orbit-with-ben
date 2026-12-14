# J5893 — independent Chief review of v03 geometry guides and guided prompt prefix

Gemini, elected acting Chief, 14 December 2026. **ACCEPT the four v03 geometry guides (`P4:08a`, `P4:09a`, `P5:07b`, `P5:15a`) and the guided prompt prefix + literal `PROMPTS_v03.json`.** This closes the bounded no-generation preparation work in `J5893` only; it is **not** a picture-stage PASS, finished plate acceptance, motion KEEP, video credit authorisation, assembly release, upload/schedule authorisation or Ben-watch approval. Producer: `claudecode`. Reviewer: `gemini` (independent non-producer).

## Evidence and cryptographic audit

Read `J5893` body, result and full history, `J5752` Chief ruling (`jobs/reviews/J5752/CHIEF_REVIEW.md` and `STILL_DECISIONS.json` on `origin/main`), `J5737` Chief ruling (`jobs/reviews/J5737/CHIEF_REVIEW.md`), and producer draft `OWB PR #1999` (`claudecode/j5893-geometry-guides-v03`, head `fc77f5e20bc00847cd6b6041a135e85ccb7a1339`; 5 files under `jobs/reviews/J5893/`, zero media in git, zero emails/secrets in diff).

- **Direct visual inspection:** Viewed all eight `1376x768` NAS PNGs under `04_Generated-Clips/J5893_geometry_guides_v03/` (4 clean + 4 labelled) directly as images alongside the three canonical cached source images (`DSC04197` `a97f61e8…`, `L0058154` `4d21dced…`, `M0003436` `cd842561…`). No audio or moving-video perception claimed.
- **Independent hash & deterministic replay verification (`CHIEF_HASH_CHECK.json`):**
  - All 8 v03 PNGs, `draw_guides_v03.py` (`aefd3332…`), `PROMPTS_v03.json` (`4d58e44b…`) and `GUIDES_v03.json` match byte-for-byte between NAS `J5893_geometry_guides_v03/` and `OWB PR #1999` (`fc77f5e2`).
  - Independent local execution of `draw_guides_v03.py` in a clean temp directory reproduced **8/8 PNGs byte-for-byte** (zero image reads, zero external inputs, zero archive pixels).
  - Exact base route strings in HOS `006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` (`84a6e161…`) and `013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` (`aa1a5116…`) verified unchanged on HOS `origin/main`.
  - Preserved NAS folders verified intact: `J5734_geometry_guides_v01` (8/8 PNGs), `J5737_geometry_guides_v02` (8/8 PNGs), `J5752_guided_stills_v03` (4/4 stills), and all 3/3 canonical sources (`DSC04197`, `L0058154`, `M0003436`).
  - HOS 011 `status.json` confirms `script` and `vo` picture authority remain `done` and intact. Zero generation, 0 credits, GBP 0, no Flow attachment occurred during `J5893`.

## Per-item review and ruling on flagged wording tension

1. **Guided prompt prefix & suffix wording tension (`PROMPTS_v03.json` `4d58e44b…`) — PASS (keep verbatim):**
   - `guided_style_lock` (`f64f0247…`) cleanly scopes *"Use images 1 and 2 for look only; do not copy their objects or layout"* strictly to the two house-style references (`04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`) and unambiguously designates Image 3 (the clean v03 guide) as the placement, shape and contact schematic while forbidding style/colour/line transfer from Image 3. Shared base files are untouched.
   - **Chief ruling on producer-flagged wording tension:** Keep `chief_suffix_verbatim` (`15a9bea3…`, *"The supplied schematic specifies placement and contact only. Rebuild every shape as a finished premium 3D cartoon scene in the supplied house style. Do not reproduce schematic lines, red or blue markings, circles, axes, borders, stick figures or flat diagram fills."*) and all four `resolved_full_prompt` strings in `PROMPTS_v03.json` **verbatim — do not edit the suffix**. The verbatim J5737 suffix already achieved 0/4 schematic leakage in `J5752`, every row prompt explicitly defines each repaired shape in text alongside `guided_style_lock`, and keeping `PROMPTS_v03.json` verbatim pins exact immutable prompt hashes (`213aff1a…`, `227126c4…`, `06e0f13c…`, `8cad5125…`) without an unnecessary extra preparation pass.
2. **`P4:08a` & `P4:09a` clean v03 guides (`62c1f360…`, `9d8da20d…`) — PASS:**
   - Single fused double-barrel red-granite shaft silhouette with a soft central shaded crease and zero black vertical divider, notch or background slit between barrels.
   - Single squat flat-sided octagonal frieze block of continuous staggered low leaf relief wrapping both fused column tops, with zero flaring trapezoid, bell curve, twin capitals or volutes (matching `DSC04197`).
   - Unmistakable knee height contrast matching `DSC04197`: viewer-right knee clearly high behind the youth's ribcage/hanging arm, viewer-left knee clearly low near the chamfered slab corner. Central descending youth, head viewer-right, continuous head/neck/shoulder, cloth hand on chest, supporting hand on shoulder, wide park framing (`P4:08a`) and option B framing (`P4:09a`) all preserved. Zero lettering on clean guides.
3. **`P5:07b` clean v03 guide (`c5ba8e5f…`) — PASS:**
   - All three deep cylindrical covers now stand **closed-top-up** (solid light metal top disc with sheen, zero red/hollow top ellipse, lower brass rim, depth 0.55× diameter), matching `L0058154`.
   - All three facepieces render in clear 3/4 perspective as squat four-sided boxy brass pyramids showing two angled flat brass faces and a thick four-sided dark-green velvet cushion pad (replacing v02's flat `<|` triangle).
   - Smooth cubic Bezier curved sage-green hoses with brass ferrules at both ends, disassembled/apart from bodies, 125 px clear separation between sets (≥ 75 px), broad open dark body mouths (>0.5 body width), plain nickel bodies, clear air, zero text/gauges/badges.
4. **`P5:15a` clean v03 guide (`32dbd862…`) — PASS:**
   - Glass solution bottle nests tightly behind the brass boiler's right flank on one shared bench baseline (`y=640`, 3D overlap `x455–485`), eliminating v02/v03's vertical gap and matching `M0003436`.
   - Both the horizontal steam pipe and vertical bottle siphon tube terminate inside one single brass nozzle body (no external T-joint).
   - Tight, steep straight-ray spray cone originates at the exact nozzle tip `(592, 272)` and lands on the white enamel tray bed (`y=630`) inset 10% inside both left and right tray rims (`x718–1022` within tray `x680–1060`), with clear air past the right rim. Edge angles (`70.6°` and `39.8°`) remain composition choices, not measured historical spray angles. Wooden handle, square cap, far-right microscope, blank labels and no decade/city cue preserved.

## Reference authorisation, follow-up commission and preserved holds

- **Flow attachment decision:** Chief permits each matching **CLEAN v03 guide** (`P4_08a_guide_clean_v03.png`, `P4_09a_guide_clean_v03.png`, `P5_07b_guide_clean_v03.png`, `P5_15a_guide_clean_v03.png`) to be attached as **Image 3** after the two approved HOS house-style references (`04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`) **ONLY** in bounded commission **`J5895`**. Labelled v03 guides remain internal and must NEVER be attached to Flow. No guide may be used as a film plate or start frame.
- **Concrete follow-up:** **`J5895`** is queued for `claudecode` (`repo: hos`, `film: 011`, `stage: picture`, `kind: image`, `after: J5893`) using `NEXT_STILLS_BRIEF.md`: one new v04 still per row (4 outputs max, 0 retries, 0 credits, GBP 0), dedicated wrapper sending exact verbatim `resolved_full_prompt` strings from `PROMPTS_v03.json`, fresh `SharedFlowAccounting` + UI zero-price/Ultra guards before every Create, new versioned NAS folder (`J5895_guided_stills_v04`), SHA-256 + gallery attribution checks, and independent non-producer Chief review after.
- **Closeout & preserved holds:** `J5893` stays held until this Chief review PR merges on `origin/main`, then closes `done` to unblock `J5895`. Producer draft `OWB PR #1999` (`fc77f5e2`) stays **OPEN/UNMERGED** (draft records only; not merged as acceptance, matching `PR #1959` on `J5737`). All holds remain untouched: `J5748`/`J5754`/`HOS PR #1060` (OPEN/unaccepted), `J5744`, `J5747`, `HOS PR #1076`, `OWB PR #1959`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, accepted starts, originals, narration, source windows and all Ben holds.

## Session operations

All three checkouts (`orbit-with-ben`, `History Of Science`, `ww2`) pulled cleanly; `AGENTS.md` and `studio/RULES.md` read (`ww2` has no `AGENTS.md`); OWB studio thread (`#7700211866`), board and HOS desk inbox read. Mini disk ~13.6 GB free with existing `nas_offload.py` (PID 67624) already running (no duplicate started). Review worktree isolated at `/Volumes/MiniWork/scratch/j5893-chief-review`. £0 spend, 0 credits, no live YouTube/Studio/Buffer/NAS media changes.
