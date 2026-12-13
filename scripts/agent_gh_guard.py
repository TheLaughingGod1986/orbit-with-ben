#!/usr/bin/env python3
"""Block server-side GitHub merges in relay agent shells (J5758).

This prevents accidental CLI merges; it is not a security boundary against an
agent deliberately invoking an absolute binary, another client or network API.
"""
import os
import json
import shlex
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

MESSAGE = "Server-side GitHub merges are forbidden: use scripts/safe_pr_merge.py (or jobs/reviews/J5485/safe_merge.py) for a local merge under the studio role identity; Chief authority is still required."


def blocked(args):
    # gh permits global flags before and between subcommands. Remove the known
    # global value options, preserving the API endpoint and method arguments.
    words = []
    skip = False
    for arg in args:
        if skip:
            skip = False
            continue
        if arg in ("-R", "--repo", "--hostname"):
            skip = True
        elif arg.startswith(("--repo=", "--hostname=")) or (arg.startswith("-R") and arg != "-R"):
            continue
        else:
            words.append(arg)
    if words[:2] == ["pr", "merge"]:
        return True
    if words and words[0] == "api":
        # Refuse the merge endpoint regardless of method, URL form or option
        # order. Decode escaped slashes and ignore query strings/trailing slash.
        for word in words[1:]:
            path = unquote(urlsplit(word).path).rstrip("/")
            if re.search(r"(?:^|/)repos/[^/]+/[^/]+/pulls/[^/]+/merge$", path, re.I):
                return True
    return False


def guarded_env(env=None):
    result = dict(os.environ if env is None else env)
    guard_dir = Path(__file__).resolve().parent / "agent-bin"
    result["PATH"] = str(guard_dir) + os.pathsep + result.get("PATH", "/usr/bin:/bin")
    return result


def shell_blocked(command):
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|()<>")
        lexer.whitespace_split = True
        lexer.commenters = "#"
        tokens = list(lexer)
    except ValueError:
        return bool(re.search(r"gh.*(?:pr\s+merge|/pulls/[^/]+/merge)", command))
    # Redirections may appear between argv words. Do not mistake their target
    # (or fd number) for a subcommand; punctuation must not stick to endpoints.
    words = []
    skip_target = False
    for i, token in enumerate(tokens):
        if skip_target:
            skip_target = False
            continue
        if token and set(token) <= set("<>&") and ("<" in token or ">" in token):
            skip_target = True
            continue
        if token.isdigit() and i + 1 < len(tokens) and any(c in tokens[i + 1] for c in "<>"):
            continue
        words.append(token)
    return any(Path(token).name == "gh" and blocked(words[i + 1:])
               for i, token in enumerate(words))


def hook(flavor):
    data = json.load(sys.stdin)
    tool = data.get("tool_input", {})
    gemini_args = data.get("toolCall", {}).get("args", {})
    command = data.get("command") or tool.get("command") or data.get("arguments", {}).get("command", "") or gemini_args.get("CommandLine", "")
    refused = shell_blocked(command)
    if flavor == "gemini":
        print(json.dumps({"decision": "deny", "reason": MESSAGE} if refused else {}))
    elif flavor == "cursor":
        print(json.dumps({"permission": "deny", "user_message": MESSAGE, "agent_message": MESSAGE} if refused else {}))
    else:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": MESSAGE}} if refused else {}))
    return 0


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--hook":
        return hook(sys.argv[2])
    args = sys.argv[1:]
    if blocked(args):
        print(MESSAGE, file=sys.stderr)
        return 64
    # Resolve the real client after removing this wrapper's directory; no
    # caller-controlled real-binary override and no shell interpolation.
    wrapper = Path(sys.argv[0]).resolve()
    paths = []
    for part in os.environ.get("PATH", "").split(os.pathsep):
        candidate = Path(part or ".") / "gh"
        if candidate.exists() and (candidate.resolve() == wrapper or candidate.resolve().name == "agent_gh_guard.py"):
            continue
        paths.append(part)
    real = shutil.which("gh", path=os.pathsep.join(paths))
    if not real:
        print("GitHub CLI not found behind studio merge guard", file=sys.stderr)
        return 127
    os.execv(real, [real, *args])


if __name__ == "__main__":
    sys.exit(main())
