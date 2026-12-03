import sys,subprocess as sp,numpy as np
sys.path.insert(0,'/Users/benjaminoats/YouTube/orbit-with-ben/scripts')
import polish_gate
from PIL import Image,ImageEnhance
W,H,FPS=1080,1920,24
im=Image.open('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01/PIA02963_borderless.jpg').convert('RGB');iw,ih=im.size
def make(name,pan,band,zr):
  out=f'{name}.mp4'
  p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=sp.PIPE)
  for f in range(60):
    t=f/FPS;z=1.95*(1+zr*t);ch=min(ih,iw*H/W)/z;cw=ch*W/H;cx=iw*.5+pan*t/z;cy=ih*.5
    x=max(0,min(iw-cw,cx-cw/2));y=max(0,min(ih-ch,cy-ch/2))
    fr=im.transform((W,H),Image.Transform.EXTENT,(x,y,x+cw,y+ch),Image.Resampling.BICUBIC)
    fr=ImageEnhance.Color(fr).enhance(1.12)
    if band:
      ar=np.asarray(fr,dtype=np.float32);xx=np.arange(W)[None,:,None];light=1+.22*np.clip((t*700-xx)/200,0,1)
      fr=Image.fromarray(np.clip(ar*light,0,255).astype('uint8'))
    p.stdin.write(fr.tobytes())
  p.stdin.close();p.wait()
  j=polish_gate.jitter(out,0.45,2.05,(W,H));print(name,{k:j[k] for k in ('fail','max_off_trend_px','reversals')} if j else j,flush=True)
for args in [("pan35",35,1,.12),("pan20",20,1,.12),("pan70_z18",70,1,.18)]:make(*args)
