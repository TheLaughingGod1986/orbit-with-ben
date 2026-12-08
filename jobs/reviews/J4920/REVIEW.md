Claude Code covering: J4920 independent picture review of the WW2 018 Beat 2 replacement (J4915 v03), 5 December 2026.

**Verdict: Beat 2 KEEP.** The eight earlier KEEP beats (1 and 3–9) are unchanged, byte for byte. This is a worker's independent review, not a Chief ruling. It grants no PASS and is not a merge. WW2 PR #337 stays unmerged. J4902 stays held until the elected Chief rules on source coverage and reopens it.

**Independence:** gemini produced v03 and did not take part in this review. I (claudecode) wrote the J4917 review that asked for this FIX and suggested pool #03 as a candidate. I did not choose, crop, caption or build the replacement. Gemini picked a different asset, #57, so this review is my first look at that asset.

Reviewed: WW2 PR #337 head 975d978e79dd10349f9ab0259156baf3b228993e, a diff against PR #336 head 31a296e. That diff adds the v03 plan, validation, handoff and tool, adds pool entry #57, sets #51 and #52 to `opening_eligible: false` with a removal note, and adds a provenance section. No other file changes. I read WW2 studio/RULES.md, OWB jobs/reviews/J4917/REVIEW.md (PR #1754), CHIEF_RULING.md (PR #1758), OPENING_COVERAGE_PLAN_v03.json, OPENING_REPAIR_HANDOFF_v03.md, OPENING_VALIDATION_v03.json and ARCHIVE_PROVENANCE.md. This is a still and plan review only. I claim no audio or moving-video perception, and none is needed.

## Mechanical checks (all pass)

- **Hashes (31 of 31 match on the NAS, re-read in this session):**
  - All 18 v01 raw/crop files, including the removed #51 and #52. Each also matches its value in the independent OPENING_VALIDATION_v02.json baseline.
  - The 8 KEEP proofs in opening_v02/ (01, 03–09) and contact_sheet_v02.jpg.
  - The new #57 raw (fc271b7c…), #57 crop (7ad28d63…), opening_v03/02_proof.jpg (b681b01c…) and contact_sheet_v03.jpg (6ba6033a…).
  - The #57 raw's SHA-1 is 9e142973a3ad7c85d8c980f31b9c0dd50025763f, matching the Commons record in evidence/57_commons.json.
- **Beats 1 and 3–9 unchanged:** I compared each beat's plan entry key by key between v02 and v03. There are zero differences. Only Beat 2 changed.
- **Narration and timed words:** NARRATION_v03.txt (a8990906…) and stuka_vo_v02/stt_raw.json (03070fca…) at the PR head match the plan and the locked values.
- **Timing:** 0–62.00 s, contiguous, with no gaps or overlaps.
- **IDs:** 9 unique IDs: 8 archive photos and 1 schematic.
- **Holds:** the longest is 11.57 s (beat 5), within the 12 s limit.
- **Opening schematics:** 8.00 s in total (018_twin_tail_concept_v02), within the 8 s limit.
- **Reservations:** all nine `reserved_until_s` values equal the beat's end time plus 60 s. They are 68.27, **73.10 (#57 342-FH-3A28607-C23444AC)**, 81.10, 83.93, 95.50, 101.00, 107.82, 115.23 and 122.00.

## Beat 2 (8.27–13.10 s): KEEP

Spoken words (stuka_vo_v02): "It[8.70] was January 1936, and this was the first Ju[12.30] 87[12.86]". "Stuka." starts at 13.72, inside Beat 3, as before.

