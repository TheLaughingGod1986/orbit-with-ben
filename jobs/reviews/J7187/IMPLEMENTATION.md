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
