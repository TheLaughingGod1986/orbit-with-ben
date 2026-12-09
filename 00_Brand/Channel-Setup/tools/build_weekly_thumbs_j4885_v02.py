#!/usr/bin/env python3
"""J4885 — Build OWB weekly Test & Compare B v02 challengers (8 December 2026).

Applies Codex's J4876 Chief FIX ruling (jobs/reviews/J4876/REVIEW.md, commit 38b818d44a)
and Claude's J4883 Packaging Panel synthesis
(05_Analytics/tests/panels/owb-j4876-weekly-2026-12-05/DECISION.md).

Never overwrites J4876_v01 files. GBP 0 / zero generation credit: existing approved
NASA/ESA/STScI public-domain plates and own film master frames + Python/Pillow code only.

Targets:
  1. T053 — ziKBPJ6FY0U (004 JWST, 16:33)
     Hook: BORN TOO EARLY (yellow: TOO EARLY)
     Round-2 Title B: Why Did James Webb Find Galaxies That Shouldn't Exist?
     Visual: JADES-GS-z14-0 single red high-z galaxy enlarged in a centre-right zoom loupe
     over a dimmed deep field; Webb spacecraft dropped; clear left-edge typography.
  2. T054 — m09jUdwC5hk (Compilation: How Long Will Anything in Space Last?, 47:38)
     Hook: 10 TRILLION YEARS (yellow: TRILLION)
     Round-2 Title B: How Long Will Saturn's Rings, the Moon and Stars Last?
     Visual: One dim glowing crimson red dwarf (NASA/GSFC/SDO 304-A solar texture proxy,
     explicitly disclosed) over deep cosmic darkness; Earth inset and dark disc removed;
     clear left-edge typography.
  3. T055 — Yk1tLh23rko (007 Neutron Star, 9:43)
     Hook: 1 SUN, 20 KM (yellow: 20 KM)
     Round-2 Title B: What Happens to Your Body Near a Neutron Star?
     Visual: One blazing blue-white neutron star (007 master t=166s) with gravitational-
     lensing ring/starlight arcs (007 master t=292s) filling ~45% of the frame over deep
     indigo space; misleading Earth-beside-star comparison deleted; clear left-edge typography.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = 250_000_000

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))
from build_weekly_thumbs_j2834 import draw_arrow  # noqa: E402
from thumb_preview import score as score_thumb  # noqa: E402

NAS_ROOT = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
OUT_004 = NAS_ROOT / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-12/J4885_v02"
OUT_005 = NAS_ROOT / "005_The-Last-Star-In-The-Universe/08_Thumbnails/repackage_2026-12/J4885_v02"
OUT_007 = NAS_ROOT / "007_What-Happens-To-Your-Body-Near-A-Neutron-Star/08_Thumbnails/repackage_2026-12/J4885_v02"

V01_004 = NAS_ROOT / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-12/J4876_v01/ziKBPJ6FY0U_B_v01.jpg"
V01_005 = NAS_ROOT / "005_The-Last-Star-In-The-Universe/08_Thumbnails/repackage_2026-12/J4876_v01/m09jUdwC5hk_B_v01.jpg"
V01_007 = NAS_ROOT / "007_What-Happens-To-Your-Body-Near-A-Neutron-Star/08_Thumbnails/repackage_2026-12/J4876_v01/Yk1tLh23rko_B_v01.jpg"

LIVE_THUMBS = Path("/Volumes/MiniWork/scratch/j4876/thumbs")
J3088_INPUTS = NAS_ROOT / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-11/J3088_v02/inputs"
LOCAL_INPUTS = OUT_004 / "inputs" if (OUT_004 / "inputs").is_dir() else Path("/Volumes/MiniWork/scratch/j4885/inputs")

JADES_FIELD = J3088_INPUTS / "JADES_GS_z14_0_field.jpg"
JADES_CUTOUT = J3088_INPUTS / "JADES_GS_z14_0_cutout.png"
SDO_SUN = LOCAL_INPUTS / "sun_sdo_e002069.jpg"
NSTAR_CORE = LOCAL_INPUTS / "007_t166.png"
NSTAR_RING = LOCAL_INPUTS / "007_t292.png"

EXPECTED_INPUT_SHA256 = {
    JADES_FIELD: "b666562568d2777565014d3495d6c7f369ff32e4ef99aac51787adc447d7066b",
    JADES_CUTOUT: "e9b2342e36302c7394e754db6c3b9f0b389e3b5db0cd373e03a278683df0c886",
    SDO_SUN: "e13524641873a6ec38798932ff3823f2f9fa33e27caf6c309d0f0fbe3eb4af34",
    NSTAR_CORE: "31786f30124147371a2105a7b33a7a52b04adccb7e0ef10e3671f2d9a2319d35",
    NSTAR_RING: "79817b9bc5daee2ffce82ae1bb376561a3bef81548c46d846bb25ac8e5fb54dc",
}

FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
W, H = 1280, 720
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_inputs() -> None:
    for path, expected in EXPECTED_INPUT_SHA256.items():
        if not path.is_file():
            raise SystemExit(f"Missing required input: {path}")
        got = sha256(path)
        if got != expected:
            raise SystemExit(f"SHA-256 mismatch for {path}: got {got}, expected {expected}")


def draw_left_edge_stack(
    im: Image.Image,
    lines: list[tuple[str, tuple[int, int, int], int]],
    x_left: int = 52,
    y_center: int = 355,
    line_gap: int = 18,
    stroke_w: int = 11,
) -> dict:
    """Render bold left-edge stacked typography completely clear of the right-side hero."""
    probe = ImageDraw.Draw(im)
    metrics = []
    for text, color, fsize in lines:
        font = ImageFont.truetype(FONT_PATH, fsize)
        bb = probe.textbbox((0, 0), text, font=font, stroke_width=stroke_w)
        metrics.append((text, color, font, bb, bb[2] - bb[0], bb[3] - bb[1]))

    total_h = sum(m[5] for m in metrics) + line_gap * (len(metrics) - 1)
    cur_y = int(round(y_center - total_h / 2))

    # Subtle soft drop shadow layer for phone-size punch
    shadow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow_layer)
    y_tmp = cur_y
    for text, _, font, bb, _, lh in metrics:
        sd.text(
            (x_left - bb[0] + 6, y_tmp - bb[1] + 8),
            text,
            font=font,
            fill=(0, 0, 0, 215),
            stroke_width=stroke_w + 2,
            stroke_fill=(0, 0, 0, 215),
        )
        y_tmp += lh + line_gap
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(7))
    im.paste(Image.alpha_composite(im.convert("RGBA"), shadow_layer).convert("RGB"))

    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = W, H, 0, 0
    cap_heights = []
    for text, color, font, bb, lw, lh in metrics:
        px = x_left - bb[0]
        py = cur_y - bb[1]
        d.text(
            (px, py),
            text,
            font=font,
            fill=color,
            stroke_width=stroke_w,
            stroke_fill=(0, 0, 0),
        )
        x0 = min(x0, x_left)
        y0 = min(y0, cur_y)
        x1 = max(x1, x_left + lw)
        y1 = max(y1, cur_y + lh)
        cap_bb = probe.textbbox((0, 0), "H", font=font)
        cap_heights.append(cap_bb[3] - cap_bb[1])
        cur_y += lh + line_gap

    min_cap = min(cap_heights)
    return {
        "lines": [l[0] for l in lines],
        "font_sizes": [l[2] for l in lines],
        "min_cap_px": min_cap,
        "min_cap_pct": round(100.0 * min_cap / H, 2),
        "bbox": [int(x0), int(y0), int(x1), int(y1)],
    }


def build_t053_jwst() -> dict:
    """T053 ziKBPJ6FY0U (004 JWST): JADES-GS-z14-0 zoom loupe, dimmed field, BORN TOO EARLY."""
    field_raw = Image.open(JADES_FIELD).convert("RGB")
    cutout_raw = Image.open(JADES_CUTOUT).convert("RGB")
    fw, fh = field_raw.size

    # Exact JADES-GS-z14-0 field registration from J3088_v02/inputs/SOURCE_MANIFEST.json
    gx_full = fw * 0.600500
    gy_full = fh * 0.463664
    field_rot = field_raw.rotate(
        -28.0, resample=Image.Resampling.BICUBIC, expand=False, center=(gx_full, gy_full), fillcolor=(6, 8, 18)
    )

    # Place origin galaxy dot centre-left (clear of left text and clear of centre-right loupe)
    sx_target, sy_target = 610, 440
    cw, ch = 1920, 1080
    x0 = max(0, min(fw - cw, int(round(gx_full - (sx_target / W) * cw))))
    y0 = max(0, min(fh - ch, int(round(gy_full - (sy_target / H) * ch))))
    sx = int(round((gx_full - x0) * (W / cw)))
    sy = int(round((gy_full - y0) * (H / ch)))

    crop = field_rot.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.LANCZOS)
    c_arr = np.asarray(crop).astype(np.float32)

    # Dim the noisy deep field strongly so the magnified galaxy loupe dominates at 168px,
    # while holding deep midnight-indigo lift (L>=26 -> near_black <= 25%, sat >= 120).
    lum = (0.299 * c_arr[:, :, 0] + 0.587 * c_arr[:, :, 1] + 0.114 * c_arr[:, :, 2]) / 255.0
    glare = np.clip((lum - 0.35) / 0.65, 0.0, 1.0) ** 1.25
    c_arr = c_arr * (0.42 - 0.18 * glare)[..., None]

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # Soft indigo atmospheric lift keeping left text panel dark/clean and centre-right vivid
    left_quiet = 1.0 - 0.45 * np.exp(-(((xx - 240.0) / 310.0) ** 2))
    c_arr = c_arr * left_quiet[..., None]

    radial = np.exp(-(((xx - 920.0) ** 2) / (560.0**2) + ((yy - 360.0) ** 2) / (400.0**2)))
    sky_r = 11.0 + 14.0 * radial
    sky_g = 19.0 + 18.0 * radial
    sky_b = 54.0 + 48.0 * radial
    bg = np.zeros_like(c_arr)
    bg[:, :, 0] = np.clip(c_arr[:, :, 0] * 1.15 + sky_r, 0, 255)
    bg[:, :, 1] = np.clip(c_arr[:, :, 1] * 1.02 + sky_g, 0, 255)
    bg[:, :, 2] = np.clip(c_arr[:, :, 2] * 1.10 + sky_b, 0, 255)
    im = Image.fromarray(bg.astype(np.uint8), mode="RGB")
    im = ImageEnhance.Color(im).enhance(1.30)

    # Magnified JADES-GS-z14-0 zoom loupe (honest magnification from native 220px cutout)
    cw_cut, ch_cut = cutout_raw.size
    gcx, gcy = cw_cut // 2 + 6, ch_cut // 2 + 5
    cut_rot = cutout_raw.rotate(-28.0, resample=Image.Resampling.BICUBIC, expand=False, center=(gcx, gcy))
    ghalf = 32  # 64x64 native patch
    zoom_d = 472
    gal_patch = cut_rot.crop((gcx - ghalf, gcy - ghalf, gcx + ghalf, gcy + ghalf)).resize(
        (zoom_d, zoom_d), Image.Resampling.BICUBIC
    )
    gp = np.asarray(gal_patch).astype(np.float32) / 255.0
    gp_clean = np.power(np.clip((gp - 0.020) / 0.980, 0.0, 1.0), 0.64)
    ly, lx = np.mgrid[0:zoom_d, 0:zoom_d].astype(np.float32)
    lr = np.hypot(lx - zoom_d * 0.5, ly - zoom_d * 0.5)
    center_focus = 0.42 + 0.58 / (1.0 + np.exp((lr - 118.0) / 24.0))
    gp_clean = gp_clean * center_focus[..., None]

    loupe_arr = np.zeros((zoom_d, zoom_d, 3), dtype=np.float32)
    loupe_bg = np.array([15.0, 19.0, 56.0], dtype=np.float32)[None, None, :]
    # Emphasise the red high-redshift galaxy glow (Lyman-alpha break in infrared)
    sig_r = np.clip(gp_clean[:, :, 0] * 2.55, 0.0, 1.0)
    sig_g = np.clip(gp_clean[:, :, 1] * 1.15, 0.0, 1.0)
    sig_b = np.clip(gp_clean[:, :, 2] * 0.72, 0.0, 1.0)
    loupe_arr[:, :, 0] = 255.0 * (1.0 - (1.0 - sig_r) * (1.0 - loupe_bg[:, :, 0] / 255.0))
    loupe_arr[:, :, 1] = 255.0 * (1.0 - (1.0 - sig_g) * (1.0 - loupe_bg[:, :, 1] / 255.0))
    loupe_arr[:, :, 2] = 255.0 * (1.0 - (1.0 - sig_b) * (1.0 - loupe_bg[:, :, 2] / 255.0))
    gal_loupe = Image.fromarray(np.clip(loupe_arr, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.75))
    gal_loupe = ImageEnhance.Contrast(gal_loupe).enhance(1.30)
    gal_loupe = ImageEnhance.Color(gal_loupe).enhance(1.38)

    # Centre-right loupe: bottom edge y=354+236=590 leaves bottom-right 16:33 badge completely clear
    zx, zy = 965, 354
    zr = zoom_d // 2
    # Warm crimson outer glow behind the loupe ring so the focal object pops at 168px
    glow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer)
    gd.ellipse((zx - zr - 20, zy - zr - 20, zx + zr + 20, zy + zr + 20), fill=(220, 70, 35, 72))
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(28))
    im = Image.alpha_composite(im.convert("RGBA"), glow_layer).convert("RGB")

    zmask = Image.new("L", (zoom_d, zoom_d), 0)
    ImageDraw.Draw(zmask).ellipse((4, 4, zoom_d - 5, zoom_d - 5), fill=255)
    im.paste(gal_loupe, (zx - zr, zy - zr), zmask)

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse((zx - zr - 6, zy - zr - 6, zx + zr + 6, zy + zr + 6), outline=(0, 0, 0, 242), width=18)
    od.ellipse((zx - zr, zy - zr, zx + zr, zy + zr), outline=(255, 230, 0, 255), width=10)

    sr = 26
    od.ellipse((sx - sr - 3, sy - sr - 3, sx + sr + 3, sy + sr + 3), outline=(0, 0, 0, 240), width=11)
    od.ellipse((sx - sr, sy - sr, sx + sr, sy + sr), outline=(255, 230, 0, 255), width=6)

    im = Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(im)
    # Clean connector from origin circle to loupe rim (no arrowhead)
    d.line((sx + sr + 6, sy - 6, zx - zr - 14, zy + 16), fill=(8, 12, 24), width=9)
    d.line((sx + sr + 6, sy - 6, zx - zr - 14, zy + 16), fill=WHITE, width=4)
    # Single small white discovery pointer inside loupe aimed at JADES-GS-z14-0 edge
    draw_arrow(im, (1105, 434), (1000, 376), color=WHITE, shaft_w=6, head_len=21, head_half=11)

    text_meta = draw_left_edge_stack(
        im,
        [("BORN", WHITE, 134), ("TOO", YELLOW, 138), ("EARLY", YELLOW, 134)],
        x_left=52,
        y_center=360,
        line_gap=16,
        stroke_w=12,
    )

    OUT_004.mkdir(parents=True, exist_ok=True)
    out = OUT_004 / "ziKBPJ6FY0U_B_v02.jpg"
    im.save(out, quality=94, subsampling=0, optimize=True)
    sc = score_thumb(out, "long")
    return {
        "ledger_id": "T053",
        "video": "ziKBPJ6FY0U",
        "film": "004_JWST-Discoveries-That-Change-Everything",
        "runtime": "16:33",
        "live_title_a": "JWST Found Galaxies That Shouldn't Exist Yet",
        "round2_title_b": "Why Did James Webb Find Galaxies That Shouldn't Exist?",
        "hook": "BORN TOO EARLY",
        "yellow": "TOO EARLY",
        "layout": "left clear-edge stacked text + centre-right JADES-GS-z14-0 circular zoom loupe over dimmed deep field; Webb spacecraft dropped",
        "text_meta": text_meta,
        "file": str(out),
        "bytes": out.stat().st_size,
        "dimensions": [W, H],
        "sha256": sha256(out),
        "v01_preserved_file": str(V01_004),
        "v01_preserved_sha256": sha256(V01_004),
        "score": sc,
        "sources": [
            {
                "file": str(JADES_FIELD),
                "sha256": EXPECTED_INPUT_SHA256[JADES_FIELD],
                "id": "STScI-01HZ083EXXCJNE64ERAH2ER2FM",
                "credit": "NASA/ESA/CSA/STScI",
                "url": "https://science.nasa.gov/asset/webb/jades-gs-z14-0-pullout-nircam/",
                "role": "Wide JADES NIRCam deep field (dimmed background)",
            },
            {
                "file": str(JADES_CUTOUT),
                "sha256": EXPECTED_INPUT_SHA256[JADES_CUTOUT],
                "id": "STScI-01HZ08HBSZYHDA52NPPB1BP4SR",
                "credit": "NASA/ESA/CSA/STScI",
                "url": "https://science.nasa.gov/asset/webb/jades-gs-z14-0-pullout-nircam/",
                "role": "Native 220x220 JADES-GS-z14-0 cutout (64x64 patch magnified to 472px circular loupe; z=14.32, ~290-300 Myr after the Big Bang)",
            },
        ],
        "script_quotes": [
            "02_Video-Projects/004_JWST-Discoveries-That-Change-Everything/01_Script/jwst_script_master_v01.md line 123: 'Then Webb started sending back pictures of the first billion years — sometimes of light from only a few hundred million years after the beginning — and something felt… early.'",
            "02_Video-Projects/004_JWST-Discoveries-That-Change-Everything/01_Script/jwst_script_master_v01.md line 143: 'Some of the galaxies Webb confirmed are luminous when the universe was only about three hundred million years old.'",
            "02_Video-Projects/004_JWST-Discoveries-That-Change-Everything/01_Script/jwst_script_master_v01.md line 157: 'The point is: the early universe made light faster — or differently — than our old sketches suggested.'",
        ],
    }


def build_t054_compilation() -> dict:
    """T054 m09jUdwC5hk (Compilation): One dim glowing red dwarf in dark space, 10 TRILLION YEARS."""
    # Deep dying-cosmos background: rich dark midnight-indigo fading gently around the lone red dwarf
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = 925.0, 355.0
    r = np.hypot(xx - cx, yy - cy)

    # Keep background dark/moody (reads as near-black cosmic void at 168px) while holding
    # mean saturation >= 120 and near-black (L < 26) <= 26%.
    base = np.zeros((H, W, 3), dtype=np.float32)
    vig = np.exp(-(((xx - 660.0) / 880.0) ** 2 + ((yy - 360.0) / 560.0) ** 2))
    # Deep indigo-navy cosmos
    base[:, :, 0] = 10.0 + 8.0 * vig
    base[:, :, 1] = 16.0 + 12.0 * vig
    base[:, :, 2] = 42.0 + 26.0 * vig

    # Soft fading crimson-ember aura around the dim red dwarf
    aura1 = np.exp(-((r / 315.0) ** 2))
    aura2 = np.exp(-((r / 195.0) ** 2))
    base[:, :, 0] += 135.0 * aura1 + 95.0 * aura2
    base[:, :, 1] += 20.0 * aura1 + 24.0 * aura2
    base[:, :, 2] += 14.0 * aura1 - 16.0 * aura2

    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), mode="RGB")

    # Sparse fading distant stars (keep the frame uncluttered and solitary)
    rng = random.Random(488554)
    stars = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(stars)
    for _ in range(135):
        sx = rng.randint(18, W - 18)
        sy = rng.randint(18, H - 18)
        if math.hypot(sx - cx, sy - cy) < 255:
            continue
        if sx < 610 and 120 < sy < 590 and rng.random() < 0.72:
            continue
        val = rng.randint(60, 165)
        rad = 1 if rng.random() < 0.88 else 2
        sd.ellipse((sx - rad, sy - rad, sx + rad, sy + rad), fill=val)
    stars = stars.filter(ImageFilter.GaussianBlur(0.5))
    im = Image.composite(Image.new("RGB", (W, H), (225, 225, 245)), im, stars)

    # Real NASA/GSFC/SDO 304-A solar plate graded as a dim, cooling crimson red-dwarf proxy
    src = Image.open(SDO_SUN).convert("RGB")
    arr = np.asarray(src)
    ys, xs = np.where(arr[:, :, 0] > 45)
    # Pad generously so no outer prominence ever touches a rectangular crop edge
    pad = 48
    x_min = max(0, int(xs.min()) - pad)
    y_min = max(0, int(ys.min()) - pad)
    x_max = min(src.width, int(xs.max()) + 1 + pad)
    y_max = min(src.height, int(ys.max()) + 1 + pad)
    src_crop = src.crop((x_min, y_min, x_max, y_max))
    sa = np.asarray(src_crop, dtype=np.float32)
    lum = sa[:, :, 0] / 255.0
    sh, sw = lum.shape
    sy_g, sx_g = np.mgrid[0:sh, 0:sw].astype(np.float32)
    sr_n = np.hypot((sx_g - sw * 0.5) / (sw * 0.48), (sy_g - sh * 0.5) / (sh * 0.48))
    # Smooth radial edge taper eliminates any faint rectangular boundary artifact
    edge_taper = np.clip((1.02 - sr_n) / 0.14, 0.0, 1.0)
    alpha = np.clip((lum - 0.055) / 0.20, 0.0, 1.0) * edge_taper

    # Dimmer, cooler ember-red dwarf tone (clearly glowing, never an eclipse/black hole,
    # and distinct from REXYxuLOBoI's bright dual-star layout)
    star_rgb = np.stack(
        (
            np.clip((lum ** 0.56) * 238.0, 0, 255),
            np.clip((lum ** 1.85) * 62.0, 0, 255),
            np.clip((lum ** 2.10) * 28.0, 0, 255),
        ),
        axis=2,
    )
    # Subtle limb darkening so it feels spherical and fading
    limb = np.clip(1.0 - 0.30 * (sr_n ** 2.2), 0.55, 1.0)
    star_rgb = star_rgb * limb[..., None]

    star_im = Image.fromarray(np.clip(star_rgb, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")
    star_im.putalpha(Image.fromarray(np.clip(alpha * 255.0, 0, 255).astype(np.uint8)))

    diam = 480
    star_im = star_im.resize((diam, round(diam * src_crop.height / src_crop.width)), Image.Resampling.LANCZOS)
    px = int(round(cx - star_im.width / 2))
    py = int(round(cy - star_im.height / 2))

    # Warm crimson corona halo
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(star_im, (px, py))
    halo = Image.new("RGBA", (W, H), (225, 34, 24, 0))
    halo.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(24)).point(lambda v: int(v * 0.62)))
    im = Image.alpha_composite(im.convert("RGBA"), halo)
    im = Image.alpha_composite(im, layer).convert("RGB")

    text_meta = draw_left_edge_stack(
        im,
        [("10", WHITE, 146), ("TRILLION", YELLOW, 108), ("YEARS", WHITE, 128)],
        x_left=52,
        y_center=360,
        line_gap=14,
        stroke_w=11,
    )

    OUT_005.mkdir(parents=True, exist_ok=True)
    out = OUT_005 / "m09jUdwC5hk_B_v02.jpg"
    im.save(out, quality=94, subsampling=0, optimize=True)
    sc = score_thumb(out, "long")
    return {
        "ledger_id": "T054",
        "video": "m09jUdwC5hk",
        "film": "compilation_how_long_will_anything_in_space_last",
        "runtime": "47:38",
        "live_title_a": "How Long Will Anything in Space Last?",
        "round2_title_b": "How Long Will Saturn's Rings, the Moon and Stars Last?",
        "hook": "10 TRILLION YEARS",
        "yellow": "TRILLION",
        "layout": "left clear-edge stacked text + solitary dim crimson red dwarf glowing against deep dark cosmic space; Apollo 17 Earth inset and dark eclipse disc removed",
        "text_meta": text_meta,
        "file": str(out),
        "bytes": out.stat().st_size,
        "dimensions": [W, H],
        "sha256": sha256(out),
        "v01_preserved_file": str(V01_005),
        "v01_preserved_sha256": sha256(V01_005),
        "score": sc,
        "sources": [
            {
                "file": str(SDO_SUN),
                "sha256": EXPECTED_INPUT_SHA256[SDO_SUN],
                "id": "GSFC_20171208_Archive_e002069",
                "credit": "NASA/GSFC/SDO",
                "url": "https://images.nasa.gov/details/GSFC_20171208_Archive_e002069",
                "asset_url": "https://images-assets.nasa.gov/image/GSFC_20171208_Archive_e002069/GSFC_20171208_Archive_e002069~orig.jpg",
                "role": "Real SDO 304-Angstrom solar texture graded as an illustrative dim crimson red-dwarf proxy (NOT a resolved photograph of a red dwarf; same verified NASA plate and disclosure used in Chief-approved J3381).",
            }
        ],
        "script_quotes": [
            "00_Brand/Channel-Setup/audits/STANDALONE_SHORTS_TEST_2026-10/vo_compilation_v01/text/intro.txt line 9: 'That's this film. Five stories, one countdown. We start with the shortest clock in the sky, a few hundred million years, and end with the longest: the last starlight, about ten trillion years from now.'",
            "00_Brand/Channel-Setup/audits/STANDALONE_SHORTS_TEST_2026-10/vo_compilation_v01/text/closing.txt line 3: 'The Moon, a few centimetres a year. The rings, a few hundred million years. Galaxies merging in billions. And the last starlight, about ten trillion years from now.'",
            "00_Brand/Channel-Setup/audits/STANDALONE_SHORTS_TEST_2026-10/COMPILATION_SCRIPT_v01.md line 115: 'The smallest stars shine about ten trillion years' (005 / red-dwarf stellar-evolution lifetimes ~10 trillion years).",
        ],
    }


def build_t055_neutron() -> dict:
    """T055 Yk1tLh23rko (007 Neutron Star): Blazing blue-white neutron star + lensed starlight, 1 SUN, 20 KM."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = 895.0, 355.0
    r = np.hypot(xx - cx, yy - cy)

    # Deep indigo cosmic background with strong luminous blue-indigo halo around the neutron star
    base = np.zeros((H, W, 3), dtype=np.float32)
    vig = np.exp(-(((xx - 760.0) / 840.0) ** 2 + ((yy - 360.0) / 540.0) ** 2))
    base[:, :, 0] = 7.0 + 7.0 * vig
    base[:, :, 1] = 14.0 + 18.0 * vig
    base[:, :, 2] = 44.0 + 44.0 * vig

    halo_wide = np.exp(-((r / 320.0) ** 2))
    halo_mid = np.exp(-((r / 205.0) ** 2))
    base[:, :, 0] += 16.0 * halo_wide + 44.0 * halo_mid
    base[:, :, 1] += 66.0 * halo_wide + 112.0 * halo_mid
    base[:, :, 2] += 140.0 * halo_wide + 145.0 * halo_mid

    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), mode="RGB")

    # Background starfield + smooth anti-aliased gravitationally lensed starlight arcs (2x supersampled)
    rng = random.Random(488555)
    star_hi = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    sd = ImageDraw.Draw(star_hi)
    for _ in range(190):
        sx = rng.randint(15, W - 15)
        sy = rng.randint(15, H - 15)
        dist = math.hypot(sx - cx, sy - cy)
        if dist < 218:
            continue
        if sx < 575 and 140 < sy < 560 and rng.random() < 0.72:
            continue
        if dist < 390:
            # Smooth anti-aliased tangential lensing arc bent around (cx, cy)
            ang0 = math.atan2(sy - cy, sx - cx)
            span = math.radians(14.0 + 24.0 * (1.0 - (dist - 218.0) / 172.0))
            pts = []
            steps = 28
            for k in range(steps + 1):
                a = ang0 - span / 2 + span * (k / steps)
                pts.append(((cx + dist * math.cos(a)) * 2.0, (cy + dist * math.sin(a)) * 2.0))
            alpha_v = int(rng.randint(110, 210) * (1.0 - 0.35 * (dist - 218.0) / 172.0))
            sd.line(pts, fill=(196, 236, 255, alpha_v), width=4, joint="curve")
        else:
            val = rng.randint(90, 215)
            rad = 2 if rng.random() < 0.85 else 4
            sd.ellipse((sx * 2 - rad, sy * 2 - rad, sx * 2 + rad, sy * 2 + rad), fill=(205, 230, 255, val))
    star_overlay = star_hi.resize((W, H), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(0.45))
    im = Image.alpha_composite(im.convert("RGBA"), star_overlay).convert("RGB")

    # Screen-blend real 007 master t=292s Einstein gravitational lensing ring around the star
    ring_src = Image.open(NSTAR_RING).convert("RGB")
    rw, rh = ring_src.size
    rcrop = ring_src.crop((rw // 2 - rh // 2, 0, rw // 2 + rh // 2, rh)).resize((620, 620), Image.Resampling.LANCZOS)
    ra = np.asarray(rcrop, dtype=np.float32)
    # Remove dark background floor from ring frame, keep bright blue-white lensing rings
    ra_sig = np.clip((ra - 28.0) / 227.0, 0.0, 1.0)
    ry, rx = np.mgrid[0:620, 0:620].astype(np.float32)
    rr = np.hypot(rx - 310.0, ry - 310.0)
    ring_fade = np.clip(1.0 - np.maximum(0.0, (rr - 215.0) / 92.0), 0.0, 1.0)
    ra_sig = ra_sig * ring_fade[..., None]
    # Tint towards crisp electric blue-cyan starlight
    ring_boost = np.zeros_like(ra_sig)
    ring_boost[:, :, 0] = np.clip(ra_sig[:, :, 0] * 0.72, 0, 1)
    ring_boost[:, :, 1] = np.clip(ra_sig[:, :, 1] * 0.96, 0, 1)
    ring_boost[:, :, 2] = np.clip(ra_sig[:, :, 2] * 1.32, 0, 1)

    canvas = np.asarray(im, dtype=np.float32) / 255.0
    x_st, y_st = int(round(cx - 310)), int(round(cy - 310))
    # Safe bounds for paste/screen blend
    sx0, sy0 = max(0, x_st), max(0, y_st)
    sx1, sy1 = min(W, x_st + 620), min(H, y_st + 620)
    rx0, ry0 = sx0 - x_st, sy0 - y_st
    rx1, ry1 = rx0 + (sx1 - sx0), ry0 + (sy1 - sy0)
    sub_bg = canvas[sy0:sy1, sx0:sx1]
    sub_rg = ring_boost[ry0:ry1, rx0:rx1] * 0.85
    canvas[sy0:sy1, sx0:sx1] = 1.0 - (1.0 - sub_bg) * (1.0 - sub_rg)
    im = Image.fromarray(np.clip(canvas * 255.0, 0, 255).astype(np.uint8), mode="RGB")

    # Composite real 007 master t=166s blazing blue-white neutron star hero (fills ~45% of frame with halo)
    star_src = Image.open(NSTAR_CORE).convert("RGB")
    sw, sh = star_src.size
    # Frame t=166s has the star centred at (sw/2, sh/2); crop square around it
    side = int(sh * 0.96)
    scrop = star_src.crop((sw // 2 - side // 2, sh // 2 - side // 2, sw // 2 + side // 2, sh // 2 + side // 2))
    star_size = 490
    scrop = scrop.resize((star_size, star_size), Image.Resampling.LANCZOS)
    sa = np.asarray(scrop, dtype=np.float32)
    slum = (0.299 * sa[:, :, 0] + 0.587 * sa[:, :, 1] + 0.114 * sa[:, :, 2]) / 255.0
    # Smooth radial + luminance alpha so blazing corona merges seamlessly over the lensing rings
    ky, kx = np.mgrid[0:star_size, 0:star_size].astype(np.float32)
    kr = np.hypot(kx - star_size * 0.5, ky - star_size * 0.5)
    radial_fade = np.clip(1.0 - np.maximum(0.0, (kr - 170.0) / 72.0), 0.0, 1.0)
    s_alpha = np.clip((slum - 0.09) / 0.24, 0.0, 1.0) * radial_fade

    # Grade intensely blazing blue-white core with vivid cyan-electric rim
    graded = np.zeros_like(sa)
    graded[:, :, 0] = np.clip((slum ** 1.05) * 238.0 + sa[:, :, 0] * 0.16, 0, 255)
    graded[:, :, 1] = np.clip((slum ** 0.78) * 246.0 + sa[:, :, 1] * 0.12, 0, 255)
    graded[:, :, 2] = np.clip((slum ** 0.52) * 255.0 + 30.0 * s_alpha, 0, 255)
    star_rgba = Image.fromarray(graded.astype(np.uint8), mode="RGB").convert("RGBA")
    star_rgba.putalpha(Image.fromarray(np.clip(s_alpha * 255.0, 0, 255).astype(np.uint8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(star_rgba, (int(round(cx - star_size / 2)), int(round(cy - star_size / 2))))
    im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")

    text_meta = draw_left_edge_stack(
        im,
        [("1 SUN,", WHITE, 134), ("20 KM", YELLOW, 146)],
        x_left=52,
        y_center=360,
        line_gap=20,
        stroke_w=12,
    )

    OUT_007.mkdir(parents=True, exist_ok=True)
    out = OUT_007 / "Yk1tLh23rko_B_v02.jpg"
    im.save(out, quality=94, subsampling=0, optimize=True)
    sc = score_thumb(out, "long")
    return {
        "ledger_id": "T055",
        "video": "Yk1tLh23rko",
        "film": "007_What-Happens-To-Your-Body-Near-A-Neutron-Star",
        "runtime": "9:43",
        "live_title_a": "What Happens If You Get Near a Neutron Star or Pulsar?",
        "round2_title_b": "What Happens to Your Body Near a Neutron Star?",
        "hook": "1 SUN, 20 KM",
        "yellow": "20 KM",
        "layout": "left clear-edge stacked text + blazing blue-white neutron star with lensed starlight rings filling ~45% of frame over deep indigo space; Earth-beside-star diagram deleted",
        "text_meta": text_meta,
        "file": str(out),
        "bytes": out.stat().st_size,
        "dimensions": [W, H],
        "sha256": sha256(out),
        "v01_preserved_file": str(V01_007),
        "v01_preserved_sha256": sha256(V01_007),
        "score": sc,
        "sources": [
            {
                "file": str(NSTAR_CORE),
                "sha256": EXPECTED_INPUT_SHA256[NSTAR_CORE],
                "master": "/Volumes/data/mac-mini-archive/YouTube/orbit-with-ben/02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/09_Final-Export/neutron_star_STUDIO_OWNER.mp4",
                "timestamp_s": 166.0,
                "role": "Own 007 master frame t=166.0s: blazing blue-white neutron star core (no Orbit)",
            },
            {
                "file": str(NSTAR_RING),
                "sha256": EXPECTED_INPUT_SHA256[NSTAR_RING],
                "master": "/Volumes/data/mac-mini-archive/YouTube/orbit-with-ben/02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/09_Final-Export/neutron_star_STUDIO_OWNER.mp4",
                "timestamp_s": 292.0,
                "role": "Own 007 master frame t=292.0s: gravitational-lensing Einstein ring (no Orbit)",
            },
        ],
        "script_quotes": [
            "02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/01_Script/neutron_star_script_master_v01.md line 18: '[TEACH: A neutron star is the crushed core left after a massive star’s core collapses — typically about as massive as the Sun, squeezed into a ball only about twenty kilometres across]'",
            "02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/01_Script/neutron_star_script_master_v01.md line 7: 'Space itself would try to tear you into a line of atoms — and your eyes would see light bend into a ring before you could blink.'",
        ],
    }


def stamp_badge(tile: Image.Image, duration: str, font_size: int) -> Image.Image:
    im = tile.copy()
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT_PATH, font_size)
    bb = d.textbbox((0, 0), duration, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x = max(3, font_size // 3)
    pad_y = max(2, font_size // 5)
    x1, y1 = im.width - 4, im.height - 4
    x0, y0 = x1 - tw - 2 * pad_x, y1 - th - 2 * pad_y
    d.rectangle((x0, y0, x1, y1), fill=(12, 12, 14))
    d.text((x0 + pad_x - bb[0], y0 + pad_y - bb[1]), duration, font=font, fill=WHITE)
    return im


def make_phone_sheet(rows: list[dict], out_path: Path) -> dict:
    """Side-by-side Live A vs rejected v01 vs new v02 at 168x94 phone and 352x198 feed with actual runtimes."""
    sw, sh = 1520, 880
    sheet = Image.new("RGB", (sw, sh), (22, 22, 26))
    d = ImageDraw.Draw(sheet)
    header_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
    label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 13)
    d.text(
        (24, 14),
        "OWB J4885 Remedial v02 (8 Dec 2026) — Live A vs Rejected v01 vs New v02 (168x94 phone + 352x198 feed, actual runtimes)",
        font=header_font,
        fill=(235, 235, 240),
    )

    for idx, row in enumerate(rows):
        y = 52 + idx * 272
        live_im = Image.open(LIVE_THUMBS / f"{row['video']}.jpg").convert("RGB")
        v01_im = Image.open(row["v01_preserved_file"]).convert("RGB")
        v02_im = Image.open(row["file"]).convert("RGB")
        dur = row["runtime"]

        # 168x94 phone strip (Live A, v01, v02)
        for col, (lbl, im_src, col_txt) in enumerate(
            [("Live A 168px", live_im, (185, 190, 200)), ("v01 (FIX) 168px", v01_im, (215, 130, 120)), ("v02 NEW 168px", v02_im, YELLOW)]
        ):
            px = 24 + col * 184
            tile = stamp_badge(im_src.resize((168, 94), Image.Resampling.LANCZOS), dur, 10)
            sheet.paste(tile, (px, y))
            d.text((px, y + 100), lbl, font=label_font, fill=col_txt)

        # 352x198 feed comparison (Live A vs v02 NEW)
        a_feed = stamp_badge(live_im.resize((352, 198), Image.Resampling.LANCZOS), dur, 16)
        b_feed = stamp_badge(v02_im.resize((352, 198), Image.Resampling.LANCZOS), dur, 16)
        sheet.paste(a_feed, (596, y))
        sheet.paste(b_feed, (974, y))
        d.text((596, y + 204), f"Live A ({row['video']}, {dur})", font=label_font, fill=(195, 200, 210))
        sc = row["score"]
        d.text(
            (974, y + 204),
            f"{row['ledger_id']} v02: {row['hook']} | sat={sc['saturation']} blk={sc['near_black']*100:.1f}%",
            font=label_font,
            fill=YELLOW,
        )
        d.text(
            (24, y + 132),
            f"{row['ledger_id']} ({row['video']})\nLive A: {row['live_title_a']}\nR2 Title B: {row['round2_title_b']}",
            font=label_font,
            fill=(205, 210, 220),
        )

    sheet.save(out_path, quality=94)
    return {"file": str(out_path), "bytes": out_path.stat().st_size, "sha256": sha256(out_path)}


def main() -> None:
    verify_inputs()
    rows = [build_t053_jwst(), build_t054_compilation(), build_t055_neutron()]
    for r in rows:
        sc = r["score"]
        status = "PASS" if not sc["fails"] else f"FAIL ({sc['fails']})"
        print(f"{status}  {Path(r['file']).name}  sat={sc['saturation']}  blk={sc['near_black']*100:.1f}%  bytes={r['bytes']}  sha256={r['sha256'][:16]}...")

    # Individual official thumb_preview.py sheets + combined score sheet
    score_sheet_path = OUT_004 / "THUMB_PREVIEW_SCORE_SHEET_v02.jpg"
    subprocess.run(
        [
            sys.executable,
            str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"),
            "long",
            *[r["file"] for r in rows],
            "--out",
            str(score_sheet_path),
            "--score",
        ],
        check=True,
    )
    for r in rows:
        indiv = Path(r["file"]).with_name(f"{r['video']}_thumb_preview_v02.jpg")
        subprocess.run(
            [
                sys.executable,
                str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"),
                "long",
                r["file"],
                "--out",
                str(indiv),
                "--score",
            ],
            check=True,
        )
        r["thumb_preview_sheet"] = str(indiv)
        r["thumb_preview_sha256"] = sha256(indiv)

    phone_sheet = make_phone_sheet(rows, OUT_004 / "PHONE_SHEET_v02.jpg")
    score_sheet = {
        "file": str(score_sheet_path),
        "bytes": score_sheet_path.stat().st_size,
        "sha256": sha256(score_sheet_path),
    }

    manifest = {
        "job": "J4885",
        "remedial_for": "J4876",
        "panel_decision": "05_Analytics/tests/panels/owb-j4876-weekly-2026-12-05/DECISION.md",
        "chief_ruling": "jobs/reviews/J4876/REVIEW.md",
        "date": "2026-12-08",
        "spend_gbp": 0,
        "generation_credits": 0,
        "status": "proposed_v02_pending_independent_review_and_chief_exact_file_pass",
        "builder": "00_Brand/Channel-Setup/tools/build_weekly_thumbs_j4885_v02.py",
        "phone_sheet": phone_sheet,
        "score_sheet": score_sheet,
        "designs": rows,
    }
    nas_manifest = OUT_004 / "DESIGN_MANIFEST_v02.json"
    nas_manifest.write_text(json.dumps(manifest, indent=2) + "\n")
    repo_manifest = REPO / "05_Analytics/weekly_thumb_audit/OWB/2026-12-05_evidence/DESIGN_MANIFEST_v02.json"
    repo_manifest.write_text(json.dumps(manifest, indent=2) + "\n")
    print("Manifest written:", nas_manifest, "and", repo_manifest)


if __name__ == "__main__":
    main()
