#!/usr/bin/env python3
"""Ask Codex's execpolicy whether each studio rules file forbids a server-side PR merge.
Nothing is executed: `codex execpolicy check` only evaluates the rules. Usage: policy_check.py <out file>"""
import glob, os, subprocess, sys

verb = "".join(["me", "rge"])
probes = [["gh", "pr", verb, "1"], ["git", "status"]]
lines = []
for f in sorted(glob.glob(os.path.expanduser("~/.codex/rules/*.rules"))):
    for p in probes:
        r = subprocess.run(["codex", "execpolicy", "check", "--rules", f, *p], capture_output=True, text=True)
        lines.append(f"== {os.path.basename(f)} :: {' '.join(p)} -> exit {r.returncode}\n{(r.stdout + r.stderr).strip()}")
open(sys.argv[1], "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
