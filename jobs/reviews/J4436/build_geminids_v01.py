#!/usr/bin/env python3
"""J4436 Geminids dated Short v01: locked v05 words on J4435 v03 take, J4441 cleared intervals, own Shot 2 graphic. GBP0."""
import hashlib, json, math, subprocess as sp, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
REPO = Path(__file__).resolve().parents[3]
VER = 'v01'
STEM = f'owb_dated_2026_12_14_geminids_{VER}'
SCR = Path('/Volumes/MiniWork/scratch'); B = SCR / 'J4436-build'
FILM = Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids')
PROOF = FILM / 'j4049_build'
VO = FILM / '02_Voiceover/j4435_v03/geminids_vo_v03.wav'
NASA = SCR / 'j4041-meteor-clips/nasa_288_orig.mp4'
ESO = SCR / 'j4014-eso-clips'
EARTH = Path('/Users/benjaminoats/YouTube/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/07_Edit-Project/harvest_v01/blue_marble.jpg')
SUN = EARTH.with_name('sdo_hmi_continuum.jpg')
BEDSRC = Path('/Users/benjaminoats/YouTube/orbit-with-ben/00_Brand/Channel-Setup/audits/STANDALONE_SHORTS_TEST_2026-10/05_Music/owb-standalone-shorts_score_bed_v01.mp3')
HEAVY = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
W, H, FPS, N, SR = 1080, 1920, 30, 540, 48000
SHA = {NASA: 'a94683ce', ESO/'Geminidstimelapse3_uhd.mp4': '52d4c273', ESO/'Geminidstimelapse4_uhd.mp4': '581004f5',
       ESO/'Geminidstimelapse7_uhd.mp4': 'eab447b1', VO: 'e38f100a'}
G1 = 'crop=534:950:940:0,scale=1080:1920:flags=lanczos,eq=contrast=1.22:brightness=0.06:gamma=1.25:saturation=1.15,hqdn3d=1.5:1.5:3:3'
G5 = "crop=608:1080:590:0,scale=1080:1920:flags=lanczos,hqdn3d=1.5:1.5:3:3,curves=all='0/0.02 0.05/0.11 0.14/0.35 0.35/0.72 1/1',eq=saturation=1.20"
GE = 'crop=1215:2160:1312:0,scale=1080:1920:flags=lanczos'
# shot, first frame, last frame (exclusive), source, offset, upscale
SHOTS = [(1, 0, 72, '288_ISSMeteorGeminids', 71.10, 2.02), (2, 72, 207, 'code_graphic_geminids_s02_v01', 0, 1.0),
         (3, 207, 291, 'Geminidstimelapse7', 0, .889), (4, 291, 396, 'Geminidstimelapse3', 6.0, .889),
         (5, 396, 508, '288_ISSMeteorGeminids', 115.80, 1.778), (6, 508, 540, 'Geminidstimelapse4', 12.0, .889)]
