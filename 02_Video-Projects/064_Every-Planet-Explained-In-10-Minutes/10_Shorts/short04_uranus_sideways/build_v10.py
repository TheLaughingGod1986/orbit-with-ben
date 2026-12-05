#!/usr/bin/env python3
"""J4400 v10 (v09 opener/loop + real moving NASA ISS HDEV orbital Earth video over 4.0-8.0 s).
Existing verified media only; GBP 0; no generation, publishing, or source mutation.
Clause lifts preserve the locked VO samples; no motion/audio perception claimed.
"""
import hashlib
import importlib.util
import json
import math
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

REPO = Path(__file__).resolve().parents[4]
F = '064_Every-Planet-Explained-In-10-Minutes'
ROOT = Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects')
FILM = ROOT / F
REF = ROOT / '033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01'
WORK = Path(os.environ.get('STUDIO_SCRATCH', '/Volumes/MiniWork/scratch')) / 'J4400_064_v10_take4'
OUT = WORK / 'exports'
STEM = '064_short04_uranus_sideways_v10'
W, H, FPS = 1080, 1920, 24

sys.path.insert(0, str(REPO / 'scripts'))
base = REPO / '02_Video-Projects' / F / '10_Shorts/short02_venus_vs_uranus/_build_064_short02_venus_vs_uranus_v01.py'
spec = importlib.util.spec_from_file_location('house_builder', base)
house = importlib.util.module_from_spec(spec)
spec.loader.exec_module(house)
house.VO_WAV = FILM / '02_Voiceover/every_planet_explained_vo_v01.wav'
house.BED_MP3 = FILM / '05_Music/every_planet_score_bed_v01.mp3'
house.TEACH_IN = 16.1

# Preserve all locked spoken clauses verbatim; remove only inter-clause silence.
WINDOWS = [(494.22, 495.20), (495.30, 496.48), (513.84, 518.40), (518.92, 521.40), (525.60, 541.24)]
GAPS = [0, .18, 0, .18]
STT = FILM / '02_Voiceover/stt/every_planet_explained_vo_v01/stt_raw.json'
raw = [w for w in json.loads(STT.read_text())['words'] if w.get('type') == 'word']
words, slices, cursor = [], [], 0.
for i, (a, b) in enumerate(WINDOWS):
    slices.append(dict(a=a, b=b, local=cursor, local_end=cursor + b - a, dur=b - a, seg_idx=i))
    for w in raw:
        if a <= w['start'] < b:
            words.append(dict(
                w=w['text'], text=w['text'],
                s=w['start'] - a + cursor, e=w['end'] - a + cursor,
                start=w['start'] - a + cursor, end=w['end'] - a + cursor,
                src_start=w['start'], src_end=w['end'],
            ))
    cursor += b - a + (GAPS[i] if i < len(GAPS) else 0)
N = math.ceil((cursor + .60) * FPS)
TOTAL = N / FPS
LONG = 'Every Planet Explained in 12 Minutes (Mercury to Neptune)'

# First two cuts at 2.333 s (<2.8 s) and 4.000 s (<4.8 s); R03 covers the full 4.000-8.000 s window.
BOUNDS = [f / 24 for f in (0, 56, 96, 192, 227, 314, 410, 480, 576)] + [TOTAL]
OPENER = 'weic2332a_hires.jpg'  # brief-named Webb plate; 16% pull-out from 822 px crop (2.34x max)
OCH = 822.
OCX, OCY = 1004 / 2048, 794 / 1536
EARTH_CLIP = 'plate_031_r26_iss_clouds_v01.mp4'  # held NASA ISS HDEV orbital Earth video; native motion
PLATES = [
    OPENER,
    'PIA02963_borderless.jpg',
    EARTH_CLIP,
    'PIA01488.jpg',
    'PIA18033.jpg',
    'weic2310a_unannotated.png',
    'PIA18033.jpg',
    'PIA01488.jpg',
    OPENER,
]
FONT = '/System/Library/Fonts/Supplemental/Arial Black.ttf'


