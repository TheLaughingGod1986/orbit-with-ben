"""J4509: Codex publish hand-offs and the narrow records-only merge."""
import datetime as dt
import difflib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chief_relay as cr
import jobs
import relay_handoffs as rh
import workflow_state as flow

AT = dt.datetime(2026, 12, 3, 1, tzinfo=dt.timezone.utc)
SHA = "a5f0ee514b" + "c" * 30
SLUGS = {"owb": "me/orbit-with-ben", "hos": "me/history-of-science"}


def codex(result="publish via Claude Code: /scratch/J1 codex/J1-x; finished a5f0ee514b, tests pass", **kw):
    job = {"id": "J0001", "repo": "owb", "status": "blocked", "result": result, "kind": "assembly", "title": "t",
           "history": [{"at": cr.iso(AT), "by": "codex", "what": "blocked: x"}]}
    return {**job, **kw}


def parked(result="parked for Chief: merge PR #12 (head " + SHA + ", privacy clean)", **kw):
    job = {"id": "J0002", "repo": "owb", "status": "blocked", "result": result, "kind": "review", "title": "t", "body": "",
           "needs": "mini", "by": "gemini", "history": [{"at": cr.iso(AT), "by": "gemini", "what": "blocked: x"}]}
    return {**job, **kw}


def pr(**kw):
    return {"state": "OPEN", "isDraft": False, "baseRefName": "main", "headRefOid": SHA, "baseRefOid": "b" * 40, "changedFiles": 1,
            "author": {"login": "me", "is_bot": False}, "isCrossRepository": False, "headRefName": "codex/x",
            "headRepository": {"name": "orbit-with-ben"}, "headRepositoryOwner": {"login": "me"}, "mergeCommit": None,
            "statusCheckRollup": [{"status": "COMPLETED", "conclusion": "SUCCESS"}], "createdAt": cr.iso(AT - dt.timedelta(hours=1)),
            "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN", **kw}


def patch(path, *added, removed=(), context=()):
    body = [" " + x for x in context] + ["-" + x for x in removed] + ["+" + x for x in added]
    return (f"diff --git a/{path} b/{path}\nindex aaa1..bbb2 100644\n--- a/{path}\n+++ b/{path}\n"
            f"@@ -1,{len(context) + len(removed)} +1,{len(context) + len(added)} @@\n" + "\n".join(body) + "\n")


def one(path, status="added"):
    return [{"filename": path, "status": status}]


DATA = "05_Analytics/owb/channel_daily.json"
REVIEW = "jobs/reviews/J0100/REVIEW.md"
SLUG = "me/orbit-with-ben"


def row(day, **kw):
    return {"day": day, "views": 3, "minutes": 1, "subsGained": 0, "subsLost": 0, "likes": 0, "comments": 0, "shares": 0, **kw}


ROWS = [row(f"2026-10-{n:02d}") for n in range(1, 31)]


def daily(rows, through="2026-12-01", **kw):
    """Written one key to a line, so an enclosing key is far outside the three lines of context a diff shows."""
    return json.dumps({"channel": "owb", "through": through, "rows": rows, **kw}, indent=1) + "\n"


NEW = row("2026-11-30", views=12)
BEFORE, AFTER = daily(ROWS), daily(ROWS + [NEW])
BLOBS = {DATA: (BEFORE, AFTER, BEFORE)}
LANDED = {DATA: (BEFORE, AFTER, AFTER)}
FILES = one(DATA, "modified")


def unified(path, before, after):
    lines = difflib.unified_diff(before.splitlines(), after.splitlines(), "a/" + path, "b/" + path, lineterm="")
    return f"diff --git a/{path} b/{path}\nindex aaa1..bbb2 100644\n" + "\n".join(lines) + "\n"


DIFF = unified(DATA, BEFORE, AFTER)


