import datetime as dt
import unittest
from unittest.mock import patch
import routing
from model_trial_report import summarize

class Trial(unittest.TestCase):
    today = dt.date(2027, 1, 10)

    def records(self, **changes):
        job = dict(id="J1234", kind="assembly", title="Read-only records summary",
                   body="Read local run counts and summarize them. No files are changed.", **changes)
        job["helium_scope"] = dict(version=1, operation="records_read_only", verified_by="codex",
                                   task_sha256=routing.helium_scope_digest(job))
        return job

    def verifier(self, parent):
        import jobs
        at = dt.datetime(2027, 1, 10, tzinfo=dt.timezone.utc)
        data = dict(next_id=1235, jobs=[parent])
        with patch.object(jobs.workflow, "hold_due", return_value=True), \
             patch.object(jobs, "recheck_backoff", return_value=False), \
             patch.object(jobs.workflow, "deadlines", return_value={}):
            jobs.reconcile_holds(data, at)
        return data["jobs"][-1]

    def test_explicit_scope_and_expiry(self):
        job = self.records()
        self.assertTrue(routing.routine_helium_job(job, self.today))
        self.assertFalse(routing.routine_helium_job(dict(job, helium_scope={}), self.today))
        self.assertFalse(routing.routine_helium_job(dict(job, body="Different instructions"), self.today))
        self.assertFalse(routing.routine_helium_job(job, dt.date(2027, 1, 11)))
        with patch.object(routing, "HELIUM_TRIAL_ENABLED", False):
            self.assertFalse(routing.routine_helium_job(job, self.today))
        for field, value in (("kind", "facts"), ("kind", "script"), ("kind", "qa"),
                             ("kind", "vo"), ("kind", "studio"), ("film", "019"),
                             ("stage", "script"), ("required_capabilities", ["audio_input"]),
                             ("remaining_action", "Retitle the live video")):
            candidate = dict(job, **{field: value})
            candidate["helium_scope"]["task_sha256"] = routing.helium_scope_digest(candidate)
            self.assertFalse(routing.routine_helium_job(candidate, self.today), (field, value))

    def test_chief_false_positives_and_live_operations_fail_closed(self):
        bad = [dict(kind="assembly", title="Read-only records check",
                    body="Retitle the live video and change its privacy to public"),
               dict(kind="review", title="Verify condition for J1234", recheck_of="J1234",
                    film="019", stage="script", body="Check the signed narration against sources")]
        for job in bad:
            self.assertFalse(routing.routine_helium_job(job, self.today))
        for text in ("Retitle the live video", "Change privacy to public", "Check facts",
                     "Listen to narration", "Use moving_video_input", "Review the script"):
            job = self.records()
            job["body"] = text
            job["helium_scope"]["task_sha256"] = routing.helium_scope_digest(job)
            self.assertFalse(routing.routine_helium_job(job, self.today), text)

    def test_actual_generated_verifier_checks_current_parent(self):
        parent = self.records(status="blocked", hold=dict(type="input", condition="Local run log exists"))
        task = self.verifier(parent)
        parents = {parent["id"]: parent}
        self.assertEqual(task["body"], routing.condition_verification_body(parent))
        self.assertTrue(routing.routine_helium_job(task, self.today, parents))
        self.assertFalse(routing.routine_helium_job(task, self.today, {}))
        self.assertFalse(routing.routine_helium_job(dict(task, body=task["body"] + " Retitle it."), self.today, parents))
        self.assertFalse(routing.routine_helium_job(dict(task, helium_parent_scope={}), self.today, parents))
        parent["body"] = "Check the signed narration against sources"
        self.assertFalse(routing.routine_helium_job(task, self.today, parents))
        # Even a newly attested hard task cannot qualify through a routine verifier.
        parent["helium_scope"]["task_sha256"] = routing.helium_scope_digest(parent)
        self.assertFalse(routing.routine_helium_job(task, self.today, parents))

    def test_dispatch_reads_parent_and_unreadable_queue_fails_closed(self):
        import json
        parent = self.records(status="blocked", hold=dict(type="input", condition="Local log exists"))
        task = self.verifier(parent)
        with patch.object(routing.pathlib.Path, "read_text", return_value=json.dumps({"jobs": [parent]})):
            self.assertTrue(routing.routine_helium_job(task, self.today))
        with patch.object(routing.pathlib.Path, "read_text", side_effect=OSError("unavailable")):
            self.assertFalse(routing.routine_helium_job(task, self.today))
        with patch.object(routing.pathlib.Path, "read_text", return_value="{}"):
            self.assertFalse(routing.routine_helium_job(task, self.today))

    def test_unscoped_and_hard_parents_never_propagate(self):
        for changes in ({"helium_scope": {}}, {"film": "019", "stage": "script"},
                        {"kind": "facts"}, {"required_capabilities": ["audio_input"]},
                        {"hold": dict(type="public", condition="Local log exists")}):
            parent = self.records(status="blocked", hold=dict(type="input", condition="Local log exists"))
            parent.update(changes)
            task = self.verifier(parent)
            self.assertFalse(routing.routine_helium_job(task, self.today, {parent["id"]: parent}))

    def test_model_selection_and_unavailable_lane(self):
        job = self.records()
        with patch.object(routing, "lane_ok", return_value=True):
            self.assertEqual(routing.model_for(job, "gemini"), "gemini-helium-high")
            for candidate in (dict(job, helium_scope={}), dict(job, model="gemini-helium-high", helium_scope={}),
                              dict(model="gemini-helium-high")):
                self.assertNotEqual(routing.model_for(candidate, "gemini"), "gemini-helium-high")
            with patch.object(routing, "HELIUM_TRIAL_ENABLED", False):
                self.assertNotEqual(routing.model_for(job, "gemini"), "gemini-helium-high")
        with patch.object(routing, "lane_ok", side_effect=lambda agent, model: model != "gemini-helium-high"):
            self.assertNotEqual(routing.model_for(job, "gemini"), "gemini-helium-high")

    def test_report(self):
        runs = [dict(at='2027-01-01T00:00:00Z', job='J1', cli_model='helium', minutes=2),
                dict(at='2027-01-01T00:00:00Z', job='J2', cli_model='neon')]
        jobs = [dict(id='J1', history=[dict(at='2027-01-02T00:00:00Z', what='reopened')])]
        result = summarize(runs, jobs, dt.datetime(2027, 1, 5, tzinfo=dt.timezone.utc))['models']
        self.assertEqual(result['helium']['jobs_reopened_or_corrected_48h'], 1)
        self.assertEqual(result['helium']['minutes'], 2)
        self.assertEqual(result['neon']['unknown_minutes'], 1)


