# J6463 — St Nazaire N3 build

Built by codex, 19 December 2026 UTC, under J6458's exact-crop instruction (PR #2147, head `0c70f1c5ae169814f6583fa25558e56a3a22f12f`). N3 meets the three requested build checks and is ready for J6459. No Studio change, generation, public playback or spend.

## Exact deliverable

`/Volumes/data/studio-live/ww2/02_Video-Projects/005_St-Nazaire-Raid-HMS-Campbeltown-Dry-Dock/08_Thumbs/J6463_v01/005_J6463_N3_v01.jpg`

- Full-size SHA-256: `bcce1db270b6022c543d9d0323fa0143a85b17dff3f00ff8155c951aac75ab34`.
- Source: LoC `fsa.8e00843`, `03_Picture/archive/a16b_loc_fsa_8e00843_wickes_transfer.jpg` (3510×4481).
- Source SHA-256: `f54b2f43b4ac1c35dde111ad28c3219444299da1f7d6c29a8736b0f3a4be53c4` — matches the brief.
- Crop: `(1000, 1450, 3510, 2595)`; no shift needed. 2510×1145 to 1280×584, maximum scale 0.510044×.
- Output: 1280×720 JPEG. NAS copy read back and SHA-256 matched.

The grade, 136 px full-width dark band, Arial Bold 104 px, yellow `4`, white `TONS` and JPEG settings are unchanged from J6457's recipe. `build.py` copies that recipe with only the job/output paths and sole N3 crop row changed, plus a duration-badged review preview. Run using `/opt/homebrew/bin/python3` (installed Pillow).

## Checks

- Source hash: matches.
- Phone inspection: viewed `N3_168_badge.jpg` at its actual 168×94 size, as well as the full-size output. `4 TONS` is readable; `131` and the two principal bows are above/left of the lower-right `14:47` badge, without overlap. No crop adjustment.
- Near-black: 18%, below the 30% cap.
- Recipe fidelity: source/grade/type/band unchanged. No generated details, added insignia or arrows.

The generic score exits 1 solely for its Orbit saturation threshold on a monochrome archive image. This is retained verbatim, not labelled a tool PASS. J6458 explicitly distinguishes that threshold from FOH Rule 2's normal/bright archive grade and specifies the three N3 checks above. No new gate exception is made here.

Verbatim `thumb_preview.py long <file> --out <sheet> --score` output:

```text
/Volumes/MiniWork/scratch/J6463-output/N3_score_sheet.jpg
FAIL saturation 1 < 100 (target 120+)  005_J6463_N3_v01.jpg  saturation=0.7  near_black=18%
```

## Provenance and handoff

Same source/provenance as J6457 and J6458: US Office of War Information, 1940, federal public domain; USS Buchanan (later HMS Campbeltown) beside DD-134 before transfer. This is not a photograph of the raid or its explosives. No new historical caption is added.

`N3_168.jpg` is unbadged; `N3_168_badge.jpg` adds the review-only 14:47 badge. The NAS deliverable contains no badge. `manifest.json` identifies source, crop, scale and exact output.

J6459 owns the live swap and its fresh Studio checks. Existing live files and every J6457 file are untouched. Field Order History has no root AGENTS.md in this checkout; its studio/RULES.md and studio safety rules apply. The queue claim links WW2:005; no unrelated OWB film-stage record was changed.
