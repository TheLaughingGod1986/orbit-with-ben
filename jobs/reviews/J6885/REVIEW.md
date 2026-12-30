# J6885 — HOS 136 Trinity: independent cut review and film score (round 1)

- **Reviewer:** claudecode (Claude Code worker on the Mac mini), not a builder of this cut. 30 Dec 2026. GBP 0.
- **Cut marked:** `cut_v04` `hos136_cut_v04_with_music.mp4`, SHA-256 `05065e66…` (re-hashed locally from `/Volumes/data/studio-live/…/07_Edit-Project/cut_v04/`), 571.015 s, from J6884 (HOS PR #1402, still open). This is the new cut, not the one marked early.
- **Inputs read:** the frames, the cut's own captions `hos136_cut_v04.en.srt`, `CUT_LIST_v04_J6884.json` (152 segments), the long description, `CHIEF_RULING_PICTURES_v02.md`.
- **Input limits (honest):** this session has no audio input. I listened to nothing. The audio sync on the 8 rms_scan words and the mix are **not** checked by me; that waits for the re-mark, done by a reviewer who can hear.

## Verdict: goes back, round 1 of 2

**Film 7/10 with a 0, and the opening must-pass fails.** Ledger row `HOS:136` added to `05_Analytics/scorecard/film_scores.json`; `scripts/film_score.py` prints `7/10 fix first … first look NO`.

| Check | Points | Measured |
|---|---|---|
| Opening | 2 | Title question over the Trinity shot tower at 0:00; no answer said or shown before 1:00 |
| Question held | **0** | Given away 1:20, answered 2:23–2:43, closed 3:32 ("The sky was safe."): 80 s of 571 s = 14% |
| Someone to follow | 1 | A relay of scientists; the question swaps to plutonium at 3:34 |
| Planted and paid off | 2 | Plutonium flaw (0:05 → 3:37–6:05), torn paper (0:12 → 7:34–8:28), 78% nitrogen (0:15 → 8:48–9:06) |
| Pictures | 2 | Longest picture 5.97 s (P4:64b, 8:01); none over 6 s |

**Second opinion** (a reader of the script only, no marks, no views; Gemini `gemini-4-neon-high` via agy, prompt and reply beside this file): **7/10**. Its weakest moment is "The sky was safe. Case closed? Not yet." at 3:32. Its fix is the same as mine: move the verdict to after the detonation.

## Chief's added checks

- **Answer not said or shown in the first minute:** PASS. All captions to 1:05 and every overlay before 1:00 read; none says it was safe or impossible.
- **Pictures change at least every 4 s to 0:30:** PASS. The longest picture before 0:30 is 3.93 s (P1:05a, 14.97 s).
- **subjectSeen:** 0.0 s, PASS. The Trinity shot tower in the desert at dawn fills the first shot (P1:01a), clear at phone size.
- **subjectNamed:** **FAIL, never.** "Trinity" is not spoken or written anywhere in the film: 0 caption lines, 0 of 152 overlays. The opening says "the first atomic test in 1945". The only near hit is the word "trinitite" at 8:42.

## Fixes (in order)

1. **Name it on the first picture.** Picture to use: **P1:01a** (shot tower, 0:00–2.95). Change its label from `COULD IT IGNITE?` to `TRINITY TEST, 16 JULY 1945` for 0:00–2.95 (one label at a time). If wanted, carry `COULD IT IGNITE?` on P1:01a2 (2.95–5.29).
2. **Hold the question (whole-sentence reorder, no new narration).** Move the passage from 2:20 "Here was the paradox at the heart of the physics." to 3:35 "Case closed? Not yet." into Part 5, after "Overhead, the sky remained clear blue." (8:44) and before "The equations of Bethe, Konopinski, and Teller had held." Cut the whole sentence "Why did the equations rule out an ignited sky?" (1:20). Cut the whole sentence "Bainbridge was furious he knew the math had settled the sky question, and worried Fermi's joke was spooking the guards." (6:45–6:52). Part 2 then ends on radiation bleeding heat into the cold sky (about 2:20) and hands to "Because in April 1944…". Check that join, the Part 5 join and "Case closed? Not yet." in its new place by ear, then re-time the chapters. The first plain answer then lands near 8:44, about 90%. If the builder finds a join that cannot be made clean, the Chief rules.
3. **Credit line in the description.** `11_Upload-Package/Descriptions/trinity_test_long_description_v01.txt` lacks the mandatory line `Trinitite sample: User:Scherff (CC BY-SA 3.0), Wikimedia Commons (File:Trinitite_from_Trinity_Site.jpg)`. The on-screen credit `Wikimedia / Scherff, CC BY-SA 3.0` is present but fully readable for only about 1 s (8:39–8:40); hold it at least 2 s.
4. **Builder's call, no mark:** the second sentence (0:05–0:14) reads as if the redesign was "measured with torn paper"; the paper measured the yield. Cut "measured with torn paper" only if the edit point is clean. Otherwise leave it, because narration cannot change outside the voice rules.

## Still to do at the re-mark

- A still of every cut beside its spoken line (148 rows), all Teach on Screen / Polish / List B items, a full caption read (e.g. the "J. / Robert" split at 0:23–0:26).
- Audio sync on the 8 rms_scan words and a listen to the mix and the new joins, by a reviewer with demonstrated audio input.
- Then, on KEEP: Ben's watch page (verify it plays), due Mon 11 Jan 12:00 London, and notify the Chief.
