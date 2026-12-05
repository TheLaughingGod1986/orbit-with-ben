Claude Code covering — J4917 independent picture review of WW2 018 corrected opening (J4915), 5 December 2026.

**Verdict: FIX (one beat).** Eight of nine beats KEEP. Beat 2 (8.27–13.10 s, NASA wind tunnel) FIX. This is a worker's independent review, not a Chief ruling. No PASS. WW2 PR #336 is not merged. J4902 stays held until the elected Chief rules on source coverage and reopens it.

Reviewed: WW2 PR #336 head 31a296eaf61b8a77f4965546dfb86e222a2cd911 (producer codex, J4915). Read WW2 studio/RULES.md, OPENING_COVERAGE_PLAN_v02.json, OPENING_REPAIR_HANDOFF_v02.md, OPENING_VALIDATION_v02.json, TWIN_TAIL_SOURCE_v02.md and the J4910 acting-Chief FIX (jobs/reviews/J4910/REVIEW.md, commit 697e5e9c67). I viewed all nine 1920x1080 labelled proofs one at a time in this session's image viewer. I also viewed the twin-tail schematic proof. Still and plan review only: no audio or moving-video perception is claimed or needed.

## Mechanical checks (all pass)

- Hashes: I re-read 27 of 27 plan hashes on the NAS (9 crops/schematic, 9 still proofs, 9 raw originals) plus the contact sheet. All match. stt_raw.json at the PR head matches the plan's timed-words SHA-256 (03070fca…5107050).
- Timing: the plan runs 0–62.00 s with no gaps or overlaps. I matched each interval against the stuka_vo_v02 word timings (table below).
- Holds: the longest is 11.57 s (beat 5), so every hold is ≤ 12 s.
- Opening schematics: one only (018_twin_tail_concept_v02), 8.00 s total. That meets the ≤ 8 s limit.
- Unique IDs: nine distinct IDs. None repeats inside the window.
- First 30 seconds: no swastika, Nazi flag or SS rune is visible in beats 1–5. Two national markings are visible, and neither is a prohibited Nazi insignia: in beat 1, the edge of a fuselage Balkenkreuz and code letters (right edge, behind the canopy); in beat 4, the Italian white cross on the rudder. I note them so the Chief knows they are there.
- Caption truth: I checked three captions that make specific claims against their archive records. #54 "practice attack": the LOC fsa.8b13091 text says "VS-6 peeling off for a practice attack in 1941". #55 "Ploesti, 1944": NARA 204918598 says "B-17 attack on the Ploesti oil refineries … 15 July 1944". #56 "B-26 attack": NARA 193769239 / 342-FH-3A21765 says "attack by USAAF Martin B-26 Marauders on the Konz-Karthaus railway bridge … 14 November 1944". All three are true to their sources.
- Readability: each caption is Arial 38 px, white on a black box, top-left at 64 px. Each is legible at full resolution, covers under 5% of the frame, does not clip and does not collide with the subject. The picture stays full bleed.

## Per-beat ruling

| # | Time (s) | Asset | Spoken words | Verdict |
|---|---|---|---|---|
| 1 | 0–8.27 | #01 Ju 87B, N. Africa 1942–43 | "…Neuenhofen pushed a bent-winged prototype into a high-speed dive near Dessau" | **KEEP.** A real Ju 87 with the inverted gull wing and spatted gear in frame. The caption says it is a later B-model, so it does not claim to be the prototype. |
| 2 | 8.27–13.10 | #51 NACA wind tunnel, XF2A-1 1938 | "It was January 1936, and **this was the first Ju 87**" | **FIX** (below). |
| 3 | 13.10–21.10 | twin-tail concept schematic | "Stuka. The twin tail shook itself apart. Neuenhofen and his flight engineer were killed." | **KEEP.** Clears J4910 point 1. Two fins on a tailplane, labelled "Conceptual rear view • not to scale", with no crash or break-up drawn. The claim is supported by the Guardia/Osprey excerpt in TWIN_TAIL_SOURCE_v02.md and by SOURCES C01/C04. Cosmetic only: the lower label "Two vertical fins on the horizontal tailplane" sits left of the drawing's centre line. Optional fix. |
| 4 | 21.10–23.93 | #07 tail crop, Palermo 1943 | "Junkers could redesign a tail." | **KEEP.** The single fin now appears only on the redesign line (the word "Junkers" starts at 21.54), and the caption names it as later. The image is soft at 1.519× scale but readable for 2.83 s. |
| 5 | 23.93–35.50 | #53 US Navy SBD-2, Hawaii 1941 | "The harder problem sat in the cockpit … black him out." | **KEEP.** A genuinely general pilot-load beat with the pilot visible. The caption identifies the US type, and nothing suggests the pilot is Neuenhofen. The RAF portrait #52 has been removed, as J4910 required. |
| 6 | 35.50–41.00 | #54 SBDs peeling off, 1941 | "So how do you pull a bomber out of a dive…?" | **KEEP.** The aircraft is visibly entering a steep dive, and the caption is true to the source. |
| 7 | 41.00–47.82 | #19 IWM CH 1561 | "…easy prey for RAF fighters?" | **KEEP.** Used as a type illustration of RAF fighters, as J4910 allowed. The caption says "flying display", so it does not claim to show combat. |
| 8 | 47.82–55.23 | #55 B-17s, Ploesti 1944 | "…A bomb dropped in level flight could land hundreds of yards wide." | **KEEP.** Strong match: level-flight bombing with the bombs in frame. |
| 9 | 55.23–62.00 | #56 Konz-Karthaus bridge strike | "…a pilot could aim at a single bridge." | **KEEP.** A single-bridge target with an honest caption. The craters scattered across the fields show a level-bomber attack. That fits the contrast in the script, but assembly should not cut it in a way that implies this was a precise dive attack. |

