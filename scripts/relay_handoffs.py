"""Chief hand-offs that must not wait for a cloud session (J4509, Ben 3 Dec 2026).

Two narrow things, both pure here; chief_relay.py does the reading and running:
1. A finished Codex job parked as `publish via Claude Code: <worktree> <branch>` gets one claudecode publish job.
2. A job parked as `parked for Chief: merge PR ...` may be merged and closed by claudecode while Codex is the elected
   Chief or Claude is out, when every named PR is records-only, green, clean and private-data free. It grants no other
   Chief authority: anything the gate cannot prove stays with the elected Chief (fail closed).
"""
from __future__ import annotations
import datetime as dt
import re

import workflow_state as workflow

PUBLISH_RE = re.compile(r"^\s*publish via Claude Code\b", re.I)
# "push was rejected", "rejected direct push", "approval review rejected public push", "sandbox refused the push".
REFUSED_RE = re.compile(r"\bpush(?:es|ed|ing)?\b[^.\n]{0,40}\b(?:rejected|refused)\b|"
                        r"\b(?:rejected|refused)\b[^.\n]{0,40}\bpush", re.I)
PLACE_RE = re.compile(r"(?P<tree>/[^\s;,]+)\s+(?:branch\s+)?(?P<branch>(?!origin/)[A-Za-z0-9][\w.-]*/[\w./-]*[\w-])")
SHA_RE = re.compile(r"\b(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b")
KEPT_LOCAL_RE = re.compile(r"\b(?:do not|don't|never) (?:publish|push)\b(?! (?:by|with) force)", re.I)
DONE_WINDOW = dt.timedelta(hours=24)


def _ended(job):
    """The newest done/blocked event: who ended the job, and when."""
    event = next((h for h in reversed(job.get("history") or [])
                  if str(h.get("what") or "").startswith(("done", "blocked"))), {})
    return event.get("by") or "", workflow.timestamp(event.get("at"))


def publish_request(job, at):
    """{job, repo, worktree, branch, commit} for a finished Codex job whose push needs Claude Code, else None.
    `commit` may be "" when the result does not name it; the caller then reads the branch head."""
    if job.get("status") not in ("blocked", "done") or job.get("needs") == "ben" or job.get("awaits_ben"):
        return None
    text = str(job.get("result") or "")
    by, ended = _ended(job)
    if by != "codex" or not (PUBLISH_RE.match(text) or REFUSED_RE.search(text)) or KEPT_LOCAL_RE.search(text):
        return None
    if job["status"] == "done" and not (ended and at - ended <= DONE_WINDOW):
        return None  # an old closed job is history, not a hand-off
    place = PLACE_RE.search(text)
    if not place:
        return None
    sha = SHA_RE.search(text, place.end())
    return {"job": job["id"], "repo": job.get("repo") or "", "worktree": place["tree"], "branch": place["branch"],
            "commit": sha.group(0) if sha else ""}


def publish_key(req):
    return f"{req['repo']}@{req['commit'][:10]}"


def already_queued(rows, req):
    """True when any other job, in any state, is already the publish job for this commit or this job's branch.
    A cancelled one counts: the Chief stopped it, and the relay does not start it again."""
    for j in rows:
        if j.get("id") == req["job"]:
            continue
        if j.get("publish_key") == publish_key(req):
            return True
        text = f"{j.get('title') or ''} {j.get('body') or ''}"
        # Hand-made publish jobs (J4487, J4506) carry the commit and the word publish/push in their brief.
        if (not j.get("recheck_of") and re.search(r"\bpubli(?:sh|cation)|\bpush\b", text, re.I)
                and any(len(s) >= 7 and (s.startswith(req["commit"][:10]) or req["commit"].startswith(s))
                        for s in SHA_RE.findall(text))):
            return True
    return False


def publish_job(req):
    return {
        "title": f"Publish {req['job']} via Claude Code after privacy review ({req['commit'][:10]})",
        "action": f"Privacy-review and publish {req['job']}'s commit, then park the PR for merge",
        "body": (f"Codex finished {req['job']} but could not push it. Standing route (AGENTS.md, Ben 24 Nov 2026), queued by "
                 f"the relay.\nworktree: {req['worktree']}\nbranch: {req['branch']}\ncommit: {req['commit']}\n"
                 f"repo: {req['repo']} (treat it as PUBLIC)\n"
                 f"1. Read {req['job']}. If it is cancelled, or this commit is already on origin or in a PR, record that and "
                 "close this job without pushing.\n"
                 f"2. Check the branch head is that commit and read the WHOLE diff against origin/main: a privacy review for a "
                 "PUBLIC repo (no email, account id, token, key, password, revenue or payment figure, personal "
                 "detail, private hostname or raw Studio export). A diff that fails is parked for the Chief with the reason, "
                 "never pushed.\n"
                 "3. Push that branch without force and open a PR to main, or update the PR it already has.\n"
                 f"4. Block this job as: parked for Chief: merge PR #<n> (head <sha>, privacy review clean). "
                 "No ruling, no generation, no spend, no live video change."),
    }


