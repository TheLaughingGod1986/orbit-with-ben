"""Chief hand-offs that must not wait for a cloud session (J4509, Ben 3 Dec 2026).

Two narrow things, both pure here; chief_relay.py does the reading and running:
1. A finished Codex job parked as `publish via Claude Code: <worktree> <branch>` gets one claudecode publish job.
2. A job parked as `parked for Chief: merge PR ...` may be merged and closed by claudecode while Codex is the elected
   Chief or Claude is out, when every named PR is records-only, green, clean and private-data free. It grants no other
   Chief authority: anything the gate cannot prove stays with the elected Chief (fail closed). A path is not proof: a
   ruling, review, QA or receipt file must quote a Chief decision already closed in the queue (J4524).
"""
from __future__ import annotations
import datetime as dt
import re
import unicodedata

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


# Rulebooks and state other things act on. Never records, wherever they sit (Chief, J4524).
RULEBOOK_RE = re.compile(r"(?:^|[/_.-])(?:LEARNINGS?|RULES?|RULEBOOK|PLAYBOOK|POLICY|POLICIES|GUIDE(?:LINES?)?|STANDARDS?|SOP|CHECKLIST"
                         r"|README|DECISIONS?|BRIEF|TEMPLATE|CONFIG|SETTINGS|UPLOADS|OPEN_?LIBRARY|QUEUE|STATUS|PIPELINE|WIP)"
                         r"(?=$|[/_.-])|shorts?[_-]open|AGENTS|CLAUDE|GEMINI|HANDOVER", re.I)


def record_path(path):
    path = str(path or "")
    if (not path or ".." in path.split("/") or path.startswith("/") or not path.isascii() or not path.isprintable()
            or CODE_PATH_RE.search(path) or RULEBOOK_RE.search(path)):
        return False
    return any(p.search(path) for p in RECORD_PATHS)


# Data the studio's tools write. Everything else on the allowlist (any prose, and every review, audit, QA, listening,
# receipt or Buffer file) can carry a ruling, so it needs the evidence below.
DATA_PATH_RE = re.compile(r"^(?:jobs/readbacks|05_Analytics)/.+\.(?:json|jsonl|ndjson|csv)$"
                          r"|^(?:.+/)?[\w.-]*ledger[\w.-]*\.(?:json|jsonl|ndjson|csv)$", re.I)
RULING_PATH_RE = re.compile(r"(?:^|/)(?:reviews|audits|panels)/|listen|receipt|buffer_|(?<![a-z])qa(?![a-z])|review|verdict", re.I)
DECISION_RE = re.compile(
    r"(?<![a-z])(?:pass(?:e[sd]|ing)?|fail(?:e[sd])?|ok(?:ay)?|final|approv\w*|accept\w*|reject\w*|rul(?:e[sd]?|ings?)|verdicts?|decid\w*"
    r"|decisions?|keep|kept|authori[sz]\w*|sign(?:ed)?[ _-]?off|clear(?:ed|ance)?|green[ _-]?light\w*|spend\w*|spent|cost\w*|budget\w*"
    r"|credits?|buy|bought|purchas\w*|pay|paid|charg\w*|publish\w*|schedul\w*|upload\w*|privacy|public|unlisted|private|live"
    r"|retitl\w*|delet\w*|deploy\w*|merg\w*|releas\w*|waiv\w*|ship(?:ped|ping)?|send|sent|ready|must|never|always|should"
    r"|default|standing|mandatory|required?|winners?|go|chief|ben)(?![a-z])", re.I)
PROSE_RE = re.compile(r"(?:[A-Za-z']+[ ,;:.]+){7,}[A-Za-z']+")
CITE_RE = re.compile(r'^(?:records decision:\s*|"records_decision"\s*:\s*")(J\d{4})"?,?$', re.I)
# A measurement under one of these names is not a decision.
MEASURE_RE = re.compile(
    r"""^(?:[-*]\s+)?"?(?:date|commit|head|sha256|size|bytes|frames|fps|duration|lufs|true[ _]peak|width|height|pr|job)"?\s*:\s*"""
    r"""(?:"?[0-9a-f]{7,64}"?|"?-?[\d.:T+Z/-]+ ?(?:s|ms|dB|dBTP|LUFS|MB|GB|px|fps|Z)?"?|"?J\d{4}"?|#\d+),?$""", re.I)
