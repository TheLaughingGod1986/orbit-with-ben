# J4857 rev 2 — work in progress (Chief FIX fa85f5cbe0, jobs/reviews/J4857/REVIEW.md)

Done in this commit (claudecode, 5 Dec 2026, about 14:50Z):

- **All eight curves, raw:** `curves8_2026-12-05.json` holds the full Analytics v2 response bodies for all 8 cohort Shorts: `audienceWatchRatio, relativeRetentionPerformance` by `elapsedVideoTimeRatio`, `filters=video==<id>`, 2026-10-01..2026-12-04, plus the basic metric body for each, with the request time and parameters stored per ID. Every request returned 100 rows; none were unavailable. Script: `curves8.py`. The earlier `curves_2026-12-05.json` (3 IDs) is kept unchanged as provenance.
- **Reproducible drops on exact durations:** `lab_rows_v2.json` (script `lab2.py`) gives the top 3 one-step drops per curve, converted to seconds with exact ffprobe durations from the `cuts.tsv` masters (`exact_duration_s`). The rounded API length is kept separately as `api_length_s_raw`, and the basic API values are kept raw. Several steepest drops are exact ties: Equator has three at −0.111, which is the step size of a 38-view curve, and Titan has three at −0.0633. Treat these as ties, not single events.
- **Cohort:** `cohort.json` now lists 8 unique IDs (the duplicate cherry/Cairo and Gliese rows are removed) and states the exact eligibility rule.
- **Grades (thresholds stayed 60/45, viewed 70/60):** 5 of 8 have average viewed ≥70% (Muons, ISS, Jupiter, Cherry, Eclipse). Among the 7 rows with ≥100 views, it is 5 of 7. Muons stayed 46.2% is **WATCH**. Equator (38 views) is too few to grade and is described only. The ISS fall at 0.05 (0.9 s) is a **retention decline on the retained-viewer curve, not an opening swipe**. This curve cannot locate feed swipes.

Still to do (next run):

- Cut fields for the 5 Shorts already in LEARNINGS rows 175–183 (Muons/Equator/ISS from J3997, Jupiter from J4003, Eclipse from J4089), with their receipts: ISS is `PACKAGE_UPLOAD_RESULT_2026-11-15T09-59-36-641Z.json` + `UPLOADS.json` sha256 e9f2c533…; Eclipse is `UPLOADS.json` + J2415 inventory sha256 64e148d4…. Cite these rows in cuts.tsv rather than re-deriving them.
- Full cut fields (frame 0, first word, first cut, longest hold, payoff, loop, meta-promise, check against the six 60% rules) for cherry/Cairo, Gliese and Titan. The machine part is running from `cutfields.py`; the payoff, loop and rule check still need the transcript.
- Rankings, the comparison with the 28 Nov audit, the launch notes through `launch_check.py note`, and the one-page and appendix text edits.
