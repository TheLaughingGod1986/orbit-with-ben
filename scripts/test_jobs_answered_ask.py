#!/usr/bin/env python3
"""J4109: a job that asked Ben closes when the delivery of what he OK'd finishes.

29 Nov 2026: J3853 (OWB next Short cut) sat blocked on its `ben` hold for two days after Ben OK'd the cut. The
`approved` handover moved its awaits_ben to awaits_was, J3889 uploaded the Short and finished, and J3853 stayed
blocked, so the backlog never refilled the next Short cut and the Mini went idle."""
from __future__ import annotations

import datetime as dt
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import chief_relay  # noqa: E402
import jobs  # noqa: E402
import workflow_state  # noqa: E402

NOW = dt.datetime(2026, 11, 27, 11, 29, tzinfo=dt.timezone.utc)
LATER = NOW + dt.timedelta(hours=3)


def job(jid, status="open", **kw):
    return {"id": jid, "status": status, "title": "x", "body": "", "repo": "owb", "needs": "mini", "history": [], **kw}


def asking(jid="J3853", cuts=1):
    """A blocked job that asked Ben to watch `cuts` cuts."""
    src = job(jid, status="claimed", by="claudecode")
    for n in range(1, cuts + 1):
        jobs.do_awaits(src, "chief", NOW, what=f"watch the next OWB Short {n}", file=f"OWB UAT/short{n}_v02.mp4",
                       version="v02", add=n > 1)
    jobs.do_block(src, "claudecode", "Waiting for Ben's watch of the cut", NOW)
    assert src["hold"]["type"] == "ben", src["hold"]
    return src


def delivery(src, jid="J3889", entry=0):
    new = job(jid, status="claimed", by="claudecode")
    jobs.do_approved(new, src, "chief", NOW, entry=entry)
    return new


def run_cli(data, argv):
    saved = []
    with tempfile.TemporaryDirectory() as tmp:
        with mock.patch.object(jobs, "load", lambda *a: data), \
             mock.patch.object(jobs, "save", lambda d, *a: saved.append(d)), \
             mock.patch.object(jobs, "QUEUE", pathlib.Path(tmp) / "queue.json"), \
             mock.patch.object(jobs, "JOBS_MD", pathlib.Path(tmp) / "JOBS.md"), \
             mock.patch.object(jobs, "publish_board", lambda: None), \
             mock.patch.object(jobs, "heartbeat", lambda a: None), \
             mock.patch.object(jobs, "require_chief", lambda *a: None), \
             mock.patch.object(jobs.handoffs, "records", lambda *a: []):
            rc = jobs.main(argv)
    return rc, saved


class DeliveryDone(unittest.TestCase):
    def test_single_cut_ask_closes_when_its_delivery_is_done(self):
        src = asking()
        new = delivery(src)
        self.assertNotIn("awaits_ben", src)
        rc, saved = run_cli({"next_id": 4000, "jobs": [src, new]}, ["done", "J3889", "--agent", "claudecode", "--result", "uploaded"])
        self.assertEqual(rc, 0)
        self.assertEqual(saved[0]["jobs"][1]["status"], "done")
        self.assertEqual(src["status"], "done")
        self.assertNotIn("hold", src)
        self.assertEqual(src["result"], "Delivered: Ben OK'd watch the next OWB Short 1 v02; J3889 finished")
        self.assertTrue(src["history"][-1]["what"].startswith("done: Delivered"))

    def test_multi_cut_ask_with_a_cut_left_stays_blocked(self):
        src = asking(cuts=2)
        new = delivery(src, entry=1)
        self.assertIsInstance(src["awaits_ben"], dict)  # cut 2 still waits on Ben
        jobs.close_answered_ask({"jobs": [src, new]}, new, "claudecode", LATER)
        self.assertEqual(src["status"], "blocked")
        self.assertEqual(src["hold"]["type"], "ben")
        self.assertFalse(workflow_state.answered_ben_hold(src))

    def test_job_blocked_on_a_non_ben_hold_is_untouched(self):
        src = asking()
        new = delivery(src)
        src["hold"] = {"type": "input", "condition": "music licence reply", "check_at": LATER.isoformat()}
        before = dict(src)
        self.assertIsNone(jobs.close_answered_ask({"jobs": [src, new]}, new, "claudecode", LATER))
        self.assertIsNone(jobs.reopen_answered_ask({"jobs": [src, new]}, new, "claudecode", LATER))
        self.assertEqual(src, before)

    def test_a_job_that_delivers_its_own_ask_is_not_closed_twice(self):
        src = asking()
        jobs.do_approved(src, src, "chief", NOW)  # the held job reopens itself (J0940)
        self.assertIsNone(jobs.asking_job({"jobs": [src]}, src))


class DeliveryCancelled(unittest.TestCase):
    def test_cancelled_delivery_does_not_close_the_ask_and_puts_it_back_to_the_chief(self):
        src = asking()
        new = delivery(src)
        rc, _ = run_cli({"next_id": 4000, "jobs": [src, new]}, ["cancel", "J3889", "--agent", "codex", "--note", "wrong file"])
        self.assertEqual(rc, 0)
        self.assertEqual(new["status"], "cancelled")
        self.assertEqual(src["status"], "blocked")
        hold = src["hold"]
        self.assertEqual((hold["type"], hold["delivery_cancelled"]), ("input", "J3889"))
        self.assertIn("its delivery J3889 was cancelled", hold["condition"])
        self.assertTrue(workflow_state.timestamp(hold["check_at"]) <= jobs.now())
        # A ben hold is never re-checked; the reopened one is, so the Chief sees it.
        self.assertTrue(workflow_state.hold_due(src, {}, jobs.now()))


class Flagged(unittest.TestCase):
    def test_answered_ben_hold_flags_only_a_ben_hold_with_nothing_left_to_answer(self):
        src = asking()
        self.assertFalse(workflow_state.answered_ben_hold(src))  # still waiting on Ben's watch
        delivery(src)
        self.assertTrue(workflow_state.answered_ben_hold(src))   # J3853's state for two days
        own = job("J9", status="blocked", hold={"type": "ben", "condition": "Ben signs in to YouTube Studio"})
        self.assertFalse(workflow_state.answered_ben_hold(own))  # his own sign-in: nothing to watch, not stuck
        other = job("J8", status="blocked", hold={"type": "input", "condition": "x"})
        self.assertFalse(workflow_state.answered_ben_hold(other))

    def test_watch_lists_answered_ben_holds(self):
        src = asking()
        delivery(src)
        out = jobs.do_watch({"jobs": [src]}, LATER)
        self.assertEqual(out["answered_ben_holds"], ["J3853"])

    def test_relay_flags_and_posts_once_per_job(self):
        src = asking()
        delivery(src)
        posts = []
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.object(chief_relay, "STATE", pathlib.Path(tmp)), \
             mock.patch.object(chief_relay, "notify", lambda text: posts.append(text) or True):
            self.assertEqual(chief_relay.flag_answered_ben_holds([src]), ["J3853"])
            self.assertEqual(chief_relay.flag_answered_ben_holds([src]), ["J3853"])
        self.assertEqual(len(posts), 1)
        self.assertIn("J3853 is blocked on Ben, but Ben has nothing left to answer", posts[0])

    def test_relay_flags_nothing_when_no_ben_hold_is_answered(self):
        with mock.patch.object(chief_relay, "notify", side_effect=AssertionError("no post")):
            self.assertEqual(chief_relay.flag_answered_ben_holds([asking()]), [])


if __name__ == "__main__":
    unittest.main()