# Agents that can hold elected-Chief authority in their own name. claudecode pushes these PRs, so never its own say.
DECIDERS = {"claude", "codex", "gemini", "chief", "grok"}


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


def _plain(line):
    return re.sub(r"\s+", " ", re.sub(r"^[\s>#*+-]+", "", str(line))).strip(" *_")


def _hidden(line):
    """Text that could hide a word from the checks: look-alike letters, invisible characters, escapes."""
    return (any(unicodedata.category(c) in ("Cf", "Cc", "Co", "Cn") and c != "\t" or (c.isalpha() and not c.isascii()) for c in line)
            or re.search(r"\\(?:u|x)[0-9a-f]{2}|&#|&\w+;", line, re.I) is not None)


def decision_of(rows, jid, parked_id):
    """The closed elected-Chief job `jid` (kind chief, ended by an agent of the Chief chain), or None."""
    job = next((j for j in rows or [] if j.get("id") == jid), None)
    if not job or jid == parked_id or job.get("status") != "done" or not workflow.role_job(job):
        return None
    by, ended = _ended(job)
    return job if by in DECIDERS and ended else None


def evidence_problem(path, lines, rows, parked_id, at):
    """Why this file's change is not proved to be a plain record, or "". Ambiguity stays with the elected Chief."""
    changed = [(sign, text) for sign, text in lines if sign != " " and text.strip()]
    if not any(sign == "+" for sign, _ in changed):
        return f"{path}: nothing is added"
    if any(_hidden(text) for _, text in changed):
        return f"{path}: text the checks cannot read plainly"
    added = {t.strip().rstrip(",") for sign, t in changed if sign == "+"}
    if any(sign == "-" and t.strip().rstrip(",") not in added for sign, t in changed):
        return f"{path}: it changes or removes an existing record"
    if DATA_PATH_RE.search(path) and not RULING_PATH_RE.search(path):
        for _, text in lines:  # context too: the key above a changed value says what the value means
            spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", text)
            if DECISION_RE.search(spaced.replace("_", " ")) or PROSE_RE.search(spaced):
                return f"{path}: it may record a decision, so the elected Chief reads it"
        return ""
    plain = [(_plain(t), t) for sign, t in changed if sign == "+"]
    cites = {m[1].upper() for text, _ in plain if (m := CITE_RE.match(text))}
    if len(cites) != 1:
        return f"{path}: it does not cite one existing Chief decision (Records decision: Jnnnn)"
    jid = cites.pop()
    job = decision_of(rows, jid, parked_id)
    if not job:
        return f"{path}: {jid} is not a closed elected-Chief decision"
    result = str(job.get("result") or "")
    ended = _ended(job)[1]
    if ended > at:
        return f"{path}: {jid} is dated after this check"
    # The decision must be about this file: its own review folder, or the ruling names the path.
    if f"/{jid.lower()}/" not in "/" + path.lower() and not re.search(re.escape(path) + r"(?![\w./-]*\w)", result):
        return f"{path}: {jid} does not name this file"
    said = {_plain(x) for x in result.split("\n")} | {_plain(x) for x in re.split(r"(?<=[.;])\s+|\n", result)}
    for text, _ in plain:
        bare = text.strip('",')
        if not text or text in "{}[]" or text in ("},", "],") or CITE_RE.match(text) or MEASURE_RE.match(text):
            continue
        if text not in said and bare not in said:
            return f"{path}: a line is not in {jid}'s ruling"
    return ""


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


SHA40 = re.compile(r"[0-9a-f]{40}")


def merged_sha(pr):
    """The full merge commit of a PR GitHub reports as merged, else ""."""
    sha = str(((pr or {}).get("mergeCommit") or {}).get("oid") or "") if (pr or {}).get("state") == "MERGED" else ""
    return sha if SHA40.fullmatch(sha) else ""


def pr_problem(pr, files, diff, at, head="", slug="", rows=(), parked_id=""):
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
        if f.get("status") not in ("added", "modified"):
            return f"{f.get('filename')} is {f.get('status')}, not added or edited"
        if not record_path(f.get("filename")):
            return f"{f.get('filename')} is not a record"
    private = privacy_problem(diff or "")
    if private:
        return "privacy: " + private
    parsed = diff_files(diff)
    if parsed is None or set(parsed) != {f.get("filename") for f in files}:
        return "its diff does not match its file list"
    for path, lines in parsed.items():
        why = evidence_problem(path, lines, rows, parked_id, at)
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
