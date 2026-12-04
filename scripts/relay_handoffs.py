"""Chief hand-offs that must not wait for a cloud session (J4509, Ben 3 Dec 2026).

Two narrow things, both pure here; chief_relay.py does the reading and running:
1. A finished Codex job parked as `publish via Claude Code: <worktree> <branch>` gets one claudecode publish job.
2. A job parked as `parked for Chief: merge PR ...` may be merged and closed by claudecode while Codex is the elected
   Chief or Claude is out, when every named PR is records-only, green, clean and private-data free. It grants no other
   Chief authority: anything the gate cannot prove stays with the elected Chief (fail closed). Only the
   data files named below count as records, judged as whole files at exact commits; nothing that can hold an approval
   does (J4524).
"""
from __future__ import annotations
import datetime as dt
import json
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


# The only files this delegation covers, each with one closed schema (Chief, J4524). Everything else is unknown and goes
# to the elected Chief: prose, reviews, QA, listening, receipt and Buffer files, ledgers, readbacks and any other data can
# carry an approval, and a quoted approval cannot be bound here to the exact artifact and every restriction it was given.
# A new entry needs its own validator, written against the whole file, and the elected Chief's review.
DAILY_RE = re.compile(r"05_Analytics/([a-z0-9]{2,12})/channel_daily\.json")
DAILY_COUNTS = {"views", "minutes", "subsGained", "subsLost", "likes", "comments", "shares"}
MAX_FILES = 5


def record_path(path):
    return DAILY_RE.fullmatch(str(path or "")) is not None


