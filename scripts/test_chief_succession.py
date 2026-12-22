"""Ben, 26 Oct (reordered 9 Nov and 24 Nov 2026): Claude -> Codex -> Gemini -> Grok, with real role authority and recovery."""
import contextlib
import datetime as dt
import io
import json
import os
from pathlib import Path
import unittest
from unittest import mock

import test_chief_relay as fixture
import chief_relay as cr
import jobs
import board_publish as bp

T0, MIN = fixture.T0, fixture.MIN


# Never write the real ~/_desk/state: that folder marks a worker machine, and on 27 Nov 2026 a test-made one turned a cloud
# session into a worker that claimed and released real queue jobs (J3857). Alerts state goes to a temporary folder.
_HOME_GUARD = []


def setUpModule():
    import os as _os, tempfile as _tempfile
    from unittest import mock as _mock
    tmp = _tempfile.mkdtemp()
    guard = _mock.patch.dict(_os.environ, {"BEN_ALERTS_STATE": _os.path.join(tmp, "alerts", "state.json"),
                                            "BOARD_STATE": _os.path.join(tmp, "board")})
    guard.start()
    _HOME_GUARD.append(guard)


def tearDownModule():
    while _HOME_GUARD:
        _HOME_GUARD.pop().stop()


class ChiefTestCase(unittest.TestCase):
    """Shared set-up only, no tests of its own: a test class that subclassed ChiefSuccession ran its 13 tests a
    second time (J2235 F-01b)."""
    fake = fixture.Relay.fake
    ran = fixture.Relay.ran
    beat = fixture.Relay.beat
    chief = fixture.Relay.chief
    routed_queue = fixture.Relay.routed_queue

    def setUp(self):
        fixture.Relay.setUp(self)
        self.addCleanup(fixture.Relay.tearDown, self)
        os.environ.pop('CHIEF_CHAIN', None)
        patch = mock.patch.object(cr, 'now', return_value=T0)
        patch.start()
        self.addCleanup(patch.stop)

    def queue(self, rows):
        self.routed_queue(json.dumps({'next_id': max((int(j['id'][1:]) for j in rows), default=0) + 1, 'jobs': rows}))