def geom(k, t, u, iw, ih):
    """(ch, cx, cy) of the full-bleed 9:16 crop."""
    if k == 0:
        return OCH * (1 + .16 * t), iw * OCX, ih * OCY          # 16% scale change in first 1 s
    if k == 8:
        return OCH * (1.02 - .02 * u), iw * OCX, ih * OCY       # smooth loop return to frame-0 geometry
    if k == 2:
        # Full-height 9:16 centre crop (607.5x1080 -> 1080x1920, 1.78x plate upscale), native motion, zero zoom.
        # Crops out bottom-left 16:9 NASA corner credit so Shorts carry no corner credit.
        return float(ih), iw * .5, ih * .5
    z = {1: 1.35, 2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.16, 7: 1.0}[k] + .04 * u
    return min(ih, iw * H / W) / z, iw * .5, ih * .5


def tilt(frame, t):
    """Single permitted animated overlay: 0-degree reference, 97.77-degree axis and clockwise arc."""
    S = 2
    ov = Image.new('RGBA', (W * S, H * S))
    d = ImageDraw.Draw(ov)
    CX, CY = W / 2, H / 2
    p = min(1, max(0, (t - 14.0) / .9))
    ang = 97.77 * (1 - (1 - p) ** 3)

    def ln(x0, y0, x1, y1, c, w):
        d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill='#101828', width=(w + 8) * S)
        d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=c, width=w * S)

    y = 610.
    while y < 1310:
        ln(CX, y, CX, min(y + 26, 1310), '#FFFFFF', 14)
        y += 46
    th = math.radians(ang)
    ux, uy = math.sin(th), -math.cos(th)
    L = 400
    R = 230
    box = [(CX - R) * S, (CY - R) * S, (CX + R) * S, (CY + R) * S]
    if ang > 1:
        d.arc([box[0] - 4 * S, box[1] - 4 * S, box[2] + 4 * S, box[3] + 4 * S], 270, 270 + ang, fill='#101828', width=24 * S)
        d.arc(box, 270, 270 + ang, fill='#FFE000', width=16 * S)
    ln(CX - ux * L, CY - uy * L, CX + ux * L, CY + uy * L, '#FFE000', 12)
    tx, ty = CX + ux * (L + 34), CY + uy * (L + 34)
    nx, ny = -uy, ux
    d.polygon([
        (tx * S, ty * S),
        ((CX + ux * (L - 14) + nx * 30) * S, (CY + uy * (L - 14) + ny * 30) * S),
        ((CX + ux * (L - 14) - nx * 30) * S, (CY + uy * (L - 14) - ny * 30) * S),
    ], fill='#FFE000', outline='#101828')
    d.ellipse([(CX - 15) * S, (CY - 15) * S, (CX + 15) * S, (CY + 15) * S], fill='#FFE000', outline='#101828', width=4 * S)
    f = ImageFont.truetype(FONT, 54 * S)
    d.text(((CX - 34) * S, 590 * S), '0°', font=f, fill='white', anchor='rt', stroke_width=6 * S, stroke_fill='#162033')
    ov = ov.resize((W, H), Image.Resampling.LANCZOS)
    frame = frame.convert('RGBA')
    frame.alpha_composite(ov)
    frame = frame.convert('RGB')
    text(frame, '97.77 DEGREES', 470, 72, '#FFE000', 756)
    return frame


def run(c):
    sp.run([str(x) for x in c], check=True)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(im, txt, y, size=76, color='white', mw=930):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, size)
    while d.textlength(txt, font=f) > mw:
        f = ImageFont.truetype(FONT, f.size - 2)
    d.text((W / 2, y), txt, font=f, fill=color, anchor='mt', stroke_width=6, stroke_fill='#162033')


