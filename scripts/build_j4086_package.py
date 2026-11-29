"""J4086/J4148: no-spend packaging proofs only; not a finished Short or publication approval."""
from pathlib import Path
import argparse,subprocess,json
from PIL import Image,ImageDraw,ImageFont
OUT=Path('/Volumes/MiniWork/scratch/J4086-build')
NASA=Path('/Volumes/MiniWork/scratch/j4041-meteor-clips/nasa_288_orig.mp4')
ESO=Path('/Volumes/MiniWork/scratch/j4014-eso-clips')
FONT='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
HEAVY='/System/Library/Fonts/Supplemental/Arial Black.ttf'
def run(a): subprocess.run(a,check=True)
def frame(out_dir,clip,t,name):
 run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(out_dir/clip),'-frames:v','1',str(out_dir/name)])
def build_cover(out_dir):
 # J4148: film 14.10 s, source 117.25 s, clip 1.45 s (frame 44 of shot5_clean.mp4); before 14.70 s overlay.
 frame(out_dir,'shot5_clean.mp4',1.45,'cover_base.png')
 base=Image.open(out_dir/'cover_base.png').convert('RGBA');layer=Image.new('RGBA',base.size,(0,0,0,0));d=ImageDraw.Draw(layer)
 f=ImageFont.truetype(HEAVY,98);sw=9;p1,p2='120',' AN HOUR?';full=p1+p2
 w_full=d.textlength(full,font=f);w1=d.textlength(p1,font=f);x0=(1080-w_full)/2.0
 b_full=d.textbbox((x0,0),full,font=f,anchor='lt',stroke_width=sw)
 y_anchor=672-b_full[1] # ink top at y=672 (16 px inside y656-1264 centre band, 28 px above head y790)
 d.text((x0,y_anchor),p1,font=f,anchor='lt',fill='#FFE000',stroke_width=sw,stroke_fill='black')
 d.text((x0+w1,y_anchor),p2,font=f,anchor='lt',fill='white',stroke_width=sw,stroke_fill='black')
 bbox=list(layer.getchannel('A').getbbox())
 Image.alpha_composite(base,layer).convert('RGB').save(out_dir/'cover_120_an_hour.jpg',quality=96)
 im=Image.open(out_dir/'cover_120_an_hour.jpg').convert('RGB')
 im.resize((168,299),Image.Resampling.LANCZOS).save(out_dir/'cover_120_an_hour_portrait168.png')
 im.crop((0,656,1080,1264)).resize((168,94),Image.Resampling.LANCZOS).save(out_dir/'cover_120_an_hour_centre168.png')
 return {'film_time':14.1,'source_time':117.25,'clip_time':1.45,'frame_index':44,'layout':'single-line','font_px':98,'stroke_px':9,'text_ink_bbox':bbox,'head_y':[790,864],'band_top_margin_px':bbox[1]-656,'head_clearance_px':790-bbox[3]}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--out',type=Path,default=OUT)
 ap.add_argument('--frames-only',action='store_true')
 ap.add_argument('--cover-only',action='store_true')
 ns=ap.parse_args(); out_dir=ns.out; out_dir.mkdir(parents=True,exist_ok=True)
 if ns.cover_only:
  cover_meta=build_cover(out_dir)
  mp=out_dir/'manifest.json'
  if mp.exists():
   m=json.loads(mp.read_text()); m['cover']=cover_meta; mp.write_text(json.dumps(m,indent=2))
  print(json.dumps(cover_meta)); return
 def overlay(name,lines,ys,sizes,colors):
  im=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(im)
  for text,y,size,c in zip(lines,ys,sizes,colors):
   f=ImageFont.truetype(HEAVY,size); d.text((540,y),text,font=f,anchor='mt',fill=c,stroke_width=7,stroke_fill='black')
  im.save(out_dir/name)
 overlay('caption.png',['HOW MANY','METEORS?'],[250,352],[84,92],['white','#FFE000'])
 # Two lines permit a measured capital height above 34px and protect the icon column.
 im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,48)
 d.rounded_rectangle((45,211,870,327),12,fill=(0,0,0,165))
 for txt,y in [('ESO/Gianluca Lombardi',225),('(glphoto.it)',278)]:d.text((60,y),txt,font=f,anchor='lt',fill='white',stroke_width=2,stroke_fill='black')
 im.save(out_dir/'credit.png')
 def render(name,src,start,dur,vf,ov=None,fade=None):
  if (out_dir/name).exists() and ns.frames_only: return
  cmd=['ffmpeg','-v','error','-y','-ss',str(start),'-i',str(src)]
  if ov:cmd+=['-loop','1','-i',str(out_dir/ov)]
  graph=f'[0:v]{vf},fps=30,setsar=1[v]'
  if ov:
   graph+=';[1:v]format=rgba'+(f',fade=t=out:st={fade[0]}:d={fade[1]}:alpha=1' if fade else '')+'[o];[v][o]overlay=0:0:shortest=1[out]'
  else:graph+=';[v]null[out]'
  cmd+=['-filter_complex',graph,'-map','[out]','-an','-t',str(dur),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p',str(out_dir/name)]
  run(cmd)
 render('shot1_caption.mp4',NASA,71.1,2.4,'crop=534:950:940:0,scale=1080:1920:flags=lanczos,eq=contrast=1.22:brightness=0.06:gamma=1.25:saturation=1.15,hqdn3d=1.5:1.5:3:3','caption.png',(.95,.2))
 render('shot5_clean.mp4',NASA,115.8,3.75,"crop=608:1080:590:0,scale=1080:1920:flags=lanczos,hqdn3d=1.5:1.5:3:3,curves=all='0/0.02 0.05/0.11 0.14/0.35 0.35/0.72 1/1',eq=saturation=1.20")
 for shot,g,start,dur in [(3,7,0,2.8),(4,3,6,3.55),(6,4,12,1.3)]:
  render(f'shot{shot}_credit.mp4',ESO/f'Geminidstimelapse{g}_uhd.mp4',start,dur,'crop=1215:2160:1312:0,scale=1080:1920:flags=lanczos','credit.png')
 for t in [0,.8,1,1.15,1.6,1.9,2.3]:frame(out_dir,'shot1_caption.mp4',t,f'opening_{t:.2f}.png')
 cover_meta=build_cover(out_dir)
 im=Image.open(out_dir/'opening_0.00.png').convert('RGB')
 im.resize((168,299),Image.Resampling.LANCZOS).save(out_dir/'opening_0.00_portrait168.png')
 im.crop((0,656,1080,1264)).resize((168,94),Image.Resampling.LANCZOS).save(out_dir/'opening_0.00_centre168.png')
 for shot,t in [(3,1),(4,1),(6,.5),(6,1.26)]:
  tag=f'shot{shot}'+('_seam_last' if t>1.2 else '')
  frame(out_dir,f'shot{shot}_credit.mp4',t,tag+'.png')
  im=Image.open(out_dir/(tag+'.png')).resize((390,693),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im,'RGBA')
  # Representative UI exclusion areas, not a screenshot of live YouTube UI.
  d.rectangle((0,0,390,65),fill=(0,0,0,120));d.rectangle((337,275,390,650),fill=(0,0,0,160));d.rectangle((0,540,337,693),fill=(0,0,0,160))
  f=ImageFont.truetype(FONT,12)
  for xy,txt in [((12,20),'Shorts'),((345,330),'Like'),((345,405),'Reply'),((15,585),'@OrbitWithBen  Subscribe'),((15,620),'How Many Geminids Can You See...')]:d.text(xy,txt,font=f,fill='white')
  im.save(out_dir/(tag+'_phone390.png'))
 frame(out_dir,'shot1_caption.mp4',0,'seam_first_nasa.png')
 manifest={'scope':'Packaging proof clips only. No VO, music, graphic or assembled Short. Not a release PASS.','crop':[534,950,940,0],'caption':{'full':[0,.95],'fade':[.95,1.15],'zero':[1.15,2.4]},'cover':cover_meta,'credit':{'lines':['ESO/Gianluca Lombardi','(glphoto.it)'],'font_px':48,'capital_height_px':ImageFont.truetype(FONT,48).getbbox('ESO')[3]-ImageFont.truetype(FONT,48).getbbox('ESO')[1]},'eso_clips':['Geminidstimelapse7','Geminidstimelapse3','Geminidstimelapse4']}
 (out_dir/'manifest.json').write_text(json.dumps(manifest,indent=2))
if __name__=='__main__': main()