# ---------------------------------------------------------------------------- records-only merges
MERGE_RE = re.compile(r"parked for (?:the )?chief:\s*(?:please\s+)?merge\b", re.I)
# The park asks for more than a merge and this job's own close: a decision, another job, a live change.
MORE_RE = re.compile(r"\brule (?:on|whether)\b|\bruling on\b|\bdecide\b|\bfinal OK\b|\bPASS (?:the|this|it)\b|\breopen|\breroute"
                     r"|\brelease (?:J\d|the hold)|\bhandback\b|\brecord wait\b|\bdeploy|\bwrangler\b|\bflip\b|\bsupersede"
                     r"|\bthen (?!close\b)|\binclude\b|\bqueue\b|\bLeft:|\bstill open\b|\brun \S+\.(?:py|ts)\b|\bset (?:in )?Studio\b|\bstill to (?:set|do)\b|\bbefore merg|\bafter merg|\bsend Ben\b|\bspend\b|\bDO NOT MERGE\b",
                     re.I)
CLOSE_RE = re.compile(r"\bclos(?:e|es|ing)\b([^.;)]{0,80})", re.I)
PR_RE = re.compile(r"(?:github\.com/(?P<slug>[\w.-]+/[\w.-]+)/pull/|(?:(?P<label>[\w-]+)\s+)?"
                   r"(?:PR|pull request)\s*#?)(?P<n>\d+)\b", re.I)
# Words that may stand before "PR" without naming a repository. Any other word is a repository we must recognise.
PLAIN = {"", "merge", "the", "and", "green", "fresh", "clean", "open", "records"}


def merge_request(job, slugs):
    """{job, prs: [(github slug, number)], head} when this park is only a merge, else None. `slugs`: channel -> owner/repo."""
    text = str(job.get("result") or "")
    if (job.get("status") != "blocked" or not MERGE_RE.match(text.strip()) or job.get("hold") or job.get("awaits_ben")
            or job.get("needs") == "ben" or workflow.role_job(job) or MORE_RE.search(text)):
        return None
    for found in CLOSE_RE.finditer(text):
        if set(re.findall(r"J\d{4}", found[1])) - {job.get("id")} or re.search(r"#\d|\bPR\b", found[1]):
            return None
    labels = {slug: name for slug, name in slugs.items()} | {name.split("/")[-1].lower(): name for name in slugs.values()}
    prs = []
    for m in PR_RE.finditer(text):
        slug = m["slug"]
        if not slug:
            label = str(m["label"] or "").lower()
            slug = labels.get(label) or (slugs.get(job.get("repo") or "") if label in PLAIN else "")
        if not slug or slug not in slugs.values():
            return None
        if (slug, int(m["n"])) not in prs:
            prs.append((slug, int(m["n"])))
    # "merge PR #1 & #2": a bare number the pattern above did not read is a PR we cannot account for.
    if not prs or len(prs) > 3 or set(map(int, re.findall(r"#(\d+)", text))) - {n for _, n in prs}:
        return None
    head = re.search(r"\bhead\s+([0-9a-f]{7,40})\b", text)
    return {"job": job["id"], "prs": prs, "head": head.group(1) if head and len(prs) == 1 else ""}