class Publish(unittest.TestCase):
    def test_parses_the_hand_off(self):
        self.assertEqual(rh.publish_request(codex(), AT), {"job": "J0001", "repo": "owb", "worktree": "/scratch/J1",
                                                           "branch": "codex/J1-x", "commit": "a5f0ee514b"})

    def test_refused_push_counts_even_without_the_prefix(self):
        self.assertTrue(rh.publish_request(codex("Sandbox rejected direct push; /scratch/J1 codex/J1-x at a5f0ee514b"), AT))

    def test_not_for_cancelled_open_other_agents_ben_or_local_work(self):
        for j in (codex(status="cancelled"), codex(status="open"), codex(awaits_ben={"what": "x"}), codex(needs="ben"),
                  codex(history=[{"at": cr.iso(AT), "by": "gemini", "what": "blocked: x"}]),
                  codex(result="publish via Claude Code: /scratch/J1 codex/J1-x a5f0ee514b. Do not publish yet"),
                  codex(result="publish via Claude Code: no place named")):
            self.assertIsNone(rh.publish_request(j, AT))

    def test_old_done_job_is_history(self):
        j = codex(status="done")
        self.assertTrue(rh.publish_request(j, AT))
        self.assertIsNone(rh.publish_request(j, AT + dt.timedelta(days=2)))

    def test_never_twice_for_a_commit(self):
        req = rh.publish_request(codex(), AT)
        self.assertFalse(rh.already_queued([codex()], req))
        for other in ({"id": "J9", "status": "cancelled", "publish_key": "owb@a5f0ee514b"},
                      {"id": "J9", "title": "Publish J0001", "body": "commit " + SHA}):
            self.assertTrue(rh.already_queued([codex(), other], req))
        self.assertFalse(rh.already_queued([{"id": "J9", "title": "Verify condition", "recheck_of": "J0001",
                                             "body": "publish " + SHA}], req))

    def queue(self, there, rows=None):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cr, "STUDIO", pathlib.Path(tmp)), \
                mock.patch.object(cr, "published_already", return_value=there), mock.patch.object(cr, "log"), \
                mock.patch.object(cr, "jobs_py") as run:
            run.return_value.returncode = 0
            cr.write_json(pathlib.Path(tmp) / "jobs/queue.json", {"jobs": rows or [codex()]})
            return cr.queue_publish_jobs(AT), run

    def test_queues_once_with_the_brief(self):
        added, run = self.queue(False)
        self.assertEqual(added, ["J0001"])
        argv = run.call_args.args
        self.assertEqual(argv[argv.index("--for") + 1], "claudecode")
        self.assertIn("--mini-only", argv)
        body = argv[argv.index("--body") + 1]
        for part in ("/scratch/J1", "codex/J1-x", "a5f0ee514b", "PUBLIC", "without force", "parked for Chief: merge PR"):
            self.assertIn(part, body)

    def test_codex_is_told_to_finish_before_requesting_publication(self):
        for leader in ("codex", "claude"):
            prompt = cr.authority_prompt("codex", leader)
            self.assertIn("keep working to completion", prompt)
            self.assertIn("publish via Claude Code: <worktree> <branch>", prompt)
            self.assertIn("original job stays held", prompt)
        self.assertNotIn("publish via Claude Code:", cr.authority_prompt("gemini", "claude"))

    def test_queue_failure_leaves_original_held_for_next_pass(self):
        original = codex()
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cr, "STUDIO", pathlib.Path(tmp)), \
                mock.patch.object(cr, "published_already", return_value=False), mock.patch.object(cr, "log"), \
                mock.patch.object(cr, "jobs_py", return_value=None) as run:
            path = pathlib.Path(tmp) / "jobs/queue.json"
            cr.write_json(path, {"jobs": [original]})
            self.assertEqual(cr.queue_publish_jobs(AT), [])
            self.assertEqual(cr.queue_publish_jobs(AT), [])
            self.assertEqual(run.call_count, 2)
            self.assertEqual(cr.read_json(path)["jobs"], [original])

    def test_skips_published_unreadable_and_already_queued(self):
        for there, rows in ((True, None), (None, None), (False, [codex(), {"id": "J9", "publish_key": "owb@a5f0ee514b"}])):
            added, run = self.queue(there, rows)
            self.assertEqual(added, [])
            run.assert_not_called()


