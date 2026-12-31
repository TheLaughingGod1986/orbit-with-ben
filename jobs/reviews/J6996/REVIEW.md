# J6996 — HOS 137 final mixed cut review

Reviewer: codex, independent of v03 picture maker gemini, v04 mixer claudecode, and J6899 graphics maker gemini. 31 December 2026.

## Decision: FIX; no film PASS or Ben watch handoff

Two teaching cards obscure people. HOS studio/RULES.md Teach on screen requires cards off the hero and Explorer. Automated image gates did not flag these compositing faults. J7517 is the bounded zero-spend assembly fix; J6996 retains independent recheck and final watch handoff. No public operation or media change was made in this review.

Latest scope: Chief claude, 31 Dec 04:44 in J6995, explicitly holds both Shorts. This review therefore covers the long only; no Shorts approval, creation, or watch cards.

### Exact input and checks

NAS studio-live, History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v04/hos137_cut_v04_with_music.mp4. SHA256 `d850d413813c25093a98257d2648f5e6636dbd55be1d768ff6077c94f6847fc8`, duration 596.180 s. Independently read and hashed **14/14** entries in SHA256SUMS.txt; HASH_CHECK.json records actual/expected. Picture predecessor is cut_v03, `6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf`. J6995 build records are HOS PR #1413 (head 150f532f4500a11654f82df4d4086f7b20b7465d); its CI was green when read. No merge in this review.

Codex inspected all **129 per-cut midpoint frames** with row time/spoken-line metadata, seven warning frames, full-size changed frames 11.5/29.9/31.5/32.5/505.2/506.8, and full-size fault frames 47/48.8/49.8/547/548/549/550. These are still-image observations, not a fresh continuous-motion or listening claim. Some opening cut-list spoken strings remain stale; final SRT, not those strings, establishes actual text.

Fresh tool probe returned red-1/blue-2 stills and explicitly omitted audio as unsupported. Codex claims neither audio_input nor moving_video_input. Chief's 27 Dec 19:44 brief specifically permits reliance on Gemini J7214's complete v02 playback for unchanged motion/audio, plus a bounded fresh Gemini check of music and three changed places. That supporting evidence does not make the maker an independent final marker.

### Exact faults and remedy

1. **P1:OV10, 46.90-51.15 s**, both pulse/blink states over P1:04.2. At 48.8 s the cream SCALE card covers the inventor's eyes/glasses/forehead. Move/resize both states into genuinely clear background, retaining exact words, word timing, comparison and legibility; keep the oscilloscope and working hands clear. Full-size frames at 47/48.8/49.8 establish the collision.
2. **P5:OV11, 546.44-550.94 s**, both percentage/office states over P5:03c. At 548/549 s the DATA card covers the top of the foreground office worker's head/forehead. Clear all people, hands and yellow notes across the whole motion, not just a selected frame. Keep both meanings and exact timings. This is a head overlap, less severe than the first eyes/glasses collision but still contrary to the same placement rule.
3. Records correction: cut-list P1:02.1/P1:02.2 still quote removed opening-answer lines. Update those metadata strings to final-caption coverage, preserving audio. The stale strings were not interpreted as present narration.

J7517 preserves the 596.18 s timeline, voice, captions, music and SFX, all three J7205 fixes, and originals. New numbered mixed master, changed-window evidence, checksum-verified archive and final gates are required. No new narration, generated assets, spending, narrative trim, Shorts or listing changes. See FIX_BRIEF.md.

### Findings retained for recheck

