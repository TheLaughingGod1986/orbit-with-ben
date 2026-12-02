#!/usr/bin/env python3
"""J4348: native 1080x1920 code graphics + caption-free cover for 028 Short lift_headlights_14kms v03 (J4344 FIX V1/V4/V5).

The star is a real NASA SDO image (07_Edit-Project/code_graphics_v02/assets/sun_sdo.jpg), graded to a warm K-dwarf orange
with a soft corona: never a bare dot. Lifted navy (never black), fine grain, explainer lines dashed and faint so no straight
full-height/width seam is drawn. Zero sideways drift of the subject in every graphic.

  g1_approach  : textured star high in frame; streaks and speed rings rush outward from it (we close in fast).
                 The 16:9 centre band stays clear for the 50,000+ KM/H card.
  g2_dead_ahead: the same star dead centre of a glowing reticle, fixed reference stars bracketed on both axes;
                 the star swells, nothing slides.
  g3_headlights: a straight night road with shoulder lines, asphalt grain, a tree-line horizon, a rich sky; one pair of
                 headlights on the centre axis grows brighter and wider, beams lighting the road toward us.
  cover        : caption-free 1080x1920 cover, textured star + DEAD AHEAD inside the 16:9 centre band.

Usage: _graphics_028_headlights_v03.py <out_dir> <seconds> [--cover <cover.jpg>]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
BAND_H = round(W * 9 / 16)
BAND_Y0 = (H - BAND_H) // 2
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
SUN = REPO / "02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/07_Edit-Project/code_graphics_v02/assets/sun_sdo.jpg"
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
NAVY_TOP = np.array([30, 40, 74], np.float32)
NAVY_BOT = np.array([42, 54, 92], np.float32)
LINE = (120, 190, 255)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def sky(top=NAVY_TOP, bot=NAVY_BOT) -> np.ndarray:
    k = (YY / (H - 1))[..., None]
    return top * (1 - k) + bot * k


_STAR = None


def star_rgba() -> Image.Image:
    """SDO disc graded to a K dwarf (orange, warm-white highlights), soft limb + corona, 1200 px square."""
    global _STAR
    if _STAR is not None:
        return _STAR
    im = Image.open(SUN).convert("RGB")
    w, h = im.size
    s = min(w, h)
    im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((1200, 1200), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    lum = (0.5 * a[..., 0] + 0.4 * a[..., 1] + 0.1 * a[..., 2]) / 255.0
    lum = np.clip(lum / max(1e-3, float(np.percentile(lum, 97))), 0, 1) ** 0.75  # J4348: bright K-dwarf, not brown
    orange = np.array([255, 150, 60], np.float32)
    white = np.array([255, 236, 200], np.float32)
    rgb = orange * lum[..., None] + (white - orange) * (lum[..., None] ** 3)
    yy, xx = np.mgrid[0:1200, 0:1200].astype(np.float32)
    r = np.hypot(xx - 600, yy - 600) / 600.0
    disc = np.clip((0.86 - r) / 0.03, 0, 1)  # SDO limb sits near 0.88 of the half-size
    corona = np.exp(-np.clip(r - 0.84, 0, None) / 0.05) * (r > 0.80) * 0.55
    alpha = np.clip(disc + corona * (1 - disc), 0, 1)
    rgb = rgb * disc[..., None] + np.array([255, 170, 90], np.float32) * (1 - disc[..., None])
    out = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8)
    _STAR = Image.fromarray(out, "RGBA")
    return _STAR


def paste_star(img: Image.Image, cx: float, cy: float, radius: float) -> None:
    size = max(8, int(round(radius * 2 / 0.86)))
    st = star_rgba().resize((size, size), Image.LANCZOS)
    img.alpha_composite(st, (int(round(cx - size / 2)), int(round(cy - size / 2))))


def field(rng, m, y0=0, y1=H):
    return (rng.uniform(0, W, m), rng.uniform(y0, y1, m), rng.uniform(0.3, 1.0, m), rng.uniform(0.8, 2.2, m))


def draw_stars(d: ImageDraw.ImageDraw, xs, ys, br, sz) -> None:
    for x, y, b, s in zip(xs, ys, br, sz):
        v = int(140 + 115 * b)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(v, v, min(255, v + 12), 255))


def dashed_grid(d: ImageDraw.ImageDraw, step=120, dash=14, gap=16, color=(70, 96, 150, 255)) -> None:
    for x in range(step // 2, W, step):
        for y in range(0, H, dash + gap):
            d.line((x, y, x, y + dash), fill=color, width=1)
    for y in range(step // 2, H, step):
        for x in range(0, W, dash + gap):
            d.line((x, y, x + dash, y), fill=color, width=1)


def base_img(rng, grid=True) -> Image.Image:
    arr = sky() + rng.normal(0, 2.0, (H, W, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    if grid:
        dashed_grid(ImageDraw.Draw(img))
    return img


def finish(img: Image.Image, rng) -> bytes:
    a = np.asarray(img.convert("RGB")).astype(np.float32) + rng.normal(0, 1.6, (H, W, 1)).astype(np.float32)
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def encoder(dest: Path) -> subprocess.Popen:
    return subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
        "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)


def g1_approach(dest: Path, secs: float) -> None:
    rng = np.random.default_rng(710)
    n = round(secs * FPS)
    cx, cy = 540.0, 400.0
    m = 520
    ang = rng.uniform(0, 2 * np.pi, m)
    r0 = rng.uniform(60, 1900, m)
    br = rng.uniform(0.35, 1.0, m)
    bg = base_img(rng, grid=False)
    still = field(rng, 260)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        img = bg.copy()
        d = ImageDraw.Draw(img)
        draw_stars(d, *[v * 1 for v in still])
        # Speed rings expanding out of the star, fading as they grow.
        for k in range(6):
            ph = ((t * 0.9 + k / 6) % 1.0)
            rr = 170 + ph * 1500
            a = int(150 * (1 - ph))
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(LINE[0], LINE[1], LINE[2], a), width=2)
        # Streaks: each star rushes outward; its streak length grows with speed (distance from the star).
        r = r0 * np.exp(0.55 * t)
        r = np.where(r > 2100, r - 2040, r)
        for a_, rr, b in zip(ang, r, br):
            ln = 6 + rr * 0.10
            x1, y1 = cx + rr * np.cos(a_), cy + rr * np.sin(a_)
            x0, y0 = cx + (rr - ln) * np.cos(a_), cy + (rr - ln) * np.sin(a_)
            v = int(150 + 105 * b)
            d.line((x0, y0, x1, y1), fill=(v, v, 255, 255), width=2 if rr > 500 else 1)
        paste_star(img, cx, cy, 120 + 30 * (t / secs))
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g1 encode failed")


def reticle(d: ImageDraw.ImageDraw, cx, cy, r) -> None:
    c = (LINE[0], LINE[1], LINE[2], 230)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=3)
    d.ellipse((cx - r * 1.35, cy - r * 1.35, cx + r * 1.35, cy + r * 1.35), outline=(LINE[0], LINE[1], LINE[2], 120), width=2)
    arm = r * 2.2
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        x0, y0 = cx + sx * r * 1.05, cy + sy * r * 1.05
        x1, y1 = cx + sx * arm, cy + sy * arm
        d.line((x0, y0, x1, y1), fill=c, width=3)
        for k in range(1, 6):  # fixed reference ticks along each arm
            tx, ty = cx + sx * (r * 1.05 + k * (arm - r * 1.05) / 5), cy + sy * (r * 1.05 + k * (arm - r * 1.05) / 5)
            if sx:
                d.line((tx, ty - 12, tx, ty + 12), fill=c, width=2)
            else:
                d.line((tx - 12, ty, tx + 12, ty), fill=c, width=2)


def g2_dead_ahead(dest: Path, secs: float) -> None:
    rng = np.random.default_rng(7102)
    n = round(secs * FPS)
    cx, cy = 540.0, 400.0
    bg = base_img(rng, grid=True)
    d0 = ImageDraw.Draw(bg)
    xs, ys, br, sz = field(rng, 420)
    draw_stars(d0, xs, ys, br, sz)
    # Fixed reference stars bracketed on both axes: they never move, so the star cannot be drifting.
    refs = [(140, cy), (940, cy), (cx, 120), (cx, 760), (200, 1500), (880, 1380)]
    for x, y in refs:
        d0.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(240, 244, 255, 255))
        for sx in (-1, 1):
            d0.line((x + sx * 16, y - 16, x + sx * 16, y + 16), fill=(LINE[0], LINE[1], LINE[2], 200), width=2)
            d0.line((x + sx * 16, y - 16, x + sx * 10, y - 16), fill=(LINE[0], LINE[1], LINE[2], 200), width=2)
            d0.line((x + sx * 16, y + 16, x + sx * 10, y + 16), fill=(LINE[0], LINE[1], LINE[2], 200), width=2)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        img = bg.copy()
        rad = 95 + 95 * (t / secs) ** 1.2
        paste_star(img, cx, cy, rad)
        reticle(ImageDraw.Draw(img), cx, cy, 120 + 95 * (t / secs) ** 1.2)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g2 encode failed")


def g3_headlights(dest: Path, secs: float) -> None:
    rng = np.random.default_rng(7103)
    n = round(secs * FPS)
    vx, vy = 540.0, 720.0
    arr = sky(np.array([26, 36, 70], np.float32), np.array([46, 54, 86], np.float32))
    # Ragged tree-line ridge above the horizon (no straight horizontal seam).
    xs = np.arange(W)
    ridge = vy - 18 - 26 * np.abs(np.sin(xs / 37.0)) - 14 * np.abs(np.sin(xs / 11.3 + 1.7)) - 22 * (np.sin(xs / 160.0) + 1)
    ridge += rng.normal(0, 4, W)
    land = YY > ridge[None, :]
    arr[land] = np.array([22, 26, 36], np.float32) + rng.normal(0, 3, (int(land.sum()), 1)).astype(np.float32)
    depth = np.clip(YY - vy, 0, None)
    half = 0.80 * depth
    edge = np.abs(XX - vx) - half
    road = (edge < 0) & (YY > vy)
    grain = rng.normal(0, 1, (H, W)).astype(np.float32)
    coarse = np.asarray(Image.fromarray(((grain + 4) * 30).clip(0, 255).astype(np.uint8)).resize((W // 3, H // 3)).resize((W, H)), np.float32) / 30 - 4
    asphalt = 46 + (6 + depth / 70) * coarse + 3 * grain
    arr[road] = np.stack([asphalt, asphalt + 2, asphalt + 8], -1)[road]
    # Shoulder lines (crisp, wider near us) and centre dashes.
    shoulder = road & (edge > -(2 + depth * 0.012)) & (YY > vy + 6)
    arr[shoulder] = np.array([210, 210, 200], np.float32)
    dash = (np.abs(XX - vx) < 1.0 + depth * 0.010) & ((np.log1p(depth) * 6.0) % 2 < 1) & (YY > vy + 20)
    arr[dash] = arr[dash] * 0.45 + np.array([190, 170, 90], np.float32) * 0.55
    img0 = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d0 = ImageDraw.Draw(img0)
    sxs, sys_, sbr, ssz = field(rng, 650, 0, vy - 90)
    draw_stars(d0, sxs, sys_, sbr, ssz)
    base = np.asarray(img0.convert("RGB")).astype(np.float32)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        k = (t / secs) ** 1.3
        sep = 26 + 110 * k
        y = vy + 10 + 40 * k
        core = 5 + 12 * k
        img = base.copy()
        # Beam cones from the lamps spreading toward us over the road.
        dy = YY - y
        cone = np.clip(1 - np.abs(XX - vx) / (sep * 0.6 + dy * 0.55 + 1), 0, 1) * (dy > 0) * np.exp(-dy / (220 + 380 * k))
        img += (cone * (0.18 + 0.32 * k))[..., None] * np.array([255, 240, 210], np.float32) * road[..., None]
        for side in (-1, 1):
            r2 = (XX - (vx + side * sep / 2)) ** 2 + (YY - y) ** 2
            a = np.exp(-r2 / (2 * core * core)) + 0.30 * np.exp(-r2 / (2 * (core * 4) ** 2))
            img += (a * (0.9 + 0.3 * k))[..., None] * np.array([255, 244, 220], np.float32)
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        d = ImageDraw.Draw(im)
        # Centre-axis cue: fixed brackets either side of the lamps; the lamps stay centred as they grow.
        bx = 190
        c = (LINE[0], LINE[1], LINE[2], 220)
        for sx in (-1, 1):
            d.line((vx + sx * bx, vy - 60, vx + sx * bx, vy + 70), fill=c, width=3)
            d.line((vx + sx * bx, vy - 60, vx + sx * (bx - 26), vy - 60), fill=c, width=3)
            d.line((vx + sx * bx, vy + 70, vx + sx * (bx - 26), vy + 70), fill=c, width=3)
        for k2 in range(5):
            d.line((vx, vy - 200 + k2 * 26, vx, vy - 188 + k2 * 26), fill=c, width=2)
        p.stdin.write(finish(im, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g3 encode failed")


def cover(dest: Path) -> None:
    rng = np.random.default_rng(7104)
    img = base_img(rng, grid=True)
    d = ImageDraw.Draw(img)
    draw_stars(d, *field(rng, 520))
    cx, cy = 540.0, BAND_Y0 + BAND_H * 0.66
    paste_star(img, cx, cy, 175)
    reticle(ImageDraw.Draw(img), cx, cy, 205)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 118)
    y = BAND_Y0 + 28
    parts = [("DEAD ", (255, 255, 255, 255)), ("AHEAD", (255, 214, 0, 255))]
    total = sum(d.textlength(t, font=font) for t, _ in parts)
    x = (W - total) / 2
    for t, col in parts:
        d.text((x, y), t, font=font, fill=col, stroke_width=8, stroke_fill=(0, 0, 0, 255))
        x += d.textlength(t, font=font)
    img.convert("RGB").save(dest, quality=94)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 3.6
    out.mkdir(parents=True, exist_ok=True)
    if "--cover" in sys.argv:
        cover(Path(sys.argv[sys.argv.index("--cover") + 1]))
        print("cover ok")
        sys.exit(0)
    only = sys.argv[3] if len(sys.argv) > 3 else "all"
    if only in ("all", "g1"):
        g1_approach(out / "g1_approach.mp4", secs)
    if only in ("all", "g2"):
        g2_dead_ahead(out / "g2_dead_ahead.mp4", secs)
    if only in ("all", "g3"):
        g3_headlights(out / "g3_headlights.mp4", secs)
    print("graphics ok", out)
