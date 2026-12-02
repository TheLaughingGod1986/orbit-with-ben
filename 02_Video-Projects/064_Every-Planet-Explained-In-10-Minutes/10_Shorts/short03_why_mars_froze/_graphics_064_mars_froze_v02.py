#!/usr/bin/env python3
"""J4351 (v02 of J4350): native 1080x1920 code graphics + caption-free cover for OWB 064 Short 3 (Why Did Mars Freeze?).

v02 fixes: V1 no wrap-roll (crop from oversized seamless sky), V3 Earth cropped to its lit disc (no black ring),
V4 g1 is a text-free magnetic-field explainer and g2 bars carry only EARTH / MARS, V5 cover Mars r=200 inside 16:9.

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

Usage: _graphics_064_mars_froze_v02.py <out_dir> <seconds> [--cover <cover.jpg>]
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


def mars_rgba(sat: float = 1.24, bright: float = 1.08) -> Image.Image:
    # PIA00407 disc reaches ~0.95 of the square radius; trim cleanly inside 0.925 so zero black edge leaks.
    return body_rgba(f"mars_{sat}_{bright}", MARS_SRC, 0.925, MARS_GLOW, sat=sat, bright=bright, glow_strength=0.42)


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


def g0_mars_open(dest: Path, secs: float) -> None:
    """Frame-0 Mars open: crisp Viking Mars (PIA00407) with glowing icy north polar cap & red Valles Marineris
    over a richly textured starfield, zooming smoothly inward with parallax star drift so Frame 0 opens with
    clean, strong motion (f0diff >= 2.0, motion >= 10, black = 0.000, zero artifacts over the planet)."""
    rng = np.random.default_rng(6401)
    big = big_sky(rng, 320)
    # Near-field star layer drifting faster than the sky (parallax), drawn per frame over the crop.
    near = field(rng, 160)
    mars = mars_rgba(sat=1.28, bright=1.08)
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        # Strong, clean push-in (155 px/sec radial growth) + gentle glide toward the frozen polar cap
        rad = 450.0 + 175.0 * t
        cx_m = W / 2.0 - 56.0 * t
        cy_m = 1055.0 + 50.0 * t
        # V1: sub-pixel window pan across the oversized seamless canvas (no wrap, no seam).
        ox = 250.0 - 52.0 * t
        oy = 24.0 + 70.0 * t
        img = big.transform((W, H), Image.AFFINE, (1, 0, ox, 0, 1, oy), resample=Image.BILINEAR)
        dn = ImageDraw.Draw(img)
        nx = (near[0] + 120.0 * t) % W
        ny = (near[1] - 150.0 * t) % H
        draw_stars(dn, nx, ny, near[2], near[3] * 1.15)
        mars_rot = mars.rotate(-5.0 * t, resample=Image.BICUBIC, expand=False)
        paste_body(img, mars_rot, cx_m, cy_m, rad, 0.925)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g0_mars_open encode failed")


def g1_mars_orbit(dest: Path, secs: float) -> None:
    """V4: text-free native 9:16 explainer (no labels): real Viking Mars (PIA00407) wrapped in glowing cyan dipole
    magnetic field lines that weaken and fade away over its ancient crust ('no global magnetic field today')."""
    rng = np.random.default_rng(6402)
    bg = nebula_sky(rng, grid=True)
    draw_stars(ImageDraw.Draw(bg), *field(rng, 500))
    mars = mars_rgba()
    cx, cy = 540.0, 930.0
    n = round(secs * FPS)
    p = encoder(dest)
    th = np.linspace(0.06, np.pi - 0.06, 160)
    for i in range(n):
        frac = i / max(1, n - 1)
        R = 250.0 + 22.0 * frac
        strength = max(0.0, 1.0 - frac / 0.80) ** 1.4  # field fades out over the shot
        img = bg.copy()
        lines = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lines)
        for L in (1.35, 1.75, 2.25, 2.85):
            rr = R * L * np.sin(th) ** 2
            rr = R + (rr - R) * (0.55 + 0.45 * strength)  # loops sag toward the crust as the dynamo dies
            for side in (-1, 1):
                xs = cx + side * rr * np.sin(th)
                ys = cy - rr * np.cos(th)
                pts = [(float(x), float(y)) for x, y in zip(xs, ys) if np.hypot(x - cx, y - cy) > R * 1.01]
                if len(pts) > 2:
                    a = int(235 * strength * (1.15 - 0.15 * L / 2.85))
                    dl.line(pts, fill=(120, 230, 255, max(0, min(255, a))), width=5)
        img.alpha_composite(lines.filter(ImageFilter.GaussianBlur(9)))
        img.alpha_composite(lines)
        paste_body(img, mars, cx, cy, R, 0.925)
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
    n = round(secs * FPS)
    p = encoder(dest)
    for i in range(n):
        frac = i / max(1, n - 1)
        grow = min(1.0, frac / 0.55)
        ease = 1.0 - (1.0 - grow) ** 3
        img = bg.copy()
        # Real Earth & Mars side-by-side in the upper band (y=410)
        paste_body(img, earth, 300.0, 410.0, 130.0 + 6.0 * frac, EARTH_LIMB)
        paste_body(img, mars, 780.0, 410.0, 118.0 + 6.0 * frac, 0.925)
        d = ImageDraw.Draw(img)
        # Pressure comparison bars right below the globes (y=585..715, strictly above Teach card at y=860!)
        bar_x0, bar_w, bar_h = 130, 820, 42
        # Earth 100% bar (bright blue)
        d.rounded_rectangle((bar_x0, 585, bar_x0 + bar_w, 585 + bar_h), radius=10, fill=(38, 52, 88, 220),
                            outline=(110, 175, 240, 200), width=2)
        ew = max(14, int(bar_w * ease))
        d.rounded_rectangle((bar_x0, 585, bar_x0 + ew, 585 + bar_h), radius=10, fill=(72, 168, 255, 240))
        d.text((bar_x0, 536), "EARTH", font=font_lbl, fill=(220, 240, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        # Mars <1% bar (tiny gold sliver!)
        d.rounded_rectangle((bar_x0, 690, bar_x0 + bar_w, 690 + bar_h), radius=10, fill=(38, 52, 88, 220),
                            outline=(255, 200, 90, 210), width=2)
        mw = max(8, int(14 * ease))  # visually ~1% sliver of 820 px
        d.rounded_rectangle((bar_x0, 690, bar_x0 + mw, 690 + bar_h), radius=10, fill=(255, 214, 0, 255))
        d.text((bar_x0, 642), "MARS", font=font_lbl, fill=(255, 230, 160, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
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
    cx, cy = 540.0, BAND_Y0 + 382.0  # V5: r=200 fits whole globe + glow inside the 16:9 band
    paste_body(img, mars_rgba(sat=1.42, bright=1.10), cx, cy, 200.0, 0.925)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 110)
    y = BAND_Y0 + 26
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
