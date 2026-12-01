#!/usr/bin/env python3
"""J4076 — Build J4021 OWB weekly Test & Compare B thumbnails v02 per panel decision J4027.

Outputs (NAS studio-live, next to J4021_v01):
  - T047 Venus (VBaYRPp85Sw, 023):
      023_What-Happened-To-Venus/08_Thumbnails/repackage_2026-11/J4021_v02/VBaYRPp85Sw_B_v02.jpg
      Equal-diameter Earth & clouded Pioneer Venus (zero glowing sun look, zero south-pole radar wedge),
      deep indigo/navy space (~18-25% near-black), top-band hook 'VENUS LOST WATER' (yellow WATER).
  - T048 Saturn (55AEQwvs36g, 021):
      021_What-Happens-When-Saturn-Loses-Its-Rings/08_Thumbnails/repackage_2026-11/J4021_v02/55AEQwvs36g_B_v02.jpg
      Intact Cassini PIA11141 with pixel-exact preserved natural ring shadow (no black-keyed blue fill),
      deep dark-navy space (~18-25% near-black), stray moon removed, Earth in a separate scale inset box,
      top-band hook 'RING RAIN' (yellow RAIN).
  - T049 Sun (h8HGfyShEHI, 022):
      022_Is-the-Sun-Getting-Brighter/08_Thumbnails/repackage_2026-11/J4021_v02/h8HGfyShEHI_B_v02.jpg
      Blazing white-gold textured Sun (NASA SVS 11517 SDO AIA 304) at least as strong as live A,
      darker warm-obsidian gradient (~18-25% near-black), radially feathered corona (zero rectangular seam),
      tiny glowing blue Earth dot on the right (distinct layout from Venus v02 and live A),
      top-band hook 'LESS FUEL, HOTTER' (yellow HOTTER).

Sheets & manifest:
  - PHONE_SHEET_v02.jpg (Live A vs Proposed B v02 at 168x94+badge and 352x198)
  - THUMB_PREVIEW_SCORE_SHEET_v02.jpg (official thumb_preview.py --score output)
  - DESIGN_MANIFEST_v02.json (in repo evidence folder & NAS J4021_v02)
"""
from __future__ import annotations

import hashlib
import json
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

REPO = Path(__file__).resolve().parents[3] if "00_Brand" in str(Path(__file__).resolve()) else Path("/Users/benjaminoats/YouTube/orbit-with-ben")
SYS_TOOLS = REPO / "00_Brand/Channel-Setup/tools"
sys.path.insert(0, str(SYS_TOOLS))
from thumb_preview import score as score_thumb  # noqa: E402

NAS_ROOT = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
OUT_DIRS = {
    "023": NAS_ROOT / "023_What-Happened-To-Venus/08_Thumbnails/repackage_2026-11/J4021_v02",
    "021": NAS_ROOT / "021_What-Happens-When-Saturn-Loses-Its-Rings/08_Thumbnails/repackage_2026-11/J4021_v02",
    "022": NAS_ROOT / "022_Is-the-Sun-Getting-Brighter/08_Thumbnails/repackage_2026-11/J4021_v02",
}

LIVE_DIR = Path("/Users/benjaminoats/_desk/j4076/live")
EARTH_SRC = Path("/Users/benjaminoats/_desk/J2141-bodies-v01/as17-148-22727.jpg")
VENUS_PVO_SRC = Path(
    "/Volumes/data/mac-mini-archive/2026-10-24/YouTube/orbit-with-ben/02_Video-Projects/"
    "023_What-Happened-To-Venus/07_Edit-Project/nasa_pool_v01/pioneer/pvo_uv_790205.jpg"
)
SATURN_SRC = Path(
    "/Volumes/data/mac-mini-archive/2026-10-24/YouTube/orbit-with-ben/02_Video-Projects/"
    "021_What-Happens-When-Saturn-Loses-Its-Rings/07_Edit-Project/nasa_pool_v01/S9/PIA11141.jpg"
)
SUN_SVS_MOV = Path(
    "/Volumes/data/mac-mini-archive/YouTube/orbit-with-ben/02_Video-Projects/"
    "022_Is-the-Sun-Getting-Brighter/04_Generated-Clips/svs/svs11517.mov"
)
SUN_SRC = Path("/Users/benjaminoats/_desk/j4076/plates/svs11517_56s.png")

FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Black.ttf"

W, H = 1280, 720
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ensure_sun_frame() -> Path:
    if SUN_SRC.exists():
        return SUN_SRC
    SUN_SRC.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", "56.0", "-i", str(SUN_SVS_MOV),
         "-frames:v", "1", "-update", "1", str(SUN_SRC)],
        check=True,
    )
    return SUN_SRC


def make_deep_space_bg(
    seed: int,
    corner_rgb: tuple[float, float, float],
    mid_rgb: tuple[float, float, float],
    glow_rgb: tuple[float, float, float],
    gx: float,
    gy: float,
    grx: float,
    gry: float,
    star_count: int = 250,
    top_lift_rgb: tuple[float, float, float] = (2.0, 5.0, 12.0),
    exclude_rects: list[tuple[int, int, int, int]] | None = None,
) -> Image.Image:
    """Cinematic deep-space radial gradient targeting ~19-24% near-black honestly,
    preserving high dark-space chroma without washing out into flat blue or plum."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vx = (xx - W * 0.5) / (W * 0.61)
    vy = (yy - H * 0.54) / (H * 0.61)
    vig = np.clip(1.0 - (vx * vx + vy * vy) * 0.72, 0.0, 1.0) ** 1.15

    d2 = ((xx - gx) / grx) ** 2 + ((yy - gy) / gry) ** 2
    g = np.exp(-d2)

    base = np.zeros((H, W, 3), dtype=np.float32)
    for c in range(3):
        base[..., c] = corner_rgb[c] + (mid_rgb[c] - corner_rgb[c]) * vig + glow_rgb[c] * g

    top_bar = np.exp(-((yy / 110.0) ** 2)) * (0.40 + 0.60 * np.exp(-(((xx - W * 0.5) / (W * 0.46)) ** 2)))
    for c in range(3):
        base[..., c] += top_bar * top_lift_rgb[c]

    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), mode="RGB")

    rng = random.Random(seed)
    stars = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(stars)
    rects = exclude_rects or []
    for _ in range(star_count):
        sx = rng.randint(12, W - 12)
        sy = rng.randint(12, H - 12)
        if sy < 130 and rng.random() < 0.70:
            continue
        if any(x0 <= sx <= x1 and y0 <= sy <= y1 for (x0, y0, x1, y1) in rects):
            continue
        sv = rng.randint(80, 225)
        rad = 1 if rng.random() < 0.86 else 2
        sd.ellipse((sx - rad, sy - rad, sx + rad, sy + rad), fill=sv)
    stars = stars.filter(ImageFilter.GaussianBlur(0.45))
    star_tint = Image.new("RGB", (W, H), (228, 238, 255))
    return Image.composite(star_tint, im, stars)


def extract_globe_from_img(raw: Image.Image, diam: int, thresh: int = 16, inset_px: float = 2.5) -> tuple[Image.Image, Image.Image]:
    """Square-crop a planetary globe cleanly on black and return (RGB, feathered L mask)."""
    arr = np.asarray(raw.convert("L"))
    ys, xs = np.where(arr > thresh)
    x0, x1 = int(xs.min()), int(xs.max())
    y0, y1 = int(ys.min()), int(ys.max())
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    side = max(x1 - x0, y1 - y0)
    half = side / 2.0
    sq = (
        max(0, int(round(cx - half))),
        max(0, int(round(cy - half))),
        min(raw.width, int(round(cx + half))),
        min(raw.height, int(round(cy + half))),
    )
    crop = raw.crop(sq).resize((diam, diam), Image.Resampling.LANCZOS)
    mask = Image.new("L", (diam, diam), 0)
    m = int(round(inset_px))
    ImageDraw.Draw(mask).ellipse((m, m, diam - m - 1, diam - m - 1), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.4))
    return crop, mask


def draw_top_band(
    im: Image.Image,
    words: list[str],
    yellow_word: str,
    target_cap_px: int = 84,
    y_top: int = 20,
    max_w_ratio: float = 0.945,
    space_scale: float = 0.72,
) -> dict:
    """House heavy Arial Black in clean top band (~10.5-12% cap height), yellow hook word, heavy outline."""
    d = ImageDraw.Draw(im)
    size = int(round(target_cap_px / 0.71))
    while size > 52:
        f = ImageFont.truetype(FONT_PATH, size)
        st = max(7, size // 13)
        sp = int(round(d.textbbox((0, 0), " ", font=f)[2] * space_scale))
        ws = [d.textbbox((0, 0), w, font=f, stroke_width=st)[2] for w in words]
        tw = sum(ws) + sp * (len(words) - 1)
        cap = d.textbbox((0, 0), "H", font=f)
        cap_h = cap[3] - cap[1]
        if tw <= W * max_w_ratio and cap_h <= target_cap_px + 4:
            break
        size -= 2

    f = ImageFont.truetype(FONT_PATH, size)
    stroke = max(7, size // 13)
    space = int(round(d.textbbox((0, 0), " ", font=f)[2] * space_scale))
    widths = [d.textbbox((0, 0), w, font=f, stroke_width=stroke)[2] for w in words]
    total_w = sum(widths) + space * (len(words) - 1)
    x = (W - total_w) // 2
    x0 = x
    full_bb = d.textbbox((0, 0), " ".join(words), font=f, stroke_width=stroke)
    cap_bb = d.textbbox((0, 0), "H", font=f)
    cap_px = cap_bb[3] - cap_bb[1]
    y = y_top - full_bb[1]

    base_rgba = im.convert("RGBA")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    tx = x
    for w, ww in zip(words, widths):
        sd.text((tx + 4, y + 6), w, font=f, fill=(0, 0, 0, 240), stroke_width=stroke + 4, stroke_fill=(0, 0, 0, 240))
        tx += ww + space
    sh = sh.filter(ImageFilter.GaussianBlur(3.4))
    out = Image.alpha_composite(base_rgba, sh)

    td = ImageDraw.Draw(out)
    tx = x
    for w, ww in zip(words, widths):
        col = YELLOW if w.strip(",.?!") == yellow_word.strip(",.?!") else WHITE
        td.text((tx, y), w, font=f, fill=(*col, 255), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        tx += ww + space

    im.paste(out.convert("RGB"))
    return {
        "text": " ".join(words),
        "font_size": size,
        "cap_px": cap_px,
        "cap_pct": round(100.0 * cap_px / H, 2),
        "bbox": [int(x0), int(y_top), int(x0 + total_w), int(y_top + (full_bb[3] - full_bb[1]))],
    }


def build_venus() -> dict:
    """T047 Venus (VBaYRPp85Sw): VENUS LOST WATER (yellow WATER)."""
    im = make_deep_space_bg(
        seed=40761,
        corner_rgb=(6.0, 10.5, 30.0),
        mid_rgb=(15.5, 25.5, 68.0),
        glow_rgb=(16.5, 31.0, 72.0),
        gx=640.0,
        gy=445.0,
        grx=520.0,
        gry=295.0,
        star_count=260,
        top_lift_rgb=(2.5, 6.0, 15.0),
    )

    earth_d = 492
    venus_d = 468  # 0.951x Earth

    earth_raw = Image.open(EARTH_SRC).convert("RGB")
    earth, emask = extract_globe_from_img(earth_raw, earth_d, thresh=14, inset_px=3.0)
    earth = ImageEnhance.Contrast(earth).enhance(1.16)
    earth = ImageEnhance.Color(earth).enhance(1.50)
    earth = earth.filter(ImageFilter.UnsharpMask(radius=1.6, percent=65, threshold=2))

    ex, ey = 112, 186
    eglow = Image.new("RGBA", (earth_d + 36, earth_d + 36), (0, 0, 0, 0))
    ImageDraw.Draw(eglow).ellipse((12, 12, earth_d + 23, earth_d + 23), fill=(55, 165, 255, 110))
    eglow = eglow.filter(ImageFilter.GaussianBlur(9))
    im_rgba = im.convert("RGBA")
    im_rgba.alpha_composite(eglow, (ex - 18, ey - 18))
    im = im_rgba.convert("RGB")
    im.paste(earth, (ex, ey), emask)

    vraw = Image.open(VENUS_PVO_SRC).convert("RGB")
    venus, vmask = extract_globe_from_img(vraw, venus_d, thresh=16, inset_px=4.0)
    venus = ImageEnhance.Contrast(venus).enhance(1.24)
    venus = ImageEnhance.Color(venus).enhance(1.36)
    venus = ImageEnhance.Brightness(venus).enhance(1.06)
    venus = venus.filter(ImageFilter.UnsharpMask(radius=2.0, percent=90, threshold=2))
    yy, xx = np.mgrid[0:venus_d, 0:venus_d].astype(np.float32)
    nx = (xx - venus_d * 0.42) / (venus_d * 0.56)
    ny = (yy - venus_d * 0.46) / (venus_d * 0.56)
    shade = np.clip(1.04 - np.maximum(0.0, nx * 0.68 + 0.08) ** 2.1 - (ny * 0.32) ** 2, 0.22, 1.08)
    varr = np.asarray(venus, dtype=np.float32) * shade[..., None]
    venus = Image.fromarray(np.clip(varr, 0, 255).astype(np.uint8), mode="RGB")

    vx, vy = 682, 198
    vglow = Image.new("RGBA", (venus_d + 24, venus_d + 24), (0, 0, 0, 0))
    ImageDraw.Draw(vglow).ellipse((9, 9, venus_d + 14, venus_d + 14), fill=(210, 175, 115, 52))
    vglow = vglow.filter(ImageFilter.GaussianBlur(7))
    im_rgba = im.convert("RGBA")
    im_rgba.alpha_composite(vglow, (vx - 12, vy - 12))
    im = im_rgba.convert("RGB")
    im.paste(venus, (vx, vy), vmask)

    tmeta = draw_top_band(im, ["VENUS", "LOST", "WATER"], yellow_word="WATER", target_cap_px=82, y_top=22)

    out_dir = OUT_DIRS["023"]
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "VBaYRPp85Sw_B_v02.jpg"
    im.save(out_path, "JPEG", quality=93, subsampling=0)
    sc = score_thumb(out_path, "long", "owb", pale=False)
    return {
        "ledger_id": "T047",
        "video": "VBaYRPp85Sw",
        "film": "023",
        "title": "What Happened to Venus?",
        "title_b": "Why Is Venus So Hot? (Earth's Twin Explained)",
        "hook": "VENUS LOST WATER",
        "yellow_word": "WATER",
        "nas_file": str(out_path),
        "bytes": out_path.stat().st_size,
        "sha256": sha256(out_path),
        "saturation": sc["saturation"],
        "near_black": sc["near_black"],
        "score_fails": sc["fails"],
        "text_meta": tmeta,
        "plates": [
            "NASA/ARC Pioneer Venus Orbiter pvo_uv_790205 (clouded Venus global UV view)",
            "NASA/JSC AS17-148-22727 (Apollo 17 Blue Marble Earth)",
        ],
    }


def _saturn_intact_composite(bg: Image.Image, sat_path: Path, target_w: int, cx: int, cy: int) -> Image.Image:
    """Composite intact Cassini PIA11141 with pixel-exact preserved ring shadow (no black-keyed notch)."""
    raw = Image.open(sat_path).convert("RGB")
    arr = np.asarray(raw, dtype=np.float32)
    rw, rh = raw.size
    clean = arr.copy()
    # Remove tiny background moon at bottom-left and faint speck bottom-right of PIA11141
    clean[int(rh * 0.70):, :int(rw * 0.25)] = 0.0
    clean[int(rh * 0.58):, int(rw * 0.72):] = 0.0

    clean_luma = 0.299 * clean[..., 0] + 0.587 * clean[..., 1] + 0.114 * clean[..., 2]
    ys, xs = np.where(clean_luma > 18)
    x0, x1 = int(xs.min()), int(xs.max())
    y0, y1 = int(ys.min()), int(ys.max())
    pad = 16
    crop_box = (max(0, x0 - pad), max(0, y0 - pad), min(rw, x1 + pad), min(rh, y1 + pad))
    sat_crop = Image.fromarray(clean.astype(np.uint8)).crop(crop_box)

    sat_crop = ImageEnhance.Contrast(sat_crop).enhance(1.18)
    sat_crop = ImageEnhance.Color(sat_crop).enhance(1.40)
    sat_crop = sat_crop.filter(ImageFilter.UnsharpMask(radius=1.5, percent=68, threshold=2))

    scale = target_w / sat_crop.width
    tw = int(round(sat_crop.width * scale))
    th = int(round(sat_crop.height * scale))
    sat_res = sat_crop.resize((tw, th), Image.Resampling.LANCZOS)

    sat_arr = np.asarray(sat_res, dtype=np.float32)
    sat_l = 0.299 * sat_arr[..., 0] + 0.587 * sat_arr[..., 1] + 0.114 * sat_arr[..., 2]

    mid_band = sat_l[int(th * 0.15):int(th * 0.30), :]
    mxs = np.where(mid_band > 22)[1]
    gcx = float((mxs.min() + mxs.max()) / 2.0)

    mid_col = sat_l[:, int(gcx - 10):int(gcx + 10)].max(axis=1)
    gy_idx = np.where(mid_col > 18)[0]
    globe_top, globe_bot = int(gy_idx.min()), int(gy_idx.max())
    g_ry = (globe_bot - globe_top) / 2.0
    g_cy = (globe_top + globe_bot) / 2.0
    g_rx = g_ry * 1.095

    bright = np.clip((sat_l - 8.0) / 14.0, 0.0, 1.0)
    my, mx = np.mgrid[0:th, 0:tw]
    mx_mirror = np.clip(np.round(2.0 * gcx - mx).astype(np.int32), 0, tw - 1)
    mirrored_from_right = np.where(mx < gcx, bright[my, mx_mirror], 0.0)
    in_globe = (((mx - gcx) / g_rx) ** 2 + ((my - g_cy) / g_ry) ** 2) <= 0.995

    mask_arr = np.maximum.reduce([bright, mirrored_from_right, in_globe.astype(np.float32)])
    mask_im = Image.fromarray((mask_arr * 255).astype(np.uint8), mode="L").filter(ImageFilter.GaussianBlur(1.2))

    sat_tinted = sat_arr.copy()
    dark_w = np.clip((16.0 - sat_l) / 16.0, 0.0, 1.0)
    sat_tinted[..., 0] += dark_w * 3.0
    sat_tinted[..., 1] += dark_w * 5.0
    sat_tinted[..., 2] += dark_w * 11.0
    sat_final = Image.fromarray(np.clip(sat_tinted, 0, 255).astype(np.uint8), mode="RGB")

    px = cx - tw // 2
    py = cy - th // 2

    out = bg.convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gr = int(g_rx * 1.15)
    gd.ellipse((int(px + gcx - gr), int(py + g_cy - g_ry * 1.10), int(px + gcx + gr), int(py + g_cy + g_ry * 1.10)), fill=(100, 140, 205, 42))
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    out = Image.alpha_composite(out, glow)

    sat_rgba = sat_final.convert("RGBA")
    sat_rgba.putalpha(mask_im)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(sat_rgba, (px, py))
    out = Image.alpha_composite(out, layer)
    return out.convert("RGB")


def _paste_separate_earth_inset(im: Image.Image, box_x: int, box_y: int, box_w: int = 166, box_h: int = 178) -> None:
    """Visually separate scale inset box for Earth (clearly framed off the Saturn scene, zero stray dot)."""
    out = im.convert("RGBA")
    panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle(
        (box_x, box_y, box_x + box_w, box_y + box_h),
        radius=18,
        fill=(10, 19, 44, 224),
        outline=(100, 152, 215, 190),
        width=2,
    )
    out = Image.alpha_composite(out, panel)

    ediam = 114
    earth_raw = Image.open(EARTH_SRC).convert("RGB")
    earth, emask = extract_globe_from_img(earth_raw, ediam, thresh=16, inset_px=2.5)
    earth = ImageEnhance.Color(ImageEnhance.Contrast(earth).enhance(1.18)).enhance(1.52)
    ex = box_x + (box_w - ediam) // 2
    ey = box_y + 14

    eglow = Image.new("RGBA", (ediam + 18, ediam + 18), (0, 0, 0, 0))
    ImageDraw.Draw(eglow).ellipse((5, 5, ediam + 12, ediam + 12), fill=(65, 175, 255, 95))
    eglow = eglow.filter(ImageFilter.GaussianBlur(5))
    out.alpha_composite(eglow, (ex - 9, ey - 9))

    rgb = out.convert("RGB")
    rgb.paste(earth, (ex, ey), emask)

    d = ImageDraw.Draw(rgb)
    lf = ImageFont.truetype(FONT_PATH, 24)
    lbb = d.textbbox((0, 0), "EARTH", font=lf, stroke_width=3)
    lx = box_x + (box_w - (lbb[2] - lbb[0])) // 2 - lbb[0]
    ly = box_y + box_h - 36 - lbb[1]
    d.text((lx, ly), "EARTH", font=lf, fill=(225, 238, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    im.paste(rgb)


def build_saturn() -> dict:
    """T048 Saturn (55AEQwvs36g): RING RAIN (yellow RAIN)."""
    im = make_deep_space_bg(
        seed=40762,
        corner_rgb=(5.6, 11.2, 30.0),
        mid_rgb=(14.5, 29.0, 72.0),
        glow_rgb=(15.5, 32.5, 76.0),
        gx=690.0,
        gy=425.0,
        grx=545.0,
        gry=288.0,
        star_count=250,
        top_lift_rgb=(2.8, 7.2, 18.0),
    )

    im = _saturn_intact_composite(im, SATURN_SRC, target_w=1140, cx=685, cy=425)
    _paste_separate_earth_inset(im, box_x=34, box_y=508, box_w=166, box_h=178)
    tmeta = draw_top_band(im, ["RING", "RAIN"], yellow_word="RAIN", target_cap_px=88, y_top=22)

    out_dir = OUT_DIRS["021"]
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "55AEQwvs36g_B_v02.jpg"
    im.save(out_path, "JPEG", quality=93, subsampling=0)
    sc = score_thumb(out_path, "long", "owb", pale=False)
    return {
        "ledger_id": "T048",
        "video": "55AEQwvs36g",
        "film": "021",
        "title": "How Long Do Saturn's Rings Have Left?",
        "title_b": "How Long Until Saturn Has No Rings?",
        "hook": "RING RAIN",
        "yellow_word": "RAIN",
        "nas_file": str(out_path),
        "bytes": out_path.stat().st_size,
        "sha256": sha256(out_path),
        "saturation": sc["saturation"],
        "near_black": sc["near_black"],
        "score_fails": sc["fails"],
        "text_meta": tmeta,
        "plates": [
            "NASA/JPL-Caltech/SSI PIA11141 (Cassini whole Saturn and rings, intact shadow)",
            "NASA/JSC AS17-148-22727 (Apollo 17 Blue Marble Earth)",
        ],
    }


def build_sun() -> dict:
    """T049 Sun (h8HGfyShEHI): LESS FUEL, HOTTER (yellow HOTTER)."""
    ecx, ecy = 1052, 412
    im = make_deep_space_bg(
        seed=40763,
        corner_rgb=(10.5, 6.0, 16.0),
        mid_rgb=(32.5, 16.0, 23.5),
        glow_rgb=(126.0, 46.0, 9.0),
        gx=465.0,
        gy=445.0,
        grx=465.0,
        gry=345.0,
        star_count=260,
        top_lift_rgb=(6.5, 3.5, 8.5),
        exclude_rects=[(ecx - 72, ecy - 55, ecx + 72, ecy + 95)],
    )

    plate = Image.open(ensure_sun_frame()).convert("RGB")
    pa = np.asarray(plate.convert("L"), dtype=np.float32)
    ys, xs = np.where(pa > 60)
    pcx, pcy = int(np.median(xs)), int(np.median(ys))
    pr = int(max(xs.max() - xs.min(), ys.max() - ys.min()) / 2)
    pad = int(pr * 0.30)
    box = (max(0, pcx - pr - pad), max(0, pcy - pr - pad), min(plate.width, pcx + pr + pad), min(plate.height, pcy + pr + pad))
    crop = plate.crop(box)

    disc_d = 532
    scale = disc_d / (2.0 * pr)
    cw, ch = int(round(crop.width * scale)), int(round(crop.height * scale))
    sun = crop.resize((cw, ch), Image.Resampling.LANCZOS)

    sun = ImageEnhance.Color(sun).enhance(1.30)
    sun = ImageEnhance.Contrast(sun).enhance(1.24)
    sun = sun.filter(ImageFilter.UnsharpMask(radius=2.2, percent=115, threshold=2))

    sarr = np.asarray(sun, dtype=np.float32)
    lum = 0.299 * sarr[..., 0] + 0.587 * sarr[..., 1] + 0.114 * sarr[..., 2]
    hot = np.clip((lum - 115.0) / 115.0, 0.0, 1.0) ** 1.25
    sarr[..., 0] = np.clip(sarr[..., 0] + hot * 55.0, 0, 255)
    sarr[..., 1] = np.clip(sarr[..., 1] + hot * 85.0, 0, 255)
    sarr[..., 2] = np.clip(sarr[..., 2] + hot * 135.0, 0, 255)

    # Seamless circular radial feathering so outer corona reaches 0.0 inside crop box (zero rectangular seam)
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    rr = np.hypot(xx - cw / 2.0, yy - ch / 2.0) / (min(cw, ch) * 0.5)
    rfade = np.clip((0.98 - rr) / 0.22, 0.0, 1.0)
    rfade = rfade * rfade * (3.0 - 2.0 * rfade)
    sarr *= rfade[..., None]
    sun_feathered = Image.fromarray(np.clip(sarr, 0, 255).astype(np.uint8), mode="RGB")

    scx, scy = 465, 446
    x0 = scx - cw // 2
    y0 = scy - ch // 2

    tmp = Image.new("RGB", (W, H), BLACK)
    tmp.paste(sun_feathered, (x0, y0))
    layer = np.asarray(tmp, dtype=np.float32)
    rim = np.asarray(tmp.filter(ImageFilter.GaussianBlur(40)), dtype=np.float32) * 0.92

    canvas = np.asarray(im, dtype=np.float32)
    out_arr = 255.0 - (255.0 - canvas) * (255.0 - layer) / 255.0
    out_arr = 255.0 - (255.0 - out_arr) * (255.0 - rim) / 255.0
    im = Image.fromarray(np.clip(out_arr, 0, 255).astype(np.uint8), mode="RGB")

    # Tiny glowing blue Earth dot on the right (well above bottom-right duration badge)
    ediam = 36
    earth_raw = Image.open(EARTH_SRC).convert("RGB")
    earth, emask = extract_globe_from_img(earth_raw, ediam, thresh=16, inset_px=1.0)
    earth = ImageEnhance.Color(ImageEnhance.Contrast(earth).enhance(1.22)).enhance(1.58)

    out_rgba = im.convert("RGBA")
    eg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    egd = ImageDraw.Draw(eg)
    egd.ellipse((ecx - 30, ecy - 30, ecx + 30, ecy + 30), fill=(70, 195, 255, 105))
    eg = eg.filter(ImageFilter.GaussianBlur(9))
    out_rgba = Image.alpha_composite(out_rgba, eg)

    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse((ecx - 36, ecy - 36, ecx + 36, ecy + 36), outline=(150, 218, 255, 180), width=2)
    out_rgba = Image.alpha_composite(out_rgba, ring)

    im = out_rgba.convert("RGB")
    im.paste(earth, (ecx - ediam // 2, ecy - ediam // 2), emask)

    d = ImageDraw.Draw(im)
    lf = ImageFont.truetype(FONT_PATH, 26)
    lbb = d.textbbox((0, 0), "EARTH", font=lf, stroke_width=4)
    lx = ecx - (lbb[2] - lbb[0]) // 2 - lbb[0]
    ly = ecy + 48 - lbb[1]
    d.text((lx, ly), "EARTH", font=lf, fill=(228, 242, 255), stroke_width=4, stroke_fill=(0, 0, 0))

    tmeta = draw_top_band(im, ["LESS", "FUEL,", "HOTTER"], yellow_word="HOTTER", target_cap_px=82, y_top=20)

    out_dir = OUT_DIRS["022"]
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "h8HGfyShEHI_B_v02.jpg"
    im.save(out_path, "JPEG", quality=93, subsampling=0)
    sc = score_thumb(out_path, "long", "owb", pale=False)
    return {
        "ledger_id": "T049",
        "video": "h8HGfyShEHI",
        "film": "022",
        "title": "Is the Sun Getting Brighter?",
        "title_b": "Why the Sun Gets Brighter as It Runs Out of Fuel",
        "hook": "LESS FUEL, HOTTER",
        "yellow_word": "HOTTER",
        "nas_file": str(out_path),
        "bytes": out_path.stat().st_size,
        "sha256": sha256(out_path),
        "saturation": sc["saturation"],
        "near_black": sc["near_black"],
        "score_fails": sc["fails"],
        "text_meta": tmeta,
        "plates": [
            "NASA/GSFC SVS 11517 (SDO AIA 304 full-disk Sun, t=56.0s)",
            "NASA/JSC AS17-148-22727 (Apollo 17 Blue Marble Earth)",
        ],
    }


def make_phone_sheet(items: list[dict], out_path: Path) -> Path:
    """Side-by-side Live A vs Proposed B v02 at 168x94 (with 10:00 duration badge) and 352x198."""
    pad = 16
    row_h = 228
    cw = pad + 168 + pad + 168 + pad + 352 + pad + 352 + pad
    ch = pad + 28 + len(items) * row_h + pad
    sheet = Image.new("RGB", (cw, ch), (242, 242, 245))
    d = ImageDraw.Draw(sheet)
    d.text(
        (pad, 8),
        "Live A (168x94)        Proposed B v02 (168x94+badge)  Live A (352x198)                              Proposed B v02 (352x198)",
        fill=(20, 20, 20),
    )

    def stamp_badge(tile: Image.Image) -> Image.Image:
        t = tile.copy()
        td = ImageDraw.Draw(t)
        bw, bh = 36, 14
        td.rectangle((t.width - bw - 4, t.height - bh - 4, t.width - 4, t.height - 4), fill=(15, 15, 15))
        td.text((t.width - bw - 1, t.height - bh - 3), "10:00", fill=(255, 255, 255))
        return t

    y = pad + 28
    for it in items:
        live_p = LIVE_DIR / f"{it['video']}.jpg"
        prop_p = Path(it["nas_file"])
        la = Image.open(live_p).convert("RGB")
        pb = Image.open(prop_p).convert("RGB")
        x = pad
        sheet.paste(ImageOps.fit(la, (168, 94), Image.Resampling.LANCZOS), (x, y + 20))
        x += 168 + pad
        sheet.paste(stamp_badge(ImageOps.fit(pb, (168, 94), Image.Resampling.LANCZOS)), (x, y + 20))
        x += 168 + pad
        sheet.paste(ImageOps.fit(la, (352, 198), Image.Resampling.LANCZOS), (x, y))
        x += 352 + pad
        sheet.paste(ImageOps.fit(pb, (352, 198), Image.Resampling.LANCZOS), (x, y))
        d.text((pad, y + 124), f"{it['video']} ({it['film']}): {it['hook']}", fill=(20, 20, 20))
        d.text(
            (pad, y + 142),
            f"sat={it['saturation']}  blk={it['near_black']*100:.1f}%",
            fill=(0, 110, 0) if not it["score_fails"] else (180, 0, 0),
        )
        y += row_h

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, "JPEG", quality=92)
    return out_path


def main() -> int:
    items = [build_venus(), build_saturn(), build_sun()]
    sheets_dir = OUT_DIRS["023"]
    phone_sheet = make_phone_sheet(items, sheets_dir / "PHONE_SHEET_v02.jpg")

    score_sheet = sheets_dir / "THUMB_PREVIEW_SCORE_SHEET_v02.jpg"
    cmd = [
        sys.executable,
        str(SYS_TOOLS / "thumb_preview.py"),
        "long",
        *[it["nas_file"] for it in items],
        "--out",
        str(score_sheet),
        "--score",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    print(proc.stdout.strip())
    if proc.stderr.strip():
        print(proc.stderr.strip(), file=sys.stderr)

    for it in items:
        print(
            f"  {it['ledger_id']} {Path(it['nas_file']).name}: "
            f"sat={it['saturation']}  near_black={it['near_black']*100:.1f}%  "
            f"bytes={it['bytes']}  sha256={it['sha256']}"
        )

    manifest = {
        "job": "J4076",
        "rebuilds": "J4021",
        "panel_decision": "J4027 (05_Analytics/tests/panels/owb-j4021-weekly-2026-11-28/DECISION.md)",
        "date": "2026-11-29",
        "builder_agent": "gemini",
        "nas_phone_sheet": str(phone_sheet),
        "phone_sheet_sha256": sha256(phone_sheet),
        "nas_score_sheet": str(score_sheet),
        "score_sheet_sha256": sha256(score_sheet),
        "gate_exit": proc.returncode,
        "gate_stdout": proc.stdout.strip(),
        "designs": items,
    }
    (sheets_dir / "DESIGN_MANIFEST_v02.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