- **Picture and words:** this clears the J4917 FIX. The picture is now a real Ju 87 with the inverted gull wing, spatted undercarriage, three-blade propeller, tandem greenhouse canopy and underwing dive-brake slat. The caption "Later Ju 87D • North Africa, 1942–43" says plainly that this is not the 1936 prototype. A captioned later-variant photo is the remedy the Chief ruling allowed ("a relevant, honestly identified Ju 87 photograph"). It is the same treatment Beat 1 already received a KEEP for. The plane is a standard D-model dive bomber with no cannon, so it does not suggest a B-model mechanism or a G-model tank-buster.
- **Caption truth:** the Commons source page (action=raw) reads "An abandoned German Junkers Ju 87D (S7+EP) of Sturzkampfgeschwader 3 in North Africa, in late 1942 or early 1943", dated ca. 1942-12. "Later Ju 87D • North Africa, 1942–43" is true to that record.
- **Readability and clearance:** I viewed the 1920x1080 proof at full size. The caption is Arial 38 px, white on a black box, top-left at 64 px. It is legible, does not clip, and sits in clear sky above the propeller tip with no collision. The picture stays full bleed.
- **Tail exclusion:** the crop box is [0, 665, 2470, 2054] of a 3745x2750 raw. In the raw I viewed, the fin's leading edge sits at about x≈2940 and the swastika at about x≈3100, both well outside the right crop edge at 2470. No fin appears in the proof, so nothing contradicts Beat 3's twin-tail line.
- **Rule 13, first-30-second insignia:**
  - Zero swastikas, Nazi flags or SS runes are in frame.
  - Visible and noted: the standard Luftwaffe Balkenkreuz (fuselage cross) behind the "S7" code at the right edge; a faint wing-cross edge on the far-left wing leading edge; and a small painted unit emblem on the cowling.
  - None of these is a prohibited insignia. This matches how Beat 1 was treated in J4917.
- **Resolution:** the crop is downscaled (2470 → 1920 px, scale 0.7773). Grain is acceptable for a 4.83 s hold.

**Non-blocking note for assembly (advisory, not FIX):**
- Beats 1 and 2 are now both low three-quarter desert shots of a Ju 87 with the same "North Africa, 1942–43" caption theatre. On the contact sheet they read as near-siblings.
- They are different IDs and different aircraft (B and D), so no rule fails.
- At assembly, J4902 should give them clearly different moves or framing, so the cut at 8.27 s doesn't look like a repeat.

## #02–#05 reconciliation and provenance

- **Chapter-6-only restriction:** v03 does not use #02–#05 and does not relax their restriction. The pool entries for #02–#05 are untouched in the diff. ARCHIVE_PROVENANCE.md records the inspection of #03 (BK 3,7 cannon pods) and the choice of a non-cannon D-model instead. This is the explicit reconciliation the Chief asked for.
- **Bounded search:** the search is logged in ARCHIVE_PROVENANCE.md and PICTURE_POOL/plan `rejected_candidates`. It covers the Commons Ju 87 categories and the rejected files, with reasons: Rule 5, resolution, subject, and CC licences.
- **Rights:** the Commons page carries `{{PD-USGov-Military-Air Force}}` with Source `{{NARA-image|id=204945156}}` and Author "U.S. Army Air Forces photo 342-FH-3A28607-C23444AC". That is US federal public domain, cleared.
- **Housekeeping (non-blocking):** the `credit` field for #57 in PICTURE_POOL_v01.json holds Commons boilerplate ("This tag does not indicate the copyright status…"), not a credit. Before the description's image credits are built, set it to "U.S. Army Air Forces photo 342-FH-3A28607-C23444AC, NARA 204945156, via Wikimedia Commons (public domain)".

## Carried forward to J4902 (not passed here)

No adjacent assembly timeline exists at this head, so I give no full-timeline spacing PASS. J4902 must check, by source ID, a gap of at least 60 s from each shot's end to that ID's next start across the 62 s boundary. That covers all nine reservations above, including #57 until 73.10 s, alternative crops 07_fullbleed in ch05 and 19_fullbleed in ch04, and any later use of #57. Also preserved: stuka_vo_v02, J4902's original 4-step plan, Ben's watch on 16 December and air on 19 December 17:00 London. There was no generation, render, spend or live change.

## For the elected Chief

Independent picture review complete: Beat 2 KEEP, and the 8 prior KEEPs are unchanged. The source-coverage ruling and the J4902 reopening decision are the Chief's. They are queued as a chief job.
