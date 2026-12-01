#!/usr/bin/env python3
"""J4350: native 1080x1920 code graphics + caption-free cover for OWB 064 Short 3 (Why Did Mars Freeze?) v01.

Real NASA bodies only (never flat discs):
  - Mars : PIA00407.jpg (6787x6787 Viking Orbiter global mosaic, icy north polar cap + Valles Marineris)
  - Earth: PIA18033.jpg (8000x8000 Suomi NPP Blue Marble 2012)

Lifted navy (never black), fine grain, dashed faint explainer grid (no straight full-height/width seams).

  g0_mars_open    : Real Viking Mars globe (PIA00407) with glowing white north polar ice cap filling the 9:16
                    frame over a richly textured starfield, smooth push-in (1.00 -> 1.16) for Frame 0 & loop.
  g1_mars_orbit   : Real Earth (PIA18033) vs Mars (PIA00407) size & 1.5 AU / 228M KM distance diagram
                    ("At 228M km, 1.5 AU orbits Mars, about half Earth's width").
  g2_mars_pressure: Real Earth vs Mars thin-atmosphere pressure comparison bar (Earth 100% vs Mars 6.36 mbar
                    < 1% of Earth) in the upper frame, leaving the centre 16:9 band clear for the Teach card.
  cover           : Dedicated caption-free 1080x1920 cover, vibrant Mars globe + MARS FROZE inside 16:9 band.

Usage: _graphics_064_mars_froze_v01.py <out_dir> <seconds> [--cover <cover.jpg>]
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
MARS_SRC = NAS_ROOT / "031_What-Happens-When-Earths-Magnetic-Field-Flips/07_Edit-Project/harvest_v01/PIA00407.jpg"
EARTH_SRC = NAS_ROOT / "033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01/PIA18033.jpg"
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"

NAVY_TOP = np.array([28, 38, 72], np.float32)
NAVY_BOT = np.array([42, 54, 92], np.float32)
LINE = (126, 196, 255)
MARS_GLOW = np.array([235, 130, 75], np.float32)
EARTH_GLOW = np.array([90, 175, 255], np.float32)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

_BODIES: dict[str, Image.Image] = {}


def sky(top=NAVY_TOP, bot=NAVY_BOT) -> np.ndarray:
    k = (YY / (H - 1))[..., None]
    return top * (1 - k) + bot * k


def body_rgba(key: str, src: Path, limb_frac: float, glow_rgb: np.ndarray, sat: float = 1.22,
              bright: float = 1.06, glow_strength: float = 0.45) -> Image.Image:
    if key in _BODIES:
        return _BODIES[key]
    im = Image.open(src).convert("RGB")
    w, h = im.size
    s = min(w, h)
    im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((1200, 1200), Image.LANCZOS)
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


def mars_rgba(sat: float = 1.24, bright: float = 1.08) -> Image.Image:
    # PIA00407 disc reaches ~0.95 of the square radius; trim cleanly inside 0.925 so zero black edge leaks.
    return body_rgba(f"mars_{sat}_{bright}", MARS_SRC, 0.925, MARS_GLOW, sat=sat, bright=bright, glow_strength=0.42)


def earth_rgba() -> Image.Image:
    # PIA18033 Blue Marble disc reaches ~0.94 of square radius.
    return body_rgba("earth", EARTH_SRC, 0.915, EARTH_GLOW, sat=1.20, bright=1.08, glow_strength=0.55)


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


def g0_mars_open(dest: Path, secs: float) -> None:
    """Frame-0 Mars open: crisp Viking Mars (PIA00407) with glowing icy north polar cap & red Valles Marineris
    over a richly textured starfield, zooming smoothly inward with parallax star drift so Frame 0 opens with
    clean, strong motion (f0diff >= 2.0, motion >= 10, black = 0.000, zero artifacts over the planet)."""
    rng = np.random.default_rng(6401)
    bg = nebula_sky(rng, grid=False)
    d0 = ImageDraw.Draw(bg)
    draw_stars(d0, *field(rng, 1100))
    bg_arr = np.asarray(bg.convert("RGB")).astype(np.float32)
    mars = mars_rgba(sat=1.28, bright=1.08)
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        # Strong, clean push-in (155 px/sec radial growth) + gentle glide toward the frozen polar cap
        rad = 450.0 + 155.0 * t
        cx_m = W / 2.0 - 52.0 * t
        cy_m = 1055.0 + 46.0 * t
        shift_y = int(round(64.0 * t))
        shift_x = int(round(-38.0 * t))
        frame_bg = np.roll(np.roll(bg_arr, shift_y, axis=0), shift_x, axis=1)
        img = Image.fromarray(np.clip(frame_bg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        mars_rot = mars.rotate(-5.0 * t, resample=Image.BICUBIC, expand=False)
        paste_body(img, mars_rot, cx_m, cy_m, rad, 0.925)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g0_mars_open encode failed")


def g1_mars_orbit(dest: Path, secs: float) -> None:
    """Native 9:16 explainer diagram: Mars at 1.5 AU / 228M KM, about half Earth's width.
    Real Blue Marble Earth (PIA18033) beside real Viking Mars (PIA00407), animated scale ticks & orbital arc."""
    rng = np.random.default_rng(6402)
    bg = nebula_sky(rng, grid=True)
    draw_stars(ImageDraw.Draw(bg), *field(rng, 500))
    earth = earth_rgba()
    mars = mars_rgba()
    font_big = ImageFont.truetype(FONT, 54)
    font_sub = ImageFont.truetype(FONT, 38)
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        frac = i / max(1, n - 1)
        ease = 1.0 - (1.0 - min(1.0, frac * 1.45)) ** 3
        img = bg.copy()
        d = ImageDraw.Draw(img)
        # Curved dashed orbital arc sweeping behind the planets
        arc_r = 1200
        for deg in range(-28, 29, 3):
            rad_a = np.deg2rad(deg)
            x1 = 540 + arc_r * np.sin(rad_a)
            y1 = 1900 - arc_r * np.cos(rad_a)
            rad_b = np.deg2rad(deg + 1.4)
            x2 = 540 + arc_r * np.sin(rad_b)
            y2 = 1900 - arc_r * np.cos(rad_b)
            d.line((x1, y1, x2, y2), fill=(LINE[0], LINE[1], LINE[2], 140), width=3)
        # Earth (left) radius 235 px, Mars (right) radius 125 px (~0.53x Earth width) — real bodies!
        ex, ey, er = 325.0, 920.0, 220.0 + 12.0 * frac
        mx, my, mr = 785.0, 920.0, (117.0 + 6.0 * frac) * (0.70 + 0.30 * ease)
        paste_body(img, earth, ex, ey, er, 0.915)
        paste_body(img, mars, mx, my, mr, 0.925)
        d = ImageDraw.Draw(img)
        # Diameter measurement brackets below both worlds (strictly inside 16:9 band & well above 0.78*H captions!)
        by = 1195
        c_line = (LINE[0], LINE[1], LINE[2], int(230 * ease))
        # Earth diameter bar
        ew = er * 2 * ease
        d.line((ex - ew / 2, by, ex + ew / 2, by), fill=c_line, width=5)
        for sx in (-1, 1):
            d.line((ex + sx * ew / 2, by - 14, ex + sx * ew / 2, by + 14), fill=c_line, width=4)
        # Mars diameter bar
        mw = mr * 2 * ease
        c_mars = (255, 214, 0, int(245 * ease))
        d.line((mx - mw / 2, by, mx + mw / 2, by), fill=c_mars, width=5)
        for sx in (-1, 1):
            d.line((mx + sx * mw / 2, by - 14, mx + sx * mw / 2, by + 14), fill=c_mars, width=4)
        # Short labels (<= 4 words each, in large house type)
        for txt, cx_t, y_t, col, fnt in [
            ("EARTH", ex, 625, (235, 245, 255, int(240 * ease)), font_sub),
            ("MARS", mx, 720, (255, 214, 0, int(250 * ease)), font_sub),
            ("HALF EARTH'S WIDTH", 540, 1245, (255, 255, 255, int(250 * ease)), font_big),
            ("1.5 AU · 228M KM", 540, 420, (165, 215, 255, int(240 * ease)), font_big),
        ]:
            box = d.textbbox((0, 0), txt, font=fnt, stroke_width=5)
            tx = cx_t - (box[2] - box[0]) / 2 - box[0]
            d.text((tx, y_t), txt, font=fnt, fill=col, stroke_width=5, stroke_fill=(0, 0, 0, int(235 * ease)))
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g1_mars_orbit encode failed")


def g2_mars_pressure(dest: Path, secs: float) -> None:
    """Native 9:16 explainer diagram: Earth vs Mars surface atmospheric pressure.
    Real Earth & Mars bodies + animated bar gauge sit cleanly in the upper frame (y=240..780),
    leaving y=840..1240 completely clear for the synced Teach card (6.36 MBAR / < 1% OF EARTH)
    and y=1460..1620 completely clear for captions."""
    rng = np.random.default_rng(6403)
    bg = nebula_sky(rng, grid=True)
    draw_stars(ImageDraw.Draw(bg), *field(rng, 480))
    earth = earth_rgba()
    mars = mars_rgba()
    font_lbl = ImageFont.truetype(FONT, 38)
    font_num = ImageFont.truetype(FONT, 42)
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        frac = i / max(1, n - 1)
        grow = min(1.0, frac / 0.55)
        ease = 1.0 - (1.0 - grow) ** 3
        img = bg.copy()
        # Real Earth & Mars side-by-side in the upper band (y=410)
        paste_body(img, earth, 300.0, 410.0, 130.0 + 6.0 * frac, 0.915)
        paste_body(img, mars, 780.0, 410.0, 118.0 + 6.0 * frac, 0.925)
        d = ImageDraw.Draw(img)
        # Pressure comparison bars right below the globes (y=585..715, strictly above Teach card at y=860!)
        bar_x0, bar_w, bar_h = 130, 820, 42
        # Earth 100% bar (bright blue)
        d.rounded_rectangle((bar_x0, 585, bar_x0 + bar_w, 585 + bar_h), radius=10, fill=(38, 52, 88, 220),
                            outline=(110, 175, 240, 200), width=2)
        ew = max(14, int(bar_w * ease))
        d.rounded_rectangle((bar_x0, 585, bar_x0 + ew, 585 + bar_h), radius=10, fill=(72, 168, 255, 240))
        d.text((bar_x0, 536), "EARTH AIR", font=font_lbl, fill=(220, 240, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        d.text((bar_x0 + bar_w - 135, 536), "100%", font=font_num, fill=(130, 210, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        # Mars <1% bar (tiny gold sliver!)
        d.rounded_rectangle((bar_x0, 690, bar_x0 + bar_w, 690 + bar_h), radius=10, fill=(38, 52, 88, 220),
                            outline=(255, 200, 90, 210), width=2)
        mw = max(8, int(14 * ease))  # visually ~1% sliver of 820 px
        d.rounded_rectangle((bar_x0, 690, bar_x0 + mw, 690 + bar_h), radius=10, fill=(255, 214, 0, 255))
        d.text((bar_x0, 642), "MARS AIR", font=font_lbl, fill=(255, 230, 160, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        d.text((bar_x0 + bar_w - 135, 642), "< 1%", font=font_num, fill=(255, 214, 0, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g2_mars_pressure encode failed")


def cover(dest: Path) -> None:
    """Dedicated caption-free 1080x1920 Shorts cover: vibrant Mars globe with frozen polar cap + MARS FROZE
    in the top of the 16:9 centre band (high saturation >= 115, near-black <= 15%)."""
    rng = np.random.default_rng(6404)
    # Warm-lifted deep cobalt space gradient so saturation passes easily and near-black is ~0%
    arr = sky(np.array([26, 46, 98], np.float32), np.array([62, 42, 78], np.float32))
    g1 = np.exp(-((XX - 540.0) ** 2 + (YY - (BAND_Y0 + BAND_H * 0.65)) ** 2) / (2 * 520.0 ** 2))
    arr += g1[..., None] * np.array([78, 34, 18], np.float32)
    arr += rng.normal(0, 2.4, (H, W, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(img)
    draw_stars(d, *field(rng, 600))
    # Large vibrant Mars globe with bright white frozen polar cap centred in the lower 16:9 band
    cx, cy = 540.0, BAND_Y0 + BAND_H * 0.68
    paste_body(img, mars_rgba(sat=1.42, bright=1.10), cx, cy, 245.0, 0.925)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 118)
    y = BAND_Y0 + 22
    parts = [("MARS ", (255, 255, 255, 255)), ("FROZE", (255, 214, 0, 255))]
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
    if only in ("all", "g0"):
        g0_mars_open(out / "g0_mars_open.mp4", secs)
    if only in ("all", "g1"):
        g1_mars_orbit(out / "g1_mars_orbit.mp4", secs)
    if only in ("all", "g2"):
        g2_mars_pressure(out / "g2_mars_pressure.mp4", secs)
    print("graphics ok", out)
