# J5302 — replacement Pluto Short 5 preflight

Worker macbook-2. Timing proposal only; no new master, duration enrollment, Short PASS or UAT release. J5301 is accepted and merged in PR #1938. J4944's v01/v02 evidence remains unchanged.

The executable timing preflight preserves 710 frames at 30 fps, unchanged VO and answer edits. R01 stays frames 0–74; R02 stays 74–141. Extend moving flyby coverage with a separate 24-frame R02b, then place the single teaching graphic at 5.50–9.30 seconds. Shorten the following Neptune plate to 9.30–12.20, preserving every later edit. The 30 and 50 reveals start with their aligned words at 8.08 and 9.02 seconds; do not display a completed 50 earlier. Graphic exits at 9.30 before the unchanged 9.50–13.50 title. Proposed label size is 70 px (11.52% of the centre band); actual rendered glyph bounds still require inspection. The graphic must continue animating throughout its window, including the approach to 30. Moving native footage covers 4.00–5.50, then the animated graphic covers the rest of 4–8.

Replace only the final 18 frames with native source 21.40–22.00 leading into opening source 22.00. Terminal timeline begins 23.066667, after the final aligned word at 22.94. Tail is 0.60 seconds; no crossfade; retain continuous existing music. Use exact frame fractions rather than the rounded v02 timeline fields. R02b should continue R02's source motion and crop, not replay earlier frames; its endpoint framing must be explicitly recorded.

## Residual conflict requiring resolution before render

The inherited renderer is not an exact terminal-loop recipe: it uses PIL EXTENT bicubic resampling of a 608×1080 source region into 1080×1920, plus saturation, contrast, sharpening, dark-space compositing and navy lifting. The validator's supported version-1 crop/output recipe does not declare these filters; its version-2/3 recipe requires uniform Lanczos scaling and an explicit operation sequence. Copying old `cover` metadata would therefore misdescribe the actual render. A new exact renderer recipe and source probe/hash must be prepared and sampled before requesting enrollment. Do not claim the existing builder meets that contract, weaken correspondence checks or enroll an unrendered guess.

J5301 IMPLEMENTATION.md requires: “submit the exact entry for Chief review before production use.” Its registry is intentionally empty. This preflight does not modify the registry or invent independent review evidence. Chief should review this timeline and route the remaining exact recipe/enrollment work; production rendering follows that review and merge. No new search or generation is needed.

## Remaining delivery

Implement a portable v03 builder using only existing assets, with actual framing, source/VO/word/prescription hashes and the complete exact cuts list. Correct noun (Pluto), payoff (reclassification as dwarf planet because other objects cross its path), R08 native return and teaching-shot metadata; describe inherited alignment honestly. Obtain exact-cut enrollment review. Then render v03 to new filenames, run all seven unchanged checks plus caption/splice checks, E1 table, contact and full-size warning frames, phone cover, fresh read-only parent-title verification, full decode and NAS SHA-256 verification. Queue independent non-producer review; Ben's final watch covers sound and motion.

Validation in this run: `python3 jobs/reviews/J5302/preflight.py` passes timeline, number-window, title separation, later-shot-length and post-VO tail assertions. These checks prove arithmetic only. No media changed or copied, no source search, spend, upload or public change.
