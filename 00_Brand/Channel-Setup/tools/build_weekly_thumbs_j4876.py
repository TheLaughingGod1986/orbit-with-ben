#!/usr/bin/env python3
"""J4876 — Build OWB weekly Test & Compare B thumbnails (5 December 2026).

Targets (3 weakest untested Style-FAIL longs: 0.00% 28d CTR, sorted by 28d impressions descending):
  1. T053 — ziKBPJ6FY0U (004 JWST Found Galaxies That Shouldn't Exist Yet)
     28d: 25 impr / 0.00% CTR (lifetime 155i / 1.3%); T039 finished 4 Dec (NOT_ENOUGH_DATA).
     Plate: NASA/ESA/CSA/STScI JADES-GS-z14-0 NIRCam deep field (JADES_GS_z14_0_field.jpg) + NASA
     Webb spacecraft cutout (webb_1.png, separate non-scale story inset).
     Top-band hook: 300M YEARS EARLY (yellow 300M).
  2. T054 — m09jUdwC5hk (How Long Will Anything in Space Last? compilation)
     28d: 8 impr / 0.00% CTR (lifetime 82i / 0.0%); T037 finished 3 Dec (NOT_ENOUGH_DATA).
     Plate: Own 005 master frame t=260s (dying star planetary nebula, no Orbit) + NASA Apollo 17
     Blue Marble Earth (as17-148-22727.jpg) scale anchor.
     Top-band hook: 10 TRILLION YEARS (yellow TRILLION).
  3. T055 — Yk1tLh23rko (007 What Happens If You Get Near a Neutron Star or Pulsar?)
     28d: 6 impr / 0.00% CTR (lifetime 268i / 2.2%); T025 finished 26 Nov (NOT_ENOUGH_DATA).
     Plate: Own 007 master frame t=465s (compact blazing neutron star core, no Orbit) + NASA
     Apollo 17 Blue Marble Earth (as17-148-22727.jpg) scale contrast on left.
     Top-band hook: CITY-SIZED GIANT (yellow CITY-SIZED).
"""
from __future__ import annotations

import hashlib
import json
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = 250_000_000

REPO = Path(__file__).resolve().parents[3] if "00_Brand" in str(Path(__file__).resolve()) else Path("/Users/benjaminoats/YouTube/orbit-with-ben")
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))
from thumb_preview import score as score_thumb  # noqa: E402

NAS_ROOT = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
OUT_004 = NAS_ROOT / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-12/J4876_v01"
OUT_005 = NAS_ROOT / "005_The-Last-Star-In-The-Universe/08_Thumbnails/repackage_2026-12/J4876_v01"
OUT_007 = NAS_ROOT / "007_What-Happens-To-Your-Body-Near-A-Neutron-Star/08_Thumbnails/repackage_2026-12/J4876_v01"
for d in (OUT_004, OUT_005, OUT_007):
    d.mkdir(parents=True, exist_ok=True)

SCRATCH_PLATES = Path("/Volumes/MiniWork/scratch/j4876/plates")
LIVE_THUMBS = Path("/Volumes/MiniWork/scratch/j4876/thumbs")
EARTH_SRC = Path("/Users/benjaminoats/_desk/J2141-bodies-v01/as17-148-22727.jpg")
WEBB_CUTOUT = NAS_ROOT / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-11/J3088_v02/inputs/webb_1.png"
JADES_FIELD = NAS_ROOT / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-11/J3088_v02/inputs/JADES_GS_z14_0_field.jpg"
M005_FRAME = SCRATCH_PLATES / "005_t260.jpg"
M007_FRAME = SCRATCH_PLATES / "007_t465.jpg"

FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
W, H = 1280, 720
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def make_deep_space_bg(
    seed: int,
    corner_rgb: tuple[float, float, float],
    mid_rgb: tuple[float, float, float],
    glow_rgb: tuple[float, float, float],
    gx: float,
    gy: float,
    grx: float,
    gry: float,
    star_count: int = 240,
    top_lift_rgb: tuple[float, float, float] = (3.0, 6.0, 14.0),
) -> Image.Image:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vx = (xx - W * 0.5) / (W * 0.61)
    vy = (yy - H * 0.54) / (H * 0.61)
    vig = np.clip(1.0 - (vx * vx + vy * vy) * 0.72, 0.0, 1.0) ** 1.15
    d2 = ((xx - gx) / grx) ** 2 + ((yy - gy) / gry) ** 2
    g = np.exp(-d2)
    base = np.zeros((H, W, 3), dtype=np.float32)
    for c in range(3):
        base[..., c] = corner_rgb[c] + (mid_rgb[c] - corner_rgb[c]) * vig + glow_rgb[c] * g
    top_bar = np.exp(-((yy / 115.0) ** 2)) * (0.45 + 0.55 * np.exp(-(((xx - W * 0.5) / (W * 0.46)) ** 2)))
    for c in range(3):
        base[..., c] += top_bar * top_lift_rgb[c]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), mode="RGB")
    rng = random.Random(seed)
    stars = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(stars)
    for _ in range(star_count):
        sx = rng.randint(12, W - 12)
        sy = rng.randint(12, H - 12)
        if sy < 130 and rng.random() < 0.72:
            continue
        sv = rng.randint(85, 230)
        rad = 1 if rng.random() < 0.86 else 2
        sd.ellipse((sx - rad, sy - rad, sx + rad, sy + rad), fill=sv)
    stars = stars.filter(ImageFilter.GaussianBlur(0.45))
    return Image.composite(Image.new("RGB", (W, H), (228, 238, 255)), im, stars)


