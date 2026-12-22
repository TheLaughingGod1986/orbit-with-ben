"""J6667: old closed jobs move to jobs/archive/; lookups still resolve; live/named jobs never move; reruns are safe."""
import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jobs  # noqa: E402
import queue_archive as qa  # noqa: E402

AT = dt.datetime(2026, 12, 22, 12, tzinfo=dt.timezone.utc)


def job(jid, status, at, **kw):
    return {"id": jid, "status": status, "title": jid, "created_at": at, "history": [{"at": at, "by": "x", "what": status}], **kw}


class QueueArchive(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.q = pathlib.Path(self.tmp.name) / "jobs" / "queue.json"
        self.q.parent.mkdir()
        old = "2026-10-01T10:00Z"
        data = {"next_id": 9, "focus": [], "jobs": [
            job("J0001", "done", old), job("J0002", "cancelled", old), job("J0003", "done", old),
            job("J0004", "blocked", old), job("J0005", "open", old, after=["J0003"]),
            job("J0006", "done", "2026-12-20T10:00Z"), job("J0007", "claimed", old), job("J0008", "done", old)]}
        data["urgent"] = ["J0008"]
        self.q.write_text(json.dumps(data))

    def tearDown(self):
        self.tmp.cleanup()

    def test_moves_only_old_unnamed_closed_jobs(self):
        res = jobs.archive_old(self.q, AT)
        self.assertEqual(res["moved"], 2)
        live = {j["id"] for j in json.loads(self.q.read_text())["jobs"]}
        self.assertEqual(live, {"J0003", "J0004", "J0005", "J0006", "J0007", "J0008"})
        self.assertEqual(set(qa.load(self.q)), {"J0001", "J0002"})

    def test_lookup_resolves_with_real_state_and_next_id(self):
        jobs.archive_old(self.q, AT)
        data = jobs.load(self.q)
        self.assertEqual(data["next_id"], 9)
        self.assertEqual(jobs.find(data, "j0002")["status"], "cancelled")
        self.assertEqual([j["id"] for j in data["jobs"]], [f"J000{i}" for i in range(1, 9)])

    def test_save_keeps_archive_out_and_unchanged(self):
        jobs.archive_old(self.q, AT)
        before = {f.name: f.read_bytes() for f in qa.files(self.q)}
        data = jobs.load(self.q)
        jobs.save(data, self.q)
        self.assertNotIn("J0001", self.q.read_text())
        self.assertEqual(before, {f.name: f.read_bytes() for f in qa.files(self.q)})

    def test_changed_archived_job_goes_live_and_wins(self):
        jobs.archive_old(self.q, AT)
        data = jobs.load(self.q)
        jobs.find(data, "J0001")["status"] = "open"
        jobs.save(data, self.q)
        self.assertEqual(jobs.find(jobs.load(self.q), "J0001")["status"], "open")
        self.assertIn('"status": "done"', qa.read_lines(qa.files(self.q)[0])[0])

    def test_interrupted_run_is_safe_and_rerun_finishes(self):
        data = jobs.load(self.q)
        moving = qa.eligible(data, AT)
        qa.append(qa.archive_dir(self.q) / "queue_2026-10.json", [qa.line(j) for j in moving])  # crash before live write
        self.assertEqual(len(jobs.load(self.q)["jobs"]), 8)
        self.assertEqual(jobs.archive_old(self.q, AT)["moved"], 0)
        jobs.save(jobs.load(self.q), self.q)
        self.assertNotIn("J0001", self.q.read_text())

    def test_append_only(self):
        jobs.archive_old(self.q, AT)
        f = qa.files(self.q)[0]
        first = qa.read_lines(f)
        qa.append(f, [qa.line(job("J0100", "done", "2026-10-02T00:00Z"))])
        self.assertEqual(qa.read_lines(f)[:len(first)], first)


if __name__ == "__main__":
    unittest.main()
