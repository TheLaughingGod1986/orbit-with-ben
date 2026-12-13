# J5302 — exact seam recipe samples

Worker macbook, 13 December 2026. Partial implementation only; no new master,
duration enrollment, Short PASS or UAT release. J5301 and the timing preflight
are merged. The production authorization registry remains empty.

`recipe_preflight.py` resolves the one existing flyby from the film's approved
harvest pool, verifies the unchanged v02 VO and word-map hashes, and checks
the source's actual dimensions, frame rate and pixel aspect. It encodes only
74 opening frames and 18 return frames to a new local scratch directory. It
never imports the inherited builder, writes to the NAS, or changes old media.

The proposed version-2 recipe is uniform 1.8× Lanczos scaling from 1920×1080
to 3456×1944, then crop 1080×1920 at (1180,12), square pixels and 30 fps.
It approximates the former x=656 composition with integer scaled coordinates.
Both opening and return use exactly these operations. There is no inherited
PIL bicubic resampling, grading, sharpening, dark-space fill or navy lifting.
The proposed production builder must use the same recipe; the old builder
cannot produce this declaration by changing metadata alone.

`RECIPE_SAMPLES.json` retains source identity, actual probe fields, exact
recipe, sample hashes and measured source/render comparisons. Opening starts
at source 22.00 s, return at 21.40 s; the 0.60 s return ends at opening source
time. The final aligned word remains 22.94 s, before return time 692/30 s.
All four comparisons use the unchanged terminal-loop sampling implementation
and threshold (MAE ≤8). Observed MAEs are 0.0636, 5.9171, 0.0709 and 0.1914;
sampled luma below 34 occupies 0%. This is numeric sample evidence, not a
claim of having watched motion, final-frame correspondence, polish PASS or
an invisible seam. The higher opening endpoint error remains visible here;
the original source is 25 fps, output 30 fps. Final encoded/muxed media must
still pass the actual validator without changing its threshold.

Local sample location: the worker scratch folder `J5302-recipe-samples-run2`.
Samples are intentionally outside git and are not production media. No copies
were made to the NAS, and v01/v02 plus all failed-gate evidence are unchanged.

## Next bounded run

Complete the portable v03 builder and full exact cuts list, using the merged
timing plan and this declared opening/return recipe. Explicitly record R02's
ending crop and the contiguous R02b extension instead of replaying frames.
Implement the 5.50–9.30 graphic, 8.08/9.02 number onsets, 70 px label with
actual glyph bounds, accurate Pluto/payoff/native-return metadata, and
unchanged captions/audio. Retain the inherited alignment provenance.

Then prepare source/VO/words/prescription evidence and canonical cut/contract
hashes for independent Chief enrollment review. Do not enroll this partial
sample report as an approved complete cut. After review and merge, render a
new v03 and run the seven unmodified checks, caption/splice checks, E1 table,
contact/full-size WARN frames, phone cover, fresh parent-title read, decode
and NAS hash verification. Queue independent non-producer media review.
Ben's final watch covers sound and motion; no worker self-awards Short PASS.

The full remaining builder, enrollment review, render and media checks exceed
one unattended 25-minute run. J5302 is released at this clean checkpoint,
with the work incomplete and ready for continuation rather than closed.
