import json
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import kanban_snapshot as ks

class Pending(unittest.TestCase):
    def job(self, jid='J100', status='open', version='v01', **extra):
        return dict(id=jid,status=status,repo='ww2',film='013',awaits_ben=dict(channel='WW2',card='WW2:013',version=version,file='/cut.mp4'),**extra)
    def test_pending_approved_completed_cancelled_and_superseded(self):
        pending=self.job()
        self.assertEqual(ks.pending_watch_ids([pending],{}),{'J100'})
        for verdict in ('ok','changes'):
            self.assertEqual(ks.pending_watch_ids([pending],{'WW2-013':{'verdict':verdict,'version':'v01'}}),set())
        self.assertEqual(ks.pending_watch_ids([pending],{'WW2-013':{'verdict':'ok','version':'v02'}}),set())
        for st in ('done','cancelled'):
            self.assertEqual(ks.pending_watch_ids([self.job(status=st)],{}),set())
        self.assertEqual(ks.pending_watch_ids([pending,self.job('J101',version='v02')],{}),{'J101'})
        self.assertEqual(ks.pending_watch_ids([pending,self.job('J101')],{}),{'J101'})
        replacement=self.job('J102',version='v02');replacement['awaits_ben']['prev']=['WW2-013']
        self.assertNotIn('J100',ks.pending_watch_ids([pending,replacement],{}))
        delivery=dict(id='J200',status='open',repo='ww2',approved_from=dict(job='J100',channel='WW2',card='WW2:013',version='v01',file='/cut.mp4'))
        self.assertEqual(ks.pending_watch_ids([pending,delivery],{}),set())
    def test_a_finished_checking_job_still_waits_on_ben_until_the_slot_passes(self):
        # 28 Dec 2026: J7267 and J7269 were closed as done with Ben's watch still open, so the board never made the copy
        # those films play from and the cards only opened iCloud Drive.
        import datetime as dt
        at=dt.datetime(2026,12,28,12,tzinfo=dt.timezone.utc)
        def done(due,airs,version='v03'):
            j=self.job(status='done',version=version);j['awaits_ben'].update(due=due,airs=airs);return j
        waiting=done('2027-01-03T12:00Z','2027-01-05T17:00Z')
        earlier={'WW2-013':{'verdict':'ok','version':'v02'}}             # his OK on the version before
        self.assertEqual(ks.pending_watch_ids([waiting],earlier,at),{'J100'})
        self.assertEqual(ks.pending_watch_ids([done('2026-12-27T12:00Z','2027-01-05T17:00Z')],earlier,at),{'J100'})
        self.assertEqual(ks.pending_watch_ids([waiting],{'WW2-013':{'verdict':'ok','version':'v03'}},at),set())
        self.assertEqual(ks.pending_watch_ids([done('2026-12-17T18:00Z','2026-12-19T17:00Z')],earlier,at),set())
        self.assertEqual(ks.pending_watch_ids([done('','')],earlier,at),set())
    def test_approved_historical_reuse_and_pending_write(self):
        with tempfile.TemporaryDirectory() as d:
            f=pathlib.Path(d)/'cut.mp4';f.write_bytes(b'cut')
            entry=dict(id='J100',channel='WW2',file=str(f),version='v01')
            with patch.object(ks,'watch_register',return_value={}),patch.object(ks,'auto_upload',return_value=True) as upload:
                self.assertIsNone(ks.ask_watch(entry))
                upload.assert_not_called()
                self.assertIsNotNone(ks.ask_watch(entry,pending=True))
                upload.assert_called_once()
            with patch.object(ks,'watch_register',return_value={str(f):'registered'}),patch.object(ks,'auto_upload') as upload:
                self.assertIsNotNone(ks.ask_watch(entry))
                upload.assert_not_called()
    def test_missing_or_stale_checks_cannot_start_copy(self):
        with patch.dict('os.environ',{},clear=True):self.assertIsNone(ks.watch_checks())
        with tempfile.TemporaryDirectory() as d:
            f=pathlib.Path(d)/'checks.json';f.write_text(json.dumps(dict(at=0,checks={})))
            with patch.dict('os.environ',{'WATCH_CHECKS_FILE':str(f)}):self.assertIsNone(ks.watch_checks())

if __name__=='__main__':unittest.main()

class SnapshotAdmission(unittest.TestCase):
    def test_only_pending_asks_create_copies_and_approved_cards_reuse(self):
        with tempfile.TemporaryDirectory() as d:
            f=pathlib.Path(d)/'cut.mp4';f.write_bytes(b'cut')
            def job(jid,status,card):
                return dict(id=jid,status=status,repo='ww2',awaits_ben=dict(channel='WW2',card=card,file=str(f),version='v01'))
            jobs=[job('J100','open','WW2:013'),job('J101','done','WW2:014'),job('J102','open','WW2:015')]
            jobs.append(dict(id='J200',status='open',repo='ww2',approved_from=dict(job='J102',channel='WW2',card='WW2:015',file=str(f),version='v01')))
            with patch.object(ks,'watch_checks',return_value={}),patch.object(ks,'watch_register',return_value={}),patch.object(ks,'auto_upload',return_value=True) as upload:
                ks.asks_doc(jobs);ks.approved_doc(jobs)
                self.assertEqual(upload.call_count,1)
                self.assertTrue(upload.call_args.kwargs['big_ok'])
    def test_publisher_passes_live_checks_without_including_them_in_command_text(self):
        import board_publish as bp
        with tempfile.TemporaryDirectory() as d,patch.object(bp,'worktree'),patch('subprocess.run') as run:
            out=pathlib.Path(d)/'out'
            bp.build(out,{'WW2-013':{'verdict':'ok','version':'v01'}})
            passed=pathlib.Path(run.call_args.kwargs['env']['WATCH_CHECKS_FILE'])
            self.assertEqual(json.loads(passed.read_text())['checks']['WW2-013']['verdict'],'ok')
            self.assertNotIn('verdict',' '.join(run.call_args.args[0]))
