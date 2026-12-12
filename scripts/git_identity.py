#!/usr/bin/env python3
"""Studio git identity guard (J5567, 12 Dec 2026; AGENTS.md Never list: no personal email on commits or merges).

Every commit or push the studio's tools make must carry the studio role identity as author and committer:
the `acct-<hash>@example.invalid` form history-of-science uses since its 10 Dec rewrite, or `noreply@anthropic.com`
for cloud Claude. Nothing here prints or stores the address it refuses.

    from git_identity import refuse_reason, commit_problem
    refuse_reason(repo)          # before a commit: None, or why the configured identity is refused
    commit_problem(repo, sha)    # before a push: None, or why that commit's author/committer is refused

The pre-push hook (`python3 scripts/git_identity.py pre-push`, stdin = git's ref lines) refuses pushed commits whose
author or committer email is on a personal mail domain.
"""
import os, re, subprocess, sys

ROLE = re.compile(r"^acct-[0-9a-f]{12}@example\.invalid$")
CLOUD = {"noreply@anthropic.com"}
PERSONAL = re.compile(r"@(gmail|googlemail|icloud|me|mac|outlook|hotmail|live|yahoo)\.[a-z.]+$", re.I)
ZERO = "0" * 40


def allowed(email: str) -> bool:
    return bool(ROLE.match(email or "")) or (email or "").lower() in CLOUD


def _git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)


def _ident_email(repo, var):
    r = _git(repo, "var", var)
    m = re.search(r"<([^>]*)>", r.stdout) if not r.returncode else None
    return m.group(1) if m else ""


def guarded(repo) -> bool:
    """The guard covers checkouts that push to GitHub (every studio checkout); local test repos are left alone
    unless STUDIO_IDENTITY_GUARD=1 forces it on (=0 is never honoured for a GitHub remote)."""
    if os.environ.get("STUDIO_IDENTITY_GUARD") == "1":
        return True
    return "github.com" in _git(repo, "remote", "get-url", "origin").stdout


def refuse_reason(repo):
    """None when the identity git would use for a new commit in `repo` (config and GIT_* env) is allowed."""
    if not guarded(repo):
        return None
    for var, who in (("GIT_AUTHOR_IDENT", "author"), ("GIT_COMMITTER_IDENT", "committer")):
        if not allowed(_ident_email(repo, var)):
            return (f"git identity refused: the {who} email is not the studio role identity "
                    "(set user.email to the acct-<hash>@example.invalid role address; J5567)")
    return None


def commit_problem(repo, sha):
    """None when commit `sha` has an allowed author and committer email."""
    if not guarded(repo):
        return None
    r = _git(repo, "log", "-1", "--format=%ae%n%ce", sha)
    if r.returncode:
        return f"git identity check could not read {sha[:12]}"
    for email, who in zip(r.stdout.split("\n")[:2], ("author", "committer")):
        if not allowed(email.strip()):
            return f"git identity refused: commit {sha[:12]} {who} is not the studio role identity (J5567)"
    return None


def personal_in_push(repo, lines):
    """Commits about to be pushed (pre-push stdin lines) whose author or committer is on a personal mail domain."""
    bad = []
    for line in lines:
        parts = line.split()
        if len(parts) < 4 or parts[1] == ZERO:
            continue
        local, remote = parts[1], parts[3]
        rng = [local, "--not", "--remotes"] if remote == ZERO else [f"{remote}..{local}"]
        r = _git(repo, "log", "--format=%H %ae %ce", *rng)
        if r.returncode and remote != ZERO:       # remote sha unknown locally: check what isn't on any remote
            r = _git(repo, "log", "--format=%H %ae %ce", local, "--not", "--remotes")
        for row in r.stdout.splitlines():
            sha, *emails = row.split(" ")
            if any(PERSONAL.search(e) for e in emails):
                bad.append(sha)
    return bad


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["pre-push"]:
        bad = personal_in_push(".", sys.stdin.read().splitlines())
        if bad:
            print(f"\nJ5567 identity guard: refusing to push {len(bad)} commit(s) with a personal email as author or "
                  f"committer (first {bad[0][:12]}). Set the role identity and rebuild them.\n", file=sys.stderr)
            return 1
        return 0
    if argv[:1] == ["check"]:
        why = refuse_reason(argv[1] if len(argv) > 1 else ".")
        print(why or "ok: role identity")
        return 1 if why else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
