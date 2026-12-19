"""J6457: non-destructive archive crops, house band, review evidence."""
import hashlib,json,subprocess,sys
from pathlib import Path
from PIL import Image,ImageOps,ImageEnhance,ImageFont,ImageDraw,ImageFilter
ROOT=Path('/Volumes/data/studio-live/ww2/02_Video-Projects')
HERE=Path(__file__).resolve().parent
OUT=Path('/Volumes/MiniWork/scratch/J6457-output');OUT.mkdir(exist_ok=True)
FONT='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
W,H,BAND=1280,720,136
film=lambda n: next(ROOT.glob(n+'_*'))
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[
 ('N2','005','03_Picture/archive/a16b_loc_fsa_8e00843_wickes_transfer.jpg','f54b2f43b4ac1c35dde111ad28c3219444299da1f7d6c29a8736b0f3a4be53c4',(1660,2670,3410,3468),'4 TONS'),
 ('T1','004','03_Picture/archive/J3429_v02/C12.jpg','6b5a54173612acb50ec2f47a655361b398d3944e1d84c9fc0db146d1d70dd641',(850,1700,4400,3320),'12 HITS'),
 ('T2','004','03_Picture/archive/J3429_v01/C24.jpg','3c840790b708010517f45fedd730c66b5f182496006be147d5c62bf104f07209',(380,700,1910,1398),'12 HITS')]
manifest=[]
for key,num,rel,expected,box,words in rows:
 src=film(num)/rel; assert sha(src)==expected
 original=Image.open(src);scale=max(W/(box[2]-box[0]),(H-BAND)/(box[3]-box[1]));assert scale<=2.35
 g=ImageOps.autocontrast(original.crop(box).convert('L'),cutoff=.5)
 g=ImageEnhance.Brightness(g).enhance(1.10);g=ImageEnhance.Contrast(g).enhance(1.08)
 g=g.point(lambda v:round(28+227*(v/255)**.85))
 photo=g.resize((W,H-BAND),Image.Resampling.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,65,3)).convert('RGB')
 im=Image.new('RGB',(W,H),(12,12,12));im.paste(photo,(0,BAND))
 d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,104); parts=words.split();sp=d.textlength(' ',font=f)
 x=(W-sum(d.textlength(w,font=f) for w in parts)-sp)/2
 for i,w in enumerate(parts):
  d.text((x,BAND/2),w,font=f,fill=(255,214,0) if i==0 else 'white',anchor='lm');x+=d.textlength(w,font=f)+sp
 p=OUT/f'{num}_J6457_{key}_v01.jpg';im.save(p,quality=95,subsampling=0)
 im.resize((168,94),Image.Resampling.LANCZOS).save(HERE/f'{key}_168.jpg',quality=95)
 cmd=[sys.executable,str(HERE.parents[2]/'00_Brand/Channel-Setup/tools/thumb_preview.py'),'long',str(p),'--out',str(OUT/f'{key}_score_sheet.jpg'),'--score']
 r=subprocess.run(cmd,text=True,capture_output=True)
 (HERE/f'{key}_score.txt').write_text(r.stdout+r.stderr)
 manifest.append(dict(variant=key,film=num,source=str(src),source_sha256=expected,source_dimensions=original.size,crop_xyxy=box,scale=scale,file=p.name,sha256=sha(p),nas_path=str(film(num)/'08_Thumbs/J6457_v01'/p.name),score_exit=r.returncode,score_output=r.stdout.strip()))
# Thumbnails only: no public playback or live-file writes.
refs=[('Live St Nazaire',film('005')/'10_Thumbnail/ww2_005_thumb_E_4_tons_v02.jpg','14:47'),('N1 skipped',None,'14:47'),('N2 depth charges',OUT/'005_J6457_N2_v01.jpg','14:47'),('Live Torpedoes',film('004')/'10_Thumbnail/ww2_004_thumb_E_12_hits_v01.jpg','21:36'),('T1 submarine',OUT/'004_J6457_T1_v01.jpg','21:36'),('T2 torpedo',OUT/'004_J6457_T2_v01.jpg','21:36'),('WOODEN BOAT',film('015')/'10_Thumbnail/ww2_015_thumb_D1_wooden_boat_v01.jpg',''),('6-G DIVE',film('018')/'10_Thumbnail/ww2_018_thumb_C_6g_dive_v01.jpg',''),('NO GUNS',film('006')/'10_Thumbnail/ww2_006_thumb_C_v01.jpg','')]
sheet=Image.new('RGB',(576,408),'#ededed');d=ImageDraw.Draw(sheet);sf=ImageFont.truetype(FONT,12);bf=ImageFont.truetype(FONT,11)
for n,(label,p,badge) in enumerate(refs):
 x=12+n%3*192;y=12+n//3*136;d.text((x,y),label,font=sf,fill='black')
 if p:
  tile=Image.open(p).convert('RGB').resize((168,94),Image.Resampling.LANCZOS)
  if badge:
   td=ImageDraw.Draw(tile);tw=td.textlength(badge,font=bf);td.rectangle((164-tw-4,77,167,93),fill='#111111');td.text((164-tw,79),badge,font=bf,fill='white')
 else:
  tile=Image.new('RGB',(168,94),'#ddd');ImageDraw.Draw(tile).text((9,30),'No verified sharper scan',font=ImageFont.truetype(FONT,11),fill='black')
 sheet.paste(tile,(x,y+22))
sheet.save(HERE/'comparison_168x94.jpg',quality=97,subsampling=0)
(HERE/'manifest.json').write_text(json.dumps({'candidates':manifest,'references':[{'label':l,'path':str(p),'sha256':sha(p)} for l,p,b in refs if p and not l.startswith(('N2','T1','T2'))]},indent=2)+'\n')
print(json.dumps(manifest,indent=2))
