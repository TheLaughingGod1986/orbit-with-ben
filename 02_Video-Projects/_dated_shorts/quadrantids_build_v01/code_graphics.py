#!/usr/bin/env python3
"""J6439: unique 9:16 NASA-textured scale and local stream encounter graphics.
No network or spend. Exact fetched SBDB elements are an explicit input.
The stream uses the parent's node/tangent orientation, not its non-crossing orbit.
"""
import argparse, hashlib, json, math, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
YELLOW=(255,224,0,255); WHITE=(255,255,255,255)
FONT='/System/Library/Fonts/Supplemental/Arial Black.ttf'
NAS=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects')
EARTH=NAS/'027_What-If-Earth-Stopped-Spinning/07_Edit-Project/blue_marble.jpg'
SUN=NAS/'029_Is-Betelgeuse-About-To-Explode/07_Edit-Project/harvest_v01/sdo_hmi_continuum.jpg'

def text(im,xy,s,size=56,color=WHITE,anchor='mm'):
 d=ImageDraw.Draw(im);d.text(xy,s,font=ImageFont.truetype(FONT,size),fill=color,anchor=anchor,stroke_width=4,stroke_fill=(12,23,43,255))

def ease(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)

def earth_projection(size,lat=50,lon=1,radius=None):
 """Orthographic projection of the real equirectangular Blue Marble; no disc fill."""
 w,h=size;rad=radius or min(w,h)*.495
 yy,xx=np.mgrid[:h,:w].astype(float);x=(xx-w/2)/rad;y=-(yy-h/2)/rad
 rr=x*x+y*y;z=np.sqrt(np.clip(1-rr,0,1));la,lo=np.radians([lat,lon])
 phi=np.arcsin(np.clip(y*np.cos(la)+z*np.sin(la),-1,1))
 lam=lo+np.arctan2(x,z*np.cos(la)-y*np.sin(la))
 tex=np.asarray(Image.open(EARTH).convert('RGB'));th,tw=tex.shape[:2]
 tx=((lam/(2*np.pi)+.5)*tw)%tw;ty=np.clip((.5-phi/np.pi)*th,0,th-1)
 ix=tx.astype(int);iy=ty.astype(int);fx=(tx-ix)[...,None];fy=(ty-iy)[...,None]
 a=tex[iy,ix]*(1-fx)+tex[iy,(ix+1)%tw]*fx
 b=tex[np.minimum(iy+1,th-1),ix]*(1-fx)+tex[np.minimum(iy+1,th-1),(ix+1)%tw]*fx
 rgb=a*(1-fy)+b*fy
 # A gentle lighting gradient, preserving actual plate detail and coastlines.
 rgb=np.clip(rgb*(.72+.28*z)[...,None],0,255)
 return Image.fromarray(np.dstack((rgb,np.where(rr<=1,255,0))).astype('uint8'),'RGBA')

def background():
 yy,xx=np.mgrid[:H,:W];v=np.exp(-(((xx-550)/680)**2+((yy-900)/950)**2))
 a=np.stack([29+53*v,43+61*v,74+71*v],-1).astype('uint8')
 return Image.fromarray(a).convert('RGBA')

def city(lat,lon):
 la,lo=np.radians([lat,lon]);lc,oc=np.radians([50,1]);rad=2000
 return np.array([W/2+rad*np.cos(la)*np.sin(lo-oc),H/2-rad*(np.cos(lc)*np.sin(la)-np.sin(lc)*np.cos(la)*np.cos(lo-oc))])

def scale_base():
 im=earth_projection((W,H),radius=2000)
 # Real imagery fills the entire portrait, no band or blurred fill.
 d=ImageDraw.Draw(im);p=city(51.5074,-.1278);q=city(48.8566,2.3522)
 d.line([tuple(p),tuple(q)],fill=(255,224,0,200),width=7)
 for pt in (p,q):
  x,y=pt;d.ellipse((x-12,y-12,x+12,y+12),fill=WHITE)
 text(im,(p[0]-20,p[1]-53),'LONDON',53,anchor='rm')
 text(im,(q[0]+20,q[1]+53),'PARIS',53,anchor='lm')
 return im,p,q

def scale_frame(base,p,q,t):
 im=base.copy();d=ImageDraw.Draw(im)
 # Real take: London 7.62, Paris 8.10, seconds ends 9.88; shot starts 6.70.
 frac=ease((t-(7.62-6.70))/(9.88-7.62));x,y=p+(q-p)*frac
 d.ellipse((x-20,y-20,x+20,y+20),fill=YELLOW,outline=WHITE,width=4)
 if t>=7.62-6.70:
  # Single animated DATA bar entirely inside y=656..1264 centre band.
  a=float(ease((t-(7.62-6.70))/.22));ly=Image.new('RGBA',(W,H));ld=ImageDraw.Draw(ly)
  ld.rounded_rectangle((200,1235,880,1247),radius=6,fill=(255,224,0,235))
  text(ly,(540,1180),'344 KM IN 8.5 S',75,YELLOW)
  ly.putalpha(ly.getchannel('A').point(lambda v:int(v*a)));im.alpha_composite(ly)
 return im

