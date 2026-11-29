"""J4146 (Ben, 29 Nov 2026: "whenever the job's free, it doesn't pick it up"): a Chief sign-off waiting over 60 min
goes to a free, capable agent that didn't produce it, with the Chief's authority for that one job."""
import json
import os
from unittest import mock
import unittest

import test_chief_succession as base
import chief_relay as cr
import jobs
import refill
import studio

T0, MIN = base.T0, base.MIN
setUpModule, tearDownModule = base.setUpModule, base.tearDownModule
ALL_UP = lambda a: True  # noqa: E731


def at(minutes_ago):
    return studio.iso(T0 - minutes_ago * MIN)


class ChiefHandoff(base.ChiefTestCase):
    def setUp(self):
        super().setUp()
        self.beat(T0 - 200 * MIN)   # Claude out: Codex is the elected Chief on the Mini
        os.environ.pop("CHIEF_HANDOFF_MIN", None)

    def review(self, waited=90, producer="cursor", **extra):
        return dict({"id": "J1", "title": "OWB 040 cut review", "kind": "review", "needs": "mini", "status": "blocked",
                     "result": "parked for Chief: review the v02 cut", "by": "",
                     "history": [{"at": at(waited + 30), "by": producer, "what": "claimed"},
                                 {"at": at(waited), "by": producer, "what": "blocked: parked for Chief: review"}]},
                    **extra)

    def hand(self, rows, up=ALL_UP, caps=None):
        return refill.do_handoff({"jobs": rows}, T0, caps, up)

    def test_stale_review_goes_to_claudecode_and_it_may_claim_and_close_it(self):
        j = self.review()
        data = {"jobs": [j]}
        self.assertEqual(self.hand(data["jobs"]), [j])
        self.assertEqual((j["status"], j["for"], j["chief_handoff"]["to"]), ("open", "chief", "claudecode"))
        self.assertIn("handed to claudecode", j["history"][-1]["what"])
        self.assertEqual(cr.delegated_from("claudecode", T0, j), j["chief_handoff"]["elected"])
        self.assertTrue(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, "claudecode"))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, "gemini"))
        jobs.do_next(data, "claudecode", jobs.MINI_NEEDS, T0, job_id="J1")
        self.assertEqual((j["status"], j["by"]), ("claimed", "claudecode"))
        self.assertIn("delegated_from:", j["history"][-1]["what"])
        jobs.require_chief(j, "claudecode", T0)
        self.assertFalse(cr.is_elected_chief("claudecode", T0))   # that job only, never the role

    def test_producer_is_never_chosen(self):
        j = self.review(producer="claudecode")
        self.hand([j])
        self.assertEqual(j["chief_handoff"]["to"], "gemini")
        parent = {"id": "J0", "status": "done", "history": [{"at": at(300), "by": "gemini", "what": "done"}]}
        k = self.review(producer="claudecode", id="J2", after="J0")
        self.assertEqual(self.hand([parent, k]), [])   # predecessor's producer excluded too; Codex is the elected Chief

    def test_elected_chief_is_not_its_own_handoff(self):
        j = self.review(producer="claudecode")
        self.hand([j], up=lambda a: a != "gemini")
        self.assertEqual(j["status"], "blocked")   # only Codex left, and it is the Chief it waited on

    def test_capability_respected_watch_review_goes_to_gemini(self):
        j = self.review(required_capabilities=["moving_video_input"])
        with mock.patch.object(cr.workflow, "capability_problem",
                               side_effect=lambda job, a, t, c=None: a != "gemini"):
            self.hand([j])
        self.assertEqual(j["chief_handoff"]["to"], "gemini")

    def test_ben_needed_and_live_operations_untouched(self):
        rows = [self.review(id="J1", needs="ben"), self.review(id="J2", awaits_ben={"version": "v1"}),
                self.review(id="J3962"), self.review(id="J4", body="Engine move. Elected Chief only.")]
        self.assertEqual(self.hand(rows), [])
        self.assertTrue(all(r["status"] == "blocked" and "chief_handoff" not in r for r in rows))

    def test_nothing_handed_before_60_min(self):
        j = self.review(waited=59)
        self.assertEqual(self.hand([j]), [])
        os.environ["CHIEF_HANDOFF_MIN"] = "30"
        self.addCleanup(os.environ.pop, "CHIEF_HANDOFF_MIN", None)
        self.assertEqual(self.hand([j]), [j])

    def test_open_chief_job_waiting_is_handed_and_not_twice(self):
        j = {"id": "J5", "title": "Merge PR", "kind": "chief", "needs": "cloud", "status": "open",
             "history": [{"at": at(70), "by": "codex", "what": "added"}]}
        self.hand([j])
        self.assertEqual(j["chief_handoff"]["to"], "claudecode")   # codex added it: producer
        self.assertEqual(self.hand([j]), [])

    def test_notice_goes_to_the_current_thread_and_names_the_agent(self):
        posted = []
        out = mock.Mock(stdout="J1 OWB 040 cut review -> handed to claudecode\n", returncode=0)
        with mock.patch.object(cr.subprocess, "run", return_value=out), \
                mock.patch.object(cr, "notify", side_effect=posted.append):
            cr.escalate_stale()
        self.assertIn("handed to claudecode", posted[0])
        self.assertNotIn("#99", posted[0])
        import studio_thread   # notify() posts through studio_thread.py, which reads scripts/thread.json
        with open(studio_thread.THREAD_FILE) as f:
            self.assertGreater(json.load(f)["number"], 99)


if __name__ == "__main__":
    unittest.main()
