"""J6161 strict rounds: locked 026 Short VOs vs their Scribe words. Expected answers sealed before each model call."""
import sys, json, random, re, shutil, hashlib, tempfile, pathlib, time, datetime
WT, MEDIA, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
sys.path.insert(0, str(WT / 'scripts'))
import capability_probe as cp
REPO = pathlib.Path('/Users/benjaminoats/YouTube/orbit-with-ben/02_Video-Projects/026_How-Far-Is-The-Nearest-Star/10_Shorts')
LOCK = json.load(open(REPO / 'SCRIBE_LOCK_v02.json'))
NUM = {str(i): w for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}
def norm(t):
    t = t.replace('%', ' percent').replace('’', "'")
    out = []
    for w in re.findall(r"[a-z0-9']+", t.lower()):
        out.append(NUM.get(w, w))
    return out
LIMIT = 0.5
rng = random.Random()
rows = []
for short in LOCK['shorts']:
    slug = short['slug']
    raw = json.load(open(next((REPO / slug / 'stt_lock').glob('*_stt_raw.json'))))
    words = [w for w in raw['words'] if w['type'] == 'word']
    counts = {}
    for w in words:
        k = re.sub(r'\W', '', w['text'].lower()); counts[k] = counts.get(k, 0) + 1
    pool = [w for w in words if len(re.sub(r'\W', '', w['text'])) >= 4 and counts[re.sub(r'\W', '', w['text'].lower())] == 1]
    picks = sorted(rng.sample(pool, 3), key=lambda w: w['start'])
    sil = max(short['silences_-38dB'], key=lambda s: s[1] - s[0])
    mp3 = MEDIA / f"{slug}_vo_v01_LOCK.mp3"
    sealed = {'slug': slug, 'audio_sha256': hashlib.sha256(mp3.read_bytes()).hexdigest(), 'scribe_text': raw['text'],
              'targets': [{'word': re.sub(r'[^\w\']', '', p['text']), 'start_s': p['start']} for p in picks],
              'longest_pause': {'start_s': sil[0], 'end_s': sil[1], 'source': 'SCRIBE_LOCK_v02 silences_-38dB'},
              'sealed_at': datetime.datetime.now(datetime.UTC).strftime('%FT%TZ')}
    seal_path = OUT.parent / f'sealed_{slug}.json'
    seal_path.write_text(json.dumps(sealed, indent=1))
    schema = {'type': 'object', 'additionalProperties': False, 'required': ['heard', 'transcript', 'word_starts', 'longest_pause'],
              'properties': {'heard': {'type': 'boolean'}, 'transcript': {'type': 'string'},
                             'word_starts': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
                                             'required': ['word', 'start_s'], 'properties': {'word': {'type': 'string'}, 'start_s': {'type': 'number'}}}},
                             'longest_pause': {'type': 'object', 'additionalProperties': False, 'required': ['start_s', 'end_s'],
                                               'properties': {'start_s': {'type': 'number'}, 'end_s': {'type': 'number'}}}}}
    tw = ', '.join(f'"{t["word"]}"' for t in sealed['targets'])
    prompt = (f"Listen to the attached voice-over clip. 1) Transcribe every spoken word exactly. 2) For each of these words, give "
              f"the time in seconds from the start of the clip at which it starts being spoken: {tw}. 3) Give the start and end "
              f"time in seconds of the longest pause between spoken words. Do not run any commands or tools. If you cannot hear "
              f"the audio, set heard false.")
    with tempfile.TemporaryDirectory(prefix='j6161s-') as tmp:
        clip = pathlib.Path(tmp) / 'clip.mp3'
        shutil.copy(mp3, clip)
        t0 = time.time()
        ans, tools = cp.codex_runner(prompt, schema, tmp, timeout=240, media=clip)
        secs = round(time.time() - t0, 1)
    ans = ans or {}
    got = {re.sub(r'[^\w\']', '', (x.get('word') or '')).lower(): x.get('start_s') for x in ans.get('word_starts') or []}
    errs = {}
    for t in sealed['targets']:
        v = got.get(t['word'].lower())
        errs[t['word']] = None if v is None else round(abs(v - t['start_s']), 3)
    lp = ans.get('longest_pause') or {}
    errs['pause_start'] = None if lp.get('start_s') is None else round(abs(lp['start_s'] - sil[0]), 3)
    errs['pause_end'] = None if lp.get('end_s') is None else round(abs(lp['end_s'] - sil[1]), 3)
    a, b = norm(raw['text']), norm(ans.get('transcript', ''))
    import difflib
    diffs = [(op, a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes() if op != 'equal']
    ok = bool(ans.get('heard')) and not ans.get('_error') and not tools and not diffs and all(e is not None and e <= LIMIT for e in errs.values())
    row = {'slug': slug, 'secs': secs, 'sealed': str(seal_path.name), 'targets': sealed['targets'], 'truth_pause': sil,
           'returned': ans, 'tools': sorted(tools), 'word_diffs': diffs, 'abs_errors_s': errs, 'pass': ok}
    print(json.dumps(row), flush=True)
    rows.append(row)
OUT.write_text(json.dumps(rows, indent=1))
