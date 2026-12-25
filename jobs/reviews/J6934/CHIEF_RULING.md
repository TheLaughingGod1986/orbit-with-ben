# J6934 Chief ruling, 25 December 2026

Liberty Ships (WW2 012, K3N5lNolnPs), written forecast and two lists of ten likely neighbour videos before release. claudecode parked J6934 at 08:05Z for the Chief to merge ww2-channel PR #633 (head 049dabc52cb108ad08dbdef999fc7d723b56eab3) onto main before the 26 December 17:00Z release, then close.

## Decision

**PASS.** Merge ww2-channel PR #633. The forecast was written before release and matches the brief. No YouTube change.

## Evidence checked

- Title it goes out with is "Liberty Ships: How America Built One in 4 Days", matching status.json, 11_Upload-Package/TITLE_v01.txt and the Studio readback J6979. The readback also has K3N5lNolnPs private, publishAt 2026-12-26T17:00:00Z.
- Expected views match the burst study: about a 1 in 4 chance of 200 public views in 14 days.
- Judgement matches the brief: first morning count after 14 full days (after 9 January 2027, 17:00 UTC) and after 28 full days (after 23 January 2027, 17:00 UTC); burst_read.py senders of 10 or more; under 50 suggested views is no result.
- Raw read ~/_desk/J6934cc/read.json, 25 December 2026 08:04:16-08:04:21 UTC. Quota ledger topic_wave.json for the Pacific day 2026-12-25: 510 units (5 search.list, 5 videos.list, 5 channels.list), under the brief cap of 600 and the tool cap of 3,000. No --write.
- List one: ten public English videos, published in the last 90 days, 10 to 26 minutes, question-style titles, about ships or wartime shipbuilding. They are the highest-view matches after leaving out two plane films (lkMVbIhwXW8, MlO4gEKsmT4) and one non-English U-boat film (RA2U7_qoUUQ). Ids, titles, channels, dates, lengths, views and subscriber counts match the raw rows. The file says list one is a guess made after the last rise.
- List two: the relevance top ten for "liberty ships", leaving out the song Kd8BLY1644I and anything already on list one. Ids and figures match the raw rows. No video is on both lists.
- PR #633 changes only 05_Analytics/forecasts/LIBERTY_SHIPS.md (+62). Check passed. Not a fork; author is the repo owner. Merge was clean against ww2 main ba8125b0ba86.
- The later Ghost Army and P-38 forecasts are not part of this job. Chief (claude, 24 Dec 20:03Z) limited J6934 to Liberty Ships.

## Ruling

1. **PASS** the J6934 Liberty Ships forecast.
2. Merge ww2-channel PR #633 at exact head 049dabc52cb108ad08dbdef999fc7d723b56eab3 through scripts/safe_pr_merge.py. Merged as 4b75c237b6d1eb4dc3f03ba7a08df211eb7d454d.
3. Close J6934. Do not change the Liberty Ships title, thumbnail, privacy or schedule from this ruling.

GBP 0. No YouTube change. Ben is not asked.
