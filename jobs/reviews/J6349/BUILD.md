# J6349: FOH 015 Higgins Boat (`FY9D-R2ORPo`) thumbnails D1 WOODEN BOAT and D2 no words

Built by claudecode (worker) for the Chief ruling `jobs/reviews/J6345/CHIEF_RULING.md`, Rule 8 single thumbnail fix. £0. No Studio change; the pick is J6350 and the swap is J6351.

## Files (film's NAS `10_Thumbnail` folder, 1280×720 JPEG q90)

| Arm | File | Band words | sha256 | bytes |
|---|---|---|---|---|
| D1 | `ww2_015_thumb_D1_wooden_boat_v01.jpg` | WOODEN (yellow) BOAT (white) | `6b069d36683e06bd27fe33e5a4b7f65252ce5a63bad61515059900b5525daef7` | 166,152 |
| D2 | `ww2_015_thumb_D2_nowords_v01.jpg` | none | `a511f477ebf9214ff1027a57755b59acb725816ea4d96be7c0d018ef61a0fd6a` | 151,522 |

NAS copies were hashed after the copy and match. The live ONE RAMP file (C, `aeb11730…`) and Arm B (`ee11483b…`) are unchanged and match `SHA256SUMS_J4281.txt`.

## Source and credit

Howard R. Hollem, United States Office of War Information. Library of Congress, Prints & Photographs Division, FSA/OWI Collection, digital ID `fsa.8b04645` (master `8b04645u.tif`). LoC title: "Production. Small ramp boats. A thirty-six-foot wooden ramp boat, just completed at a Southern shipyard, in tow of a fast power launch ... Higgins Industries." The caption itself says "wooden ramp boat", so the band copy matches the source. US federal work, public domain. Master: the film's `03_Picture/archive_raw/23_LoC-fsa-8b04645.tif`, sha256 `124ace1f7382c5de78bc0a41c9f94ac8ab34a54a97464f9d0651bb785eba5b18` (asserted at build; matches `archive_raw/SHA256SUMS.txt`). Same frame as the built Arm B.

## Recipe (`build.py` here)

- Crop `(2280, 2620, 8680, 6220)` = 6400×3600 (16:9) of the 13260×10652 master: wider and lower than Arm B's `(2546, 2851, 8380, 6134)`, so the band no longer touches the steel bow ramp. The ramp's top edge sits about 50 px below the band at 1280 wide (Arm B: about 8 px). The boat fills about 43% of the frame width.
- Grade as Arm B (greyscale, 0.5% autocontrast, brightness 1.10, contrast 1.08), plus a gamma 0.80 shadow lift. That keeps near-black at or under 30% (the ww2 `00_Brand/LAUNCH_PLAN.md` visual foundation), and shows the ramp's plate texture at 168 px.
- Band: solid (12,12,12), 136 px tall across the top, Arial Bold 104 px. No text or band over the ramp. No arrow.

## Rule 2 check (ww2 `studio/RULES.md`)

- One real archive photo filling the frame below the band; the boat reads clearly at 168 px (see sheets): yes.
- Bright, normal grade: yes. Photo mean luma about 177/255.
- 0–3 words on a solid dark band: D1 two words, D2 none.
- At most 1 arrow: none.
- No text over the steel bow ramp: yes.
- Accurate copy that doesn't repeat the title: WOODEN BOAT, the LoC caption's own words ("wooden ramp boat").

## Scores (`00_Brand/Channel-Setup/tools/thumb_preview.py long <file> --out <sheet> --score`, OWB checkout; the ww2 repo has no copy)

| File | saturation | near-black | default (OWB colour house) | `--house hos` (near-black only) |
|---|---|---|---|---|
| D1 | 7.8 | 28% | FAIL saturation 8 < 100 | PASS |
| D2 | 0.0 | 12% | FAIL saturation 0 < 100 | PASS |
| Arm B (ref) | 8.7 | 39% | FAIL near-black + saturation | n/a |
| C ONE RAMP, live (ref) | 7.4 | 40% | FAIL near-black + saturation | n/a |

The saturation floor is Orbit With Ben's colour rule and cannot apply to a black-and-white archive photo; every 015 arm, including the live one, fails it. Near-black, the limit that does apply, passes on both new arms. The first build (Arm B grade without the lift, 150 px band) scored D1 36% near-black, so it was rebuilt with the lift. Exit code 1 on both comes from the saturation line only.

Sheets: `ww2_015_thumb_D1_wooden_boat_v01_168px_sheet.jpg`, `ww2_015_thumb_D2_nowords_v01_168px_sheet.jpg`.

## Next

J6350: a non-producer 168 px check picks D1 or D2 (I built these, so I must not be the checker). Then J6351 does the direct single swap and records the UTC swap time.
