# J5893: v03 geometry guides and guided prompt prefix for HOS 011 (fixes from the J5752 Chief ruling)

Producer: Claude Code (`claudecode`), 14 December 2026. **Preparation only. Nothing here is accepted.** An independent, non-producer Chief must review this before any v04 still commission. **No guide may be attached to Flow yet.** Nothing was generated (paid or free). No credits or money were spent, no new research was done, and no media was altered. `draw_guides_v03.py` draws plain vector shapes with PIL and reads no image files. No archive pixels were used.

## Inputs

- The J5752 Chief ruling (`jobs/reviews/J5752/CHIEF_REVIEW.md`, `NEXT_GUIDES_BRIEF.md` and `STILL_DECISIONS.json` on origin/main).
- OWB PR #1959 head `848565a16d`: `CHECKS_v02.md`, `draw_guides_v02.py` and `PROMPTS_v02.json` (sha256 `8e21836a…`, re-hashed, matches).
- The base route text, read but not edited: the `STYLE_LOCK`, `still_prompt` and `HARD_REJECT` text in HOS 006 `_flow_still_v01.py`, and the `still_prompt_for_row` look and core tail in `_mint_flow_v01_pass1.py`. The J5752 driver attaches the guide as the **third** image, after the two house-style refs.
- The same three canonical sources, re-hashed today on the NAS, all matching: DSC04197 `a97f61e8…` (`J2563_archive_sources_v08/P4_08b_ether_monument.jpg`), L0058154 `4d21dced…` and M0003436 `cd842561…` (both in `J2563_archive_sources_v09/`). I viewed DSC04197 and L0058154 again to check the cover, facepiece, knees, capital and shafts.

## Evidence

The NAS has a new folder, `…/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5893_geometry_guides_v03/`. It holds 8 PNGs (1376x768), `draw_guides_v03.py`, `PROMPTS_v03.json` and `GUIDES_v03.json`. Every NAS copy was hash-checked against the local render. Nothing in the older folders changed:
- v01 (`J5734_geometry_guides_v01`): 8/8 hashes still match its `GUIDES.json`.
- v02 (`J5737_geometry_guides_v02`): 8/8 hashes still match `GUIDES_v02.json`.

| Row | Labelled v03 sha256 | Clean v03 sha256 | Row prompt v03 sha256 | Resolved full prompt sha256 |
|---|---|---|---|---|
| P4:08a | `c2853a35758da1c12e56b8c925148343c2a0e35b08f0e1a84ea8c82b56e1dc82` | `62c1f360b19340929c358b107ce64a602955c3b44c15e589cc35c43565c3d9cf` | `f6e0cc77ed7de4c6c6558c40c80ccb5bd92f240506d7f17d88431d945752fb6f` | `213aff1afa38eba3188d193edb632df64a6cb88cdd237dbff60725461c56ce97` |
| P4:09a | `57eb7484a9c92b6d9d2901273197b8a447c9e72f1dff9c42c614e09d795feabb` | `9d8da20df1478725368bd81f8d5aed94d2c30532337b99adc8f3c4c9cadc4b62` | `e80af5c166cab87b6e6aecd057221b841d2d993d07f13c8c16fef5ce7a696327` | `227126c43be1b5409c486c15a65dcd5e5b8c717b2560716b5662016c9a2dbc83` |
| P5:07b | `32e5519c4744f5ab31f70fc8c0ee51684c213b09e637356ce9b3fb5f954c2da0` | `c5ba8e5fb0d0b09178cf9a2edf7f8e243c81903a2c336d1ef429cde2b8d78497` | `0f234b4496c2465d269f86951f6d394964785897dda8134449be0b4fb3fd02cf` | `06e0f13c3de5398cebda976ddc1f059645260feb9c8b8ffc51cd5505053dd676` |
| P5:15a | `4d64d495b3268aa525b218a0a30e953bceb70c8f8a63959522590ad7722b3eec` | `32dbd862d7ccfef3da32c578b3241b36bbdb587d7746e76d648eed80b044ad71` | `764cceba70dab18ced152ace0d272d6d6a1a7f18a0c64f6b5ce7b547f532b2b1` | `8cad51250ab9f3d0ad5e5985233eca6a99c5349aa01196d063b7d229c10f35d7` |

- `draw_guides_v03.py` sha256 `aefd333238427bb58d51668ff765ab3a044d63b64a17edd36533ffe50f3df196`
- `PROMPTS_v03.json` sha256 `4d58e44bdd47db30d538c3fb19edbaf278a16d0af27b6d56353a881599e208d4`
- Guided STYLE LOCK sha256 `f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929`
- J5737 Chief suffix (verbatim) sha256 `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6`

