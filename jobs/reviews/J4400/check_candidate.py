"""Run independent standard gates against v10 candidate; preserve failures verbatim."""
import concurrent.futures
import json
import os
import subprocess as sp
import sys
from pathlib import Path
from PIL import Image, ImageDraw

REPO = Path(__file__).resolve().parents[3]
WORK = Path(os.environ.get('STUDIO_SCRATCH', '/Volumes/MiniWork/scratch')) / 'J4400_064_v10_take4'
OUT = WORK / 'exports'
S = '064_short04_uranus_sideways_v10'
V = OUT / (S + '.mp4')
PY = sys.executable
FILM = Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes')
assert V.exists(), f'Missing {V}'
C = OUT / (S + '_cuts.json')
P = OUT / (S + '_pool.json')
commands = {
    'open': [PY, REPO / '00_Brand/Channel-Setup/tools/gate_shorts_open.py', 'check', V, '--air-date', '2027-01-02', '--sheet-dir', OUT, '--json'],
    'picture': [PY, REPO / 'scripts/picture_qa.py', V, '--cuts', C, '--pool', P, '--out-dir', OUT / 'picture_qa'],
    'polish': [PY, REPO / 'scripts/polish_gate.py', V, '--cuts', C, '--out', OUT / 'polish.json'],
    'sfx': [PY, REPO / 'scripts/sfx_kit.py', 'level', '--vo', OUT / (S + '_stem_vo.wav'), '--sfx', OUT / (S + '_stem_sfx.wav'), '--bed', OUT / (S + '_stem_bed.wav'), '--minutes', '0.43056', '--out', OUT / 'sfx.json'],
    'music': [PY, REPO / 'scripts/music_gate.py', FILM, '--bed', FILM / '05_Music/every_planet_score_bed_v01.mp3', '--video', V, '--out', OUT / 'music.json'],
    'decode': ['ffmpeg', '-v', 'error', '-i', V, '-f', 'null', '-'],
    'cover': [PY, REPO / '00_Brand/Channel-Setup/tools/thumb_preview.py', 'short', OUT / (S + '_cover.jpg'), '--out', OUT / 'cover_preview.jpg', '--score'],
}


def check(item):
    k, c = item
    r = sp.run(list(map(str, c)), capture_output=True, text=True)
    (OUT / (k + '.txt')).write_text(r.stdout + r.stderr)
    print(k, r.returncode, flush=True)
    return k, r.returncode


with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:
    results = dict(e.map(check, commands.items()))
(OUT / 'gate_results.json').write_text(json.dumps(results, indent=2))
frames = sorted(OUT.glob('frame_*.jpg'))
sheet = Image.new('RGB', (270 * 4, 520 * ((len(frames) + 3) // 4)), '#142033')
d = ImageDraw.Draw(sheet)
for i, p in enumerate(frames):
    im = Image.open(p)
    x = (i % 4) * 270
    y = (i // 4) * 520
    sheet.paste(im, (x, y))
    d.text((x + 8, y + 484), f'{int(p.stem.split("_")[1]) / 24:.2f} s', fill='white')
sheet.save(OUT / 'contact_sheet.jpg', quality=92)
print(json.dumps(results), flush=True)
