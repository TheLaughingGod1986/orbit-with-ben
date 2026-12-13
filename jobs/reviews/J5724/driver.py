#!/usr/bin/env python3
"""J5724 producer driver for the J5722 commission (HOS 011, four Veo 3.1 - Lite start-frame takes).

Reuses the reviewed HOS 011 hybrid_runner_v02 guard functions (validate_ui, read_configured_ui,
attached_reference, model_scope, output_receipt, EVIDENCE_JS/ATTACHMENT_JS) and the 013 pass-1
SharedFlowAccounting. Scope comes ONLY from OWB jobs/reviews/J5722/COMMISSION.json (SHA pinned).

Guards (J5722 REVIEW.md 1-6):
 1 shared writer lock; reservation HOS011_J5722_FOUR_STARTS cap 20, floor = sum of every OTHER
   active reservation cap (explicit protection); reused on resume.
 2 before every Create: original + crop hash, commission prompt hash, typed prompt, x1/8s/720p/16:9
   Frames, exact "5 credits", no pending/unposted charge, headroom for unspent batch + others.
 3 durable intent per row (charge id fixed per row; an existing intent = row already attempted, never
   repeated). Settled debit must be EXACTLY 5; anything else stops with liability retained.
 4 crops re-derived from untouched originals; new versioned NAS folder; audio stripped.
 5 native frame count probed (ffprobe -count_frames) against 61/108/167/106.
 6 no KEEP; all output PENDING_REVIEW.
Modes: dryrun (no Create, no reservation) | submit (needs J5724_SUBMIT=1).
"""
from __future__ import annotations
import hashlib, importlib.util, json, os, subprocess, sys, time
from pathlib import Path
from datetime import datetime, timezone

HOS = Path.home() / 'YouTube/History Of Science'
OWB = Path.home() / 'YouTube/orbit-with-ben'
COMMISSION = OWB / 'jobs/reviews/J5722/COMMISSION.json'
COMMISSION_SHA = 'ec79e58d9fc65d27b08ce44719218a62f2cf623018bfe25d93d30ed2162d28e0'
RES = 'HOS011_J5722_FOUR_STARTS'
CAP = 20
PER_ROW = 5
STATE = Path.home() / '_desk/state/flow/hos011-j5724'
MEDIA = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
ARCHIVE = MEDIA / '04_Generated-Clips/J5724_lite_starts_v01'
CROPS = Path.home() / '_desk/J5724/crops'
LOG = Path.home() / '_desk/J5724/run.jsonl'

HR = HOS / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/hybrid_runner_v02.py'
sys.path.insert(0, str(HR.parent))
spec = importlib.util.spec_from_file_location('hr', HR); hr = importlib.util.module_from_spec(spec)
sys.modules['hr'] = hr; spec.loader.exec_module(hr)
base = hr.base
require, GuardError = hr.require, hr.GuardError


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def sha_s(s): return hashlib.sha256(s.encode()).hexdigest()
def note(**kw):
    kw['at'] = base.now_iso(); line = json.dumps(kw, default=str); print(line, flush=True)
    with open(LOG, 'a') as f: f.write(line + '\n')


def load_rows():
    require(sha(COMMISSION) == COMMISSION_SHA, 'COMMISSION.json changed')
    c = json.loads(COMMISSION.read_text())
    require(c['reservation_id'] == RES and c['total_cap_credits'] == CAP and c['attempts_per_row'] == 1 and c['cash_gbp'] == 0, 'commission terms differ')
    rows = []
    for r in c['rows']:
        require(sha_s(r['prompt']) == r['prompt_sha256'], f"prompt hash {r['row_id']}")
        rt = r['route']
        require(rt['model'] == 'Veo 3.1 - Lite' and rt['outputs'] == 'x1' and rt['duration_ui'] == '8s' and rt['resolution'] == '720p'
                and rt['aspect'] == '16:9' and rt['lower_priority'] is False and r['cap_credits'] == PER_ROW, f"route {r['row_id']}")
        rows.append(dict(r, model='Veo 3.1 - Lite', max_credits=PER_ROW, phase='J5722'))
    require(len(rows) == 4 and sum(r['cap_credits'] for r in rows) == CAP, 'four rows / 20 credits')
    return rows


def derive_crop(r):
    from PIL import Image
    src = Path(r['accepted_path'])
    require(sha(src) == r['accepted_sha256'], f"accepted original changed {r['row_id']}")
    CROPS.mkdir(parents=True, exist_ok=True)
    out = CROPS / (src.stem + '_crop16x9.png')
    if not out.exists():
        with Image.open(src) as im:
            require(im.size == (1376, 768), 'original size')
            im.crop(tuple(r['crop_box'])).save(out)
    require(sha(out) == r['crop_sha256'], f"crop hash mismatch {r['row_id']}")
    require(sha(src) == r['accepted_sha256'], 'original touched')
    return out


