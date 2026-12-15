"""J5975: every-frame composited R02 floor (grain noise=alls=3 + the builder's own v03 caption chunks), unchanged floors."""
import importlib.util, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
wt, src, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
sys.path.insert(0, str(wt/'scripts'))
import polish_gate as pg
b_path = next((wt/'02_Video-Projects').glob('034*/10_Shorts/short05*/_build_*_v03.py'))
spec = importlib.util.spec_from_file_location('b', b_path); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
words_doc, words, last_end = b.load_words(wt/b.WORDS_REL)
caps = [c for c in b.caption_chunks(words, last_end) if c['e'] > 74/30 and c['s'] < 141/30]
td = Path(tempfile.mkdtemp(prefix='J5975-comp-'))
inputs = ['-i', src]; fc = [f"[0:v]{b.R02_OBS_FILTER},noise=alls=3:allf=t,setpts=PTS-STARTPTS[v0]"]
last = 'v0'
for k, c in enumerate(caps):
    png = td/f'cap{k}.png'; b.make_caption(png, c['text'])
    inputs += ['-loop', '1', '-i', str(png)]
    s, e = max(b.HOOK_END, round(max(b.HOOK_END, c['s']), 2)) - 74/30, c['e'] - 74/30
    fc.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{s:.4f},{e:.4f})'[v{k+1}]"); last = f'v{k+1}'
fc.append(f"[{last}]scale=960:540,format=gray[g]")
raw = subprocess.run(['ffmpeg','-nostdin','-v','error',*inputs,'-filter_complex',';'.join(fc),'-map','[g]',
                      '-frames:v','67','-f','rawvideo','-'],capture_output=True,check=True).stdout
fr = np.frombuffer(raw,np.uint8).reshape(-1,540,960); assert len(fr)==67
s=[]
for i,g in enumerate(fr):
    g=g.astype(np.float32); std=round(float(g.std()),2); edge=round(pg.edge_density(g),4)
    s.append(dict(frame=i, timeline_frame=74+i, std=std, edge=edge, fails_absolute_floor=std<pg.STD_FLOOR and edge<pg.EDGE_FLOOR))
rep=dict(basis='R02 recipe + noise=alls=3:allf=t grain + builder v03 caption chunks over 2.466667-4.70 s; no hook/title (they end 2.20 s / start 9.50 s)',
         captions=[dict(text=c['text'],start=c['s'],end=c['e']) for c in caps],
         thresholds=dict(std=pg.STD_FLOOR, edge=pg.EDGE_FLOOR), frames=67, failed=sum(x['fails_absolute_floor'] for x in s),
         min_std=min(x['std'] for x in s), min_edge=min(x['edge'] for x in s), samples=s)
out.write_text(json.dumps(rep,indent=1)+'\n'); print({k:v for k,v in rep.items() if k!='samples'})
