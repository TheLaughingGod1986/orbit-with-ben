# Agent CLI merge refusals — J5758

This file records the 13 Dec 2026 installation. The brief referenced this path,
but it did not exist on origin/main when the job began. Existing gateway allow
rules are preserved; this change adds refusals only.

Run `python3 scripts/install_agent_merge_guard.py` to preview; add `--apply` to
install on a worker machine. It preserves unrelated settings and makes private
local backups. Both MacBook slots share these user settings. Existing real
`~/.local/bin/gh` clients are refused rather than overwritten.

## Exact native entries

Codex: `~/.codex/rules/studio-no-server-merge.rules` contains forbidden prefix
rules for each binary `gh`, `/opt/homebrew/bin/gh`, `/usr/local/bin/gh`, with each
suffix `pr merge`, `api -X PUT`, `api --method PUT`, `api --method=PUT`, `api -XPUT`.
Justification: “Use scripts/safe_pr_merge.py for a local studio-role merge; Chief
authority required.” Codex literal prefixes cannot express arbitrary endpoint
suffixes. Method-first PUT rules intentionally cover other PUT endpoints too;
endpoint-first calls are caught by the wrapper. Read API calls remain available.
[Official Codex rules syntax](https://learn.chatgpt.com/docs/agent-configuration/rules).

Claude Code user settings `permissions.deny`:

```text
Bash(gh pr merge:*)
Bash(gh api *repos/*/pulls/*/merge*)
mcp__github__merge_pull_request
```

An additional `hooks.PreToolUse` entry matches Bash and runs
`~/_desk/bin/agent_gh_guard.py --hook claude`. It returns a deny only for merge
commands; other commands receive an empty response and retain normal policy.
The existing MacBook worker's broader `Bash(gh api:*)` deny remains unchanged.

Gemini agy `~/.gemini/antigravity-cli/settings.json`, `permissions.deny`:

```text
command(gh pr merge)
command(regex:gh api .*repos/[^/]+/[^/]+/pulls/[^/]+/merge.*)
```

[Official permission syntax](https://antigravity.google/docs/permissions.md).
The token-based native regex supplements the wrapper and does not cover every
argument order by itself. In unattended skip mode the settings deny alone did
not enforce it. The installer therefore also preserves named shared hooks in
`~/.gemini/config/hooks.json` and adds `studio-no-server-merge`, a `PreToolUse`
hook matching `run_command`. It reads `toolCall.args.CommandLine` and returns
`decision: deny`. Offline native deny/read controls pass with this hook.

Cursor `~/.cursor/cli-config.json`, `permissions.deny`:

```text
Shell(gh pr merge)
Shell(gh api *repos/*/pulls/*/merge*)
```

The endpoint patterns are supplemental. `~/.cursor/hooks.json` adds a preToolUse Shell
hook running `~/_desk/bin/agent_gh_guard.py --hook cursor`, using the same hook
contract already present in this repo. The installed unattended `-p --force`
runtime rejected both absolute dummy merge forms and executed a harmless read
through the local fake service; see `jobs/reviews/J5761/CURSOR_NATIVE_RECEIPT.json`.

## Shared PATH guard

Both relay launchers prepend `scripts/agent-bin`, whose `gh` symlink runs
`agent_gh_guard.py`. The installed user wrapper additionally protects the existing
Mini relay PATH before the launcher changes are deployed. The guard refuses
`gh pr merge` and REST `repos/*/*/pulls/*/merge` endpoints (any method), handling
known global flags, option order, URL/query and percent-encoded path forms. It
exits 64 with local safe-merge guidance; other calls exec the next real client
with unchanged argv and exit status.

This is accidental-command prevention, not a sandbox against a deliberate
absolute-binary bypass or arbitrary network client. It does not control a browser
merge button. Chief authority and the existing Never rule remain in force.

Receipts: `jobs/reviews/J5758/MINI_RECEIPT.md` and `MACBOOK_RECEIPT.md`.
Mini wrapper verified; MacBook port 22 refuses access and both slots still need
installation and verification. No full-rollout claim is made.

13 Dec repair evidence: `jobs/reviews/J5761/REPAIR_PROGRESS.md`, native JSON
receipts, and repeatable offline probes in the same folder. MacBook deployment
is a separate worker-lane follow-up; no SSH or login change is needed here.
