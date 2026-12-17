"""J6108: v02 rebuild of OWB:020 Jupiter and OWB:019 Andromeda thumbnail Bs.
No AI generation, no paid spend. Pure NASA/JPL public-domain plates + in-house code graphics.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
W, H = 1280, 720
YELLOW = "#ffe600"
WHITE = "#ffffff"
STROKE_DARK = (6, 10, 24)


def draw_text_styled(
    im: Image.Image,
    s: str,
    xy: tuple[int, int],
    size: int,
    color: str = WHITE,
    stroke: int = 8,
    shadow_offset: tuple[int, int] = (0, 6),
) -> tuple[int, int, int, int]:
    """Draw heavy house font with drop shadow and crisp dark outline. Returns bbox."""
    font = ImageFont.truetype(FONT_PATH, size)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    bb0 = sd.textbbox((0, 0), s, font=font, stroke_width=stroke)
    tx, ty = xy[0] - bb0[0], xy[1] - bb0[1]
    sd.text(
        (tx + shadow_offset[0], ty + shadow_offset[1]),
        s,
        font=font,
        fill=(0, 0, 0, 220),
        stroke_width=stroke + 3,
        stroke_fill=(0, 0, 0, 210),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    base = im.convert("RGBA")
    base = Image.alpha_composite(base, shadow)
    d = ImageDraw.Draw(base)
    d.text((tx, ty), s, font=font, fill=color, stroke_width=stroke, stroke_fill=STROKE_DARK)
    im.paste(base.convert("RGB"))
    return d.textbbox((tx, ty), s, font=font, stroke_width=stroke)


def make_space_bg(seed: int, glow_xy: tuple[float, float], glow_rgb: tuple[float, float, float], glow_sig: tuple[float, float]) -> Image.Image:
    y, x = np.mgrid[:H, :W].astype(np.float32)
    g = np.exp(-(((x - glow_xy[0]) ** 2) / (2 * glow_sig[0] ** 2) + ((y - glow_xy[1]) ** 2) / (2 * glow_sig[1] ** 2)))
    vg = (y / H) * 0.45 + 0.55
    r = 10 + 7 * vg + g * glow_rgb[0]
    gr = 20 + 11 * vg + g * glow_rgb[1]
    b = 68 + 26 * vg + g * glow_rgb[2]
    arr = np.stack([r, gr, b], axis=-1).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(arr)
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    for _ in range(320):
        sx, sy = int(rng.integers(0, W)), int(rng.integers(0, H))
        br = int(rng.integers(110, 250))
        rad = 0 if rng.random() < 0.80 else 1
        tint = (br, br, min(255, int(br * 1.06))) if rng.random() < 0.72 else (min(255, int(br * 1.08)), br, int(br * 0.84))
        if rad == 0:
            d.point((sx, sy), fill=tint)
        else:
            d.ellipse((sx - 1, sy - 1, sx + 1, sy + 1), fill=tint)
    return im


def draw_galileo_probe_parachute(size: int = 300, angle_deg: float = 34.0) -> Image.Image:
    """Draw a high-contrast, unmistakable Galileo probe-under-parachute silhouette in-house.
    Positive angle_deg (counter-clockwise) tilts canopy upper-left and probe capsule lower-right,
    descending directly into Jupiter's cloud tops on the right.
    """
    S = size
    W2, H2 = S * 2, int(S * 2.45)
    cx = W2 // 2

    canopy_top = int(H2 * 0.08)
    canopy_bot = int(H2 * 0.35)
    canopy_rx = int(W2 * 0.41)
    canopy_ry = canopy_bot - canopy_top

    def draw_shape(draw_obj, fill_col, line_w, expand=0):
        pts = []
        n_arc = 52
        for i in range(n_arc + 1):
            t = math.pi * i / n_arc
            px = cx + (canopy_rx + expand) * math.cos(t)
            py = canopy_bot - (canopy_ry + expand) * math.sin(t)
            pts.append((px, py))
        n_gores = 5
        gore_pts = []
        for g in range(n_gores):
            x0 = cx - (canopy_rx + expand) + (2 * (canopy_rx + expand)) * g / n_gores
            x1 = cx - (canopy_rx + expand) + (2 * (canopy_rx + expand)) * (g + 1) / n_gores
            xm = 0.5 * (x0 + x1)
            gore_pts.append((x0, canopy_bot + expand * 0.4))
            gore_pts.append((xm, canopy_bot - int(H2 * 0.024) + expand * 0.3))
        gore_pts.append((cx + canopy_rx + expand, canopy_bot + expand * 0.4))
        pts.extend(gore_pts)
        draw_obj.polygon(pts, fill=fill_col)

        swivel_y = int(H2 * 0.66)
        for g in range(n_gores + 1):
            rx = cx - canopy_rx + (2 * canopy_rx) * g / n_gores
            draw_obj.line([(rx, canopy_bot - 4), (cx, swivel_y)], fill=fill_col, width=line_w)

        probe_top = int(H2 * 0.71)
        draw_obj.line([(cx, swivel_y), (cx, probe_top)], fill=fill_col, width=line_w + 4)
        draw_obj.line([(cx, swivel_y + 10), (cx - int(W2 * 0.09), probe_top + int(H2 * 0.04))], fill=fill_col, width=line_w)
        draw_obj.line([(cx, swivel_y + 10), (cx + int(W2 * 0.09), probe_top + int(H2 * 0.04))], fill=fill_col, width=line_w)

        r_flange = int(W2 * 0.175) + expand
        r_top = int(W2 * 0.105) + expand
        y_top = probe_top + int(H2 * 0.02) - expand
        y_flange = int(H2 * 0.80)
        y_nose = int(H2 * 0.90) + expand

        draw_obj.ellipse((cx - r_top, y_top, cx + r_top, y_flange + 10), fill=fill_col)
        draw_obj.rounded_rectangle(
            (cx - r_flange, y_flange - 14 - expand // 2, cx + r_flange, y_flange + 14 + expand // 2),
            radius=10,
            fill=fill_col,
        )
        cone = [
            (cx - int(r_flange * 0.90), y_flange + 8),
            (cx + int(r_flange * 0.90), y_flange + 8),
            (cx + int(r_flange * 0.42), y_nose),
            (cx - int(r_flange * 0.42), y_nose),
        ]
        draw_obj.polygon(cone, fill=fill_col)
        draw_obj.line([(cx + r_flange - 4, y_flange), (cx + r_flange + int(W2 * 0.065), y_flange - int(H2 * 0.02))], fill=fill_col, width=line_w + 2)
        draw_obj.line([(cx - r_flange + 4, y_flange), (cx - r_flange - int(W2 * 0.065), y_flange - int(H2 * 0.02))], fill=fill_col, width=line_w + 2)

    glow = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    draw_shape(ImageDraw.Draw(glow), (255, 224, 120, 190), line_w=24, expand=16)
    glow = glow.filter(ImageFilter.GaussianBlur(18))

    outline = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    draw_shape(ImageDraw.Draw(outline), (8, 12, 26, 255), line_w=28, expand=13)

    fill = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    draw_shape(ImageDraw.Draw(fill), (255, 251, 236, 255), line_w=11, expand=0)

    fd = ImageDraw.Draw(fill)
    for g in range(1, 5):
        rx = cx - canopy_rx + (2 * canopy_rx) * g / 5
        fd.line([(cx, canopy_top + 14), (rx, canopy_bot - 6)], fill=(26, 34, 58, 220), width=6)
    y_flange = int(H2 * 0.80)
    r_flange = int(W2 * 0.175)
    fd.line([(cx - r_flange + 10, y_flange), (cx + r_flange - 10, y_flange)], fill=(22, 28, 52, 235), width=8)

    comp = Image.alpha_composite(glow, outline)
    comp = Image.alpha_composite(comp, fill)
    comp = comp.rotate(angle_deg, expand=True, resample=Image.Resampling.BICUBIC)
    comp = comp.resize((comp.width // 2, comp.height // 2), Image.Resampling.LANCZOS)
    return comp


def build_jupiter(media: Path) -> Path:
    """Build 020 Jupiter v02 thumbnail from pure NASA/JPL/USGS PIA00343 + in-house Galileo probe silhouette."""
    bg = make_space_bg(seed=610820, glow_xy=(830, 345), glow_rgb=(68, 36, 12), glow_sig=(370, 345))

    raw = Image.open(media / "plates" / "PIA00343.jpg").convert("RGB")
    arr0 = np.asarray(raw)
    mask_raw = arr0.max(axis=2) > 22
    ys, xs = np.where(mask_raw)
    pad = 4
    crop = raw.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(raw.width, xs.max() + pad), min(raw.height, ys.max() + pad)))

    crop = crop.filter(ImageFilter.UnsharpMask(radius=2.0, percent=130, threshold=2))
    ca = np.asarray(crop).astype(np.float32) / 255.0
    ca = np.power(ca, 0.94)
    ca[:, :, 0] = np.clip(ca[:, :, 0] * 1.04, 0, 1)
    ca[:, :, 2] = np.clip(ca[:, :, 2] * 0.93, 0, 1)
    crop = Image.fromarray((ca * 255).astype(np.uint8))
    crop = ImageEnhance.Contrast(crop).enhance(1.14)
    crop = ImageEnhance.Color(crop).enhance(1.62)
    crop = ImageEnhance.Brightness(crop).enhance(0.98)

    # Whole Jupiter disk: 636x638 px (matches live A's bold visual size, +49% area vs v01, 100% unclipped!)
    target_w = 636
    target_h = int(round(crop.height * (target_w / crop.width)))
    planet = crop.resize((target_w, target_h), Image.Resampling.LANCZOS)

    pa = np.asarray(planet).astype(np.float32)
    yy, xx = np.mgrid[:target_h, :target_w].astype(np.float32)
    cy, cx = target_h / 2.0, target_w / 2.0
    rx, ry = target_w * 0.486, target_h * 0.486
    dist = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    alpha_geom = np.clip((1.012 - dist) * 40.0, 0.0, 1.0)
    alpha_luma = np.clip((pa.max(axis=2) - 8.0) / 18.0, 0.0, 1.0)
    alpha = (np.minimum(alpha_geom, np.maximum(alpha_luma, (dist < 0.96).astype(np.float32))) * 255).astype(np.uint8)
    pmask = Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.0))

    # Center at (820, 340): left=502, right=1138, top=21, bottom=659; 100% clear of 9:54 badge corner!
    px0 = 820 - target_w // 2
    py0 = 340 - target_h // 2

    rim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim)
    rd.ellipse((px0 - 14, py0 - 14, px0 + target_w + 14, py0 + target_h + 14), fill=(255, 145, 55, 130))
    rim = rim.filter(ImageFilter.GaussianBlur(24))
    base = Image.alpha_composite(bg.convert("RGBA"), rim)
    base.paste(planet, (px0, py0), pmask)

    # Probe-under-parachute descending right into Jupiter's cloud limb!
    probe = draw_galileo_probe_parachute(size=292, angle_deg=36.0)
    base.alpha_composite(probe, (238, 240))

    out_im = base.convert("RGB")

    # Headline: 3 words, 2 lines, top-left clear edge, completely off Jupiter!
    # Check Jupiter left edge at y=190: x = 820 - 318*sqrt(1-(150/319)^2) = 820 - 281 = 539
    bb1 = draw_text_styled(out_im, "GALILEO'S", (28, 30), size=84, color=YELLOW, stroke=8)
    bb2 = draw_text_styled(out_im, "LAST MINUTES", (28, 126), size=58, color=WHITE, stroke=7)
    print(f"Jupiter text bboxes: line1={bb1} line2={bb2} | Jupiter box=({px0},{py0},{px0+target_w},{py0+target_h})")

    out_path = media / "020_jupiter_B_J6108_v02.jpg"
    out_im.save(out_path, quality=95, subsampling=0)
    return out_path


def make_fractal_ridge(n_pts: int, seed: int, base_y: float, amplitude: float, valley_x: float = 640.0, valley_depth: float = 42.0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    xs = np.linspace(0, 1, n_pts)
    y = np.zeros(n_pts, dtype=np.float32)
    octaves = [(4, 0.50), (9, 0.28), (20, 0.14), (44, 0.06), (95, 0.025)]
    for freq, weight in octaves:
        ctrl_x = np.linspace(0, 1, freq + 1)
        ctrl_y = rng.uniform(-1.0, 1.0, freq + 1)
        vals = np.interp(xs, ctrl_x, ctrl_y)
        ridged = 1.0 - np.abs(vals)
        y += weight * (ridged ** 1.35)
    y = (y - y.min()) / max(1e-6, (y.max() - y.min()))
    profile = base_y - y * amplitude
    xs_px = np.linspace(0, W, n_pts)
    profile += valley_depth * np.exp(-((xs_px - valley_x) ** 2) / (2 * 340.0 ** 2))
    profile -= 46.0 * np.exp(-((xs_px - 110.0) ** 2) / (2 * 130.0 ** 2))
    profile -= 34.0 * np.exp(-((xs_px - 1160.0) ** 2) / (2 * 150.0 ** 2))
    return profile


def build_andromeda(media: Path) -> Path:
    """Build 019 Andromeda v02: Earth night-sky horizon + HUGE Spitzer PIA26276 Andromeda + NIGHT SKY REWRITES."""
    y, x = np.mgrid[:H, :W].astype(np.float32)
    t_sky = y / H

    # Deep rich twilight-cobalt night sky (luma lifted cleanly above 26 everywhere in sky -> low near-black!)
    horizon_glow = np.exp(-((y - 595.0) ** 2) / (2 * 95.0 ** 2))
    center_warmth = np.exp(-((x - 640.0) ** 2) / (2 * 560.0 ** 2))
    r = 12 + 18 * (t_sky ** 2.1) + 70 * horizon_glow * center_warmth
    g = 28 + 38 * (t_sky ** 1.55) + 86 * horizon_glow * (0.55 + 0.45 * center_warmth)
    b = 84 + 58 * (t_sky ** 1.15) + 92 * horizon_glow
    sky_arr = np.stack([r, g, b], axis=-1).clip(0, 255).astype(np.uint8)
    sky = Image.fromarray(sky_arr)

    d = ImageDraw.Draw(sky)
    rng = np.random.default_rng(610819)
    for _ in range(560):
        sx, sy = int(rng.integers(0, W)), int(rng.integers(0, int(H * 0.86)))
        br = int(rng.integers(105, 255))
        if rng.random() < 0.82:
            d.point((sx, sy), fill=(br, br, min(255, int(br * 1.08))))
        else:
            d.ellipse((sx - 1, sy - 1, sx + 1, sy + 1), fill=(min(255, int(br * 1.06)), br, int(br * 0.88)))

    # Pure NASA/JPL-Caltech PIA26276 Spitzer Andromeda (4038x1743, NOT PIA15416!)
    Image.MAX_IMAGE_PIXELS = None
    gal = Image.open(media / "plates" / "PIA26276.jpg").convert("RGB")
    gw, gh = gal.size
    # Tight horizontal & vertical crop on the main spiral disk so it scales MASSIVELY across the sky!
    gal = gal.crop((int(gw * 0.21), int(gh * 0.22), int(gw * 0.79), int(gh * 0.88)))

    # Warm gold-amber + icy cyan grade, clean pedestal removal
    ga0 = np.asarray(gal).astype(np.float32)
    ga0 = np.clip((ga0 - 20.0) * (255.0 / 235.0), 0.0, 255.0)
    red_excess = np.clip(ga0[:, :, 0] - ga0[:, :, 1], 0.0, 255.0)
    ga0[:, :, 1] = np.clip(ga0[:, :, 1] + 0.38 * red_excess, 0.0, 255.0)
    ga0[:, :, 0] = np.clip(ga0[:, :, 0] * 1.08, 0, 255.0)
    ga0[:, :, 2] = np.clip(ga0[:, :, 2] * 1.06, 0, 255.0)
    gal = Image.fromarray(ga0.astype(np.uint8))
    gal = ImageEnhance.Contrast(gal).enhance(1.24)
    gal = ImageEnhance.Color(gal).enhance(1.40)
    gal = ImageEnhance.Brightness(gal).enhance(1.16)

    # Smooth elliptical feather BEFORE rotation so zero curved/rectangular halo edge ever appears!
    ga_pre = np.asarray(gal).astype(np.float32)
    py, px = np.mgrid[:gal.height, :gal.width].astype(np.float32)
    ed = np.sqrt(((px - gal.width * 0.50) / (gal.width * 0.485)) ** 2 + ((py - gal.height * 0.53) / (gal.height * 0.42)) ** 2)
    feather = np.clip((1.0 - ed) / 0.38, 0.0, 1.0)
    feather = feather * feather * (3.0 - 2.0 * feather)
    gal = Image.fromarray((ga_pre * feather[:, :, None]).clip(0, 255).astype(np.uint8))

    # Rotate dramatically across the sky (16 deg) and scale HUGE across the night sky!
    gal = gal.rotate(16, expand=True, resample=Image.Resampling.BICUBIC, fillcolor=(0, 0, 0))
    gal = gal.resize((1140, int(round(gal.height * (1140 / gal.width)))), Image.Resampling.LANCZOS)

    ga = np.asarray(gal).astype(np.float32)
    canvas = np.asarray(sky).astype(np.float32)
    gx0 = (W - gal.width) // 2 + 12
    gy0 = 36  # galaxy center sits at y ~ 365, towering hugely above the mountains & cleanly clear of top text!
    y1, y2 = max(0, gy0), min(H, gy0 + gal.height)
    x1, x2 = max(0, gx0), min(W, gx0 + gal.width)
    sub_bg = canvas[y1:y2, x1:x2]
    sub_fg = ga[y1 - gy0 : y2 - gy0, x1 - gx0 : x2 - gx0]
    blended = 255.0 - ((255.0 - sub_bg) * (255.0 - sub_fg) / 255.0)
    canvas[y1:y2, x1:x2] = blended.clip(0, 255)
    out_im = Image.fromarray(canvas.astype(np.uint8)).convert("RGBA")

    # Natural multi-layer silhouetted Earth mountain horizon + pine treeline
    xs_h = np.linspace(0, W, W + 1)
    far_y = make_fractal_ridge(len(xs_h), seed=1901, base_y=608.0, amplitude=84.0, valley_x=640.0, valley_depth=36.0)
    far_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(far_layer)
    fd.polygon([(float(xx), float(yy)) for xx, yy in zip(xs_h, far_y)] + [(W, H), (0, H)], fill=(28, 46, 86, 228))
    far_layer = far_layer.filter(ImageFilter.GaussianBlur(2.0))
    out_im = Image.alpha_composite(out_im, far_layer)

    near_y = make_fractal_ridge(len(xs_h), seed=1907, base_y=654.0, amplitude=74.0, valley_x=650.0, valley_depth=46.0)
    near_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    nd = ImageDraw.Draw(near_layer)
    sil_col = (18, 28, 50, 255)  # deep night-navy silhouette (luma ~28 -> keeps near-black comfortably low!)
    nd.polygon([(float(xx), float(yy)) for xx, yy in zip(xs_h, near_y)] + [(W, H), (0, H)], fill=sil_col)

    rng_t = np.random.default_rng(1919)
    for tx in list(range(16, 420, 11)) + list(range(920, 1265, 13)):
        if rng_t.random() < 0.25:
            continue
        ty = float(near_y[min(W, tx)])
        th_tree = float(rng_t.uniform(18, 42))
        tw_tree = th_tree * 0.26
        nd.polygon([(tx, ty - th_tree), (tx - tw_tree, ty + 6), (tx + tw_tree, ty + 6)], fill=sil_col)
        nd.polygon([(tx, ty - th_tree * 0.72), (tx - tw_tree * 1.15, ty + 6), (tx + tw_tree * 1.15, ty + 6)], fill=sil_col)

    out_im = Image.alpha_composite(out_im, near_layer).convert("RGB")

    # Top band headline: 3 words, single bold top band ABOVE Andromeda, yellow hook word REWRITES!
    font_size = 86
    f = ImageFont.truetype(FONT_PATH, font_size)
    tmp_d = ImageDraw.Draw(out_im)
    w_left = tmp_d.textlength("NIGHT SKY ", font=f)
    w_right = tmp_d.textlength("REWRITES", font=f)
    total_w = w_left + w_right
    x0 = int((W - total_w) // 2)
    bb_a = draw_text_styled(out_im, "NIGHT SKY", (x0, 22), size=font_size, color=WHITE, stroke=8)
    bb_b = draw_text_styled(out_im, "REWRITES", (int(x0 + w_left), 22), size=font_size, color=YELLOW, stroke=8)
    print(f"Andromeda text bboxes: left={bb_a} right={bb_b} | galaxy size={gal.size} pos=({gx0},{gy0})")

    out_path = media / "019_andromeda_B_J6108_v02.jpg"
    out_im.save(out_path, quality=95, subsampling=0)
    return out_path


def make_168_sheets(media: Path, v01_jup: Path, v01_and: Path, v02_jup: Path, v02_and: Path) -> tuple[Path, Path]:
    rows = [
        ("020 Jupiter (-jmMROGoZCM)", "9:54", media / "-jmMROGoZCM_live.jpg", v01_jup, v02_jup),
        ("019 Andromeda (ojk-dfOpAmw)", "10:21", media / "ojk-dfOpAmw_live.jpg", v01_and, v02_and),
    ]
    tw, th = 168, 94
    gap_x, gap_y = 14, 34
    pad_l, pad_t = 14, 28
    sw = pad_l * 2 + tw * 3 + gap_x * 2
    sh = pad_t + th * 2 + gap_y + 18
    sheet = Image.new("RGB", (sw, sh), (237, 240, 246))
    d = ImageDraw.Draw(sheet)
    try:
        f_lbl = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 11)
        f_bdg = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 10)
    except Exception:
        f_lbl = ImageFont.load_default()
        f_bdg = ImageFont.load_default()

    col_names = ["FRESH LIVE A", "REJECTED v01", "NEW v02"]
    for r_idx, (title, dur, p_a, p_v1, p_v2) in enumerate(rows):
        y = pad_t + r_idx * (th + gap_y)
        d.text((pad_l, y - 22), title, font=f_lbl, fill=(25, 30, 42))
        for c_idx, p in enumerate((p_a, p_v1, p_v2)):
            x = pad_l + c_idx * (tw + gap_x)
            tile = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            td = ImageDraw.Draw(tile, "RGBA")
            bb = td.textbbox((0, 0), dur, font=f_bdg)
            bw = (bb[2] - bb[0]) + 8
            bh = (bb[3] - bb[1]) + 5
            bx2, by2 = tw - 4, th - 4
            bx1, by1 = bx2 - bw, by2 - bh
            td.rounded_rectangle((bx1, by1, bx2, by2), radius=3, fill=(0, 0, 0, 215))
            td.text((bx1 + 4 - bb[0], by1 + 2 - bb[1]), dur, font=f_bdg, fill=(255, 255, 255, 255))
            sheet.paste(tile, (x, y))
            d.text((x, y - 11), col_names[c_idx], font=f_bdg, fill=(65, 72, 88))

    out_1x = media / "comparison_168_badge.png"
    out_3x = media / "comparison_168_badge_x3.png"
    sheet.save(out_1x)
    sheet.resize((sheet.width * 3, sheet.height * 3), Image.Resampling.NEAREST).save(out_3x)
    return out_1x, out_3x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--media-root", type=Path, default=Path("/Volumes/MiniWork/scratch/J6108-media"))
    args = ap.parse_args()
    media = args.media_root
    jup = build_jupiter(media)
    and_ = build_andromeda(media)
    v01_jup = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/020_What-Would-You-See-If-You-Fell-Into-Jupiter/08_Thumbnails/repackage_2026-12/J5818_v01/020_jupiter_B_J5818_v01.jpg")
    v01_and = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/019_Andromeda-Milky-Way-Collision/08_Thumbnails/repackage_2026-12/J5818_v01/019_andromeda_B_J5818_v01.jpg")
    s1, s3 = make_168_sheets(media, v01_jup, v01_and, jup, and_)
    print("Built:", jup, and_, s1, s3)


if __name__ == "__main__":
    main()
