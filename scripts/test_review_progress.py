import datetime as dt
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import chief_relay as cr

class ReviewProgress(unittest.TestCase):
    def test_own_review_steps_are_separate_and_only_current_chief_can_report(self):
        at=dt.datetime.now(dt.timezone.utc)
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(cr,'STATE',Path(folder)), mock.patch.object(cr,'is_elected_chief',side_effect=lambda a,t:a=='codex'):
            cr.write_json(cr.d('active.json'),{'job':'J1','agent':'codex','expiresAt':cr.iso(at+dt.timedelta(minutes=10)),'progress':{'step':0,'of':3}})
            cr.review_progress('codex','J1',1,'Inputs checked',at)
            self.assertEqual(cr.read_json(cr.d('active.json'))['progress']['step'],1)
            for agent,job,step in [('gemini','J1',2),('codex','J2',2),('codex','J1',0),('codex','J1',4)]:
                with self.assertRaises(ValueError):cr.review_progress(agent,job,step,'invalid',at)
            with self.assertRaises(ValueError):cr.review_progress('codex','J1',2,'Expired',at+dt.timedelta(minutes=11))
            self.assertEqual(cr.read_json(cr.d('active.json'))['progress']['step'],1)


class SlotReviewProgress(unittest.TestCase):
    """J4673: the review may be in any parallel slot."""

    def setUp(self):
        self.at = dt.datetime(2026, 12, 4, 1, tzinfo=dt.timezone.utc)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.elected = {"codex"}
        for patch in (mock.patch.object(cr, "STATE", Path(folder.name)),
                      mock.patch.object(cr, "STUDIO", Path(folder.name)),
                      mock.patch.object(cr, "is_elected_chief", side_effect=lambda a, t, repo=None: a in self.elected)):
            patch.start()
            self.addCleanup(patch.stop)

    def review(self, slot, agent="codex", job="J1", step=0, minutes=10, lease=True, **extra):
        record = {"job": job, "agent": agent, "startedAt": cr.iso(self.at), "slot": slot, "pid": os.getpid(),
                  "expiresAt": cr.iso(self.at + dt.timedelta(minutes=minutes)), "kind": "chief-review",
                  "progress": {"step": step, "of": 3}, **extra}
        cr.write_slot_json(slot, "active", record)
        if lease:
            self.lease(slot, agent, job, minutes)

    def lease(self, slot, agent="codex", job="J1", minutes=10, **extra):
        cr.write_slot_json(slot, "execution", {"job": job, "worker": agent, "slot": slot, "pid": os.getpid(),
                           "kind": "chief-review", "expiresAt": cr.iso(self.at + dt.timedelta(minutes=minutes)), **extra})

    def files(self):
        return {p.name: p.read_bytes() for p in cr.d().glob("active*.json")}

    def step(self, name):
        return cr.read_json(cr.d(name))["progress"]["step"]

    def report(self, step=1, agent="codex", job="J1", at=None):
        cr.review_progress(agent, job, step, "note", at or self.at)

    def refused(self, *args, text="Only the elected Chief", **kw):
        before = self.files()
        with self.assertRaisesRegex(ValueError, text):
            self.report(*args, **kw)
        self.assertEqual(self.files(), before)

    def test_slot_one_reports_and_unrelated_slot_zero_is_untouched(self):
        self.review(0, "claudecode", "J4648")
        self.review(1)
        before = self.files()
        for step in (1, 2, 2, 3):
            self.report(step)
        after = self.files()
        self.assertEqual(self.step("active-1.json"), 3)
        for name in ("active.json", "active-0.json"):
            self.assertEqual(after[name], before[name])

    def test_slot_two_reports(self):
        self.review(2)
        self.report()
        self.assertEqual(self.step("active-2.json"), 1)
        self.assertFalse(cr.d("active.json").exists())

    def test_slot_zero_updates_its_file_and_alias(self):
        self.review(0)
        self.review(1, "gemini", "J2")
        self.report()
        self.assertEqual((self.step("active.json"), self.step("active-0.json"), self.step("active-1.json")), (1, 1, 0))

    def test_wrong_agent_or_job(self):
        self.elected = {"codex", "claudecode"}
        self.review(0, "claudecode", "J4648")
        self.review(1)
        self.refused(agent="claudecode")
        self.refused(job="J4648")
        self.refused(agent="gemini", job="J1")

    def test_expired_review_or_lease(self):
        self.review(1)
        self.refused(at=self.at + dt.timedelta(minutes=10))
        self.review(1, minutes=30)
        self.lease(1, minutes=-1)
        self.refused()

    def test_lost_chief_authority(self):
        self.review(1)
        self.report()
        self.elected = {"claude"}
        self.refused(2)

    def test_channel_review_asks_that_channels_chief(self):
        self.review(1, chain="ww2")
        with mock.patch.object(cr, "is_elected_chief", side_effect=lambda a, t, repo=None: repo == "ww2") as check:
            self.report()
        check.assert_called_once_with("codex", self.at, "ww2")

    def test_queue_row_decides_authority_and_a_delegate_keeps_its_one_job(self):
        self.review(1)
        cr.write_json(cr.STUDIO / "jobs" / "queue.json", {"jobs": [{"id": "J1"}]})
        with mock.patch.object(cr, "elected_for", return_value=False):
            self.refused()
        self.elected = set()
        with mock.patch.object(cr, "delegated_from", return_value="claude"):
            self.report()
        self.assertEqual(self.step("active-1.json"), 1)

    def test_backwards_and_out_of_range(self):
        self.review(1, step=2)
        self.refused(1, text="backwards")
        self.refused(4, text="0-3")
        self.refused(-1, text="0-3")

    def test_alias_step_from_the_old_relay_is_the_floor(self):
        self.review(0)
        record = cr.read_json(cr.d("active.json"))
        record["progress"]["step"] = 2
        cr.write_json(cr.d("active.json"), record)
        self.refused(1, text="backwards")
        self.report(2)
        self.assertEqual((self.step("active.json"), self.step("active-0.json")), (2, 2))

    def test_two_live_records_are_refused(self):
        self.review(1)
        self.review(2)
        self.refused(text="More than one")

    def test_slot_zero_copies_from_different_dispatches_are_refused(self):
        self.review(0)
        record = cr.read_json(cr.d("active.json"))
        cr.write_json(cr.d("active.json"), {**record, "startedAt": cr.iso(self.at - dt.timedelta(minutes=5))})
        self.refused(text="More than one")

    def test_stale_or_leftover_duplicate_is_never_used(self):
        self.review(0, lease=False)  # lost the selection race: no lease, files left behind
        self.review(2, minutes=-1)
        self.review(1)
        before = self.files()
        self.report()
        after = self.files()
        self.assertEqual(self.step("active-1.json"), 1)
        self.assertEqual([n for n in after if after[n] != before[n]], ["active-1.json"])

    def test_no_lease_dead_process_or_another_run_in_the_slot(self):
        self.review(1, lease=False)
        self.refused()
        self.lease(1, job="J9")
        self.refused()
        self.lease(1, kind="assembly")
        self.refused()
        self.lease(1)
        with mock.patch.object(cr.os, "kill", side_effect=ProcessLookupError):
            self.refused()
        with mock.patch.object(cr.os, "kill", side_effect=PermissionError):
            self.report()
        self.assertEqual(self.step("active-1.json"), 1)

    def test_mislabelled_kept_or_broken_files_are_not_slots(self):
        self.review(1)
        record = cr.read_json(cr.d("active-1.json"))
        cr.d("active-1.json").unlink()
        cr.write_json(cr.d("active-2.json"), record)
        cr.write_json(cr.d("active-before-j3905.json"), record)
        cr.write_json(cr.d("active-01.json"), record)
        cr.write_json(cr.d("active-3.json"), {**record, "slot": 3, "expiresAt": "soon"})
        cr.d("active-4.json").write_text("[]")
        self.refused()

    def test_alias_alone_still_needs_a_lease_that_agrees(self):
        self.review(0)
        cr.d("active-0.json").unlink()
        self.report()
        self.assertEqual(self.step("active.json"), 1)
        self.lease(0, "gemini", "J2")
        self.refused(2)
        self.assertFalse(cr.d("active-0.json").exists())


if __name__ == "__main__":
    unittest.main()
