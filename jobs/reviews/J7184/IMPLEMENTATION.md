# Helium routine trial (J7184)

The trial is controlled by `routing.HELIUM_TRIAL_ENABLED` and ends after
10 January 2027 UTC. Hard-lane default remains Neon High. The legacy
`gemini-argon` routing key stays to preserve existing queue entries; its documented
fallback constant now names `gemini-helium-high`, replacing removed Argon High.
The existing operator override remains `AGY_ARGON_MODEL=gemini-helium-high`.

Only structured condition verification jobs (`recheck_of`, exact generated title,
review kind), and explicitly titled “read-only records” assembly/review jobs
qualify. Audio/video inputs, film/listening work, and YouTube operations named
in the title, body, remaining action or required capabilities exclude a job. Generic
review, facts, script, QA, VO and Studio jobs do not qualify. The special
read-only verification/records review exception implements the brief's routine
trial; it grants no review authority. No live Gemini runs or credits used here.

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