- Apparatus/oscilloscope/circuit visible at frame zero and recognisable in the inspected 320x180 phone view: subjectSeen 0.0 s. Opening names laboratory mistakes in first caption 0.10-3.08 s; written FIVE LAB MISTAKES is also visible in the directly inspected 1.5 s midpoint frame. Use subjectNamed 1.5 s conservatively; Gemini also reports the opening question heard in the final mix. No Codex hearing claim.
- At 11.5 s the FIVE PREPARED MINDS overlay is gone. Closing explanation remains in final captions at 560.02-578.90 s; no general answer appears in inspected first-minute frames. Compare J7214's full unchanged narration review.
- Opening pictures: 0/3.00/5.90/9.70/13.50/15.90/19.90/23.90/27.90/32.69. Every portion through 30 s is at most 4 s. Resistor graphic now 4.79 s, with documented 0.357 s settled tail (motion judgment delegated). Whole-film maximum shot duration from cut list: 6.00 s.
- Long resistor graphic: inspected brown-black-green-gold 1 MOhm vs brown-black-orange-gold 10 kOhm bands, correct 100:1 relationship. No doubled x100 label in the graphic; separate following 100x error label remains outside it. Both labels and single inset composition are clear.
- Microsphere graphic at 505.2/506.8 s: one readable lower label, no old upper-right duplicate; paper and spheres clear of label. Dynamic lift is covered by prior playback plus requested changed-window check.
- Seven warning images: five legible case/end cards (P2:01/P3:01/P4:01/P5:01/P5:06), rubber droplet foreground P2:01b and paper/hand foreground P5:02b with natural soft backgrounds. No new issue in these frames. Three inherited split detections are inset graphic borders and the P2:01c porch post; visible as unified images, not actual split-screen panels.
- Source reports: picture_qa PASS 0/129, polish PASS 0/129, sfx level PASS (VO -20.2 LUFS; SFX -50.5 LUFS; 9 hits, low-hit-count warning), mix -20.2 LUFS, LRA 4.6 LU, peak -3.6 dBFS. These are measurement/report checks, not listening.
- Original v04 music gate PASS has 13 unreadable comparison-file warnings, including unrelated default OWB files. These are retained, not erased or called a clean all-library comparison. Independent rerun on the laid bed and final mixed video with all 77 explicit HOS files from COMPARISON_FILES_J6994_v02.json: PASS, zero fails/warnings/matches, 596.2 s, 66.7 BPM. See MUSIC_GATE_EXPLICIT_HOS.json. Missing unlisted historical audio is not claimed compared.

### Marks

**Film rubric: 9/10; STYLE gate FAIL** — opening 2, question 2, someone/idea to follow 1, planted/payoff 2, pictures (duration rubric) 2. It is not a release: the separate STYLE gate fails ; fresh supporting playback evidence is now supplied in GEMINI_PLAYBACK.md. The five cases restart with new people, so continuity earns 1 despite the common mistake/discovery theme. Question resolves at 578.90 s; four planted motifs pay off. The independent script-only second opinion is **8/10**, with no prior marks supplied; see SECOND_OPINION.md. Its 1:16.30-1:46.42 chronology concern is advisory, no narrative trim commissioned.

The live film-score ledger is deliberately not changed to ready while the STYLE faults remain. Re-mark the revised cut, not this predecessor, before Ben's watch. Historical topic inputs are 35,881 monthly searches (2), competition 54 (1), and recorded low lane count (2), giving conditional 5/6; the latest lane note explicitly says UNKNOWN because medium-length enumeration was incomplete. Do not turn that into a fresh topic PASS. Launch B WRONG RESISTOR is directly inspected in its preview and at 168x94: readable, one clear resistor/oscilloscope scene matching the opening. Title plainly names accidental inventions with a five-mistakes hook: title 2/2, thumbnail 2/2, packaging 4/4. Combined historical arithmetic is 9/10 (5+4), conditional on the incomplete lane evidence; current topic clearance is UNKNOWN, not a fresh 9/10 PASS. Required 7-day/48-hour pre-air lane checks still apply.

Evidence images and six sheets: NAS film 07_Edit-Project/J6996_review_v04, checksum manifest EVIDENCE_FRAMES.json; scratch working copy STUDIO_SCRATCH/J6996-review. Reproduce from exact master and timestamps above. No media committed. No Ben action needed until the repaired cut passes and is staged for his watch.

### Fresh delegated playback received

GEMINI_PLAYBACK.md is the completed bounded Gemini report (native media tools, matching final hash). It reports direct listening to all 596.18 seconds, and native video/audio windows 0-36.5, 500-512 and 580-596.18 s, plus 5 fps detail at 29.5-33.2 s. This is the precise evidence route authorised by Chief, not a claim that Codex acquired audio input. All three previous fixes are reported clean in playback; mix intelligible, chapter changes continuous, end fade clean. Mild fuller music in Part 3/4 remains well under narration and needs no mix change on this evidence. Codex's newly found card faults lie outside the delegated visual windows; its clean target-window result does not negate them.

SubjectSeen 0.0 s, subjectNamed 1.5 s (visible opening label) meet the first-look gate. The final mixed-cut narrative mark is 9/10 with no zero; the independent script opinion is 8/10. STYLE failure still blocks release regardless of those marks. No final PASS, no watch upload/card, no scheduling.
