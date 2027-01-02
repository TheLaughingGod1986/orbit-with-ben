# J7877: WW2 039 U-505, independent check and film score of first cut v01

Checker: claudecode (did not build this cut; J7876 was built by gemini, J7875 picture review by gemini).
Cut: `07_Edit/J7876/first_cut_v01/u505_first_cut_v01.mp4` on the NAS, ww2 PR #939.
Tool-only sound and still-frame picture review. No listening and no motion viewing is claimed.

## Verdict: FIX (9/10, no 0, first-look must-pass fails)

| Check | Points | Evidence |
|---|---|---|
| Opening | 2 | Story starts 0.16 s; question asked 36.1 s; answer not given away |
| Question held | 2 | Captions-only reader: full question ("keep her afloat to tow her home") answered 867 s = 81.5% |
| Someone to follow | 1 | Lukosius carries 0:23-3:07, then Gallery/David/Trosino; partly |
| Planted and paid off | 2 | Four: booby trap → fuse-box cover; rudder jammed → hand steering; stern low → Abnaki headway; Lange's cheers → sickbay |
| Pictures | 2 | Independent scene-cut scan, 216 cuts, longest 11.2 s at 7:23.68 |
| **First look (must-pass)** | **FAIL** | 0-22.06 s are distant 16mm sea shots; U-505 a faint horizon sliver at 2-5 s, unreadable at 168 px. First readable U-505 = D03 at 22.08 s. Named: on-screen label from frame 0, spoken ~3.4 s |
| Loud enough (must-pass) | pass | `sfx_kit.py mix`: -15.4 LUFS, -1.3 dBTP |

Second opinion (fresh captions-and-title-only reader): 7/10. Its main note is that the Lange flashback at 3:55-4:56 stalls right after the new question at 3:47.

## Tool checks (independent reruns)
- The NAS master re-hashed to SHA-256 `3c5a124a01d0ea4da7640b9e134981a47e2f51aabb8b05a9cc41248c292b0e86`, matching the builder.
- `ffmpeg -xerror` decode of video+audio exits 0. 26,581 frames, 1063.24 s, h264 1080p25 + AAC + mov_text.
- Muxed captions: 233 cues, the same count as `captions_v01.srt`.
- Phone code: zxing-cpp decoded `https://www.youtube.com/@FieldOrderHistory?sub_confirmation=1` from master frames at 205, 210, 215, 1050 and 1060 s. Controls at 0 and 60 s gave no read. The code sits bottom-left. The subscribe line is spoken at 3:29-3:34, inside the 203-217 s window. The left side is clear (the S18 label is top-right).
- U-505 is on screen with a US flag from 0:44; no Nazi flag is visible in the opening frames checked (0, 2, 3, 5, 8, 10, 15, 22-46 s sheet).

## Exact fix (picture order only, no new narration)
1. Open on D03 (Pillsbury whaleboat approaching U-505, 4 June 1944), 0.00-7.35, with its label. Then M01c 7.35-14.71, M02 14.71-22.06 and M01d 22.06-29.07, keeping the label "U-505 — Atlantic Ocean, 4 June 1944" on M01d. D01 at 29.07-36.08 stays as it is.
2. Check D03 at full size for any Nazi flag or insignia (the first-30-second rule). Then confirm U-505 reads at 168 px by 0:03, and re-run label_check, repeat/hold and decode.
3. Optional, the Chief's call: a whole-sentence trim of the Lange flashback (3:55-4:56) down to the shrapnel and the three cheers, cut from the locked v03 take. The score does not depend on it.

Score row: `05_Analytics/scorecard/film_scores.json` WW2:039. `python3 scripts/film_score.py` → `WW2:039 9/10 fix first ... first look NO, loud enough`.
No awaits set, because the cut is not ready for Ben's watch. It goes back to the cut builder for fix round 1.
