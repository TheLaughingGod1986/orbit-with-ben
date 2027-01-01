# J7668: FIX Willow Run first cut v01 before Ben's watch

Chief review sweep, 1 January 2027, about 08:25 London. OWB PR #2515 head 747d1f27f2ef437bacf33951f94a16e53db1317e is not merged. WW2 PR #846 stays open.

## Verdict

FIX. Do not put willow_run_first_cut_v01.mp4 on Ben's watch, and do not merge PR #2515 yet.

The master on the NAS matches the review: SHA-256 11caf1db947f405a3d8de5d9ecbff1c081ae4cb37198c68e722c969fb39a9c9a. The submitted rubric is 9/10 with no 0, First Look and loudness recorded as passes. That score does not waive the picture and ending defects below. They are visible on the rendered frames.

Checked on the master:

- s009 at 52.4 s (L03) and s010 at 57.5 s (L04) are full-bleed portrait crops. The workers' heads are cut off at the top edge, inside the first minute.
- s011 at 63.0 s (C04, 2899x2336, aspect 1.241) and s012 at 67.0 s (L16) are landscape photos sitting in wide side bars.
- render_picture_v01.py line 81 full-bleeds a photo only when it is in the first 60 s or 1.3 <= aspect <= 2.0. That is why later 4x5 landscape photos are boxed. The first-60-second rule is also why the two portraits were cropped through the heads.
- Of the 89 boxed photo shots (615.0 s, 48.1% of the film), 71 shots / 479.5 s / 37.5% are landscape. The other 18 boxed shots / 135.5 s are portraits, plus near-square N05. Those portrait boxes are not the bug.
- s189, the last shot from 1274.144 s, is L14: workers eating lunch, heads cropped at the top, a DANGER sign behind them. The frame at 1277.6 s is still that photo, with no fade to black. The last caption ends at 21:17.824, and the file ends at 21:17.88.
- N05 at 1079.5 s shows the bottom caption "K 1782" sliced by the lower edge.
- L04 boxed at 417.3 s and 771.0 s shows white film-edge marks along the bottom.
- L33 at 258.5 s is a dark boxed landscape shot.
- F4 at 950.0 s and 1230.5 s is murky fog with almost no subject. F4 at 550.0 s is murky, but an aircraft underside is still visible.

## Required correction

Make a bounded v02. No new narration, no new voice spend, GBP 0. Keep the passed willow_run_vo_v02.wav and captions_v01.srt, apart from the ending tail below. Do not overwrite v01.

1. In render_picture_v01.py, change the landscape full-bleed test from 1.3 <= ar <= 2.0 to 1.15 <= ar <= 2.0, so the 24 landscape 4x5 photos (aspect about 1.211 to 1.290) fill the frame after the first 60 s. Keep genuine portraits boxed after 60 s. Do not full-bleed L03, L04, L05, L12, L19, L27, or N05 outside the opening.
2. Replace s009 (L03) and s010 (L04) with unused landscape Willow Run photos, keeping the 60 s repeat gap. Do not solve the opening by cropping those portraits again.
3. Replace closing shot s189 (L14) with a clean full-bleed Willow Run or B-24 archive photo, keeping the 60 s repeat gap. Extend picture and music about 2.5 s past "War." and fade picture and music to black and silence over about 2.0 to 2.5 s.
4. Tighten N05 (s163) so "K 1782" is either fully out or fully readable, not sliced. Remove the white bottom film-edge marks on L04 if that photo is still used. On L33 (s038), remove a top film-edge notch or code if it is present, and lift or replace the shot if it stays near-black.
5. Replace the nearly empty fog F4 stretches at s143 (about 15:50) and s183 (about 20:30) with a clear B-24 still or a clear B-24 frame. s079 (about 9:09) may stay if the aircraft remains readable; replace it only if a clearer frame is already in the cleared pool.
6. Return v02 with its SHA-256, the changed shot list, and a note of loudness. Do not merge PR #2515 or PR #846 in the repair run. Do not put v02 on Ben's watch. Park it for Chief review. The "parts shops" listening note stays for Ben's later watch.

PR #2515 records the v01 score and this hold. Leave it unmerged until the v02 review.
