"""J4509: Codex publish hand-offs and the narrow records-only merge."""
import datetime as dt
import json
import pathlib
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


DATA = "jobs/readbacks/J1.json"
REVIEW = "jobs/reviews/J0100/REVIEW.md"
FILES = one(DATA)
DIFF = patch(DATA, '{"views": 12}')
SLUG = "me/orbit-with-ben"


def ruling(result="PASS on v03; picture and sound verified.", **kw):
    return {"id": "J0100", "kind": "chief", "status": "done", "result": result,
            "history": [{"at": cr.iso(AT - dt.timedelta(hours=1)), "by": "codex", "what": "done: x"}], **kw}


QUOTE = ("Records decision: J0100", "PASS on v03; picture and sound verified.", "sha256: " + "a" * 64)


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
        body = argv[argv.index("--body") + 1]
        for part in ("/scratch/J1", "codex/J1-x", "a5f0ee514b", "PUBLIC", "without force", "parked for Chief: merge PR"):
            self.assertIn(part, body)

    def test_skips_published_unreadable_and_already_queued(self):
        for there, rows in ((True, None), (None, None), (False, [codex(), {"id": "J9", "publish_key": "owb@a5f0ee514b"}])):
            added, run = self.queue(there, rows)
            self.assertEqual(added, [])
            run.assert_not_called()


