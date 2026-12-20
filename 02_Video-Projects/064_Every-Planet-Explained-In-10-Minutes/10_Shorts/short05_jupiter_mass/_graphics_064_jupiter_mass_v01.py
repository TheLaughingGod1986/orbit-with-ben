#!/usr/bin/env python3
"""J6500: native 1080x1920 code graphics + caption-free cover for OWB 064 Short 5 (How Heavy Is Jupiter?).
Port of the 064 short03 v02 graphics module (J4351): same sky, grain, body and encoder helpers.

Real NASA bodies only (never flat discs):
  - Jupiter: PIA22946.jpg (3000x3000 Juno full disc, 064 harvest_J3022_v01)
  - Earth  : PIA18033.jpg (8000x8000 Suomi NPP Blue Marble 2012)

  g0_jupiter_open    : Juno Jupiter globe filling the 9:16 frame, smooth push-in + parallax stars (frame 0 & loop).
  g1_jupiter_distance: text-free Sun glow, asteroid-belt ring and Jupiter riding its 5.2 AU orbit.
  g2_jupiter_mass    : JUPITER bar (318) vs ALL OTHER PLANETS bar (~129 Earth masses, 40.5 %) in the upper frame,
                       centre band y=840..1240 left clear for the Teach card.
  g3_jupiter_size    : text-free Jupiter beside Earth at true 11.2x width ratio (basketball vs grape).
  cover              : caption-free cover, Jupiter globe + 318 EARTHS inside the 16:9 band.

Usage: _graphics_064_jupiter_mass_v01.py <out_dir> <seconds> [--cover <cover.jpg>]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None

W, H, FPS = 1080, 1920, 30
BAND_H = round(W * 9 / 16)
BAND_Y0 = (H - BAND_H) // 2

NAS_ROOT = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
JUP_SRC = NAS_ROOT / "064_Every-Planet-Explained-In-10-Minutes/03_Reference-Material/harvest_J3022_v01/PIA22946.jpg"
EARTH_SRC = NAS_ROOT / "033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01/PIA18033.jpg"
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"

NAVY_TOP = np.array([28, 38, 72], np.float32)
NAVY_BOT = np.array([42, 54, 92], np.float32)
LINE = (126, 196, 255)
JUP_GLOW = np.array([235, 190, 140], np.float32)
EARTH_GLOW = np.array([90, 175, 255], np.float32)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

_BODIES: dict[str, Image.Image] = {}


def sky(top=NAVY_TOP, bot=NAVY_BOT) -> np.ndarray:
    k = (YY / (H - 1))[..., None]
    return top * (1 - k) + bot * k


def big_sky(rng, pad: int = 320) -> Image.Image:
    """V1: one oversized seamless sky canvas (W+pad x H+pad); g0 crops a moving window from it, never wraps."""
    bw, bh = W + pad, H + pad
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
    k = (yy / (bh - 1))[..., None]
    arr = NAVY_TOP * (1 - k) + NAVY_BOT * k
    g1 = np.exp(-((xx - bw * 0.25) ** 2 + (yy - bh * 0.18) ** 2) / (2 * 560.0 ** 2))
    g2 = np.exp(-((xx - bw * 0.78) ** 2 + (yy - bh * 0.82) ** 2) / (2 * 600.0 ** 2))
    arr += g1[..., None] * np.array([28, 44, 72], np.float32)
    arr += g2[..., None] * np.array([48, 28, 22], np.float32)
    arr += rng.normal(0, 2.8, (bh, bw, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(img)
    xs, ys = rng.uniform(0, bw, 1500), rng.uniform(0, bh, 1500)
    draw_stars(d, xs, ys, rng.uniform(0.35, 1.0, 1500), rng.uniform(1.0, 2.6, 1500))
    return img


def lit_disc_box(im: Image.Image, pad: float = 0.92, thresh: int = 30) -> tuple[int, int, int, int]:
    """Square crop centred on the actual lit disc (V3): disc radius = pad of the crop half-size."""
    small = im.convert("L").reduce(10)
    a = np.asarray(small)
    ys, xs = np.where(a > thresh)
    cx = (xs.min() + xs.max() + 1) / 2 * 10
    cy = (ys.min() + ys.max() + 1) / 2 * 10
    r = max(xs.max() - xs.min() + 1, ys.max() - ys.min() + 1) / 2 * 10
    half = r / pad
    return (int(cx - half), int(cy - half), int(cx + half), int(cy + half))


def body_rgba(key: str, src: Path, limb_frac: float, glow_rgb: np.ndarray, sat: float = 1.22,
              bright: float = 1.06, glow_strength: float = 0.45, crop_lit: bool = False) -> Image.Image:
    if key in _BODIES:
        return _BODIES[key]
    im = Image.open(src).convert("RGB")
    w, h = im.size
    s = min(w, h)
    box = lit_disc_box(im) if crop_lit else ((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)
    im = im.crop(box).resize((1200, 1200), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:1200, 0:1200].astype(np.float32)
    r = np.hypot(xx - 600.0, yy - 600.0) / 600.0
    disc = np.clip((limb_frac - r) / 0.025, 0.0, 1.0)
    halo = np.exp(-np.clip(r - (limb_frac - 0.015), 0.0, None) / 0.055) * (r > limb_frac - 0.04) * glow_strength
    alpha = np.clip(disc + halo * (1.0 - disc), 0.0, 1.0)
    rgb = a * disc[..., None] + glow_rgb * (1.0 - disc[..., None])
    out = np.dstack([np.clip(rgb, 0, 255), alpha * 255.0]).astype(np.uint8)
    _BODIES[key] = Image.fromarray(out, "RGBA")
    return _BODIES[key]


JUP_LIMB = 0.85


def jup_rgba(sat: float = 1.14, bright: float = 1.06) -> Image.Image:
    # PIA22946's disc does not fill the square; crop to the lit disc first, then trim cleanly inside its limb.
    return body_rgba(f"jup_{sat}_{bright}", JUP_SRC, JUP_LIMB, JUP_GLOW, sat=sat, bright=bright, glow_strength=0.40,
                     crop_lit=True)


EARTH_LIMB = 0.885  # crop puts the lit limb at 0.92 (0.905 on the shorter axis); trim cleanly inside it


def earth_rgba() -> Image.Image:
    # V3: PIA18033's lit disc spans only ~0.845 of the frame, so crop to the lit disc first, then trim inside it.
    return body_rgba("earth", EARTH_SRC, EARTH_LIMB, EARTH_GLOW, sat=1.20, bright=1.08, glow_strength=0.55,
                     crop_lit=True)


def paste_body(img: Image.Image, body: Image.Image, cx: float, cy: float, radius: float, limb_frac: float = 0.92) -> None:
    size = max(16, int(round(radius * 2 / limb_frac)))
    st = body.resize((size, size), Image.LANCZOS)
    img.alpha_composite(st, (int(round(cx - size / 2)), int(round(cy - size / 2))))


def field(rng, m: int, y0: int = 0, y1: int = H):
    return (rng.uniform(0, W, m), rng.uniform(y0, y1, m), rng.uniform(0.35, 1.0, m), rng.uniform(1.0, 2.6, m))


def draw_stars(d: ImageDraw.ImageDraw, xs, ys, br, sz) -> None:
    for x, y, b, s in zip(xs, ys, br, sz):
        v = int(155 + 100 * b)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(v, v, min(255, v + 14), 255))


def dashed_grid(d: ImageDraw.ImageDraw, step=120, dash=14, gap=18, color=(72, 98, 152, 255)) -> None:
    for x in range(step // 2, W, step):
        for y in range(0, H, dash + gap):
            d.line((x, y, x, y + dash), fill=color, width=1)
    for y in range(step // 2, H, step):
        for x in range(0, W, dash + gap):
            d.line((x, y, x + dash, y), fill=color, width=1)


def nebula_sky(rng, grid: bool = True) -> Image.Image:
    arr = sky()
    # Soft dusty-amber and ice-blue atmospheric wash so top/bottom regions always carry organic variation & texture.
    cx1, cy1 = W * 0.25, H * 0.18
    cx2, cy2 = W * 0.78, H * 0.82
    g1 = np.exp(-((XX - cx1) ** 2 + (YY - cy1) ** 2) / (2 * 520.0 ** 2))
    g2 = np.exp(-((XX - cx2) ** 2 + (YY - cy2) ** 2) / (2 * 560.0 ** 2))
    arr += g1[..., None] * np.array([28, 44, 72], np.float32)
    arr += g2[..., None] * np.array([48, 28, 22], np.float32)
    arr += rng.normal(0, 2.8, (H, W, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    if grid:
        dashed_grid(ImageDraw.Draw(img))
    return img


def finish(img: Image.Image, rng) -> bytes:
    a = np.asarray(img.convert("RGB")).astype(np.float32) + rng.normal(0, 1.8, (H, W, 1)).astype(np.float32)
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def encoder(dest: Path) -> subprocess.Popen:
    return subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
        "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)


def g0_jupiter_open(dest: Path, secs: float) -> None:
    """Frame-0 Jupiter open: Juno globe (PIA22946) over a textured starfield, smooth push-in with parallax drift."""
    rng = np.random.default_rng(6501)
    big = big_sky(rng, 320)
    near = field(rng, 160)
    jup = jup_rgba(sat=1.18, bright=1.08)
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        rad = 430.0 + 150.0 * t
        cx_j = W / 2.0 + 30.0 * t
        cy_j = 980.0 + 20.0 * t
        ox = 250.0 - 52.0 * t
        oy = 24.0 + 70.0 * t
        img = big.transform((W, H), Image.AFFINE, (1, 0, ox, 0, 1, oy), resample=Image.BILINEAR)
        dn = ImageDraw.Draw(img)
        draw_stars(dn, (near[0] + 120.0 * t) % W, (near[1] - 150.0 * t) % H, near[2], near[3] * 1.15)
        paste_body(img, jup.rotate(-4.0 * t, resample=Image.BICUBIC, expand=False), cx_j, cy_j, rad, JUP_LIMB)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g0_jupiter_open encode failed")


def g1_jupiter_distance(dest: Path, secs: float) -> None:
    """Text-free: warm Sun glow low in frame, a dotted asteroid-belt ring, and Jupiter gliding along its wide
    dashed 5.2 AU orbit far beyond it (upper frame)."""
    rng = np.random.default_rng(6502)
    bg = nebula_sky(rng, grid=True)
    draw_stars(ImageDraw.Draw(bg), *field(rng, 480))
    sx, sy = 540.0, 1700.0
    glow = np.exp(-((XX - sx) ** 2 + (YY - sy) ** 2) / (2 * 150.0 ** 2))
    core = np.clip(1.4 * np.exp(-((XX - sx) ** 2 + (YY - sy) ** 2) / (2 * 60.0 ** 2)), 0, 1)
    base = np.asarray(bg.convert("RGB")).astype(np.float32)
    base += glow[..., None] * np.array([150, 95, 30], np.float32) + core[..., None] * np.array([90, 90, 60], np.float32)
    bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(bg)
    belt_r = 520.0
    for k in range(900):
        a = rng.uniform(np.pi * 1.02, np.pi * 1.98)
        r = belt_r + rng.normal(0, 26)
        x, y = sx + r * np.cos(a), sy + r * np.sin(a) * 0.62
        s_ = rng.uniform(1.0, 2.4)
        v = int(rng.uniform(150, 215))
        d.ellipse((x - s_, y - s_, x + s_, y + s_), fill=(v, v - 10, v - 30, 255))
    orb_r = 1150.0
    th = np.linspace(np.pi * 1.10, np.pi * 1.90, 220)
    for t0, t1 in zip(th[::2], th[1::2]):
        d.line((sx + orb_r * np.cos(t0), sy + orb_r * np.sin(t0) * 0.82, sx + orb_r * np.cos(t1), sy + orb_r * np.sin(t1) * 0.82),
               fill=(*LINE, 200), width=3)
    jup = jup_rgba()
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        f = i / max(1, n - 1)
        a = np.pi * (1.36 + 0.10 * f)
        img = bg.copy()
        paste_body(img, jup, sx + orb_r * np.cos(a), sy + orb_r * np.sin(a) * 0.82, 120.0 + 10.0 * f, JUP_LIMB)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g1_jupiter_distance encode failed")


def g2_jupiter_mass(dest: Path, secs: float) -> None:
    """Jupiter (318 Earth masses) vs all other planets combined (~128.8 Earth masses: Saturn 95.2, Neptune 17.1,
    Uranus 14.5, Earth 1, Venus 0.82, Mars 0.11, Mercury 0.06; NASA fact sheets). Bars in the upper frame
    (y<=760); centre band y=840..1240 clear for the Teach card; captions zone clear."""
    rng = np.random.default_rng(6503)
    bg = nebula_sky(rng, grid=True)
    draw_stars(ImageDraw.Draw(bg), *field(rng, 480))
    jup = jup_rgba()
    font_lbl = ImageFont.truetype(FONT, 38)
    ratio = 128.8 / 317.8
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        frac = i / max(1, n - 1)
        grow = min(1.0, frac / 0.55)
        ease = 1.0 - (1.0 - grow) ** 3
        img = bg.copy()
        paste_body(img, jup, 540.0, 330.0, 150.0 + 8.0 * frac, JUP_LIMB)
        d = ImageDraw.Draw(img)
        bar_x0, bar_w, bar_h = 130, 820, 42
        d.rounded_rectangle((bar_x0, 585, bar_x0 + bar_w, 585 + bar_h), radius=10, fill=(38, 52, 88, 220),
                            outline=(255, 200, 90, 210), width=2)
        d.rounded_rectangle((bar_x0, 585, bar_x0 + max(14, int(bar_w * ease)), 585 + bar_h), radius=10,
                            fill=(255, 214, 0, 255))
        d.text((bar_x0, 536), "JUPITER", font=font_lbl, fill=(255, 230, 160, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        d.rounded_rectangle((bar_x0, 710, bar_x0 + bar_w, 710 + bar_h), radius=10, fill=(38, 52, 88, 220),
                            outline=(110, 175, 240, 200), width=2)
        d.rounded_rectangle((bar_x0, 710, bar_x0 + max(14, int(bar_w * ratio * ease)), 710 + bar_h), radius=10,
                            fill=(72, 168, 255, 240))
        d.text((bar_x0, 661), "ALL OTHER PLANETS", font=font_lbl, fill=(220, 240, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g2_jupiter_mass encode failed")


def g3_jupiter_size(dest: Path, secs: float) -> None:
    """Text-free: Jupiter beside Earth at the true width ratio (69,911 / 6,371 km = 11.0x), slow push-in."""
    rng = np.random.default_rng(6504)
    bg = nebula_sky(rng, grid=False)
    draw_stars(ImageDraw.Draw(bg), *field(rng, 520))
    jup = jup_rgba()
    earth = earth_rgba()
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        f = i / max(1, n - 1)
        rj = 400.0 + 30.0 * f
        img = bg.copy()
        paste_body(img, jup, 540.0 - 70.0, 900.0, rj, JUP_LIMB)
        paste_body(img, earth, 540.0 + rj - 70.0 + 70.0, 900.0 + rj * 0.55, rj / 11.0, EARTH_LIMB)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g3_jupiter_size encode failed")


def cover(dest: Path) -> None:
    """Caption-free 1080x1920 cover: vibrant Jupiter globe + 318 EARTHS in the 16:9 centre band."""
    rng = np.random.default_rng(6505)
    arr = sky(np.array([26, 46, 98], np.float32), np.array([62, 42, 78], np.float32))
    g1 = np.exp(-((XX - 540.0) ** 2 + (YY - (BAND_Y0 + BAND_H * 0.65)) ** 2) / (2 * 520.0 ** 2))
    arr += g1[..., None] * np.array([78, 50, 18], np.float32)
    arr += rng.normal(0, 2.4, (H, W, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(img)
    draw_stars(d, *field(rng, 600))
    paste_body(img, jup_rgba(sat=1.40, bright=1.10), 540.0, BAND_Y0 + 382.0, 200.0, JUP_LIMB)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 110)
    y = BAND_Y0 + 26
    parts = [("318 ", (255, 214, 0, 255)), ("EARTHS", (255, 255, 255, 255))]
    total = sum(d.textlength(t, font=font) for t, _ in parts)
    x = (W - total) / 2
    for t, col in parts:
        d.text((x, y), t, font=font, fill=col, stroke_width=8, stroke_fill=(0, 0, 0, 255))
        x += d.textlength(t, font=font)
    img.convert("RGB").save(dest, quality=94)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 3.8
    out.mkdir(parents=True, exist_ok=True)
    if "--cover" in sys.argv:
        cover(Path(sys.argv[sys.argv.index("--cover") + 1]))
        print("cover ok")
        sys.exit(0)
    only = sys.argv[3] if len(sys.argv) > 3 else "all"
    for key, fn, name in (("g0", g0_jupiter_open, "g0_jupiter_open"), ("g1", g1_jupiter_distance, "g1_jupiter_distance"),
                          ("g2", g2_jupiter_mass, "g2_jupiter_mass"), ("g3", g3_jupiter_size, "g3_jupiter_size")):
        if only in ("all", key):
            fn(out / f"{name}.mp4", secs)
    print("graphics ok", out)
