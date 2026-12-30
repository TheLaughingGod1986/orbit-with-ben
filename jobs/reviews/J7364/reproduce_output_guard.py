"""Offline: a paid CALL survives final-output creation but TAKE does not."""
import json, pathlib, sys, tempfile
from unittest.mock import patch
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / '04_Audio/tools'))
import vo_take
with tempfile.TemporaryDirectory() as tmp:
    out = pathlib.Path(tmp)
    parts = out / 'parts/take'
    parts.mkdir(parents=True)
    (out / 'take.wav').write_bytes(b'synthetic')
    call = {'billing_allocation': {'id': 'vo:synthetic', 'at': '2026-11-30T23:00:00Z', 'stem': 'take', 'film': ''}, 'submitted_chars': 5, 'history_item_id': 'synthetic', 'request_id': 'synthetic'}
    (parts / 'ch00_CALL.json').write_text(json.dumps(call))
    ledger = out / 'ledger.jsonl'
    with patch.object(vo_take, 'LEDGER', ledger), patch.object(vo_take, 'recover_call_billing') as recovery:
        result = vo_take.main(['--text', 'Hello', '--out', str(out), '--stem', 'take', '--order', 'synthetic', '--voice-preset', 'legacy'])
        assert result == 2
        recovery.assert_not_called()
        assert not ledger.exists()
        assert not (out / 'take_TAKE.json').exists()
    print('Confirmed: existing final output blocks orphan recovery; no TAKE exists for reconciliation.')
