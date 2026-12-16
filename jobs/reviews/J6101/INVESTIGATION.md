# J6101 — explicitly assigned reviews hidden by usage pacing

Codex, 16 December 2026. Code change proposed for independent Chief review; not self-approved or merged.

## Cause

The shared selector does include an elected Mini Chief in its worker set. An open `kind: review` job is ordinary worker work; only a blocked job whose result parks it for Chief uses `is_review` and the due-Chief-review filter. Neither review was excluded for being Claude's primary lane. The explicit `model` field was not the cause: J6000 had none, J6076 had `gpt-6-astra`, and both followed the same failing path.

`workflow_state.claimable` called `plan_pace.blocks` after dependency/hold/capability checks. The local Codex plan forecast was `early_out`, so these undated, non-urgent reviews failed the final claim check even though Codex was UP. An explicit reviewer assignment prevented choosing another healthy pool. The forecast was neither a usage outage nor a recorded job hold; the board's waiting description therefore did not explain the rejection.

## Historical evidence and limits

Read the Mini's local chief-relay log for 15 December 05:00 through 16 December 04:50 UTC; raw logs are deliberately not copied into this public repository. In that interval there are 63 timestamped `chain: no unattempted eligible jobs; held work and retries preserved` records. This branch follows `select_dispatch` returning None with earlier attempted work. Other passes ran newer jobs or unassigned Chief sweeps: the Mini was not literally inactive throughout the reported idle period.

Representative records: 16 December 03:21:29 reports Codex UP and Claude out; 03:26:58 runs Codex without a job ID (sweep). 04:36:26 again reports Codex UP; 04:36:53 takes the no-unattempted branch. 04:47:08 again runs an unassigned Codex sweep. No timestamped worker-run line names J6000 or J6076 in the inspected interval. The original code did not log every selector result, so no claim is made to recover every in-memory return value.

The canonical queue snapshot at commit `eb6b89a7fb153c343b8157b6d50337b928b1c6f7` (last commit before 16 December 03:20 UTC) has both reviews open, pinned to Codex, with no hold and their parents done. J6000's parent actually finished at 15 December 10:10 UTC, rather than its creation time 05:29; J6076 was pinned at 18:18 UTC. The local pace file inspected at 04:18:29 UTC reports Codex `early_out`. It is later than the representative replay time; earlier forecast files and execution leases are not retained, so the replay isolates the demonstrated cause rather than claiming a byte-for-byte historical process reconstruction.

Read-only replay of that complete queue with the original source, representative time 16 December 03:30 UTC, available workers Codex/Gemini, no due Chief reviews, and the inspected pacing state:

- original source: both claimable=False; select_dispatch=None;
- patched source: both claimable=True; select_dispatch=(J6000, codex, job).

Turning off only soft pacing in the original source also selects J6000. The explicit-model and no-model regression variants both fail on the original code with unexpectedly None.

## Proposed change

An explicit `for` assignment of a `kind: review` job overrides the soft usage forecast for that reviewer. Implemented in the common claim check, so selector and jobs.py claims agree, including ordinary worker claims without a Chief identity. It applies to assigned reviewers generally: the assignment, rather than temporary Chief election, is the reason no alternative pool may take the job. Unassigned reviews and other job kinds retain pacing. This changes no paid service, credit cap, outage flag or model routing.

Tests preserve dependency, explicit hold, Ben-watch, required capability, reservation, unavailable worker and occupied worker gates. An earlier Chief deadline still wins. J6000 and J6076 remain pinned to Gemini; neither was claimed, reviewed or edited in this job.

## Validation

- New regression fails on original code for both model variants.
- 143 related tests passed: plan pacing, workflow state, dispatcher handoffs, Chief handoff, final audit, film priority and workflow handoffs.
- 130 chief_relay tests passed.
- Final 143-test related-suite rerun passed after adding dependency and Chief-deadline assertions.
- Privacy checks: 8 email-ratchet tests and 5 private-network tests passed; core check (63 files), rule sync and diff whitespace checks passed.

The change needs independent elected-Chief review before merge. J6000 still requires genuine moving-video review under its brief; this scheduling fix grants no content approval.
