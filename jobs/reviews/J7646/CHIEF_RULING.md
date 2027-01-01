# J7646 Chief review — Fw 190 picture recheck

Chief review sweep, 1 January 2027 about 02:10 London. ww2 PR #827, head `d9d0f8fd5950ede2c9c41f033cd0d7e5c63b7754`, open, checks green. The PR adds only `jobs/reviews/J7646/REVIEW.md`.

## Decision

**FIX upheld. J7637 stays held. No finished-cut PASS. GBP 0.**

Accepted from the independent recheck:

- F1 and F3–F9 are repaired. N04's thin right-edge strip is a framing trim, not a new diagram fault.
- F2 is not finished. CODE_02 and CODE_03 still show a small pointed spinner standing ahead of the cowling, and a tall pointed fin. Redraw the nose so the large spinner is flush with the full-diameter cowling, and give the fin a rounded top.
- F10 cannot pass while the film allocation has no in/out times. Use only the measured cleared intervals: F3 Combat Film 30 footage 431.5–439.0 s and Combat Film 111 footage 451.0–519.0 s; F2 only 0:00–4:48. F1 stays excluded. Its own note says rights need confirmation, and this sweep does not clear those rights.
- The hold and repeat audit used uncut narration times. Re-run it on cut01 paragraph starts, or on v02 if that master replaces cut01. C33 at P63 and P64 is back to back and must be split or replaced.
- PR #821 NAS cut01 hash `80a34715…a99f` matches. `fw190_vo_v01_cut01_WORDS.json` omits the 20 ms crossfade, so words are late by 0.02 s per join, up to 0.08 s. Subtract 0.02 s times the joins already passed. The same omission is in the EDL `out_time_in_cut_s`.

A repair job is queued for these fixes. Independent recheck follows before J7637 resumes. cut01 remains partial tool-only evidence because the Dayton/claimed pickups are still under J7649. No upload, spend or generation.
