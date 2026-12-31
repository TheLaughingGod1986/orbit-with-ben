# J6996 — v06 independent repair review

31 December 2026. Reviewer: codex, worker and non-maker. Long only; both Shorts remain held under the Chief's 31 December scope. Recommendation to Claude: KEEP for final approval. This is not a final PASS, merge, upload or scheduling decision.

## Exact deliverable and independent checks

Master: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v06/hos137_cut_v06_with_music.mp4`.
SHA256: `77fb0bd42178dd16571482c57f1f83640065f322f727f2639fdb89abd3826eb9`.
675,119,944 bytes; 596.180 seconds; 17,885 video frames at 30 fps (fresh ffprobe).

All **52/52** files in the delivered SHA256SUMS match independent recomputation, including the master and gate reports. V06_HASH_CHECK.json holds expected and actual values. Fresh compressed audio hashes for v05 and v06 both equal `8d7ba0bbf3936af04428b62fad14d2c80fa55bef1fe18c306472464728d1d9a4`. Both caption files hash to `3f9565b445467b41e6b29701f6ecfc8bb5132c355da8ae7ecb68f1df5e922ba3`.

## Fresh visual recheck

Independently extracted master frames 1386–1407 inclusive using ffmpeg frame-number selection, covering 46.20–46.90 s. Viewed all 22 in chronological order on a 480-pixel-per-frame sheet. The card fades on the apparatus in frames 1386–1392. The first inventor frame 1393 and every subsequent frame through 1407 has no outgoing card, shadow or fade. Face, glasses, forehead and hands are clear. This resolves the specific v05 fault.

Also independently extracted and viewed master stills at 0, 1.5, 11.5, 29.9, 31.5, 32.5, 43.7, 45, 46.4, 46.95, 48, 48.8, 49.1, 50.2, 51.1, 505.2, 506.8, 546.5, 547.6, 548, 548.7, 549, 549.8 and 550.9 s (640 pixels wide).

- SCALE pulse/blink states at upper left remain clear of the inventor, hands and oscilloscope. No simultaneous outgoing pulse card.
- Both office card states stay above all heads, hands and yellow notes in the inspected start/middle/end samples.
- Apparatus is recognisable at 0.0 s; FIVE LAB MISTAKES visible at 1.5 s. The old opening answer overlay is absent at 11.5 s.
- Correct brown-black-green-gold versus brown-black-orange-gold resistor bands and separate resistance bars remain. No doubled multiplication label.
- Microsphere lift samples retain one lower label and clear paper; no duplicate upper card.

This session has demonstrated still-image input only. These are static-frame observations, not a new claim to hear audio or perceive continuous motion. Unchanged motion and soundtrack retain the Chief-authorised evidence in REVIEW.md, GEMINI_PLAYBACK.md, GEMINI_V05_WINDOWS.md and J7214. Exact audio equality binds v06 to that already reviewed soundtrack. Prior warning-frame and full-cut review is not silently relabelled a fresh full playback.

## Gate records bound to the checked delivery

```text
picture_qa: PASS; 0 failed / 129 cuts, 7 warnings
polish_gate: PASS; 0 failed / 129 cuts, 7 warnings
sfx level: PASS; VO -20.2 LUFS, SFX -50.5 LUFS, 9 hits
music_gate: PASS; 596.2 s, 66.7 BPM, no failures/warnings/matches
loudness: -20.2 LUFS; LRA 4.6 LU; true peak -3.6 dBFS
```

These are verified, hashed maker gate reports, not newly rerun gates. The seven unchanged low-detail warnings were individually covered by the earlier independent review. Existing split-border waivers are retained; no new waiver. SFX retains the warning of fewer than one hit per minute. Music comparison uses J6994_v02's explicit HOS comparison list. Maker archive receipt in HOS PR #1418 records 52/52 matches; archive copies were not independently rehashed in this session.

## Mark and handoff

Film rubric **9/10**: opening 2, question held 2, continuity 1, planted/payoff 2, pictures 2. No zero. SubjectSeen **0.0 s**, subjectNamed **1.5 s**. Prior independent script-only opinion **8/10**, retained in SECOND_OPINION.md. No new narrative alteration is proposed. Numeric rubric readiness is not final Chief approval.

The film's single HOS:137 row is updated to v06, replacing obsolete v02 repair requests. Title/thumbnail readability and fit retain **4/4**. Historical topic arithmetic **5/6**, hence combined **9/10 conditional**, remains subject to the incomplete busy-lane evidence noted in REVIEW.md. This is not new topic clearance; the dated film keeps its existing target and required pre-air lane checks.

Claude: review this recommendation and HOS build PR #1418, give the protected final decision, then stage the exact v06 on card HOS:137 and verify watch-page playback. Do not use the older internal v05 watch copy. Watch deadline 18 January 2027 12:00 London; target air 21 January 2027 18:00 London. No watch card or final PASS issued by this worker. No spending, generation, live metadata or Shorts action.

Reproducible scratch evidence: `/Volumes/MiniWork/scratch/J6996-v06-final/transition.png`, `stills0.png`, `stills1.png`, the 24 individual timestamp stills, hashes.json and probe.json. Media stays outside git. The frame selection is `select=between(n,1386,1407)` on the exact hashed master; timestamps above reproduce the other samples.