TEXT_SUFFIX = r"\.(?:md|json|jsonl|ndjson|csv|txt|log|srt)$"
RECORD_PATHS = [re.compile(p + r"$" if not p.endswith("$") else p, re.I) for p in (
    r"^jobs/(?:reviews|readbacks)/.+" + TEXT_SUFFIX,
    r"^05_Analytics/(?!kanban/|dashboard/).+" + TEXT_SUFFIX,
    r"^(?:.+/)?audits/.+" + TEXT_SUFFIX,
    r"^(?:.+/)?[\w.-]*ledger[\w.-]*" + TEXT_SUFFIX,
    r"^02_Video-Projects/.+/[\w.-]*(?:listen|receipt|(?<![a-z])QA(?![a-z]))[\w.-]*/.+" + TEXT_SUFFIX,
    r"^02_Video-Projects/.+/[\w.-]*(?:listen|receipt|(?<![a-z])QA(?![a-z]))[\w.-]*" + TEXT_SUFFIX,
    r"^(?:.+/)?BUFFER_[A-Z0-9_]+\.(?:json|md)$",
)]
CODE_PATH_RE = re.compile(r"(?:^|/)(?:AGENTS|CLAUDE|RULES|GEMINI|HANDOVER)\.md$|(?:^|/)(?:\.[^/]+|scripts|tools|node_modules)/|(?:^|/)\.[^/]+$", re.I)


def record_path(path):
    path = str(path or "")
    if not path or ".." in path.split("/") or path.startswith("/") or not path.isprintable() or CODE_PATH_RE.search(path):
        return False
    return any(p.search(path) for p in RECORD_PATHS)


PRIVATE = [("an email address", re.compile(r"[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")),
           ("a private network address", re.compile(
               r"(?<![\d.])(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}\.\d{1,3}(?![\d.])")),
           ("a private hostname", re.compile(r"\b[\w-]+\.(?:local|lan|ts\.net)\b", re.I)),
           ("a key or token", re.compile(r"AIza[\w-]{20,}|ya29\.[\w-]+|1//0[\w-]{20,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk[-_][\w-]{16,}"
                                         r"|xox[abprs]-[\w-]+|AKIA[A-Z0-9]{16}|eyJ[\w-]{10,}\.eyJ|-----BEGIN [A-Z ]*PRIVATE KEY"
                                         r"|Bearer\s+[\w.~+/-]{16,}")),
           ("a secret value", re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|(?:refresh|access)[_-]?token)\b[\"']?\s*[:=]\s*[\"']?[^\s\"',}]{6,}")),
           ("a revenue or payment figure", re.compile(
               r"(?i)\b(?:revenue|earnings?|rpm|payout|adsense|iban|sort code)\b[^\n]{0,30}(?:[£$€]\s*\d|\b\d)"))]


def privacy_problem(diff):
    """What a whole PR diff would publish that it must not, or "". File modes are read too: no symlink, no executable."""
    if not diff.strip():
        return "the diff could not be read"
    for line in diff.splitlines():
        if re.match(r"(?:new file mode|new mode) (?!100644)", line):
            return "a file that is not an ordinary text file"
        if line.startswith("Binary files") or line.startswith("GIT binary patch"):
            return "a binary file"
        if not line.startswith(("+", " ", "diff --git")):
            continue
        for name, pattern in PRIVATE:
            if pattern.search(line):
                return name
    return ""


GREEN = {"SUCCESS", "NEUTRAL", "SKIPPED"}


def pr_problem(pr, files, diff, at, head=""):
    """Why claudecode may not merge this PR, or "". Anything unread or unknown is a reason."""
    if not isinstance(pr, dict) or pr.get("state") not in ("OPEN", "MERGED"):
        return "the PR is not open"
    if pr.get("isDraft") or pr.get("baseRefName") != "main":
        return "a draft, or not aimed at main"
    if head and not str(pr.get("headRefOid") or "").startswith(head):
        return "its head is not the commit that was parked"
    if not files or len(files) != pr.get("changedFiles"):
        return "its file list could not be read in full"
    for f in files:
        if f.get("status") not in ("added", "modified"):
            return f"{f.get('filename')} is {f.get('status')}, not added or edited"
        if not record_path(f.get("filename")):
            return f"{f.get('filename')} is not a record"
    private = privacy_problem(diff or "")
    if private:
        return "privacy: " + private
    if pr["state"] == "MERGED":
        return ""
    checks = pr.get("statusCheckRollup")
    if checks is None:
        return "its checks could not be read"
    if not checks:
        opened = workflow.timestamp(pr.get("createdAt"))
        if not opened or at - opened < dt.timedelta(minutes=10):
            return "too new to know whether checks are required"
    for c in checks:
        # A check run has status + conclusion; a commit status has only state.
        if str(c.get("conclusion") or c.get("state") or "").upper() not in GREEN:
            return "a check is not green: " + str(c.get("name") or c.get("context") or "?")
    if pr.get("mergeable") != "MERGEABLE" or pr.get("mergeStateStatus") not in ("CLEAN", "HAS_HOOKS"):
        return "it does not merge cleanly"
    return ""
