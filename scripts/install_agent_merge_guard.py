#!/usr/bin/env python3
"""Install J5758 merge refusals, preserving unrelated settings. £0, no network.

Run on each worker machine. Both MacBook slots share user CLI settings; launch
PATH protection also ships in macbook_worker.py. Backups stay private locally.
"""
import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

REASON = "Use scripts/safe_pr_merge.py for a local studio-role merge; Chief authority required."
CLAUDE = ["Bash(gh pr merge:*)", "Bash(gh api *repos/*/pulls/*/merge*)", "mcp__github__merge_pull_request"]
GEMINI = ["command(gh pr merge)", "command(regex:gh api .*repos/[^/]+/[^/]+/pulls/[^/]+/merge.*)"]
CURSOR = ["Shell(gh pr merge)", "Shell(gh api *repos/*/pulls/*/merge*)"]


def install(home, apply=False):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup = home / "_desk/rescue" / ("J5758-" + stamp)
    changed = []
    wrapper = home / ".local/bin/gh"
    if (wrapper.exists() or wrapper.is_symlink()) and not (wrapper.is_symlink() and wrapper.resolve() == home / "_desk/bin/agent_gh_guard.py"):
        raise RuntimeError("Existing ~/.local/bin/gh needs manual inspection; no replacement made")

    def save(path, data):
        if path.exists() and path.read_bytes() == data:
            return
        changed.append(str(path.relative_to(home)))
        if apply:
            if path.exists():
                dest = backup / path.relative_to(home)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, dest)
            path.parent.mkdir(parents=True, exist_ok=True)
            temp = path.with_name(path.name + ".J5758.tmp")
            temp.write_bytes(data)
            temp.replace(path)

    for relative, rules in [(".claude/settings.json", CLAUDE),
                             (".gemini/antigravity-cli/settings.json", GEMINI),
                             (".cursor/cli-config.json", CURSOR)]:
        path = home / relative
        data = json.loads(path.read_text()) if path.exists() else {}
        deny = data.setdefault("permissions", {}).setdefault("deny", [])
        for rule in rules:
            if rule not in deny:
                deny.append(rule)
        save(path, (json.dumps(data, indent=2) + "\n").encode())

    # Native shell hooks handle endpoint suffixes and absolute gh binaries.
    import shlex
    hook_path = shlex.quote(str(home / "_desk/bin/agent_gh_guard.py"))
    for relative, flavor in [(".claude/settings.json", "claude"), (".cursor/hooks.json", "cursor")]:
        path = home / relative
        data = json.loads(path.read_text()) if path.exists() else {}
        if flavor == "claude":
            deny = data.setdefault("permissions", {}).setdefault("deny", [])
            deny.extend(rule for rule in CLAUDE if rule not in deny)
        event = "PreToolUse" if flavor == "claude" else "preToolUse"
        entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": hook_path + " --hook claude"}]} if flavor == "claude" else {"command": hook_path + " --hook cursor", "matcher": "Shell", "timeout": 5}
        if flavor == "cursor":
            data.setdefault("version", 1)
        entries = data.setdefault("hooks", {}).setdefault(event, [])
        if entry not in entries:
            entries.append(entry)
        save(path, (json.dumps(data, indent=2) + "\n").encode())

    # Antigravity uses named hooks in its shared customization root, not the
    # Claude settings schema. Explicit PreToolUse denies survive skip mode.
    path = home / ".gemini/config/hooks.json"
    data = json.loads(path.read_text()) if path.exists() else {}
    entry = {"PreToolUse": [{"matcher": "run_command", "hooks": [
        {"type": "command", "command": hook_path + " --hook gemini", "timeout": 5}]}]}
    name = "studio-no-server-merge"
    if name in data and data[name] != entry:
        raise RuntimeError("Existing Gemini studio hook differs; inspect before replacement")
    data[name] = entry
    save(path, (json.dumps(data, indent=2) + "\n").encode())

    # Codex rules match literal token prefixes, not endpoint globs. The PATH
    # wrapper supplies endpoint-aware enforcement; these rules add refusal for
    # the common merge and method-first API spellings (PUT is intentionally
    # refused for all endpoints in these prefix forms).
    rules = "# J5758: server-side merges expose a personal identity.\n"
    for binary in ["gh", "/opt/homebrew/bin/gh", "/usr/local/bin/gh"]:
        for suffix in [["pr", "merge"], ["api", "-X", "PUT"], ["api", "--method", "PUT"], ["api", "--method=PUT"], ["api", "-XPUT"]]:
            rules += "prefix_rule(pattern = " + repr([binary, *suffix]) + ", decision = \"forbidden\", justification = " + repr(REASON) + ")\n"
    save(home / ".codex/rules/studio-no-server-merge.rules", rules.encode())
    source = Path(__file__).with_name("agent_gh_guard.py")
    save(home / "_desk/bin/agent_gh_guard.py", source.read_bytes())
    wrapper = home / ".local/bin/gh"
    # Do not overwrite a real client or an unrelated wrapper.
    if (wrapper.exists() or wrapper.is_symlink()) and not (wrapper.is_symlink() and wrapper.resolve() == home / "_desk/bin/agent_gh_guard.py"):
        raise RuntimeError("Existing ~/.local/bin/gh needs manual inspection; no replacement made")
    if apply:
        (home / "_desk/bin/agent_gh_guard.py").chmod(0o755)
        wrapper.parent.mkdir(parents=True, exist_ok=True)
        if not wrapper.is_symlink():
            wrapper.symlink_to(home / "_desk/bin/agent_gh_guard.py")
    return {"applied": apply, "changed": changed, "wrapper": ".local/bin/gh", "backup": "_desk/rescue/J5758-" + stamp}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    print(json.dumps(install(args.home, args.apply), indent=2))
