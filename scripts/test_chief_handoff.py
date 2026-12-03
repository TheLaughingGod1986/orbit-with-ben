"""J4146: one-job independent delegation at the stale Chief boundary."""
import datetime as dt
import unittest
from unittest import mock
import chief_relay as cr
import workflow_state as flow

AT = dt.datetime(2026, 11, 29, 20, tzinfo=dt.timezone.utc)

class StaleHandoff(unittest.TestCase):
    def job(self, minutes=61, **kw):
        return dict(dict(id="J1", kind="chief", status="open", needs="mini", title="Review the cut",
                         history=[dict(at=(AT-dt.timedelta(minutes=minutes)).isoformat(), by="claude", what="added")]), **kw)

    def pick(self, j, rows=None, available=None, capabilities=None):
        with mock.patch.object(cr, "state_of", return_value=(True, "ready")), mock.patch.object(cr, "current_execution", return_value=[]):
            return cr.stale_chief_delegate(AT, j, {"jobs": rows or [j]}, available, capabilities or {})

    def test_stale_review_prefers_claudecode(self):
        self.assertEqual(self.pick(self.job()), "claudecode")

    def test_producer_and_predecessor_never_selected(self):
        j=self.job(after="J0")
        parent=dict(id="J0", status="done", history=[dict(by="claudecode", what="done: built")])
        self.assertEqual(self.pick(j, [j,parent]), "gemini")
        j["history"].append(dict(at=(AT-dt.timedelta(minutes=61)).isoformat(), by="gemini", what="blocked: parked for Chief"))
        self.assertEqual(self.pick(j, [j,parent]), "codex")

    def test_verified_capability_required(self):
        j=self.job(required_capabilities=["moving_video_input", "audio_input"])
        caps={"gemini":dict(available=["moving_video_input", "audio_input"], expiresAt=(AT+dt.timedelta(minutes=30)).isoformat())}
        # Use the capability report schema used by the relay.
        caps["gemini"].update(at=AT.isoformat(), evidence="Native media input probe passed")
        self.assertEqual(self.pick(j, capabilities=caps), "gemini")

    def test_busy_worker_skipped(self):
        j=self.job()
        self.assertEqual(self.pick(j,[j,dict(id="J0",status="claimed",by="claudecode")]), "gemini")

    def test_exclusions_and_sixty_minute_boundary(self):
        for j in (self.job(60), self.job(59), self.job(needs="ben"), self.job(awaits_ben={"version":"v1"}),
                  self.job(id="J3962"), self.job(body="elected Chief only"), self.job(body="live operation: engine move")):
            self.assertEqual(self.pick(j), "", j)

    def test_dispatch_and_claim_authority_agree(self):
        j=self.job()
        with mock.patch.object(cr, "state_of", return_value=(True,"ready")), mock.patch.object(cr,"current_execution",return_value=[]), mock.patch.object(cr,"read_json",return_value={"jobs":[j]}), mock.patch.object(cr,"worker_capabilities",return_value={}):
            self.assertEqual(cr.delegate_for(AT,j,([],"codex")), ("claudecode","codex"))
            selected=flow.select_dispatch({"jobs":[j]},AT,"codex",{"codex","claudecode"},lambda j,w: next(iter(w)),delegate=lambda j:"claudecode")
            self.assertEqual(selected["worker"],"claudecode")

    def test_blocked_review_dispatches_to_delegate(self):
        j=self.job(status="blocked", result="parked for Chief: review")
        pick=flow.select_dispatch({"jobs":[j]}, AT, "codex", {"claudecode","codex"},
                                  lambda j,w: "codex", review_ids=set(), delegate=lambda j:"claudecode")
        self.assertEqual((pick["worker"], pick["mode"]), ("claudecode", "review"))

    def test_claimed_delegate_retains_job_authority(self):
        j=self.job(status="claimed", by="claudecode")
        j["history"].append(dict(by="claudecode", what="claimed; delegated_from: codex"))
        self.assertEqual(self.pick(j), "claudecode")

    def test_explicit_exclusions_cannot_use_the_older_delegation_path(self):
        for j in (self.job(body="elected Chief only"),self.job(id="J3962")):
            self.assertEqual(cr.delegate_for(AT,j,([('codex',True,'ready')], 'claude')), ("", ""))

    def test_no_safe_delegate_does_not_fall_back_to_producer_chief(self):
        j=self.job()
        self.assertIsNone(flow.select_dispatch({"jobs":[j]},AT,"codex",{"codex"},lambda j,w:"codex",delegate=lambda j:""))

    def test_idle_summary_uses_queue_holds(self):
        self.assertEqual(cr.idle_reason([self.job(80),dict(status="blocked",hold={"type":"credits"})],AT,air_gaps=[]),
                         "Idle: 1 waiting on a Chief review (oldest 1 h 20 m), 1 waiting on credits")

    def test_notify_uses_current_thread_helper(self):
        with mock.patch.object(cr.subprocess,"run") as run:
            run.return_value.returncode=0
            cr.notify("J1 handed to claudecode")
            args=run.call_args.args[0]
            self.assertIn(str(cr.STUDIO/"scripts"/"studio_thread.py"),args)
            self.assertNotIn("99",args)
        import studio_thread, json
        from pathlib import Path
        self.assertEqual(studio_thread.PR, json.loads(Path(studio_thread.THREAD_FILE).read_text())["number"])

if __name__ == "__main__": unittest.main()
