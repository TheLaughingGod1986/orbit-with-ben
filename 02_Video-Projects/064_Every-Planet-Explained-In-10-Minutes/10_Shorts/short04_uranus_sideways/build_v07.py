#!/usr/bin/env python3
"""J4396 existing-media candidate. No generation, publishing or source mutation.
Clause lifts need the accompanying Chief editorial ruling; no motion/audio perception claimed.
"""
import importlib.util,json,os,subprocess as sp,hashlib,math,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
REPO=Path(__file__).resolve().parents[4]
F='064_Every-Planet-Explained-In-10-Minutes'
ROOT=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects')
FILM=ROOT/F
REF=ROOT/'033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01'
WORK=Path(os.environ.get('STUDIO_SCRATCH','/Volumes/MiniWork/scratch'))/'J4396_064_v07'
OUT=WORK/'exports'
STEM='064_short04_uranus_sideways_v07'
W,H,FPS=1080,1920,24
sys.path.insert(0,str(REPO/'scripts'))
# Reuse the same film's established PCM mixing and AAC calibration functions.
base=REPO/'02_Video-Projects'/F/'10_Shorts/short02_venus_vs_uranus/_build_064_short02_venus_vs_uranus_v01.py'
spec=importlib.util.spec_from_file_location('house_builder',base); house=importlib.util.module_from_spec(spec);spec.loader.exec_module(house)
house.VO_WAV=FILM/'02_Voiceover/every_planet_explained_vo_v01.wav'
house.BED_MP3=FILM/'05_Music/every_planet_score_bed_v01.mp3'
house.TEACH_IN=16.1
# Remove only silence; preserve all spoken samples in these clauses.
WINDOWS=[(494.22,495.20),(495.30,496.48),(513.84,518.40),(518.92,521.40),(525.60,541.24)]
GAPS=[0,.18,0,.18]
STT=FILM/'02_Voiceover/stt/every_planet_explained_vo_v01/stt_raw.json'
raw=[w for w in json.loads(STT.read_text())['words'] if w.get('type')=='word']
words=[];slices=[];cursor=0.
for i,(a,b) in enumerate(WINDOWS):
 slices.append(dict(a=a,b=b,local=cursor,local_end=cursor+b-a,dur=b-a,seg_idx=i))
 for w in raw:
  if a<=w['start']<b:
   words.append(dict(w=w['text'],text=w['text'],s=w['start']-a+cursor,e=w['end']-a+cursor,start=w['start']-a+cursor,end=w['end']-a+cursor,src_start=w['start'],src_end=w['end']))
 cursor+=b-a+(GAPS[i] if i<len(GAPS) else 0)
N=math.ceil((cursor+.60)*FPS);TOTAL=N/FPS
LONG='Every Planet Explained in 12 Minutes (Mercury to Neptune)'
# Frame boundaries keep the first two transitions below 2.8 and 4.8 s.
BOUNDS=[0,2.5,4.5,8,10,13,16.1,20,24,TOTAL]
PLATES=['PIA02963_borderless.jpg','PIA01488.jpg','weic2310a_unannotated.png','PIA18033.jpg','PIA18033.jpg','weic2310a_unannotated.png','PIA18033.jpg','PIA01488.jpg','PIA02963_borderless.jpg']
FONT='/System/Library/Fonts/Supplemental/Arial Black.ttf'
def run(c):sp.run([str(x) for x in c],check=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def text(im,txt,y,size=76,color='white'):
 d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,size)
 while d.textlength(txt,font=f)>930:f=ImageFont.truetype(FONT,f.size-2)
 d.text((W/2,y),txt,font=f,fill=color,anchor='mt',stroke_width=6,stroke_fill='#162033')
def path(name):
 q=REF/name
 if name.endswith('.mp4'):return ROOT/'031_What-Happens-When-Earths-Magnetic-Field-Flips/07_Edit-Project/nas_plates_v01'/name
 if not q.exists():q=FILM/'03_Reference-Material/harvest_J3022_v01'/name
 return q

