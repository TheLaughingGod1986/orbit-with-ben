#!/usr/bin/env python3
"""J4521 v11: one animated true-scale Earth/Uranus comparison (4-8 s), non-clipping opener shadow pass, tightened breaths.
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
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[4]
F = '064_Every-Planet-Explained-In-10-Minutes'
ROOT = Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects')
FILM = ROOT / F
REF = ROOT / '033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01'
WORK = Path(os.environ.get('STUDIO_SCRATCH', '/Volumes/MiniWork/scratch')) / 'J4521_064_v11'
OUT = WORK / 'exports'
STEM = '064_short04_uranus_sideways_v11'
W, H, FPS = 1080, 1920, 24

sys.path.insert(0, str(REPO / 'scripts'))
base = REPO / '02_Video-Projects' / F / '10_Shorts/short02_venus_vs_uranus/_build_064_short02_venus_vs_uranus_v01.py'
spec = importlib.util.spec_from_file_location('house_builder', base)
house = importlib.util.module_from_spec(spec)
spec.loader.exec_module(house)
house.VO_WAV = FILM / '02_Voiceover/every_planet_explained_vo_v01.wav'
house.BED_MP3 = FILM / '05_Music/every_planet_score_bed_v01.mp3'
house.TEACH_IN = 4.75

# Preserve all locked spoken clauses verbatim; remove only inter-clause silence.
WINDOWS = [(494.22, 495.20), (495.30, 496.48), (513.84, 516.25), (516.61, 518.40), (518.92, 521.40),
           (525.60, 528.74), (529.05, 532.94), (533.42, 535.69), (536.37, 538.55), (538.77, 541.24)]
GAPS = [0, .08, 0, 0, .08, 0, 0, 0, 0]
STT = FILM / '02_Voiceover/stt/every_planet_explained_vo_v01/stt_raw.json'
raw = [w for w in json.loads(STT.read_text())['words'] if w.get('type') == 'word']
words, slices, cursor = [], [], 0.
for i, (a, b) in enumerate(WINDOWS):
    slices.append(dict(a=a, b=b, local=cursor, local_end=cursor + b - a, dur=b - a, seg_idx=i))
    for w in raw:
        if a <= w['start'] < b:
            assert w['end'] <= b, (w, b)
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

def ws(txt, n=0):
    return [w for w in words if w['w'].startswith(txt)][n]['s']


def fr(x):
    return round(x * FPS) / FPS


# Cuts sit 0.08 s before the word they serve; R03 covers the whole 4.000-8.000 s window.
BOUNDS = [0., fr(ws('Uranus', 1) - .08), 4.0, 8.0, fr(ws('While') - .08), fr(ws('Uranus', 2) - .08), 14.0,
          fr(ws('more') - .08), fr(ws('possibly') - .08), fr(ws('and') - .04), TOTAL]
# The bodies' own full-width crops; source pixels are native, never an enlarged intermediate.
OPENER = 'weic2332a_hires.jpg'
OCH = 822.
OCX, OCY = 1004 / 2048, 794 / 1536
URANUS = 'weic2310a_unannotated.png'
EARTH = 'PIA18033.jpg'
# Ratio: 51,118 km (claims pack, NASA) / 12,756 km (= 2 x 6,378 km, claims pack, NASA) = 4.007
KM_U, KM_E = 51118., 12756.
# Measured half-maximum limb of weic2310a: equator is the vertical axis (626..1390 = 764 px), horizontal 652..1400 = 748 px.
U_CX, U_CY, U_EQ = 1026., 1008., 764.
PLATES = [OPENER, 'PIA02963_borderless.jpg', URANUS, 'PIA18182.jpg', EARTH, URANUS, URANUS, EARTH, 'PIA02963_borderless.jpg', OPENER]
FONT = '/System/Library/Fonts/Supplemental/Arial Black.ttf'


def geom(k, t, u, iw, ih):
    """(ch, cx, cy) of the full-bleed 9:16 crop."""
    if k == 0:
        return OCH * (1 + .16 * t), iw * OCX, ih * OCY          # 16% scale change in first 1 s
    if k == 9:
        return OCH * (1 + .04 * (1 - u)), iw * OCX, ih * OCY      # steady push back to frame-0 geometry
    if k == 1:
        return ih / (1.28 + .05 * u), iw * .433, ih * .478      # whole ring ellipse centred
    if k == 2:
        return 1920 * (1 + .03 * u), U_CX, U_CY
    if k == 3:
        return ih / (1.0 + .04 * u), iw * .62, ih * .5          # limb and sky, not a flat disc
    if k == 5:
        return 1880 * (1 - .06 * u), U_CX - 4, U_CY
    if k == 6:
        return 1420 * (1 - .03 * u), U_CX, U_CY     # closer: whole globe, limb to limb, ring arcs above and below
    if k == 8:
        return ih / (1.30 + .04 * u), iw * .433, ih * .478
    z = {4: 1.0, 7: 1.16}[k] + .04 * u
    return min(ih, iw * H / W) / z, iw * .5, ih * .5


_earth = None


def earth_disc(d):
    """Textured Earth (PIA18033) at d px, antialiased circular mask, no resampling above native."""
    global _earth
    if _earth is None:
        im = imgs_full[EARTH]
        m = np.asarray(im.convert('L')) > 12
        xs, ys = np.where(m.mean(0) > .003)[0], np.where(m.mean(1) > .003)[0]
        cx, cy = (xs[0] + xs[-1]) / 2, (ys[0] + ys[-1]) / 2
        rr = max(xs[-1] - xs[0], ys[-1] - ys[0]) / 2 * .995
        print('earth disc px', xs[0], xs[-1], ys[0], ys[-1], 'r', rr, flush=True)
        sq = im.crop((int(cx - rr), int(cy - rr), int(cx + rr), int(cy + rr))).resize((800, 800), Image.Resampling.LANCZOS)
        k = Image.new('L', (3200, 3200)); ImageDraw.Draw(k).ellipse((0, 0, 3199, 3199), fill=255)
        sq.putalpha(k.resize((800, 800), Image.Resampling.LANCZOS))
        _earth = sq
    return _earth


# (arrival start, travel) for each Earth, seconds after the cut; slots run left to right across Uranus.
MOVES = [(0.0, .80), (.95, .75), (1.80, .75), (2.65, .75)]


def compare(frame, tt, ch):
    """The Short's one teaching graphic: four true-scale Earths glide in and line up across Uranus."""
    s = H / ch                                   # source px -> output px (same for both bodies)
    d = U_EQ * s * KM_E / KM_U
    e = earth_disc(d)
    frame = frame.convert('RGBA')
    for i, (st, du) in enumerate(MOVES):
        if tt < st:
            continue
        p = min(1., (tt - st) / du)
        p = p * p * (3 - 2 * p)
        x1 = W / 2 + (i - 1.5) * d
        x0 = W + d * .2 if i == 0 else W + d
        x, y = x0 + (x1 - x0) * p, H / 2 - 60 * math.sin(math.pi * p)
        # sub-pixel placement: render body in an integer tile by affine transform
        n = int(d) + 44
        ox, oy = math.floor(x - n / 2), math.floor(y - n / 2)
        ccx, ccy = x - ox, y - oy
        g = 800 / d
        pre = e.resize((400, 400), Image.Resampling.LANCZOS); g2 = 400 / d
        tile = pre.transform((n, n), Image.Transform.AFFINE, (g2, 0, 200 - g2 * ccx, 0, g2, 200 - g2 * ccy), Image.Resampling.BICUBIC)
        sh = Image.new('L', (n, n)); ImageDraw.Draw(sh).ellipse((ccx - d / 2 - 5, ccy - d / 2 - 5, ccx + d / 2 + 5, ccy + d / 2 + 5), fill=165)
        sh = sh.filter(ImageFilter.GaussianBlur(5))
        blk = Image.new('RGBA', (n, n), (10, 24, 44, 0)); blk.putalpha(sh)
        lay = Image.new('RGBA', (W, H)); lay.paste(blk, (ox, oy)); frame.alpha_composite(lay)
        lay = Image.new('RGBA', (W, H)); lay.paste(tile, (ox, oy)); frame.alpha_composite(lay)
    return frame.convert('RGB')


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


