"""J5999: every-frame R02 floor, bare and credited composite (grain + builder caption chunks + ESO credit), unchanged floors.

Usage: credited_r02.py <worktree> <hash-verified ESO read copy> <out dir>
Writes R02_BARE_FLOOR.json, R02_CREDITED_FLOOR.json, CREDIT_PLACEMENT.json and phone stills. No NAS write.
"""
import hashlib, importlib.util, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
wt, src, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(wt/'scripts'))
import polish_gate as pg
b_path = next((wt/'02_Video-Projects').glob('034*/10_Shorts/short05*/_build_*_v03.py'))
spec = importlib.util.spec_from_file_location('b', b_path); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
assert hashlib.sha256(src.read_bytes()).hexdigest() == b.R02_OBS_SHA
A, Z = 74, 141
words_doc, words, last_end = b.load_words(wt/b.WORDS_REL)
caps = [c for c in b.caption_chunks(words, last_end) if c['e'] > A/30 and c['s'] < Z/30]
td = Path(tempfile.mkdtemp(prefix='J5999-comp-', dir=str(out.parent)))
credit = b.make_credit(td/'credit.png')

def frames(fc_tail, extra_inputs, gray=True, size='960:540'):
    fmt = 'format=gray' if gray else 'format=rgb24'
    fc = [f"[0:v]{b.R02_OBS_FILTER}{fc_tail[0]}[v0]"] + fc_tail[1] + [f"[{fc_tail[2]}]scale={size},{fmt}[g]"]
    raw = subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(src),*extra_inputs,'-filter_complex',';'.join(fc),
                          '-map','[g]','-frames:v','67','-f','rawvideo','-'],capture_output=True,check=True).stdout
    w, h = map(int, size.split(':'))
    return np.frombuffer(raw,np.uint8).reshape(67,h,w,*(() if gray else (3,)))

def chain(with_overlays):
    inputs, fc, last = [], [], 'v0'
    if not with_overlays:
        return ('', [], 'v0'), []
    k = 0
    for c in caps:
        png = td/f'cap{k}.png'; b.make_caption(png, c['text'])
        inputs += ['-loop','1','-i',str(png)]
        s = max(b.HOOK_END, round(max(b.HOOK_END, c['s']), 2)) - A/30; e = c['e'] - A/30
        fc.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{s:.4f},{e:.4f})'[c{k}]"); last = f'c{k}'; k += 1
    inputs += ['-loop','1','-i',str(td/'credit.png')]
    fc.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,0,{(Z-A)/30:.4f})'[cr]"); last = 'cr'
    return (',noise=alls=3:allf=t,setpts=PTS-STARTPTS', fc, last), inputs

def measure(fr, basis):
    s = []
    for i, g in enumerate(fr):
        g = g.astype(np.float32); std = round(float(g.std()),2); edge = round(pg.edge_density(g),4)
        s.append(dict(frame=i, timeline_frame=A+i, std=std, edge=edge, fails_absolute_floor=std<pg.STD_FLOOR and edge<pg.EDGE_FLOOR))
    return dict(basis=basis, thresholds=dict(std=pg.STD_FLOOR, edge=pg.EDGE_FLOOR, rule='FAIL only when both below'),
                frames=len(s), distinct_frames=len({hashlib.sha256(x.tobytes()).hexdigest() for x in fr}),
                failed=sum(x['fails_absolute_floor'] for x in s), min_std=min(x['std'] for x in s),
                max_std=max(x['std'] for x in s), min_edge=min(x['edge'] for x in s), samples=s)

bare = measure(frames(*chain(False)), 'R02 recipe only (no grain/overlays), 960x540 gray, source frames 0-66')
c_tail, c_in = chain(True)
cred = measure(frames(c_tail, c_in), 'R02 recipe + noise=alls=3:allf=t + builder caption chunks + ESO/B. Tafreshi credit layer, 960x540 gray')
cred['captions'] = [dict(text=c['text'], start=c['s'], end=c['e']) for c in caps]
(out/'R02_BARE_FLOOR.json').write_text(json.dumps(bare, indent=1)+'\n')
(out/'R02_CREDITED_FLOOR.json').write_text(json.dumps(cred, indent=1)+'\n')

# Placement: credit box vs caption boxes, Shorts UI zones and the telescope (dome) per frame.
cap_boxes = []
for k, c in enumerate(caps):
    cap_boxes.append(dict(text=c['text'], bbox=b.make_caption(td/f'capbb{k}.png', c['text'])))
full = frames(('', [], 'v0'), [], gray=False, size='1080:1920')
x0, y0, x1, y1 = credit['bbox']
# Telescope: highest point of the truss/dome read from the 270x480 stills of frames 0/33/66 (bare3 sheet):
# frame 0 truss top ~y172/480 -> 688 px at 1080x1920 (frames 33/66 lower, ~720). Read by eye from stills, not motion.
tops = [688]
# Luma of the backdrop under the credit box (stroke/fill contrast context).
under = [float(f[y0:y1, x0:x1].astype(np.float32).mean()) for f in full]
ui = {'top_bar_y_max': 160, 'right_rail_x_min': 900, 'right_rail_y_min': 960, 'bottom_meta_y_min': 1500}
place = dict(credit=credit, credit_layer=b.R02_CREDIT, window_frames=[A, Z-1], captions=cap_boxes,
             caption_min_top=min(c['bbox'][1] for c in cap_boxes) if cap_boxes else None,
             telescope_top_y_from_stills=688, gap_to_telescope_px=688 - y1,
             gap_to_captions_px=(min(c['bbox'][1] for c in cap_boxes) - y1) if cap_boxes else None,
             shorts_ui_zones_assumed=ui,
             clear_of_ui=bool(y0 > ui['top_bar_y_max'] and x1 < ui['right_rail_x_min'] and y1 < ui['bottom_meta_y_min']),
             backdrop_mean_luma_under_credit=dict(min=round(min(under),1), max=round(max(under),1)),
             phone_scale=dict(size='270x480', credit_cap_height_px=round(credit['cap_height_px']*0.25,1)))
(out/'CREDIT_PLACEMENT.json').write_text(json.dumps(place, indent=1)+'\n')

# Phone stills: composited (no grain) frames 0/33/66 of R02 at 270x480, and a 2x detail crop of the credit.
cf = frames((',setpts=PTS-STARTPTS', c_tail[1], c_tail[2]), c_in, gray=False, size='1080:1920')
ph = [Image.fromarray(cf[i]).resize((270,480), Image.LANCZOS) for i in (0,33,66)]
sheet = Image.new('RGB', (270*3+20, 480), (0,0,0))
for j, im in enumerate(ph): sheet.paste(im, (j*280, 0))
sheet.save(out/'R02_CREDITED_PHONE_f74_f107_f140.png')
Image.fromarray(cf[33]).resize((270,480), Image.LANCZOS).crop((0,60,200,110)).resize((400,100), Image.NEAREST).save(out/'R02_CREDIT_PHONE_DETAIL_f107.png')
print(json.dumps({'bare': {k: bare[k] for k in ('frames','distinct_frames','failed','min_std','min_edge')},
                  'credited': {k: cred[k] for k in ('frames','distinct_frames','failed','min_std','min_edge')},
                  'place': {k: place[k] for k in ('credit','caption_min_top','telescope_top_y_from_stills','gap_to_telescope_px','gap_to_captions_px','clear_of_ui','backdrop_mean_luma_under_credit')}}, indent=1))
