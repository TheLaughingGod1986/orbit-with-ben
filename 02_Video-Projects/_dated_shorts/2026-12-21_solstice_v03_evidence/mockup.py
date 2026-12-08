"""J4877 phone-size packaging mock-up (code + EPIC frame only; no generation).
Usage: python3 mockup.py <epic_jpg> <out_png>"""
import sys
from PIL import Image, ImageDraw, ImageFont
HEAVY = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
Y, W = (255, 214, 0), (255, 255, 255)
src, out = sys.argv[1], sys.argv[2]
e = Image.open(src).convert('RGB')                     # 2048x2048 EPIC
s = e.height / 1920; cw = int(1080 * s); x = (e.width - cw) // 2
frame = e.crop((x, 0, x + cw, e.height)).resize((1080, 1920), Image.LANCZOS)

MAXW = int(1080 * 0.66)   # caption width rule: <=66% of frame width

def text_block(img, lines, y, size):
    d = ImageDraw.Draw(img)
    while max(d.textlength(''.join(t for t, _ in L), font=ImageFont.truetype(HEAVY, size)) for L in lines) > MAXW:
        size -= 2
    f = ImageFont.truetype(HEAVY, size); print('caption size', size)
    for parts in lines:                                  # parts: [(text, colour)]
        full = ''.join(t for t, _ in parts); w = d.textlength(full, font=f); cx = (1080 - w) / 2
        for t, c in parts:
            d.text((cx, y), t, font=f, fill=c, stroke_width=9, stroke_fill=(0, 0, 0)); cx += d.textlength(t, font=f)
        y += int(size * 1.15)

f0 = frame.copy()   # frame 0 caption: **5 MILLION KM** NEARER THAN JULY
text_block(f0, [[('5 MILLION KM', Y)], [('NEARER THAN JULY', W)]], 300, 96)
cv = frame.copy()   # cover: **3%** CLOSER / STILL COLD?
text_block(cv, [[('3%', Y), (' CLOSER', W)], [('STILL COLD?', W)]], 300, 120)

# board: full-size pair, then phone-size (Shorts shelf tile ~ 180x320 and feed ~ 390x693)
B = Image.new('RGB', (2400, 2400), (24, 24, 24)); d = ImageDraw.Draw(B)
lab = ImageFont.truetype(HEAVY, 34)
B.paste(f0.resize((540, 960)), (60, 80)); B.paste(cv.resize((540, 960)), (660, 80))
d.text((60, 30), 'FRAME 0 (540x960 view)', font=lab, fill=W); d.text((660, 30), 'COVER (540x960 view)', font=lab, fill=W)
d.text((1300, 30), 'PHONE FEED ~390x693', font=lab, fill=W)
B.paste(f0.resize((390, 693)), (1300, 80)); B.paste(cv.resize((390, 693)), (1720, 80))
d.text((60, 1100), 'SHELF TILE ~180x320', font=lab, fill=W)
B.paste(f0.resize((180, 320)), (60, 1160)); B.paste(cv.resize((180, 320)), (280, 1160))
tf = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
d.text((60, 1540), 'Title (57 ch): Why Does Winter Start With Earth Near the Sun? Dec 21 UTC', font=tf, fill=W)
d.text((60, 1590), 'Picture: NASA EPIC 2025-12-21 frame 1 (epic_1b_20251221010436). Mock-up only: no PASS.', font=tf, fill=(180, 180, 180))
B.save(out); f0.save(out.replace('.png', '_frame0.png')); cv.save(out.replace('.png', '_cover.png'))
print('ok', out)