class ChiefSuccession(ChiefTestCase):
    def test_default_order_and_each_successor(self):
        # Ben, 24 Nov 2026: Grok Bot shares a £20 X plan, so it is the last link.
        self.assertEqual(cr.chain(), ['claude', 'codex', 'gemini', 'chief'])
        self.assertEqual(self.chief(), 'codex')
        cr.seen('chief', T0)
        self.assertEqual(self.chief(), 'codex')
        self.beat(T0 - 5 * MIN)
        self.assertEqual(self.chief(), 'claude')
        self.beat(T0 - 100 * MIN)
        self.assertEqual(self.chief(), 'codex')
        cr.mark_down('codex', 'usage limit', T0 + 60 * MIN, T0)
        self.assertEqual(self.chief(), 'gemini')
        cr.mark_down('gemini', 'usage limit', T0 + 60 * MIN, T0)
        self.assertEqual(self.chief(), 'chief')
        self.assertTrue(cr.state_of('cursor', T0)[0])  # available Cursor does not enter succession

    def test_both_channels_put_grok_bot_last(self):
        # Ben, 24 Nov 2026: Grok Bot is on a £20 plan spent mostly on other projects; History of Science's 11 Nov
        # Grok-first chain gives way to the same order as Orbit's.
        self.assertEqual(cr.chain(), ['claude', 'codex', 'gemini', 'chief'])
        self.assertEqual(cr.chain('hos'), ['claude', 'codex', 'gemini', 'chief'])
        self.beat(T0 - 5 * MIN)
        cr.seen('chief', T0)
        hos = {'id': 'J9', 'repo': 'hos', 'kind': 'chief', 'title': 'Desk ruling'}
        owb = {'id': 'J8', 'repo': 'owb', 'kind': 'chief', 'title': 'Queue ruling'}
        self.assertEqual(self.chief(), 'claude')
        self.assertEqual(cr.acting(T0, 'hos')[1], 'claude')
        self.assertTrue(cr.elected_for('claude', T0, hos))
        self.assertFalse(cr.elected_for('chief', T0, hos))
        self.assertTrue(cr.elected_for('claude', T0, owb))
        self.assertFalse(cr.elected_for('chief', T0, owb))
        cr.mark_down('codex', 'usage limit', T0 + 60 * MIN, T0)
        cr.mark_down('gemini', 'usage limit', T0 + 60 * MIN, T0)
        self.beat(T0 - 100 * MIN)
        self.assertEqual(cr.acting(T0, 'hos')[1], 'chief')
        self.assertTrue(cr.elected_for('chief', T0, hos))

    def test_a_hos_queue_job_names_claude_while_claude_is_up(self):
        self.beat(T0 - 5 * MIN)
        cr.seen('chief', T0)
        self.queue([{'id': 'J1', 'status': 'open', 'needs': 'mini', 'kind': 'assembly',
                     'repo': 'hos', 'title': 'Desk tool refuse a stale chief post'}])
        calls = []
        with mock.patch.object(cr, 'run_cli', side_effect=lambda a, p, c, m: calls.append(p) or (0, 'done')), \
                mock.patch.object(cr, 'reroute_work', return_value=[]), \
                mock.patch.object(cr, 'queue_has_work', return_value=True):
            cr.cmd_run(T0)
        self.assertTrue(calls)
        self.assertIn('Claude is Chief for History of Science', calls[0])
        self.assertIn('If this line names anyone but Claude, Claude is out', calls[0])

    def test_recovery_hands_back_in_priority_order_without_manual_switches(self):
        cr.mark_down('codex', 'usage limit', T0 + 60 * MIN, T0)
        self.assertEqual(self.chief(), 'gemini')
        self.assertEqual(self.chief(T0 + 61 * MIN), 'codex')
        cr.seen('chief', T0 + 60 * MIN)
        self.assertEqual(self.chief(T0 + 62 * MIN), 'codex')  # Grok Bot back does not jump ahead of Codex
        self.beat(T0 + 63 * MIN)
        self.assertEqual(self.chief(T0 + 64 * MIN), 'claude')

    def test_a_new_claude_heartbeat_clears_its_old_down_mark_before_election(self):
        cr.mark_down('claude','usage limit',T0+120*MIN,T0-10*MIN)
        self.assertEqual(self.chief(),'codex')
        self.beat(T0-1*MIN)
        self.assertEqual(self.chief(),'claude')
        self.assertFalse(cr.d('down','claude.json').exists())

    def test_missing_codex_cli_uses_gemini_and_all_chiefs_out_does_not_elect_cursor(self):
        os.environ['CODEX_BIN'] = str(self.tmp / 'missing')
        os.environ['PATH'] = str(self.tmp / 'empty')
        self.assertEqual(self.chief(), 'gemini')
        cr.mark_down('gemini', 'usage limit', None, T0)
        self.assertIsNone(self.chief())
        self.assertTrue(cr.state_of('cursor', T0)[0])

    def test_gemini_can_review_when_codex_hits_usage_limit_in_the_same_run(self):
        self.queue([{'id':'J10','title':'Chief review of a finished pack','status':'blocked','needs':'any',
                     'result':'parked for Chief: inspect the rendered evidence','history':[]}])
        calls=[]
        def run(agent,prompt,cap,model):
            calls.append((agent,prompt,model))
            return (1,'Error: usage limit exceeded') if agent=='codex' else (0,'review recorded')
        with mock.patch.object(cr,'run_cli',side_effect=run), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual([c[0] for c in calls], ['codex','gemini'])
        self.assertIn('ELECTED ACTING CHIEF', calls[1][1])
        self.assertIn('CHIEF REVIEW PRIORITY', calls[1][1])
        self.assertIn('J10',calls[1][1])
        self.assertEqual(calls[1][2],'gemini-argon')
        self.assertEqual(self.chief(),'gemini')

    def test_generic_failure_of_the_elected_chief_also_yields_in_the_same_run(self):
        calls=[]
        def run(agent,prompt,cap,model):
            calls.append(agent)
            return (2,'unexpected CLI failure') if agent=='codex' else (0,'done')
        with mock.patch.object(cr,'run_cli',side_effect=run), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual(calls,['codex','gemini'])

    def test_a_specialist_worker_does_not_receive_chief_authority(self):
        self.queue([{'id':'J10','title':'Independent Cursor opinion','status':'open','needs':'any','for':'cursor','history':[]}])
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda agent,prompt,cap,model: (calls.append((agent,prompt)) or (0,'done'))):
            cr.cmd_run(T0)
        self.assertEqual(calls[0][0],'cursor')
        self.assertIn('You are a WORKER, not the elected Chief',calls[0][1])
        self.assertNotIn('You are the ELECTED ACTING CHIEF',calls[0][1])

    def test_unready_addressed_work_cannot_displace_a_ready_chief_review(self):
        self.queue([{'id':'J1','status':'blocked','needs':'any','result':'wait for input'},
                    {'id':'J2','status':'open','needs':'any','for':'gemini','after':'J1'},
                    {'id':'J3','status':'blocked','needs':'any','title':'Review result','result':'parked for Chief: ready'}])
        self.assertEqual(cr.addressed_to('gemini'),[])
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda agent,prompt,cap,model:(calls.append((agent,prompt)) or (0,'done'))), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual(calls[0][0],'codex')
        self.assertIn('CHIEF REVIEW PRIORITY: before taking an ordinary job, review J3',calls[0][1])

    def test_date_credit_and_ben_holds_are_not_reopened_as_reviews(self):
        self.queue([{'id':'J1','status':'blocked','needs':'any','result':'parked for Chief: waits for long public; reopen when public'},
                    {'id':'J2','status':'blocked','needs':'any','result':'parked for Chief: wait for credit reset'},
                    {'id':'J3','status':'blocked','needs':'ben','result':'parked for Chief: sign in'},
                    {'id':'J4','status':'blocked','needs':'any','awaits_ben':{'version':'v1'},'result':'parked for Chief: watch'},
                    {'id':'J5','status':'blocked','needs':'any','result':'parked for Chief: audio gate FAIL; decide correction'}])
        self.assertEqual([j['id'] for j in cr.pending_chief_reviews(T0)],['J5'])

    def test_only_elected_chief_can_claim_role_jobs_and_dependencies_still_hold(self):
        j={'id':'J1','title':'Merge reviewed change','kind':'chief','status':'open','needs':'cloud','for':'chief','history':[]}
        data={'jobs':[j]}
        self.assertTrue(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'codex'))
        self.assertFalse(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'cursor'))
        self.assertFalse(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'gemini'))
        cr.mark_down('codex','usage limit',None,T0)
        self.assertTrue(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'gemini'))
        j['needs']='ben'
        self.assertFalse(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'gemini'))
        j.update(needs='cloud',after='J0')
        data['jobs'].append({'id':'J0','status':'blocked'})
        self.assertFalse(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'gemini'))
        data['jobs'][-1]['status']='done'
        self.assertTrue(jobs.claimable(data,j,jobs.MINI_NEEDS,T0,'gemini'))

    def test_a_claimed_chief_job_hands_to_gemini_without_waiting_for_its_eta(self):
        j={'id':'J1','title':'Review','kind':'chief','status':'claimed','needs':'cloud','for':'chief','by':'codex',
           'history':[],'eta':'2026-10-07T14:00Z'}
        cr.mark_down('codex','usage limit',None,T0)
        jobs.do_reroute(j,'relay','gemini','gemini-argon','Chief failover',T0)
        self.assertEqual((j['status'],j['for']),('open','gemini'))
        self.assertTrue(jobs.claimable({'jobs':[j]},j,jobs.MINI_NEEDS,T0,'gemini'))
        with self.assertRaises(ValueError):jobs.do_reroute(j,'relay','cursor','','not Chief',T0)

    def test_status_does_not_call_gemini_worker_only(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out):cr.cmd_status(T0)
        self.assertIn('gemini',out.getvalue())
        self.assertNotIn('never Chief',out.getvalue())
        self.assertIn('Chief fallback and facts checker',out.getvalue())

    def test_fresh_relay_status_beats_old_expired_usage_and_names_gemini(self):
        p=self.tmp/'board-chief';p.mkdir()
        (p/'chain.json').write_text(json.dumps({'at':cr.iso(T0),'rows':[{'agent':'codex','up':True,'why':'ready'}]}))
        (p/'runs.jsonl').write_text(json.dumps({'at':cr.iso(T0-120*MIN),'worker':'codex','out_of_usage':True})+'\n')
        (p/'current.json').write_text(json.dumps({'agent':'gemini','since':cr.iso(T0)}))
        result=bp.models_status(T0,state=p,flags_file=self.tmp/'absent.json')
        self.assertEqual(next(m for m in result['models'] if m['id']=='codex')['status'],'green')
        self.assertEqual(result['chief']['name'],'Gemini')
        self.assertEqual(result['chiefChain'][0]['name'],'Codex')


