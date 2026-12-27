J7222 integration of PR #2341 (including #2338).

Imported J7216 into an empty temporary report directory, then imported current main over it to preserve newer reads. Restored original eligibleWatchHoursReadAt because the importer refreshes that timestamp on replay. Structural equality verified: removing only Dambusters 7d produces the exact original Studio object. API detail unchanged. Reports rebuilt with buildFieldOrder/renderReads. No live edits. J6702 guards unchanged.

23 importer/analytics tests and 72 scorecard tests pass. Retention is 75% at elapsed fraction 0.02, about 27 seconds; exact 0:30 unavailable. J7217 PR #693 must reconcile its 80% sample separately. J7219 engaged counts and unknown AVD denominator preserved. J7216 remains held until Chief merges.
