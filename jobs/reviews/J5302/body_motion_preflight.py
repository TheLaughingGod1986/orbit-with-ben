"""Bounded contiguous R02/R02b sample; never a production master."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'scripts'))
import terminal_loop as loop

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--film',type=Path,required=True); p.add_argument('--out',type=Path,required=True)
 a=p.parse_args(); film=a.film.resolve(strict=True)
 pool=json.loads((film/'07_Edit-Project/HARVEST_POOL_v01.json').read_text())
 assets=[x for x in pool['assets'] if 'Pluto_Flyby_14' in x['local_path']]
 assert len(assets)==1
 src=Path(assets[0]['local_path']).resolve(strict=True)
 assert src.is_relative_to(film)
 assert loop.digest(src)=='993979846dcbf0246a34de47af1bc5e7ed96fd10322e235681af8c8df82269ca'
 a.out.mkdir(parents=True,exist_ok=False)
 # One decode/scale/crop clock for all 91 frames. Splitting the resulting strip
 # at frame 67 cannot reset source time, crop interpolation or fps phase.
 filters="scale=3456:1944:flags=lanczos,fps=30,crop=1080:1920:x='1180-100*min(n,66)/66':y=12,setsar=1/1"
 dest=a.out/'r02_r02b_contiguous.mp4'
 subprocess.run(['ffmpeg','-nostdin','-n','-v','error','-ss','40','-i',str(src),
  '-vf',filters,'-frames:v','91','-an','-c:v','libx264','-crf','15','-preset','fast',str(dest)],check=True,timeout=120)
 probe=loop.probe(dest); assert abs(float(probe['format']['duration'])-91/30)<.002
 report=dict(status='BODY SAMPLE ONLY; NOT ENROLLED OR APPROVED',source=src.name,
  source_sha256=loop.digest(src),sample_sha256=loop.digest(dest),probe=probe,
  filters=filters,source_start_s=40,frames=91,split_frame=67,
  r02_crop_x=[1180,1080],r02b_crop_x=[1080,1080],
  r02b_source_start_s=40+67/30,source_end_s=40+91/30,
  framing_change='Native Lanczos strip replaces inherited PIL grading; independent picture review required',
  pending=['Integrate this single strip into portable builder','Inspect full-size boundary frames',
   'Exact full cuts and independent duration enrollment review before production'])
 (a.out/'BODY_MOTION.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__': main()
