#!/usr/bin/env python3
"""Studio git identity guard (J5567, 12 Dec 2026; AGENTS.md Never list: no personal email on commits or merges).

Every commit or push the studio's tools make must carry the studio role identity as author and committer:
the `acct-<hash>@example.invalid` form history-of-science uses since its 10 Dec rewrite, or `noreply@anthropic.com`
for cloud Claude. Nothing here prints or stores the address it refuses.

    from git_identity import refuse_reason, commit_problem
    refuse_reason(repo)          # before a commit: None, or why the configured identity is refused
    commit_problem(repo, sha)    # before a push: None, or why that commit's author/committer is refused

The pre-push hook (`python3 scripts/git_identity.py pre-push <remote> <url>`, stdin = git's ref lines) refuses pushed commits whose
author or committer is not an approved studio identity.
"""
import os, pathlib, re, subprocess, sys

ROLE = "acct-1060171615b3" + "@" + "example.invalid"
CLOUD = {"noreply@anthropic.com"}
PERSONAL = re.compile(r"@(gmail|googlemail|icloud|me|mac|outlook|hotmail|live|yahoo)\.[a-z.]+$", re.I)
ZERO = "0" * 40


def allowed(email: str) -> bool:
    return email == ROLE or email in CLOUD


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
    emails = r.stdout.splitlines()
    if len(emails) != 2:
        return f"git identity check could not read {sha[:12]}"
    for email, who in zip(emails, ("author", "committer")):
        if not allowed(email.strip()):
            return f"git identity refused: commit {sha[:12]} {who} is not the studio role identity (J5567)"
    return None


class ReadFailed(RuntimeError):
    """A git object, range or log could not be read; every caller treats this as a refusal (fail closed)."""


def _is_commit(repo, sha):
    return not _git(repo, "cat-file", "-e", f"{sha}^{{commit}}").returncode


def range_problems(repo, base, tip):
    """None when EVERY commit reachable from `tip` and not from `base` (topic-side commits too; no --first-parent)
    has an allowed author and committer, else why. Unreadable base, tip or range is a refusal."""
    if not guarded(repo):
        return None
    if not (_is_commit(repo, base) and _is_commit(repo, tip)):
        return "git identity check could not read the commits to be pushed; not pushed (J5567)"
    r = _git(repo, "log", "--format=%H %ae %ce", f"{base}..{tip}")
    if r.returncode:
        return "git identity check could not read the commits to be pushed; not pushed (J5567)"
    for row in r.stdout.splitlines():
        sha, *emails = row.split(" ")
        if len(emails) != 2 or not all(allowed(e) for e in emails):
            return f"git identity refused: commit {sha[:12]} is not by the studio role identity; not pushed (J5567)"
    return None


def destination_tips(repo, dest):
    """Commit ids of every ref the push destination reports right now (`git ls-remote <dest>`), kept only when this
    clone has the commit (branches and tags). These are the only exclusions a new-branch push may use (J5569): local remote-tracking refs
    can be stale or name another remote. No destination, or a failed read, raises ReadFailed (fail closed)."""
    if not dest:
        raise ReadFailed("the push destination is unknown, so its history could not be verified")
    r = subprocess.run(["git", "-C", str(repo), "ls-remote", "--heads", "--tags", "--", dest], capture_output=True,
                       text=True, stdin=subprocess.DEVNULL)
    if r.returncode:
        raise ReadFailed("the push destination's refs could not be read")
    shas = sorted({row.split("\t", 1)[0].strip() for row in r.stdout.splitlines()}
                  - {""})
    shas = [x for x in shas if re.fullmatch(r"[0-9a-f]{40}", x)]
    if not shas:
        return []
    b = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch-check=%(objectname) %(objecttype)"],
                       input="\n".join(shas) + "\n", capture_output=True, text=True)
    if b.returncode:
        raise ReadFailed("the push destination's refs could not be checked")
    return [row.split()[0] for row in b.stdout.splitlines() if row.endswith(" commit")]


