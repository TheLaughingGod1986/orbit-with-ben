import datetime as dt
import unittest
from unittest.mock import patch
import routing
from model_trial_report import summarize

class Trial(unittest.TestCase):
    def test_scope_and_expiry(self):
        job = dict(title='Verify condition for J1234', recheck_of='J1234', kind='review')
        today = dt.date(2027, 1, 10)
        self.assertTrue(routing.routine_helium_job(job, today))
        self.assertTrue(routing.routine_helium_job(dict(job, body='This is a verification task, not permission to upload, spend or change a schedule.'), today))
        self.assertFalse(routing.routine_helium_job(dict(job, body='Use audio_input to check the film'), today))
        self.assertTrue(routing.routine_helium_job(dict(title='Read-only records summary', kind='assembly'), today))
        self.assertFalse(routing.routine_helium_job(dict(job, recheck_of=''), today))
        self.assertFalse(routing.routine_helium_job(job, dt.date(2027, 1, 11)))
        with patch.object(routing, 'HELIUM_TRIAL_ENABLED', False):
            self.assertFalse(routing.routine_helium_job(job, today))
        for kind in ('facts', 'script', 'qa', 'vo', 'studio'):
            self.assertFalse(routing.routine_helium_job(dict(job, kind=kind), today))
        for action in ('audio_input', 'change YouTube title', 'listen to film'):
            self.assertFalse(routing.routine_helium_job(dict(job, remaining_action=action), today))
        self.assertFalse(routing.routine_helium_job(dict(title='Review film', kind='review'), today))

    def test_report(self):
        runs = [dict(at='2027-01-01T00:00:00Z', job='J1', cli_model='helium', minutes=2),
                dict(at='2027-01-01T00:00:00Z', job='J2', cli_model='neon')]
        jobs = [dict(id='J1', history=[dict(at='2027-01-02T00:00:00Z', what='reopened')])]
        result = summarize(runs, jobs)
        self.assertEqual(result['helium']['jobs_reopened_or_corrected_48h'], 1)
        self.assertEqual(result['helium']['minutes'], 2)
        self.assertEqual(result['neon']['unknown_minutes'], 1)
