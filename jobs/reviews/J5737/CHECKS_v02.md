# J5737 — v02 geometry guides for HOS 011 (corrections from the J5734 Chief ruling)

Producer: Claude Code (`claudecode`), 13 December 2026. **Preparation only. Nothing here is accepted.** An independent, non-producer Chief reviews these before any separately bounded still commission. **No guide may be attached to Flow**: they are internal geometry references, not style or film plates. No generation (paid or free), no new research, no credit or money, no media altered. `draw_guides_v02.py` draws plain vector shapes with PIL and reads no image files.

## Inputs

- J5734 Chief ruling (`jobs/reviews/J5734/CHIEF_REVIEW.md` on `codex/j5734-chief-review`) and the v01 files in PR1959 at `ef1089229b`.
- The same three canonical cached sources, re-hashed today and all matching: DSC04197 `a97f61e8…`, L0058154 `4d21dced…`, M0003436 `cd842561…`. I viewed DSC04197 again for the knee side and hand contacts.

## Evidence

NAS, new folder: `…/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5737_geometry_guides_v02/`. It holds 8 PNGs at 1376x768, `draw_guides_v02.py`, `PROMPTS_v02.json` and `GUIDES_v02.json`. Each NAS copy was hash-checked against the local render. The v01 folder `J5734_geometry_guides_v01` is untouched, and all 8 v01 hashes still match its `GUIDES.json`.

| Row | Labelled v02 sha256 | Clean v02 sha256 | Prompt v02 sha256 |
|---|---|---|---|
| P4:08a | `a895edc225ffb48b32bd48715fba3d225772837104467993343666379796f273` | `c96229c65bb4d5bfd33dd5523cad3378ebbb06780624192e6e58bf1333348d8b` | `743d5179ae9db731f0a2bcf4899df145fda3f80f4a231484a40cf6edef21e615` |
| P4:09a | `2963d9384414f4e2867c0852f97a8aef375167455617517ef4140509b445dbd2` | `0a01489ec3375b92b15bec6b1c294b56bb1d32a7b61d39bb085be5ba9c6c4f5f` | `e43bffa8f5fff571378c7e64a52aad6d235b5047f9d46646cdcda652e7959aee` |
| P5:07b | `6a436ba5de4d3e99fabfab631f20919db789dac69f208e5b5b0301ed7b348e64` | `494afd658efa488d3cca494ecaaedb1aef2129335bec105b9713516c3b8ed8f6` | `5c3a7b9573f46f9d7f87bd9e83464996fd9935ddd0e2b2e7cbdcec1be29074d0` |
| P5:15a | `6507d19f8ad7bbe0ac948096575f84db2875c05d0382eecb9d06ec1b23cebc62` | `bc6116c5091aae143c82ac61bc5418aa31b43f7453528b7f83c9f12f6288c834` | `18a88ad53a7e5ea2218b21f2c76b4115857bfffef3893086dc9e7783ec5692de` |

`draw_guides_v02.py` sha256 `bdd124a9c0fa7b921c0e7528b46658c7e92255e18106350c4819c3a91f5bba30`; `PROMPTS_v02.json` sha256 `8e21836adff1a820daa56950aea827d1c1c710002e31b2373ff89cb485be01fd`. The literal revised prompts are in `PROMPTS_v02.json`. Each row also records its v01 prompt hash, so the change can be diffed.

## What changed, by Chief item

