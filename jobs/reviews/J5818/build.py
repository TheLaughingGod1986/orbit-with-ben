"""J5818: no-generation composition from NASA plates. Output stays outside git."""
from pathlib import Path

import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
parser=argparse.ArgumentParser()
parser.add_argument('--media-root', type=Path, default=Path('/Volumes/MiniWork/scratch/J5818-media'))
P=parser.parse_args().media_root
F='/System/Library/Fonts/Supplemental/Arial Black.ttf'
W,H=1280,720

def sky():
 y,x=np.mgrid[:H,:W];g=np.exp(-((x-900)**2/600000+(y-420)**2/170000))
 a=np.stack([16+g*18,23+g*13,55+g*22],axis=-1).astype('uint8')
 im=Image.fromarray(a);d=ImageDraw.Draw(im);rng=np.random.default_rng(5818)
 for _ in range(210):
  x,y=rng.integers(0,W),rng.integers(0,H);v=int(rng.integers(60,150));d.point((int(x),int(y)),fill=(v,v,v))
 return im

def text(im,s,xy,size,color='white',stroke=5):
 d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);bb=d.textbbox((0,0),s,font=f)
 d.text((xy[0],xy[1]-bb[1]),s,font=f,fill=color,stroke_width=stroke,stroke_fill=(5,8,20))
 return d.textlength(s,font=f)

def ellipse_paste(im,src,box):
 src=src.resize((box[2],box[3]),Image.Resampling.LANCZOS);m=Image.new('L',src.size);ImageDraw.Draw(m).ellipse((3,3,src.width-3,src.height-3),fill=255);m=m.filter(ImageFilter.GaussianBlur(2));im.paste(src,box[:2],m)

j=sky()
p=Image.open(P/'jupiter_hubble.png').convert('RGB')
# Crop the whole Jupiter disk, excluding Europa; preserve the disk aspect ratio.
p=p.crop((355,285,1520,1390));p=ImageEnhance.Color(p).enhance(1.35)
p.thumbnail((560,525),Image.Resampling.LANCZOS)
a=np.asarray(p);mask=Image.fromarray(np.clip((a.max(2).astype(float)-8)*12,0,255).astype('uint8'))
j.paste(p,(660,150),mask)
text(j,"GALILEO'S",(40,30),113,'#ffe600');text(j,'LAST MINUTES',(40,145),85)
# NASA's atmospheric-probe illustration, framed explicitly as an illustration.
p=Image.open(P/'probe.jpg').convert('RGB');w,h=p.size;p=p.crop((int(w*.34),int(h*.48),int(w*.68),int(h*.87)))
ellipse_paste(j,p,(80,310,380,235));text(j,'1995 PROBE',(80,570),39);text(j,'Illustration • not to scale',(45,626),23,stroke=1)
text(j,'Jupiter: NASA, ESA, STScI, A. Simon (Goddard Space Flight Center),',(25,679),13,stroke=0)
text(j,'and M.H. Wong (University of California, Berkeley) and the OPAL team. Probe: NASA. Graded composite.',(25,698),13,stroke=0)
j.save(P/'020_jupiter_B_J5818_v01.jpg',quality=95,subsampling=0)

im=sky();a=Image.open(P/'andromeda_PIA15416.jpg').convert('RGB').resize((1400,1043));a=a.rotate(-28,expand=True,resample=Image.Resampling.BICUBIC);cx,cy=a.width//2,a.height//2;a=a.crop((cx-610,cy-245,cx+610,cy+245));a=ImageEnhance.Color(a).enhance(1.65)
# Feather only the outer starfield; keep the whole galaxy within the crop.
a=a.resize((1020,410));arr=np.asarray(a).astype(float);arr += np.array([12,19,43])*(1-arr.max(2)[:,:,None]/255)**2;a=Image.fromarray(arr.clip(0,255).astype('uint8'));mask=Image.new('L',a.size);ImageDraw.Draw(mask).ellipse((25,25,995,385),fill=255);mask=mask.filter(ImageFilter.GaussianBlur(24));im.paste(a,(240,192),mask)
x=40
for s,c in [('STARS','white'),('RARELY','#ffe600'),('HIT','white')]:
 x+=text(im,s,(int(x),37),109,c)+30
# Observer context inset: its size is explicitly not physical scale.
g=Image.open(P/'galex.jpg').convert('RGB').resize((402,500)).crop((55,95,345,430))
ellipse_paste(im,g,(25,350,240,278))
text(im,'GALEX UV VIEW',(290,590),43);text(im,'Not to scale',(290,645),30,stroke=1)
text(im,'NASA/JPL-Caltech • composite',(28,692),16,stroke=1)
im.save(P/'019_andromeda_B_J5818_v01.jpg',quality=95,subsampling=0)
# Actual-sized phone comparisons; no enlargement of 168-pixel tiles.
sheet=Image.new('RGB',(386,292),(237,240,246));d=ImageDraw.Draw(sheet);f=ImageFont.truetype(F,13)
for row,(vid,b) in enumerate([('-jmMROGoZCM','020_jupiter_B_J5818_v01.jpg'),('ojk-dfOpAmw','019_andromeda_B_J5818_v01.jpg')]):
 for col,n in enumerate([vid+'_live.jpg',b]):
  tile=Image.open(P/n).convert('RGB').resize((168,94),Image.Resampling.LANCZOS);x=12+col*192;y=30+row*140;sheet.paste(tile,(x,y));d.text((x,y-20),'LIVE A' if col==0 else 'DRAFT B',font=f,fill='black')
sheet.save(P/'comparison_actual168.png')
