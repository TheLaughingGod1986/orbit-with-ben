"""Three bounded source/crop probes; no source mutation, generation or sound."""
from pathlib import Path
import json,subprocess,hashlib
import numpy as np
from PIL import Image,ImageEnhance
ROOT=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01')
OUT=Path('/Volumes/MiniWork/scratch/J4400-probes');OUT.mkdir(exist_ok=True)
rows=json.loads(Path(__file__).with_name('candidates.json').read_text())
for row in rows:
 p=ROOT/row['source'];im=Image.open(p).convert('RGB');iw,ih=im.size
 row['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();row['dimensions']=[iw,ih]
 dest=OUT/(row['key']+'.mp4');proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','pipe:0','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(dest)],stdin=subprocess.PIPE)
 for f in range(31):
  t=f/24;z=row['z']*(1+.16*min(t,1));ch=ih/z;cw=ch*1080/1920;x=iw*row['cx']-cw/2;y=ih*row['cy']-ch/2
  frame=im.transform((1080,1920),Image.Transform.EXTENT,(x,y,x+cw,y+ch),Image.Resampling.BICUBIC)
  ar=np.asarray(frame,dtype=np.float32);xx=np.arange(1080)[None,:,None];light=1+.22*np.clip((t*700-xx)/200,0,1)
  frame=Image.fromarray(np.clip(ar*light,0,255).astype('uint8'))
  if f in (0,12,24):frame.save(OUT/f'{row["key"]}_{f:02}.png')
  proc.stdin.write(frame.tobytes())
 proc.stdin.close();assert proc.wait()==0
 row['probe']=str(dest);row['probe_sha256']=hashlib.sha256(dest.read_bytes()).hexdigest()
 row['move']='16% scale by 1.0s, moving light sweep by 0.5s; no motion perception claimed'
(OUT/'results.json').write_text(json.dumps(rows,indent=2))
Path(__file__).with_name('probe_results.json').write_text(json.dumps(rows,indent=2))
print(OUT)
