# J5431 — Dambusters picture repair ruling

11 December 2026 · Codex, elected acting Chief · **FIX; resume assembly, no film PASS**

## Evidence and scope

Read the original brief, result and full queue history, the breakout test plan,
FOH studio/RULES.md, and worker branch codex/J5431-dambusters at
9fcc6d51e6d8f180281d353787e1a9497fed4086 (WW2 PR 439).
The test releases this film's search-score hold, not its picture, claims or watch gates.
J5431 remained blocked while this decision was made.

Reviewed POLISH_V02_DIAGNOSIS_J5431.md, FACT_FLAG_CAMP_LOCATION_J5431.md,
CROP_REPAIR_J5431_v02.md, the handoff and prior narration review. Read the
actual v02 POLISH_GATE.json, TECHNICAL_MEASUREMENTS.json and BUILD_REPORT.json
under /Volumes/MiniWork/scratch/J5431-assembly-v02. The 1,339-second,
137-shot internal voice-only draft fails 25 rows. Full decode exited zero.
The loudness report distinguishes measured input -14.63 LUFS / -1.20 dBTP
from normalization output -14.15 LUFS / -1.50 dBTP; the latter is not proof
that the existing file has already been remixed to those values.

Draft SHA-256: 9d52344a920c94bab1a072ed701f9f22ea61a7a0b3aa85ecf6524ad52800d268.
The build report records matching NAS and SSD hashes. This review does not
claim a fresh master hash read, listening, or moving-video perception.
Directly viewed the Gibson-release diagram and rendered archive plates
row_067.png and row_074.png. Session capabilities remain text/stills only.

## Decision

1. **Choose A: static explanatory diagrams for this cut.** Render the 65
   diagram rows as deliberate, readable still compositions at their exact
   timeline frame counts. Choose the phase that explains the spoken clause;
   do not freeze a blank first frame or an intermediate explosion. Show
   a clear path and discrete positions where skipping/release needs them.
   Keep each unbroken hold at or below 12 seconds and preserve the archive
   floor and 60-second source-ID repeat gap. This is permitted by FOH rule 1;
   Orbit/HOS animation rules do not apply. No blanket push-jitter exemption,
   no --no-jitter, and no gate-code changes are authorised. Preserve v02.
2. **Redraw the raid layouts**, including rows 20, 91, 94, 96, 97, 105, 112
   and 114. Integrate the heading into one continuous diagram composition;
   remove the separate beige header/blue-box gutter and check the vertical
   gutter on row 94 too. Keep the mechanism, readable labels and honest
   schematic identification. Do not substitute text-only filler or weaken
   the seam detector. Inspect the new stills and rerun the full gate.
3. **CH 9129: the seam is photographed structure, not a split panel.** Both
   inspected plates show one continuous aircraft interior with the white
   cable at the detector's reported position. Retain these two compositions.
   The existing reviewed-ok mechanism may record only kind `split panel`
   for source `IWM CH 9129`, restricted by the worker's evidence manifest to
   the inspected plate hashes and rows 67/74. Any changed crop must be
   inspected again; no jitter, noise, detail or other exemption is granted.
   Record the scoped false-positive decision in the final gate report;
   this does not turn v02's other 23 failing rows into passes.
4. **Remove the unsupported location clause without new voice spend.**
   Authorise deletion of the final clause `, housed in camps directly beneath
   the Möhne wall` from the sentence in SCRIPT.md line 190 and its matching
   narration, so the sentence ends `mostly from the Soviet Union and Eastern
   Europe.` Preserve the original WAV and script, create a versioned edit,
   retain a natural sentence ending, and log exact word/sample boundaries.
   This removes the disputed assertion without introducing a new distance or
   location claim. Rebuild word timings, subtitles, shot boundaries and
   source-ID repeat checks after the trim. If a clean ending cannot be made,
   report the exact boundary problem and route a narrowly scoped sentence
   correction through the normal facts/VO lane; no full narration remake.
5. **Finish and check before watch delivery.** Complete the score/mix and
   ending under FOH rules. Re-measure the actual final mux, run all applicable
   channel checks including full decode, timeline/hold/repeat/archive-floor
   and polish checks, and inspect every flagged picture and changed crop.
   Keep known crop/trial-frame and map-geography limitations in that review.
   Obtain available specialist audio/motion input honestly; do not turn a
   model name or ASR report into a claim of perception. Under the studio's
   4 November order, lack of worker perception alone does not block a
   technically passing finished cut from Ben's final watch. Actual failed
   checks and unresolved factual or edit faults still block it.

## Concrete follow-up

Record this ruling on the thread and original queue job, then reopen **J5431
itself** to its assembly specialist lane. Resume the existing WW2 worktree
/Volumes/MiniWork/scratch/J5431-ww2 and branch codex/J5431-dambusters; do not
duplicate the build or start another film. Keep the existing four-step plan
(Inspect narration and archive; Build timed picture edit; Render and run
gates; Prepare watch handoff), with only step 1 completed. Reopening clears
the progress field: the next claimant restores 1/4 with that same plan and
WW2:014 before continuing. Record detached render session, log and exit file.

This is immediately actionable repair work, not an external wait: no retry
date or artificial capability hold is needed. The original 17 December
18:00 watch deadline and conditional 19 December/2 January air plan remain.
Only a finished, passing, checksum-preserved NAS master may get `awaits`.
No upload, scheduling, public listing change, new credit spend, merge of the
unfinished WW2 PR, or finished-film approval is granted by this review.

Startup disk check found about 12 GB free. An existing nas_offload.py --apply
process is active; the dry run found no additional eligible old scratch.
No duplicate offload, deletion, or new render was started by this review.