`mkprompts.py` (in this folder) builds `PROMPTS_v03.json`. Each row records its v02 prompt hash, so the change can be diffed.

## 1. Guided prompt prefix (J5752 root cause 1)

The shared base is unchanged. A future guide-assisted driver would send each row's `resolved_full_prompt` exactly as written, through its own wrapper. The only line that changes is the STYLE LOCK line. The base version told the model to use **all** attached stills "for look only; do not copy their objects or layout". The guided version says:

> THREE ATTACHED IMAGES. Images 1 and 2 are house-style references only: match their premium Animistry-class 3D cartoon look, rounded stylised shapes, soft finished materials and warm sunlit cinematic light. Use images 1 and 2 for look only; do not copy their objects or layout. Image 3 is NOT a style reference: it is the placement, shape and contact schematic for this shot. Follow image 3 for where each object sits, its outline shape, its proportions and which parts touch; do not take any colour, line or drawing style from image 3.

The full prompt is built in this order, one part per line:
1. the guided STYLE LOCK;
2. `LANDSCAPE 16:9 …`;
3. the HOS locked look;
4. the row prompt, then a space and the **verbatim** J5737 suffix, then ` Opening frame only. No readable words…`;
5. `HARD REJECT: …`.

The attachment order is fixed: `04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`, then the clean v03 guide.

**For the Chief: a wording clash.** The verbatim J5737 suffix says the schematic "specifies placement and contact only". The new prefix calls image 3 the "placement, shape and contact" schematic, as the J5752 brief asks. I kept the suffix verbatim as instructed. Should the suffix add "shape"? That is the Chief's call.

## 2. What changed, by Chief item

1. **P4:08a and P4:09a (from DSC04197).**
   - **Columns.** One closed fused double-barrel silhouette: straight outer sides and flat ends. The only mark between the barrels is a soft mid-tone shaded crease. There is no black divider, no notch and no background showing anywhere between them.
   - **Capital.** One squat horizontal block of octagonal section, 0.18 x the slab width tall, with straight vertical sides and chamfer facets. It is covered in three staggered rows of continuous low leaf relief that wrap both column tops. There is no flare, no astragal ring (removed) and no bells or volutes.
   - **Knees.** The viewer-RIGHT knee moved up from (0.82,0.60) to (0.80,0.50): it is now level with the youth's chest at 0.51 and rises behind his ribs and hanging arm. The viewer-LEFT knee moved down from (0.02,0.86) to (0.03,0.93), by the slab.
   - **Kept.** The central descending youth with his head to the viewer's right, the head-neck-shoulder line, the cloth hand on his chest and the supporting hand on his shoulder, option B on P4:09a and the wide park framing on P4:08a.
   - **Prompts.** These spell out the high and low knees, the squat flat-sided non-flaring frieze block, and the single figure-8 granite shape with "no dark line, no slit and no sky or background visible between them".
2. **P5:07b (from L0058154).**
   - **Cover.** It now stands closed-top-up. The top is a solid light metal disc with a sheen and no dark opening. The red top ellipse is gone. A brass rim runs round the lower edge, and the depth is 0.55 x the diameter.
   - **Facepiece.** A 3/4-view squat four-sided brass pyramid. Two flat faces show, a lit front face and a mid-tone top face, with a ridge edge between them. It opens into a thick (12 px deep) four-sided dark-green pad with an inner recess.
   - **Hose.** One smooth cubic Bezier cord, lying apart from its body, with a brass ferrule at both ends.
   - **Spacing.** Sets are 125 px apart at both gaps; the script asserts at least 75.
   - **Kept.** The open dark mouths (0.56 x body width), the plain bodies, clear air and no text.
   - **Note.** In L0058154 the hose itself is nearly straight. The curve follows the Chief's instruction.
3. **P5:15a (from M0003436).**
   - **Bottle.** Drawn first, then the boiler over it, so the bottle tucks behind the boiler's right flank: the two overlap at x455–485 and stand on one base line, y640. Both are drawn as 3D cylinders with elliptical ends, so there is zero vertical gap.
   - **Nozzle.** One brass nozzle body at (506–566, 250–292), right above the bottle neck. The horizontal steam pipe ends inside it, and the siphon rises vertically from the bottle neck into it. There is no outside T-joint.
   - **Spray.** The cone starts at the nozzle tip (592,272) and lands on the tray bed at y630. Its edges sit 10% in from both rims, at x718 and x1022 on a tray spanning x680–1060, and there is clear air past the right rim. The edges are 71° and 40° below horizontal (v02 was 62° and 29°), so the cone is steeper and tighter. These are composition choices, not measured historical spray angles.
   - **Kept.** The wooden handle, square cap, microscope at the far right, blank labels and no decade or city cue.

