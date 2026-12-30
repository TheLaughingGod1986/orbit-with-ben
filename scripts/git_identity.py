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
# Which destinations get the address scan is the channel registry's to say (channels/channels.json, studio section
# `push_content_scan`), never spelled here: from scripts/ it asks channels.py; an installed copy reads the names the
# installer wrote beside it (CONTENT_REPOS_FILE). When neither can be read, every destination is scanned (fail closed).
CONTENT_REPOS_FILE = "studio_git_identity.json"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
OK_EMAIL = re.compile(r"(?:[^@\s]+@(?:[A-Za-z0-9-]+\.)*example\.invalid|noreply@github\.com|[^@\s]+@users\.noreply\.github\.com"
                      r"|noreply@anthropic\.com|git@github\.com)$", re.I)
_OCT = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
PRIVATE_NET = re.compile(r"(?<![\d.])(?:10\.{o}\.{o}\.{o}|192\.168\.{o}\.{o}|172\.(?:1[6-9]|2\d|3[01])\.{o}\.{o}"
                         r"|169\.254\.{o}\.{o}|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.{o}\.{o})(?![\d.]*\d)"
                         .replace("{o}", _OCT))
BULK_LIMIT = 100
BULK_OK = re.compile(r"J\d+$")
HUNK = re.compile(rb"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
# Merge commits are read as remerge diffs: only what the merge itself adds beyond re-merging its parents, so merging
# main in (content the destination has) passes and content new in a merge resolution is read. --text reads binary and
# NUL-holding files as text even when attributes say -diff; anything git still will not show as lines refuses.
LOG = ("-c", "core.quotepath=off", "log", "--root", "--diff-merges=remerge", "--no-color", "--no-ext-diff",
       "--no-textconv", "-M")


def content_repo_names():
    """Repo names (as in a destination URL) whose pushes get the address scan, or None when unknown."""
    here = pathlib.Path(__file__).resolve().parent
    try:
        sys.path.insert(0, str(here))
        import channels
        return channels.push_content_repos()
    except Exception:
        pass
    finally:
        if sys.path and sys.path[0] == str(here):
            sys.path.pop(0)
    try:
        import json
        names = json.loads((here / CONTENT_REPOS_FILE).read_text())["content_repos"]
        if isinstance(names, list) and names and all(isinstance(n, str) and n for n in names):
            return names
    except Exception:
        pass
    return None


def content_scanned(dest) -> bool:
    """Address and network checks apply to pushes whose destination names a registry-listed repo (all, when the list
    cannot be read)."""
    names = content_repo_names()
    if names is None:
        return True
    pat = r"(^|[/:])(" + "|".join(re.escape(n) for n in names) + r")(\.git)?/?$"
    return bool(dest) and bool(re.search(pat, str(dest).strip(), re.I))


def line_flags(text):
    """(email, network) for one added line; allowed addresses are ignored. NUL bytes are dropped first, so text with
    NULs (or UTF-16) is still read."""
    text = text.replace("\x00", "")
    mail = any(not OK_EMAIL.match(m.group(0)) for m in EMAIL.finditer(text))
    return mail, bool(PRIVATE_NET.search(text))


def _shown(path):
    """A file name safe to print: one whose name itself holds an address is not spelled out."""
    return "(a file whose name holds an address)" if any(line_flags(path)) else path


def _unquote_git_path(name: str):
    """Unquote a `+++ ` diff header path (after stripping git's trailing tab) and drop its `b/` prefix."""
    if len(name) >= 2 and name[0] == '"' and name[-1] == '"':
        esc = {"a": 7, "b": 8, "f": 12, "n": 10, "r": 13, "t": 9, "v": 11, "\\": 92, '"': 34}
        out, s, i = bytearray(), name[1:-1], 0
        while i < len(s):
            if s[i] == "\\" and i + 1 < len(s):
                nxt = s[i + 1]
                if nxt in esc:
                    out.append(esc[nxt]); i += 2; continue
                if i + 3 < len(s) and all(c in "01234567" for c in s[i + 1:i + 4]):
                    out.append(int(s[i + 1:i + 4], 8)); i += 4; continue
            out.extend(s[i].encode("utf-8", "replace"))
            i += 1
        name = out.decode("utf-8", "replace")
    return name[2:] if name.startswith("b/") else (None if name == "/dev/null" else name)


def destination_paths(raw: bytes):
    """Destination paths from `git log --diff-filter=ACR --name-status -z --format=`.
    Each record is `A\\0<dst>\\0`, `R<score>\\0<src>\\0<dst>\\0`, or `C<score>\\0<src>\\0<dst>\\0`.
    Raises ReadFailed on malformed records."""
    if not raw:
        return
    if not raw.endswith(b"\x00"):
        raise ReadFailed("the outgoing file names could not be parsed")
    tokens = raw[:-1].split(b"\x00")
    i, n = 0, len(tokens)
    while i < n:
        status = tokens[i].decode("utf-8", "replace")
        if status == "A":
            if i + 1 >= n:
                raise ReadFailed("the outgoing file names could not be parsed")
            yield tokens[i + 1].decode("utf-8", "replace")
            i += 2
        elif re.fullmatch(r"[RC][0-9]*", status):
            if i + 2 >= n:
                raise ReadFailed("the outgoing file names could not be parsed")
            yield tokens[i + 2].decode("utf-8", "replace")
            i += 3
        else:
            raise ReadFailed("the outgoing file names could not be parsed")


def added_lines(patch: bytes):
    """(path, text) for every added line of a `git log -p -U0` patch. Headers are read only between hunks and each
    hunk's lines are counted from its @@ header, so an added line that looks like a header is still an added line.
    ReadFailed on binary content or anything that does not parse."""
    path, old, new = None, 0, 0
    for raw in patch.split(b"\n"):
        if old > 0 or new > 0:
            c = raw[:1]
            if c == b"+" and new > 0:
                new -= 1
                yield path, raw[1:].decode("utf-8", "replace")
            elif c == b"-" and old > 0:
                old -= 1
            elif c == b" " and old > 0 and new > 0:
                old, new = old - 1, new - 1
            elif c != b"\\":
                raise ReadFailed("the lines to be pushed could not be parsed")
            continue
        if raw.startswith(b"@@ "):
            m = HUNK.match(raw)
            if not m:
                raise ReadFailed("the lines to be pushed could not be parsed")
            old, new = int(m.group(1) or 1), int(m.group(2) or 1)
        elif raw.startswith(b"@@") and not raw.startswith(b"@@C "):
            raise ReadFailed("the lines to be pushed could not be parsed")
        elif raw.startswith(b"diff --git ") or raw.startswith(b"@@C "):
            path = None
        elif raw.startswith(b"+++ "):
            name = raw[4:].decode("utf-8", "replace")
            if name.endswith("\t"):
                name = name[:-1]
            path = _unquote_git_path(name)
        elif raw.startswith(b"Binary files ") or raw.startswith(b"GIT binary patch"):
            raise ReadFailed("a pushed file could not be read as text")
    if old or new:
        raise ReadFailed("the lines to be pushed could not be parsed")


def content_problems(repo, lines, dest=None, env=None):
    """Messages (file names and counts only, never matched text) for what a push would add: an email address or a
    private network address in a line or destination file name new to a registry-listed destination, or any commit
    (merges included: only what the merge itself adds) adding more than BULK_LIMIT new files without
    STUDIO_BULK_OK=J<id>. ReadFailed when anything is unreadable."""
    env = os.environ if env is None else env
    ranges = outgoing_ranges(repo, lines, dest)
    problems = []
    bulk_ok = bool(BULK_OK.match(env.get("STUDIO_BULK_OK", "").strip()))
    for rng in ranges:
        r = _git(repo, "rev-list", "--min-parents=3", *rng)
        if r.returncode:
            raise ReadFailed("the outgoing commits could not be read")
        if r.stdout.strip():
            raise ReadFailed("an outgoing merge has more than two parents and cannot be checked")
        r = _git(repo, *LOG, "--format=@@C %H", "--diff-filter=A", "--name-only", *rng)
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
    path_hits = [0, 0]
    hits = {}
    for rng in ranges:
        r = subprocess.run(["git", "-C", str(repo), *LOG, "--diff-filter=ACR", "--name-status", "-z", "--format=", *rng],
                           capture_output=True)
        if r.returncode:
            raise ReadFailed("the outgoing file names could not be read")
        for dst in destination_paths(r.stdout):
            mail, net = line_flags(dst)
            if mail or net:
                path_hits[0] += mail
                path_hits[1] += net
        r = subprocess.run(["git", "-C", str(repo), *LOG, "-p", "-U0", "--text", "--src-prefix=a/", "--dst-prefix=b/",
                            "--format=@@C %H", *rng], capture_output=True)
        if r.returncode:
            raise ReadFailed("the lines to be pushed could not be read")
        for path, text in added_lines(r.stdout):
            mail, net = line_flags(text)
            if mail or net:
                h = hits.setdefault(_shown(path or "(unnamed file)"), [0, 0])
                h[0] += mail
                h[1] += net
    if path_hits[0] or path_hits[1]:
        kinds = ", ".join(k for k, n in ((f"{path_hits[0]} file name(s) with an email address", path_hits[0]),
                                        (f"{path_hits[1]} file name(s) with a private network address", path_hits[1])) if n)
        problems.append(f"(a file whose name holds an address): {kinds}")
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
