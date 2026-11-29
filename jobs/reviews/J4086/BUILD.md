# Geminids packaging proofs — J4086

29 November 2026 · Codex · built from v05 (PR #1443, 7fc6e49be6) and J4049 DECISION.md. **For Chief package review; no package PASS or footage KEEP claimed.** No spoken words changed, no VO, no spend, no upload.

## Deliverables and scope

Proof assets: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids/j4049_build/` (SHA256SUMS.txt verifies the copied files). Reproduction code: `scripts/build_j4086_package.py`.

Five silent proof clips cover Shots 1, 3, 4, 5 and 6. There is no assembled v05 Short: the VO, Shot 2 graphic and full-cut timing remain behind the existing lock/cohort gates. These proofs do not advance a film stage. This dated-event Short has no numbered film card, so no invented film key or studio stage claim was added.

## Opening crop and caption

**Retain clean v05 crop: 534×950 at x940,y0 → 1080×1920 (2.022×).** The requested downward move cannot retain the clean source: to lift the bright meteor head from measured y1125 to y864–960 requires source crop y82–129. Those windows include the burnt-in NASA photometric-footage badge at source y955 onward, x1235 onward. A small horizontal adjustment cannot remove the badge while retaining the meteor head at source x1258–1272. `y130.png` shows the intrusion. No label was painted out, no meteor enlarged or invented. The centre-crop trail benefit is therefore unresolved; the clean fallback remains for the Chief to assess.

Caption: HOW MANY / METEORS? (yellow #FFE000), stacked in the upper band, full 0.00–0.95 s, fading 0.95–1.15 s, absent afterwards. Caption ink including outline ends above y451 (23.5%). `head_measurements.json` records a reproducible bright-head/flare threshold measurement, not a complete faint-halo segmentation:

| Film time | Bright head/flare vertical pixels | Caption opacity |
|---|---|---|
| 0.00 | 1125–1226 | 100% |
| 0.80 | 713–794 | 100% |
| 1.15 | 546–625 | 0% |
| 1.33 (first sampled crossing of 23.5%) | 448–522 | 0% |
| 1.60 | 317–377 | 0% |
| 1.90 | 191–290 | 0% |
| 2.30 | below chosen brightness threshold; fading halo remains | 0% |

The 1.15, 1.6, 1.9 and 2.3 s rendered stills and `opening_clearance_sheet.jpg` are included. Caption is already absent before the crossing; no caption remains over the flare. Portrait and centre-crop 168px stills are provided. As the fixed caption sits above the centre band, the centre-crop frame-0 proof contains the meteor but no caption; this is visible rather than hidden in the review pack.

## Cover and ESO credit

Cover (**repaired in J4148, 29 November 2026 · Gemini worker, from J4088 FIX**): re-picked from unchanged `shot5_clean.mp4` at film **14.10 s** (clip **1.45 s**, NASA source **117.25 s**, frame 44), 0.60 s before the 14.70 s teaching overlay. No grade, denoise, crop or meteor enlargement changes were made (previous J4086 cover was film 13.80 s / source 116.95 s, frame 35).

Measured Shot 5 candidates along the meteor column (`x=520..580`; strict green threshold `g>=80, g-r>=25, g-b>=20`, bright head `r,g,b>=200`):

| Film time | Clip / source time | Frame | Bright head y | Green trail rows in band (`y656–1264`) | Green trail rows below `y1264` | Space above head (`y656..head_top`) |
|---|---|---|---|---|---|---|
| 13.80 s (old J4086) | 1.15 s / 116.95 s | 35 | 939–983 | 43 (to y1195) | 4 | 283 px |
| 14.00 s | 1.35 s / 117.15 s | 41 | 828–876 | 93 (to y1223) | 4 | 172 px |
| **14.10 s (selected)** | **1.45 s / 117.25 s** | **44** | **790–864** | **148 (to y1109)** | **0** | **134 px** |

Text: `120 AN HOUR?` (`120` in yellow `#FFE000`, ` AN HOUR?` in white, 98 px Arial Black, 9 px black stroke) set on a single centred line inside the 16:9 centre band (`y656–1264`), matching `THUMBNAIL_AND_TITLE_RULES.md` §4.2 (≥60% width). Measured non-transparent ink bounding box (including stroke): `x=138..946` (width 808 px = 74.8% of 1080 px), `y=672..762` (height 90 px): **16 px** inside the `y656` top edge of the centre band, **25 px** clear above the outer head halo (`y787`), and **28 px** clear above the bright white head (`y790`), with zero overlap. Neither NASA meteor is labelled a Geminid.

Re-ran `thumb_preview.py short` (`cover_120_an_hour.jpg` + `opening_0.00.png` → `thumb_preview.jpg`); both `120 AN HOUR?` and the long green meteor trail read cleanly in the 110×196 tile, `cover_120_an_hour_portrait168.png` (168×299) and `cover_120_an_hour_centre168.png` (168×94). Informational `--score` readout (long-thumb §2.B metric; grade intentionally untouched per J4148): `saturation=175.0`, `near_black=31%` (improved from 34% at 13.80 s; `cover_base.png` is 30%).

Updated NAS files in `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids/j4049_build/` (`shasum -a 256 -c SHA256SUMS.txt`: **74/74 OK**; all other 68 J4086 files byte-identical):
- `cover_base.png`: `4421b629983732892df09bb89b45b9db3081d4ece41dd67819e0b408009667cb`
- `cover_120_an_hour.jpg`: `a6786367963afbb0dcd1bdd1f4c5f368681626427c027e0432803a6af3cba115`
- `cover_120_an_hour_portrait168.png`: `e6fb4c0b7ccb58ef0d6f057dcc9fa9e31508b61a9e2cb3e7f8d2a35780dc2043`
- `cover_120_an_hour_centre168.png`: `e8cde9054688a70fd8c94a5690b3c16aac3295e1de490b7fc3acaac35b410b21`
- `thumb_preview.jpg`: `7f16163628de1b71de1d140543f9aac64df8be7fe5d2a9744efe9f6d40eb29e7`
- `manifest.json`: `5ba64ec267ea53f5eca59ab96777238d51f90c289c1e4e3526e6d9964105e229`

Full ESO credit uses the permitted two-line layout: `ESO/Gianluca Lombardi` / `(glphoto.it)`, 48px Arial Bold, **37px measured capital height**, x60, y225/278, with outline and a dark translucent pill. It remains within x55–860 and the upper clear band. `shot3_phone390.png`, `shot4_phone390.png`, `shot6_phone390.png`, `shot6_seam_last_phone390.png` show every character legibly at 390px with representative UI exclusion masks (not live Studio screenshots). Last seam proof is the actual last encoded ESO frame (frame 38); first NASA frame clears the credit on a hard cut. No ESO overlap/crossfade is introduced. This session inspected stills, not motion or audio.

Final ESO list (no clip dropped; no backup selected):

- Shot 3: https://www.eso.org/public/videos/Geminidstimelapse7/ — src 0–2.8 s.
- Shot 4: https://www.eso.org/public/videos/Geminidstimelapse3/ — src 6–9.55 s.
- Shot 6: https://www.eso.org/public/videos/Geminidstimelapse4/ — src 12–13.3 s.

Use exactly these URLs with the full credit, https://www.glphoto.it/ , https://creativecommons.org/licenses/by/4.0/ and J4049's edits disclosure/how-made line in the later description. G6 and backup G9 are unused.

## Validation and remaining work

- `polish_gate.py`: all five proof clips **exit 0**.
- `picture_qa.py`: all five proof clips **exit 0**; per-shot reports include the warnings for human review (opening upscale 2.022× and low detail). Upscale is recorded at the actual top-level field the tool reads.
- `gate_shorts_open.py`: opening proof **FAIL** for no narrator, with duration 2.40s outside 16–19s and low first-second motion warnings (7.52 <10). No padded stretches or near-opening matches found. This is a silent shot proof, so this result is not a failed finished film and is not waived. Re-run on the assembled, voiced Short later.
- `thumb_preview.py short`: generated successfully; cover text reads at centre-crop phone size. Captioned frame-0 portrait and centre crop supplied separately.

**Next:** Chief reviews these exact proofs and clean-crop fallback, with a capable moving-video reviewer for footage KEEP and the opening motion warning. Then retain the original script/footage lock, Rule 16 cohort and 5 December deadline conditions. The eventual full Short must include Shot 2, VO, music, timed teaching overlay and full-cut gates. No Ben approval is needed for this internal package review.
