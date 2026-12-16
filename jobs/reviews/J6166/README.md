# J6166: MacBook Codex CLI 0.177.4 -> 0.178.0 with tested rollback (receipt)

Worker: `macbook` (MacBook slot 1, Gemini `agy` lane — no Codex self-upgrade or fallback), 16 Dec 2026. Spend: GBP 0 (plan usage only). No API key, login, or plan change (`codex login status`: `Logged in using ChatGPT`, unchanged before install, after install, and after rollback-and-reinstall).

**Review requested:** Elected Chief review and merge of this PR is requested. No audio or moving-video capabilities were manually granted (`scripts/capability_probe.py` / relay probes govern native audio capability; `localVideo` remains unsupported in Mini tests).

## 1. Idle window and pause lifecycle

All maintenance steps ran inside a single Python runner with a `try/finally` cleanup guard so any failure or early exit restores only a pause created by this run and never removes a pre-existing pause.

- Pre-existing pause check: `~/_desk/state/macbook-worker.pause` was **absent** before the run (`existed_before: false`).
- Pause created atomically by this run (`O_CREAT | O_EXCL`): `2026-12-16T17:47:21Z` (`created_by_run: true`, `present_after_create: true`).
- Post-pause idle recheck (`2026-12-16T17:47:21Z`):
  - Slot 1 lock (`~/_desk/state/macbook-worker.lock`): **locked** only by this run's own ancestor `macbook_worker.py` (`pid 42045`, `is_ancestor: true`) driving Gemini (`agy`) on `J6166`.
  - Slot 2 lock (`~/_desk/state/macbook-worker-2.lock`): **unlocked** (idle).
  - Active `codex exec` or CLI `codex` processes: **none** (`codex_exec_procs: []`, `cli_codex_procs: []`). No running job or process was killed or interrupted.
- Pause held continuously through pre-check, initial install, round-1 smokes, policy check, tested rollback and reinstall, round-2 smokes, model discovery, and both-slot reads (`pause_still_held: true` verified at `2026-12-16T17:47:59Z`).
- Pause restoration in `finally:` (`2026-12-16T17:47:59Z`): removed only this run's pause file (`removed_by_run: true`, `present_after_restore: false`), and independently verified absent afterward (`ls: /Users/ben/_desk/state/macbook-worker.pause: No such file or directory`).

Full structured timestamps and checks: `summary.json`.

## 2. Pinned global npm upgrade and tested rollback

- **Before (`17:47:23Z`):**
  - `which codex`: `/opt/homebrew/bin/codex` -> `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js`
  - `codex --version`: `codex-cli 0.177.4` (exit 0)
  - `npm root -g`: `/opt/homebrew/lib/node_modules` (exit 0)
  - `npm ls -g @openai/codex --depth=0`: `@openai/codex@0.177.4` (exit 0)
  - `codex login status`: `Logged in using ChatGPT` (exit 0)
- **Initial install command:** `npm i -g @openai/codex@0.178.0` (exact pinned version, stdin closed, non-interactive)
  - Result: exit 0 in `4.56 s` (`changed 2 packages in 4s`, `npm_install.txt`).
  - Verified `codex --version`: `codex-cli 0.178.0` (exit 0); `npm ls -g @openai/codex --depth=0`: `@openai/codex@0.178.0`; `codex login status`: `Logged in using ChatGPT` (exit 0).
- **Tested rollback (`17:47:41Z` – `17:47:48Z`, `rollback_test.txt`):**
  - Verified zero lingering CLI `codex` processes after round-1 smoke tests exited.
  - Rolled back: `npm i -g @openai/codex@0.177.4` -> exit 0 in `1.57 s` (`changed 2 packages in 2s`); verified `codex --version`: `codex-cli 0.177.4` and studio `execpolicy` PASS (`execpolicy_rollback.txt`).
  - Reinstalled target: `npm i -g @openai/codex@0.178.0` -> exit 0 in `1.43 s` (`changed 2 packages in 1s`); verified `codex --version`: `codex-cli 0.178.0`, `npm ls -g @openai/codex --depth=0`: `@openai/codex@0.178.0`, and `codex login status`: `Logged in using ChatGPT`.

## 3. Sequential unattended smoke tests (exact MacBook worker flags)

