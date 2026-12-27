# J7187 correction for PR 2330

Implemented on top of reviewed head f55fb8d6f175008007d641ad2af9bdffd18eff71.

Title-only eligibility is removed. A routine records job now needs an explicit
reviewer attestation tied to its task content. Film/stage, hard-lane work, media
inputs and live changes remain excluded even with an attestation. Generated
verifiers copy only valid scope and re-read the current blocked parent at dispatch;
missing/stale scope or altered generated instructions reject Helium. The exact
existing verifier body is shared between generation and validation. An explicit
Helium model override cannot restore a rejected lane through job_chain.

The attestation is a reviewer record, not an authentication mechanism. This change
does not enrol any current queue jobs. Operational fields such as progress time
and next check time do not invalidate scope; task text, kind, media links and the
hold condition do. Reviewer instructions are in J7184/IMPLEMENTATION.md.

Validation: test_model_trial 7, test_routing 16, test_jobs 80,
test_chief_relay 133, test_channel_ratchet 13; all passed. Final relay suite ran
against unchanged source. core_sync check and git diff --check passed.
AGENTS.md unchanged. GBP 0; no live model calls, deployment or YouTube changes.

Return for independent Chief review; do not merge this implementation on its
producer's own ruling. J7184 remains held. After approval and merge, arrange the
10 January interim trial read and 12 January mature 48-hour read; neither is an
approval to expand scope or extend the trial.

## J7200 repair (after independent Gemini review J7194, FIX)

Repairs PR 2330 head acbdce7deed5996a7ac76bda3278b96f088eeb6c against the
three blocking findings in jobs/reviews/J7187/INDEPENDENT_REVIEW.md (PR 2332).

1. Dispatch bypass closed. `routing.rejected_helium_stripped()` is read by
   `job_chain()` and `preferred_worker()`, so `next_lane`, `lane_fits`,
   chief_relay reroute/walk-on and the MacBook worker never see a rejected
   `model="gemini-helium-high"`. `macbook_worker.pick_agent()` resolves its
   chain-loop model through `routing.model_for(job, a)` (the MacBook Claude
   mapping is unchanged), so the switch, expiry and exclusions apply there too
   and a valid attested routine job does get Helium on the MacBook.
2. `model_trial_report.py`: jobs load through `queue_store.load()` (active queue
   plus jobs/archive; plain JSON when no archive); minute-precision history
   stamps compare against the run end floored to the minute; only structured
   events count (`reopened` / `reopened: ...` not from a release-at-time hold,
   or a note that leads with correct/corrected/correction); output carries
   `as_of` and per-model `mature_48h_runs` / `immature_48h_runs`.
   runs.jsonl records Mini relay runs only (chief_relay.py log_run);
   MacBook worker runs are not in it, so the trial read covers Mini runs only.
3. Non-verifier jobs must be `kind == "assembly"`; `kind == "review"` qualifies
   only as an exact generated condition verifier. HELIUM_EXCLUDED adds
   fact/claim/source (singular and plural), VO, video, mp4/wav/mp3, merge,
   delete, buffer, description, tags, pinned comment and deploy. Verifiers with
   a missing or non-dict `helium_parent_scope` return before the queue read.
   `needs` and `ref` are in HELIUM_SCOPE_FIELDS and `ref` is scanned.
   `jobs.reconcile_holds()` copies parent scope only for hold type input or
   dependency.

Validation (unchanged source): test_model_trial 19, test_routing 16, test_jobs 80,
test_chief_relay 133, test_macbook_worker 97, test_channel_ratchet 13,
test_email_ratchet 8; all passed. core_sync check (63 shared files) and
git diff --check passed. AGENTS.md unchanged; no queue job enrolled; GBP 0.
FIX/no-merge hold on PR 2330, J7187 and J7184 stays until independent
non-producer review and elected-Chief acceptance.