def path(name):
    if name.endswith('.mp4'):
        return ROOT / '031_What-Happens-When-Earths-Magnetic-Field-Flips/07_Edit-Project/nas_plates_v01' / name
    q = REF / name
    if not q.exists():
        q = FILM / '03_Reference-Material/harvest_J3022_v01' / name
    return q


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(exist_ok=True)
    assert not (OUT / (STEM + '.mp4')).exists(), 'Version already exists; inspect it rather than overwrite.'
    print('timing', TOTAL, words[0], words[-1], flush=True)

    # Reuse byte-identical calibrated v08/v09 audio stems and mix when available.
    cal = None
    for cache_name in ('J4400_064_v10', 'J4396_064_v05'):
        cache = WORK.parent / cache_name
        if (cache / 'mix_cal.wav').exists() and all((cache / f'stem_{k}.wav').exists() for k in ('vo', 'bed', 'sfx')):
            for key in ('vo', 'bed', 'sfx'):
                shutil.copy2(cache / f'stem_{key}.wav', WORK / f'stem_{key}.wav')
            shutil.copy2(cache / 'mix_cal.wav', WORK / 'mix_cal.wav')
            cal = WORK / 'mix_cal.wav'
            break
    if cal is None:
        house.build_audio(WORK, slices, TOTAL)
        cal, li, tp = house.calibrate_aac_wav(WORK, WORK / 'mix.wav', TOTAL)

    (OUT / (STEM + '_words.json')).write_text(json.dumps(words, indent=2))
    cuts, pool, imgs, hashes = [], [], {}, {}
    for name in set(PLATES):
        p = path(name)
        if name.endswith('.mp4'):
            ef = WORK / 'earth_frames'
            ef.mkdir(exist_ok=True)
            run(['ffmpeg', '-y', '-v', 'error', '-ss', '0', '-i', p, '-t', '4.2', '-vf', 'fps=24', '-q:v', '2', ef / '%04d.jpg'])
            im = Image.open(ef / '0001.jpg').convert('RGB')
        else:
            im = Image.open(p).convert('RGB')
        imgs[name] = im
        hashes[str(p)] = sha(p)

    for k, (a, b) in enumerate(zip(BOUNDS, BOUNDS[1:])):
        p = path(PLATES[k])
        im = imgs[PLATES[k]]
        iw, ih = im.size
        upscale = max(H / geom(k, (b - a) * q, q, iw, ih)[0] for q in (0., 1.))
        assert upscale <= 2.35, (p, upscale)
        cuts.append(dict(
            row=f'R{k + 1:02}',
            timeline_in=a,
            timeline_out=b,
            source=str(p),
            upscale=upscale,
            video=p.suffix == '.mp4',
            framing=dict({'mode': 'cover', 'crop': 'full bleed 9:16'}, **({'offset': 0} if p.suffix == '.mp4' else {})),
        ))
        pool.append(dict(
            file=str(p),
            file_id=str(p),
            source=str(p),
            title=(
                'NASA ISS HDEV orbital Earth video (plate_031_r26_iss_clouds_v01.mp4; source hdev_earth_views_iss_2019)'
                if p.suffix == '.mp4'
                else ('NASA/ESA Uranus' if '18033' not in p.name else 'NASA Blue Marble Earth')
            ),
        ))

    (OUT / (STEM + '_cuts.json')).write_text(json.dumps(cuts, indent=2))
    (OUT / (STEM + '_pool.json')).write_text(json.dumps(pool, indent=2))

    cmd = [
        'ffmpeg', '-y', '-v', 'error',
        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', FPS, '-i', 'pipe:0',
        '-i', cal,
        '-vf', 'noise=alls=4:allf=t',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '192k', '-r', FPS, '-movflags', '+faststart', '-t', TOTAL,
        OUT / (STEM + '.mp4'),
    ]
    proc = sp.Popen([str(x) for x in cmd], stdin=sp.PIPE)
    cover = None
    graphic_proc = None
    graphic_path = OUT / 'code_graphic_064_short04_r06_tilt_v10.mp4'
    fullsize_frames = {0, 12, 24, 108, 144, 180, 360, 600}

    for f in range(N):
        t = f / FPS
        k = min(len(PLATES) - 1, next((i for i, b in enumerate(BOUNDS[1:]) if t < b), len(PLATES) - 1))
        a, b = BOUNDS[k:k + 2]
        u = (t - a) / (b - a)
        name = PLATES[k]
        im = imgs[name]
        if name.endswith('.mp4'):
            im = Image.open(WORK / f'earth_frames/{min(96, round((t - a) * FPS) + 1):04d}.jpg').convert('RGB')
        iw, ih = im.size
        ch, cx, cy = geom(k, t - a, u, iw, ih)
        cw = ch * W / H
        x = max(0, min(iw - cw, cx - cw / 2))
        y = max(0, min(ih - ch, cy - ch / 2))
        frame = im.transform((W, H), Image.Transform.EXTENT, (x, y, x + cw, y + ch), Image.Resampling.BICUBIC)
        frame = ImageEnhance.Color(frame).enhance(1.12)
        if k == 0:
            # Moving light sweep: visible event inside 0.5 s.
            ar = np.asarray(frame, dtype=np.float32)
            xx = np.arange(W)[None, :, None]
            light = 1 + .22 * np.clip((t * 700 - xx) / 200, 0, 1)
            frame = Image.fromarray(np.clip(ar * light, 0, 255).astype('uint8'))
        if t < 2.2 or t >= TOTAL - .40:
            text(frame, 'URANUS ROLLS', 230, 100)
            text(frame, 'SIDEWAYS?', 360, 112, '#FFE000')
        if 9 <= t < 14:
            for j, line in enumerate(['Every Planet Explained', 'in 12 Minutes', '(Mercury to Neptune)']):
                text(frame, line, 760 + j * 95, 70, mw=756)
        if k == 5 and t >= 14.0:
            frame = tilt(frame, t)
        current = next((w for w in words if w['s'] <= t < w['e'] + .035), None)
        if current:
            text(frame, current['w'].upper(), 1360, 78)
        if f == 0:
            cover = frame.copy()
            frame.save(OUT / (STEM + '_frame0.png'))
        if f in fullsize_frames:
            frame.save(OUT / f'full_frame_{f:04}.png')
        if f % round(FPS * 2.5) == 0:
            frame.resize((270, 480)).save(OUT / f'frame_{f:04}.jpg')
        if k == 5:
            if graphic_proc is None:
                graphic_proc = sp.Popen([
                    'ffmpeg', '-y', '-v', 'error',
                    '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0',
                    '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                    str(graphic_path),
                ], stdin=sp.PIPE)
            graphic_proc.stdin.write(frame.tobytes())
        elif graphic_proc is not None and graphic_proc.stdin and not graphic_proc.stdin.closed:
            graphic_proc.stdin.close()
            assert graphic_proc.wait() == 0
        proc.stdin.write(frame.tobytes())
        if f % 120 == 0:
            print('frame', f, '/', N, flush=True)

    proc.stdin.close()
    assert proc.wait() == 0

    cover = Image.fromarray(np.maximum(np.asarray(cover), np.array([30, 38, 60], dtype=np.uint8)))
    cover = ImageEnhance.Color(cover).enhance(1.12)
    cover.save(OUT / (STEM + '_cover.jpg'), quality=95)

    cuts[5].update(
        source=str(graphic_path),
        video=True,
        upscale=1.,
        framing={
            'offset': 0,
            'mode': 'cover',
            'original_plate': str(path('weic2310a_unannotated.png')),
            'own_render': 'single animated angle object over the sourced Uranus photograph; no source concealment',
        },
    )
    pool.append(dict(
        file=str(graphic_path),
        source=str(graphic_path),
        title='Own code graphic: Uranus 97.77 degree tilt, NASA/ESA Webb plate weic2310a',
        file_id=str(graphic_path),
    ))
    (OUT / (STEM + '_cuts.json')).write_text(json.dumps(cuts, indent=2))
    (OUT / (STEM + '_pool.json')).write_text(json.dumps(pool, indent=2))

    for key in ('vo', 'bed', 'sfx'):
        shutil.copy2(WORK / f'stem_{key}.wav', OUT / f'{STEM}_stem_{key}.wav')
    meta = dict(
        title='Why Does Uranus Roll Sideways?',
        hook_caption='URANUS ROLLS SIDEWAYS?',
        long_title=LONG,
        words_file=STEM + '_words.json',
        captions=words,
        audio={'stems': {'vo': STEM + '_stem_vo.wav', 'bed': STEM + '_stem_bed.wav', 'sfx': STEM + '_stem_sfx.wav'}},
        duration=TOTAL,
        source_hashes=hashes,
        source_windows=WINDOWS,
        spend=0,
        review='Candidate only; no PASS, UAT or upload',
    )
    (OUT / (STEM + '_meta.json')).write_text(json.dumps(meta, indent=2))
    print('DONE', OUT, flush=True)


if __name__ == '__main__':
    main()
