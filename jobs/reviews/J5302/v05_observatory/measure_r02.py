"""J5975: every-frame bare floor for candidate R02 (ESO uhd_yb_paranal_02), unchanged polish_gate floors."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'scripts'))
import polish_gate as pg
src, cropx, start, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
VF = (f"select='gte(n\\,{start})',setpts=N/30/TB,scale=3413:1920:flags=lanczos,"
      f"crop=1080:1920:{cropx}:0,setsar=1/1,fps=30")
raw = subprocess.run(['ffmpeg','-nostdin','-v','error','-i',src,'-vf',VF+',scale=960:540,format=gray',
                      '-frames:v','67','-f','rawvideo','-'],capture_output=True,check=True).stdout
fr = np.frombuffer(raw,np.uint8).reshape(-1,540,960)
assert len(fr)==67, len(fr)
s=[]
for i,g in enumerate(fr):
    g=g.astype(np.float32); std=round(float(g.std()),2); edge=round(pg.edge_density(g),4)
    s.append(dict(frame=i, timeline_s=round((74+i)/30,6), source_frame=start+i, std=std, edge=edge,
                  fails_absolute_floor=std<pg.STD_FLOOR and edge<pg.EDGE_FLOOR))
rep=dict(filter=VF, thresholds=dict(std=pg.STD_FLOOR, edge=pg.EDGE_FLOOR), frames=67,
         failed=sum(x['fails_absolute_floor'] for x in s),
         min_std=min(x['std'] for x in s), max_std=max(x['std'] for x in s),
         min_edge=min(x['edge'] for x in s), samples=s)
out.write_text(json.dumps(rep,indent=1)+'\n')
print({k:v for k,v in rep.items() if k!='samples'})