class Gate(unittest.TestCase):
    def problem(self, p=None, files=FILES, diff=DIFF, head="", rows=()):
        return rh.pr_problem(p or pr(), files, diff, AT, head, SLUG, rows, "J0002")

    def record(self, path, *added, rows=(), **kw):
        return self.problem(files=one(path, "modified"), diff=patch(path, *added, **kw), rows=rows)

    def test_clean_records_pr_passes(self):
        self.assertEqual(self.problem(head=SHA), "")
        self.assertEqual(self.problem(pr(statusCheckRollup=[])), "")

    def test_paths(self):
        for p in ("jobs/readbacks/J1.json", "05_Analytics/owb/REPORT.md", "00_Brand/Channel-Setup/audits/x/AUDIT.md",
                  "04_Audio/vo_ledger.json", "02_Video-Projects/064_X/qa/pass.json", "02_Video-Projects/064_X/listening/v1.md",
                  "02_Video-Projects/064_X/UPLOAD_RECEIPT.json", "00_Brand/Channel-Setup/social/BUFFER_POSTS.json"):
            self.assertTrue(rh.record_path(p), p)
        for p in ("studio/RULES.md", "AGENTS.md", "x/CLAUDE.md", ".github/workflows/ci.yml", "scripts/a_ledger.json",
                  "05_Analytics/kanban/site.json", "05_Analytics/x.py", "05_Analytics/../scripts/a.md", "audits/RULES.md",
                  "jobs/queue.json", "00_Brand/Channel-Setup/social/UPLOADS.json", "02_Video-Projects/064_X/SCRIPT.md",
                  "04_Audio/tools/ledger.py", "02_Video-Projects/064_X/qa/run.sh", ""):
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
        for status in ("removed", "renamed"):
            self.assertTrue(self.problem(files=[{"filename": FILES[0]["filename"], "status": status}]))
        self.assertTrue(rh.pr_problem(None, None, None, AT))

    def test_privacy(self):
        for line in ("write to " + "some.one" + "@" + "example.com", "host " + ".".join(("192", "168", "1", "9")), "key AIza" + "x" * 35,
                     "ghp_" + "a" * 36, "api_key: abcdef123", "revenue was £120", "nas.local"):
            self.assertIn("privacy", self.problem(diff=patch(DATA, line)), line)
        for bad in ("", DIFF.replace("index aaa1..bbb2 100644", "new file mode 120000"), DIFF + "Binary files a and b differ\n"):
            self.assertTrue(self.problem(diff=bad))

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

    # ---- finding 2: rulings and rules are not records
    def test_a_new_chief_pass_is_refused(self):
        for added in (("# J1", "Verdict: PASS"), ("Looks good to me",), ("Records decision: J0100", "PASS on v04"),
                      ("Records decision: J9999", "PASS on v03; picture and sound verified."),
                      ("Records decision: J0100", "Records decision: J0101", "PASS on v03; picture and sound verified."),
                      (*QUOTE, "Spend 400 credits"), (*QUOTE, "PASS: 1"), (*QUOTE, "P\u0410SS"), (*QUOTE, "P\u200bASS")):
            self.assertTrue(self.record(REVIEW, *added, rows=[ruling()]), added)
        self.assertTrue(self.record("jobs/reviews/J1/REVIEW.md", *QUOTE, rows=[ruling()]))  # another job's ruling
        self.assertTrue(self.record("02_Video-Projects/064_X/qa/pass.json", '{"verdict": "PASS"}'))
        self.assertTrue(self.record("02_Video-Projects/064_X/UPLOAD_RECEIPT.json", '{"privacy": "public"}'))

    def test_a_record_of_an_existing_ruling_passes(self):
        self.assertEqual(self.record(REVIEW, *QUOTE, rows=[ruling()]), "")
        path = "02_Video-Projects/064_X/qa/pass.json"
        self.assertEqual(self.record(path, '"records_decision": "J0100",', '"sha256": "' + "a" * 64 + '"',
                                     rows=[ruling("PASS recorded in " + path)]), "")

    def test_the_ruling_must_be_a_closed_chief_decision(self):
        for kw in ({"kind": "review"}, {"status": "open"}, {"status": "blocked"}, {"id": "J0002"}, {"history": []},
                   {"history": [{"at": cr.iso(AT), "by": "claudecode", "what": "done: x"}]},
                   {"history": [{"at": cr.iso(AT + dt.timedelta(hours=1)), "by": "codex", "what": "done: x"}]},
                   {"result": "Do not PASS on v03; picture and sound verified."}):
            self.assertTrue(self.record(REVIEW, *QUOTE, rows=[ruling(**kw)]), kw)

    def test_an_existing_record_is_never_rewritten(self):
        self.assertTrue(self.record(REVIEW, *QUOTE, rows=[ruling()], removed=("FIX: audio",)))
        self.assertTrue(self.record(DATA, '{"views": 13}', removed=('{"views": 12}',)))
        self.assertEqual(self.record(DATA, '"a": 1,', '"b": 2', removed=('"a": 1',)), "")
        self.assertTrue(self.record(DATA, removed=('"a": 1',)))

    def test_rulebooks_are_never_records(self):
        for p in ("05_Analytics/LEARNINGS.md", "05_Analytics/owb/LEARNINGS.json", "05_Analytics/THUMBNAIL_AND_TITLE_RULES.md",
                  "05_Analytics/tests/panels/x/DECISION.md", "05_Analytics/PLAYBOOK.md", "05_Analytics/hos/standards.csv",
                  "jobs/reviews/J1/GUIDELINES.md", "audits/x/README.md", "05_Analytics/UPLOADS.json", "05_Analytics/SHORTS_OPEN.json",
                  "audits/x/status.json", "05_Analytics/L\u0415ARNINGS.json"):
            self.assertFalse(rh.record_path(p), p)
            self.assertTrue(self.record(p, "A standing line", rows=[ruling()]), p)
        self.assertTrue(self.record("05_Analytics/owb/NOTES.md", "From now on use this"))  # prose needs evidence too

    def test_a_decision_hidden_in_data_is_refused(self):
        for line in ('"approved": true', '"finalOk": true', '"spend_usd": 4', '"default_maker": "codex"', '"publish_at": 1',
                     '"note": "\\u0050ASS"', '"note": "we will use this one for the next film now"'):
            self.assertTrue(self.record(DATA, line), line)
        self.assertTrue(self.record(DATA, "true", context=('"approved":',)))

    # ---- finding 3: the diff belongs to the checked head
    def test_the_diff_must_match_the_file_list(self):
        self.assertTrue(self.problem(diff=patch("jobs/readbacks/J2.json", "1")))
        self.assertTrue(self.problem(diff=DIFF + patch("scripts/x.py", "1")))
        for bad in (DIFF + "+stray\n", DIFF.replace("+1,1 @@", "+1,2 @@"), DIFF.replace("+++ b/" + DATA, "+++ b/x"),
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
    def read(self, first, again, files=None, diff=DIFF):
        files = json.dumps(FILES[0]) + "\n" if files is None else files
        metas = [json.dumps(first) if first else None, json.dumps(again) if again else None]
        self.calls = []

        def out(argv, *a, **k):
            self.calls.append(argv)
            if argv[:3] == ["gh", "pr", "view"]:
                return metas.pop(0)
            return (diff if "-H" in argv else files) or None
        with mock.patch.object(cr, "_out", side_effect=out):
            return cr.read_pr(SLUG, 12)

    def test_content_is_read_by_commit(self):
        got = self.read(pr(), pr())
        self.assertEqual(got[1:], (FILES, DIFF))
        for argv in self.calls[1:3]:
            self.assertIn(f"repos/{SLUG}/compare/{'b' * 40}...{SHA}", argv)
        self.assertFalse([a for a in self.calls if "diff" in a])
        for field in ("author", "isCrossRepository", "headRepositoryOwner", "headRepository", "baseRefOid"):
            self.assertIn(field, self.calls[0][-1].split(","))

    def test_a_pr_that_moves_between_reads_is_refused(self):
        for kw in ({"headRefOid": "c" * 40}, {"baseRefOid": "c" * 40}, {"baseRefName": "dev"}, {"isDraft": True}, {"changedFiles": 2},
                   {"state": "MERGED"}, {"author": {"login": "other"}}, {"isCrossRepository": True}):
            self.assertEqual(self.read(pr(), pr(**kw)), (None, None, None), kw)

    def test_anything_unread_is_refused(self):
        for first, again, kw in ((None, pr(), {}), (pr(), None, {}), (pr(headRefOid=""), pr(), {}), (pr(), pr(), {"diff": ""}),
                                 (pr(), pr(), {"files": "not json"})):
            self.assertEqual(self.read(first, again, **kw), (None, None, None))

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
        with mock.patch.object(cr, "read_pr", return_value=(p or pr(), FILES, DIFF)) as read:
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
        with mock.patch.object(cr, "read_pr", return_value=(first, FILES, DIFF)), \
                mock.patch.object(cr, "_pr_meta", return_value=after), mock.patch.object(cr, "_out", return_value="") as out, \
                mock.patch.object(cr, "jobs_py") as run:
            run.return_value.returncode = close
            return cr.records_merge(agent, "J0002", AT), out, run

    def test_merge_pins_the_checked_head_and_closes_with_the_sha(self):
        code, out, run = self.merge(pr())
        self.assertEqual(code, 0)
        self.assertIn(SHA, out.call_args.args[0])
        self.assertIn("--match-head-commit", out.call_args.args[0])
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

    OK = "records-only merge: " + SLUG + "#12 " + "d" * 40

    def close(self, result=OK, agent="claudecode", job=None, seen=None, files=FILES, diff=DIFF, on_main=True):
        job = job or parked()
        seen = seen or pr(state="MERGED", mergeCommit={"oid": "d" * 40})
        with mock.patch.object(cr, "read_pr", return_value=(seen, files, diff)), \
                mock.patch.object(cr, "merged_on_main", return_value=on_main):
            jobs.do_records_merged(job, agent, result, AT, [job])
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
            jobs.do_records_merged(job, "claudecode", self.OK, AT, [job])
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
