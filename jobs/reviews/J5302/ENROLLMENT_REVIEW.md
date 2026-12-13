# J5302 — independent enrollment review, 13 December 2026

Codex covering as elected acting Chief and non-producer reviewer. **FIX: do not enroll or merge PR #1946 yet.** The timing and sample evidence reproduce, but the production builder needs one bounded safety repair before authorization. No Short PASS, production render or UAT release.

## Evidence checked

Read J5302 body, result and full history, J4944 independent FIX and repair brief, accepted J5301 tooling, and the prior J5302 timing ruling. Reviewed owner-authored PR #1946 at `6b2dddfccaeb9c67c4e295c50184f70ffa74a36e`, based on main, including its complete builder and component/evidence files. The studio thread since the 06:13 worker handoff has no intervening Chief decision on this candidate. Chief status reconfirmed Codex before ruling. J5302 remained blocked during review; its worker progress remains 1/3.

Independently ran prepare-enrollment against the actual working-film inputs with the existing owb-cg Python environment. The system Python lacked numpy; no dependency installation was needed. Exact results:

- Declaration digest `814507353968289c76be2f4d3736a5fad729ff6ce5a77b3cd925cb1df18cad50`.
- Cuts digest `b0973f81b7ca4c4871184bca6b0af2695efbd679456b55b08797e61c06b3a41d`.
- Source preflight succeeds under the explicitly temporary test registry, eligible final cut 8; tracked registry unchanged and empty. Zero reuse failures on nine rows.
- Opening overlay/grain source-correspondence MAE 4.9431 and 1.8670; return 0.1844 and 0.2920, below the unchanged 8 threshold.
- Number onsets remain frames 242 and 271, within one frame of the inherited 8.08 s and 9.02 s words. Graphic ends at 9.30 s, before the 9.50 s title. Return is 18 frames after the last word.
- Viewed independently reproduced full-size composited frames 242 and 271: readable separated labels, actual Neptune/Pluto imagery, no label clipping. The KUIPER BELT glyph-height measurement is 67 px. These are still-image observations, not sound or motion approval.

The existing terminal-loop suite passes: 64 tests. These include expected rejection fixtures; they do not test the new builder scratch handling.

## Required fix before enrollment

**P1 — unguarded recursive deletion in production mode**, builder lines 984–989 at the reviewed head. After source preflight, run_render creates the v03 export directory and executes `shutil.rmtree(scratch)` whenever the caller's scratch path already exists. main resolves that path, but neither function verifies that it is disposable local scratch or disjoint from the film and input paths. Passing the film directory itself as scratch reaches recursive deletion of that film after valid enrollment; a symlink resolving there has the same problem. An existing unrelated scratch directory is also silently erased. This conflicts directly with preservation of old media and the no-NAS-deletion instruction.

Verified with a temporary sentinel directory and mocks only: source setup/preflight were stubbed successful and rmtree was intercepted with an exception. Calling run_render with film equal to scratch attempted to delete the film root. The sentinel survived; no deletion or production render was performed. This is a demonstrated control-flow defect, not a claim that media has already been lost.

The assembly worker must:

1. Remove automatic recursive cleanup of caller-supplied scratch. Use a fresh, exclusively created job directory and fail if it already exists; never clear it on retry.
2. Validate the resolved scratch/output relationship before creating the v03 export directory or copying anything: reject film/input/export paths, their ancestors and descendants, and symlink aliases; require scratch under the configured local scratch root. A failed invocation must leave old media and exports unchanged.
3. Add focused rejection tests with sentinels for existing scratch, film-root alias, ancestor and symlink alias, plus one valid fresh local scratch case. Ensure rejection precedes any output mutation.
4. Update PR #1946 and its handoff, rerun bounded preparation and canonical hashes, and request independent enrollment review of the new exact head. Keep the already verified timing/framing/word map unless a test exposes a defect. No repeated source search or Short 4 work.

## Concrete continuation

J5302 resumes only its existing second step: this focused builder fix and renewed exact-cut review. Preserve the original three-step plan and 1/3 progress. This is immediately actionable worker work, not an external wait. Do not enroll the current head, merge it, or start production based on this review. After independent acceptance and registry merge, step 3 remains the new v03 render, all seven unchanged gates, E1/caption/splice/phone/fresh-title/full-decode/NAS-checksum evidence, then independent non-producer review of the actual master. Ben's final watch covers sound and motion.

J4931 and its existing hold/check date remain untouched. Preserve v01/v02, rejected Short 4 and every failed-gate record. Zero spend, upload, schedule, privacy, Buffer or UAT change. No audio or moving-video input capability claimed. The Mini offloader was already running; no duplicate offload was started.