OV_T = 16.25
def run(c): sp.run([str(x) for x in c], check=True)
def f(sz): return ImageFont.truetype(HEAVY, sz)
def ease(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def label(d, xy, t, sz, fill, anchor='mm', a=1):
    d.text(xy, t, font=f(sz), anchor=anchor, fill=(*fill, int(255*a)), stroke_width=max(5, sz//12), stroke_fill=(5, 10, 22, int(255*a)))
YEL, WHT = (255, 224, 0), (255, 255, 255)

def body(p, size, thr=14):
    im = Image.open(p).convert('RGB'); im.thumbnail((1400, 1400))
    a = np.asarray(im.convert('L')); m = a > thr
    ys = np.where(m.mean(1) > .05)[0]; xs = np.where(m.mean(0) > .05)[0]
    cx, cy = (xs[0]+xs[-1])/2, (ys[0]+ys[-1])/2; r = min(xs[-1]-xs[0], ys[-1]-ys[0])/2*.985
    im = im.crop((int(cx-r), int(cy-r), int(cx+r), int(cy+r))).resize((size*2, size*2), Image.LANCZOS)
    mk = Image.new('L', im.size); ImageDraw.Draw(mk).ellipse((2, 2, size*2-3, size*2-3), fill=255)
    im.putalpha(mk); return im.resize((size, size), Image.LANCZOS)

RNG = np.random.default_rng(3200)
LAT = RNG.uniform(-1, 1, (64, 64, 64))
def vnoise(P):
    i0 = np.floor(P).astype(int); fr = P-i0; fr = fr*fr*fr*(fr*(fr*6-15)+10); o = 0
    for c in range(8):
        b = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); w = np.prod(np.where(b, fr, 1-fr), -1); q = (i0+b) & 63
        o = o+w*LAT[q[..., 0], q[..., 1], q[..., 2]]
    return o
CR = [(v/np.linalg.norm(v), r) for v, r in zip(RNG.normal(size=(60, 3)), RNG.uniform(.03, .24, 60)**1.15)]
def rock(wd, ht, ang):
    yy, xx = np.mgrid[-1:1:ht*1j, -1:1:wd*1j]*1.06
    # lumpy silhouette
    th = np.arctan2(yy, xx); lump = 1 + .035*np.sin(2*th+1+ang*.5) + .025*np.sin(3*th+2.1+ang) + .014*np.sin(7*th+ang*2)
    X, Y = xx/lump, yy/lump; r2 = X*X+Y*Y; ins = r2 < 1; Z = np.sqrt(np.clip(1-r2, 0, 1))
    c, s = math.cos(ang), math.sin(ang); P = np.stack([X*c+Z*s, Y, -X*s+Z*c], -1)
    hgt = np.zeros_like(X); alb = np.zeros_like(X)
    for k in (1.7, 3.3, 6.5, 13, 27, 51):
        Q = P@np.array([[.8, .6, 0], [-.48, .64, .6], [.36, -.48, .8]])*k+k*7.3
        w = vnoise(Q); hgt += w*.17/k**.9; alb += w*.6
    for v, r in CR:
        d = np.sqrt(np.clip(2-2*(P@v), 0, None))/r
        hgt += r*.13*(np.where(d < 1, (d*d-1), 0) + .35*np.exp(-((d-1.05)/.16)**2))
    gx = np.gradient(hgt, axis=1)*(wd/2.12); gy = np.gradient(hgt, axis=0)*(ht/2.12)
    n = np.stack([X-gx*.9, Y-gy*.9, Z+.02], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    L = np.array([-.62, -.5, .60]); L /= np.linalg.norm(L)
    sh = np.clip(n@L, 0, 1)**.85*1.0+.13; base = np.array([176, 168, 162])
    rgb = np.clip(base*(sh*(1+.10*alb))[..., None], 0, 255)
    al = np.clip((1-np.sqrt(r2))*wd/4, 0, 1)*255*ins
    return Image.fromarray(np.dstack([rgb, al]).astype('uint8'), 'RGBA')

def grid():
    yy, xx = np.mgrid[0:H, 0:W]; g = np.exp(-(((xx-520)/700)**2+((yy-860)/900)**2))
    a = np.stack([36+24*g, 58+36*g, 104+52*g], -1); im = Image.fromarray(a.astype('uint8')); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line((x, 0, x, H), fill=(70, 102, 160), width=3)
    for y in range(0, H, 120): d.line((0, y, W, y), fill=(70, 102, 160), width=3)
    im = im.filter(ImageFilter.GaussianBlur(4)).convert('RGBA'); r = np.random.default_rng(7)
    d = ImageDraw.Draw(im)
    for _ in range(620):
        x, y, q = r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3.2); d.ellipse((x-q, y-q, x+q, y+q), fill=(175, 195, 235, 255))
    return im

def shot2():
    d2 = B/'s02'; d2.mkdir(exist_ok=True); bg = grid()
    AU = 330; S = np.array([570., 810.]); a, e = 1.271, .890; tilt = math.radians(62)
    ct, st = math.cos(tilt), math.sin(tilt)
    def orb(E):
        x = -a*(math.cos(E)-e); y = a*math.sqrt(1-e*e)*math.sin(E)
        return S+AU*np.array([x*ct-y*st, x*st+y*ct])
    ring = [orb(2*math.pi*i/400) for i in range(401)]
    r = np.random.default_rng(11)
    grit = [(E, *(r.normal(0, 7, 2)), r.uniform(1.6, 4.2), int(r.uniform(120, 215))) for E in r.uniform(0, 2*math.pi, 520)]
    sun, ear = body(SUN, 150, 40), body(EARTH, 104, 16)
    sl = np.asarray(sun.convert('RGB').convert('L')).astype(float); ok = np.asarray(sun.split()[3]) > 0; lo, hi = np.percentile(sl[ok], (1, 99)); sl = np.clip((sl-lo)/(hi-lo+1e-6), 0, 1)[..., None]
    yy, xx = np.mgrid[-1:1:150j, -1:1:150j]; mu = np.sqrt(np.clip(1-xx*xx-yy*yy, 0, 1))[..., None]; gr = vnoise(np.dstack([xx*17+20.4, yy*17+23.7, xx*0+3.3]))[..., None]
    sun = Image.fromarray(np.dstack([np.clip(np.array([255, 186, 66])*(.45+.55*mu)*(.72+.34*sl+.10*gr), 0, 255), np.asarray(sun.split()[3])]).astype('uint8'), 'RGBA')
    glow = Image.new('RGBA', (460, 460), (255, 196, 100, 255)); gg = np.mgrid[-1:1:460j, -1:1:460j]; rr = np.hypot(*gg)
    
    ga = Image.fromarray((np.clip(1-rr, 0, 1)**2.2*190).astype('uint8')); glow.putalpha(ga)
    sm = rock(64, 56, .4); total = 135
    for i in range(total):
        t = i/FPS; film = 2.4+t
        beat = ease((film-4.45)/.4)     # 0 = orbit, 1 = scale
        fr = bg.copy()
        if beat < 1:
            ly = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ly)
            d.ellipse((S[0]-AU, S[1]-AU, S[0]+AU, S[1]+AU), outline=(120, 190, 255, 255), width=5)
            prog = ease((t+.15)/1.3); Eh = math.pi*1.02 + prog*1.0+ t*.28     # inbound through Earth's distance
            d.line([tuple(p) for p in ring], fill=(255, 224, 0, 125), width=3)
            for E, dx, dy, q, al in grit:
                if E <= Eh or t > .0:
                    if ((E-Eh) % (2*math.pi)) > 2*math.pi-(2.2+3.6*prog):
                        x, y = orb(E)+(dx, dy); d.ellipse((x-q, y-q, x+q, y+q), fill=(225, 200, 165, al))
            ly.alpha_composite(glow, (int(S[0]-230), int(S[1]-230))); ly.alpha_composite(sun, (int(S[0]-75), int(S[1]-75)))
            th = math.radians(-20-t*6); ex = S+AU*np.array([math.cos(th), math.sin(th)]); ly.alpha_composite(ear, (int(ex[0]-52), int(ex[1]-52)))
            p = orb(Eh); ly.alpha_composite(sm, (int(p[0]-32), int(p[1]-28)))
            d = ImageDraw.Draw(ly); al = ease((film-2.45)/.3)
            label(d, (ex[0]-62, ex[1]), 'EARTH', 52, WHT, 'rm', al*(1-ease((film-4.25)/.2)))
            ap = ease((film-3.6)/.3)
            ap *= 1-ease((film-4.3)/.2)
            if ap:
                label(d, (130, 1165), '3200', 56, YEL, 'lm', ap); label(d, (130, 1234), 'PHAETHON', 56, YEL, 'lm', ap)
            if beat > 0:
                z = 1+.9*beat; w, h = W/z, H/z; cx, cy = (p*beat+np.array([540, 960])*(1-beat)); x0 = min(max(cx-w/2, 0), W-w); y0 = min(max(cy-h/2, 0), H-h)
                ly = ly.resize((W, H), Image.BILINEAR, box=(x0, y0, x0+w, y0+h))
                ly.putalpha(Image.eval(ly.split()[3], lambda v: int(v*(1-beat))))
            fr.alpha_composite(ly)
        if beat > 0:
            ly = Image.new('RGBA', (W, H)); sc = .55+.45*beat
            rk = rock(900, 780, .25+t*.10); ww, hh = int(900*sc), int(780*sc); rk = rk.resize((ww, hh), Image.LANCZOS)
            ly.alpha_composite(rk, (540-ww//2, 640-hh//2)); d = ImageDraw.Draw(ly)
            q = ease((film-4.72)/.3)
            if q:
                # rock's 900 px canvas spans 849 px of rock (1.06 padding): 60 pitches x 14.15 px
                x0 = 540-849/2; n = int(60*ease((film-4.85)/1.2)); pw = 849/60
                for k in range(n):
                    xa = x0+k*pw; d.rectangle((xa, 1056, xa+pw-1, 1072), fill=(46, 176, 74, 255) if k % 2 else (74, 208, 98, 255))
                    d.line((xa+pw/2, 1056, xa+pw/2, 1072), fill=(255, 255, 255, 235), width=2)
                d.rectangle((x0, 1053, x0+849, 1075), outline=(255, 255, 255, int(255*q)), width=3)
                for x in (x0, x0+849): d.line((x, 1034, x, 1094), fill=(255, 255, 255, int(255*q)), width=6)
            aq = ease((film-5.0)/.3); ak = ease((film-5.75)/.3)
            if aq: label(d, (540, 1150-16*(1-aq)), '~60 PITCHES', 88, YEL, 'mm', aq)
            if ak: label(d, (540, 1234-16*(1-ak)), '~6 KM ACROSS', 60, WHT, 'mm', ak)
            if beat < 1: ly.putalpha(Image.eval(ly.split()[3], lambda v: int(v*beat)))
            fr.alpha_composite(ly)
        fr.convert('RGB').save(d2/f'{i:04d}.png', compress_level=1)
    run(['ffmpeg', '-v', 'error', '-y', '-framerate', 30, '-i', d2/'%04d.png', '-vf', 'noise=alls=4:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv', '-frames:v', 135, '-c:v', 'libx264', '-preset', 'fast', '-crf', 10, B/'s2.mp4'])

def picture():
    for p, h in SHA.items(): assert hashlib.sha256(p.read_bytes()).hexdigest().startswith(h), p
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); sz = 96
    while d.textlength('40–50 AN HOUR', font=f(sz)) > 800: sz -= 1
    wt = d.textlength('40–50 AN HOUR', font=f(sz)); x = 540-wt/2; w1 = d.textlength('40–50', font=f(sz))
    kw = dict(font=f(sz), anchor='lt', stroke_width=9, stroke_fill='black')
    d.text((x, 1046), '40–50', fill='#FFE000', **kw); d.text((x+w1, 1046), ' AN HOUR', fill='white', **kw)
    d.text((540, 1156), 'DARK SKY', font=f(sz), anchor='mt', fill='white', stroke_width=9, stroke_fill='black')
    im.save(B/'answer.png'); print('answer', sz, im.getchannel('A').getbbox())
    tail = 'setsar=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
    for s, a, b, src, off, up in SHOTS:
        if s == 2: continue
        n = b-a; path = NASA if s in (1, 5) else ESO/f'{src}_uhd.mp4'; vf = {1: G1, 5: G5}.get(s, GE)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', off, '-i', path]; g = f'[0:v]{vf},fps=30,setsar=1[v]'
        if s != 5:
            cmd += ['-loop', 1, '-framerate', 30, '-i', PROOF/('caption.png' if s == 1 else 'credit.png')]
            g += ';[1:v]format=rgba' + (',fade=t=out:st=0.95:d=0.2:alpha=1' if s == 1 else '') + '[o];[v][o]overlay=0:0:shortest=1[v2]'
        else: g += ';[v]null[v2]'
        if s in (5, 6):
            k = 2 if s == 6 else 1; t0 = OV_T-a/FPS
            cmd += ['-loop', 1, '-framerate', 30, '-i', B/'answer.png']
            fade = f',fade=t=in:st={t0:.4f}:d=0.35:alpha=1' if s == 5 else ''
            ypos = f"if(lt(t,{t0+.35:.4f}),28*(1-max(0,t-{t0:.4f})/.35),0)" if s == 5 else '0'
            g += f";[{k}:v]format=rgba{fade}[o3];[v2][o3]overlay=x=0:y='{ypos}':eval=frame:shortest=1[v3]"
        else: g += ';[v2]null[v3]'
        g += f';[v3]{tail}[out]'
        run(cmd+['-filter_complex', g, '-map', '[out]', '-an', '-frames:v', n, '-c:v', 'libx264', '-preset', 'fast', '-crf', 10, B/f's{s}.mp4'])
    ins = sum([['-i', B/f's{s}.mp4'] for s in range(1, 7)], [])
    run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ''.join(f'[{i}:v]' for i in range(6))+'concat=n=6:v=1[c];[c]setpts=N/30/TB,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[o]',
         '-map', '[o]', '-r', 30, '-frames:v', N, '-c:v', 'libx264', '-preset', 'medium', '-crf', 15, '-pix_fmt', 'yuv420p', B/'picture.mp4'])