class AutomaticChiefDuties(ChiefTestCase):
    def test_recent_worker_activity_cannot_postpone_chief_work(self):
        cr.seen('codex', T0)
        self.queue([{'id':'J1','status':'blocked','needs':'any','title':'Approved upload',
                     'result':'parked for Chief: audio gate FAIL; decide correction'}])
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda a,p,c,m:(calls.append(p) or (0,'done'))), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertIn('review J1',calls[0])
        run=json.loads(cr.d('runs.jsonl').read_text().splitlines()[0])
        self.assertEqual(run['job'],'J1')

    def test_deadline_then_age_not_job_id_and_process_all_in_one_run(self):
        self.queue([{'id':'J1','status':'blocked','needs':'any','title':'Later',
                     'result':'parked for Chief: review','approved_from':{'airs':'2026-12-01T11:30Z'}},
                    {'id':'J9','status':'blocked','needs':'any','title':'Soon',
                     'result':'parked for Chief: review','approved_from':{'airs':'2026-10-08T11:30Z'}}])
        self.assertEqual([j['id'] for j in cr.pending_chief_reviews(T0)],['J9','J1'])
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda a,p,c,m:(calls.append(p) or (0,'done'))), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual(len(calls),2)
        self.assertIn('review J9',calls[0]);self.assertIn('review J1',calls[1])

    def test_per_job_retry_changed_evidence_and_successor(self):
        j={'id':'J1','status':'blocked','result':'parked for Chief: gate FAIL'}
        cr.record_chief_attempt(j,'codex',T0)
        self.assertEqual(cr.due_chief_reviews([j],'codex',T0+MIN),[])
        self.assertEqual(cr.due_chief_reviews([j],'codex',T0+11*MIN),[j])
        self.assertEqual(cr.due_chief_reviews([j],'gemini',T0+MIN),[j])
        changed={**j,'result':'parked for Chief: corrected evidence ready'}
        self.assertEqual(cr.due_chief_reviews([changed],'codex',T0+MIN),[changed])

    def test_open_role_work_respects_dependencies_ben_and_targeted_claim(self):
        rows=[{'id':'J1','status':'blocked','needs':'any','result':'input missing'},
              {'id':'J2','status':'open','needs':'cloud','kind':'chief','after':'J1'},
              {'id':'J3','status':'open','needs':'ben','kind':'chief'},
              {'id':'J4','status':'open','needs':'cloud','kind':'chief','history':[]},
              {'id':'J5','status':'open','needs':'any','for':'chief','history':[]}]
        self.queue(rows)
        self.assertEqual([j['id'] for j in cr.pending_chief_reviews(T0)],['J4','J5'])
        data={'jobs':rows}
        self.assertEqual(jobs.do_next(data,'codex',jobs.MINI_NEEDS,T0,job_id='J4')['id'],'J4')
        self.assertIsNone(jobs.do_next(data,'codex',jobs.MINI_NEEDS,T0,job_id='J5'))
        self.assertIsNone(jobs.do_next(data,'cursor',jobs.MINI_NEEDS,T0,job_id='J3'))
        rows[3].update(status='done')
        self.assertEqual(jobs.do_next(data,'codex',jobs.MINI_NEEDS,T0,job_id='J5')['id'],'J5')
        rows[3].update(status='open',awaits_ben={'version':'v1'})
        self.assertFalse(jobs.claimable(data,rows[3],jobs.MINI_NEEDS,T0,'codex'))
        rows[3].pop('awaits_ben');rows[3]['after']='MISSING'
        self.assertFalse(jobs.claimable(data,rows[3],jobs.MINI_NEEDS,T0,'codex'))

    def test_cloud_delivery_retries_without_spam_and_detects_no_progress(self):
        j={'id':'J1','status':'blocked','result':'parked for Chief: review'}
        with mock.patch.object(cr,'notify',return_value=True) as send:
            cr.publish_chief_inbox([j],'chief',T0)
            cr.publish_chief_inbox([j],'chief',T0+MIN)
            self.assertEqual(send.call_count,1)
            cr.publish_chief_inbox([j],'chief',T0+11*MIN)
            self.assertEqual(send.call_count,2)
        self.assertTrue(cr.chief_delivery_overdue('chief',T0+31*MIN))
        self.queue([{'id':'J2','status':'claimed','needs':'cloud','by':'chief','eta':cr.iso(T0+60*MIN)}])
        self.assertFalse(cr.chief_delivery_overdue('chief',T0+31*MIN))
        changed={**j,'result':'parked for Chief: new evidence'}
        with mock.patch.object(cr,'notify',return_value=True):cr.publish_chief_inbox([changed],'chief',T0+32*MIN)
        self.assertFalse(cr.chief_delivery_overdue('chief',T0+33*MIN))

    def test_a_cloud_chief_that_is_clearing_duties_is_not_benched_for_one_it_cannot_settle(self):
        """9-10 Nov 2026: Claude's hourly Chief cleared most of its inbox each run, but one duty it could not settle
        yet (waiting on another machine) passed the window and the relay benched it, every night."""
        stuck = {'id': 'J1', 'status': 'blocked', 'result': 'parked for Chief: needs a listen'}
        other = {'id': 'J2', 'status': 'blocked', 'result': 'parked for Chief: review'}
        with mock.patch.object(cr, 'notify', return_value=True):
            cr.publish_chief_inbox([stuck, other], 'claude', T0)
            self.assertFalse(cr.chief_delivery_overdue('claude', T0 + 149 * MIN))
            cr.publish_chief_inbox([stuck], 'claude', T0 + 60 * MIN)            # J2 settled at the hourly run
            self.assertFalse(cr.chief_delivery_overdue('claude', T0 + 151 * MIN))  # J1 is old, but the inbox moved
            cr.publish_chief_inbox([stuck], 'claude', T0 + 120 * MIN)           # nothing moved since
            self.assertFalse(cr.chief_delivery_overdue('claude', T0 + 209 * MIN))
            self.assertTrue(cr.chief_delivery_overdue('claude', T0 + 211 * MIN))  # 150 min with no movement at all

    def test_an_untouched_cloud_inbox_still_benches_claude_after_two_runs(self):
        j = {'id': 'J1', 'status': 'blocked', 'result': 'parked for Chief: decision'}
        with mock.patch.object(cr, 'notify', return_value=True):
            cr.publish_chief_inbox([j], 'claude', T0)
            cr.publish_chief_inbox([j], 'claude', T0 + 100 * MIN)
        self.assertFalse(cr.chief_delivery_overdue('claude', T0 + 149 * MIN))
        self.assertTrue(cr.chief_delivery_overdue('claude', T0 + 151 * MIN))

    def test_cloud_chief_with_ignored_inbox_yields_to_available_successor(self):
        j={'id':'J1','status':'blocked','needs':'any','result':'parked for Chief: decision'}
        self.queue([j]);cr.seen('chief',T0)
        with mock.patch.object(cr,'notify',return_value=True):cr.publish_chief_inbox([j],'chief',T0-31*MIN)
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda a,p,c,m:(calls.append((a,p)) or (0,'done'))), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual(calls[0][0],'codex')
        self.assertIn('review J1',calls[0][1])


