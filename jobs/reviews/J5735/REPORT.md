# J5735 — HOS 011: four newly accepted starts, video prep (producer: claudecode)

Records for the elected Chief. **Not spend authority. No video call, no Create, no reservation, no generation (free or paid), no public change.** Separate from the J5719/J5722 original four (P2:10a, P4:02b, P4:03b, P4:04b, produced by J5724); this does not amend or expand that commission.

## Rows (from J5718 STILL_DECISIONS.json, PR1956, ACCEPT_START)

P3:10a, P4:07a, P4:07b, P5:09a. The four FIX rows (P4:08a, P4:09a, P5:07b, P5:15a) are excluded and stay with J5734.

## What was checked (13 Dec 2026, UTC)

- **Start hashes.** I re-hashed all four NAS PNGs in `J5718_corrected_starts_v02/`: 4/4 match STILL_DECISIONS.json, all 1376x768 (`evidence/START_HASHES.json`).
- **Crop, no stretch.** Same recorded pre-crop as J5719/J5722: box (8,1,1368,766) gives exactly 1360x765 (16:9), with no resize, padding or stretch. It removes 8 px from the left and right, 1 px from the top and 2 px from the bottom. I checked a contact sheet: the mail pouch, journals and porthole; the testimony volumes, ribbon bundle and broadsheets; the gavel, purse and bills; and the vaporisers and three-tube flowmeter are all intact. Derived hashes are in `evidence/CROP_RECIPE.json`. The commission must re-derive each crop and match these hashes. The originals were not touched.
- **v02 source windows are unchanged** (from `ROW_MANIFEST_v02_7e21ac2.json`, sha `fa1d4a7f…`):
  - P3:10a 263.97–271.88 (7.91 s, needs 190 frames)
  - P4:07a 333.90–339.25 (5.35 s, 129 frames)
  - P4:07b 339.25–342.44 (3.19 s, 77 frames)
  - P5:09a 451.80–458.50 (6.70 s, 161 frames)
  
  Each row uses [0, d] of one 8 s take. J5724's Lite takes had 192 native frames. **P3:10a is the tight one: 190 of 192.** The commission must read the real frame count. If it is short, there is no stretch or freeze; the row goes back to the Chief.
- **P5:09a Today alignment dependency.** Final alignment to the narration's Today passage stays with J5678. Prep uses the unchanged v02 window. If J5678 moves the passage, the offset is re-derived from the same take with no stretch, and any shortfall goes back to the Chief. This is not a circular wait.
- **Live Flow read under the shared writer lock, 07:22:17–07:22:26Z** (`evidence/FLOW_READ_2026-12-13T0722Z.json`, script `evidence/flow_read.py`, copied from J5719):
  - Account: Ultra true, balance 10,030 at the start and the end, pending false, liability 0.
  - Active reservations: HOS013_PASS1 6,600, RETAKE1 800, RETAKE2 200, ROW63_T8 24 (7,624 in total); 81 inactive.
  - Settings shown: Veo 3.1 - Lite, Video, Frames, 16:9, 8s, x1, and the pill "Video · 720p · 8s".
  - Displayed price: "Generating will use 5 credits".
  - Create clicks 0, reservations written 0, ledger unchanged.

## Caps (proposed)

- Each row: Veo 3.1 - Lite, x1, one take at 5 credits, no retake. This batch: **20 credits**, GBP 0.
- Headroom: 10,030 − 0 − 7,624 = 2,406, so the batch fits.
- All-32 ceiling of 350 (a candidate ceiling, not authority):
  - Prior allocation: J5722 commissioned 20 credits; J5724 spent exactly 20 (10,050 → 10,030), and its reservation was released.
  - The remaining uncommissioned amount was 330. This batch would take 20 of it, leaving 310 for the other 24 rows (their v02 caps, including P4:09a option B).
  - Total: 20 + 20 + 310 = 350, never more.

## Prompts: for review

The prompts follow the J5722 COMMISSION template:
- the J5718 start brief that produced each accepted still, without the J5662 edit clause;
- then "Continuous natural motion from the supplied start frame. Camera: <v01 camera>.";
- then J5722's continuity lines.

The v01 cameras are pan-right (P3:10a, P4:07a), pull-back (P4:07b) and push-in (P5:09a). The v01 prompts are not used word for word because they reintroduce the defects v02 removed: dated and printed papers, unpaid legal bills, and flowmeters "calibrated to fractions". The exact text and hashes are in `EXECUTION_MANIFEST.json`.

## Execution guards for a later commission

These are listed in the manifest. In short:
- A new reservation id (not HOS011_J5722_FOUR_STARTS), with cap 20, taken before the first Create.
- Before every Create, under the lock: Ultra, live balance, no pending charge, headroom, the exact settings and the exact "5 credits" line.
- The crop hash must match before upload.
- One attempt per row; each debit must be exactly 5.
- The native frame count is read from the file, not assumed.
- Versioned NAS output with sha256; no stretch, loop or freeze.
- Independent motion-capable review before the clips are used.

## Unchanged

Narration, originals, v02 windows, J5668 incomplete, J5669, the six opening rows (J5663/J5678), J4643/J4644 and Ben's watch. The J5718 FIX rows stay held on J5734. I claim no moving-video or audio perception.
