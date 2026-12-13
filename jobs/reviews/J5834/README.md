# J5834: MacBook Codex CLI 0.165.0 -> 0.177.4 (receipt)

Worker: `macbook-2` (MacBook slot 2, Gemini `agy` lane — no Codex fallback), 13 Dec 2026. Spend: GBP 0. No API key, login, or plan prompt appeared (`codex login status`: `Logged in using ChatGPT`, unchanged before and after install).

**Review requested:** Elected Chief review of this final receipt is requested before merging this PR.

## 1. Idle window and pause lifecycle

All maintenance steps ran inside a single Python runner with a `try/finally` cleanup guard so any failure or early exit would restore only a pause created by this run.

- Pre-existing pause check: `~/_desk/state/macbook-worker.pause` was **absent** before the run (`existed_before: false`).
- Pause created by this run (`O_CREAT | O_EXCL`): `2026-12-13T23:45:10Z` (`created_by_run: true`, `present_after_create: true`).
- Post-pause idle recheck (`2026-12-13T23:45:10Z`):
  - Slot 1 lock (`~/_desk/state/macbook-worker.lock`): **unlocked** (idle; slot 1 finished its prior `jobs.py next` tick cleanly before pause).
  - Slot 2 lock (`~/_desk/state/macbook-worker-2.lock`): **locked** only by this run's own `macbook_worker.py` parent (`pid 80735`) driving Gemini (`agy`) on `J5834`.
  - Active `codex exec` or CLI `codex` processes: **none** (`codex_exec_procs: []`, `cli_codex_procs: []`). No running job or process was killed or interrupted.
- Pause held continuously through install, sequential smoke tests, policy check, model discovery, and both-slot reads (`pause_still_held: true` verified at `2026-12-13T23:45:28Z`).
- Pause restoration in `finally:` (`2026-12-13T23:45:29Z`): removed only this run's pause file (`removed_by_run: true`, `present_after_restore: false`), and independently verified absent afterward (`ls -la ~/_desk/state/macbook-worker.pause`: `No such file or directory`).

Full structured timestamps and checks: `summary.json`.

## 2. Pinned global npm upgrade

- **Before (`23:45:10Z`):**
  - `which codex`: `/opt/homebrew/bin/codex` -> `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js`
  - `codex --version`: `codex-cli 0.165.0` (exit 0)
  - `npm root -g`: `/opt/homebrew/lib/node_modules` (exit 0)
  - `npm ls -g @openai/codex --depth=0`: `@openai/codex@0.165.0` (exit 0)
  - `codex login status`: `Logged in using ChatGPT` (exit 0)
- **Install command:** `npm i -g @openai/codex@0.177.4` (exact pinned version, stdin closed, non-interactive)
  - Result: exit 0 in `5.46 s` (`changed 2 packages in 5s`, `npm_install.txt`).
- **After:**
  - `which codex`: `/opt/homebrew/bin/codex` -> `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js`
  - `codex --version`: `codex-cli 0.177.4` (exit 0)
  - `npm root -g`: `/opt/homebrew/lib/node_modules` (exit 0)
  - `npm ls -g @openai/codex --depth=0`: `@openai/codex@0.177.4` (exit 0)
  - `codex login status`: `Logged in using ChatGPT` (exit 0)
- **Rollback command (not needed):** `npm i -g @openai/codex@0.165.0`.

## 3. Sequential unattended smoke tests (exact MacBook worker flags)

Verified the exact invocation built by `scripts/macbook_worker.py` `agent_cmd("codex", ...)`:
```
/opt/homebrew/bin/codex exec -m <model> --approve-for-me -c sandbox_workspace_write.network_access=true \
  --add-dir /Users/ben/_desk/worker/slot2/history-of-science \
  --add-dir /Users/ben/_desk/worker/slot2/ww2-channel \
  --add-dir /Users/ben/_desk \
  --add-dir /Volumes/data/studio-live \
  "Reply with exactly one line: SMOKE-OK"
```

