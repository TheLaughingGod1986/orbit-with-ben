# Independent Non-Producer Review: PR #2330 (`J7187` / `J7184` / `J7194`)

- **Verdict:** **FIX** (preserve existing FIX / no-merge hold on PR #2330, `J7187`, and `J7184`)
- **Reviewed PR:** `#2330` (*Trial Helium High on routine Gemini checks through January 10*), branch `macbook/J7184` -> `main`
- **Exact PR head inspected:** `acbdce7deed5996a7ac76bda3278b96f088eeb6c`
- **PR base commit:** `e4861e75bb97d7908b33bb833b31ba60a401db68`
- **Reviewer:** `gemini` (independent non-producer review on the existing Gemini Neon High lane; Helium was not used to validate its own trial)
- **Date:** 2026-12-27 UTC
- **Spend:** £0 (existing subscription only; no live model calls, no merges, no deploys, no job enrolments, no `AGENTS.md` or implementation edits)

---

## 1. Summary of Verdict

All 249 required tests (`test_model_trial`, `test_routing`, `test_jobs`, `test_chief_relay`, `test_channel_ratchet`), `core_sync.py check`, `git diff --check`, and the diff privacy check pass against unchanged `acbdce7deed5996a7ac76bda3278b96f088eeb6c`, and both original false positives from `f55fb8d6` now reject Helium inside `routing.routine_helium_job()`.

However, independent inspection and direct execution of production dispatch paths and live queue/run records surfaced **three concrete blocking defects** (plus three non-blocking hardening/performance items) that require a bounded repair before Chief acceptance and merge:

1. **CRITICAL — Production dispatch bypass of `model_for` (`scripts/macbook_worker.py` + `scripts/routing.py`):** Because `RUNS_ON["gemini-helium-high"] = "gemini"` is added globally while `routing.job_chain()` and `routing.preferred_worker()` do not reject an ineligible `model="gemini-helium-high"` override, **`macbook_worker.pick_agent()` fails open to `gemini-helium-high`** on any kindless unaddressed non-Studio job carrying `model="gemini-helium-high"` — bypassing attestation, film/stage/audio/live-operation exclusions, `HELIUM_TRIAL_ENABLED = False`, and the 10 January 2027 UTC expiry.
2. **HIGH — Four correctness bugs in `scripts/model_trial_report.py`:**
   - Minute-vs-second timestamp mismatch (`jobs.py` writes `YYYY-MM-DDTHH:MMZ`, `chief_relay.py` writes second-precision `finished_at`) drops same-minute reopens (`delta < 0`).
   - Naive substring matching (`"reopened"` / `"corrected"` anywhere in `history[].what`) produces heavy false positives on live production queue history (45 hits across 137 runs on 26–27 Dec 2026, including pin-outage recoveries, scheduled `release-at-time hold` auto-reopens, progress notes, and clean `done:` notes).
   - Reads only active `jobs/queue.json` via raw `json.loads()` instead of `queue_store.load()`, silently dropping history of any trial job archived into `jobs/archive/queue_YYYY-MM.json` before the 10 Jan / 12 Jan reads (`3,075` active vs `7,185` total jobs).
   - Output omits `as_of` and machine-readable counts of incomplete `<48h` cohorts vs mature `>=48h` runs.
3. **MEDIUM — Non-verifier `kind="review"` jobs remain eligible when attested, and `HELIUM_EXCLUDED` omits key hard-lane/live-op terms:** `J7184` specifies *"Never for facts, script, review, qa, vo or anything needing audio_input"* (only generated `'Verify condition'` jobs use `kind="review"`). Currently `helium_excluded()` permits `kind="review"` even when `recheck_of` is absent, and an attested `kind="review"` job checking claims against primary sources returns `True` (neither `fact` singular, `claim`, nor `source` is in `HELIUM_EXCLUDED`).

---

## 2. Detailed Verification Checklist

| # | Requirement (`J7194` / `J7187` / `J7184`) | Status | Evidence / Notes |
|---|---|---|---|
| 1 | Original FP #1: `assembly`, title `"Read-only records check"`, body `"Retitle the live video and change its privacy to public"` | **PASS** | `routing.routine_helium_job()` returns `False` both unscoped and even when given a valid `helium_scope` attestation + matching digest. |
| 2 | Original FP #2: `review`, title `"Verify condition for J1234"`, `recheck_of="J1234"`, `film="019"`, `stage="script"`, body `"Check the signed narration against sources"` | **PASS** | `routing.routine_helium_job()` returns `False`. Generated verifiers for hard/unscoped parents also return `False`. |
| 3 | Explicit attestation binding (`version=1`, `operation="records_read_only"`, `verified_by`, `task_sha256`) & stale/missing scope | **PASS** *(minor note)* | Missing/empty scope fails closed. Mutating any of the 11 `HELIUM_SCOPE_FIELDS` or `hold.{type,condition,requires}` invalidates the digest (`False`). `verified_by` restricted to `{"claude", "codex", "gemini", "chief"}` (`cursor`, `relay`, `claudecode`, `""`, `None` all rejected). Minor gap: `needs`, `ref`, and `repo` are not in `HELIUM_SCOPE_FIELDS` (mutating `needs="studio"` or `ref="https://studio.youtube.com/..."` keeps digest valid). |
| 4 | Current blocked parent scope & hold type | **PASS** *(minor notes)* | Verifiers fail closed for `parent.status` in `open`/`claimed`/`done`/`cancelled`, for `parent.hold.type` outside `{"input", "dependency"}` (`date`, `capability`, `public`, `ben`, `""`, `None` all rejected), for missing/nested/recheck parents, and on `OSError`/malformed queue JSON. See §4 non-blocking notes on disk I/O ordering and `reconcile_holds` metadata hygiene. |
| 5 | Exact generated verifier body | **PASS** | `jobs.reconcile_holds()` and `routing.routine_helium_job()` share `routing.condition_verification_body(parent)`. Any body modification fails closed (`False`). |
| 6 | Hard `facts` / `script` / ordinary `review` / `qa` / `vo` exclusions | **FAIL** *(ordinary `review`)* | `facts`, `script`, `qa`, `vo`, `studio`, `listing`, `chart`, `thumb`, `image`, `video`, `chief` are all hard-excluded by `kind not in {"assembly", "review"}`. **Gap (Finding 3):** non-verifier `kind="review"` jobs (`recheck_of` absent) are allowed when attested, and `HELIUM_EXCLUDED` lacks `fact` (singular), `claim`/`claims`, `source`/`sources`, `VO`, `video`, `merge`, `delete`, `Buffer`. |
| 7 | Film/media and live-operation exclusions | **FAIL** *(via bypass)* | Enforced inside `routine_helium_job()` for `film`, `films`, `stage`, `required_capabilities`, `review_of`, `hold.requires`, and `HELIUM_EXCLUDED` keywords — **but completely bypassed on MacBook dispatch** when a kindless job specifies `model="gemini-helium-high"` (Finding 1). |
| 8 | Explicit `model="gemini-helium-high"` override rejection | **FAIL** | Enforced inside `routing.model_for()`, **but NOT enforced in `routing.job_chain()`, `routing.preferred_worker()`, `routing.next_lane()`, `routing.lane_fits()`, or `macbook_worker.pick_agent()`** (Finding 1). |
| 9 | Expiry after 2027-01-10 UTC, `HELIUM_TRIAL_ENABLED` switch, `lane_ok` model availability | **FAIL** *(via bypass)* | All three work correctly inside `routine_helium_job()` / `model_for()` (`2027-01-10` -> `True`, `2027-01-11` -> `False`, switch `False` -> `False`, `lane_ok` `False` -> falls back to Neon). **Bypassed** in `macbook_worker.pick_agent()` for kindless `model="gemini-helium-high"` (Finding 1). |
| 10 | Report & run timing changes (`model_trial_report.py`, `chief_relay.py:log_run`) | **FAIL** | `chief_relay.py:log_run()` accurately records elapsed `minutes` and `finished_at` on Mini runs (note: `macbook_worker.py` does not write `runs.jsonl`). `model_trial_report.py` has 4 concrete correctness defects (Finding 2). |
| 11 | Production dispatch paths that can bypass `model_for` | **FAIL** | `macbook_worker.py:pick_agent()` lines 394–398 bypasses `model_for` (fail-open for kindless `model="gemini-helium-high"`; also never activates Helium for valid unaddressed routine jobs on MacBook). `chief_relay.py` calls `model_for` at lines 2881 & 3450, but `reroute_work()` / `walk_on()` / `select_dispatch()` call `routing.next_lane()` / `routing.preferred_worker()`, which honour rejected `model="gemini-helium-high"` on kindless jobs. |
| 12 | Privacy, `AGENTS.md`, `core_sync`, zero auto-enrolment | **PASS** | Full PR diff scanned: 0 personal emails, LAN IPs, tokens, secrets, or local home paths. `AGENTS.md` untouched (0 diff lines); proposed replacement text is in PR description only. `core_sync.py check` passes (`63 shared files`). 0 existing jobs in `jobs/queue.json` carry `helium_scope`, `helium_parent_scope`, `model="gemini-helium-high"`, or qualify for `routine_helium_job()`. `AGY_ARGON_FALLBACK == "gemini-helium-high"`, `AGY_ARGON_MODEL == "gemini-4-neon-high"`. |

---

## 3. Concrete Findings and Reproducers (Run on Unchanged `acbdce7dee`)

### Finding 1 (CRITICAL): `macbook_worker.pick_agent()` and `routing.job_chain()` / `preferred_worker()` bypass `model_for()` and all Helium safeguards

**Where:**
- `scripts/routing.py:106-108` (`RUNS_ON["gemini-helium-high"] = "gemini"`, `CLI_MODEL["gemini-helium-high"] = "gemini-helium-high"`)
- `scripts/routing.py:383-387` (`job_chain()`) and `scripts/routing.py:450-452` (`preferred_worker()`)
- `scripts/macbook_worker.py:394-398` (`pick_agent()`)

**Why:**
`model_for()` strips an ineligible `model="gemini-helium-high"` override (lines 438–440), but `job_chain()` and `preferred_worker()` do not. For any job without a recognised `kind`, `job_chain()` returns `[("gemini", "gemini-helium-high")]`. On the MacBook worker's unaddressed non-Studio branch, `pick_agent()` iterates `routing.job_chain(job)` and returns `(a, m)` directly without calling `routing.model_for(job, a)`, and `agent_cmd()` passes `--model gemini-helium-high` straight to `agy`.

**Reproducer (executed against unchanged `acbdce7deed5996a7ac76bda3278b96f088eeb6c`):**
```python
import routing, macbook_worker

bypass_job = {
    "id": "J9999",
    "title": "Retitle the live video and change its privacy to public",
    "body": "Retitle the live video and change its privacy to public",
    "film": "019",
    "stage": "script",
    "required_capabilities": ["audio_input"],
    "model": "gemini-helium-high",
}

routing.model_for(bypass_job, "gemini")                      # -> '' (rejected)
routing.job_chain(bypass_job)                                # -> [('gemini', 'gemini-helium-high')]
routing.preferred_worker(bypass_job, {"codex", "gemini"})    # -> 'gemini'
routing.next_lane(bypass_job, "claude", {"codex", "gemini"}) # -> ('gemini', 'gemini-helium-high')
macbook_worker.pick_agent(bypass_job, ["codex", "gemini"])   # -> ('gemini', 'gemini-helium-high')  <-- BYPASS!

routing.HELIUM_TRIAL_ENABLED = False
macbook_worker.pick_agent(bypass_job, ["gemini"])            # -> ('gemini', 'gemini-helium-high')  <-- BYPASSES SWITCH & EXPIRY!
```
`macbook_worker.agent_cmd("gemini", "TEST", "gemini-helium-high")` then constructs `[..., '--model', 'gemini-helium-high', '-p', 'TEST']`.

Additionally, for a **valid** attested routine job with `kind="assembly"` and no `for`, `macbook_worker.pick_agent(valid, ["gemini"])` returns `('gemini', 'gemini-agy')` instead of `('gemini', 'gemini-helium-high')` because that branch skips `routing.model_for(job, a)`.

**Required fix:**
1. In `scripts/routing.py:job_chain()` and `preferred_worker()`, strip `m = ""` when `m == "gemini-helium-high" and not routine_helium_job(job)` so no caller (`next_lane`, `lane_fits`, `preferred_worker`, `reroute_work`, `walk_on`, `macbook_worker`) can observe a rejected Helium override.
2. In `scripts/macbook_worker.py:pick_agent()`, resolve the returned model via `routing.model_for(job, a)` on the `job_chain` loop branch (matching the `pin`, `is_studio_job`, and `addressed` branches).
3. Add regression tests in `scripts/test_model_trial.py` covering `job_chain`, `preferred_worker`, `next_lane`, and `macbook_worker.pick_agent` for both the bypass case (switch off / expired / excluded) and valid attested routine jobs.

---

### Finding 2 (HIGH): Four correctness defects in `scripts/model_trial_report.py`

**Where:** `scripts/model_trial_report.py:18-47`

**Defect 2a — Same-minute timestamp truncation drops immediate reopens:**
`jobs.py` records `history[].at` at minute precision (`YYYY-MM-DDTHH:MMZ`, seconds = `00`), whereas `chief_relay.py:log_run()` writes `finished_at` at second precision (`YYYY-MM-DDTHH:MM:SSZ`). Any reopen logged in the same UTC minute as `finished_at` has `stamp(h['at']) - start < 0` and is silently dropped.

*Reproducer:*
```python
from model_trial_report import summarize
runs = [{"at": "2027-01-01T10:00:00Z", "finished_at": "2027-01-01T10:05:35Z",
         "job": "J1", "cli_model": "gemini-helium-high", "minutes": 5.58}]
jobs = [{"id": "J1", "history": [{"at": "2027-01-01T10:05Z", "by": "codex", "what": "reopened: wrong count"}]}]
summarize(runs, jobs)
# Actual:   {'gemini-helium-high': {'runs': 1, 'minutes': 5.58, 'unknown_minutes': 0, 'jobs_reopened_or_corrected_48h': 0}}
# Expected: jobs_reopened_or_corrected_48h == 1
```

**Defect 2b — Substring matching on `history[].what` produces heavy false positives on live queue history:**
Line 31 checks `any(word in h.get('what', '').lower() for word in ('reopened', 'corrected'))`. Running `summarize()` against the live `runs.jsonl` and `jobs/queue.json` (137 runs from 2026-12-26T00:00Z onward) produced **45 triggered hits**, the majority of which are NOT post-run job reopens/corrections:
- Relay pin-outage recoveries: `"opened to any worker in its chain (preferred claudecode): pin to claude reopened: Claude said it's out..."` (`J7053`, `J7056`, `J7060`, `J7090`, `J7092`)
- Scheduled date-hold auto-releases: `"reopened: its start time 2026-12-26T10:00:00Z has come (release-at-time hold)"` (`J6936`)
- Ordinary progress notes: `"step 3 of 4 done: Reopened family page, Fairlop PDF..."` (`J7094`)
- Clean completion notes mentioning the word `"corrected"` (reproduced both on legacy rows lacking `finished_at` where `start = run['at']` precedes the run's own `done:` line, and on multi-run jobs where a later `done:` note says `"done: Chief accepted corrected report"` -> returns `jobs_reopened_or_corrected_48h: 1`).

**Defect 2c — Misses archived jobs (`jobs/archive/queue_YYYY-MM.json`):**
Line 46 calls `json.loads(a.queue.read_text())` instead of `queue_store.load(a.queue)`. On `acbdce7dee`, `json.loads("jobs/queue.json")` loads `3,075` active jobs while `queue_store.load("jobs/queue.json")` loads `7,185` jobs including `jobs/archive/queue_2026-{10,11,12}.json`. Trial jobs completed during 27–31 Dec that compact into `jobs/archive/` before the 10 Jan / 12 Jan readout will be silently omitted from reopen/correction counting.

**Defect 2d — Incomplete 48-hour cohorts are not tracked in report output:**
`summarize()` does not accept an `as_of` timestamp or report how many runs in each model's window have `<48h` of elapsed follow-up (`immature_48h_runs` vs `mature_48h_runs`), so the 10 January interim read mixes incomplete and mature cohorts into a single count with no machine-readable cohort split.

**Required fix:**
1. Load jobs via `queue_store.load(a.queue)` (with fallback to plain JSON when no archive exists in unit tests).
2. Floor `start` to the minute (or compare minute-precision history timestamps against `start.replace(second=0, microsecond=0)` when `len(h['at']) <= 17`) so same-minute reopens are not dropped.
3. Match structured reopen/correction history actions (e.g., `what == "reopened"` or `what.startswith("reopened:")` excluding relay auto-release date holds `release-at-time hold`, plus explicit correction history entries rather than arbitrary substrings in `step ... done:`, `done:`, `blocked:`, or `opened to any worker ... pin to ... reopened`).
4. Add `as_of` (defaulting to current UTC) and per-model `mature_48h_runs` / `immature_48h_runs` counts to `summarize()` output, plus unit tests for all four cases.
5. Note in `IMPLEMENTATION.md` that `runs.jsonl` captures Mini relay runs (`chief_relay.py`), not MacBook worker runs (`macbook_worker.py`).

---

### Finding 3 (MEDIUM): Ordinary non-verifier `kind="review"` jobs remain eligible when attested, and `HELIUM_EXCLUDED` misses hard-lane/live-op terms

**Where:** `scripts/routing.py:115-117`, `135`, `165-166`

**Why:**
`J7184` states: *"'Verify condition' jobs and read-only records jobs that Gemini runs use gemini-helium-high... Never for facts, script, review, qa, vo or anything needing audio_input, and never for a job that changes something on YouTube."*
In `scripts/routing.py`, `helium_excluded()` permits `kind in {"assembly", "review"}` even when `not job.get("recheck_of")`. While unscoped ordinary reviews fail closed, any non-verifier `kind="review"` job given an attestation returns `True` — including a claims/sources check because `HELIUM_EXCLUDED` matches `facts` (plural) but not `fact` (singular), `claim`/`claims`, or `source`/`sources`.

*Reproducer:*
```python
import datetime as dt, routing
src_rev = {
    "id": "J8890", "kind": "review",
    "title": "Verify historical claims against sources",
    "body": "Check every claim and date in the draft against primary sources.",
}
src_rev["helium_scope"] = dict(
    version=1, operation="records_read_only", verified_by="codex",
    task_sha256=routing.helium_scope_digest(src_rev),
)
routing.routine_helium_job(src_rev, dt.date(2027, 1, 10))  # -> True
```

**Required fix:**
1. Restrict non-verifier jobs (`not job.get("recheck_of")`) to `kind == "assembly"` so `kind == "review"` can only ever qualify as an exact generated condition verifier (`recheck_of` set).
2. Expand `HELIUM_EXCLUDED` defense-in-depth terms to cover `\bfacts?\b`, `\bclaims?\b`, `\bsources?\b`, `\bvo\b`, `video`, `mp4`, `wav`, `mp3`, `merge`, `delete`, `buffer`, `description`, `tags`, `pinned comment`, `deploy`.

---

## 4. Non-Blocking Hardening & Performance Observations (Recommended in Same Repair)

1. **Avoid 18 MB `jobs/queue.json` reads for unscoped verifiers (`scripts/routing.py:169-175`):** `routine_helium_job()` currently reads and JSON-parses the entire 18.1 MB `jobs/queue.json` from disk whenever `parents is None` on any `Verify condition for ...` job, *before* checking whether `job.get("helium_parent_scope")` is even present. Short-circuiting on `if not isinstance(job.get("helium_parent_scope"), dict): return False` before opening `jobs/queue.json` avoids repeated 18 MB disk reads on every ordinary verifier dispatch.
2. **Include `needs` and `ref` in `HELIUM_SCOPE_FIELDS` (`scripts/routing.py:113-114`) and scan `ref` in `helium_excluded()`:** Mutating `needs="studio"` or `ref="https://studio.youtube.com/video/abc/edit"` currently preserves the `task_sha256` digest.
3. **Propagation hygiene in `scripts/jobs.py:806`:** `reconcile_holds()` copies `task["helium_parent_scope"] = dict(parent["helium_scope"])` whenever `routine_helium_job(parent, ...)` is `True`, even if `parent["hold"]["type"]` is `"public"` or `"date"`. Dispatch still rejects it (`hold.get("type") in {"input", "dependency"}`), so it does not fail open, but checking `(parent.get("hold") or {}).get("type") in {"input", "dependency"}` in `reconcile_holds()` avoids writing misleading metadata onto ineligible verifiers.

---

## 5. Exact Commands and Verification Results (Unchanged PR #2330 Head)

All checks below ran in a clean detached worktree at exact commit `acbdce7deed5996a7ac76bda3278b96f088eeb6c` (`git status --short` empty before and after):

| Check | Exact Command | Result |
|---|---|---|
| Head & clean state | `git rev-parse HEAD && git status --short` | `acbdce7deed5996a7ac76bda3278b96f088eeb6c`, clean |
| Model trial suite | `PYTHONPATH=scripts python3 -m unittest scripts/test_model_trial.py` | `Ran 7 tests in 0.014s — OK` |
| Routing suite | `PYTHONPATH=scripts python3 -m unittest scripts/test_routing.py` | `Ran 16 tests in 0.156s — OK` |
| Queue suite | `PYTHONPATH=scripts python3 -m unittest scripts/test_jobs.py` | `Ran 80 tests in 0.050s — OK` |
| Relay suite | `PYTHONPATH=scripts python3 -m unittest scripts/test_chief_relay.py` | `Ran 133 tests in 51.126s — OK` |
| Channel ratchet | `PYTHONPATH=scripts python3 -m unittest scripts/test_channel_ratchet.py` | `Ran 13 tests in 0.974s — OK` |
| Core sync | `python3 scripts/core_sync.py check` | `core OK (63 shared files)` (exit 0) |
| Diff hygiene | `git diff --check origin/main...HEAD` | Clean (exit 0) |
| `AGENTS.md` unchanged | `git diff origin/main...HEAD -- AGENTS.md` | 0 lines changed |
| Additional regression check | `PYTHONPATH=scripts python3 -m unittest scripts/test_email_ratchet.py scripts/test_macbook_worker.py` | `Ran 105 tests in 18.678s — OK` |
| Privacy scan of full diff | Regex scan of `git diff origin/main...HEAD` for personal emails, RFC1918 IPs, API tokens/secrets, local home paths | 0 hits |

---

## 6. Hold Status & Required Next Steps

- **PR #2330 (`acbdce7deed5996a7ac76bda3278b96f088eeb6c`), `J7187`, and `J7184` remain HELD (FIX / do not merge).**
- A bounded implementation repair job has been queued against PR #2330 covering Findings 1–3 (and §4 cleanup items), preserving the no-merge hold and requiring a fresh independent non-producer review plus elected-Chief acceptance before merge.
- No implementation code, `AGENTS.md`, live service, or existing queue job was modified by this review.
