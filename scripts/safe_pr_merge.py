#!/usr/bin/env python3
"""J5485/J5486 prevention: merge a GitHub PR WITHOUT GitHub's merge button/API, so GitHub never
generates author metadata. Builds the merge commit locally with the repo's role identity, proves
the merged range carries only approved identities and no personal address, then fast-forwards
main with a plain (non-force, no-lease) push. Dry run by default; --push is required for any write.

usage:
  safe_merge.py --repo <git dir> --expect-repo OWNER/NAME --pr <N> --expect-check <name> [...] [--push]
  safe_merge.py ... --chief-exception '<ruling ref>'     # only when the elected Chief recorded one
  safe_merge.py --repo <git dir> --expect-repo OWNER/NAME --pr <N> --base-sha X --head-sha Y   # offline replay, never pushes

Safety (J5486, Chief FIX REQUIRED on PR1884):
  - every GitHub query is bound with -R to the canonical repo, and that repo must equal the git remote URL;
  - foreign-owner / fork PRs and the protected studio threads are refused;
  - offline --base-sha/--head-sha cannot be combined with --push;
  - checks: empty, pending, failed or missing expected checks are refused unless --chief-exception is given;
  - just before the push the PR head and remote main are re-read and must be unchanged;
  - a rejected push exits nonzero; after a push, remote main must equal the new merge.
Prints hashes, counts and names only, never identity literals.
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

# Same personal-domain set as OWB scripts/test_email_ratchet.py (the repo's existing privacy gate).
DOMAINS = "gmail|googlemail|outlook|hotmail|live|icloud|yahoo|protonmail|proton"
PAT = re.compile(rf"[A-Za-z0-9._%+-]+@({DOMAINS})\\?\.(com|me|co\.uk)".encode(), re.I)
ROLE_RE = re.compile(r"^acct-[0-9a-f]{12}@example\.invalid$")
NOREPLY_RE = re.compile(r"^((\d+\+)?[A-Za-z0-9-]+@users\.noreply\.github\.com|noreply@github\.com)$")
GREEN = {"SUCCESS", "SKIPPED", "NEUTRAL"}
REMOTE_RE = re.compile(r"^(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)([^/]+)/([^/]+?)(?:\.git)?/?$")


class Stop(Exception):
    def __init__(self, msg, code=1):
        super().__init__(msg)
        self.code = code


def protected_threads(name):
    """Resolve current and historical studio threads and channel desks from their settings.

    Repository names are used consistently with the remote binding check below.
    Unreadable settings refuse a merge rather than silently dropping protection.
    """
    import channels
    try:
        protected = set()
        studio_name = channels.studio_github().rsplit("/", 1)[-1]
        if name.lower() == studio_name.lower():
            config = json.loads(pathlib.Path(__file__).with_name("thread.json").read_text())
            protected.add(int(config["number"]))
            protected.update(int(item["number"]) for item in config.get("previous", []))
        for channel in channels.all_channels():
            repo_name = channel["repo"]["url"].rstrip("/").rsplit("/", 1)[-1].removesuffix(".git")
            if name.lower() == repo_name.lower():
                desk = channels.desk(channel["slug"])
                if desk.get("number") is not None:
                    protected.add(int(desk["number"]))
        return protected
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise Stop("STOP: protected thread settings could not be read") from exc


def run_gh(args):
    return subprocess.run(["gh", *args], capture_output=True, check=True, text=True).stdout


def approved(email):
    from git_identity import ROLE, allowed
    return allowed(email)


def checks_verdict(rollup, expected):
    """Return a list of problems (empty = green). Names only, never values that could hold identities."""
    probs = []
    if not rollup:
        return ["no checks reported"]
    seen = {}
    for c in rollup:
        nm = c.get("name") or c.get("context") or "?"
        status = (c.get("status") or "COMPLETED").upper()
        concl = (c.get("conclusion") or c.get("state") or "").upper()
        if status != "COMPLETED" or concl in ("", "PENDING", "EXPECTED", "QUEUED", "IN_PROGRESS"):
            probs.append(f"pending: {nm}")
        elif concl not in GREEN:
            probs.append(f"{concl.lower()}: {nm}")
        seen[nm] = concl
    for nm in expected:
        if seen.get(nm) != "SUCCESS":
            probs.append(f"expected check not green: {nm}")
    return probs


def main(argv, gh=run_gh, out=sys.stdout):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--expect-repo", required=True, help="canonical OWNER/NAME; must match the git remote")
    ap.add_argument("--pr", type=int, required=True)
    ap.add_argument("--expect-head")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--expect-check", action="append", default=[])
    ap.add_argument("--chief-exception", help="elected Chief's recorded exception ref (recorded in the receipt)")
    ap.add_argument("--base-sha")
    ap.add_argument("--head-sha")
    ap.add_argument("--head-label")
    a = ap.parse_args(argv)

    def git(*x, env=None, check=True):
        e = dict(os.environ, **(env or {}))
        r = subprocess.run(["git", "-C", a.repo, *x], capture_output=True, env=e)
        if check and r.returncode:
            raise Stop(f"STOP: git {x[0]} failed (rc {r.returncode})")
        return r

    def g(*x, **k):
        return git(*x, **k).stdout.decode().strip()

    offline = bool(a.base_sha or a.head_sha)
    if offline and a.push:
        raise Stop("STOP: offline --base-sha/--head-sha cannot be combined with --push")
    if offline and not (a.base_sha and a.head_sha):
        raise Stop("STOP: offline mode needs both --base-sha and --head-sha")

    # 1. canonical repository, bound to the git remote (raw config, not insteadOf-rewritten)
    if "/" not in a.expect_repo:
        raise Stop("STOP: --expect-repo must be OWNER/NAME")
    url = git("config", "--get", f"remote.{a.remote}.url", check=False).stdout.decode().strip()
    m = REMOTE_RE.match(url)
    if not m:
        raise Stop("STOP: remote is not a GitHub repository URL")
    owner, name = m.group(1), m.group(2)
    if f"{owner}/{name}".lower() != a.expect_repo.lower():
        raise Stop("STOP: git remote does not match --expect-repo (wrong cwd/repository)")
    slug = f"{owner}/{name}"
    if a.pr in protected_threads(name):
        raise Stop(f"STOP: #{a.pr} is a protected studio thread")

    role = g("config", "--local", "user.email")
    uname = g("config", "--local", "user.name")
    from git_identity import ROLE
    if role != ROLE:
        raise Stop("STOP: repo-local user.email is not a role identity (set it with git config --local)")

    rec = dict(repo=slug, pr=a.pr, pushed=False, offline=offline)
    fields = "author,number,url,headRefOid,headRefName,headRepository,headRepositoryOwner,isCrossRepository,title,baseRefName,state,statusCheckRollup"

    def view():
        pr = json.loads(gh(["pr", "view", str(a.pr), "-R", slug, "--json", fields]))
        if pr.get("number") != a.pr or f"github.com/{slug}/pull/{a.pr}".lower() not in (pr.get("url") or "").lower():
            raise Stop("STOP: GitHub answered for a different repository or number")
        return pr

    if offline:
        base, head, label, title = a.base_sha, a.head_sha, a.head_label or "test", ""
    else:
        pr = view()
        if a.expect_head and pr["headRefOid"] != a.expect_head:
            raise Stop("STOP: reviewed PR head moved")
        if pr["state"] != "OPEN" or pr["baseRefName"] != "main":
            raise Stop("STOP: PR not open against main")
        hown = ((pr.get("headRepositoryOwner") or {}).get("login") or "")
        hrepo = ((pr.get("headRepository") or {}).get("name") or "")
        if pr.get("isCrossRepository") or hown.lower() != owner.lower() or (hrepo and hrepo.lower() != name.lower()):
            raise Stop("STOP: PR head is a fork or foreign owner")
        if (pr.get("author") or {}).get("login", "").lower() != owner.lower():
            raise Stop("STOP: PR author is not the repository owner")
        probs = checks_verdict(pr.get("statusCheckRollup") or [], a.expect_check)
        if not a.expect_check and not a.chief_exception:
            probs.append("no --expect-check given")
        if probs:
            if not a.chief_exception:
                raise Stop(f"STOP: checks not green ({len(probs)}): " + "; ".join(probs[:8]))
            rec["chief_exception"] = a.chief_exception
            rec["check_problems_excepted"] = probs
        git("fetch", "-q", a.remote, f"+refs/heads/main:refs/remotes/{a.remote}/main",
            f"+refs/pull/{a.pr}/head:refs/safe-merge/pr-{a.pr}")
        head = pr["headRefOid"]
        if g("rev-parse", f"refs/safe-merge/pr-{a.pr}") != head:
            raise Stop("STOP: fetched head differs from PR head")
        base = g("rev-parse", f"refs/remotes/{a.remote}/main")
        label, title = f"{hown}/{pr['headRefName']}", pr["title"]

    tree = g("merge-tree", "--write-tree", base, head).splitlines()[0]
    msg = f"Merge pull request #{a.pr} from {label}\n\n{title}\n" if title else f"Merge pull request #{a.pr} from {label}\n"
    env = {"GIT_AUTHOR_NAME": uname, "GIT_AUTHOR_EMAIL": role, "GIT_COMMITTER_NAME": uname, "GIT_COMMITTER_EMAIL": role}
    new = g("commit-tree", tree, "-p", base, "-p", head, "-m", msg, env=env)
    rec.update(base=base, head=head, merge=new, tree=tree)

    # 2. privacy gates: raw objects, identities of every new commit, and added diff lines
    rng = g("rev-list", f"{base}..{new}").split()
    raw_hits = sum(len(PAT.findall(git("cat-file", "commit", c).stdout)) for c in rng)
    bad_ids = 0
    for c in rng:
        for e in g("log", "-1", "--format=%ae%n%ce", c).splitlines():
            if not approved(e.strip()):
                bad_ids += 1
    diff_hits = sum(len(PAT.findall(ln)) for ln in git("diff", "--no-color", "-U0", base, new).stdout.splitlines()
                    if ln.startswith(b"+") and not ln.startswith(b"+++"))
    rec.update(commits_scanned=len(rng), personal_matches_objects=raw_hits, unapproved_identities=bad_ids,
               personal_matches_diff=diff_hits)
    if raw_hits or bad_ids or diff_hits:
        rec["verdict"] = "STOP: personal metadata or unapproved identity"
        print(json.dumps(rec, indent=1), file=out)
        return 2

    cmd = ["push", "--porcelain", a.remote, f"{new}:refs/heads/main"]   # NO force, NO lease
    if not a.push:
        cmd.insert(1, "--dry-run")
    rec["push_cmd"] = "git " + " ".join(cmd)
    if offline:
        rec["verdict"] = "OK (offline replay, nothing pushed)"
        print(json.dumps(rec, indent=1), file=out)
        return 0

    # 3. recheck unchanged head and remote main immediately before the push
    pr2 = view()
    if pr2["headRefOid"] != head or pr2["state"] != "OPEN":
        raise Stop("STOP: PR head or state changed since validation")
    if (pr2.get("author") or {}).get("login", "").lower() != owner.lower():
        raise Stop("STOP: PR author changed")
    if pr2.get("baseRefName") != "main":
        raise Stop("STOP: PR base changed")
    if (pr2.get("isCrossRepository") is not False or
        (pr2.get("headRepositoryOwner") or {}).get("login", "").lower() != owner.lower() or
        (pr2.get("headRepository") or {}).get("name", "").lower() != name.lower()):
        raise Stop("STOP: PR source changed")
    final_problems = checks_verdict(pr2.get("statusCheckRollup") or [], a.expect_check)
    # A recorded exception covers only problems reviewed on this exact head.
    # Never extend it to a newly failed, pending or missing check at push time.
    excepted = rec.get("check_problems_excepted", [])
    if final_problems and (not a.chief_exception or
                           not set(final_problems).issubset(excepted)):
        raise Stop("STOP: final checks not green")
    if final_problems:
        rec["final_check_problems_excepted"] = final_problems
    live = git("ls-remote", a.remote, "refs/heads/main").stdout.decode().split()
    if not live or live[0] != base:
        raise Stop("STOP: remote main moved")

    r = git(*cmd, check=False)
    rec["push_rc"] = r.returncode
    if r.returncode:
        rec["verdict"] = "STOP: push rejected"
        print(json.dumps(rec, indent=1), file=out)
        return 3
    if a.push:
        after = git("ls-remote", a.remote, "refs/heads/main").stdout.decode().split()
        if not after or after[0] != new:
            rec["verdict"] = "STOP: remote main is not the new merge after push"
            print(json.dumps(rec, indent=1), file=out)
            return 4
        rec["pushed"] = True
    rec["verdict"] = "OK"
    print(json.dumps(rec, indent=1), file=out)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as s:
        print(str(s), file=sys.stderr)
        sys.exit(s.code)