def personal_in_push(repo, lines, dest=None):
    """Commits about to be pushed whose author or committer is not approved.
    `dest` is the push destination (the hook's URL argument). Only history verified to be at that destination is
    skipped: the destination tip git reports for an update, or for a new branch the refs `git ls-remote <dest>` reports
    (J5569). Raises ReadFailed when an outgoing object, the destination tip, the destination's refs or the range cannot
    be read (fail closed); a destination tip this clone lacks is refused too (fetch first). Unchanged destination
    history, including old-remote history, stays outside the outgoing range."""
    bad, tips = [], None
    for line in lines:
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) != 4:
            raise ReadFailed("a pre-push line could not be read")
        local, remote = parts[1], parts[3]
        if local == ZERO:
            continue                                  # a branch deletion sends no commits
        if not _is_commit(repo, local):
            raise ReadFailed("an outgoing commit could not be read")
        if remote != ZERO:
            if not _is_commit(repo, remote):
                raise ReadFailed("the destination tip is not in this clone (fetch first)")
            rng = [f"{remote}..{local}"]
        else:
            if tips is None:
                tips = destination_tips(repo, dest)
            rng = [local, "--not", *tips] if tips else [local]
        r = _git(repo, "log", "--format=%H %ae %ce", *rng)
        if r.returncode:
            raise ReadFailed("the outgoing commits could not be read")
        for row in r.stdout.splitlines():
            sha, *emails = row.split(" ")
            if len(emails) != 2 or not all(allowed(e) for e in emails):
                bad.append(sha)
    return bad


def outgoing_ranges(repo, lines, dest=None):
    """`git log` revision arguments for what each pre-push line sends that the destination does not have (the same
    destination-verified exclusions as personal_in_push). Raises ReadFailed on anything unreadable."""
    out, tips = [], None
    for line in lines:
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) != 4:
            raise ReadFailed("a pre-push line could not be read")
        local, remote = parts[1], parts[3]
        if local == ZERO:
            continue
        if not _is_commit(repo, local):
            raise ReadFailed("an outgoing commit could not be read")
        if remote != ZERO:
            if not _is_commit(repo, remote):
                raise ReadFailed("the destination tip is not in this clone (fetch first)")
            out.append([f"{remote}..{local}"])
        else:
            if tips is None:
                tips = destination_tips(repo, dest)
            out.append([local, "--not", *tips] if tips else [local])
    return out


# J7434 (30 Dec 2026): the push guard also reads what a push adds, not only who wrote it.
CONTENT_REPOS = re.compile(r"(^|[/:])(orbit-with-ben|history-of-science)(\.git)?/?$", re.I)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
OK_EMAIL = re.compile(r"(?:[^@\s]+@(?:[A-Za-z0-9-]+\.)*example\.invalid|noreply@github\.com|[^@\s]+@users\.noreply\.github\.com"
                      r"|noreply@anthropic\.com|git@github\.com)$", re.I)
_OCT = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
PRIVATE_NET = re.compile(r"(?<![\d.])(?:10\.{o}\.{o}\.{o}|192\.168\.{o}\.{o}|172\.(?:1[6-9]|2\d|3[01])\.{o}\.{o}"
                         r"|169\.254\.{o}\.{o}|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.{o}\.{o})(?![\d.]*\d)"
                         .replace("{o}", _OCT))
BULK_LIMIT = 100
BULK_OK = re.compile(r"J\d+$")


def content_scanned(dest) -> bool:
    """Address and network checks apply to pushes to orbit-with-ben or history-of-science (by destination name)."""
    return bool(dest) and bool(CONTENT_REPOS.search(str(dest).strip()))


def line_flags(text):
    """(email, network) for one added line; allowed addresses are ignored."""
    mail = any(not OK_EMAIL.match(m.group(0)) for m in EMAIL.finditer(text))
    return mail, bool(PRIVATE_NET.search(text))


