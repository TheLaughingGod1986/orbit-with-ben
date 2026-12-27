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
        result = summarize(runs, jobs)
        self.assertEqual(result['helium']['jobs_reopened_or_corrected_48h'], 1)
        self.assertEqual(result['helium']['minutes'], 2)
        self.assertEqual(result['neon']['unknown_minutes'], 1)
