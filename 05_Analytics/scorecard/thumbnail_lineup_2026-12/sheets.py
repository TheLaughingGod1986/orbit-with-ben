import json,textwrap
from PIL import Image,ImageDraw,ImageFont
p=json.load(open('pairs_key.json'))['pairs']
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',11)
FB=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',14)
W,H=168,94
def thumb(i): return Image.open(f'thumbs/{i}.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
blind=[]
for ver in ('thumb','titled'):
    rowh=H+(58 if ver=='titled' else 0)+22
    for s in range(7):
        rows=p[s*10:(s+1)*10]
        im=Image.new('RGB',(70+2*W+30,len(rows)*rowh+10),'white'); d=ImageDraw.Draw(im)
        for k,x in enumerate(rows):
            y=5+k*rowh
            d.text((5,y+H//2-8),x['pairId'],fill='black',font=FB)
            for j,(side,vid,t) in enumerate((('A',x['left'],x['leftTitle']),('B',x['right'],x['rightTitle']))):
                X=70+j*(W+30)
                d.text((X,y),side,fill='black',font=FB)
                im.paste(thumb(vid),(X,y+18))
                if ver=='titled':
                    for li,line in enumerate(textwrap.wrap(t,30)[:4]):
                        d.text((X,y+18+H+3+li*13),line,fill='black',font=F)
            d.line((0,y+rowh-3,im.width,y+rowh-3),fill=(200,200,200))
        im.save(f'sheets/{ver}_sheet{s+1}.png')