def orbit_setup(elements):
 """Compute local parent-orbit tangent at descending node from exact a,e,i,om,w.
 q=1.19 AU, hence the parent itself never intersects Earth's 1 AU orbit.
 The dust-stream centre is placed at 1 AU, retaining the parent tangent orientation;
 the image is an unlabelled local explanatory schematic, not a predicted dust orbit.
 """
 el={x['name']:float(x['value']) for x in elements}
 inc,node,arg=np.radians([el['i'],el['om'],el['w']]);nu=np.pi-arg
 def rz(a):return np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
 def rx(a):return np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
 rot=rz(node)@rx(inc)@rz(arg)
 pos=rot@np.array([np.cos(nu),np.sin(nu),0]);pos/=np.linalg.norm(pos)
 vel=rot@np.array([-np.sin(nu),el['e']+np.cos(nu),0]);vel/=np.linalg.norm(vel)
 tangent=np.cross([0,0,1],pos);tangent/=np.linalg.norm(tangent)
 # Viewing basis: Earth tangent horizontal; mixed radial/vertical axis reveals Sun.
 by=(np.array([0.,0.,1.])*.85-pos*.5267827);by/=np.linalg.norm(by)
 proj=lambda v:np.array([np.dot(v,tangent),np.dot(v,by)])
 stream=proj(vel);stream/=np.linalg.norm(stream)
 return el,pos,tangent,proj,stream

def sun_sprite(n=150):
 src=Image.open(SUN).convert('RGB');s=src.width
 # Remove SDO's outer frame/caption; source solar limb at 4.4% and 95.6%.
 src=src.crop((int(s*.044),int(s*.044),int(s*.956),int(s*.956))).resize((n,n),Image.Resampling.LANCZOS).convert('RGBA')
 mask=Image.new('L',(n,n));ImageDraw.Draw(mask).ellipse((2,2,n-3,n-3),fill=255);src.putalpha(mask)
 return src

def orbit_frame(bg,ear,sun,setup,t):
 el,pos,tan,proj,stream=setup;im=bg.copy();d=ImageDraw.Draw(im)
 center=np.array([540.,870.]);unit=800.
 # Real-space Earth orbit around a Sun at the focus; only a local arc fits portrait.
 points=[]
 for ang in np.linspace(-.85,.85,241):
  p=pos*np.cos(ang)+tan*np.sin(ang);points.append(tuple(center+unit*proj(p-pos)))
 d.line(points,fill=(112,188,255,255),width=8)
 # Thin strip = meteor particle stream, crossing the Earth's orbit; no glow-dot filler.
 # All visible particles belong to this explanatory stream, in a narrow band.
 rng=np.random.default_rng(196256);normal=np.array([-stream[1],stream[0]])
 for along,across in zip(np.linspace(-620,620,105),rng.normal(0,7,105)):
  p=center+stream*(along+(t*.17*unit)%24)+normal*across;x,y=p
  d.line((x-stream[0]*7,y-stream[1]*7,x+stream[0]*7,y+stream[1]*7),fill=(255,222,141,240),width=4)
 # Earth traverses the narrow stream once during the 1.98-second explanatory beat.
 ang=-.30+.60*float(ease(t/1.80));p=pos*np.cos(ang)+tan*np.sin(ang)
 ex,ey=center+unit*proj(p-pos);im.alpha_composite(ear,(round(ex-180),round(ey-180)))
 sx,sy=center+unit*proj(-pos);im.alpha_composite(sun,(round(sx-140),round(sy-140)))
 return im

def encode(name,n,frame,out):
 target=out/(name+'.mp4')
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-vf','noise=alls=4:allf=t,format=yuv420p,setsar=1','-c:v','libx264','-preset','fast','-crf','15','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(target)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for k in range(n):p.stdin.write(frame(k/FPS).convert('RGB').tobytes())
 finally:p.stdin.close()
 if p.wait():raise RuntimeError('ffmpeg failed')
 return target

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--sbdb',type=Path,required=True);ap.add_argument('--preview',action='store_true');args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
 sb=json.loads(args.sbdb.read_text());setup=orbit_setup(sb['orbit']['elements'])
 base,p,q=scale_base();bg=background();ear=earth_projection((360,360),lat=20,lon=-30);sun=sun_sprite(280)
 sf=lambda t:scale_frame(base,p,q,t);of=lambda t:orbit_frame(bg,ear,sun,setup,t)
 for name,fr in [('s03_scale_preview',sf(2.1)),('s04_orbit_preview',of(.9))]:
  fr.convert('RGB').save(args.out/(name+'.jpg'),quality=95)
  for w in (168,390):fr.convert('RGB').resize((w,round(H*w/W)),Image.Resampling.LANCZOS).save(args.out/(name+f'_{w}.jpg'),quality=95)
 meta={'producer':'codex','job':'J6439','approval':'none; independent review required','sbdb_source':'https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2003%20EH1&full-prec=true','sbdb_orbit_id':sb['object']['orbit_id'],'epoch_jd':sb['orbit']['epoch'],'elements':setup[0],'stream_caveat':'Local dust-stream schematic at 1 AU, using parent descending-node tangent orientation. Not the parent orbit: its q exceeds 1 AU. Not a dust trajectory prediction. Sizes and playback time illustrative.','scale_max_texture_upscale':2000*math.pi/2700,'earth_source':str(EARTH),'sun_source':str(SUN),'segments':{'s03':{'frames':99,'timeline':[6.7,10.0],'data_bar':[7.62,10.0]},'s04':{'frames':59,'timeline':[12.0,13.9666666667]}},'inputs_sha256':{str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in (EARTH,SUN,args.sbdb)}}
 if not args.preview:
  files=[encode('s03_scale_v01',99,sf,args.out),encode('s04_orbit_v01',59,of,args.out)]
  meta['outputs_sha256']={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in files}
 (args.out/'graphics_manifest.json').write_text(json.dumps(meta,indent=2)+'\n')
if __name__=='__main__':main()
