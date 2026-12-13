"""Bounded v03 teaching-label component; no master, enrollment or approval.

Run with a Pillow-enabled Python: teaching_component.py --out NEW_DIRECTORY.
The transparent PNGs are components to composite over the existing animated
Kuiper graphic, not padded or flat-background finished shots.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FPS = 30
START, END = 165, 279
THIRTY, FIFTY = round(8.08 * FPS), round(9.02 * FPS)
BAND = (656.25, 1263.75)
FONT = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'


def state(frame):
    assert START <= frame < END
    # Keep both completed values hidden until their spoken-word frames.
    if frame < THIRTY:
        value = None
        extent = 30 * (frame - START) / (THIRTY - START)
    elif frame < FIFTY:
        extent = 30 + 20 * (frame - THIRTY) / (FIFTY - THIRTY)
        value = '30 AU'
    else:
        extent, value = 50, '30–50 AU'
    return dict(frame=frame, time_s=frame/FPS, label=value,
                extent_au=extent, pulse=0.5+0.5*math.sin((frame-START)/9))


def draw(frame):
    s = state(frame)
    im = Image.new('RGBA', (1080,1920))
    d = ImageDraw.Draw(im)
    bounds = []
    for text, y, size, color in [(s['label'],930,84,(255,224,0,255)),
                                 ('KUIPER BELT',1032,92,(255,255,255,255))]:
        if text is None:
            continue
        font = ImageFont.truetype(FONT,size)
        box = d.textbbox((0,0),text,font=font)
        x = (1080-(box[2]-box[0]))/2-box[0]
        d.text((x,y),text,font=font,fill=color,stroke_width=6,stroke_fill=(10,16,28,255))
        actual = d.textbbox((x,y),text,font=font,stroke_width=6)
        assert actual[0]>=0 and actual[2]<=1080
        assert BAND[0]<=actual[1]<actual[3]<=BAND[1]
        assert actual[2]-actual[0] <= 1080*.60
        bounds.append(dict(text=text,font_px=size,glyph_height_px=box[3]-box[1],
                           painted_bounds=list(actual)))
    return im, dict(**s,labels=bounds)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args(); a.out.mkdir(parents=True,exist_ok=False)
    states=[state(f) for f in range(START,END)]
    assert abs(THIRTY/FPS-8.08)<=1/FPS
    assert abs(FIFTY/FPS-9.02)<=1/FPS
    assert all(s['label'] is None for s in states if s['frame']<THIRTY)
    assert all(s['label']!='30–50 AU' for s in states if s['frame']<FIFTY)
    assert END/FPS<9.5
    report=dict(status='COMPONENT ONLY; NO ENROLLMENT OR MASTER',fps=FPS,
        graphic_frames=[START,END],number_frames={'30':THIRTY,'50':FIFTY},
        alignment='Inherited locked source alignment; no fresh transcription',
        font_sha256=hashlib.sha256(Path(FONT).read_bytes()).hexdigest(),samples=[])
    for frame in (START,THIRTY-1,THIRTY,FIFTY-1,FIFTY,END-1):
        im,info=draw(frame); dest=a.out/f'label_{frame:03d}.png'; im.save(dest)
        info['sha256']=hashlib.sha256(dest.read_bytes()).hexdigest()
        report['samples'].append(info)
    (a.out/'TEACHING_COMPONENT.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
