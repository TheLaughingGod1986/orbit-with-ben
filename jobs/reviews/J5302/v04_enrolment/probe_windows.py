"""Bounded J5958 repair scope: exactly three existing flyby windows, no master."""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/'scripts'));import polish_gate as pg
p=argparse.ArgumentParser();p.add_argument('--film',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
src=next((a.film/'07_Edit-Project/harvest_v01/matched').glob('*Pluto_Flyby*'))
filt="scale=3456:1944:flags=lanczos,fps=30,crop=1080:1920:x='1180-100*min(n,66)/66':y=12,setsar=1/1"
rows=[]
for off in [26,30,34]:
 raw=subprocess.run(['ffmpeg','-v','error','-ss',str(off),'-i',str(src),'-vf',filt+',scale=960:540,format=gray','-frames:v','67','-f','rawvideo','-'],capture_output=True,check=True).stdout
 fr=np.frombuffer(raw,np.uint8).reshape(-1,540,960)
 samples=[dict(frame=i,std=round(float(g.std()),2),edge=round(pg.edge_density(g.astype(np.float32)),4)) for i,g in enumerate(fr)]
 failed=[s['frame'] for s in samples if s['std']<pg.STD_FLOOR and s['edge']<pg.EDGE_FLOOR]
 rows.append(dict(offset=off,frames=len(fr),filters=filt,samples=samples,failed_frames=failed))
 print(off,'fail',len(failed),'minstd',min(s['std'] for s in samples),flush=True)
with a.out.open('x') as f: f.write(json.dumps(rows,indent=2)+'\n')