imgs_full = {}
PROBE = [int(x) for x in os.environ.get('PROBE', '').split(',') if x]


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(exist_ok=True)
    assert not (OUT / (STEM + '.mp4')).exists(), 'Version already exists; inspect it rather than overwrite.'
    print('timing', TOTAL, words[0], words[-1], flush=True)

    import inspect
    src = inspect.getsource(house.build_audio)
    for old, new in (('("whoosh", 4.21', '("whoosh", 4.00'), ('("rumble", 14.90', f'("rumble", {BOUNDS[5]:.2f}')):
        assert old in src
        src = src.replace(old, new)
    exec(compile(src, 'retimed_build_audio', 'exec'), house.__dict__)
    house.TITLE_IN = 9.0
    house.build_audio(WORK, slices, TOTAL)
    cov = house.verify_speech_coverage(WORK / 'stem_vo.wav', slices)
    (OUT / (STEM + '_coverage.json')).write_text(json.dumps(cov, indent=2))
    assert cov['pass'], cov
    cal, li, tp = house.calibrate_aac_wav(WORK, WORK / 'mix.wav', TOTAL)

    (OUT / (STEM + '_words.json')).write_text(json.dumps(words, indent=2))
    cuts, pool, imgs, hashes = [], [], {}, {}
    for name in set(PLATES):
        p = path(name)
        im = Image.open(p).convert('RGB')
        imgs[name] = imgs_full[name] = im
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
            video=False, native_size=[iw, ih],
            source_crop_height_px=[geom(k, (b - a) * q, q, iw, ih)[0] for q in (0., 1.)],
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

    print('BOUNDS', BOUNDS, 'upscales', [c['upscale'] for c in cuts], flush=True)
    cmd = [
        'ffmpeg', '-y', '-v', 'error',
        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', FPS, '-i', 'pipe:0',
        '-i', cal,
        '-vf', 'noise=alls=4:allf=t',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '192k', '-r', FPS, '-movflags', '+faststart', '-t', TOTAL,
        OUT / (STEM + '.mp4'),
    ]
    proc = None if PROBE else sp.Popen([str(x) for x in cmd], stdin=sp.PIPE)
    cover = None
    graphic_proc = None
    graphic_path = OUT / 'code_graphic_064_short04_r03_size_v11.mp4'
    fullsize_frames = {0, 3, 6, 12, 24, 48, 70, 98, 108, 120, 132, 144, 168, 180, 190, 205, 260, 330, 360, 420, 460, 520, N - 1}

    for f in (PROBE or range(N)):
        t = f / FPS
        k = min(len(PLATES) - 1, next((i for i, b in enumerate(BOUNDS[1:]) if t < b), len(PLATES) - 1))
        a, b = BOUNDS[k:k + 2]
        u = (t - a) / (b - a)
        name = PLATES[k]
        im = imgs[name]
        iw, ih = im.size
        ch, cx, cy = geom(k, t - a, u, iw, ih)
        cw = ch * W / H
        x = max(0, min(iw - cw, cx - cw / 2))
        y = max(0, min(ih - ch, cy - ch / 2))
        frame = im.transform((W, H), Image.Transform.EXTENT, (x, y, x + cw, y + ch), Image.Resampling.BICUBIC)
        frame = ImageEnhance.Color(frame).enhance(1.12)
        if k in (0, 9):
            frame = frame.point(lambda v: min(246, round(v * .965)))   # headroom: cap and ring keep detail
        if k == 0 and 0 < t < .56:
            # Event inside 0.5 s: a soft shadow crosses the disc. It only darkens (gain <= 1), so nothing can clip.
            ar = np.asarray(frame, dtype=np.float32)
            xx = np.arange(W)[None, :, None] + np.arange(H)[:, None, None] * .25
            g = 1 - .42 * np.exp(-((xx - (-250 + 3900 * t)) / 210) ** 2)
            frame = Image.fromarray(np.clip(ar * g, 0, 255).astype('uint8'))
        if k == 2:
            frame = compare(frame, t - a, ch)
        if t < 2.2 or t >= TOTAL - .40:
            text(frame, 'URANUS ROLLS', 230, 100)
            text(frame, 'SIDEWAYS?', 360, 112, '#FFE000')
        if 9 <= t < 14:
            for j, line in enumerate(['Every Planet Explained', 'in 12 Minutes', '(Mercury to Neptune)']):
                text(frame, line, 760 + j * 95, 70, mw=756)
        current = next((w for w in words if w['s'] <= t < w['e'] + .035), None)
        if current:
            text(frame, current['w'].upper(), 1360, 78)
        if PROBE:
            frame.save(WORK / f'probe_{f:04}.png')
            continue
        if f == 0:
            cover = frame.copy()
            frame.save(OUT / (STEM + '_frame0.png'))
        if f in fullsize_frames:
            frame.save(OUT / f'full_frame_{f:04}.png')
        if f % round(FPS * 2.5) == 0:
            frame.resize((270, 480)).save(OUT / f'frame_{f:04}.jpg')
        if k == 2:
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

    if PROBE:
        return
    proc.stdin.close()
    assert proc.wait() == 0

    cover = Image.fromarray(np.maximum(np.asarray(cover), np.array([30, 38, 60], dtype=np.uint8)))
    cover = ImageEnhance.Color(cover).enhance(1.12)
    cover.save(OUT / (STEM + '_cover.jpg'), quality=95)

    cuts[2].update(
        source=str(graphic_path),
        video=True,
        upscale=1.,
        framing={
            'offset': 0,
            'mode': 'cover',
            'original_plate': str(path('weic2310a_unannotated.png')),
            'own_render': 'sole teaching graphic: four PIA18033 Earths at 12,756/51,118 of the measured weic2310a equatorial diameter, gliding in and lining up',
            'native_upscale': cuts[2]['upscale'], 'earth_diameter_px_at_cut': U_EQ * KM_E / KM_U, 'uranus_equatorial_px_at_cut': U_EQ, 'uranus_horizontal_px_at_cut': 748,
        },
    )
    pool.append(dict(
        file=str(graphic_path),
        source=str(graphic_path),
        title='Own code graphic: Earth/Uranus true-scale width comparison, plates weic2310a and PIA18033',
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