class DelegatedChief(ChiefTestCase):
    """J3966 (Ben, 27 Nov 2026: "Nothing running"): Claude is elected but is a cloud session that never claims a Mini
    job, so the first agent below it in the chain that is up on the Mini takes Mini Chief jobs as delegated Chief."""

    def mini_job(self, **extra):
        return dict({'id': 'J1', 'title': 'Close 034 packaging', 'kind': 'chief', 'status': 'open', 'needs': 'mini',
                     'history': []}, **extra)

    def test_claude_up_codex_claims_a_mini_chief_job_and_gemini_cannot_while_codex_is_up(self):
        self.beat(T0 - 5 * MIN)
        self.assertEqual(self.chief(), 'claude')
        j = self.mini_job()
        data = {'jobs': [j]}
        self.assertTrue(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'codex'))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'gemini'))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'cursor'))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'claudecode'))  # a worker, not in the chain
        self.assertEqual(cr.delegated_from('codex', T0, j), 'claude')
        self.assertTrue(cr.elected_for('codex', T0, j))
        self.assertFalse(cr.is_elected_chief('codex', T0))  # authority for that job only, not the role
        self.assertTrue(jobs.can_any_mini_claim(data, j, T0))
        jobs.do_next(data, 'codex', jobs.MINI_NEEDS, T0, job_id='J1')
        self.assertEqual((j['status'], j['by']), ('claimed', 'codex'))
        self.assertIn('delegated_from: claude', j['history'][-1]['what'])
        jobs.require_chief(j, 'codex', T0)  # may complete it
        with self.assertRaises(ValueError):
            jobs.require_chief(j, 'gemini', T0)

    def test_codex_down_gemini_is_the_delegate(self):
        self.beat(T0 - 5 * MIN)
        cr.mark_down('codex', 'usage limit', T0 + 60 * MIN, T0)
        j = self.mini_job(needs='gemini')
        data = {'jobs': [j]}
        self.assertTrue(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'gemini'))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'codex'))
        self.assertEqual(cr.delegated_from('gemini', T0, j), 'claude')

    def test_a_cloud_or_any_chief_job_stays_claudes(self):
        self.beat(T0 - 5 * MIN)
        for needs in ('cloud', 'any'):
            j = self.mini_job(needs=needs)
            self.assertFalse(jobs.claimable({'jobs': [j]}, j, jobs.MINI_NEEDS, T0, 'codex'), needs)
            self.assertEqual(cr.delegated_from('codex', T0, j), '')
            self.assertTrue(cr.elected_for('claude', T0, j))

    def test_a_ben_gate_or_an_ordinary_job_gets_no_delegate(self):
        self.beat(T0 - 5 * MIN)
        self.assertEqual(cr.delegated_from('codex', T0, self.mini_job(needs='ben')), '')
        self.assertEqual(cr.delegated_from('codex', T0, self.mini_job(kind='assembly')), '')
        j = self.mini_job(awaits_ben={'version': 'v1'})
        self.assertFalse(jobs.claimable({'jobs': [j]}, j, jobs.MINI_NEEDS, T0, 'codex'))  # Ben's watch gate holds

    def test_claude_out_nothing_changes_codex_is_simply_elected(self):
        self.beat(T0 - 200 * MIN)
        self.assertEqual(self.chief(), 'codex')
        j = self.mini_job()
        data = {'jobs': [j]}
        self.assertEqual(cr.delegated_from('codex', T0, j), '')
        self.assertTrue(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'codex'))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'gemini'))
        jobs.do_next(data, 'codex', jobs.MINI_NEEDS, T0, job_id='J1')
        self.assertNotIn('delegated_from', j['history'][-1]['what'])

    def test_hos_chain_order_is_respected(self):
        self.beat(T0 - 5 * MIN)
        os.environ['CHIEF_CHAIN_' + cr.channels.label('hos')] = 'claude,gemini,codex,chief'
        j = self.mini_job(repo='hos')
        data = {'jobs': [j]}
        self.assertEqual(cr.acting(T0, 'hos')[1], 'claude')
        self.assertTrue(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'gemini'))
        self.assertFalse(jobs.claimable(data, j, jobs.MINI_NEEDS, T0, 'codex'))
        home = self.mini_job(id='J2')
        self.assertTrue(jobs.claimable({'jobs': [home]}, home, jobs.MINI_NEEDS, T0, 'codex'))  # home chain unchanged

    def test_the_overrides_end_date_still_applies(self):
        # Ben's override names Claude from outside a chain without it: delegation lasts only while the override holds.
        os.environ['CHIEF_CHAIN'] = 'codex,gemini,chief'
        self.beat(T0 - 5 * MIN)
        cr.mark_down('codex', 'usage limit', T0 + 600 * MIN, T0)
        (cr.STUDIO / 'scripts').mkdir(parents=True, exist_ok=True)
        until = T0 + 60 * MIN
        cr.write_json(cr.STUDIO / 'scripts' / 'chief_override.json', {'agent': 'claude', 'until': cr.iso(until)})
        j = self.mini_job()
        self.assertEqual(cr.acting(T0)[1], 'claude')
        self.assertEqual(cr.delegated_from('gemini', T0, j), 'claude')
        later = until + MIN
        self.assertEqual(cr.acting(later)[1], 'gemini')
        self.assertEqual(cr.delegated_from('gemini', later, j), '')
        self.assertTrue(cr.elected_for('gemini', later, j))  # elected in its own right once the override ends