def content_problems(repo, lines, dest=None, env=None):
    """Messages (file names and counts only, never matched text) for what a push would add: an email address or a
    private network address in a line new to an orbit-with-ben / history-of-science destination, or any commit
    adding more than BULK_LIMIT new files without STUDIO_BULK_OK=J<id>. Merge commits are skipped: their content
    is checked through the commits they bring that the destination lacks. ReadFailed when anything is unreadable."""
    env = os.environ if env is None else env
    if not guarded(repo):
        return []
    ranges = outgoing_ranges(repo, lines, dest)
    problems = []
    bulk_ok = bool(BULK_OK.match(env.get("STUDIO_BULK_OK", "").strip()))
    for rng in ranges:
        r = _git(repo, "-c", "core.quotepath=off", "log", "--no-merges", "--format=@@C %H",
                 "--diff-filter=A", "--name-only", *rng)
        if r.returncode:
            raise ReadFailed("the outgoing file list could not be read")
        counts, sha = {}, None
        for row in r.stdout.splitlines():
            if row.startswith("@@C "):
                sha = row[4:].strip()
                counts[sha] = 0
            elif row.strip() and sha:
                counts[sha] += 1
        for sha, n in counts.items():
            if n > BULK_LIMIT and not bulk_ok:
                problems.append(f"commit {sha[:12]} adds {n} new files (over {BULK_LIMIT}); "
                                "name the job with STUDIO_BULK_OK=J<id> if this is meant")
    if not content_scanned(dest):
        return problems
    hits = {}
    for rng in ranges:
        r = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", "log", "--no-merges", "-p", "-U0",
                            "--no-color", "--no-ext-diff", "--no-textconv", "--format=@@C %H", *rng],
                           capture_output=True)
        if r.returncode:
            raise ReadFailed("the lines to be pushed could not be read")
        path = None
        for raw in r.stdout.split(b"\n"):
            if raw.startswith(b"+++ "):
                name = raw[4:].decode("utf-8", "replace")
                path = name[2:] if name.startswith("b/") else (None if name == "/dev/null" else name)
                continue
            if raw.startswith(b"diff --git ") or raw.startswith(b"@@C "):
                path = None if raw.startswith(b"@@C ") else path
                continue
            if path and raw.startswith(b"+"):
                mail, net = line_flags(raw[1:].decode("utf-8", "replace"))
                if mail or net:
                    h = hits.setdefault(path, [0, 0])
                    h[0] += mail
                    h[1] += net
    for path, (mail, net) in sorted(hits.items()):
        kinds = ", ".join(k for k, n in ((f"{mail} line(s) with an email address", mail),
                                        (f"{net} line(s) with a private network address", net)) if n)
        problems.append(f"{path}: {kinds}")
    return problems


def git(repo, *args):
    r = _git(repo, *args)
    if r.returncode:
        raise RuntimeError("Git read or write failed")
    return r.stdout.strip()


HOOK = pathlib.Path(__file__).resolve().parent / "git_identity_pre_push.sh"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["pre-push"]:
        try:
            dest = argv[2] if len(argv) > 2 else (argv[1] if len(argv) > 1 else None)   # git passes <name> <url>
            lines = sys.stdin.read().splitlines()
            bad = personal_in_push(".", lines, dest)
        except ReadFailed as e:
            print(f"\nJ5567 identity guard: refusing to push: {e} (fail closed).\n", file=sys.stderr)
            return 1
        if bad:
            print(f"\nJ5567 identity guard: refusing to push {len(bad)} commit(s) with an unapproved identity as author or "
                  f"committer (first {bad[0][:12]}). Set the role identity and rebuild them.\n", file=sys.stderr)
            return 1
        try:
            found = content_problems(".", lines, dest)
        except ReadFailed as e:
            print(f"\nJ7434 push guard: refusing to push: {e} (fail closed).\n", file=sys.stderr)
            return 1
        if found:
            print(f"\nJ7434 push guard: refusing to push ({len(found)} problem(s); file names and counts only):",
                  file=sys.stderr)
            for row in found[:50]:
                print(f"  {row}", file=sys.stderr)
            if len(found) > 50:
                print(f"  ... and {len(found) - 50} more", file=sys.stderr)
            print("Remove the address or network detail (or the stray files) and rebuild the commits.\n", file=sys.stderr)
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
