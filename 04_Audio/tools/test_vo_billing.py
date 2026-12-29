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

    def test_conflicting_idempotency_identity_fails_closed(self):
        self.seed()
        row = self.rows(self.spend)[0]
        with self.assertRaises(ValueError):
            ai_spend.append({**row, 'amount': 50}, False, idempotent=True)
        self.assertEqual(len(self.rows(self.spend)), 1)


if __name__ == '__main__':
    unittest.main()