def _unique(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError("a key is repeated")
    return out


def _no_constant(name):
    raise ValueError(name)


def _day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("a date is not a plain day")
    return dt.date.fromisoformat(value)


def _daily(text, channel, at):
    """(through, rows) of a whole channel_daily file. Every key at every level is named here; anything else raises."""
    data = json.loads(text, object_pairs_hook=_unique, parse_constant=_no_constant)
    if type(data) is not dict or set(data) != {"channel", "through", "rows"} or data["channel"] != channel:
        raise ValueError("its top level is not the approved one")
    through, rows, last = _day(data["through"]), data["rows"], None
    if type(rows) is not list or not rows:
        raise ValueError("its rows are not a list")
    for row in rows:
        if type(row) is not dict or set(row) != {"day"} | DAILY_COUNTS:
            raise ValueError("a row has an unapproved shape")
        day = _day(row["day"])
        if any(type(row[k]) is not int or not -10 ** 9 < row[k] < 10 ** 9 for k in DAILY_COUNTS):  # a net count can be negative
            raise ValueError("a count is not a plain number")
        if last and day <= last:
            raise ValueError("its days are not in order")
        last = day
    if not last <= through <= at.date():
        raise ValueError("its days run past its reading")
    return through, rows


def content_problem(path, blob, state, at):
    """Why this file's whole before and after content is not a plain added record, or "". `blob` is (before, after,
    landed), read by exact commit: before at the merge base, after at the checked head, landed on main now (an open PR)
    or in its merge commit (a merged one)."""
    found = DAILY_RE.fullmatch(str(path or ""))
    if not found:
        return f"{path} has no approved schema, so the elected Chief reads it"
    if not isinstance(blob, (tuple, list)) or len(blob) != 3 or not all(isinstance(x, str) and x for x in blob):
        return f"{path}: its whole content could not be read"
    before, after, landed = blob
    if landed != (after if state == "MERGED" else before):
        return f"{path}: what lands on main is not the content that was checked"
    try:
        (was_through, was), (through, rows) = _daily(before, found[1], at), _daily(after, found[1], at)
    except (ValueError, RecursionError) as error:
        return f"{path}: not the approved schema ({error})"
    if len(rows) <= len(was) or rows[:len(was)] != was or through < was_through:
        return f"{path}: it changes or removes an existing record, or adds none"
    return ""


def diff_files(diff):
    """{path: [(sign, line)]} of a unified diff, or None when any part of it is not understood. Counted hunks, so a line
    of content can never pass for a header."""
    out, path, left = {}, None, [0, 0]
    for line in diff.split("\n"):
        if left[0] > 0 or left[1] > 0:
            sign = line[:1]
            if sign == "\\":
                continue
            if sign not in ("+", "-", " "):
                return None
            if sign != "+":
                left[0] -= 1
            if sign != "-":
                left[1] -= 1
            if min(left) < 0:
                return None
            out[path].append((sign, line[1:]))
            continue
        if line.startswith("diff --git "):
            m = re.fullmatch(r"diff --git a/(.+) b/\1", line)
            if not m or m[1] in out:
                return None
            path = m[1]
            out[path] = []
        elif line.startswith("@@"):
            m = re.match(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@", line)
            if not m or path is None:
                return None
            left = [int(m[1] or 1) if m[1] != "0" else 0, int(m[2] or 1) if m[2] != "0" else 0]
        elif line.startswith("--- "):
            if line not in (f"--- a/{path}", "--- /dev/null"):
                return None
        elif line.startswith("+++ "):
            if line != f"+++ b/{path}":
                return None
        elif line and not re.match(r"(?:index [0-9a-f]+\.\.[0-9a-f]+(?: 100644)?|new file mode 100644|\\ No newline.*)$", line):
            return None
    return None if left != [0, 0] else out


def trust_problem(pr, slug):
    """AGENTS.md: never a fork, never an account but the owner's. A missing field is a reason."""
    owner, _, name = str(slug or "").lower().partition("/")
    author, home = pr.get("author"), pr.get("headRepository")
    head_owner = pr.get("headRepositoryOwner")
    if not (owner and name and all(isinstance(x, dict) for x in (author, home, head_owner))):
        return "its author and source repository could not be read"
    if pr.get("isCrossRepository") is not False:
        return "it comes from a fork, or that could not be read"
    if str(author.get("login") or "").lower() != owner or author.get("is_bot") is not False:
        return "its author is not the repository owner"
    if str(head_owner.get("login") or "").lower() != owner or str(home.get("name") or "").lower() != name:
        return "its branch is not in this repository"
    return ""


MONEY = re.compile(r"(?i)\b(?:revenue|earnings?|rpm|payout|adsense|iban|sort code)\b[^\n]{0,30}(?:[£$€]\s*\d|\b\d)")
# Engine speed (J4672): RPM is excused only where its own clause is about machinery, nothing on the line is about money,
# its value is a plain engine speed, and every figure MONEY could pair with it is an engine speed or has a mechanical unit.
# Anything else is treated as ad RPM, with or without a currency sign.
SPEED = r"(?<![\d.,])(?!20[1-3]\d(?!\d))(?:\d{1,2},\d{3}|\d{3,5})(?!\d|[.,]\d|\s?%|[km]\b)"
MARK = r"[\s`*'\"~≈]*"
MECH_UNIT = r"(?:gal(?:lons)?\s?(?:/|per )\s?h(?:r|our)?|gph|mph|hp|inhg|psi|rpm)\b"
MECHANICAL = re.compile(r"(?i)\b(?:engines?|propellers?|crankshaft|throttle|supercharger|manifold pressures?|fuel mixtures?|gal/hr?)\b")
NOT_MECHANICAL = re.compile(
    r"(?i)[£$€¥]|\b(?:usd|gbp|eur|dollars?|pounds?|sterling|pence|cents?|e?cpm|ads?|advert\w*|adsense|revenues?|earn\w*|payouts?"
    r"|income|paid|pay|payments?|moneti[sz]\w*|sponsor\w*|views?|viewers?|impressions?|mille|per thousand|youtube|creators?"
    r"|analytics|subscribers?|search|recommend\w*|iban|sort code)\b")
CONTENT = re.compile(r"(?i)\b(?:videos?|films?|shorts|channel|topics?|niche|audience|uploads?)\b")
SPEED_AFTER = re.compile(rf"(?i)^{MARK}(?:(?:to|of|at|was|is|from|around|about|below|above|[:=]){MARK})?{SPEED}")
MECH_FIGURE = re.compile(rf"(?i)(?<![\d.,])(?:\d[\d,.]*{MARK}(?:→|-|–|to){MARK})?\d[\d,.]*{MARK}{MECH_UNIT}")


def mechanical_rpm(line, m):
    """Whether this "rpm" on the line is plainly an engine speed."""
    if NOT_MECHANICAL.search(line):
        return False
    breaks = [0] + [b.end() for b in re.finditer(r"[;|]|[.!?]\s", line)] + [len(line)]
    start = max(b for b in breaks if b <= m.start())
    clause = line[start:min(b for b in breaks if b >= m.end())]
    if not MECHANICAL.search(clause) or CONTENT.search(clause):
        return False
    after = line[m.end():]
    value = SPEED_AFTER.match(after)
    unit = re.search(rf"{SPEED}{MARK}$", line[:m.start()])
    named = re.search(r"(?i)\b(?:engine|propeller|crankshaft|cruise|cruising)\s+$", line[:m.start()])
    if not unit and not (named and value):
        return False
    known = [f.span() for f in MECH_FIGURE.finditer(after)]
    if value and (named or re.match(rf"(?i){MARK}(?:to|from)\b", after)):
        known.append(value.span())
    return all(any(a <= d.start() < b for a, b in known) for d in re.finditer(r"\d", after[:31]))


class MoneyFigure:
    """MONEY, reading past each RPM that is plainly an engine speed. The figures stay, for every other word to pair with."""

    def search(self, line):
        return MONEY.search(re.sub(r"(?i)\brpm\b", lambda m: "___" if mechanical_rpm(line, m) else m.group(), line))


PRIVATE = [("an email address", re.compile(r"[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")),
           ("a private network address", re.compile(
               r"(?<![\d.])(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}\.\d{1,3}(?![\d.])")),
           ("a private hostname", re.compile(r"\b[\w-]+\.(?:local|lan|ts\.net)\b", re.I)),
           ("a key or token", re.compile(r"AIza[\w-]{20,}|ya29\.[\w-]+|1//0[\w-]{20,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk[-_][\w-]{16,}"
                                         r"|xox[abprs]-[\w-]+|AKIA[A-Z0-9]{16}|eyJ[\w-]{10,}\.eyJ|-----BEGIN [A-Z ]*PRIVATE KEY"
                                         r"|Bearer\s+[\w.~+/-]{16,}")),
           ("a secret value", re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|(?:refresh|access)[_-]?token)\b[\"']?\s*[:=]\s*[\"']?[^\s\"',}]{6,}")),
           ("a revenue or payment figure", MoneyFigure())]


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


SHA40 = re.compile(r"[0-9a-f]{40}")


def merged_sha(pr):
    """The full merge commit of a PR GitHub reports as merged, else ""."""
    sha = str(((pr or {}).get("mergeCommit") or {}).get("oid") or "") if (pr or {}).get("state") == "MERGED" else ""
    return sha if SHA40.fullmatch(sha) else ""


def pr_problem(pr, files, diff, at, head="", slug="", blobs=None):
    """Why claudecode may not merge this PR, or "". Anything unread or unknown is a reason."""
    if not isinstance(pr, dict) or pr.get("state") not in ("OPEN", "MERGED"):
        return "the PR is not open, could not be read, or moved while it was read"
    trust = trust_problem(pr, slug)
    if trust:
        return trust
    if not all(SHA40.fullmatch(str(pr.get(k) or "")) for k in ("headRefOid", "baseRefOid")):
        return "its exact commits could not be read"
    if pr.get("isDraft") or pr.get("baseRefName") != "main":
        return "a draft, or not aimed at main"
    if head and not str(pr.get("headRefOid") or "").startswith(head):
        return "its head is not the commit that was parked"
    if not files or len(files) != pr.get("changedFiles"):
        return "its file list could not be read in full"
    for f in files:
        if not record_path(f.get("filename")):
            return f"{f.get('filename')} has no approved schema, so the elected Chief reads it"
        if f.get("status") != "modified":
            return f"{f.get('filename')} is {f.get('status')}, not edited"
    private = privacy_problem(diff or "")
    if private:
        return "privacy: " + private
    parsed = diff_files(diff)
    if parsed is None or set(parsed) != {f.get("filename") for f in files}:
        return "its diff does not match its file list"
    for path in parsed:
        why = content_problem(path, (blobs or {}).get(path), pr["state"], at)
        if why:
            return why
    if pr["state"] == "MERGED":
        return "" if merged_sha(pr) else "its merge commit could not be read"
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
