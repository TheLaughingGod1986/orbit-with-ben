#!/usr/bin/env python3
"""J5630 — OWB weekly Test & Compare B thumbnails (12 December 2026).

Targets (step-4 shortlist in 05_Analytics/weekly_thumb_audit/OWB/2026-12-12.md; style FAIL, no running test):
  1. -jmMROGoZCM (020 Why You Can't Stand On Jupiter): live A `NO FLOOR?` does not name Jupiter, sat 87.
     B: same Jupiter + probe picture from the live A, left text painted out with a lifted indigo
     star field, saturation lifted; stacked hook `JUPITER / HAS NO / FLOOR` (yellow JUPITER).
  2. ojk-dfOpAmw (019 Andromeda–Milky Way collision): live A `THIS IS ANDROMEDA` has no stakes.
     B: live A galaxy picture below its old band (1.32x, under the 2.35x cap), new top band
     `ANDROMEDA IS COMING` (yellow ANDROMEDA).
  3. 3xrxdmaOwJI (002 Fall Into a Black Hole): live A `NO WAY OUT` does not name the black hole.
     B: live A picture below its old band (1.32x), new top band `INSIDE A BLACK HOLE` (yellow BLACK).

Competitor pattern used (PATTERNS.md, 12 Dec): the hook word names the object.
Plates are the live A pictures only (no generation, GBP0). Outputs go to each film's NAS folder
08_Thumbnails/repackage_2026-12/J5630_v01/; set J5630_OUT=<dir> for a trial render elsewhere.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))
from thumb_preview import score as score_thumb  # noqa: E402

NAS = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
LIVE = Path(os.environ.get("J5630_LIVE", "/Users/benjaminoats/_desk/J5630/thumbs"))
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
W, H = 1280, 720
YELLOW, WHITE = (255, 230, 0), (255, 255, 255)

TARGETS = {
    "-jmMROGoZCM": ("020_What-Would-You-See-If-You-Fell-Into-Jupiter", "020_jupiter_B_v01_JUPITER-NO-FLOOR"),
    "ojk-dfOpAmw": ("019_Andromeda-Milky-Way-Collision", "019_andromeda_B_v01_ANDROMEDA-IS-COMING"),
    "3xrxdmaOwJI": ("002_What-Happens-If-You-Fall-Into-A-Black-Hole", "002_blackhole_B_v01_INSIDE-A-BLACK-HOLE"),
}


def out_dir(film: str) -> Path:
    if os.environ.get("J5630_OUT"):
        d = Path(os.environ["J5630_OUT"])
    else:
        d = NAS / film / "08_Thumbnails/repackage_2026-12/J5630_v01"
    d.mkdir(parents=True, exist_ok=True)
    return d


def text_line(im: Image.Image, words: list[str], yellow: set[str], cap_px: int, y: int,
              x: int | None = None, max_w: int = int(W * 0.94)) -> list[int]:
    """Arial Black, black stroke + soft drop shadow; centred unless x is given. Returns bbox."""
    d = ImageDraw.Draw(im)
    size = int(cap_px / 0.71)
    while True:
        f = ImageFont.truetype(FONT, size)
        st = max(7, size // 13)
        text = " ".join(words)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=st)
        if bb[2] - bb[0] <= max_w or size < 50:
            break
        size -= 2
    sp = d.textbbox((0, 0), " ", font=f)[2]
    widths = [d.textbbox((0, 0), w, font=f, stroke_width=st)[2] for w in words]
    total = sum(widths) + sp * (len(words) - 1)
    x0 = (W - total) // 2 if x is None else x
    yy = y - bb[1]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    out = im.convert("RGBA")
    tx = x0
    for w, ww in zip(words, widths):
        sd.text((tx + 4, yy + 6), w, font=f, fill=(0, 0, 0, 235), stroke_width=st + 4, stroke_fill=(0, 0, 0, 235))
        tx += ww + sp
    out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(3.4)))
    td = ImageDraw.Draw(out)
    tx = x0
    for w, ww in zip(words, widths):
        td.text((tx, yy), w, font=f, fill=(*(YELLOW if w in yellow else WHITE), 255),
                stroke_width=st, stroke_fill=(0, 0, 0, 255))
        tx += ww + sp
    im.paste(out.convert("RGB"))
    return [int(x0), int(y), int(x0 + total), int(y + bb[3] - bb[1])]


def top_scrim(im: Image.Image, height: int, tint=(22, 24, 62), strength=0.70) -> None:
    a = np.asarray(im, dtype=np.float32)
    ramp = np.clip(1.0 - np.arange(H) / height, 0, 1) ** 0.8 * strength
    a = a * (1 - ramp[:, None, None]) + np.array(tint, np.float32) * ramp[:, None, None]
    im.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)))


def band_crop(src: Image.Image, band_px: int) -> Image.Image:
    """Drop the live A's old text band and refill 16:9 from the picture under it (centre crop)."""
    pic = src.crop((0, band_px, W, H))
    scale = H / pic.height
    pic = pic.resize((int(W * scale), H), Image.LANCZOS)
    left = (pic.width - W) // 2
    return pic.crop((left, 0, left + W, H)), round(scale, 3)


