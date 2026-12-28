# J7269 — WW2 028 ball turret v03 opening: independent check

Checked by claudecode on 28 Dec 2026. Built by codex in J7268, so this check is independent. Spend GBP 0. YouTube not touched.

File checked: NAS `07_Edit/J7268-cut-v03/ball_turret_cut_v03.mp4`, sha256 `ab784f829fb463867ba1335c44a1d3411b4283c3a34b12d624a5704e76152404`. That matches DELIVERY_v03.json.
Compared with v02 `J7182-cut-v02/ball_turret_cut_v02.mp4`, sha256 `cd0f4774…bd904`. That is the cut Ben passed, and the copy that is scheduled.

## 1. Sound and later frames match v02 (my own reads, not the builder's records)
- Audio stream copy, md5: v02 `d3c8bdcb…59c77b4` and v03 `d3c8bdcb…59c77b4`. They are identical.
- Subtitle stream copy, md5: both `9c48ff23…f908222`. The SRT files are byte-identical.
- Decoded video framemd5, both files in full: 18,842 frames each. Frames 0–190 (0–7.958 s) differ, as intended. All 18,651 frames from frame 191 (7.958 s) to the end are identical. No other frame differs.

## 2. First look (frames read at 480 px wide, about phone size)
- **subjectSeen 0.0 s.** Frame 0 shows T/Sgt Robert Dawson kneeling at the open ball turret under a B-17. The turret fills the left half of the frame, and it stays on screen to 3.33 s.
- **subjectNamed 0.0 s.** "BALL TURRET" title is written on screen from frame 0 and is readable at 480 px. The narrator does not say "ball turret" in the first 10 s ("The third of January, 1943." / "Twenty thousand feet over St Nazaire…" / "Under the belly of an American bomber…"). The written title meets the README rule ("spoken or written").
- 3.33–7.96 s: the St Nazaire aerial (N19203) with the label "St Nazaire raid, 1943", over "Twenty thousand feet over St Nazaire". This is the original v02 shot, now shorter.
- From 7.96 s: the unchanged v02 shot, labelled "B-17 ball turret" (N12594).

## 3. Labels, dates and fit to the words
- New credit: "T/Sgt Robert Dawson at a B-17 ball turret". NARA naId 204843552 is titled "T/Sgt. Robert M. Dawson, ball turret gunner on a Flying Fortress, takes barrel out after flight. (U.S. Air Force Number 51240AC)", place England. The label is true. The harvest records J7129 KEEP and US federal public domain, and the source sha256 matches DELIVERY (`11d56aa3…`).
- Fit: the picture is a ball turret gunner at his turret under the opening line. It does not claim to be Magee or St Nazaire, and the credit says who it is.
- Sharpness at full size (1080p crop at 1.5 s): grain and face detail are crisp. The source is downscaled (0.497), not enlarged. The changed-shot polish WARN "low detail" on N06315 is relative to the other changed shot only. It is not a visible fault.
- Caption clearance: the credit bar sits at about 78% of the height, lower left. The title is top right. Both are clear of the bottom caption band in the frames I read.

## 4. Gates, within the Chief's 28 Dec 00:50Z scope
- Changed holds: 3.33 s and 4.63 s, both under 12 s.
- N06315 next use is at 203.6 s, so the gap is over 60 s. It is used 3 times, which is within the brief's 4. The raw picture_qa FAIL "reuse 3 (limit 2)" is the OWB checker default, and this brief overrides it.
- N19203 next use is at 192.6 s.
- Raw picture_qa FAIL CODE_M1 "vertical gutter at 0.124" at 1:10 was already in v02 (PICTURE_QA_v03_RAW for J7182, row 11). It is inherited, not new.
- The four low-detail WARNs (2:19, 3:32, 3:49, 7:40) are in unchanged stretches, the same as v02.
- Changed-shot polish exit 0.

## Not claimed
No listening and no moving-picture review. This session has no audio or video input. The 1.2% push and the two joins (3.33 s, 7.96 s) were judged from stills and hashes only. Ben's watch of the first 30 seconds covers how they move.

## Verdict for the Chief
No miss against the four brief checks. Film score row WW2:028 is updated to cut v03 with subjectSeen 0 and subjectNamed 0, and film_score.py now reads 10/10, ready, first look yes. The job is set to awaits for Ben's watch of 0:00–0:30, with an answer by 3 January 12:00 London. With no OK, the scheduled v02 airs.