Run sequentially from a clean git-initialized scratch folder (`/Users/ben/_desk/scratch/j5834/smoke_scratch`) with `stdin=DEVNULL` while the shared pause was held (`exec_results.txt`, `exec_*.out`, `exec_*.err`):

| model | exit | time | stdout | tokens |
|---|---:|---:|---|---:|
| `gpt-6.1-sol` | 0 | 4.54 s | `SMOKE-OK` | 7,451 |
| `gpt-6-astra` | 0 | 4.01 s | `SMOKE-OK` | 11,415 |

Both runs reported `OpenAI Codex v0.177.4`, `approval: on-request`, `sandbox: workspace-write` with all four `--add-dir` paths and `(network access enabled)`, and exited cleanly before the next step. Help diff between `0.165.0` and `0.177.4` is saved in `exec_help_diff.txt` (`-c` is now labelled deprecated in favour of dedicated flags or `config.toml`, but remains accepted).

## 4. Studio execpolicy rules check

Ran `python3 jobs/reviews/J5831/policy_check.py` (which only calls `codex execpolicy check --rules <file>` and executes nothing) on every `~/.codex/rules/*.rules` file (`default.rules`, `studio-no-server-merge.rules`) both before (`execpolicy_0165.txt`) and after (`execpolicy_0177.txt`) the upgrade. Output is identical on both versions:

- `studio-no-server-merge.rules :: gh pr merge 1` -> exit 0, `"decision":"forbidden"`, justification `"Use scripts/safe_pr_merge.py for a local studio-role merge; Chief authority required."`
- `studio-no-server-merge.rules :: git status` -> exit 0, `{"matchedRules":[]}`
- `default.rules` -> exit 0, `{"matchedRules":[]}` for both probes.

## 5. Model discovery (`codex debug models`)

Full pre/post catalog fields are in `models_summary.json`:

- **0.165.0 (before):** 10 models (`gpt-reserve`, `gpt-6.1-terra`, `gpt-6.1-sol`, `gpt-6-astra`, `gpt-6-sol`, `gpt-6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna`, `codex-auto-review`). `gpt-6.3-astra` was not listed.
- **0.177.4 (after):** 13 models. Newly listed on the MacBook:
  - **`gpt-6.3-astra`** (`GPT-6.3-Astra`, `visibility: "list"`, `input_modalities: ["text", "image", "audio"]`, `default_reasoning_level: "medium"`, `supported_in_api: true`)
  - **`gpt-6.2-sol`** (`GPT-6.2-Sol`, `visibility: "list"`, `input_modalities: ["text", "image"]`, `default_reasoning_level: "low"`, `supported_in_api: true`)
  - **`gpt-6.2-astra`** (`GPT-6.2-Astra`, `visibility: "list"`, `input_modalities: ["text", "image"]`, `default_reasoning_level: "low"`, `supported_in_api: true`)

`gpt-6.3-astra` is confirmed listed on the MacBook under `codex-cli 0.177.4`.

## 6. Both-slot executable and version reads

Verified while `~/_desk/state/macbook-worker.pause` was still held (`2026-12-13T23:45:28Z`), using each slot's own `scripts/macbook_worker.py` and the launchd `PATH` (`/Users/ben/.local/bin:/Users/ben/.npm-global/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin`):

| slot | agent_id | studio checkout | `find_bin('codex')` | realpath | `--version` |
|---|---|---|---|---|---|
| 1 | `macbook` | `/Users/ben/_desk/worker/orbit-with-ben` | `/opt/homebrew/bin/codex` | `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js` | `codex-cli 0.177.4` (exit 0) |
| 2 | `macbook-2` | `/Users/ben/_desk/worker/slot2/orbit-with-ben` | `/opt/homebrew/bin/codex` | `/opt/homebrew/lib/node_modules/@openai/codex/bin/codex.js` | `codex-cli 0.177.4` (exit 0) |

Both slots share the single global Homebrew npm install and resolve `codex-cli 0.177.4`.