def star_bg(seed: int) -> Image.Image:
    rng = random.Random(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array((34, 30, 84), np.float32)  # lifted indigo, luma ~36 (near-black gate)
    glow = np.exp(-(((xx - 980) / 520) ** 2 + ((yy - 360) / 420) ** 2))[..., None] * np.array((40, 22, 30), np.float32)
    a = base + glow
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y = rng.randrange(W), rng.randrange(H)
        v = rng.randrange(150, 255)
        r = rng.choice((0, 0, 0, 1))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 20)))
    return im


def build_jupiter(src: Image.Image) -> tuple[Image.Image, dict]:
    # Live A: Jupiter disc + probe sit right of x~560; old text is left of x~560.
    # Paint the left out with a gradient that matches the live field row by row (no seam), then stars.
    cut = 560
    a = np.asarray(src, dtype=np.float32)
    left = np.median(a[:, 0:30], axis=1)
    right = np.median(a[:, cut:cut + 20], axis=1)
    k = np.ones(41) / 41
    left = np.stack([np.convolve(np.pad(left[:, c], 20, mode="edge"), k, "valid") for c in range(3)], 1)
    right = np.stack([np.convolve(np.pad(right[:, c], 20, mode="edge"), k, "valid") for c in range(3)], 1)
    t = (np.arange(cut) / (cut - 1))[None, :, None]
    fill = left[:, None, :] * (1 - t) + right[:, None, :] * t
    fill = np.maximum(fill, 34.0)  # keep the field above the near-black floor
    out = a.copy()
    out[:, :cut] = fill
    bg = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    rng = random.Random(5630)
    d = ImageDraw.Draw(bg)
    for _ in range(110):
        x, y = rng.randrange(cut - 10), rng.randrange(H)
        v = rng.randrange(140, 240)
        r = rng.choice((0, 0, 0, 1))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 20)))
    bg = ImageEnhance.Color(bg).enhance(1.7)
    boxes = [
        text_line(bg, ["JUPITER"], {"JUPITER"}, 112, 150, x=48, max_w=600),
        text_line(bg, ["HAS", "NO"], set(), 112, 300, x=48, max_w=600),
        text_line(bg, ["FLOOR"], set(), 112, 450, x=48, max_w=600),
    ]
    return bg, {"hook": "JUPITER HAS NO FLOOR", "yellow": "JUPITER", "plate": "live A picture right of x=560, left repainted", "text_boxes": boxes}


def build_band(src: Image.Image, words: list[str], yellow: set[str], band_px: int) -> tuple[Image.Image, dict]:
    im, scale = band_crop(src, band_px)
    top_scrim(im, 200)
    box = text_line(im, words, yellow, 92, 34)
    return im, {"hook": " ".join(words), "yellow": " ".join(sorted(yellow)), "plate": f"live A picture below y={band_px}, x{scale} (cap 2.35x)", "text_boxes": [box]}


def main() -> int:
    report = {}
    for vid, (film, stem) in TARGETS.items():
        src = Image.open(LIVE / f"{vid}.jpg").convert("RGB")
        if vid == "-jmMROGoZCM":
            im, meta = build_jupiter(src)
        elif vid == "ojk-dfOpAmw":
            im, meta = build_band(src, ["ANDROMEDA", "IS", "COMING"], {"ANDROMEDA"}, 175)
        else:
            im, meta = build_band(src, ["INSIDE", "A", "BLACK", "HOLE"], {"BLACK", "HOLE"}, 175)
        d = out_dir(film)
        p = d / f"{stem}_{vid}.jpg"
        q = 92
        while True:
            im.save(p, "JPEG", quality=q, optimize=True)
            if p.stat().st_size < 2_000_000 or q <= 70:
                break
            q -= 4
        sc = score_thumb(p, "long")
        meta.update({"video": vid, "file": str(p), "bytes": p.stat().st_size, "size": list(im.size),
                     "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "score": sc,
                     "badge_clear": all(b[2] < W - 150 or b[3] < H - 70 for b in meta["text_boxes"])})
        report[vid] = meta
        print(vid, p.name, meta["bytes"], sc)
    out = Path(os.environ.get("J5630_REPORT", "/Users/benjaminoats/_desk/J5630/bs_v01.json"))
    out.write_text(json.dumps(report, indent=1, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
