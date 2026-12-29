"""Offline review reproducer; all provider, audio and spend-export calls mocked."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import types
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / '04_Audio/tools'))
import vo_take

with tempfile.TemporaryDirectory() as directory:
    out = pathlib.Path(directory)
    ledger = out / 'voice.jsonl'
    fail = [True]
    sent = []

    def speak(token, mode, text, dest, voice_settings):
        sent.append(text)
        dest.write_bytes(b'x' * 10001)
        return {'history_item_id': 'new', 'request_id': 'req',
                'settings_sent': voice_settings, 'history_char_delta': 2,
                'history_model_id': vo_take.MODEL_ID}

    def ff(*args, **kwargs):
        if fail[0] and args[0] == '-i':
            fail[0] = False
            raise RuntimeError('simulated failure after persisted CALL')
        pathlib.Path(args[-1]).write_bytes(b'audio')

    with patch.dict(sys.modules, {'el_auth': types.SimpleNamespace(load_token=lambda **kw: ('test', 'test'))}), \
         patch.object(vo_take, 'LEDGER', ledger), \
         patch.object(vo_take, 'speak', side_effect=speak), \
         patch.object(vo_take, 'ff', side_effect=ff), \
         patch.object(vo_take, 'scribe', return_value='Hello'), \
         patch.object(vo_take, 'duration', return_value=1), \
         patch.object(vo_take, 'loudness', return_value={'lufs_integrated': -20}), \
         patch.object(vo_take, 'credits', return_value={'remaining': 20000, 'used': 0}), \
         patch.object(vo_take.time, 'sleep'), \
         patch.object(vo_take.subprocess, 'run'), \
         contextlib.redirect_stdout(io.StringIO()):
        args = ['--text', 'Hello', '--out', directory, '--stem', 'take',
                '--order', 'test', '--voice-preset', 'legacy']
        try:
            vo_take.main(args)
        except RuntimeError:
            pass
        first_ledger_exists = ledger.exists()
        vo_take.main(args)
    result = {'paid_requests_mocked': len(sent),
              'ledger_after_failure': first_ledger_exists,
              'retry_billing': json.loads(ledger.read_text())['billing']}
    print(json.dumps(result, indent=2))
    assert len(sent) == 1
    assert not first_ledger_exists
    assert result['retry_billing']['spend_credits'] == 0, 'Defect no longer reproduces'
