# J5719 — HOS 011: four accepted starts, video-prep (producer: claudecode)

Producer record for the elected Chief and independent reviewer (Codex). **Not spend authority. No video call, no Create, no reservation, no generation, no public change.**

## What was checked (13 Dec 2026, UTC)

- **Start hashes.** I re-hashed all four accepted NAS PNGs (P2:10a, P4:02b, P4:03b, P4:04b): 4/4 match `J5713/STILL_DECISIONS.json`, and all are 1376x768 (`evidence/START_HASHES.json`). The v02 manifest sha256 `fa1d4a7f…` matches J5713.
- **Crop recipe.** Flow's uploader sends the file unchanged and records no crop, so I propose a recorded pre-crop. Box (8,1,1368,766) gives exactly 1360x765 (16:9) with no resize, padding or stretch. It removes 8 px from the left and right, 1 px from the top and 2 px from the bottom. I looked at a contact sheet of the four crops: all hero content is intact (bottle and road, bottle and sealed paper, both surgeons and the bottle, nib and inkstand). The derived hashes are in `evidence/CROP_RECIPE.json`. The commission re-derives each crop and must match these hashes. The originals were not touched.
- **v02 source windows are unchanged.** P2:10a 173.13–175.66 (2.53 s), P4:02b 281.36–285.86 (4.50 s), P4:03b 290.58–297.50 (6.92 s), P4:04b 304.80–309.20 (4.40 s). Each uses [0, d] of an 8 s / 192-frame take, so coverage is OK.
- **Live Flow read under the shared writer lock, 06:16:29–06:16:41Z** (`evidence/FLOW_READ_2026-12-13T0616Z.json`, script `evidence/flow_read.py`):
  - Account: Ultra true, balance 10,050 at the start and the end, pending false, liability 0.
  - Active reservations: HOS013_PASS1 6,600, RETAKE1 800, RETAKE2 200, ROW63_T8 24 (7,624 in total); 80 inactive.
  - Settings shown: Veo 3.1 - Lite, Video, Frames, 16:9, 8s, x1, and a pill reading "Video · 720p · 8s".
  - Displayed price: "Generating will use 5 credits".
  - Create clicks 0, reservations written 0, ledger unchanged.

## Caps (proposed)

- Each row: Veo 3.1 - Lite, one take at 5 credits.
- This batch: 20 credits in total.
- Headroom: 10,050 − 0 liability − 7,624 reserved = 2,426, so the batch fits.
- All-32 ceiling: these 20 credits plus the other 28 rows' v02 caps (330 = 325 base + 5 for P4:09a option B) come to exactly 350. That is never more than 350, and this batch is part of the 350, not extra.

## Prompts: a decision for review

v02 has a still brief for each row but no corrected video prompt, and the v01 video prompts (`PICTURE_PLAN_v03.json`, hashes in `HYBRID_SCOPE_v02_J4959.json`) carry the defects that v02 removed:
- P4:03b "waft the vapour" breaks the clear-air rule.
- P4:04b asks for a "freshly written letter".
- P4:02b says "parchment deed".

The manifest therefore proposes, for each row: the v02 still brief verbatim, then "Continuous natural motion from the supplied start frame. Camera: <the v01 camera move>." The v01 camera moves are pan-right for P2:10a and push-in for the other three. Exact text and hashes are in `EXECUTION_MANIFEST.json`. The reviewer should accept or correct this text before commissioning.

## Execution guards for the later commission

These are listed in the manifest:
- An explicit Chief commission naming this manifest, plus a reservation of 20 credits before the first Create.
- Before every Create, under the lock: Ultra, live balance, no pending charge, headroom against all active reservations, and the exact model, x1, 8s, 720p, 16:9, Frames and "5 credits" line. Any other price stops the batch.
- The upload file's hash must match before it is attached.
- One attempt per row, no retries.
- Versioned NAS outputs with sha256.
- No stretch, loop, freeze or timing shift.
- Independent review of motion before the clips are used.

## Unchanged

Originals, v02 windows, locked narration, J5668 incomplete, the six opening rows (J5663/J5678), J5669, J4643/J4644 and Ben's watch. No moving-video or audio perception is claimed.
