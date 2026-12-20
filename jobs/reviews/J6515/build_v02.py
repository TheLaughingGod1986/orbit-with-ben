#!/usr/bin/env python3
"""J6515: change only s04, preserve other pre-encode shots and AAC packets."""
import sys, json, hashlib, subprocess as sp, importlib.util, shutil
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'04_Audio/tools'))
from orbit_cfr_delivery import libx264_cfr_video_args
from fractions import Fraction
spec=importlib.util.spec_from_file_location('cg',R/'02_Video-Projects/_dated_shorts/quadrantids_build_v01/code_graphics.py');cg=importlib.util.module_from_spec(spec);spec.loader.exec_module(cg)
B=Path('/Volumes/MiniWork/scratch/J6515-build');B.mkdir(exist_ok=True)
OLD=Path('/Volumes/MiniWork/scratch/J6439-build/v01')
NAS=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids')
V1=NAS/'09_Delivery/v01'; S='owb_dated_2027_01_04_quadrantids_v02'
def run(c):sp.run(list(map(str,c)),check=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def graphic():
 sb=json.loads((R/'02_Video-Projects/_dated_shorts/quadrantids_build_v01/evidence/sbdb_2003_EH1.json').read_text());el,pos,tan,proj,stream=cg.orbit_setup(sb['orbit']['elements'])
 yy,xx=np.mgrid[:1920,:1080];v=np.exp(-(((xx-540)/700)**2+((yy-900)/1100)**2))
 bg=Image.fromarray(np.stack([25+23*v,38+28*v,64+35*v],-1).astype('uint8')).convert('RGBA')
 ear=cg.earth_projection((360,360),lat=20,lon=-30)
 def frame(t):
  im=bg.resize((2160,3840),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im)
  for x in range(0,2160,160):
   for y in range(0,3840,160):d.line((x,y-14,x,y+14),fill=(64,82,112,255),width=2)
  for y in range(0,3840,160):
   for x in range(0,2160,160):d.line((x-14,y,x+14,y),fill=(64,82,112,255),width=2)
  center=np.array([540.,870.]);unit=800.
  points=[tuple(2*(center+unit*proj(pos*np.cos(a)+tan*np.sin(a)-pos))) for a in np.linspace(-.85,.85,241)]
  d.line(points,fill=(112,188,255,255),width=16)
  rng=np.random.default_rng(196256);normal=np.array([-stream[1],stream[0]])
  for along,across in zip(np.linspace(-620,620,105),rng.normal(0,7,105)):
   p=center+stream*(along+(t*.17*unit)%24)+normal*across
   a=2*(p-stream*7);b=2*(p+stream*7)
   d.line((*a,*b),fill=(255,222,141,240),width=8)
  im=im.resize((1080,1920),Image.Resampling.LANCZOS)
  a=-.30+.60*float(cg.ease(t/1.80));p=pos*np.cos(a)+tan*np.sin(a)
  ex,ey=center+unit*proj(p-pos);im.alpha_composite(ear,(round(ex-180),round(ey-180)))
  return im.convert('RGB')
 for w in (1080,390,168):frame(.9).resize((w,round(1920*w/1080)),Image.Resampling.LANCZOS).save(B/f's04_{w}.jpg')
 c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-vf','setsar=1,format=yuv420p','-c:v','libx264','-crf','10','-preset','fast',B/'s5.mp4']
 p=sp.Popen(list(map(str,c)),stdin=sp.PIPE)
 for k in range(59):p.stdin.write(frame(k/30).tobytes())
 p.stdin.close();assert p.wait()==0
 # No grain in this render: the common final pass supplies it once.
 # s03 remains byte-identical per the explicit no-other-shots-change lock;
 # its inherited grain is not removed in this scoped s04 fix.
 def hashes(p):
  return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:v','-f','framemd5','-']).decode()
 same={}
 for i in (1,2,3,4,6):
  shutil.copy2(OLD/f's{i}.mp4',B/f's{i}.mp4');same[f's{i}']={'sha256':digest(B/f's{i}.mp4'),'decoded_frames_sha256':hashlib.sha256(hashes(B/f's{i}.mp4').encode()).hexdigest(),'identical_to_v01':hashes(B/f's{i}.mp4')==hashes(OLD/f's{i}.mp4')}
 (B/'unchanged_shots.json').write_text(json.dumps(same,indent=2))
 ins=sum((['-i',B/f's{i}.mp4'] for i in range(1,7)),[])
 graph=''.join(f'[{i}:v]' for i in range(6))+'concat=n=6:v=1[c];[c]setpts=N/30/TB,noise=alls=4:allf=t,fps=30,setsar=1,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[o]'
 cmd=['ffmpeg','-v','error','-y',*ins,'-i',V1/'owb_dated_2027_01_04_quadrantids_v01.mp4','-filter_complex',graph,'-map','[o]','-map','6:a:0','-frames:v','509',*libx264_cfr_video_args(Fraction(30)),'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy',B/(S+'.mp4')]
 (B/'encode_command.json').write_text(json.dumps(list(map(str,cmd)),indent=2));run(cmd)
 for name in ('cuts.json','pool.json'):shutil.copy2(V1/name,B/name)
 for p in (V1/'stems').glob('*.wav'):shutil.copy2(p,B/p.name)
 shutil.copy2(V1/'owb_dated_2027_01_04_quadrantids_v01_words.json',B/(S+'_words.json'))
 meta=json.loads((V1/'owb_dated_2027_01_04_quadrantids_v01_meta.json').read_text());meta.update(stem=S,vo=str(B/'stem_vo.wav'),words_file=str(B/(S+'_words.json')));(B/(S+'_meta.json')).write_text(json.dumps(meta,indent=2))
 for name,p in [('v01',V1/'owb_dated_2027_01_04_quadrantids_v01.mp4'),('v02',B/(S+'.mp4'))]:run(['ffmpeg','-v','error','-y','-i',p,'-map','0:a:0','-c','copy',B/(name+'.aac')])
 assert digest(B/'v01.aac')==digest(B/'v02.aac')
 (B/'audio_identity.json').write_text(json.dumps({'aac_sha256':digest(B/'v02.aac'),'identical_to_v01':True},indent=2))
if __name__=='__main__':graphic()