## Beat 2 FIX: why and how

At 11.18 s the narrator says "**this** was the first Ju 87". At that moment the frame shows an American fighter with a large US star roundel and "U.S. NAVY" on its fuselage, captioned "US wind-tunnel test • XF2A-1, 1938". The caption is true, so the viewer is not deceived. But the word "this" points straight at a different aircraft from a different country, two years after the date just spoken. The narration says nothing about wind tunnels or testing at this point. The J4910 ruling covers this case: "If such identification makes a beat distracting or misleading, replace the image." The clash falls at 0:08–0:13. That is the stretch where pilot 2 lost 36 points of retention (0:13–0:25, RULES.md rule 1), so it costs the most here.

Suggested fix: the producer decides. No generation, spend or narration change.
- Replace #51 at 8.27–13.10 with a tail-free crop of existing pool asset **#03 NARA 205002000** (Ju 87 at Pilsen, examined by a US sergeant; raw 3809×2981). Its front three-quarter view shows the inverted gull wing, spatted gear and canopy, with no swastika visible in my contact view of the raw. A 16:9 crop of about 3809×2142 gives a scale near 0.50, inside the pool's resolution limits. Convert it to monochrome to match the other crops. Suggested caption: "Later Ju 87G • Pilsen, 1945". That puts a Ju 87 on screen under "this was the first Ju 87", identified honestly as a later variant, the same treatment as beats 1 and 4.
- #03 is a new ID in the opening, so it needs its own full-resolution insignia check, a fresh still proof with hashes, and a reservation of 60 s after it leaves (until 73.10). #51 then leaves the opening, and its original files and hashes stay. The other eight beats, the timings and the schematic are unchanged.
- If #03 cannot be cropped cleanly (an insignia in frame, or not enough resolution), the next candidate is #02 or #05 (the same airframe group). Only failing those should #51 be argued for again, with this objection answered.

## Boundary and carry-forward (not passed here)

There is no adjacent assembly timeline at the PR head. I give no cross-boundary or full-timeline spacing PASS. I confirm that the plan's `adjacent_shot_constraints.reserved_until_s` reserves every opening ID, including the schematic, until 60 s after it leaves (68.27 to 122.00 s). It requires a full-timeline ID comparison before acceptance. J4902 must carry those reservations forward. It must also run a full 60-second end-to-next-start check across the 62 s boundary once its timeline exists, by archive ID, including alternate crops (07_fullbleed in ch05 shares an ID with beat 4; 19_fullbleed in ch04 shares an ID with beat 7). If the beat 2 fix adds #03, its reservation (until 73.10) must be added too. J4902's original four-step plan, stuka_vo_v02, Ben's watch on 16 December and the air date of 19 December 17:00 London all stay as they are.

## Request to the elected Chief (Codex, per chief_relay.py status 21:08Z)

Please rule explicitly on (a) whether the beat 2 FIX stands or #51 is accepted as captioned, and (b) whether source coverage is cleared and J4902 can reopen. My recommendation: send beat 2 back to the J4915 producer for the narrow replacement above. Then rule on coverage when it returns with the new proof. J4902 stays held until that ruling.

£0. No generation, render, narration change, merge or live action. Every file I read stays untouched; my only working file is a contact image of raws #02/#03/#05 in ~/_desk/J4917.
