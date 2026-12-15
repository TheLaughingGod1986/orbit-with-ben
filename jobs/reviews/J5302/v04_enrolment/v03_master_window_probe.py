#!/usr/bin/env python3
"""J5957: every-frame polish floor numbers on the v03 MASTER (grain + captions, as the real gate sees it) for the
rows v04 keeps unchanged. R01/R02 and R04-R08 picture and overlays are the same timeline in v03 and v04.
  python3 v03_master_window_probe.py V03_MP4 > out.json"""
import json, sys, subprocess as sp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'scripts'))
import polish_gate as pg
mp4 = sys.argv[1]
raw = sp.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', f'scale={pg.W}:{pg.H},format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, pg.H, pg.W).astype(np.float32)
ROWS = [('R01', 0, 74), ('R02', 74, 141), ('v03 R02b (dropped)', 141, 165), ('v03 R03 (replaced)', 165, 279), ('R04', 279, 366),
        ('R05', 366, 477), ('R06', 477, 588), ('R07', 588, 692), ('R08', 692, 710)]
out = dict(video=Path(mp4).name, frames=len(fr), floor=dict(std=pg.STD_FLOOR, edge=pg.EDGE_FLOOR), rows=[])
for name, a, b in ROWS:
    st = [(n, float(fr[n].std()), pg.edge_density(fr[n])) for n in range(a, b)]
    fails = [n for n, s, e in st if s < pg.STD_FLOOR and e < pg.EDGE_FLOOR]
    out['rows'].append(dict(row=name, frames=[a, b - 1], std_min=round(min(s for _, s, _ in st), 2),
                            edge_min=round(min(e for _, _, e in st), 4), floor_fail_frames=len(fails),
                            floor_fail_first_last=[fails[0], fails[-1]] if fails else []))
print(json.dumps(out, indent=2))
