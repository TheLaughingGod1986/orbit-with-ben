# J4932: Stuka (WW2 018) first cut v01, independent stills and measurement review

Reviewer: claudecode (Mac mini), 6 Dec 2026. Producer: macbook-2 (J4902). Input: WW2 PR #338, branch `macbook/J4902` @ 4199672.
Worker review only: no PASS, no Ben-watch readiness, no upload or schedule action. £0.

**Verdict: FIX.** Keep the opening and the audio/technical base; rebuild the picture edit from 1:02 onward as v02.

## What I actually checked

- NAS master `J4902-first-cut-v01/stuka_first_cut_captions_v01.mp4`: my SHA-256 `1e33fb79…abe03575b` matches NAS_MANIFEST_v01.json.
- Read FIRST_CUT_v01.md, NAS_MANIFEST_v01.json, J4902_HANDOFF_v02.md, TECHNICAL_CHECK_v01.json, CAPTION_CHECK_v01.json, POLISH_GATE_v01.json, EDIT_TIMELINE_v01.json (all 134 rows with narration excerpts), PICTURE_POOL_v01.json.
- Recomputed from EDIT_TIMELINE_v01.json: contiguity, 25 fps frame lengths, same-asset-ID exit-to-next-start gaps, archive share, opening schematic total, caption lengths, reuse counts, motion and shot-length spread.
- Pulled 10 frames from the rendered master (0:04, 1:10, 2:02, 3:20, 3:36, 3:52, 8:40, 16:40, 22:10, 24:12) and looked at them. Sheet: `stills_sheet.jpg` here.
- Not done: I did not watch motion or hear audio. Loudness, A/V sync and caption mux figures below are the producer's measurements, not mine.

## KEEP