Verified the exact invocation built by `scripts/macbook_worker.py` `agent_cmd("codex", ...)`:
```
/opt/homebrew/bin/codex exec -m <model> --approve-for-me -c sandbox_workspace_write.network_access=true \
  --add-dir /Users/ben/_desk/worker/history-of-science \
  --add-dir /Users/ben/_desk/worker/ww2-channel \
  --add-dir /Users/ben/_desk \
  --add-dir /Volumes/data/studio-live \
  "Reply with exactly one line: SMOKE-OK"
```

Run sequentially from a fresh git-initialized scratch folder (`/Users/ben/_desk/scratch/j6166/smoke_scratch`) with `stdin=DEVNULL` while the shared pause was held — both after initial install (round 1) and again after the tested rollback + reinstall (round 2) (`exec_results.txt`, `exec_*.out`, `exec_*.err`):

| round | model | exit | time | stdout | tokens |
|---|---|---:|---:|---|---:|
| 1 (pre-rollback) | `gpt-6.1-sol` | 0 | 6.54 s | `SMOKE-OK` | 11,316 |
| 1 (pre-rollback) | `gpt-6-astra` | 0 | 4.82 s | `SMOKE-OK` | 11,252 |
| 2 (post-rollback) | `gpt-6.1-sol` | 0 | 4.47 s | `SMOKE-OK` | 11,316 |
| 2 (post-rollback) | `gpt-6-astra` | 0 | 5.15 s | `SMOKE-OK` | 11,252 |

All four runs reported `OpenAI Codex v0.178.0`, `approval: on-request`, `sandbox: workspace-write` with all four `--add-dir` paths and `(network access enabled)`, and exited cleanly before the next step. `codex exec --help` has zero diff between `0.177.4` and `0.178.0` (`exec_help_diff.txt`).

## 4. Studio execpolicy rules check

Ran `python3 jobs/reviews/J5831/policy_check.py` (which only calls `codex execpolicy check --rules <file>` and executes nothing) on every `~/.codex/rules/*.rules` file (`default.rules`, `studio-no-server-merge.rules`) before upgrade (`execpolicy_0_177_4.txt`), after initial upgrade (`execpolicy_0178_round1.txt`), during rollback (`execpolicy_rollback.txt`), and after reinstall (`execpolicy_0178.txt`). Output is identical across all four checks:

- `studio-no-server-merge.rules :: gh pr merge 1` -> exit 0, `"decision":"forbidden"`, justification `"Use scripts/safe_pr_merge.py for a local studio-role merge; Chief authority required."`
- `studio-no-server-merge.rules :: git status` -> exit 0, `{"matchedRules":[]}`
- `default.rules` -> exit 0, `{"matchedRules":[]}` for both probes.

## 5. Model discovery (`codex debug models`)

Full pre/post catalog fields are in `models_summary.json`:

- **0.177.4 (before):** 13 models.
- **0.178.0 (after):** 13 models (same slugs, no additions or removals).
- **`gpt-6.3-astra` confirmed listed on the MacBook under `codex-cli 0.178.0`:**
  - `slug: "gpt-6.3-astra"`, `display_name: "GPT-6.3-Astra"`, `visibility: "list"`, `input_modalities: ["text", "image", "audio"]`, `default_reasoning_level: "medium"`, `supported_in_api: true`.
- Capability note: listing `audio` in CLI metadata does **not** grant studio audio capability — native audio capability requires fresh relay probes, and `localVideo` remains unsupported in Mini tests. Nothing in `routing.py` or capability registries was modified.

## 6. Both-slot executable and version reads

Verified while `~/_desk/state/macbook-worker.pause` was still held (`2026-12-16T17:47:59Z`), using each slot's own `scripts/macbook_worker.py` with the launchd `PATH` (`/Users/ben/.local/bin:/Users/ben/.npm-global/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin`) and clean slot repo env:

| slot | agent_id | studio checkout | `find_bin('codex')` | realpath | `--version` |
|---|---|---|---|---|---|
| 1 | `macbook` | `/Users/ben/_desk/worker/orbit-with-ben` | `/opt/homebrew/bin/codex` | `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js` | `codex-cli 0.178.0` (exit 0) |
| 2 | `macbook-2` | `/Users/ben/_desk/worker/slot2/orbit-with-ben` | `/opt/homebrew/bin/codex` | `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js` | `codex-cli 0.178.0` (exit 0) |

Both slots share the single global Homebrew npm install and resolve `codex-cli 0.178.0` with their expected per-slot `--add-dir` paths.
