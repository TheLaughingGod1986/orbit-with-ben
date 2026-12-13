# J5734 — geometry guides for four FIX rows (HOS 011)

Producer: Claude Code (`claudecode`), 13 December 2026. **Preparation only. Nothing here is accepted:** an independent, non-producer Chief must review the guides and prompts before any still Create (J5718 REVIEW.md). No generation (paid or free), no new research, no credit or money, no media altered. No archive or generated pixels are pasted into the guides: `draw_guides.py` draws plain vector shapes with PIL and reads no image files.

## What was inspected

- Canonical cached sources, re-hashed today and matching J5718: DSC04197 `a97f61e8…` (`J2563_archive_sources_v08/P4_08b_ether_monument.jpg`), L0058154 `4d21dced…`, M0003436 `cd842561…` (`J2563_archive_sources_v09`). I viewed them as images and measured proportions by eye. Every ratio is written in `draw_guides.py`.
- The four rejected v02 starts (hashes as in STILL_DECISIONS.json), to keep their composition (framing, setting) and change only the defects.
- The v02 briefs on HOS PR1055 head (`BRIEFS_v01.json`), so the new prompts change only what the review found wrong.

## Evidence

NAS: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5734_geometry_guides_v01/` (a new folder; nothing older was touched). It holds 8 PNGs at 1376x768, `draw_guides.py`, `PROMPTS_v01.json` and `GUIDES.json`. Exact hashes are in `GUIDES.json` here, and each NAS copy was verified against the local render.

| Row | Labelled guide sha256 | Clean guide sha256 (no lettering) | Prompt sha256 |
|---|---|---|---|
| P4:08a | `53f470d0cd8f99429c8c8bb0ad8b6f125f2f8df18692afb6a077d642890779fd` | `dac16b29d98ad05566e68ee06e1b4a7737730ddb395726c1b01ad9c0b699f0a5` | `027dadf58dadde7fe6a81a037deb18c493299b42e406514fe0161ad8f9d11362` |
| P4:09a | `10ee62436626bb0b81d854f4b4fe8f65e8b1896229708ee44e74b165483e79fa` | `ba1409a6c69e6aed1c4c2b55c8932758ec6a927d2d916e3795f3cd0f29eae3a8` | `e146510808f7ea3a65fa4384a9536d762f22958695730b039336f974dca9e4f2` |
| P5:07b | `d40dbef83afdef6660bfa0ca9fa58a68d860e1c3ca428b5840b4978c7c1e6511` | `fdda4939ce5b3b6c5abe71cb719bee469776e7891c067131f7855deb6f87a20c` | `01a4e0ef9ea186734d9efcebe1da626adeefbc855f1c7f8ca1f6df84e73ca129` |
| P5:15a | `a92463185a61fe4e98bf4db5ac88b07ad04fd6b820ac28c71280f02c828dd55b` | `d6263620447c421171f2d1309179ddd3bfa99925e231d851d791302ec1450d49` | `85a29913b08e84cfc53a9797ab865a94fa4d70e4b7b25c0d54f79aadc198cea3` |

`draw_guides.py` sha256 `8efde251bda0fa62b222fb9408ea94c4517c0e529b76ec69e99e7ce622fe3ffc`. The literal prompts are in `PROMPTS_v01.json`.

## Per-feature checks for the next still (pass all, or FIX)

### P4:08a and P4:09a — Ether Monument (option B kept for P4:09a)
1. **Capital:** exactly one carved capital. It is a single unbroken band of deep leaves, wider at the top, wrapping both column tops as one piece. FAIL on two capitals, bowl capitals, scroll volutes, or a Corinthian or Ionic capital.
2. **Columns:** two polished red-granite round shafts touching along their whole length. FAIL on any visible gap or spaced shafts.
3. **Slab:** a flat grey slab with chamfered corners, between the group and the capital.
4. **Man:** seated and facing us, turban, beard, loose robe, knees wide apart, the viewer-left knee higher. FAIL if he stands.
5. **Youth:** kneels on the slab between the man's knees at the centre of the group, torso upright and sagging back against the man's chest, head back toward the viewer's right, one arm hanging down. FAIL if he lies diagonally or sideways across the lap or slab, or his legs are folded across the slab (the v02 defect).
6. **Hands:** one hand holds a cloth to the youth's chest; the other holds his shoulder.
7. **Silhouette:** one compact pyramid shape.
8. **Text:** no inscriptions or lettering anywhere. P4:08a keeps the v02 park, path, lamps and railings. P4:09a keeps option B: a close low angle, blue sky, autumn leaves and a stylised (not photoreal) carving.
9. Base panels: not researched and not specified beyond "plain, no inscriptions" (J5718: no base-panel research).

### P5:07b — Snow-type inhalers
1. **Neck:** a short stack of rings stepping inward to a BROAD OPEN round mouth more than half the body's width, with the dark inside visible. FAIL on a narrow or closed bottle neck (the v02 defect).
2. **Cover:** a separate DEEP CYLINDRICAL cover like a short can, about 0.7 of the body's width, its depth about half its diameter, standing open side down beside the body. FAIL on a flat disc, coin or lid (the v02 defect, which came from the v02 prompt's own "flat round cap lid" wording, now removed).
3. **Body:** a plain pale nickel cylinder about 1.5 times as tall as it is wide, with brass rings at its base and shoulder.
4. **Hose and facepiece:** the hose is woven sage-green cord with brass end tubes. The facepiece is padded and four-sided, with a dark-green velvet rim (kept from v02).
5. **Banned details:** no gauges, dials, taps, badges, plaques or lettering. Clear air, with no vapour (J5684).
6. Note: the source shows the parts taken apart, so the hose lies separate from the body, as in v02 and the guide. Whether the scene should instead show it assembled is a Chief call. I did not change it.

### P5:15a — Lister spray
1. **Origin:** the spray begins exactly at the nozzle tip, with no visible gap. Guide: nozzle tip at (600,270) in 1376x768. FAIL if the spray starts in empty air (the v02 defect).
2. **One nozzle:** the steam pipe from the boiler top and the tube rising from the bottle both enter the same single nozzle.
3. **Target:** one cone widening down and to the right. Its lower edge lands on the tray's near rim and its upper edge on the far rim; the tray centre is about (925,556). In the guide the edges sit 62° and 29° below horizontal. FAIL if rays pass beyond or away from the tray, there is a second spray, or the spray billows like a cloud.
4. **Boiler:** upright brass, with a side wooden handle and a square cap. The bottle touches it on the right (the M0003436 arrangement).
5. **Setting:** the microscope is kept at the right, and there is no decade or city cue.

## Limits

The guides are diagrams. Their figures are stick-and-block shapes to fix pose and order, not anatomy or style. Shaft length below the capital in P4:08a is v02 framing, not a sourced proportion. Whether Flow gets the clean guide as a composition reference, and any later Create, caps and balance checks, are the Chief's calls. All accepted starts, prior versions, narration, source windows and the J5668/J5669/J5678/J4643/J4644/Ben holds are untouched.