class Gate(unittest.TestCase):
    def problem(self, p=None, files=FILES, diff=DIFF, head="", blobs=BLOBS):
        return rh.pr_problem(p or pr(), files, diff, AT, head, SLUG, blobs)

    def content(self, after, before=BEFORE, landed=None, p=None):
        """The whole gate over a PR that turns `before` into `after`, with the diff GitHub would show."""
        return self.problem(p, diff=unified(DATA, before, after), blobs={DATA: (before, after, before if landed is None else landed)})

    def record(self, path, *added, status="modified", **kw):
        text = "\n".join(added)
        return self.problem(files=one(path, status), diff=patch(path, *added, **kw), blobs={path: ("{}", text, "{}")})

    def test_clean_records_pr_passes(self):
        self.assertEqual(self.problem(head=SHA), "")
        self.assertEqual(self.problem(pr(statusCheckRollup=[])), "")

    def test_paths(self):
        for p in (DATA, "05_Analytics/hos/channel_daily.json"):
            self.assertTrue(rh.record_path(p), p)
        for p in ("studio/RULES.md", "AGENTS.md", "x/CLAUDE.md", ".github/workflows/ci.yml", "scripts/a_ledger.json", "",
                  "jobs/reviews/J1/REVIEW.md", "jobs/readbacks/J1.json", "jobs/readbacks/J1/approvals.json", "jobs/queue.json",
                  "05_Analytics/owb/REPORT.md", "05_Analytics/owb/snapshots/2026-12-01.json", "05_Analytics/tests/THUMB_LEDGER.json",
                  "05_Analytics/ai_spend/ledger.jsonl", "00_Brand/Channel-Setup/audits/x/AUDIT.md", "04_Audio/vo_ledger.json",
                  "02_Video-Projects/064_X/qa/pass.json", "02_Video-Projects/064_X/listening/v1.md",
                  "02_Video-Projects/064_X/UPLOAD_RECEIPT.json", "00_Brand/Channel-Setup/social/BUFFER_POSTS.json",
                  "00_Brand/Channel-Setup/social/UPLOADS.json", "x/" + DATA, DATA + "\n", DATA + ".md", DATA.upper(),
                  "05_Analytics/x/../owb/channel_daily.json", "05_Analytics/\u043ewb/channel_daily.json"):
            self.assertFalse(rh.record_path(p), p)

    def test_refusals(self):
        for kw in ({"state": "CLOSED"}, {"isDraft": True}, {"baseRefName": "dev"}, {"changedFiles": 2}, {"mergeable": "UNKNOWN"},
                   {"mergeStateStatus": "BEHIND"}, {"statusCheckRollup": None},
                   {"statusCheckRollup": [{"status": "IN_PROGRESS", "conclusion": ""}]},
                   {"statusCheckRollup": [{"state": "FAILURE"}]},
                   {"statusCheckRollup": [], "createdAt": cr.iso(AT)}):
            self.assertTrue(self.problem(pr(**kw)), kw)
        self.assertTrue(self.problem(head="deadbee1"))
        self.assertTrue(self.problem(files=[]))
        for status in ("added", "removed", "renamed", "copied", None):
            self.assertTrue(self.problem(files=[{"filename": FILES[0]["filename"], "status": status}]))
        self.assertTrue(rh.pr_problem(None, None, None, AT))

    def test_privacy(self):
        for line in ("write to " + "some.one" + "@" + "example.com", "host " + ".".join(("192", "168", "1", "9")), "key AIza" + "x" * 35,
                     "ghp_" + "a" * 36, "api_key: abcdef123", "revenue was £120", "nas.local"):
            self.assertIn("privacy", self.problem(diff=patch(DATA, line)), line)
        for bad in ("", DIFF.replace("index aaa1..bbb2 100644", "new file mode 120000"), DIFF + "Binary files a and b differ\n"):
            self.assertTrue(self.problem(diff=bad))

    def test_engine_speed_is_not_ad_rpm(self):
        for line in ("reducing P-38 cruise RPM to `~1,600`, leaning fuel mixture out of auto-rich with higher manifold pressure, cutting fuel",
                     "reducing cruise RPM to **~1,600** with leaned mixture and higher manifold pressure\u2014cutting fuel burn",
                     "Lindbergh cruise settings (`~1,600` RPM, `~120` \u2192 `~70` gal/hr) with Col. Charles MacDonald's 475th FG",
                     "\"reduce the standard 2,200 rpm to 1,600, set fuel mixtures to 'auto-lean,' and slightly increase manifold pressures\"",
                     "engine RPM: 2400", "the engine ran at 1,600 rpm, 70 gal/hr"):
            self.assertEqual(rh.privacy_problem("+" + line), "", line)

    def test_ad_rpm_and_ambiguous_rpm_are_still_refused(self):
        for line in ("RPM \u00a34.20", "RPM: $12", "ad RPM was 4.20", "rpm 4", "RPM to 1,600", "cruise RPM to 1,600", "1,600 RPM to 1,800",
                     "engine RPM 4.20", "engine RPM to \u00a31,600", "engine RPM 1,600 USD", "the engine video RPM 412", "engine film: 1,600 RPM to 412",
                     "search engine RPM 1,600", "In 2026 RPM 412, engine topic", "engine 2026 RPM to 412", "1,600 views, engine RPM 412",
                     # mixed clauses
                     "engine RPM to 1,600; RPM 4.20", "engine RPM to 1,600 and ours was RPM 4.20", "RPM 4.20; engine RPM to 1,600",
                     "engine RPM to 1,600, then 4.20", "the engine ran at 1,600 rpm, 4.20 each", "engine RPM 1,600, ad RPM 4.20",
                     "cruise engine RPM to 1,600; revenue 420", "revenue 1,600 rpm engine", "engine RPM 1,600, earnings of 90",
                     "engine RPM 1,600, payout 90", "engine RPM 1,600, IBAN GB00", "engine RPM 1,600, sort code 00", "engine RPM 1,600 | adsense 9",
                     "| engine | 1,600 rpm | RPM | 4.20 |", "Engine speed. RPM to 1,600"):
            self.assertEqual(rh.privacy_problem("+" + line), "a revenue or payment figure", line)
        self.assertEqual(rh.privacy_problem("+engine RPM to 1,600\n+RPM 4.20"), "a revenue or payment figure")
        self.assertEqual(rh.privacy_problem("+engine RPM to 1,600, api_key: abcdef123"), "a secret value")

    # ---- finding 1: trusted origin
    def test_foreign_or_unknown_origin_is_refused(self):
        for kw in ({"isCrossRepository": True}, {"isCrossRepository": None}, {"author": {"login": "other", "is_bot": False}},
                   {"author": {"login": "me", "is_bot": True}}, {"author": {"login": "me"}}, {"author": None}, {"author": "me"},
                   {"headRepositoryOwner": {"login": "other"}}, {"headRepositoryOwner": None}, {"headRepository": None},
                   {"headRepository": {"name": "copy"}}, {"headRefOid": ""}, {"headRefOid": SHA[:10]}, {"baseRefOid": None}):
            self.assertTrue(self.problem(pr(**kw)), kw)
        for key in ("author", "isCrossRepository", "headRepository", "headRepositoryOwner", "baseRefOid", "headRefOid"):
            p = pr()
            del p[key]
            self.assertTrue(self.problem(p), key)
        self.assertTrue(rh.pr_problem(pr(), FILES, DIFF, AT))  # no repository to compare with
        self.assertTrue(self.problem(pr(state="MERGED", isCrossRepository=True, mergeCommit={"oid": "d" * 40})))

    # ---- finding 2: rulings and rules are not records (first and second Chief review)
    def test_a_new_chief_pass_is_refused(self):
        for p in (REVIEW, "jobs/reviews/J1/REVIEW.md", "02_Video-Projects/064_X/qa/pass.json"):
            for status in ("added", "modified"):
                self.assertIn("elected Chief", self.record(p, "Verdict: PASS", status=status), p)
        self.assertTrue(self.record("02_Video-Projects/064_X/UPLOAD_RECEIPT.json", '{"privacy": "public"}'))

    def test_a_quoted_pass_with_a_substituted_hash_is_refused(self):
        for digest in ("a" * 64, "b" * 64):  # the ruling's own hash and a swapped one: neither is delegated
            self.assertIn("elected Chief", self.record(REVIEW, "Records decision: J0100", "PASS on v03; picture and sound verified.",
                                                       "sha256: " + digest))
        for p in ("02_Video-Projects/064_X/qa/pass.json", "02_Video-Projects/064_X/listening/v03.json"):
            self.assertTrue(self.record(p, '"records_decision": "J0100",', '"sha256": "' + "b" * 64 + '"'), p)

    def test_a_quoted_pass_without_its_restriction_is_refused(self):
        for quote in ("PASS on v03.", "PASS on v03. Do not upload before the hold clears.", "PASS on v03"):
            self.assertTrue(self.record(REVIEW, "Records decision: J0100", quote), quote)

    def test_a_nested_approval_beyond_the_diff_context_is_refused(self):
        # In a file with no schema.
        doc = {"approvals": ["film-%03d" % n for n in range(40)]}
        after = {"approvals": doc["approvals"] + ["film-064"]}
        texts = [json.dumps(x, indent=1) + "\n" for x in (doc, after)]
        for p in ("jobs/readbacks/J1.json", "05_Analytics/owb/state.json", "04_Audio/vo_ledger.json"):
            diff = unified(p, *texts)
            self.assertNotIn("approvals", diff)
            self.assertIn("schema", self.problem(files=one(p, "modified"), diff=diff, blobs={p: (*texts, texts[0])}), p)
        # And in the one that has one: the key is already on main, the diff shows only harmless rows.
        before, after = daily(ROWS, approvals=ROWS), daily(ROWS, approvals=ROWS + [NEW])
        self.assertNotIn("approvals", unified(DATA, before, after))
        self.assertIn("top level", self.content(after, before))
        nested = [row("2026-10-01", approvals=ROWS)] + ROWS[1:]
        before, after = daily(nested), daily([row("2026-10-01", approvals=ROWS + [NEW])] + ROWS[1:])
        self.assertNotIn("approvals", unified(DATA, before, after))
        self.assertIn("row", self.content(after, before))

    def test_every_key_and_value_is_named_by_the_schema(self):
        self.assertEqual(self.content(AFTER), "")
        self.assertEqual(self.content(daily(ROWS + [{**NEW, "likes": -1}])), "")  # a like taken back
        for extra in ({"approved": 1}, {"note": "PASS"}, {"views": "PASS"}, {"views": True}, {"views": 1.5}, {"views": -10 ** 9}, {"views": None},
                      {"views": [1]}, {"views": {"approvals": 1}}, {"views": 10 ** 9}, {"day": "2026-11-31"}, {"day": "20261130"},
                      {"day": "2026-11-30 PASS"}, {"day": 1}, {"day": "2026-10-30"}, {"day": "2026-12-25"}):
            self.assertTrue(self.content(daily(ROWS + [{**NEW, **extra}])), extra)
        short = {k: v for k, v in NEW.items() if k != "likes"}
        for after in (daily(ROWS + [short]), daily(ROWS + ["PASS"]), daily(ROWS + [[]]), daily(ROWS + [NEW], approvals=[]),
                      daily(ROWS + [NEW], channel="hos"), daily(ROWS + [NEW], through="2026-12-25"), daily(ROWS + [NEW], through="x"),
                      daily({"a": NEW}), "[]", "null", "{", AFTER + "PASS", AFTER.replace('"views": 12', '"views": NaN'),
                      AFTER.replace('"views": 12', '"views": 12, "views": 13'), AFTER.replace('"views": 12', '"vi\\u0065ws": 1, "views": 12'),
                      AFTER.replace('"rows"', '"approvals": [], "rows": [], "rows"'), "[" * 100000):
            self.assertTrue(self.content(after), after[:80])

    def test_an_existing_record_is_never_rewritten(self):
        for rows in (ROWS, ROWS[:-1] + [NEW], [row("2026-10-01", views=99)] + ROWS[1:] + [NEW], ROWS[1:] + [NEW], [NEW]):
            self.assertTrue(self.content(daily(rows)))
        self.assertTrue(self.content(daily(ROWS + [NEW], through="2026-11-30")))  # its reading goes back
        self.assertTrue(self.content(AFTER, daily([])))

    def test_the_whole_content_must_be_read_and_must_be_what_lands(self):
        for blob in (None, (), (BEFORE, AFTER), (None, AFTER, BEFORE), (BEFORE, None, BEFORE), (BEFORE, AFTER, None), ("", AFTER, ""), AFTER,
                     (BEFORE, AFTER, daily(ROWS[:-1])), (BEFORE, AFTER, AFTER)):
            self.assertTrue(self.problem(blobs={DATA: blob}), str(blob)[:40])
        self.assertTrue(self.problem(blobs={}))
        self.assertTrue(self.problem(blobs=None))
        done = pr(state="MERGED", mergeCommit={"oid": "d" * 40})
        self.assertEqual(self.problem(done, blobs=LANDED), "")
        self.assertIn("lands", self.problem(done, blobs={DATA: (BEFORE, AFTER, daily(ROWS + [NEW, row("2026-12-01")]))}))

    def test_rulebooks_are_never_records(self):
        for p in ("05_Analytics/LEARNINGS.md", "05_Analytics/owb/LEARNINGS.json", "05_Analytics/THUMBNAIL_AND_TITLE_RULES.md",
                  "05_Analytics/tests/panels/x/DECISION.md", "05_Analytics/PLAYBOOK.md", "05_Analytics/hos/standards.csv",
                  "jobs/reviews/J1/GUIDELINES.md", "audits/x/README.md", "05_Analytics/UPLOADS.json", "05_Analytics/SHORTS_OPEN.json",
                  "audits/x/status.json", "05_Analytics/L\u0415ARNINGS.json", "05_Analytics/owb/NOTES.md"):
            self.assertFalse(rh.record_path(p), p)
            self.assertTrue(self.record(p, "A standing line"), p)

    # ---- finding 3: the diff belongs to the checked head
    def test_the_diff_must_match_the_file_list(self):
        self.assertTrue(self.problem(diff=patch("jobs/readbacks/J2.json", "1")))
        self.assertTrue(self.problem(diff=DIFF + patch("scripts/x.py", "1")))
        for bad in (DIFF + "+stray\n", patch(DATA, "1").replace("+1,1 @@", "+1,2 @@"), DIFF.replace("+++ b/" + DATA, "+++ b/x"),
                    DIFF.replace("index aaa1..bbb2 100644", "old mode 100644"), DIFF + DIFF):
            self.assertIsNone(rh.diff_files(bad), bad)
        # Content that looks like a header is still content.
        fake = patch(DATA, "+++ b/x", "diff --git a/y b/y")
        self.assertEqual(list(rh.diff_files(fake)), [DATA])

    def test_a_merged_pr_needs_its_full_merge_commit(self):
        for commit in (None, {}, {"oid": "d" * 7}):
            self.assertTrue(self.problem(pr(state="MERGED", mergeCommit=commit)))

    def test_merge_request_is_only_a_merge(self):
        self.assertEqual(rh.merge_request(parked(), SLUGS)["prs"], [("me/orbit-with-ben", 12)])
        two = rh.merge_request(parked("parked for Chief: merge HOS PR #3 and https://github.com/me/orbit-with-ben/pull/4, then close J0002"), SLUGS)
        self.assertEqual(two["prs"], [("me/history-of-science", 3), ("me/orbit-with-ben", 4)])
        for text in ("merge PR #1 and rule on v02", "merge PR #1, then close J0002 and J0003", "merge PR #1 (supersedes #2, close #2)",
                     "merge PR #1 & #2", "merge PR #1 then deploy", "merge FOH PR #1", "merge https://github.com/x/y/pull/1",
                     "merge the branch", "merge PR #1, then release J0005"):
            self.assertIsNone(rh.merge_request(parked("parked for Chief: " + text), SLUGS), text)
        for kw in ({"kind": "chief"}, {"for": "chief"}, {"hold": {"type": "ben"}}, {"awaits_ben": 1}, {"needs": "ben"}, {"status": "done"}):
            self.assertIsNone(rh.merge_request(parked(**kw), SLUGS), kw)