1. **P4:08a / P4:09a.** In the MAN skeleton, the viewer-RIGHT knee is now raised (0.82,0.60) and the viewer-left knee is lower (0.02,0.86). Both prompts, all labels and the checklist now say the same. The cloth hand sits on the youth's chest point (hand 0.60,0.50 on chest 0.62,0.51), drawn on top of the youth. The supporting hand sits on the youth's shoulder (0.86,0.46, which is the shoulder point). The youth's head, neck and shoulder are one joined line. Kept unchanged: the central descending youth, the head toward viewer-right (group not mirrored), one continuous low foliate capital, touching shafts, option B and the framing. No base-panel research.
2. **P5:07b.** The three sets are spaced apart: body width 100, centres at 250/625/1000, and a clear gap of 75 px or more between one set's facepiece and the next set's hose. The hose lies apart from its body (the Chief's disassembled-display choice), with a brass end tube drawn at both ends. Kept: the open mouth, the deep cylindrical cover, the padded four-sided facepiece, clear air, and no gauges or text.
3. **P5:15a.** The bottle now spans x485–595, sharing the boiler's right edge at x485, so the 15 px gap is closed. Its neck x515–565 still carries the solution tube at x555 into the one nozzle. The cone ends are called the left and right tray bounds in this 2D projection, (750,552) and (1100,552), not near and far depth. The 62° and 29° edges are labelled as composition choices, not measured historical spray angles. Kept: single origin (600,270), single target (925,556), the microscope, and no city or decade cue.

## Per-feature checks for any later still (pass all, or FIX)

### P4:08a and P4:09a
1. Capital: exactly one carved capital, an unbroken low band of deep leaves wrapping both column tops. FAIL on two capitals, bowl capitals, volutes, Corinthian or Ionic.
2. Columns: two red-granite round shafts touching along their whole length. FAIL on any gap.
3. Slab: a flat grey slab with chamfered corners, between the group and the capital.
4. Man: seated, facing us, turban, beard, robe, knees apart. **His knee on the viewer's RIGHT is raised higher; the viewer-left knee is lower.** FAIL if the left knee is the high one, or if he stands.
5. Youth: kneels at the centre between the man's knees, upright and sagging back, **head back toward the viewer's right and visibly joined to the neck**, one arm hanging over the man's raised right knee. FAIL if he reclines sideways, his legs fold across the slab, or the group is mirrored.
6. Hands: **the cloth hand visibly touches the youth's chest; the other hand visibly grips the youth's shoulder.** FAIL on a hand floating in air.
7. Silhouette: one compact pyramid. No inscriptions. P4:08a keeps the v02 park framing; P4:09a keeps option B.

### P5:07b
1. Neck: rings step in to a broad open round mouth, more than half the body's width, dark inside visible.
2. Cover: a separate deep cylindrical cover, about 0.7 of the body's width, depth about half its diameter, open side down. FAIL on a flat disc.
3. Body: a plain nickel cylinder about 1.5 times as tall as it is wide, with brass rings.
4. **Separation: three distinct sets with clear space between them; no hose or facepiece touches or overlaps the next set.** FAIL on a joined chain.
5. **Hose: lies apart from its own body, with a brass end tube visible at both ends**; four-sided padded facepiece with a dark-green velvet rim.
6. No gauges, dials, taps, badges or lettering. Clear air (J5684).

### P5:15a
1. Origin: the spray begins exactly at the single nozzle tip. FAIL on spray starting in empty air.
2. One nozzle: the steam pipe from the boiler top and the tube from the bottle both enter it.
3. **Boiler and bottle touch, with no visible gap.**
4. Target: one cone widening down and to the right, its **left and right edges ending at the left and right ends of the tray** (a 2D-projection description, not near/far depth). FAIL on rays beyond the tray, a second spray, or a billowing cloud. The guide's edge angles are a composition choice, not a historical measurement.
5. The microscope is kept at the right; no decade or city cue.

## Direct visual check of the clean guides (producer's own look, not acceptance)

I viewed all four clean v02 PNGs as images in one 2x2 sheet. None carries any lettering, numerals or callouts.
- P4:08a and P4:09a: the raised knee reads on the viewer-right, behind the youth's arm, and the viewer-left knee is low by the slab. The cloth pad sits on the red youth line at the chest. The grip-hand disc sits on the youth's shoulder joint. The head circle is attached to the neck line. There is one capital band over the touching shafts.
- P5:07b: three separate groups; each hose has brass at the body end and at the facepiece; nothing crosses into the neighbouring set.
- P5:15a: the bottle is flush against the boiler; both feeds reach the one nozzle; the cone runs from the tip to the two tray ends.

## Limits

These are diagrams: stick-and-block figures that fix pose, contact and order, not anatomy or style. Whether any clean guide may go to Flow alongside house-style references is the next independent reviewer's call, and so is any later still commission (with its own cap and fresh guard evidence). All accepted starts, prior versions, narration, source windows and the J5668/J5669/J5678/J4643/J4644/Ben holds are untouched.
