"""J5999 (from J5957 check_floor.py, v05 + ESO R02) source-window floor evidence; bounded samples only, no master or NAS write.

Run with --film FILM --scratch the completed fresh v05 prep directory --r02-source the hash-verified ESO read copy.
Checks every frame of every row source window.
Still rows use the builder's exact image pipeline, intercepted before encoding.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'scripts'))
import polish_gate as pg


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--film', type=Path, required=True)
    p.add_argument('--scratch', type=Path, required=True)
    p.add_argument('--r02-source', type=Path, required=True)
    a = p.parse_args()
    build = next((ROOT/'02_Video-Projects').glob('034*/10_Shorts/short05*/_build_*_v03.py'))
    spec = importlib.util.spec_from_file_location('pluto_builder', build)
    b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
    b.configure_v05_preparation(a.r02_source)
    film = a.film.resolve(strict=True); scratch = a.scratch.resolve(strict=True)
    pool = b.resolve_pool(film); pool[b.R02_OBS_NAME] = b.R02_OBS_SOURCE; locked = b.verify_locked_inputs(film, pool)
    cuts, decl, _ = b.build_exact_contract(film, pool, locked)
    rows = []
    for shot, cut in zip(b.SHOT_PLAN, cuts):
        count = shot['frames']; indices = list(range(count))
        samples = []
        def measure(gray, index):
            std = round(float(gray.std()), 2); edge = round(pg.edge_density(gray), 4)
            samples.append(dict(frame=index, timeline_s=round(cut['timeline_in']+index/30,6),
                std=std, edge=edge, fails_absolute_floor=std < pg.STD_FLOOR and edge < pg.EDGE_FLOOR))
        row = shot['row']
        if shot['kind'] == 'still_cover':
            def intercept(frames, dest):
                for i in indices:
                    # Same ffmpeg scale/gray conversion as polish_gate.frame_gray.
                    raw = subprocess.run(['ffmpeg','-v','error','-f','rawvideo','-pixel_format','rgb24',
                        '-video_size','1080x1920','-i','-','-frames:v','1','-vf','scale=960:540,format=gray',
                        '-f','rawvideo','-'],input=frames[i].convert('RGB').tobytes(),capture_output=True,check=True).stdout
                    measure(np.frombuffer(raw,np.uint8).reshape(540,960).astype(np.float32),i)
            b.pipe_frames = intercept
            b.render_still_cover(shot, scratch/'unused.mp4', pool)
            basis = 'Exact builder still crop, grade, starfield and push, before encoding; no captions/title'
        elif row == 'R02':
            # Decode the complete prescribed 67-frame pan so n never resets at a sample.
            raw = subprocess.run(['ffmpeg','-v','error','-i',str(b.R02_OBS_SOURCE),
                '-vf',b.R02_OBS_FILTER+',scale=960:540,format=gray','-frames:v','67',
                '-f','rawvideo','-'],capture_output=True,check=True).stdout
            frames = np.frombuffer(raw,np.uint8).reshape(-1,540,960)
            assert len(frames) == 67
            for i in indices: measure(frames[i].astype(np.float32), i)
            basis = 'Exact 67-frame ESO R02 recipe from the hash-verified read copy, before encoding; no captions/credit (credited composite: R02_CREDITED_FLOOR.json)'
        else:
            video = scratch/({'R01':'r01_raw.mp4','R08':'r08_raw.mp4'}.get(row,b.GRAPHIC_NAME))
            if row == 'R03': indices = list(range(count))
            raw = subprocess.run(['ffmpeg','-v','error','-i',str(video),
                '-vf','scale=960:540,format=gray','-f','rawvideo','-'],capture_output=True,check=True).stdout
            frames = np.frombuffer(raw,np.uint8).reshape(-1,540,960)
            assert len(frames) == count, (row, len(frames), count)
            for i in indices: measure(frames[i].astype(np.float32), i)
            basis = 'Scratch source-window component, no master overlays'
        midpoint = next(s for s in samples if s['frame']==count//2)
        rows.append(dict(row=row, timeline_in=cut['timeline_in'], timeline_out=cut['timeline_out'],
            basis=basis, midpoint=midpoint, samples=samples,
            failed_samples=sum(s['fails_absolute_floor'] for s in samples)))
    report = dict(status='SOURCE-WINDOW LOW-DETAIL CHECK ONLY; NOT A MASTER POLISH PASS',
        thresholds=dict(std=pg.STD_FLOOR,edge=pg.EDGE_FLOOR,rule='FAIL only when both rounded values are below floors'),
        rows=rows, midpoint_failures=sum(r['midpoint']['fails_absolute_floor'] for r in rows),
        sampled_failures=sum(r['failed_samples'] for r in rows))
    dest=scratch/'FULL_SOURCE_WINDOW_FLOOR.json'
    if dest.exists(): raise FileExistsError(dest)
    dest.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    for r in rows: print(r['row'],r['midpoint'],'sample failures',r['failed_samples'])

if __name__=='__main__': main()
