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
    return {"state": "OPEN", "isDraft": False, "baseRefName": "main", "headRefOid": SHA, "changedFiles": 1,
            "statusCheckRollup": [{"status": "COMPLETED", "conclusion": "SUCCESS"}], "createdAt": cr.iso(AT - dt.timedelta(hours=1)),
            "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN", **kw}


FILES = [{"filename": "jobs/reviews/J1/REVIEW.md", "status": "added"}]
DIFF = "diff --git a/x b/x\nnew file mode 100644\n+A clean line\n"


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
    def problem(self, p=None, files=FILES, diff=DIFF, head=""):
        return rh.pr_problem(p or pr(), files, diff, AT, head)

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
            self.assertTrue(self.problem(diff=DIFF + "+" + line + "\n"), line)
        for bad in ("", "diff --git a/x b/x\nnew file mode 120000\n+x\n", DIFF + "Binary files a and b differ\n"):
            self.assertTrue(self.problem(diff=bad))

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
        reads = [(first, FILES, DIFF), (after or pr(state="MERGED", mergeCommit={"oid": "d" * 40}), FILES, DIFF)]
        with mock.patch.object(cr, "read_pr", side_effect=reads), mock.patch.object(cr, "_out", return_value="") as out, \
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
        code, _, run = self.merge(pr(), after=pr())
        self.assertEqual((code, run.called), (1, False))

    def test_already_merged_pr_only_closes(self):
        code, out, _ = self.merge(pr(state="MERGED", mergeCommit={"oid": "d" * 40}))
        self.assertEqual((code, out.called), (0, False))

    def test_close_rechecks_in_the_queue(self):
        ok = "records-only merge: me/orbit-with-ben#12 " + "d" * 40
        for agent, job, result in (("gemini", parked(), ok), ("claudecode", parked(kind="chief"), ok), ("claudecode", parked(), "merged")):
            with self.assertRaises(ValueError):
                jobs.do_records_merged(job, agent, result, AT)
        j = parked()
        jobs.do_records_merged(j, "claudecode", ok, AT)
        self.assertEqual((j["status"], j["result"]), ("done", ok))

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