def audio():
    kit = FILM/'06_Sound-Effects/kit_v01'
    if not (kit/'sfx_kit_manifest.json').exists(): run([sys.executable, REPO/'scripts/sfx_kit.py', 'make', '--out-dir', kit])
    mus = FILM/'05_Music'; mus.mkdir(exist_ok=True)
    for n in (BEDSRC, BEDSRC.with_name(BEDSRC.stem+'_plan.json')):
        if not (mus/n.name).exists(): (mus/n.name).write_bytes(n.read_bytes())
    T = N/FPS; w = kit/'sfx_owb_whoosh_soft_v01.wav'; tk = kit/'sfx_owb_tick_ui_v01.wav'
    run(['ffmpeg', '-v', 'error', '-y', '-i', VO, '-af', f'atrim=start=0.03,asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo,apad,atrim=0:{T}', '-c:a', 'pcm_s24le', B/'stem_vo.wav'])
    hits = [(w, 0, -16)]+[(tk, t, -10) for t in (2.5, 3.65, 5.05, 16.25)]
    g = ';'.join(f'[{i}:a]volume={db}dB,adelay={int(t*1000)}:all=1[h{i}]' for i, (_, t, db) in enumerate(hits))
    run(['ffmpeg', '-v', 'error', '-y', *sum([['-i', p] for p, _, _ in hits], []), '-filter_complex', g+';'+''.join(f'[h{i}]' for i in range(len(hits)))+f'amix={len(hits)}:normalize=0,apad,atrim=0:{T}[a]', '-map', '[a]', '-ar', SR, '-c:a', 'pcm_s24le', B/'stem_sfx.wav'])
    run(['ffmpeg', '-v', 'error', '-y', '-ss', 8, '-t', T, '-i', mus/BEDSRC.name, '-i', B/'stem_vo.wav', '-filter_complex', f'[0:a]loudnorm=I=-37:TP=-9:LRA=11,aresample={SR}[b];[b][1:a]sidechaincompress=threshold=0.015:ratio=4:attack=15:release=200,afade=t=in:d=0.03,afade=t=out:st={T-.05}:d=0.05,apad,atrim=0:{T}[a]', '-map', '[a]', '-ar', SR, '-c:a', 'pcm_s24le', B/'stem_music.wav'])
    mix = '[0:a][1:a][2:a]amix=3:normalize=0'; st = sum([['-i', B/f'stem_{k}.wav'] for k in ('vo', 'sfx', 'music')], [])
    r = sp.run(['ffmpeg', '-hide_banner', '-nostats', *map(str, st), '-filter_complex', mix+',loudnorm=I=-14:TP=-2:LRA=11:print_format=json[a]', '-map', '[a]', '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr
    m = json.loads(r[r.rindex('{'):r.rindex('}')+1]); gain = -14-float(m['input_i'])
    for k in range(4):
        run(['ffmpeg', '-v', 'error', '-y', *st, '-filter_complex', mix+f',volume={gain:.3f}dB,aresample=192000,alimiter=limit=0.776:level=false:attack=3:release=60,aresample={SR}[a]', '-map', '[a]', '-c:a', 'pcm_s24le', B/'mix.wav'])
        e = sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(B/'mix.wav'), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        I = float(e.split('Integrated loudness:')[1].split('I:')[1].split()[0]); print('mix I', I, 'gain', gain)
        if abs(I+14) < .15: break
        gain += -14-I

def master():
    out = B/f'{STEM}.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-i', B/'picture.mp4', '-i', B/'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', N/FPS, '-movflags', '+faststart', out])
    tm = json.loads((VO.with_name('geminids_vo_v03_TIMING.json')).read_text())
    ws = [dict(word=x['text'], start=round(x['start']-.03, 3), end=round(x['end']-.03, 3)) for x in tm['words'] if x['type'] == 'word']
    (B/f'{STEM}_words.json').write_text(json.dumps(ws, indent=1))
    cuts = [dict(row=s, id=f'geminids_s0{s}', timeline_in=round(a/30, 4), timeline_out=round(b/30, 4), source=src, upscale=up, framing=dict(offset=off, upscale=up, mode='cover')) for s, a, b, src, off, up in SHOTS]
    (B/'cuts.json').write_text(json.dumps(cuts, indent=1))
    (B/'pool.json').write_text(json.dumps(json.loads((SCR/'j4044/shot5_final/pool.json').read_text())+[dict(id='code_graphic_geminids_s02_v01', title='Orbit With Ben own code graphic: Phaethon orbit and size')], indent=1))
    (B/f'{STEM}_meta.json').write_text(json.dumps(dict(stem=STEM, title='How Many Geminids Can You See on December 13?', hook_caption='HOW MANY METEORS?', hook_start_s=0.0, hook_end_s=1.15, answer_overlay_start_s=OV_T, vo=str(B/'stem_vo.wav'), words_file=str(B/f'{STEM}_words.json'), vo_s=17.76, last_word_end_s=ws[-1]['end'], answer_start_s=13.41, answer_share_pct=round(13.41/(N/FPS)*100, 2), tail_s=round(N/FPS-ws[-1]['end'], 3),
        spoken='How many Geminids can you see?\nThey\'re grit from asteroid Phaethon, almost sixty football pitches wide.\nEarth ploughs through its trail every year.\nPerfect skies give a hundred and twenty an hour.\nFrom somewhere dark, the night of the thirteenth, expect forty or fifty.'), indent=1))
if __name__ == '__main__':
    B.mkdir(exist_ok=True)
    for k in (sys.argv[1:] or ['shot2', 'picture', 'audio', 'master']): print(k, flush=True); globals()[k]()