def main():
 WORK.mkdir(parents=True,exist_ok=True);OUT.mkdir(exist_ok=True)
 assert not (OUT/(STEM+'.mp4')).exists(),'Version already exists; inspect it rather than overwrite.'
 print('timing',TOTAL,words[0],words[-1],flush=True)
 cache=WORK.parent/'J4396_064_v05'
 if (cache/'mix_cal.wav').exists():
  import shutil
  for key in ['vo','bed','sfx']:shutil.copy2(cache/f'stem_{key}.wav',WORK/f'stem_{key}.wav')
  shutil.copy2(cache/'mix_cal.wav',WORK/'mix_cal.wav');cal=WORK/'mix_cal.wav'
 else:
  house.build_audio(WORK,slices,TOTAL)
  cal,li,tp=house.calibrate_aac_wav(WORK,WORK/'mix.wav',TOTAL)
 (OUT/(STEM+'_words.json')).write_text(json.dumps(words,indent=2))
 cuts=[];pool=[];imgs={};hashes={}
 for name in set(PLATES):
  p=path(name)
  if name.endswith('.mp4'):
   (WORK/'earth_frames').mkdir(exist_ok=True)
   run(['ffmpeg','-y','-v','error','-ss','0','-i',p,'-t','3.917','-vf','fps=24','-q:v','2',WORK/'earth_frames/%04d.jpg'])
   im=Image.open(WORK/'earth_frames/0001.jpg').convert('RGB')
  else:im=Image.open(p).convert('RGB')
  imgs[name]=im;hashes[str(p)]=sha(p)
 # Crop PIA21046's documented black footer out, never invent padding.
 # PIA21046 is Saturn despite its position under the long's Uranus transition: excluded.
 for k,(a,b) in enumerate(zip(BOUNDS,BOUNDS[1:])):
  p=path(PLATES[k]);im=imgs[PLATES[k]];iw,ih=im.size
  z=(1.95 if k in (0,8) else 1.65) if ('weic' in PLATES[k] or '02963' in PLATES[k]) else 1.0
  upscale=H/(min(ih,iw*H/W)/z)*(1.31 if k==0 else 1.04)
  assert upscale<=2.35,(p,upscale)
  cuts.append(dict(row=f'R{k+1:02}',timeline_in=a,timeline_out=b,source=str(p),upscale=upscale,video=p.suffix=='.mp4',framing={'mode':'cover','crop':'full bleed 9:16'}))
  pool.append(dict(file=str(p),file_id=str(p),source=str(p),title='NASA EPIC Earth timelapse' if p.suffix=='.mp4' else ('NASA/ESA Uranus' if '18033' not in p.name else 'NASA Blue Marble Earth')))
 (OUT/(STEM+'_cuts.json')).write_text(json.dumps(cuts,indent=2));(OUT/(STEM+'_pool.json')).write_text(json.dumps(pool,indent=2))
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',FPS,'-i','pipe:0','-i',cal,'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-r',FPS,'-movflags','+faststart','-t',TOTAL,OUT/(STEM+'.mp4')]
 proc=sp.Popen([str(x) for x in cmd],stdin=sp.PIPE)
 cover=None
 graphic_proc=None
 graphic_path=OUT/'code_graphic_064_short04_r06_tilt_v07.mp4'
 for f in range(N):
  t=f/FPS;k=min(len(PLATES)-1,next((i for i,b in enumerate(BOUNDS[1:]) if t<b),len(PLATES)-1));a,b=BOUNDS[k:k+2];u=(t-a)/(b-a)
  name=PLATES[k];im=imgs[name]
  if name.endswith('.mp4'):im=Image.open(WORK/f'earth_frames/{min(94,int((t-a)*FPS)+1):04d}.jpg').convert('RGB')
  iw,ih=im.size
  z=((1.95 if k in (0,8) else 1.65) if ('weic' in name or '02963' in name) else 1.)*(1.+(.12*t if k==0 else .04*u))
  if k in (4,6):z=1.16+.04*u
  if k==8:z=1.95*(1.18-.18*u) # Return towards frame-zero geometry.
  ch=min(ih,iw*H/W)/z;cw=ch*W/H
  cx=iw*.50;cy=ih*.50
  if k==0:cx+=70*t/z # clear linear screen-space pan; zoom stays within 2.35x
  x=max(0,min(iw-cw,cx-cw/2));y=max(0,min(ih-ch,cy-ch/2))
  frame=im.transform((W,H),Image.Transform.EXTENT,(x,y,x+cw,y+ch),Image.Resampling.BICUBIC)
  frame=ImageEnhance.Color(frame).enhance(1.12)
  if k==0:
   # A brief moving light band makes an event inside 0.5 s on the rapid camera move.
   ar=np.asarray(frame,dtype=np.float32);xx=np.arange(W)[None,:,None];light=1+.22*np.clip((t*700-xx)/200,0,1)
   frame=Image.fromarray(np.clip(ar*light,0,255).astype('uint8'))
  if t<2.2 or t>=TOTAL-.40:
   text(frame,'URANUS ROLLS',230,100);text(frame,'SIDEWAYS?',360,112,'#FFE000')
  if 9<=t<14:
   for j,line in enumerate(['Every Planet Explained','in 12 Minutes','(Mercury to Neptune)']):text(frame,line,760+j*95,70)
  # Animated one-number object, matching the spoken angle in this window.
  if 14.0<=t<16.1:
   d=ImageDraw.Draw(frame);frac=min(1,(t-14)/.7);d.arc((240,720,840,1320),start=0,end=97.77*frac,fill='#FFE000',width=16)
   text(frame,'97.77 DEGREES',1130,70,'#FFE000')
  # Captions include every word, including the hook and promoted-title windows.
  current=next((w for w in words if w['s']<=t<w['e']+.035),None)
  if current:text(frame,current['w'].upper(),1360,78)
  if f==0:cover=frame.copy();frame.save(OUT/(STEM+'_frame0.png'))
  if f%round(FPS*2.5)==0:frame.resize((270,480)).save(OUT/f'frame_{f:04}.jpg')
  if k==5:
   if graphic_proc is None:
    graphic_proc=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(graphic_path)],stdin=sp.PIPE)
   graphic_proc.stdin.write(frame.tobytes())
  elif graphic_proc is not None and graphic_proc.stdin and not graphic_proc.stdin.closed:
   graphic_proc.stdin.close();assert graphic_proc.wait()==0
  proc.stdin.write(frame.tobytes())
  if f%120==0:print('frame',f,'/',N,flush=True)
 proc.stdin.close();assert proc.wait()==0
 # House navy shadow grade for the separately selectable cover; never changes the film pixels.
 cover=Image.fromarray(np.maximum(np.asarray(cover),np.array([30,38,60],dtype=np.uint8)))
 cover=ImageEnhance.Color(cover).enhance(1.12)
 cover.save(OUT/(STEM+'_cover.jpg'),quality=95)
 cuts[5].update(source=str(graphic_path),video=True,upscale=1.,framing={'offset':0,'mode':'cover','original_plate':str(path('weic2310a_unannotated.png')),'own_render':'single animated angle object over the sourced Uranus photograph; no source concealment'})
 pool.append(dict(file=str(graphic_path),source=str(graphic_path),title='Own code graphic: Uranus 97.77 degree tilt, NASA/ESA Webb plate weic2310a',file_id=str(graphic_path)))
 (OUT/(STEM+'_cuts.json')).write_text(json.dumps(cuts,indent=2));(OUT/(STEM+'_pool.json')).write_text(json.dumps(pool,indent=2))
 for key in ['vo','bed','sfx']:
  import shutil;shutil.copy2(WORK/f'stem_{key}.wav',OUT/f'{STEM}_stem_{key}.wav')
 meta=dict(title='Why Does Uranus Roll Sideways?',hook_caption='URANUS ROLLS SIDEWAYS?',long_title=LONG,words_file=STEM+'_words.json',captions=words,audio={'stems':{'vo':STEM+'_stem_vo.wav','bed':STEM+'_stem_bed.wav','sfx':STEM+'_stem_sfx.wav'}},duration=TOTAL,source_hashes=hashes,source_windows=WINDOWS,spend=0,review='Candidate only; no PASS, UAT or upload')
 (OUT/(STEM+'_meta.json')).write_text(json.dumps(meta,indent=2))
 print('DONE',OUT,flush=True)
if __name__=='__main__':main()
