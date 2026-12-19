# J6457 — St Nazaire and Torpedoes thumbnail candidates

Built by codex, 19 December 2026. Build complete; **selection and approval belong to J6458**. No Studio change, public playback, generation or spend. J6454–J6456 were all done before building. Field Order History has no root AGENTS.md in this checkout; its studio/RULES.md and the studio safety rules were read.

## Deliverables

- `comparison_168x94.jpg`: nine positions, actual 168×94 tiles. First row: live St Nazaire, skipped N1, N2; 14:47 badges. Second row: live Torpedoes, T1, T2; 21:36 badges. Third row: live WOODEN BOAT, 6-G DIVE, NO GUNS. No enlarged tiles masquerading as phone size.
- `N2_168.jpg`, `T1_168.jpg`, `T2_168.jpg`: unbadged candidate previews.
- `manifest.json`: exact source/output hashes, dimensions, crop boxes and NAS paths.
- `build.py`: reproducible Pillow crop, grade, band and sheet builder.
- `*_score.txt`: verbatim requested thumb_preview output.
- `live_reference_check.json`: current thumbnail-only CDN readbacks against the local reference originals. Mean absolute pixel differences 0.33–1.48/255 are consistent with CDN recompression. No watch page opened.

Full-size 1280×720 files are saved and SHA-256 read-back verified in each film's NAS `08_Thumbs/J6457_v01/`; the paths and hashes below and in the manifest identify those exact copies. Existing live files were only read.

## N1 — skipped

The existing cleared NH 98510 source is 740×582. Its previous tight 520-pixel crop needs 2.462× enlargement to 1280, beyond this brief's 2.35× cap; a still tighter bow crop cannot meet that cap. The NHHC catalogue search result advertises a 1280×1280 medium derivative, but this is not proof of a higher-resolution scan. Bounded investigation of the same NH 98510 image: current catalogue URL returned an empty response, the `/content/history/nhhc/` form returned HTTP 404 with zero bytes, and web open could not retrieve either. Commons confirms only a 740×582 original. No verified larger file was obtained; no derivative or invented detail was used. N1 is explicitly skipped rather than reusing the oversized 2.462× crop. This does not claim that a larger physical scan cannot exist.

- NHHC: https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nhhc-series/nh-series/NH-98000/NH-98510.html
- Existing original: https://commons.wikimedia.org/wiki/File:USS_Buchanan_1936.JPG

## Source and caption limits

All three sources match their film's existing `03_Picture/ARCHIVE_PROVENANCE.md` SHA-256 exactly.

- **N2 / fsa.8e00843:** United States Office of War Information, 1940; US federal public domain. Royal Navy and US Navy sailors inspecting depth charges on Wickes-class destroyers before transfer. Crop concentrates on the circular depth-charge ends. **Context image, not the raid, not proof that these are Campbeltown's actual charges.** The brief supplies the `4 TONS` film hook; no raid caption is added. https://commons.wikimedia.org/wiki/File:Wickes_class_destroyers_before_transfer_to_the_UK_1940.JPG
- **T1 / C12 / 80-G-468712:** official US Navy photograph by LCDR Charles Jacobs, USNR; US federal public domain. **USS Capelin underway, August 1943, not Tinosa.** https://commons.wikimedia.org/wiki/File:Ss289-side.jpg
- **T2 / C24 / 80-G-468166:** official US Navy/Office of War Information photograph in the Navy museum catalogue; US federal public domain. Mark 14 torpedo on a crane; **New London loading, August 1943, not Tinosa or an investigation.** https://www.flickr.com/photos/national_museum_of_the_us_navy/15091268389/

## Recipe and checks

Full-width #0c0c0c top band, 136/720 = 18.89% high. Centred Arial Bold 104 px, number yellow #ffd600, other word white; matches WOODEN BOAT's band/font recipe. No arrows. Single archive photograph fills the remaining 1280×584. No generated pixels or colourising. Global grayscale/autocontrast 0.5%, brightness 1.10, contrast 1.08, shadow lift `28 + 227*(v/255)^0.85`, mild unsharp mask radius 1.2 / 65% / threshold 3. Crops use the same aspect as the photo area to rounding; no subject reshaping.

| Option | Source crop (left, top, right, bottom) | Maximum scale | Near black | Mean saturation |
|---|---|---:|---:|---:|
| N2 | 1660, 2670, 3410, 3468 | 0.732× | 18% | 0.7 |
| T1 | 850, 1700, 4400, 3320 | 0.361× | 19% | 1.1 |
| T2 | 380, 700, 1910, 1398 | 0.837× | 18% | 1.1 |

All are downscales. Ran the requested `thumb_preview.py long <file> --out <sheet> --score` on every candidate. **All exit 1 solely for Orbit's saturation <100 threshold.** No near-black failure remains. The verbatim output is retained, not relabelled PASS or worked around with artificial colour. FOH studio/RULES.md explicitly excludes OWB visual rules and requires real archive photography. Independent J6458 must judge FOH Rule 2/5 and phone clarity; this is not a gate waiver or a selection PASS.

Visual inspection: text is readable in all three 168×94 previews and clears the duration badges. T1 has the submarine and bow wave, T2 has the full long torpedo body, and N2 has the round depth-charge ends with inspecting hands. N2 still needs more subject interpretation than T2; the independent reviewer should compare it to the live ship rather than assume a gain. Sources and their date/context restrictions remain binding.

Next: J6458 independently picks one per film or returns FIX; J6459 alone owns any authorized Studio swap. No film stage or live metadata changed in J6457.

## Exact full-size files

### N2

`/Volumes/data/studio-live/ww2/02_Video-Projects/005_St-Nazaire-Raid-HMS-Campbeltown-Dry-Dock/08_Thumbs/J6457_v01/005_J6457_N2_v01.jpg`

SHA-256: `6e29b5997afdb3d34686eac7814159a8a2d0534d29d0a672a1290562b8dddb35`

Source SHA-256: `f54b2f43b4ac1c35dde111ad28c3219444299da1f7d6c29a8736b0f3a4be53c4`

### T1

`/Volumes/data/studio-live/ww2/02_Video-Projects/004_Why-US-Submarine-Torpedoes-Failed-21-Months/08_Thumbs/J6457_v01/004_J6457_T1_v01.jpg`

SHA-256: `597a86cddb80e7cafef9310fa805db9a0570ffe3e9602cba0692d0a65a750345`

Source SHA-256: `6b5a54173612acb50ec2f47a655361b398d3944e1d84c9fc0db146d1d70dd641`

### T2

`/Volumes/data/studio-live/ww2/02_Video-Projects/004_Why-US-Submarine-Torpedoes-Failed-21-Months/08_Thumbs/J6457_v01/004_J6457_T2_v01.jpg`

SHA-256: `e4e091e074d5371ae85bc445444a4569be08a08bc07c5ab0233511e652283c03`

Source SHA-256: `3c840790b708010517f45fedd730c66b5f182496006be147d5c62bf104f07209`
