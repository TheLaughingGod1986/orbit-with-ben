"""J6463: non-destructive archive crops, house band, review evidence."""
import hashlib,json,subprocess,sys
from pathlib import Path
from PIL import Image,ImageOps,ImageEnhance,ImageFont,ImageDraw,ImageFilter
ROOT=Path('/Volumes/data/studio-live/ww2/02_Video-Projects')
HERE=Path(__file__).resolve().parent
OUT=Path('/Volumes/MiniWork/scratch/J6463-output');OUT.mkdir(exist_ok=True)
FONT='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
W,H,BAND=1280,720,136
film=lambda n: next(ROOT.glob(n+'_*'))
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[('N3','005','03_Picture/archive/a16b_loc_fsa_8e00843_wickes_transfer.jpg','f54b2f43b4ac1c35dde111ad28c3219444299da1f7d6c29a8736b0f3a4be53c4',(1000,1450,3510,2595),'4 TONS')]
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
 p=OUT/f'{num}_J6463_{key}_v01.jpg';im.save(p,quality=95,subsampling=0)
 im.resize((168,94),Image.Resampling.LANCZOS).save(HERE/f'{key}_168.jpg',quality=95)
 cmd=[sys.executable,str(HERE.parents[2]/'00_Brand/Channel-Setup/tools/thumb_preview.py'),'long',str(p),'--out',str(OUT/f'{key}_score_sheet.jpg'),'--score']
 r=subprocess.run(cmd,text=True,capture_output=True)
 (HERE/f'{key}_score.txt').write_text(r.stdout+r.stderr)
 manifest.append(dict(variant=key,film=num,source=str(src),source_sha256=expected,source_dimensions=original.size,crop_xyxy=box,scale=scale,file=p.name,sha256=sha(p),nas_path=str(film(num)/'08_Thumbs/J6463_v01'/p.name),score_exit=r.returncode,score_output=r.stdout.strip()))

# Duration badge for phone-size review only; excluded from deliverable.
tile=Image.open(p).convert('RGB').resize((168,94),Image.Resampling.LANCZOS)
td=ImageDraw.Draw(tile);bf=ImageFont.truetype(FONT,11);badge='14:47'
tw=td.textlength(badge,font=bf)
td.rectangle((164-tw-4,77,167,93),fill='#111111')
td.text((164-tw,79),badge,font=bf,fill='white')
tile.save(HERE/'N3_168_badge.jpg',quality=95,subsampling=0)
(HERE/'manifest.json').write_text(json.dumps({'candidates':manifest},indent=2)+'\n')
print(json.dumps(manifest,indent=2))