class StaleChiefDispatch(ChiefTestCase):
    def test_stale_open_chief_job_wakes_independent_delegate_with_scoped_authority(self):
        j = {'id':'J41460', 'title':'Review code', 'kind':'chief', 'needs':'mini', 'status':'open',
             'created_at':cr.iso(T0-61*MIN), 'history':[]}
        self.queue([j])
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda a,p,c,m:(calls.append((a,p)) or (0,'done'))), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual(calls[0][0], 'claudecode')
        self.assertIn('J41460 ONLY', calls[0][1])
        self.assertIn('claim only J41460', calls[0][1])

    def test_stale_parked_review_wakes_delegate_as_review_not_worker_job(self):
        j = {'id':'J41461', 'title':'Review code', 'kind':'assembly', 'needs':'mini', 'status':'blocked',
             'result':'parked for Chief: merge', 'history':[{'at':cr.iso(T0-61*MIN),'by':'codex','what':'blocked: parked for Chief'}]}
        self.queue([j])
        calls=[]
        with mock.patch.object(cr,'run_cli',side_effect=lambda a,p,c,m:(calls.append((a,p)) or (0,'done'))), mock.patch.object(cr,'reroute_work',return_value=[]):
            cr.cmd_run(T0)
        self.assertEqual(calls[0][0], 'claudecode')
        self.assertIn('CHIEF REVIEW PRIORITY', calls[0][1])
        self.assertIn('J41461 ONLY', calls[0][1])
        self.assertEqual(sum('CHIEF REVIEW PRIORITY' in p for _,p in calls), 1)
