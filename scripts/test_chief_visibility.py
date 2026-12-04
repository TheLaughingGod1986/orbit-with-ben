import datetime as dt
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import board_publish as bp

class ChiefVisibility(unittest.TestCase):
    def test_only_live_leased_review_is_active_and_next_excludes_it(self):
        at=dt.datetime(2026,10,26,21,tzinfo=dt.timezone.utc)
        with tempfile.TemporaryDirectory() as folder:
            state=Path(folder)
            active={'job':'J0956','agent':'codex','pid':os.getpid(),'expiresAt':bp.iso(at+dt.timedelta(minutes=5))}
            (state/'active.json').write_text(json.dumps(active))
            (state/'inbox.json').write_text(json.dumps({'jobs':[{'id':'J0956'},{'id':'J0974'},{'id':'DONE'}]}))
            jobs=[{'id':'J0956','status':'blocked'},{'id':'J0974','status':'blocked'},{'id':'DONE','status':'done'}]
            result=bp.chief_work(at,state,'codex',jobs)
            self.assertEqual(result['active']['job'],'J0956')
            self.assertEqual(result['next'],[{'id':'J0974'}])
            self.assertIsNone(bp.chief_work(at+dt.timedelta(minutes=6),state,'codex',jobs)['active'])
            self.assertIsNone(bp.chief_work(at,state,'gemini',jobs)['active'])
            with mock.patch.object(bp.os,'kill',side_effect=ProcessLookupError):
                self.assertIsNone(bp.chief_work(at,state,'codex',jobs)['active'])

    def test_missing_runtime_state_is_idle(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(bp.chief_work(bp.now(),Path(folder),'codex',[])['next'],[])
            self.assertIsNone(bp.chief_work(bp.now(),Path(folder),'codex',[])['active'])


class SlotVisibility(unittest.TestCase):
    """J4698: the Chief's review may be in any parallel slot."""

    def setUp(self):
        self.at = dt.datetime(2026, 12, 4, 1, tzinfo=dt.timezone.utc)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.state = Path(folder.name)

    def write(self, name, record):
        (self.state / name).write_text(record if isinstance(record, str) else json.dumps(record))

    def both(self, slot, name, record):
        self.write(f"{name}-{slot}.json", record)
        if slot == 0:
            self.write(f"{name}.json", record)

    def lease(self, slot, agent="codex", job="J1", minutes=10, **extra):
        self.both(slot, "execution", {"job": job, "worker": agent, "slot": slot, "pid": os.getpid(), "kind": "chief-review",
                  "expiresAt": bp.iso(self.at + dt.timedelta(minutes=minutes)), **extra})

    def review(self, slot, agent="codex", job="J1", minutes=10, lease=True, **extra):
        self.both(slot, "active", {"job": job, "agent": agent, "slot": slot, "pid": os.getpid(), "kind": "chief-review",
                  "startedAt": bp.iso(self.at), "expiresAt": bp.iso(self.at + dt.timedelta(minutes=minutes)),
                  "progress": {"step": 2, "of": 3}, **extra})
        if lease:
            self.lease(slot, agent, job, minutes)

    def active(self, agent="codex"):
        with mock.patch.object(bp.subprocess, "check_output", return_value=""):  # never this machine's real processes
            return bp.chief_work(self.at, self.state, agent, [{"id": "J1", "status": "blocked"}, {"id": "J2", "status": "open"}])

    def shown(self, agent="codex"):
        return (self.active(agent)["active"] or {}).get("job")

    def test_slot_one_shows_with_its_steps_beside_an_unrelated_slot_zero(self):
        self.write("inbox.json", {"agent": "codex", "jobs": [{"id": "J1"}, {"id": "J2"}]})
        self.review(0, "claudecode", "J9")
        self.review(1)
        result = self.active()
        self.assertEqual((result["active"]["job"], result["active"]["slot"], result["active"]["progress"]["step"]), ("J1", 1, 2))
        self.assertEqual(result["next"], [{"id": "J2"}])
        self.assertEqual(self.shown("claudecode"), "J9")
        self.assertIsNone(self.shown("gemini"))

    def test_slot_one_shows_beside_a_stale_slot_zero(self):
        for stale in ({"minutes": -1}, {"lease": False}):
            with self.subTest(**stale):
                self.review(0, job="J9", **stale)
                self.review(1)
                self.assertEqual(self.shown(), "J1")
                (self.state / "execution-0.json").unlink(missing_ok=True)
                (self.state / "execution.json").unlink(missing_ok=True)

    def test_higher_slots_and_slot_zero_show(self):
        self.review(10)
        self.assertEqual(self.shown(), "J1")
        self.review(0, job="J2")
        self.assertEqual(self.shown(), "J2")

    def test_stale_or_unleased_files_are_ignored(self):
        for slot in (0, 1):
            self.review(slot, lease=False)
            self.assertIsNone(self.shown())
            for wrong in ({"minutes": -1}, {"job": "J9"}, {"agent": "gemini"}, {"kind": "assembly"}, {"slot": 7}, {"pid": 0}):
                with self.subTest(in_slot=slot, **wrong):
                    self.both(slot, "execution", {"job": "J1", "worker": wrong.get("agent", "codex"), "slot": slot, "pid": os.getpid(),
                              "kind": "chief-review", "expiresAt": bp.iso(self.at + dt.timedelta(minutes=wrong.get("minutes", 10))),
                              **{k: v for k, v in wrong.items() if k not in ("minutes", "agent")}})
                    self.assertIsNone(self.shown())
            self.lease(slot)
            self.assertEqual(self.shown(), "J1")
            with mock.patch.object(bp.os, "kill", side_effect=ProcessLookupError):
                self.assertIsNone(self.shown())
            for p in self.state.glob("*.json"):
                p.unlink()

    def test_mislabelled_kept_or_broken_files_are_not_slots(self):
        self.review(1)
        record = json.loads((self.state / "active-1.json").read_text())
        (self.state / "active-1.json").unlink()
        self.write("active-2.json", record)
        self.write("active-01.json", record)
        self.write("active-before-j3905.json", record)
        self.write("active-3.json", "[]")
        self.write("active-4.json", "{")
        self.write("active.json", "[]")
        self.assertIsNone(self.shown())

    def test_the_alias_alone_is_read_only_when_no_lease_disagrees(self):
        self.review(0)
        (self.state / "active-0.json").unlink()
        self.assertEqual(self.shown(), "J1")
        self.lease(0, "gemini", "J2")
        self.assertIsNone(self.shown())

    def test_the_quick_check_follows_every_slot(self):
        keys = []
        with mock.patch.object(bp, "CHIEF_STATE", self.state):
            for change in (lambda: None, lambda: self.review(1), lambda: self.review(1, progress={"step": 3, "of": 3}),
                           lambda: self.write("active-before-j3905.json", "{}")):
                change()
                keys.append(bp.quick_key(lambda repo, *refs: "unchanged"))
        self.assertIsNotNone(keys[0])
        self.assertEqual(len(set(keys[:3])), 3)
        self.assertEqual(keys[2], keys[3])