class Read(unittest.TestCase):
    """read_pr against GitHub as it answers: metadata, files by commit, diff by commit, metadata again."""
    def read(self, first, again, files=None, diff=DIFF, fork="f" * 40, tip=BEFORE):
        files = json.dumps(FILES[0]) + "\n" if files is None else files
        metas = [json.dumps(first) if first else None, json.dumps(again) if again else None]
        self.calls = []

        def out(argv, *a, **k):
            self.calls.append(argv)
            if argv[:3] == ["gh", "pr", "view"]:
                return metas.pop(0)
            if "/contents/" in argv[2]:
                return {"f" * 40: BEFORE, SHA: AFTER, "e" * 40: tip}.get(argv[2].split("?ref=")[1])
            if argv[2].endswith("/commits/main"):
                return "e" * 40 + "\n"
            if argv[-1] == ".merge_base_commit.sha":
                return (fork or "") + "\n"
            return (diff if "-H" in argv else files) or None
        with mock.patch.object(cr, "_out", side_effect=out):
            return cr.read_pr(SLUG, 12)

    def test_content_is_read_by_commit(self):
        got = self.read(pr(), pr())
        self.assertEqual(got[1:], (FILES, DIFF, BLOBS))
        refs = [a[2].split("?ref=")[1] for a in self.calls if "/contents/" in a[2]]
        self.assertEqual(refs, ["f" * 40, SHA, "e" * 40])
        for argv in self.calls[1:3]:
            self.assertIn(f"repos/{SLUG}/compare/{'b' * 40}...{SHA}", argv)
        self.assertFalse([a for a in self.calls if "diff" in a])
        for field in ("author", "isCrossRepository", "headRepositoryOwner", "headRepository", "baseRefOid"):
            self.assertIn(field, self.calls[0][-1].split(","))

    def test_a_pr_that_moves_between_reads_is_refused(self):
        for kw in ({"headRefOid": "c" * 40}, {"baseRefOid": "c" * 40}, {"baseRefName": "dev"}, {"isDraft": True}, {"changedFiles": 2},
                   {"state": "MERGED"}, {"author": {"login": "other"}}, {"isCrossRepository": True}):
            self.assertEqual(self.read(pr(), pr(**kw)), (None,) * 4, kw)

    def test_anything_unread_is_refused(self):
        for first, again, kw in ((None, pr(), {}), (pr(), None, {}), (pr(headRefOid=""), pr(), {}), (pr(), pr(), {"diff": ""}),
                                 (pr(), pr(), {"files": "not json"})):
            self.assertEqual(self.read(first, again, **kw), (None,) * 4)
        for fork in ("", "abc"):
            self.assertEqual(self.read(pr(), pr(), fork=fork), (None,) * 4)
        got = self.read(pr(), pr(), tip=None)  # one file unread: the gate refuses it
        self.assertTrue(rh.pr_problem(*got[:3], AT, "", SLUG, got[3]))

    def test_main_moved_under_the_file(self):
        got = self.read(pr(), pr(), tip=daily(ROWS[:-1]))
        self.assertIn("lands", rh.pr_problem(*got[:3], AT, "", SLUG, got[3]))

    def test_files_without_a_schema_are_not_fetched(self):
        got = self.read(pr(), pr(), files=json.dumps(one(REVIEW)[0]) + "\n")
        self.assertEqual(got[3], {})
        self.assertFalse([a for a in self.calls if "/contents/" in a[2]])

    def test_content_that_is_not_text_is_refused(self):
        with mock.patch.object(cr.subprocess, "run", side_effect=UnicodeDecodeError("utf-8", b"x", 0, 1, "bad")):
            self.assertIsNone(cr._out(["gh"]))


    def test_settled_checks_come_from_the_second_reading(self):
        self.assertEqual(self.read(pr(mergeable="UNKNOWN"), pr())[0]["mergeable"], "MERGEABLE")


