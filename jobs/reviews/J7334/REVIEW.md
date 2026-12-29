# J7334: independent review of HOS 011 J4644 candidate (partial: stills only)

Claude Code (claudecode), 29 Dec 2026. Builder: codex. I did not build any part of this film.

Candidate reviewed: studio-live `011_Surgery-Before-Anaesthesia/07_Edit-Project/J4644_assembly_v01/master_v01/hos011_master_v01_CANDIDATE.mp4`,
SHA-256 `12c2494d7339ccd0b2f25338eab72f55f423774ac887baafeb925271d3fb6adc`. I hashed it again this run and it matches SAFETY_COPY_MEDIA_v03.json.
Gate files read: local branch `codex/J4644-final-assembly` @ f90bf150, `sound_v03_checks/` (sfx_level 0, picture_qa 1, polish_gate 1, music_gate 0, check_all 0) and `/Volumes/MiniWork/scratch/J4644-sound-v03/cuts.json` (89 rows).
The gate's "cut N" is 0-based; the cuts.json row numbers below are 1-based.

**Input I had:** still frames only. I pulled frames from the candidate with ffmpeg and looked at each one. I did not listen to any audio and did not watch motion.
So this review gives **no** sound-fit, SFX-audibility, score-tempo, motion or film score. That part is parked on a capability hold (see the end).

## Verdict: NOT READY. Three picture fixes are needed before the gates can pass

| # | Row (cuts.json) | Gate flag | Frame evidence | Ruling |
|---|---|---|---|---|
| 1 | 13 P1:12 (P1_09b) | gutter 0.87 at 65.07 | Framed Paré woodcut; caption "Paré instruments, Wellcome / CC BY 4.0" sits on the brown band under it | False positive: the gap is the house credit band, not a split panel. OK |
| 2 | 28 P2:09b_arch_long_1849 (152.23–159.20) | gutter 0.87 at 155.72 | Journal page framed. Credit "Long, Southern Med. & Surg. J. (Dec 1849)" shows at 152.6, 153.6 and 158.0. At 155.72 the label "7 years later" takes the credit slot | False positive. OK. Note: the credit leaves the screen while the label shows; total credit time is still over 3.5 s |
| 3 | 37 P3:05b (204.77–212.77) | vertical gutter 0.588 at 208.77 | Inhaler photo on the left, line diagram + "ETHER" on the right; credit "Morton inhaler replica, Wellcome / CC BY 4.0" at 205.8/207/211 | Intended two-part composition (accepted row). False positive. OK |
| 4 | 48 P4:03a_arch_letheon_patent (271.93–276.67) | gutter 0.85 at 274.3 | 273.0: patent page 1, framed left of centre, with credit "US Patent No. 4,848 (12 Nov 1846), NLM / USPTO". 276.0: page 2, **smaller and moved right**, credit gone, label "PATENT". 274.3: the two dense text pages are dissolved over each other at different sizes and positions, so neither can be read | **FIX.** Real failure, not the gutter. Use a hard cut or a dissolve with matching geometry (same frame box and position for both pages), and keep the credit on page 2 or keep it on until the cut. Narration and row timing stay the same |
| 5 | 52 P4:04c_cg_anesthesia_etymology (295.27–300.57) | low detail + near-black at 297.92 | Gold arc + "ANAESTHESIA", then "Without feeling", on the house brown. Content is on screen for the whole row (no frame with only background: max-luma scan finds none) | Intended house card. Background mean 36.9 is the house brown. OK |
| 6 | 58 P4:08a (Moulton monument) | gutter 0.898 at 332.05 | Framed sepia photo; credit "Ether Monument, Boston Public Garden, John S. Moulton, c.1865-90. NYPL / Public domain" | False positive. OK |
| 7 | 59 P4:08b_arch_ether_monument (labelfix) | seams 0.876/0.889, gutter 0.898 at 338.22 | Framed colour close-up; credit "Ether Monument (1868), Boston Public Garden / CC0". The top edge of the frame **cuts the seated figure off at the neck** | Gutter/seam: false positive (credit band). **FIX (crop):** move the crop up so the head is in frame, or change to a crop that is deliberately detail-only. A headless monument figure looks like a framing mistake |
| 8 | 67 P5:04a (Board, Liston operating) | gutter 0.919 at 384.65 | Framed engraving; credit "E. Board, Liston Operating (1846), Wellcome / CC BY 4.0" | False positive. OK |
| 9 | 71 P5:06a_arch_simpson_1847 | gutter 0.919 at 409.72 | Framed title page; credit "Simpson, Account of a New Anaesthetic Agent (1847)". ARCHIVE_COMPOSITES_v09 lists it as public domain (NLM 66950610R), with exactly this approved credit | False positive. The credit matches the rights record. OK |
| 10 | 77 P5:09b_cg_safety_stadium (444.57–451.83) | low detail + near-black at 448.2 | Max-luma scan: **only background (no drawing or words) for 444.57–446.70 (2.13 s) and 448.27–450.23 (1.97 s)**. That is 4.1 s of empty brown in a 7.27 s row. "1 in 100,000" shows only around 447; the "90,000 people" rings draw from about 450 | **FIX.** Real failure: dead picture. Keep the words on screen from the start of the row. Hold "1 in 100,000" until the rings come in, or start the ring drawing earlier. The source is the frame-repair copy `J4644-frame-repairs-v02/stadium/P5_09b_cg_safety_stadium.mp4`. The original free_graphics_v03 file also opens blank (frame at 20% has nothing on it) |
| 11 | 81 P5:12a_cg_anesthetist_monitor (472.90–477.27) | near-black at 475.08 | Gold balance scale from 473; the label "Just asleep enough" appears by 475–477. No background-only frames | Intended house card. OK. Note: the row name says "monitor" but the picture is a scale. Content and VO match need a motion/sound watch |
| 12 | 87 P5:16a (510.27–514.27) | low detail + near-black at 512.27 | "A gas" / "A bag" / "A globe" drawings in turn. Background only for 510.27–510.93 (0.67 s) at the row start, then 0.2 s and 0.3 s gaps between items | Mostly intended. **Minor FIX recommended:** start "A gas" at the cut, not 0.67 s after it. The short gaps between items are fine |
| 13 | 89 P5:17_cream_end_card (518.80–521.37) | near-black at 520.08 | "History of Science / DISCOVERY. WONDER. PROOF." on house brown, fading to black at the end | Intended end card. OK. The name "cream" is wrong only in the filename. The card is brown, which matches the house cards |

