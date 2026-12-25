# J7050 Chief ruling, 25 December 2026

WW2 013 Ghost Army: cut v04 without the two unsourced shell lines. claudecode marked J7050 done at 01:34Z and left ww2 PR #626 (head 8171bff9139a31bbc1c2f52d36c3dea7fc3edb33) and orbit-with-ben PR #2288 (head b6d83f64e7f1a087cc7030a0dd13510e2a15020e) for the Chief to merge.

## Decision

**PASS.** Both PRs merged. Ben's existing watch of card WW2:013 v04 stays as it is. No upload.

## Evidence

- Neither PR is a fork. Author and head repository owner are TheLaughingGod1986. ww2 PR #626 check passed. orbit-with-ben PR #2288 Rules check passed; Studio core check was skipped. Ledger diff is four added lines, two ElevenLabs takes of 130 characters each, remaining before 21,508 and 21,448, above the 10,000 reserve. No new spend from this review.
- NAS ghost_army_v04.mp4 sha256 d2010c66ea3a2ac8e977f2b834c2ccd543acc9f78ca7daa4fe3acf6848bf9bb1 matches the receipt. 27,263 frames, 1,135.958 s, full decode clean, -15.6 LUFS, LRA 4.1, true peak -1.1 dBFS. Receipt status is technical checks only, not an approval of the picture gates.
- Transcript at the Brest edit reads the brief's line: "Over three nights, their fake gun flashes drew some 20 to 25 German shells. The real battalion behind them took none." Captions v04 carry the same words, 09:19.850 to 09:28.650. The Viersen caption runs from "squarely inside the dummy staging area." to "On the night of the twenty-third". The removed sentences about shells on rubber tanks are not in the v04 captions.
- Joins are silent. Pauses 0.75 / 0.63 / 0.95 s. Level steps 3.9 / 3.2 / 6.7 dB. The 6.7 dB Viersen step is inside the film's own pause range (median 2.1, p95 5.9, max 8.4) and is for Ben's ear at about 15:14, not a recut.
- Frames from the NAS master: 9:16 and 9:22 are "Bomb damage · Brest, September 1944"; 9:26 is "US howitzers · near Carentan, France"; 9:30 and 9:34 are the Anzio rubber decoy, after the new line ends, and the decoy is not shown being hit. No picture under the new line shows shells hitting rubber tanks. No hold over 12 seconds.
- PACKAGE_MANIFEST_v04.json: masterVersion v04, uploadAuthorized false, benApprovalV04 pending on card WW2:013. Description chapters 09:38, 12:46, 16:03. Studio finish plan records the v04 card at 16:03 and the end screen 18:35.958 to 18:55.958.
- Gates compared with v02: no new polish or picture_qa finding. polish_gate still FAIL on the same 10 diagram seams and 6 warnings. picture_qa 28 failed / 91 warn against v02's 30 / 91. The two fewer are removed shots. This PASS is of the v04 records and the two line changes, not a picture-gate PASS.
- v03 watch copy was not retired. The retire tool would delete other copies first, and the store is 6.24 GB, under the 7 GB limit. Leave it. Do not delete.
- safe_pr_merge.py dry runs OK, then --push. ww2 merge 847501a6fbadf46421993e0056e618da3441090a, MERGED 01:47:52Z. orbit-with-ben merge ad938d5f245b39f8c9b5bcbe68087ee57c3f6df6, MERGED 01:47:56Z.

## Ruling

1. J7050 PASS. ww2 PR #626 and orbit-with-ben PR #2288 are merged. J7050 is already done; do not reopen it.
2. Leave card WW2:013 on J7027 at v04 for Ben's watch, due 27 Dec 17:00 London. Do not ask him the shells question again.
3. Do not retire the v03 watch copy by deleting other watch copies. Do not upload. uploadAuthorized stays false. J6780 uploads later.
4. Do not hand-publish the board. No force-push. GBP 0.