class Delegate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = pathlib.Path(tmp.name)
        for target, value in (("STATE", root / "state"), ("STUDIO", root / "repo")):
            self.start(mock.patch.object(cr, target, value))
        self.leader, self.out = "codex", False
        self.start(mock.patch.object(cr, "acting", side_effect=lambda *a: ([], self.leader)))
        self.start(mock.patch.object(cr, "claude_out", side_effect=lambda *a: (self.out, "")))
        self.start(mock.patch.object(cr, "repo_slugs", return_value=SLUGS))
        self.start(mock.patch.object(cr, "log"))
        self.start(mock.patch.object(cr, "job_chain", return_value=None))
        self.job = parked()
        self.data = {"jobs": [self.job]}
        cr.write_json(cr.STUDIO / "jobs/queue.json", self.data)

    def start(self, patch):
        self.addCleanup(patch.stop)
        return patch.start()

    def refresh(self, p=None, at=AT):
        with mock.patch.object(cr, "read_pr", return_value=(p or pr(), FILES, DIFF, BLOBS)) as read:
            cr.refresh_records_merges(at, self.data)
        return read

    def test_only_while_codex_is_chief_or_claude_is_out(self):
        for leader, out, want in (("codex", False, "codex"), ("claude", False, ""), ("gemini", True, "gemini"),
                                  ("claudecode", True, ""), (None, True, "")):
            self.leader, self.out = leader, out
            self.assertEqual(cr.records_delegate(AT, self.job), want)

    def test_dispatch_wakes_claudecode_and_no_one_else(self):
        self.refresh()
        pick = lambda up: flow.select_dispatch(self.data, AT, "codex", up, lambda j, w: "", review_ids={"J0002"},
                                               delegate=lambda j: cr.dispatch_delegate(AT, j, self.data, up))
        self.assertEqual(pick({"codex", "claudecode"})["worker"], "claudecode")
        with mock.patch.object(cr, "stale_dispatch_delegate", return_value=None):
            self.assertEqual(pick({"codex"})["worker"], "codex")
        # No general Chief authority comes with it.
        self.assertFalse(cr.is_elected_chief("claudecode", AT))
        with mock.patch.object(cr, "stale_chief_job", return_value=False):
            self.assertFalse(cr.elected_for("claudecode", AT, self.job))

    def test_failed_gate_changed_park_and_three_tries_go_to_the_elected_chief(self):
        self.refresh(pr(isDraft=True))
        self.assertFalse(cr.records_dispatch(AT, self.job))
        self.refresh(at=AT + dt.timedelta(minutes=11))
        self.assertTrue(cr.records_dispatch(AT, self.job))
        state = cr.read_json(cr.d("records-merges.json"))
        state["jobs"]["J0002"]["tries"] = 3
        cr.write_json(cr.d("records-merges.json"), state)
        self.assertFalse(cr.records_dispatch(AT, self.job))
        self.refresh(at=AT + dt.timedelta(minutes=30))
        self.assertFalse(cr.records_dispatch(AT, self.job))  # tries survive a recheck
        self.job["result"] += " edited"
        self.assertFalse(cr.records_dispatch(AT, self.job))

    def test_gate_is_read_at_most_every_ten_minutes(self):
        self.assertEqual(self.refresh().call_count, 1)
        self.assertEqual(self.refresh(at=AT + dt.timedelta(minutes=5)).call_count, 0)

    def merge(self, first, agent="claudecode", after=None, close=0):
        after = after or pr(state="MERGED", mergeCommit={"oid": "d" * 40})
        with mock.patch.object(cr, "read_pr", return_value=(first, FILES, DIFF, LANDED if first["state"] == "MERGED" else BLOBS)), \
                mock.patch.object(cr, "_pr_meta", return_value=after), \
                mock.patch.object(cr, "local_merge", return_value=("d" * 40, "")) as out, \
                mock.patch.object(cr.time, "sleep"), mock.patch.object(cr, "jobs_py") as run:
            run.return_value.returncode = close
            return cr.records_merge(agent, "J0002", AT), out, run

    def test_merge_pins_the_checked_head_and_closes_with_the_sha(self):
        code, out, run = self.merge(pr())
        self.assertEqual(code, 0)
        # J5567/J5569: a local role-identity merge pinned to the checked head, then GitHub's readback, then close
        self.assertEqual(out.call_args.args[1:3], (12, SHA))
        self.assertIn("d" * 40, run.call_args.args[-1])

    def test_merge_refuses_without_touching_anything(self):
        for p, agent in ((pr(isDraft=True), "claudecode"), (pr(), "gemini"), (pr(), "codex")):
            code, out, run = self.merge(p, agent)
            self.assertEqual(code, 1)
            out.assert_not_called()
            run.assert_not_called()
        self.leader = "claude"
        code, out, _ = self.merge(pr())
        self.assertEqual((code, out.called), (1, False))

    def test_unconfirmed_merge_leaves_the_job_parked(self):
        merged = {"state": "MERGED", "mergeCommit": {"oid": "d" * 40}}
        for after in (pr(), pr(**{**merged, "headRefOid": "c" * 40}), pr(**{**merged, "baseRefName": "dev"}),
                      pr(**{**merged, "mergeCommit": {"oid": "d" * 7}})):
            code, _, run = self.merge(pr(), after=after)
            self.assertEqual((code, run.called), (1, False))

    def test_already_merged_pr_only_closes(self):
        code, out, _ = self.merge(pr(state="MERGED", mergeCommit={"oid": "d" * 40}))
        self.assertEqual((code, out.called), (0, False))

    # J5569 Chief FIX (152b73f28d): the pushed merge survives a restart; a later run closes only on that same merge.
    def _run(self, first, after, merge=None, close_job=None):
        """One records-merge run against the real records gate. jobs.py records-merged runs the real records_proof."""
        calls = []

        def close(*a, **k):
            calls.append(a)
            res = mock.Mock(returncode=0, stdout="", stderr="")
            try:
                jobs.do_records_merged(close_job, a[3], a[-1], AT)
            except ValueError as e:
                res.returncode, res.stderr = 1, str(e)
            return res
        blobs = LANDED if first["state"] == "MERGED" else BLOBS
        with mock.patch.object(cr, "read_pr", return_value=(first, FILES, DIFF, blobs)), \
                mock.patch.object(cr, "_pr_meta", return_value=after), \
                mock.patch.object(cr, "local_merge", side_effect=merge or AssertionError("no second merge")) as lm, \
                mock.patch.object(cr, "merged_on_main", return_value=True), \
                mock.patch.object(cr.time, "sleep"), mock.patch.object(cr, "jobs_py", side_effect=close):
            return cr.records_merge("claudecode", "J0002", AT), lm, calls

    def _push(self, sha):
        def merge(slug, n, head, branch="", before_push=None, not_pushed=None, **_):
            self.assertEqual(before_push("e" * 40, sha), "")              # saved before the push
            self.assertEqual(cr.merge_attempts()[cr.attempt_key("J0002", slug, n)]["sha"], sha)
            return sha, ""
        return merge

    def test_pending_merge_survives_restart_and_mismatch_never_closes(self):
        B, C = "b" * 40, "c" * 40
        job = parked()
        # run 1: pushes B, GitHub cannot confirm it yet -> held with a dated retry, nothing closed
        code, lm, calls = self._run(pr(), pr(), merge=self._push(B), close_job=job)
        self.assertEqual((code, calls, lm.call_count), (1, [], 1))
        row = cr.merge_attempts()[cr.attempt_key("J0002", SLUG, 12)]
        self.assertEqual((row["head"], row["base"], row["sha"]), (SHA, "e" * 40, B))
        self.assertIn("not yet report", row["condition"])
        self.assertEqual(row["retry_at"], cr.iso(AT + dt.timedelta(minutes=cr.RECORDS_RETRY_MIN)))
        self.refresh(pr(state="MERGED", mergeCommit={"oid": B}))
        self.assertFalse(cr.records_dispatch(AT, self.job))                 # not woken before the retry time
        # run 2 (restart): GitHub now says MERGED at a different SHA C -> no closure, no second merge
        merged_c = pr(state="MERGED", mergeCommit={"oid": C})
        code, lm, calls = self._run(merged_c, merged_c, close_job=job)
        self.assertEqual((code, calls, lm.called, job["status"]), (1, [], False, "blocked"))
        self.assertIn("does not match", cr.merge_attempts()[cr.attempt_key("J0002", SLUG, 12)]["condition"])
        # a direct records-merged naming C is refused by the real proof too
        with mock.patch.object(cr, "read_pr", return_value=(merged_c, FILES, DIFF, LANDED)), \
                mock.patch.object(cr, "merged_on_main", return_value=True), self.assertRaises(ValueError):
            jobs.do_records_merged(job, "claudecode", "records-only merge: " + SLUG + "#12 " + C, AT)
        # moved head or base: still held
        for bad in (pr(state="MERGED", mergeCommit={"oid": B}, headRefOid="f" * 40),
                    pr(state="MERGED", mergeCommit={"oid": B}, baseRefName="dev")):
            code, _, calls = self._run(pr(state="MERGED", mergeCommit={"oid": B}), bad, close_job=job)
            self.assertEqual((code, calls), (1, []))
        # API unavailable: held
        code, _, calls = self._run(pr(state="MERGED", mergeCommit={"oid": B}), None, close_job=job)
        self.assertEqual((code, calls), (1, []))
        self.assertIn("could not be read", cr.merge_attempts()[cr.attempt_key("J0002", SLUG, 12)]["condition"])
        # run 3: GitHub confirms exactly B -> closes through the real proof, attempt cleared
        merged_b = pr(state="MERGED", mergeCommit={"oid": B})
        code, lm, calls = self._run(merged_b, merged_b, close_job=job)
        self.assertEqual((code, len(calls), lm.called), (0, 1, False))
        self.assertIn(B, calls[0][-1])
        self.assertEqual(job["status"], "done")
        self.assertEqual(cr.merge_attempts(), {})

    def test_independent_merge_without_attempt_still_closes(self):
        job = parked()
        merged = pr(state="MERGED", mergeCommit={"oid": "d" * 40})
        code, lm, calls = self._run(merged, merged, close_job=job)
        self.assertEqual((code, lm.called, job["status"]), (0, False, "done"))

    def test_lost_ack_and_concurrent_main_advance_retains_attempt_through_real_proof(self):
        from test_git_identity import Fixture, git, commit_as
        fx = Fixture()
        fx.setUp()
        self.addCleanup(fx.doCleanups)
        git(fx.work, "checkout", "-qb", "feat")
        head = commit_as(fx.work, "feature")
        git(fx.work, "push", "-q", "origin", f"{head}:refs/pull/12/head")
        git(fx.work, "checkout", "-q", "main")
        real_merge = cr.local_merge
        real_run = subprocess.run
        observed = {}

        def runner(args, **kwargs):
            result = real_run(args, **kwargs)
            if args[3:6] == ["push", "-q", "origin"] and result.returncode == 0:
                sha = args[6].split(":")[0]
                observed["sha"] = sha
                tree = git(fx.remote, "rev-parse", sha + "^{tree}")
                nxt = git(fx.work, "commit-tree", tree, "-p", sha, "-m", "concurrent advance")
                git(fx.work, "push", "-q", "origin", f"{nxt}:refs/heads/main")
                return subprocess.CompletedProcess(args, 1, "", "lost acknowledgement")
            return result

        def merge(slug, n, reviewed_head, branch="", **kwargs):
            return real_merge(slug, n, head, checkout=fx.work, run=runner, **kwargs)

        job = parked()
        code, _, calls = self._run(pr(), pr(), merge=merge, close_job=job)
        self.assertEqual((code, calls), (1, []))
        B = observed["sha"]
        row = cr.merge_attempts()[cr.attempt_key("J0002", SLUG, 12)]
        self.assertEqual(row["sha"], B)
        self.assertIn("retry_at", row)
        self.assertEqual(real_run(["git", "-C", str(fx.remote), "merge-base", "--is-ancestor", B, "main"]).returncode, 0)
        C = git(fx.remote, "rev-parse", "main")
        self.assertNotEqual(B, C)
        merged_c = pr(state="MERGED", mergeCommit={"oid": C})
        code, _, calls = self._run(merged_c, merged_c, close_job=job)
        self.assertEqual((code, calls, job["status"]), (1, [], "blocked"))
        with mock.patch.object(cr, "read_pr", return_value=(merged_c, FILES, DIFF, LANDED)), \
                mock.patch.object(cr, "merged_on_main", return_value=True), self.assertRaises(ValueError):
            jobs.do_records_merged(job, "claudecode", "records-only merge: " + SLUG + "#12 " + C, AT)
        merged_b = pr(state="MERGED", mergeCommit={"oid": B})
        code, _, calls = self._run(merged_b, merged_b, close_job=job)
        self.assertEqual((code, len(calls), job["status"]), (0, 1, "done"))
        self.assertEqual(cr.merge_attempts(), {})

    OK = "records-only merge: " + SLUG + "#12 " + "d" * 40

    def close(self, result=OK, agent="claudecode", job=None, seen=None, files=FILES, diff=DIFF, on_main=True, blobs=None):
        job = job or parked()
        seen = seen or pr(state="MERGED", mergeCommit={"oid": "d" * 40})
        with mock.patch.object(cr, "read_pr", return_value=(seen, files, diff, blobs or (LANDED if seen["state"] == "MERGED" else BLOBS))), \
                mock.patch.object(cr, "merged_on_main", return_value=on_main):
            jobs.do_records_merged(job, agent, result, AT)
        return job

    def test_close_reads_github_inside_the_queue(self):
        j = self.close()
        self.assertEqual((j["status"], j["result"]), ("done", self.OK))

    def test_a_direct_close_without_a_real_merge_fails(self):
        merged = {"state": "MERGED", "mergeCommit": {"oid": "d" * 40}}
        for kw in ({"seen": pr()}, {"seen": pr(state="CLOSED")}, {"on_main": False}, {"result": "merged"},
                   {"result": SLUG + "#12 " + "e" * 40}, {"result": SLUG + "#13 " + "d" * 40},
                   {"result": self.OK + ", " + SLUG + "#13 " + "e" * 40}, {"seen": pr(**{**merged, "mergeCommit": None})},
                   {"seen": pr(**merged, isCrossRepository=True)}, {"seen": pr(**{**merged, "headRefOid": "c" * 40})},
                   {"blobs": {DATA: (BEFORE, AFTER, daily(ROWS, approvals=[1]))}}, {"blobs": {DATA: (BEFORE, AFTER, BEFORE)}},
                   {"files": one(REVIEW), "diff": patch(REVIEW, "Verdict: PASS")},
                   {"files": one("AGENTS.md"), "diff": patch("AGENTS.md", "x")},
                   {"agent": "gemini"}, {"job": parked(kind="chief")}):
            job = kw.setdefault("job", parked())
            with self.assertRaises(ValueError, msg=str(kw)):
                self.close(**kw)
            self.assertEqual(job["status"], "blocked")

    def test_every_named_pr_must_be_merged(self):
        job = parked("parked for Chief: merge PR #12 and PR #13")
        with self.assertRaises(ValueError):
            self.close(job=job)  # result names only one of the two
        self.close(result=self.OK + ", " + SLUG + "#13 " + "d" * 40, job=job)
        self.assertEqual(job["status"], "done")

    def test_unreadable_github_keeps_the_job_parked(self):
        job = parked()
        with mock.patch.object(cr, "_out", return_value=None), self.assertRaises(ValueError):
            jobs.do_records_merged(job, "claudecode", self.OK, AT)
        with mock.patch.object(cr, "_out", return_value="diverged\n"):
            self.assertFalse(cr.merged_on_main(SLUG, "d" * 40))
        self.assertEqual(job["status"], "blocked")

    def test_idle_note_counts_only_the_elected_chiefs_work(self):
        self.refresh()
        held = parked(id="J0003", hold={"type": "input", "condition": "x"})
        behind = {"id": "J0004", "status": "open", "kind": "chief", "after": "J0003", "history": []}
        real = parked("parked for Chief: rule on v02", id="J0005")
        self.assertIn("1 waiting on a Chief review", cr.idle_reason([self.job, held, behind, real], AT, air_gaps=[]))
        self.refresh(pr(isDraft=True), AT + dt.timedelta(minutes=11))
        self.assertIn("2 waiting on a Chief review", cr.idle_reason([self.job, held, behind, real], AT, air_gaps=[]))


if __name__ == "__main__":
    unittest.main()
