"""Offline persistence tests: no generation, Scribe, login or provider traffic."""
import contextlib
import io
import json
import pathlib
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts'))
import vo_take
import ai_spend


class Reconciliation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = pathlib.Path(self.tmp.name)
        self.voice = self.out / 'voice.jsonl'
        self.spend = self.out / 'spend.jsonl'
        self.real_speak = vo_take.speak
        self.patchers = [patch.object(vo_take, 'LEDGER', self.voice),
                         patch.object(ai_spend, 'LEDGER', self.spend),
                         patch.dict(sys.modules, {'el_auth': types.SimpleNamespace(load_token=lambda **kw: ('test', 'test')),
                                                  'el_client': types.SimpleNamespace(request=self.request)}),
                         patch.object(vo_take, 'speak', side_effect=AssertionError('TTS forbidden')),
                         patch.object(vo_take, 'scribe', side_effect=AssertionError('Scribe forbidden')),
                         patch.object(vo_take, 'ff', side_effect=AssertionError('audio work forbidden'))]
        for p in self.patchers:
            p.start()
            self.addCleanup(p.stop)
        self.pending = True
        self.gets = []
        self.fail_export = False
        self.addCleanup(patch.stopall)
        patch.object(vo_take.subprocess, 'run', side_effect=self.export).start()
        patch.object(vo_take.time, 'sleep').start()

    def request(self, method, path, *args, **kw):
        self.assertEqual(method, 'GET')
        self.assertEqual(path, '/v1/history/new')
        self.gets.append(path)
        data = {'history_item_id': 'new', 'request_id': 'request-new', 'model_id': vo_take.MODEL_ID,
                'settings': {'speed': .98}}
        if not self.pending:
            data.update(character_count_change_from=1000, character_count_change_to=1044)
        return 200, json.dumps(data).encode(), {}

    def export(self, args, **kw):
        self.assertTrue(kw['check'])
        self.assertEqual(args[2], 'spend')
        if self.fail_export and '--corrects' in args:
            raise subprocess.CalledProcessError(1, args)
        self.assertEqual(ai_spend.main(args[2:]), 0)
        return subprocess.CompletedProcess(args, 0)

    def seed(self, *, mixed=False, legacy=False):
        new = {'history_item_id': 'new', 'request_id': 'request-new',
               'history_model_id': vo_take.MODEL_ID, 'history_char_delta': None,
               'settings_sent': {'speed': .98}, 'text_sha256': 'new-text'}
        cached = {'history_item_id': 'cached', 'history_model_id': vo_take.MODEL_ID,
                  'history_char_delta': 23, 'text_sha256': 'cached-text'}
        calls = [cached, new] if mixed else [new]
        billing = {'billed_credits': None, 'spend_credits': 100, 'settled': False,
                   'submitted_chars': 100, 'basis': 'provisional_characters'}
        event = {'stem': 'take', 'at': '2026-11-30T23:00:00Z', 'chars': 150 if mixed else 100,
                 'billing': billing, 'api_calls': calls, 'chapter_count': len(calls), 'film': 'WW2:099'}
        if not legacy:
            event['new_api_calls'] = [new]
            event['id'] = vo_take.billing_identity(event)
        self.voice.write_text(json.dumps(event) + '\n')
        take = {**event, 'made_at': event['at'], 'chapters': [
            {'history_item_id': c['history_item_id']} for c in calls]}
        if not legacy:
            take['billing_event_id'] = event['id']
        vo_take.write_json(self.out / 'take_TAKE.json', take)
        parts = self.out / 'parts' / 'take'
        parts.mkdir(parents=True)
        for i, call in enumerate(calls):
            vo_take.write_json(parts / f'ch{i:02d}_CALL.json', call)
        if legacy:
            ai_spend.append({'at': event['at'], 'kind': 'spend', 'pool': 'elevenlabs',
                             'amount': 100, 'film': 'WW2:099', 'what': 'legacy provisional', 'by': 'vo_take'}, False)
        else:
            vo_take.log_billing_spend(100, event)
        return event

    def invoke(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return vo_take.main(['--reconcile-billing', '--out', str(self.out), '--stem', 'take'])

    def rows(self, path):
        return [json.loads(line) for line in path.read_text().splitlines()]

    def test_pending_then_settled_separate_invocations_and_repeated(self):
        self.seed()
        original = self.voice.read_text()
        self.assertEqual(self.invoke(), 0)
        self.assertEqual(self.voice.read_text(), original)
        self.assertEqual(len(self.rows(self.spend)), 1)
        self.pending = False
        self.assertEqual(self.invoke(), 0)
        saved_voice, saved_spend = self.voice.read_bytes(), self.spend.read_bytes()
        gets = len(self.gets)
        self.assertEqual(self.invoke(), 0)
        self.assertEqual(len(self.gets), gets)  # durable settled history needs no new GET
        self.assertEqual((self.voice.read_bytes(), self.spend.read_bytes()), (saved_voice, saved_spend))
        self.assertTrue(self.voice.read_text().startswith(original))
        correction = self.rows(self.voice)[1]
        self.assertEqual(correction['spend_delta'], -56)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        take = json.loads((self.out / 'take_TAKE.json').read_text())
        chapter = json.loads((self.out / 'parts/take/ch00_CALL.json').read_text())
        self.assertEqual(take['billing']['billed_credits'], 44)
        self.assertEqual(chapter['history_char_delta'], 44)
        self.assertEqual(chapter['applied_settings'], {'speed': .98})
        self.assertEqual(vo_take.estimate_credits(100)['samples'], 1)
        # Correction belongs to original month, with observation time retained separately.
        self.assertEqual(correction['at'], '2026-11-30T23:00:00Z')
        self.assertIn('observed_at', correction)
        doc = ai_spend.build_doc(self.rows(self.spend), plans={})
        self.assertEqual(doc['monthly']['2026-11']['elevenlabs']['logged'], 44)

    def test_mixed_cached_new_only_corrects_new_requests(self):
        self.seed(mixed=True)
        self.pending = False
        cached = (self.out / 'parts/take/ch00_CALL.json').read_bytes()
        self.invoke()
        self.assertEqual(self.gets, ['/v1/history/new'])
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        self.assertEqual((self.out / 'parts/take/ch00_CALL.json').read_bytes(), cached)
        self.assertEqual(vo_take.estimate_credits(100)['median_credits_per_char'], .44)

    def test_crash_between_ledgers_replays_export_without_duplicate(self):
        self.seed()
        self.pending = False
        self.fail_export = True
        with self.assertRaises(subprocess.CalledProcessError):
            self.invoke()
        self.assertEqual(len(self.rows(self.voice)), 2)
        self.assertEqual(len(self.rows(self.spend)), 1)
        gets = len(self.gets)
        self.fail_export = False
        self.invoke()
        self.invoke()
        self.assertEqual(len(self.gets), gets)
        self.assertEqual(len(self.rows(self.voice)), 2)
        self.assertEqual(len(self.rows(self.spend)), 2)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)

    def test_legacy_all_new_migrates_without_recounting_baseline(self):
        self.seed(legacy=True)
        self.pending = False
        self.invoke()
        self.invoke()
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        self.assertEqual(len(self.rows(self.spend)), 2)

    def test_legacy_mixed_allocation_is_not_guessed(self):
        self.seed(legacy=True, mixed=True)
        self.pending = False
        with self.assertRaisesRegex(ValueError, 'cannot guess'):
            self.invoke()
        self.assertEqual(self.gets, [])
        self.assertEqual(len(self.rows(self.spend)), 1)

    def test_original_event_remains_reconcilable_after_cached_retry(self):
        original = self.seed()
        path = self.out / 'take_TAKE.json'
        take = json.loads(path.read_text())
        # A subsequent all-cached invocation has zero new spend and a new event.
        take.update(at='2026-12-01T01:00:00Z', new_api_calls=[])
        take['billing'] = {'settled': True, 'spend_credits': 0, 'billed_credits': 0, 'submitted_chars': 0}
        take['billing_event_id'] = vo_take.billing_identity(take)
        vo_take.write_json(path, take)
        self.pending = False
        with contextlib.redirect_stdout(io.StringIO()):
            vo_take.main(['--reconcile-billing', '--out', str(self.out), '--stem', 'take',
                          '--billing-event', original['id']])
        result = json.loads(path.read_text())
        self.assertEqual(result['billing']['spend_credits'], 0)
        self.assertEqual(result['billing_reconciliations'][original['id']]['billed_credits'], 44)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)

    def test_generation_records_only_new_chapters_then_later_settles(self):
        parts = self.out / 'parts/take'
        parts.mkdir(parents=True)
        settings = vo_take.LEGACY_VOICE_SETTINGS
        (parts / 'ch00.mp3').write_bytes(b'x' * 10001)
        cached = {'history_item_id': 'cached', 'history_model_id': vo_take.MODEL_ID,
                  'history_char_delta': 2, 'settings_sent': settings,
                  'text_sha256': vo_take.hashlib.sha256(b'Hello').hexdigest()}
        vo_take.write_json(parts / 'ch00_CALL.json', cached)
        script = self.out / 'script.md'
        script.write_text('Hello\n\n[CHAPTER CARD: Next]\n\nWorld')
        def speak(token, mode, text, dest, voice_settings):
            self.assertEqual(text, 'World')
            dest.write_bytes(b'x' * 10001)
            return {'history_item_id': 'new', 'request_id': 'request-new', 'settings_sent': settings,
                    'history_char_delta': None}
        def ff(*args, **kwargs):
            pathlib.Path(args[-1]).write_bytes(b'audio')
        with patch.object(vo_take, 'speak', side_effect=speak) as tts, \
             patch.object(vo_take, 'ff', side_effect=ff), \
             patch.object(vo_take, 'scribe', return_value='Hello World'), \
             patch.object(vo_take, 'duration', return_value=1), \
             patch.object(vo_take, 'loudness', return_value={'lufs_integrated': -20}), \
             patch.object(vo_take, 'credits', return_value={'remaining': 20000, 'used': 0, 'limit': 20000}), \
             contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(vo_take.main(['--script', str(script), '--out', str(self.out),
                                          '--stem', 'take', '--order', 'test', '--voice-preset', 'legacy',
                                          '--floor', '10000']), 0)
        self.assertEqual(tts.call_count, 1)
        event = self.rows(self.voice)[0]
        self.assertEqual([c['history_item_id'] for c in event['new_api_calls']], ['new'])
        self.assertEqual(event['billing']['submitted_chars'], 5)
        self.assertEqual(event['billing']['spend_credits'], 5)
        self.pending = False
        self.invoke()
        self.invoke()
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        self.assertEqual(self.rows(self.voice)[1]['spend_delta'], 39)

    def test_reserve_stops_generation_before_any_new_request(self):
        with patch.object(vo_take, 'credits', return_value={'remaining': 10099, 'used': 0}), \
             contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(vo_take.main(['--text', 'x' * 100, '--out', str(self.out), '--stem', 'take',
                                          '--order', 'test', '--floor', '10000']), 3)
        self.assertFalse(self.voice.exists())
        self.assertFalse(self.spend.exists())
        self.assertEqual(self.gets, [])

    def test_unrelated_sparse_rows_and_null_calls_do_not_break_reconciliation(self):
        self.seed()
        with self.voice.open('a') as f:
            for row in ({'at': 'old', 'kind': 'audit'}, {'stem': 'other', 'at': 'old', 'api_calls': None}):
                f.write(json.dumps(row) + '\n')
        self.pending = False
        self.assertEqual(self.invoke(), 0)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)

    def test_recovery_retries_interrupted_shared_export_once(self):
        parts = self.out / 'parts/take'
        parts.mkdir(parents=True)
        allocation = {'id': 'orphan', 'stem': 'take', 'at': '2026-11-30T23:00:00Z', 'film': ''}
        call = {'history_item_id': 'new', 'history_model_id': vo_take.MODEL_ID,
                'history_char_delta': 2, 'submitted_chars': 5, 'billing_allocation': allocation}
        vo_take.write_json(parts / 'ch00_CALL.json', call)
        with patch.object(vo_take, 'log_billing_spend', side_effect=RuntimeError('export interrupted')):
            with self.assertRaisesRegex(RuntimeError, 'export interrupted'):
                vo_take.recover_call_billing(parts, 'take')
        self.assertEqual(len(self.rows(self.voice)), 1)
        with contextlib.redirect_stdout(io.StringIO()):
            vo_take.recover_call_billing(parts, 'take')
            vo_take.recover_call_billing(parts, 'take')
        self.assertEqual(len(self.rows(self.voice)), 1)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 2)

    def test_matching_null_allocation_fails_closed(self):
        self.seed()
        event = self.rows(self.voice)[0]
        event['new_api_calls'] = None
        self.voice.write_text(json.dumps(event) + '\n')
        with self.assertRaisesRegex(ValueError, 'malformed request allocation'):
            self.invoke()
        self.assertEqual(self.gets, [])

    def test_provider_identity_mismatches_are_rejected(self):
        self.seed()
        for field, value in [('history_item_id', 'WRONG'), ('request_id', 'WRONG')]:
            with self.subTest(field=field):
                original = (self.out / 'parts/take/ch00_CALL.json').read_bytes()
                data = {'history_item_id': 'new', 'request_id': 'request-new',
                        'model_id': vo_take.MODEL_ID, 'character_count_change_from': 0,
                        'character_count_change_to': 44, field: value}
                with patch('el_client.request', return_value=(200, json.dumps(data).encode(), {})):
                    with self.assertRaisesRegex(ValueError, 'identity mismatch'):
                        self.invoke()
                self.assertEqual((self.out / 'parts/take/ch00_CALL.json').read_bytes(), original)
                self.assertEqual(len(self.rows(self.voice)), 1)

    def test_provider_errors_preserve_good_receipts_and_are_actionable(self):
        self.seed()
        receipt = self.out / 'parts/take/ch00_CALL.json'
        call = json.loads(receipt.read_text())
        call.update(history_model_id=vo_take.MODEL_ID, applied_settings={'speed': .98},
                    history_record={'model_id': vo_take.MODEL_ID, 'settings': {'speed': .98}})
        vo_take.write_json(receipt, call)
        for status in (401, 403, 429, 500):
            with self.subTest(status=status), patch('el_client.request', return_value=(status, b'{}', {})):
                before = receipt.read_bytes()
                with self.assertRaisesRegex(RuntimeError, f'HTTP {status}'):
                    self.invoke()
                self.assertEqual(receipt.read_bytes(), before)
                self.assertEqual(len(self.rows(self.voice)), 1)

    def test_not_yet_visible_history_preserves_metadata_and_stays_pending(self):
        self.seed()
        for status in (400, 404):
            call = {'history_item_id': 'new', 'history_model_id': vo_take.MODEL_ID,
                    'applied_settings': {'speed': .98}, 'history_record': {'model_id': vo_take.MODEL_ID}}
            before = json.loads(json.dumps(call))
            with self.subTest(status=status), patch('el_client.request', return_value=(status, b'{}', {})):
                vo_take.refresh_call(call, 'test', 'test')
                self.assertEqual(call, before)
                self.assertEqual(self.invoke(), 0)
                self.assertEqual(len(self.rows(self.voice)), 1)

    def test_interrupted_paid_call_recovered_once_with_original_date(self):
        attempts = []
        failed = False
        def speak(token, mode, text, dest, voice_settings):
            attempts.append(text)
            dest.write_bytes(b'x' * 10001)
            return {'history_item_id': 'new', 'request_id': 'request-new',
                    'settings_sent': voice_settings, 'history_char_delta': None}
        def ff(*args, **kwargs):
            nonlocal failed
            if args[0] == '-i' and not failed:
                failed = True
                raise RuntimeError('interrupted after saved CALL')
            pathlib.Path(args[-1]).write_bytes(b'audio')
        args = ['--text', 'Hello', '--out', str(self.out), '--stem', 'take',
                '--order', 'test', '--voice-preset', 'legacy']
        with patch.object(vo_take, 'speak', side_effect=speak), \
             patch.object(vo_take, 'ff', side_effect=ff), \
             patch.object(vo_take, 'scribe', return_value='Hello'), \
             patch.object(vo_take, 'duration', return_value=1), \
             patch.object(vo_take, 'loudness', return_value={'lufs_integrated': -20}), \
             patch.object(vo_take, 'credits', return_value={'remaining': 20000, 'used': 0}), \
             contextlib.redirect_stdout(io.StringIO()):
            with patch.object(vo_take.time, 'strftime', return_value='2026-11-30T23:00:00Z'):
                with self.assertRaisesRegex(RuntimeError, 'saved CALL'):
                    vo_take.main(args)
            call = json.loads((self.out / 'parts/take/ch00_CALL.json').read_text())
            original_id = call['billing_allocation']['id']
            self.assertFalse(self.voice.exists())
            self.assertEqual(vo_take.main(args), 0)
            self.assertEqual(vo_take.main(args + ['--retake', 'test']), 0)
        self.assertEqual(attempts, ['Hello'])
        originals = [r for r in self.rows(self.voice) if r['id'] == original_id]
        self.assertEqual(len(originals), 1)
        self.assertEqual(originals[0]['at'], '2026-11-30T23:00:00Z')
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 5)
        self.pending = False
        for _ in range(2):
            with contextlib.redirect_stdout(io.StringIO()):
                vo_take.main(['--reconcile-billing', '--out', str(self.out), '--stem', 'take',
                              '--billing-event', original_id])
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        # Re-exporting the original allocation after settlement does not count it twice.
        with contextlib.redirect_stdout(io.StringIO()):
            vo_take.recover_call_billing(self.out / 'parts/take', 'take')
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)

    def test_mixed_accounted_orphaned_calls_recover_idempotently(self):
        parts = self.out / 'parts/take'
        parts.mkdir(parents=True)
        for i, cost in enumerate((2, 3)):
            allocation = {'id': f'event-{i}', 'stem': 'take', 'at': '2026-11-30T23:00:00Z', 'film': 'WW2:099'}
            call = {'history_item_id': f'paid-{i}', 'history_model_id': vo_take.MODEL_ID,
                    'history_char_delta': cost, 'submitted_chars': 10, 'billing_allocation': allocation}
            vo_take.write_json(parts / f'ch{i:02d}_CALL.json', call)
            if i == 0:
                with contextlib.redirect_stdout(io.StringIO()):
                    vo_take.recover_call_billing(parts, 'take')
        # First allocation is already in both ledgers; second is an orphan.
        for _ in range(3):
            with contextlib.redirect_stdout(io.StringIO()):
                vo_take.recover_call_billing(parts, 'take')
        self.assertEqual(len(self.rows(self.voice)), 2)
        self.assertEqual(len(self.rows(self.spend)), 2)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 5)
        self.assertTrue(all(r['at'] == '2026-11-30T23:00:00Z' for r in self.rows(self.voice)))

    def test_history_error_after_paid_response_keeps_recoverable_allocation(self):
        # Exercise the real speak persistence boundary with only POST/GET transport mocked.
        parts = self.out / 'parts/take'
        parts.mkdir(parents=True)
        receipt = parts / 'ch00_CALL.json'
        allocation = {'id': 'paid-before-get', 'stem': 'take', 'at': '2026-11-30T23:00:00Z', 'film': ''}
        vo_take.write_json(receipt, {'billing_allocation': allocation})
        def request(method, *args, **kw):
            return (200, b'x' * 10001, {'history-item-id': 'new', 'request-id': 'request-new'}) if method == 'POST' else (401, b'{}', {})
        with patch('el_client.request', side_effect=request), \
             patch.object(vo_take, 'speak', new=self.real_speak):
            with self.assertRaisesRegex(RuntimeError, 'HTTP 401'):
                vo_take.speak('test', 'test', 'Hello', parts / 'ch00.mp3')
        saved = json.loads(receipt.read_text())
        self.assertEqual(saved['billing_allocation'], allocation)
        self.assertEqual(saved['history_item_id'], 'new')
        with contextlib.redirect_stdout(io.StringIO()):
            vo_take.recover_call_billing(parts, 'take')
            vo_take.recover_call_billing(parts, 'take')
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 5)

    def test_conflicting_idempotency_identity_fails_closed(self):
        self.seed()
        row = self.rows(self.spend)[0]
        with self.assertRaises(ValueError):
            ai_spend.append({**row, 'amount': 50}, False, idempotent=True)
        self.assertEqual(len(self.rows(self.spend)), 1)


    # ---- J7364 FIX regressions ----
    def late_failure_run(self, fail_at):
        """Generate one chapter, then fail at a late boundary after final output exists."""
        def speak(token, mode, text, dest, voice_settings):
            dest.write_bytes(b'x' * 10001)
            return {'history_item_id': 'new', 'request_id': 'request-new',
                    'settings_sent': voice_settings, 'history_char_delta': None}
        def ff(*args, **kwargs):
            pathlib.Path(args[-1]).write_bytes(b'audio')
        def scribe(*a, **k):
            if fail_at == 'scribe':
                raise RuntimeError('late failure')
            return 'Hello'
        real_append = vo_take.append_billing
        def append(row):
            if fail_at == 'ledger':
                raise RuntimeError('late failure')
            return real_append(row)
        args = ['--text', 'Hello', '--out', str(self.out), '--stem', 'take',
                '--order', 'test', '--voice-preset', 'legacy']
        with patch.object(vo_take, 'speak', side_effect=speak), \
             patch.object(vo_take, 'ff', side_effect=ff), \
             patch.object(vo_take, 'scribe', side_effect=scribe), \
             patch.object(vo_take, 'append_billing', side_effect=append), \
             patch.object(vo_take, 'duration', return_value=1), \
             patch.object(vo_take, 'loudness', return_value={'lufs_integrated': -20}), \
             patch.object(vo_take, 'credits', return_value={'remaining': 20000, 'used': 0}), \
             patch.object(vo_take.time, 'strftime', return_value='2026-11-30T23:00:00Z'), \
             contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, 'late failure'):
                vo_take.main(args)
        self.assertTrue((self.out / 'take.wav').exists())
        return args, json.loads((self.out / 'parts/take/ch00_CALL.json').read_text())['billing_allocation']['id']

    def test_late_failure_recovers_without_retake_or_budget(self):
        args, original_id = self.late_failure_run('scribe')
        self.assertFalse(self.voice.exists())
        self.assertFalse((self.out / 'take_TAKE.json').exists())
        # Normal retry: output guard still refuses generation, but accounting is recovered.
        with patch.object(vo_take, 'credits', side_effect=AssertionError('no balance read')), \
             contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(vo_take.main(args), 2)
            self.assertEqual(vo_take.main(args), 2)
            self.assertEqual(vo_take.main(['--recover-billing', '--out', str(self.out), '--stem', 'take']), 0)
        self.assertEqual([r['id'] for r in self.rows(self.voice)], [original_id])
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 5)
        # No TAKE: reconciliation works from chapter receipts with the original event id.
        self.pending = False
        for _ in range(2):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(vo_take.main(['--reconcile-billing', '--out', str(self.out), '--stem', 'take',
                                               '--billing-event', original_id]), 0)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        self.assertFalse((self.out / 'take_TAKE.json').exists())

    def test_insufficient_balance_still_recovers_paid_calls(self):
        args, original_id = self.late_failure_run('scribe')
        with patch.object(vo_take, 'credits', return_value={'remaining': 0, 'used': 0}), \
             contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(vo_take.main(args + ['--retake', 'test']), 3)
        self.assertEqual([r['id'] for r in self.rows(self.voice)], [original_id])
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 5)

    def test_take_before_ledger_crash_recovers_and_reconciles(self):
        args, original_id = self.late_failure_run('ledger')
        take = json.loads((self.out / 'take_TAKE.json').read_text())
        self.assertEqual(take['billing_event_id'], original_id)
        self.assertFalse(self.voice.exists())
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(vo_take.main(args), 2)
        self.pending = False
        self.invoke()
        self.invoke()
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        self.assertEqual(json.loads((self.out / 'take_TAKE.json').read_text())['billing']['billed_credits'], 44)

    def settle_then_tamper(self, mutate):
        self.seed()
        self.pending = False
        self.invoke()
        rows = self.rows(self.voice)
        mutate(rows)
        self.voice.write_text(''.join(json.dumps(r) + '\n' for r in rows))
        spend = self.spend.read_bytes()
        with self.assertRaises(ValueError):
            self.invoke()
        self.assertEqual(self.spend.read_bytes(), spend)

    def test_saved_settlement_substituted_request_rejected(self):
        def mutate(rows):
            rows[1]['api_calls'][0]['history_item_id'] = 'other'
        self.settle_then_tamper(mutate)

    def test_saved_settlement_dropped_request_rejected(self):
        def mutate(rows):
            rows[1]['api_calls'] = []
        self.settle_then_tamper(mutate)

    def test_duplicate_settlements_rejected(self):
        def mutate(rows):
            rows.append({**rows[1], 'id': 'copy'})
        self.settle_then_tamper(mutate)

    def test_wrongly_typed_settlement_rejected(self):
        def mutate(rows):
            rows[1]['kind'] = 'spend'
        self.settle_then_tamper(mutate)

    def test_later_chapter_mismatch_leaves_earlier_receipts_unchanged(self):
        self.seed()
        # Two new requests; the second chapter receipt has been swapped.
        rows = self.rows(self.voice)
        second = {'history_item_id': 'new2', 'request_id': 'request-new2', 'history_model_id': vo_take.MODEL_ID,
                  'history_char_delta': 3}
        rows[0]['new_api_calls'].append(second)
        self.voice.write_text(json.dumps(rows[0]) + '\n')
        take = json.loads((self.out / 'take_TAKE.json').read_text())
        take['chapters'].append({'history_item_id': 'new2'})
        vo_take.write_json(self.out / 'take_TAKE.json', take)
        vo_take.write_json(self.out / 'parts/take/ch01_CALL.json', {**second, 'request_id': 'swapped'})
        first = (self.out / 'parts/take/ch00_CALL.json').read_bytes()
        self.pending = False
        with self.assertRaisesRegex(ValueError, 'request identity'):
            self.invoke()
        self.assertEqual((self.out / 'parts/take/ch00_CALL.json').read_bytes(), first)

    def test_empty_unsettled_requests_do_not_settle_to_zero(self):
        self.seed()
        rows = self.rows(self.voice)
        rows[0]['new_api_calls'] = []
        self.voice.write_text(json.dumps(rows[0]) + '\n')
        with self.assertRaisesRegex(ValueError, 'cannot settle'):
            self.invoke()
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 100)

    def reconcile_no_take(self, event_id):
        with contextlib.redirect_stdout(io.StringIO()):
            return vo_take.main(['--reconcile-billing', '--out', str(self.out), '--stem', 'take',
                                 '--billing-event', event_id])

    def test_no_take_sparse_receipts_use_their_own_paths(self):
        # Legacy cached ch00 has audio but no CALL; only ch01 was newly paid before a crash pre-TAKE.
        event = self.seed()
        parts = self.out / 'parts/take'
        (parts / 'ch00_CALL.json').rename(parts / 'ch01_CALL.json')
        (self.out / 'take_TAKE.json').unlink()
        self.assertEqual(self.reconcile_no_take(event['id']), 0)  # pending, no crash
        self.pending = False
        self.assertEqual(self.reconcile_no_take(event['id']), 0)
        self.assertEqual(self.reconcile_no_take(event['id']), 0)
        self.assertFalse((parts / 'ch00_CALL.json').exists())
        self.assertEqual(json.loads((parts / 'ch01_CALL.json').read_text())['history_char_delta'], 44)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)
        self.assertEqual(len(self.rows(self.voice)), 2)

    def test_no_take_three_digit_chapter_numbers_sort_numerically(self):
        event = self.seed()
        parts = self.out / 'parts/take'
        new = json.loads((parts / 'ch00_CALL.json').read_text())
        (parts / 'ch00_CALL.json').unlink()
        # Lexicographic order would put ch100 before ch11 and misalign the receipts.
        for n in (11, 100):
            vo_take.write_json(parts / f'ch{n:02d}_CALL.json',
                               {'history_item_id': f'cached{n}', 'history_char_delta': 5,
                                'history_model_id': vo_take.MODEL_ID})
        vo_take.write_json(parts / 'ch101_CALL.json', new)
        (self.out / 'take_TAKE.json').unlink()
        self.pending = False
        self.assertEqual(self.reconcile_no_take(event['id']), 0)
        self.assertEqual(json.loads((parts / 'ch101_CALL.json').read_text())['history_char_delta'], 44)
        self.assertEqual(sum(r['amount'] for r in self.rows(self.spend)), 44)

    def test_no_take_without_channel_never_builds_bare_film_key(self):
        base = pathlib.Path(self.tmp.name) / '02_Video-Projects' / '099_Test'
        base.mkdir(parents=True)
        self.out = base
        self.voice = base / 'voice.jsonl'
        patch.object(vo_take, 'LEDGER', self.voice).start()
        event = self.seed()
        rows = self.rows(self.voice)
        del rows[0]['film']
        self.voice.write_text(json.dumps(rows[0]) + '\n')
        self.spend.unlink()  # baseline export never happened; reconciliation replays it
        (self.out / 'take_TAKE.json').unlink()
        self.pending = False
        self.assertEqual(self.reconcile_no_take(event['id']), 0)
        settled = [r for r in self.rows(self.voice) if r.get('kind') == 'billing_reconciliation']
        self.assertEqual(len(settled), 1)
        self.assertEqual(settled[0]['film'], '')
        self.assertFalse(any(str(r.get('film', '')).startswith(':') for r in self.rows(self.spend)))

    def test_unsettled_saved_settlement_fails_closed_before_any_write(self):
        for bad in (None, -3, 'x'):
            with self.subTest(bad=bad):
                self.tearDown_reset()
                def mutate(rows):
                    rows[1]['api_calls'][0]['history_char_delta'] = bad
                self.tampered_settlement_unchanged(mutate, 'not fully settled')

    def test_wrong_model_saved_settlement_fails_closed(self):
        def mutate(rows):
            rows[1]['api_calls'][0]['history_model_id'] = 'other_model'
        self.tampered_settlement_unchanged(mutate, 'not fully settled')

    def test_conflicting_saved_settlement_leaves_receipts_and_ledgers_unchanged(self):
        cases = {'delta': lambda r: r[1]['api_calls'][0].__setitem__('history_char_delta', 999),
                 'spend_delta': lambda r: r[1].__setitem__('spend_delta', 7),
                 'film': lambda r: r[1].__setitem__('film', 'OWB:001'),
                 'at': lambda r: r[1].__setitem__('at', '2026-12-01T00:00:00Z'),
                 'billing': lambda r: r[1]['billing'].__setitem__('billed_credits', 1)}
        for name, mutate in cases.items():
            with self.subTest(case=name):
                self.tearDown_reset()
                self.tampered_settlement_unchanged(mutate, 'conflicts')

    def tearDown_reset(self):
        for f in (self.voice, self.spend, self.out / 'take_TAKE.json'):
            f.unlink(missing_ok=True)
        import shutil
        shutil.rmtree(self.out / 'parts', ignore_errors=True)

    def tampered_settlement_unchanged(self, mutate, message):
        self.seed()
        self.pending = False
        self.invoke()
        rows = self.rows(self.voice)
        mutate(rows)
        self.voice.write_text(''.join(json.dumps(r) + '\n' for r in rows))
        before = {p: p.read_bytes() for p in (self.voice, self.spend, self.out / 'take_TAKE.json',
                                               self.out / 'parts/take/ch00_CALL.json')}
        gets = len(self.gets)
        with self.assertRaisesRegex(ValueError, message):
            self.invoke()
        self.assertEqual({p: p.read_bytes() for p in before}, before)
        self.assertEqual(len(self.gets), gets)  # no provider refresh masks a corrupt settlement

    def test_empty_unsettled_zero_spend_allocation_rejected(self):
        self.seed()
        rows = self.rows(self.voice)
        rows[0]['new_api_calls'] = []
        rows[0]['billing']['spend_credits'] = 0
        self.voice.write_text(json.dumps(rows[0]) + '\n')
        before = self.voice.read_bytes()
        with self.assertRaisesRegex(ValueError, 'no request allocation'):
            self.invoke()
        self.assertEqual(self.voice.read_bytes(), before)

    def test_malformed_matching_amounts_rejected(self):
        for bad in (None, '100', -1):
            with self.subTest(bad=bad):
                self.seed() if not self.voice.exists() else None
                rows = self.rows(self.voice)
                rows[0]['billing']['spend_credits'] = bad
                self.voice.write_text(json.dumps(rows[0]) + '\n')
                with self.assertRaisesRegex(ValueError, 'malformed billing'):
                    self.invoke()

    def test_estimator_tolerates_malformed_unrelated_rows(self):
        good = {'id': 'g', 'stem': 's', 'at': '2026-11-01', 'chars': 100,
                'billing': {'submitted_chars': 100},
                'new_api_calls': [{'history_item_id': 'h', 'history_model_id': vo_take.MODEL_ID,
                                   'history_char_delta': 50}]}
        junk = [{'kind': 'billing_reconciliation'},                      # missing correction identity
                {'kind': 'billing_reconciliation', 'original_event_id': 7},
                {**good, 'id': 'd', 'at': 12345},                         # non-string date
                {**good, 'id': 'n', 'new_api_calls': None},               # null allocation
                {**good, 'id': 'x', 'new_api_calls': 'bad'},              # non-list allocation
                {**good, 'id': 'b', 'billing': None}]
        self.voice.write_text(''.join(json.dumps(r) + '\n' for r in [good, *junk]))
        est = vo_take.estimate_credits(100)
        self.assertEqual(est['samples'], 1)
        self.assertEqual(est['median_credits_per_char'], .5)


if __name__ == '__main__':
    unittest.main()