class J7200(unittest.TestCase):
    today = dt.date(2027, 1, 10)
    bypass = dict(id="J9999", title="Retitle the live video and change its privacy to public",
                  body="Retitle the live video and change its privacy to public", film="019", stage="script",
                  required_capabilities=["audio_input"], model="gemini-helium-high")

    def scoped(self, **changes):
        job = dict(id="J1234", kind="assembly", title="Read-only records summary",
                   body="Read local run counts and summarize them. No files are changed.")
        return self.attest({**job, **changes})

    def attest(self, job):
        job["helium_scope"] = dict(version=1, operation="records_read_only", verified_by="codex",
                                   task_sha256=routing.helium_scope_digest(job))
        return job

    def at(self, when):
        fake = patch.object(routing.dt, "datetime", wraps=dt.datetime)
        mock = fake.start()
        self.addCleanup(fake.stop)
        mock.now.return_value = when

    def test_dispatch_paths_strip_rejected_helium(self):
        import macbook_worker
        with patch.dict("os.environ", {"MACBOOK_AGENT": ""}), patch.object(routing, "lane_ok", return_value=True):
            for job in (self.bypass, dict(model="gemini-helium-high")):
                self.assertNotIn(("gemini", "gemini-helium-high"), routing.job_chain(job))
                self.assertEqual(routing.preferred_worker(job, {"codex", "gemini"}), "")
                self.assertNotEqual(routing.next_lane(job, "claude", {"codex", "gemini"}),
                                    ("gemini", "gemini-helium-high"))
                self.assertFalse(routing.lane_fits(job, "gemini") and routing.job_chain(job))
                self.assertNotEqual(macbook_worker.pick_agent(job, ["codex", "gemini"])[1], "gemini-helium-high")
            with patch.object(routing, "HELIUM_TRIAL_ENABLED", False):
                valid = self.attest(dict(id="J1234", kind="assembly", title="Read-only records summary",
                                         body="Read local run counts.", model="gemini-helium-high"))
                self.assertNotEqual(macbook_worker.pick_agent(valid, ["gemini"])[1], "gemini-helium-high")
                self.assertEqual(routing.job_chain(dict(model="gemini-helium-high")), [])

    def test_dispatch_after_expiry(self):
        import macbook_worker
        self.at(dt.datetime(2027, 1, 11, 1, tzinfo=dt.timezone.utc))
        with patch.dict("os.environ", {"MACBOOK_AGENT": ""}), patch.object(routing, "lane_ok", return_value=True):
            self.assertNotEqual(macbook_worker.pick_agent(self.scoped(), ["gemini"])[1], "gemini-helium-high")
            self.assertNotEqual(macbook_worker.pick_agent(self.bypass, ["gemini"])[1], "gemini-helium-high")

    def test_pick_agent_valid_routine_job_gets_helium(self):
        import macbook_worker
        self.at(dt.datetime(2027, 1, 5, tzinfo=dt.timezone.utc))
        with patch.dict("os.environ", {"MACBOOK_AGENT": ""}), patch.object(routing, "lane_ok", return_value=True):
            self.assertEqual(macbook_worker.pick_agent(self.scoped(), ["gemini"]), ("gemini", "gemini-helium-high"))

    def test_ordinary_review_never_qualifies(self):
        job = self.attest(dict(id="J1234", kind="review", title="Records read", body="Read local run counts."))
        self.assertFalse(routing.routine_helium_job(job, self.today))

    def test_expanded_exclusions(self):
        for text in ("Check each fact", "verify claims", "against the source", "the VO take", "a video",
                     "clip.mp4", "take.wav", "a.mp3", "merge it", "delete it", "Buffer post", "the description",
                     "the tags", "pinned comment", "deploy it"):
            job = self.scoped(body="Read local run counts. " + text)
            self.assertFalse(routing.routine_helium_job(job, self.today), text)
        self.assertFalse(routing.routine_helium_job(self.scoped(ref="https://studio.youtube.com/x"), self.today))

    def test_needs_and_ref_bound_into_digest(self):
        job = self.scoped()
        self.assertTrue(routing.routine_helium_job(job, self.today))
        self.assertFalse(routing.routine_helium_job(dict(job, needs="studio"), self.today))
        self.assertFalse(routing.routine_helium_job(dict(job, ref="jobs/x.md"), self.today))

    def test_verifier_without_parent_scope_skips_queue_read(self):
        job = dict(id="J2", kind="review", title="Verify condition for J1", recheck_of="J1", body="x")
        with patch.object(routing.pathlib.Path, "read_text", side_effect=AssertionError("queue read")):
            self.assertFalse(routing.routine_helium_job(job, self.today))
            self.assertFalse(routing.routine_helium_job(dict(job, helium_parent_scope="x"), self.today))

    def test_reconcile_holds_copies_scope_only_for_input_or_dependency(self):
        import jobs
        at = dt.datetime(2027, 1, 10, tzinfo=dt.timezone.utc)
        for kind, copied in (("input", True), ("dependency", True), ("capability", False)):
            parent = self.attest(dict(id="J1234", kind="assembly", title="Read-only records summary",
                                      body="Read local run counts.", status="blocked",
                                      hold=dict(type=kind, condition="records read")))
            data = dict(next_id=1235, jobs=[parent])
            with patch.object(jobs.workflow, "hold_due", return_value=True), \
                 patch.object(jobs, "recheck_backoff", return_value=False), \
                 patch.object(jobs.workflow, "deadlines", return_value={}), \
                 patch.object(routing, "routine_helium_job", return_value=True):
                jobs.reconcile_holds(data, at)
            task = data["jobs"][-1]
            if task is parent:
                self.assertFalse(copied, kind)
                continue
            self.assertEqual("helium_parent_scope" in task, copied, kind)

    def test_report_same_minute_reopen(self):
        runs = [dict(at="2027-01-01T10:00:00Z", finished_at="2027-01-01T10:05:35Z", job="J1",
                     cli_model="gemini-helium-high", minutes=5.58)]
        jobs = [dict(id="J1", history=[dict(at="2027-01-01T10:05Z", by="codex", what="reopened: wrong count")])]
        out = summarize(runs, jobs, dt.datetime(2027, 1, 5, tzinfo=dt.timezone.utc))
        self.assertEqual(out["models"]["gemini-helium-high"]["jobs_reopened_or_corrected_48h"], 1)

    def test_report_ignores_non_events(self):
        runs = [dict(at="2027-01-01T10:00:00Z", finished_at="2027-01-01T10:00:00Z", job="J1", cli_model="h")]
        notes = ["opened to any worker in its chain (preferred claudecode): pin to claude reopened: out",
                 "reopened: its start time 2027-01-01T11:00:00Z has come (release-at-time hold)",
                 "step 3 of 4 done: Reopened family page", "done: Chief accepted corrected report",
                 "blocked: corrected later"]
        jobs = [dict(id="J1", history=[dict(at="2027-01-01T11:00Z", by="relay", what=w) for w in notes])]
        as_of = dt.datetime(2027, 1, 5, tzinfo=dt.timezone.utc)
        self.assertEqual(summarize(runs, jobs, as_of)["models"]["h"]["jobs_reopened_or_corrected_48h"], 0)
        jobs[0]["history"].append(dict(at="2027-01-01T12:00Z", by="codex", what="Corrected result text"))
        self.assertEqual(summarize(runs, jobs, as_of)["models"]["h"]["jobs_reopened_or_corrected_48h"], 1)

    def test_report_cohorts_and_as_of(self):
        runs = [dict(at="2027-01-01T00:00:00Z", job="J1", cli_model="h"),
                dict(at="2027-01-04T00:00:00Z", job="J2", cli_model="h")]
        out = summarize(runs, [], dt.datetime(2027, 1, 5, tzinfo=dt.timezone.utc))
        self.assertEqual(out["as_of"], "2027-01-05T00:00:00Z")
        self.assertEqual((out["models"]["h"]["mature_48h_runs"], out["models"]["h"]["immature_48h_runs"]), (1, 1))

    def test_report_loads_archived_jobs(self):
        import json
        import subprocess
        import sys
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "jobs/archive").mkdir(parents=True)
            (root / "jobs/queue.json").write_text(json.dumps(dict(next_id=3, jobs=[dict(id="J2", history=[])])))
            (root / "jobs/archive/queue_2027-01.json").write_text(json.dumps(dict(jobs=[dict(
                id="J1", status="done", history=[dict(at="2027-01-01T01:00Z", what="reopened")])])))
            (root / "runs.jsonl").write_text(json.dumps(dict(at="2027-01-01T00:30:00Z", job="J1", cli_model="h")) + "\n")
            out = subprocess.run([sys.executable, str(Path(__file__).with_name("model_trial_report.py")), "--runs",
                                  str(root / "runs.jsonl"), "--queue", str(root / "jobs/queue.json"),
                                  "--as-of", "2027-01-05T00:00:00Z"], capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(out.stdout)["models"]["h"]["jobs_reopened_or_corrected_48h"], 1)