1. **Opening rows 1–9 (0:00–1:02).** All nine reservations are in place. The Ju 87B full-bleed frame at 0:04 is clean, with a good short caption ("Ju 87B • North Africa, 1942–43"). Opening schematics total 8.00 s, which meets the ≤8 s rule exactly. Keep this as the template for every caption.
2. **stuka_vo_v02 and the mix base.** The VO SHA was verified by the producer. Their figures: −15.4 LUFS, −1.2 dBTP, music 19.3 LU under the VO, A/V difference 0.003 s, 36,551/36,551 frames, mov_text English track. Keep the chapter bed slices and the silent cold open.
3. **Measured gates that pass now:** minimum same-ID gap 65.73 s (row 11 repeats row 1's asset; ≥60 s); archive share 85.6% nominal; timeline is contiguous with no gaps or overlaps.
4. **Diagram and map style.** The dark slate background is a house look and stays readable in the stills (see FIX 4).

## FIX (exact next-edit list for J4902 v02)

1. **Hold timing (rule fail).** Row 53 (IWM H 1668, 505.94 s) is 301 frames, 12.04 s. Plan every boundary in integer frames, cap single holds at ≤11.5 s (≤287 frames) for safety, and recheck after every trim.
2. **Picture pool too thin for this length (root cause).** PICTURE_POOL_v01 has 49 assets and all 49 are used. 132 of 134 cuts are static, and 96 cuts sit at exactly 12.0 s, the rule maximum, for the whole film. The film runs in visible loops:
   - 342-FH-3A28592-A23276AC and 342-FH-3A28607-C23444AC appear **11 times each**.
   - NARA 80-G-279380 (US Navy SBD) and LOC fsa.8b13091 appear 7 times each, NARA 148028024 6 times, NASA EL-2001-00379 5 times.
   - Rows 4–51 cycle the same six archive photos; rows 52–72 and 73–92 repeat 9- and 10-shot carousels.

   The gap rule is met, but a loop like this fails Rule 1's intent: archive that proves the point, and no long static holds (Pilot 2: −9.1 pp on 19–28 s holds). Next step: source more reviewed PD archive (Rule 5 collections only) before re-allocating, so the edit can run at about 6–9 s average shots with each photo used ≤3 times. This may need its own picture-sourcing job ahead of v02; that is the Chief's call. Rule 1 says gather pictures before the edit.
3. **Sentence-level alignment (confirmed from excerpts).** Examples to fix:
   - Rows 22–26 (3:16–3:57): the dive-brake diagram plays under "Point a streamlined metal airplane straight down…". The brakes themselves are described over rows 24–26, which show contact_altimeter, trim_tab and pullout_arc. Each diagram must sit under its own sentence.
   - The same 5-diagram block repeats at rows 33–37 (5:09) and 44–48 (7:01), each time under unrelated lines, for example dive_brake under the recovery arc and contact_altimeter under the pull-out g-load. Use each diagram once (twice at most) at its explanation, and intercut Ju 87 archive.
   - 018_twin_tail_concept_v02 is used 3 times (rows 3, 13, 20). Rows 13 and 20 sit under wing-spar and engine-power lines. Use it only where twin tails are spoken.
   - Rows 52–53 show Dunkirk, May–June 1940 (IWM H 1661/1668) under the Condor Legion in Spain (1937–38) and the invasion of Poland. That reads as wrong chronology even with a "context" label. Row 61 repeats IWM H 1661 under the Jericho trumpet siren line.
   - Row 10 (1:02, Brewster Buffalo in the NACA tunnel) sits under Udet buying Curtiss dive bombers. Row 15 (SBD Dauntless) sits under the Ju 87's fixed landing gear. A US aircraft under a Stuka hardware line implies it is the Stuka.
   - Row 100 (P-40F Warhawks) sits under Crete 1941.
   - Row 124 repeats the North Africa Ju 87B under the Eastern Front Kanonenvogel. Use Ju 87 G / BK 3.7 imagery (NARA 204917864 group) there.
4. **Near-black polish flags (15 diagram uses).** These are a threshold artefact of the house slate background, not a dark image. Frames at 3:20 and 3:36 measure mean ~47, above the 28 mean floor, and trip only the p95<50 test because of large flat backgrounds; the content is legible. I grant no waiver. Fixing FIX 3 cuts these to ~5 uses. For the Chief to rule: either lift the slate slightly or record a channel-scoped reason in the gate. Real faults found in the same frames:
   - Dive brake (3:20): the "Steep dive" label floats away from its arrow, and the blue airflow arrow has no label.
   - Contact altimeter (3:36): the middle filled oval has no meaning on its own, and "Pilot presses / bomb release" wraps with wide spacing.

   Rule 1 requires a check for colliding labels and orphaned arrows; fix these.
5. **Maps.**
   - France map (8:40): both dots are in the right places, but the "Dunkirk" label sits over the English coast directly above Dover's dot, with a long leader crossing the Channel. At a glance Dunkirk reads as being in England. Move the Dunkirk label onto the French side, next to its dot.
   - Eastern Front map (22:10): a small boxed inset on a large empty slate field, with only Kursk labelled. That is close to the blank-box filler Rule 1 bans, and there are stray slivers and an apparent gutter at the top-left edge of the land mask (the polish seam). Redraw full-frame with the front, Kursk and a couple of orientation labels, and remove the edge artefacts.
6. **Context identity captions (101 of 134 over 60 characters, up to 367).** At 1:10 and 2:02 the captions are 4-line catalogue paragraphs in small type, unreadable at phone size. Use one line in the opening's format, built only from existing provenance and keeping non-Stuka / later-variant disclosure. Examples: "Brewster XF2A-1 • NACA Langley, 1938 (not a Ju 87)"; "US Navy SBD-2 Dauntless • Hawaii, 1941 (not a Ju 87)"; "Royal Navy destroyer • Dover, 31 May 1940". Target ≤55 characters.
7. **End screen versus closing narration.** VO ends at 1459.52 s, but the 20 s end-screen window starts at 1442.03 s. End-screen elements would cover the film's closing argument ("It failed because in modern air war, precision…"). The rendered frame at 24:12 shows a hard dark rectangle laid over the wreck photo. Add a music tail of about 15–20 s after the VO and put the end-screen panel there; do not overlay the final spoken lines. Also note that the row 133 Vicenza wreck shows a swastika on the fin at 24:12. That is allowed this late (Rule 13 covers thumbnails and the first 30 s), but never use this frame for the thumbnail.
8. **Captions (SRT).** The producer's CAPTION_CHECK says editorial_proofread false. Proofread against NARRATION_v03 before v02 is called complete.
9. **After v02:** rerun the polish gate (with jitter if any motion is added), raw picture QA, integer-frame hold check, same-ID gap check after every trim, opening reservations, archive share, decode and frame count, and loudness. Then send it to a non-producer review again.

## Handback

The fixes go back to J4902, which is blocked; it needs a Chief reopen for a v02 media version. FIX 2 (sourcing more archive first) and FIX 4 (how to treat the slate near-black flag) are Chief calls.