def others_floor(snap):
    return sum(v['cap'] for k, v in snap['reservations'].items() if v.get('active') and k != RES)


def charge_id(r): return 'HOS:011:J5724:' + r['row_id']
def tag(r): return 'J5724_' + r['row_id'].replace(':', '_')


def native_frames(p):
    out = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
                          'stream=nb_read_frames,r_frame_rate,avg_frame_rate,width,height,duration', '-of', 'json', str(p)],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)['streams'][0]


def run(mode):
    rows = load_rows()
    frames = {r['row_id']: derive_crop(r) for r in rows}
    note(stage='inputs_ok', crops={k: str(v) for k, v in frames.items()})
    sys.path.insert(0, str(HOS / '04_Audio/tools'))
    os.environ['OWB_REPO'] = str(OWB)
    import orbit_flow_veo_ui as flow
    from playwright.sync_api import sync_playwright
    if mode == 'submit':
        require(os.environ.get('J5724_SUBMIT') == '1', 'not armed')
        STATE.mkdir(parents=True, exist_ok=True); ARCHIVE.mkdir(parents=True, exist_ok=True)
    with base.SharedFlowAccounting() as acc:
        snap = acc.snapshot()
        require(not snap['pending'], 'shared pending Create unresolved')
        require(not any(c['status'] == 'CHARGED' and not c['posted'] for c in snap['charges'].values()), 'unposted shared charge')
        note(stage='ledger', liability=snap['liability'], others_floor=others_floor(snap),
             active={k: v for k, v in snap['reservations'].items() if v.get('active')})
        with sync_playwright() as pw:
            br = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
            page = base.open_flow_page(br, flow.FLOW_HOME, lambda p, u: p.goto(u, wait_until='domcontentloaded', timeout=120_000))
            if mode == 'dryrun':
                ent = base._read_still_entitlement(page)
                live = base.read_live_balance(page)
                floor = others_floor(snap)
                note(stage='dryrun', ultra=ent.get('ultra'), balance=live, floor=floor,
                     headroom_after_batch=live - snap['liability'] - floor - CAP,
                     typed_prompts={r['row_id']: sha_s(flow.flow_prompt(r['prompt'], start_frame_i2v=True)) for r in rows})
                require(ent.get('ultra') is True and live - snap['liability'] - floor - CAP >= 0, 'insufficient protected headroom')
                return
            for r in rows:
                t, charge = tag(r), charge_id(r)
                intent_p = STATE / f'{t}.intent.json'
                if (STATE / f'{t}.receipt.json').exists():
                    note(row=r['row_id'], skip='receipt present'); continue
                require(not intent_p.exists(), f"{r['row_id']} already attempted (intent without receipt): stop, recover; never repeat")
                require(charge not in acc.snapshot()['charges'], 'shared charge exists for row')
                dest = ARCHIVE / f'{t}_t01.mp4'
                require(not dest.exists(), 'output exists; no overwrite')
                frame = frames[r['row_id']]; frame_sha = sha(frame)
                typed = flow.flow_prompt(r['prompt'], start_frame_i2v=True)
                ev = {}

                def guard(cur, r=r, frame=frame, frame_sha=frame_sha, charge=charge, t=t, typed=typed, intent_p=intent_p):
                    raw, live, clean = hr.read_configured_ui(cur, r)
                    require(sha(Path(r['accepted_path'])) == r['accepted_sha256'] and sha(frame) == frame_sha == r['crop_sha256'], 'input hash changed')
                    require(sha_s(r['prompt']) == r['prompt_sha256'], 'prompt hash')
                    require(flow._editor_prompt_text(cur) == typed, 'typed prompt differs')
                    att = hr.attached_reference(cur, frame, [v for k, v in frames.items() if k != r['row_id']] + [frame])
                    s = acc.snapshot()
                    require(not s['pending'] and not any(c['status'] == 'CHARGED' and not c['posted'] for c in s['charges'].values()), 'unresolved charge')
                    floor = others_floor(s)
                    res = s['reservations'].get(RES)
                    used = sum(c['amount'] for c in s['charges'].values() if c['reservation'] == RES)
                    unspent = CAP - used if res else CAP
                    require(live - s['liability'] - floor - unspent >= 0, 'insufficient headroom for unspent batch + other commitments')
                    if res is None:
                        acc.reserve(RES, 'HOS:011', CAP, live=live, floor=floor)
                    else:
                        require(res == dict(cap=CAP, film='HOS:011', active=True), 'reservation collision')
                    require(not intent_p.exists(), 'local attempt exists')
                    intent = dict(row_id=r['row_id'], charge=charge, reservation=RES, max_credits=PER_ROW, frame_sha256=frame_sha,
                                  accepted_sha256=r['accepted_sha256'], prompt_sha256=r['prompt_sha256'], typed_prompt=typed,
                                  typed_prompt_sha256=sha_s(typed), status='SUBMITTING', balance_before=live, at=base.now_iso())
                    clicking = False; pending = False
                    try:
                        hr.write_record(intent_p, intent)
                        acc.intent(charge, RES, PER_ROW, live=live, floor=floor)
                        pending = True
                        hr.write_record(STATE / f'{t}.create.json', dict(ui=clean, attachment=att, at=base.now_iso(), charge=charge))
                        require(cur.evaluate(hr.ATTACHMENT_JS).get('src') == att['src'], 'attachment changed')
                        final = cur.evaluate(hr.EVIDENCE_JS, raw)
                        require(isinstance(final, dict) and final.get('ready') is True, 'UI drift before Create')
                        tgt = base._extract_trusted_click_target(final.get('target'))
                        require(tgt is not None, 'ambiguous Create target')
                        clicking = True
                        cur.mouse.click(*tgt)
                        acc.resolve(charge, submitted=True, evidence=dict(ui=clean, at=base.now_iso()))
                    except BaseException:
                        if not clicking:
                            proof = dict(charge=charge, status='NOT_SUBMITTED', mouse_invoked=False, at=base.now_iso())
                            if pending:
                                acc.resolve(charge, submitted=False, evidence=proof)
                            if intent_p.exists():
                                hr.write_record(intent_p.with_suffix('.no_click.json'), proof)
                        raise
                    ev.update(balance=live, charge=charge)
                    note(row=r['row_id'], stage='clicked', balance_before=live)

                try:
                    with hr.model_scope(flow, r):
                        flow.generate_clip(page, r['prompt'], dest, model=r['model'], start_frame=frame, attempts=1,
                                           resolution='720p', duration_s=8, aspect='16:9', allow_omni=False,
                                           reuse_project=False, create_guard=guard)
                    require(ev.get('charge') == charge, 'output without guarded Create')
                    rec = hr.output_receipt(r, dest, frame_sha, charge)
                    nf = native_frames(dest)
                    rec.update(native=nf, minimum_native_frames=r['minimum_native_frames_at_24fps'],
                               coverage_ok=int(nf.get('nb_read_frames', 0)) >= r['minimum_native_frames_at_24fps'],
                               prompt=r['prompt'], prompt_sha256=r['prompt_sha256'], typed_prompt_sha256=sha_s(typed),
                               route=r['route'], accepted_sha256=r['accepted_sha256'], crop_sha256=r['crop_sha256'],
                               used_window_s=r['used_window_s'], review='PENDING_REVIEW', keep=False)
                    hr.write_record(STATE / f'{t}.receipt.json', rec)
                    hr.write_record(ARCHIVE / f'{t}.receipt.json', rec)
                    note(row=r['row_id'], stage='output', sha256=rec['sha256'], frames=nf.get('nb_read_frames'), technical_ok=rec['technical']['ok'])
                    after = None
                    for _ in range(6):
                        after = base.read_live_balance(page)
                        if ev['balance'] - after == PER_ROW: break
                        time.sleep(10)
                    delta = ev['balance'] - after
                    note(row=r['row_id'], stage='debit', before=ev['balance'], after=after, delta=delta)
                    require(delta == PER_ROW, f'debit {delta} != 5: unresolved; stop, liability retained')
                    acc.reconcile_posted(charge, evidence=dict(before=ev['balance'], after=after, delta=delta, at=base.now_iso()))
                finally:
                    acc.export_ai_spend(base.canonical_spend_ledger(), by='claudecode')
            s = acc.snapshot()
            mine = [c for c in s['charges'].values() if c['reservation'] == RES]
            if len(mine) == 4 and all(c['status'] == 'CHARGED' and c['posted'] and c['amount'] == PER_ROW for c in mine):
                acc.release(RES); note(stage='reservation_released', total=sum(c['amount'] for c in mine))
            acc.export_ai_spend(base.canonical_spend_ledger(), by='claudecode')


if __name__ == '__main__':
    run(sys.argv[1])
