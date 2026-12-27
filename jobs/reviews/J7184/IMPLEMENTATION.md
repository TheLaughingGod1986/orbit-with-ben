# Helium routine trial (J7184)

The trial is controlled by `routing.HELIUM_TRIAL_ENABLED` and ends after
10 January 2027 UTC. Hard-lane default remains Neon High. The legacy
`gemini-argon` routing key stays to preserve existing queue entries; its documented
fallback constant now names `gemini-helium-high`, replacing removed Argon High.
The existing operator override remains `AGY_ARGON_MODEL=gemini-helium-high`.

J7187 correction: titles never enrol a job. Records assembly/review work needs an
explicit `helium_scope` reviewer attestation: `version: 1`,
`operation: "records_read_only"`, `verified_by` naming the actual studio reviewer,
and `task_sha256` from `routing.helium_scope_digest(job)`. Review the whole task
before recording this scope in the queue; do not bulk-enrol by keyword. The digest
covers task text, kind, film/stage links, input requirements and hold condition;
editing these invalidates the attestation. It detects stale scope, not a forged
reviewer identity. No existing queue jobs are enrolled by this implementation.

Generated condition checks inherit only a valid parent's scope. At dispatch they
must match the unchanged generated body and copied parent attestation, and the
current queue parent must still be blocked, explicitly scoped, and routine. Only
input/dependency conditions qualify. Missing/unreadable parents, stale scope,
film/stage links, media requirements, facts, scripts, QA, VO, ordinary unscoped
reviews and live operations fail closed to the usual hard lane. The standard
verifier boilerplate is validated exactly rather than removing prohibition words
from arbitrary instructions. Explicit Helium overrides cannot bypass the filter.
The switch, expiry and model availability still apply. The review exception grants
no extra authority. No live Gemini runs or credits used here.

Read on 10 January:

```
python3 scripts/model_trial_report.py --runs ~/_desk/state/chief/runs.jsonl --queue jobs/queue.json
```

The default window is 27 December through 10 January UTC (override `--since` /
`--until`). Durations are now recorded in minutes, including failed runs. Older
runs with no duration are counted separately as unknown. Reopened/corrected jobs
are unique per model, matched to timestamped history within 48 hours of the recorded completion (legacy rows use their run timestamp).
These are observed signals, not proof the model caused a correction; unrecorded
corrections cannot be counted. Runs less than two days old have incomplete
follow-up, so the final 10 January cohort matures on 12 January. The reporter
reads queue history and logs without changing either.

AGENTS.md is unchanged. The proposed exact replacement wording is in the PR.
The Chief must review and merge before deployment.