## 3. Per-feature checks for any later still (pass all, or FIX)

### P4:08a and P4:09a
1. **Capital.** Exactly one squat, flat-sided frieze block of dense low leaf relief wrapping both column tops. FAIL on a bell or flaring shape, twin rounded capitals, corner scrolls or volutes, or any Corinthian or Ionic form.
2. **Columns.** One fused double-barrel red-granite shape with only a soft groove. FAIL on any slit, dark line or background (sky, park) visible between the shafts.
3. **Slab.** A flat grey slab with chamfered corners, between the group and the capital.
4. **Man.** Seated, facing us, with a turban, beard and robe. **His viewer-RIGHT knee is clearly high, behind the youth's ribs and arm; his viewer-LEFT knee is clearly low by the slab.** FAIL if the knees are level, if the left knee is the high one, or if he stands.
5. **Youth.** Kneels at the centre, upright and sagging back, head back toward the viewer's right and joined to the neck, one arm hanging over the raised knee. FAIL if he reclines sideways or the group is mirrored.
6. **Hands.** The cloth hand touches the youth's chest and the other hand grips his shoulder. FAIL on a hand floating in the air.
7. **Framing.** P4:08a keeps the wide park framing; P4:09a keeps option B. No inscriptions.

### P5:07b
1. **Cover.** Closed side up: a solid flat metal top with no hole or dark opening, a rim at the lower edge, and depth at least half its diameter. FAIL on an open cup or a flat disc.
2. **Facepiece.** A boxy four-sided brass pyramid with flat faces and straight edges, opening into a thick four-sided dark-green velvet pad. FAIL on a round trumpet or cone.
3. **Hose.** One smooth curve with no kinks, apart from its body, with brass at both ends.
4. **Separation.** Three distinct sets with clear space between them. FAIL on a joined chain.
5. **Neck and body.** A broad open dark mouth more than half the body's width, and a plain nickel body with brass rings.
6. **Clean and clear.** No gauges, dials, taps, badges or lettering. Clear air (J5684).

### P5:15a
1. **Contact.** The bottle sits tight against, and partly behind, the boiler's right flank, on the same bench line. FAIL on any visible gap.
2. **One nozzle.** The steam pipe and the vertical siphon tube both end inside one nozzle body. FAIL on a T-joint outside it.
3. **Origin.** The spray begins exactly at the nozzle tip. FAIL on spray starting in empty air.
4. **Landing.** The cone lands on the tray bed, inside both rims, with clear air past the right rim. FAIL on mist or rays beyond the tray, a second spray, or a billowing cloud.
5. **Kept.** The microscope at the far right, blank labels, and no decade or city cue.

## 4. Direct visual check of the clean v03 guides (producer's own look, not acceptance)

I viewed all four clean v03 PNGs as images, in a 2x2 sheet and at full size. I also viewed zoomed crops of the monument columns and capital and of the Snow facepiece and cover. No clean guide carries any lettering, numerals or callouts.
- **P4:08a and P4:09a.** The columns read as one granite block with a darker central crease. No background shows anywhere between the barrels; the first draft had a small notch at the top, and I removed it. The capital is a low flat-sided band with chamfer facets, much shorter than the v02 trapezoid. The right shin bar rises to a knee level with the youth's chest, while the left knee sits at the slab line.
- **P5:07b.** Each cover top is a light solid ellipse with a sheen; only the body mouths are dark. Each facepiece shows a lit front face, a darker top face and a green pad with visible depth. The hoses are smooth arcs, and the three sets are clearly apart.
- **P5:15a.** The bottle is visibly behind the boiler's flank on the same base. Both red feeds end in the one rounded nozzle body. The cone fits inside the tray, short of both rims.
- **Caveat.** As in v01 and v02, the clean guides still contain red and blue schematic lines (cone rays, axis, origin and target circles). The leak risk is covered by the verbatim suffix and by the new prefix's "do not take any colour, line or drawing style from image 3". The Chief decides whether a clean guide may be attached at all.

## Holds and scope

- **Untouched:** the v01 and v02 guides, the v03 stills, accepted starts, originals, narration and source windows; all J5748, J5744, J5747, J5668, J5669, J5678, J4643 and J4644 holds; and all Ben holds.
- **No Flow attachment** and no Create.
- **Spend:** 0 credits, GBP 0.
- **Next:** an independent non-producer Chief review of the v03 guides and the guided prefix, before any v04 still commission.