Count: 3 FIX (rows 48, 59, 77), 1 minor FIX (row 87), 9 false positives decided one by one with the evidence above. No blanket waiver.
The two gates pass only once these are fixed. A Chief ruling is needed to record the 9 false positives as `reviewed_ok` in the gate.

### Other observations (stills)
- **House brown background banding:** a column scan at 448.2 shows the background luma cycling 33.3–38.6 about every 360 px, so there are about three horizontal stripes on every brown card (visible in all five dark-card frames). If this is a deliberate paper texture, it is fine. If not, it is banding from the 8-bit encode. Check it on the watch. Not a gate failure.
- **Title milestone:** HOS studio/RULES.md, line 92: "Part 01 still has no chapter card, no intro and no title card". The title question is spoken by 0:08. So the missing burned-in title is **correct**. Nothing is missing, and there is no new wording to invent. In the 0–8 s frames, the answer image is the operating-theatre audience (0–3 s), then the map journey with "the gas", "country doctor" and "the demonstration" (4–7 s).
- **Rights credits:** every archive row I sampled carries a credit that matches its rights record. Rows 28 and 48 lose the credit while a label is on screen (see rows 2 and 4 above). That is fine for row 28 and part of the fix for row 48. I did not check every one of the 89 rows' credits against ARCHIVE_COMPOSITES. Only the flagged rows and their neighbours.
- **Combined cues:** not checked. They need sound (SFX_CUES_v01 against the picture).

## Not done (capability)
- Listening: sparse SFX (gate counts 4 detected hits against 24 scheduled), score fit, and the 109 BPM measured against the 58–76 BPM brief.
- Motion: dissolves, draw-on timing, whether the "monitor" scale fits the VO.
- Both scores: topic/title/thumbnail and film. The thumbnails are still unresolved according to HANDOFF_v03.
These need a reviewer with demonstrated audio and moving-video input (for example the Gemini audio route via agy). That reviewer must not be codex, the builder.

## For J4644 (builder)
1. Row 48 P4:03a: geometry-matched transition between the two patent pages, or a hard cut. Keep the credit on screen.
2. Row 59 P4:08b: reframe the crop so the head is in frame.
3. Row 77 P5:09b: remove the 4.1 s of empty brown.
4. Row 87 P5:16a: remove the 0.67 s blank at the start.
Keep the narration, the 89-row mapping and the row timings. Then rerun picture_qa + polish_gate and send the new candidate for listening/motion review.
