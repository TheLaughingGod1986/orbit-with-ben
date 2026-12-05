#!/usr/bin/env python3
"""J4579: OWB 064 Short 2 custom cover v02 (HEAT TRAP). £0: Pillow + ffmpeg, cleared assets only.

usage: _build_064_short02_cover_v02.py <out.jpg>
Venus: SVS 14095 frame at 39.0 s, masked to the planet's own limb, so the probe (which is off the limb)
never enters the picture. Uranus: SVS 20390 Shot 8 frame at 7.0 s. Nothing is generated.
"""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

VP = Path("/Volumes/data/mac-mini-archive/2026-10-24/YouTube/orbit-with-ben/02_Video-Projects/023_What-Happened-To-Venus/07_Edit-Project/nasa_pool_v01/harvest_v04/svs14095_14095_ParkerVenus_YouTube_NoText_NoMusic.mp4")
UP = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01/svs20390_Shot8_4k.mp4")
FONT = Path(__file__).resolve().parents[3] / "033_Why-This-Planet-Has-21-Year-Winters/08_Thumbnail/fonts/BebasNeue-Regular.ttf"
W, H = 1080, 1920
BAND = (653, 1267)          # 16:9 centre crop
LIMB_Y, URA_Y = 864, 1064   # lowest point of Venus, top of Uranus


def frame(src, t):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "f.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(src), "-frames:v", "1", str(p)], check=True)
        return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)


def sm(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# tinted space: ember above the seam, deep blue below, dark in the seam
mix = sm(yy, 800, 1120)[..., None]
img = (1 - mix) * np.array([58, 20, 8]) + mix * np.array([6, 30, 84])

# Venus
v = frame(VP, 39.0)
lum = v.mean(2)
sl = np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(float)
pts = [(y, 800 + int(np.argmax(sl[y, 800:] < 100))) for y in list(range(0, 60, 15)) + list(range(460, 1075, 20))]


def circle(px, py):
    px, py = np.asarray(px, float), np.asarray(py, float)
    s = np.linalg.lstsq(np.c_[px, py, np.ones_like(px)], -(px**2 + py**2), rcond=None)[0]
    cx, cy = -s[0] / 2, -s[1] / 2
    return cx, cy, float(np.sqrt(cx * cx + cy * cy - s[2]))


ys, xs = [p[0] for p in pts], [p[1] for p in pts]
cx, cy, R = circle(xs, ys)
ys, xs = np.array(ys), np.array(xs)
print("limb fit", cx, cy, R, "apex x", cx + R, "resid", np.abs(np.hypot(xs - cx, ys - cy) - R).max())
g = np.clip(v / 255, 0, 1)
l = g.mean(2, keepdims=True)
g = np.clip(l + (g - l) * 1.2, 0, 1) * np.array([1.0, .87, .52])
g = np.clip(g, 0, 1) ** 1.45 * 255
# rotate clockwise: source (x, y) -> canvas x = W-1-y, canvas y = x + dy; limb apex lands on LIMB_Y
dy = int(round(LIMB_Y - (cx + R)))
sy, sx = np.mgrid[0:1080, 0:1920].astype(np.float32)
mask = 1 - sm(np.hypot(sx - cx, sy - cy), R - 9, R - 4)
layer = np.zeros((H, W, 3), np.float32); alpha = np.zeros((H, W), np.float32)
rg, rm = np.rot90(g, -1), np.rot90(mask, -1)     # 1920 x 1080
y0 = max(0, -dy); n = min(1920 - y0, H - max(0, dy))
layer[max(0, dy):max(0, dy) + n] = rg[y0:y0 + n]; alpha[max(0, dy):max(0, dy) + n] = rm[y0:y0 + n]
vcx, vcy = W - 1 - cy, cx + dy
d = np.hypot(xx - vcx, yy - vcy) - R
img += (np.exp(-np.clip(d, 0, None) / 46) * (d > -16))[..., None] * np.array([235, 105, 18]) * .62
img = img * (1 - alpha[..., None]) + layer * alpha[..., None]

# Uranus
u = frame(UP, 7.0)
ul = u.max(2)
urows = list(range(650, 1700, 50))                       # lit left limb only; rings are narrower than 60 px runs
ue = []
for y in urows:
    on = (u[y, :, 1] - u[y, :, 0]) > 45
    run = np.convolve(on, np.ones(60), "valid") >= 60
    ue.append(int(np.argmax(run)))
ucx, ucy, uR = circle(ue, urows)
print("uranus fit", ucx, ucy, uR, "resid", np.abs(np.hypot(np.array(ue) - ucx, np.array(urows) - ucy) - uR).max())
k = 1070 / (2 * uR)
us = Image.fromarray(u.astype(np.uint8)).resize((round(3840 * k), round(2160 * k)), Image.LANCZOS)
ua = np.asarray(us).astype(np.float32)
ox = round(W / 2 + 24 - ucx * k); oy = round(URA_Y + 535 - ucy * k)
can = np.zeros((H, W, 3), np.float32)
h = min(H - oy, ua.shape[0]); 
xs0 = max(0, -ox); xd = max(0, ox); w = min(W - xd, ua.shape[1] - xs0)
can[oy:oy + h, xd:xd + w] = ua[:h, xs0:xs0 + w]
r, gg, b = can[..., 0], can[..., 1], can[..., 2]
ucyan = np.stack([r * 1.25, gg * 1.12, b * 1.45 + gg * .12], 2)
ucyan *= sm(yy, URA_Y - 78, URA_Y - 8)[..., None]
ud = np.hypot(xx - (W / 2 + 24), yy - (URA_Y + 535)) - 535
img += (np.exp(-np.clip(ud, 0, None) / 60))[..., None] * np.array([20, 120, 190]) * .5 * sm(yy, 960, 1080)[..., None]
disc = (1 - sm(ud, -6, 2))[..., None]
img = img * (1 - disc) + np.array([4, 40, 70]) * disc          # night edge stays deep blue, not black
img = 255 - (255 - np.clip(img, 0, 255)) * (255 - np.clip(ucyan, 0, 255)) / 255

out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
# text
f = ImageFont.truetype(str(FONT), 262)
words = [("HEAT", (255, 224, 0)), ("TRAP", (255, 255, 255))]
gap = 60
bbs = [f.getbbox(t) for t, _ in words]
total = sum(b[2] - b[0] for b in bbs) + gap
x = (W - total) / 2
top = bbs[0][1]; cap = bbs[0][3] - top
ty = (LIMB_Y + URA_Y) / 2 - cap / 2 - top
sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh); px = x
for (t, _), bb in zip(words, bbs):
    sd.text((px - bb[0], ty + 6), t, font=f, fill=255, stroke_width=24, stroke_fill=255); px += bb[2] - bb[0] + gap
out.paste((4, 6, 14), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
dr = ImageDraw.Draw(out); boxes = []
for (t, c), bb in zip(words, bbs):
    dr.text((x - bb[0], ty), t, font=f, fill=c, stroke_width=15, stroke_fill=(0, 0, 0))
    boxes.append(dr.textbbox((x - bb[0], ty), t, font=f, stroke_width=15)); x += bb[2] - bb[0] + gap
assert min(b[1] for b in boxes) > BAND[0] and max(b[3] for b in boxes) < BAND[1]
print("text", boxes, "fill width share", total / W)
dest = Path(sys.argv[1]); assert not dest.exists(), "never overwrite"
out.save(dest, quality=94, subsampling=0)