def extract_globe(raw: Image.Image, diam: int, thresh: int = 16, inset_px: float = 2.5) -> tuple[Image.Image, Image.Image]:
    arr = np.asarray(raw.convert("L"))
    ys, xs = np.where(arr > thresh)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    half = max(x1 - x0, y1 - y0) / 2.0
    sq = (max(0, int(round(cx - half))), max(0, int(round(cy - half))),
          min(raw.width, int(round(cx + half))), min(raw.height, int(round(cy + half))))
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
    target_cap_px: int = 86,
    y_top: int = 20,
    max_w_ratio: float = 0.94,
    space_scale: float = 0.72,
) -> dict:
    d = ImageDraw.Draw(im)
    size = int(round(target_cap_px / 0.71))
    while size > 52:
        f = ImageFont.truetype(FONT_PATH, size)
        st = max(7, size // 13)
        sp = int(round(d.textbbox((0, 0), " ", font=f)[2] * space_scale))
        ws = [d.textbbox((0, 0), w, font=f, stroke_width=st)[2] for w in words]
        tw = sum(ws) + sp * (len(words) - 1)
        cap = d.textbbox((0, 0), "H", font=f)
        if tw <= W * max_w_ratio and (cap[3] - cap[1]) <= target_cap_px + 4:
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


def add_top_scrim(im: Image.Image, height: int = 165, strength: float = 0.62, tint=(8, 14, 34)) -> Image.Image:
    arr = np.asarray(im, dtype=np.float32)
    yy = np.arange(H, dtype=np.float32)[:, None]
    alpha = np.clip(1.0 - yy / float(height), 0.0, 1.0) ** 1.35 * strength
    alpha = alpha[..., None]
    t = np.array(tint, dtype=np.float32)[None, None, :]
    arr = arr * (1.0 - alpha) + t * alpha
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB")


def build_jwst() -> dict:
    """T051 ziKBPJ6FY0U (004): 300M YEARS EARLY (yellow 300M).
    Uses verified NASA/ESA/CSA/STScI JADES-GS-z14-0 deep field (actual z=14.32, ~290-300 Myr field)
    + NASA Webb spacecraft cutout in lower-left (separate non-scale story inset). No misleading arrow."""
    raw = Image.open(JADES_FIELD).convert("RGB")
    rw, rh = raw.size
    # Crop 16:9 slice centred on the richest bright golden/spiral early-galaxy region of JADES
    crop_w = int(rw * 0.78)
    crop_h = int(round(crop_w * H / W))
    cx = int(rw * 0.50)
    cy = int(rh * 0.48)
    x0 = max(0, cx - crop_w // 2)
    y0 = max(0, cy - crop_h // 2)
    bg = raw.crop((x0, y0, x0 + crop_w, y0 + crop_h)).resize((W, H), Image.Resampling.LANCZOS)

    # Rich midnight-sapphire + warm-gold galaxy grade (target sat 140-170, blk 16-24%)
    bg = ImageEnhance.Color(bg).enhance(1.65)
    bg = ImageEnhance.Contrast(bg).enhance(1.18)
    bg = bg.filter(ImageFilter.UnsharpMask(radius=1.4, percent=85, threshold=2))
    # Apply subtle radial midnight-sapphire cosmic lift AFTER contrast so galaxies stay razor-sharp
    # and deep space stays rich sapphire-indigo (near_black ~15-22%, <= 30% cap)
    arr = np.asarray(bg, dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vx = (xx - W * 0.56) / (W * 0.62)
    vy = (yy - H * 0.52) / (H * 0.62)
    vig = np.clip(1.0 - (vx * vx + vy * vy) * 0.68, 0.0, 1.0)
    arr[..., 0] = arr[..., 0] * 1.18 + 10.0 + 14.0 * vig
    arr[..., 1] = arr[..., 1] * 1.08 + 16.0 + 20.0 * vig
    arr[..., 2] = arr[..., 2] * 1.12 + 34.0 + 40.0 * vig
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB")
    bg = add_top_scrim(bg, height=175, strength=0.45, tint=(12, 22, 54))

    # Add NASA Webb spacecraft cutout cleanly in lower-left (separate non-scale story inset)
    webb = Image.open(WEBB_CUTOUT).convert("RGBA")
    bbox = webb.getbbox()
    if bbox:
        webb = webb.crop(bbox)
    tw = 445
    th = int(round(tw * webb.height / webb.width))
    webb = webb.resize((tw, th), Image.Resampling.LANCZOS)
    r_c, g_c, b_c, a_c = webb.split()
    rgb_w = Image.merge("RGB", (r_c, g_c, b_c))
    rgb_w = ImageEnhance.Contrast(rgb_w).enhance(1.16)
    rgb_w = ImageEnhance.Color(rgb_w).enhance(1.30)
    webb = Image.merge("RGBA", (*rgb_w.split(), a_c))

    out_rgba = bg.convert("RGBA")
    wx, wy = 28, H - th - 14
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((wx - 40, wy - 30, wx + tw + 40, wy + th + 30), fill=(55, 130, 240, 95))
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    out_rgba = Image.alpha_composite(out_rgba, glow)
    out_rgba.paste(webb, (wx, wy), webb)

    im = out_rgba.convert("RGB")
    txt = draw_top_band(im, ["300M", "YEARS", "EARLY"], "300M", target_cap_px=86, y_top=20)
    out_p = OUT_004 / "ziKBPJ6FY0U_B_v01.jpg"
    im.save(out_p, quality=93, optimize=True)
    sc = score_thumb(out_p, "long")
    return {
        "ledger_id": "T053",
        "video": "ziKBPJ6FY0U",
        "film": "004",
        "title": "JWST Found Galaxies That Shouldn't Exist Yet",
        "title_b": "How James Webb Found Galaxies Just 300 Million Years Old",
        "hook": txt["text"],
        "yellow": "300M",
        "text_meta": txt,
        "file": str(out_p),
        "bytes": out_p.stat().st_size,
        "sha256": sha256(out_p),
        "score": sc,
        "sources": [
            "NASA/ESA/CSA/STScI JADES-GS-z14-0 NIRCam deep field (JADES_GS_z14_0_field.jpg, z=14.32 ~290-300 Myr galaxy field, public domain)",
            "NASA Webb spacecraft illustration (webb_1.png, J3088_v02/inputs, non-scale story inset)",
        ],
    }


def build_space_lasts() -> dict:
    """T052 m09jUdwC5hk (Compilation): 10 TRILLION YEARS (yellow TRILLION)."""
    bg = Image.open(M005_FRAME).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    # Shift composition slightly right + crop zoom 1.15x so dying star nebula fills centre-right strongly
    zw, zh = int(W * 1.18), int(H * 1.18)
    bg_z = bg.resize((zw, zh), Image.Resampling.LANCZOS)
    # Place dark remnant + nebula ring slightly right-of-centre (~x=730, y=420)
    crop_x = max(0, int((zw - W) * 0.12))
    crop_y = max(0, int((zh - H) * 0.25))
    bg = bg_z.crop((crop_x, crop_y, crop_x + W, crop_y + H))

    # Deep violet-copper cosmic grade with lifted shadows so near_black <= 25%
    arr = np.asarray(bg, dtype=np.float32)
    arr[..., 0] = arr[..., 0] * 1.15 + 14.0
    arr[..., 1] = arr[..., 1] * 0.96 + 9.0
    arr[..., 2] = arr[..., 2] * 1.20 + 28.0
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB")
    bg = ImageEnhance.Color(bg).enhance(1.50)
    bg = ImageEnhance.Contrast(bg).enhance(1.16)
    bg = bg.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
    bg = add_top_scrim(bg, height=175, strength=0.62, tint=(14, 10, 38))

    # Add NASA Apollo 17 Blue Marble Earth cleanly in lower-left as human-home scale reference
    earth_raw = Image.open(EARTH_SRC).convert("RGB")
    ed = 265
    earth, emask = extract_globe(earth_raw, ed, thresh=14, inset_px=2.5)
    earth = ImageEnhance.Contrast(earth).enhance(1.18)
    earth = ImageEnhance.Color(earth).enhance(1.48)
    earth = earth.filter(ImageFilter.UnsharpMask(radius=1.4, percent=65, threshold=2))

    out_rgba = bg.convert("RGBA")
    ex, ey = 56, H - ed - 34
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((ex - 26, ey - 26, ex + ed + 26, ey + ed + 26), fill=(65, 165, 255, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(20))
    out_rgba = Image.alpha_composite(out_rgba, glow)
    out_rgba.paste(earth, (ex, ey), emask)

    im = out_rgba.convert("RGB")
    txt = draw_top_band(im, ["10", "TRILLION", "YEARS"], "TRILLION", target_cap_px=86, y_top=20)
    out_p = OUT_005 / "m09jUdwC5hk_B_v01.jpg"
    im.save(out_p, quality=93, optimize=True)
    sc = score_thumb(out_p, "long")
    return {
        "ledger_id": "T054",
        "video": "m09jUdwC5hk",
        "film": "005/comp",
        "title": "How Long Will Anything in Space Last?",
        "title_b": "When Will the Last Star Die? (10 Trillion Years of Space)",
        "hook": txt["text"],
        "yellow": "TRILLION",
        "text_meta": txt,
        "file": str(out_p),
        "bytes": out_p.stat().st_size,
        "sha256": sha256(out_p),
        "score": sc,
        "sources": [
            "Own master frame last_star_STUDIO_OWNER.mp4 t=260.0s (planetary nebula dying star, no Orbit)",
            "NASA Apollo 17 Blue Marble Earth (as17-148-22727.jpg, public domain)",
        ],
    }


def build_neutron_star() -> dict:
    """T053 Yk1tLh23rko (007): CITY-SIZED GIANT (yellow CITY-SIZED).
    Honest visual scale story: huge NASA Apollo 17 Blue Marble Earth on left vs compact, blazingly
    intense cracked neutron star core on right-centre (cleanly above duration badge), deep teal-navy space."""
    im = make_deep_space_bg(
        seed=48763,
        corner_rgb=(5.0, 14.0, 32.0),
        mid_rgb=(11.0, 30.0, 64.0),
        glow_rgb=(20.0, 58.0, 94.0),
        gx=850.0,
        gy=400.0,
        grx=430.0,
        gry=270.0,
        star_count=260,
        top_lift_rgb=(2.5, 7.0, 16.0),
    )

    out_rgba = im.convert("RGBA")

    # 1. Huge NASA Apollo 17 Blue Marble Earth on the LEFT (500px diameter) for instant scale contrast!
    earth_raw = Image.open(EARTH_SRC).convert("RGB")
    ed = 490
    earth, emask = extract_globe(earth_raw, ed, thresh=14, inset_px=2.5)
    earth = ImageEnhance.Contrast(earth).enhance(1.18)
    earth = ImageEnhance.Color(earth).enhance(1.50)
    earth = earth.filter(ImageFilter.UnsharpMask(radius=1.5, percent=70, threshold=2))

    ex, ey = 72, 185
    eglow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(eglow).ellipse((ex - 36, ey - 36, ex + ed + 36, ey + ed + 36), fill=(65, 175, 255, 125))
    eglow = eglow.filter(ImageFilter.GaussianBlur(28))
    out_rgba = Image.alpha_composite(out_rgba, eglow)
    out_rgba.paste(earth, (ex, ey), emask)

    # 2. Compact, intensely radiant Neutron Star core on the RIGHT-CENTRE (270px crisp globe — clearly
    # smaller than Earth to visually reinforce CITY-SIZED GIANT, cleanly above bottom-right 10:00 badge!)
    ns_raw = Image.open(M007_FRAME).convert("RGB")
    nw, nh = ns_raw.size
    # Tightly crop strictly to the solid cracked sphere inside 007_t465.jpg (no outer dark ring)
    side = int(nh * 0.67)
    cx, cy = nw // 2, nh // 2
    ns_sq = ns_raw.crop((cx - side // 2, cy - side // 2, cx + side // 2, cy + side // 2))
    ns_d = 276
    ns_sq = ns_sq.resize((ns_d, ns_d), Image.Resampling.LANCZOS)
    ns_sq = ImageEnhance.Brightness(ns_sq).enhance(1.18)
    ns_sq = ImageEnhance.Color(ns_sq).enhance(1.55)
    ns_sq = ImageEnhance.Contrast(ns_sq).enhance(1.24)
    ns_sq = ns_sq.filter(ImageFilter.UnsharpMask(radius=1.5, percent=85, threshold=2))

    # Crisp circular mask matching the sphere edge cleanly (zero murky haze!)
    nmask = Image.new("L", (ns_d, ns_d), 0)
    ImageDraw.Draw(nmask).ellipse((4, 4, ns_d - 5, ns_d - 5), fill=255)
    nmask = nmask.filter(ImageFilter.GaussianBlur(2.0))

    nx, ny = 825, 250  # bottom at 526px -> 194px clear above bottom-right duration badge!
    # Radiant electric-gold + white-hot stellar corona rings behind compact neutron star
    halo_outer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo_outer).ellipse((nx - 110, ny - 110, nx + ns_d + 110, ny + ns_d + 110), fill=(255, 165, 35, 120))
    halo_outer = halo_outer.filter(ImageFilter.GaussianBlur(48))
    out_rgba = Image.alpha_composite(out_rgba, halo_outer)

    halo_inner = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo_inner).ellipse((nx - 22, ny - 22, nx + ns_d + 22, ny + ns_d + 22), fill=(255, 240, 175, 210))
    halo_inner = halo_inner.filter(ImageFilter.GaussianBlur(14))
    out_rgba = Image.alpha_composite(out_rgba, halo_inner)

    out_rgba.paste(ns_sq, (nx, ny), nmask)

    im = out_rgba.convert("RGB")
    txt = draw_top_band(im, ["CITY-SIZED", "GIANT"], "CITY-SIZED", target_cap_px=88, y_top=20)
    out_p = OUT_007 / "Yk1tLh23rko_B_v01.jpg"
    im.save(out_p, quality=93, optimize=True)
    sc = score_thumb(out_p, "long")
    return {
        "ledger_id": "T055",
        "video": "Yk1tLh23rko",
        "film": "007",
        "title": "What Happens If You Get Near a Neutron Star or Pulsar?",
        "title_b": "Why a City-Sized Neutron Star Would Crush You Flat",
        "hook": txt["text"],
        "yellow": "CITY-SIZED",
        "text_meta": txt,
        "file": str(out_p),
        "bytes": out_p.stat().st_size,
        "sha256": sha256(out_p),
        "score": sc,
        "sources": [
            "Own master frame neutron_star_STUDIO_OWNER.mp4 t=465.0s (compact blazing neutron star core, no Orbit)",
            "NASA Apollo 17 Blue Marble Earth (as17-148-22727.jpg, public domain)",
        ],
    }


def build_phone_sheet(rows: list[dict]) -> Path:
    """Side-by-side Live A vs Proposed B at 168x94 (+ duration badge) and 352x198."""
    pad = 22
    w_sm, h_sm = 168, 94
    w_md, h_md = 352, 198
    row_h = h_md + 54
    W_s = pad * 5 + w_sm * 2 + w_md * 2
    H_s = 56 + len(rows) * row_h + pad
    sheet = Image.new("RGB", (W_s, H_s), (18, 20, 26))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 14), "OWB Weekly Audit J4876 (2026-12-05) — Live A vs Proposed B v01 (168x94 phone + 352x198 feed)", fill=(240, 240, 245))

    for i, r in enumerate(rows):
        y = 52 + i * row_h
        live_p = LIVE_THUMBS / f"{r['video']}.jpg"
        prop_p = Path(r["file"])
        im_a = Image.open(live_p).convert("RGB")
        im_b = Image.open(prop_p).convert("RGB")

        x1 = pad
        x2 = x1 + w_sm + pad
        x3 = x2 + w_sm + pad
        x4 = x3 + w_md + pad

        for x, im_src, tw, th, lbl in [
            (x1, im_a, w_sm, h_sm, "Live A 168px"),
            (x2, im_b, w_sm, h_sm, "New B 168px"),
            (x3, im_a, w_md, h_md, f"Live A ({r['video']})"),
            (x4, im_b, w_md, h_md, f"{r['ledger_id']} B: {r['hook']} | sat={r['score']['saturation']} blk={round(r['score']['near_black']*100,1)}%"),
        ]:
            tile = im_src.resize((tw, th), Image.Resampling.LANCZOS)
            sheet.paste(tile, (x, y))
            # Duration badge bottom-right
            bw, bh = (34, 14) if tw == w_sm else (52, 20)
            d.rectangle([x + tw - bw - 4, y + th - bh - 4, x + tw - 4, y + th - 4], fill=(0, 0, 0))
            d.text((x + tw - bw, y + th - bh - 3), "10:00", fill=(255, 255, 255))
            d.text((x, y + th + 6), lbl, fill=(255, 225, 110) if "New B" in lbl or r["ledger_id"] in lbl else (190, 200, 215))

    out_sheet = OUT_004 / "PHONE_SHEET_v01.jpg"
    sheet.save(out_sheet, quality=92)
    return out_sheet


def build_official_score_sheet(rows: list[dict]) -> Path:
    """Generate official thumb_preview.py --score tiles and stack them into one verification sheet."""
    parts = []
    for r in rows:
        tmp = Path(r["file"]).parent / f"{r['video']}_thumb_preview.jpg"
        res = subprocess.run(
            [sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"),
             "long", r["file"], "--out", str(tmp), "--score"],
            capture_output=True, text=True, check=True,
        )
        print(" ", res.stdout.strip())
        parts.append(Image.open(tmp).convert("RGB"))
    mw = max(p.width for p in parts)
    th = sum(p.height for p in parts) + 20 * (len(parts) + 1)
    comb = Image.new("RGB", (mw + 40, th), (16, 18, 24))
    y = 20
    for p in parts:
        comb.paste(p, (20, y))
        y += p.height + 20
    out_p = OUT_004 / "THUMB_PREVIEW_SCORE_SHEET_v01.jpg"
    comb.save(out_p, quality=92)
    return out_p


def main() -> int:
    rows = [build_jwst(), build_space_lasts(), build_neutron_star()]
    phone_sheet = build_phone_sheet(rows)
    score_sheet = build_official_score_sheet(rows)

    manifest = {
        "job": "J4876",
        "date": "2026-12-05",
        "builder": "00_Brand/Channel-Setup/tools/build_weekly_thumbs_j4876.py",
        "phone_sheet": {"file": str(phone_sheet), "sha256": sha256(phone_sheet), "bytes": phone_sheet.stat().st_size},
        "score_sheet": {"file": str(score_sheet), "sha256": sha256(score_sheet), "bytes": score_sheet.stat().st_size},
        "designs": rows,
    }
    man_nas = OUT_004 / "DESIGN_MANIFEST_v01.json"
    man_nas.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    ev_dir = REPO / "05_Analytics/weekly_thumb_audit/OWB/2026-12-05_evidence"
    ev_dir.mkdir(parents=True, exist_ok=True)
    (ev_dir / "DESIGN_MANIFEST_v01.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")

    for r in rows:
        sc = r["score"]
        status = "PASS" if not sc["fails"] else f"FAIL ({sc['fails']})"
        print(f"{status:6s} {r['ledger_id']} {r['video']} hook='{r['hook']}' sat={sc['saturation']} blk={sc['near_black']*100:.1f}% bytes={r['bytes']} sha={r['sha256'][:12]}")
    print("Phone sheet:", phone_sheet, sha256(phone_sheet)[:12])
    print("Score sheet:", score_sheet, sha256(score_sheet)[:12])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
