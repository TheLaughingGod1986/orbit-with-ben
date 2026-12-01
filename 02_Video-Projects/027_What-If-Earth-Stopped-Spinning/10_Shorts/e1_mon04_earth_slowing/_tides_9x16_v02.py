#!/usr/bin/env python3
"""J4324: the long film's `tides` code graphic at 1080x1920 for the E1 Short, v02 (J4316 Chief FIX F2).

v01 drew the Moon as a flat grey disc over a sparse, banded navy bed (picture_qa/polish_gate `low detail`, gate_shorts_open
`12-13s (mirror)`). v02 keeps 027's code_graphics.py untouched and swaps in:
  * the real Apollo 11 Moon (as11-44-6667.jpg, NASA PD), cropped to the disc, circular alpha mask, anti-aliased limb and a
    soft limb shade;
  * a lifted-navy explainer bed: fine 0.5-unit grid, dense multi-size starfield and static grain (no concentric bands).
Usage: _tides_9x16_v02.py <out_dir> <moon_jpg> [seconds]
"""
import importlib.util, math, sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse
from PIL import Image

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cg", HERE.parents[1] / "07_Edit-Project/code_graphics.py")
cg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)
cg.W, cg.H = 1080, 1920
XR, YR = 4.5, 8.0
_BED = None


def bed():
    """Lifted navy, linear (not radial) gradient so no concentric bands; grid + stars + grain for edge detail."""
    global _BED
    if _BED is None:
        H, W = cg.H, cg.W
        rng = np.random.default_rng(4324)
        yy, xx = np.mgrid[0:H, 0:W]
        t = (yy / H * 0.7 + xx / W * 0.3)[..., None]
        c0, c1 = np.array([0x22, 0x3a, 0x66]) / 255, np.array([0x16, 0x28, 0x4a]) / 255
        img = c0 + (c1 - c0) * t
        img = img + rng.normal(0, 0.018, (H, W, 1))                        # static grain (breaks banding)
        step = W / (2 * XR) * 0.5                                           # grid every 0.5 units
        # Dashed, faint grid (v02 first render: solid full-height lines read as split-panel seams in polish_gate).
        dash = 14
        gx = (np.abs(((xx + step / 2) % step) - step / 2) < 0.8) & ((yy // dash) % 2 == 0)
        gy = (np.abs(((yy - H / 2 + step / 2) % step) - step / 2) < 0.8) & ((xx // dash) % 2 == 0)
        img[gx | gy] += np.array([0.025, 0.035, 0.05])
        for n, lo, hi, sz in ((5000, 0.10, 0.35, 1), (5000, 0.25, 0.60, 2), (900, 0.45, 0.85, 3)):  # dense: edge detail >= the photo rows
            ys, xs = rng.integers(0, H - sz, n), rng.integers(0, W - sz, n)
            v = rng.uniform(lo, hi, n)[:, None]
            for dy in range(sz):
                for dx in range(sz):
                    img[ys + dy, xs + dx] += v * (0.6 if (dy, dx) != (sz // 2, sz // 2) and sz > 1 else 1.0)
        _BED = np.clip(img, 0, 1)
    return _BED


def moon_rgba(src, px):
    im = Image.open(src).convert("RGB")
    a = np.asarray(im.convert("L"), dtype=np.float32)
    ys, xs = np.where(a > 40)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2
    im = im.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))).resize((px, px), Image.LANCZOS)
    rgb = np.asarray(im, dtype=np.float32) / 255
    yy, xx = np.mgrid[0:px, 0:px]
    d = np.hypot(xx - (px - 1) / 2, yy - (px - 1) / 2) / (px / 2)
    alpha = np.clip((1.0 - d) * px / 2.5, 0, 1)                           # ~1 px anti-aliased limb
    shade = 1.0 - 0.35 * np.clip((d - 0.75) / 0.25, 0, 1) ** 1.5           # soft limb darkening
    rgb = rgb * shade[..., None]
    return np.dstack([np.clip(rgb, 0, 1), alpha])


MOON_R = 0.7


def canvas():
    fig = plt.figure(figsize=(cg.W / cg.DPI, cg.H / cg.DPI), dpi=cg.DPI, facecolor=cg.BG)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=cg.BG)
    ax.imshow(bed(), extent=(-XR, XR, -YR, YR), zorder=0, interpolation="nearest")
    ax.set_xlim(-XR, XR); ax.set_ylim(-YR, YR); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def render_tides(out, seconds, moon):
    """Same motion as code_graphics.render_tides (centred, no label); the Moon is the real Apollo 11 photo."""
    n, frames = cg.frames_for(seconds, False)
    for i in frames:
        u = i / max(1, n - 1)
        th = 2 * math.pi * u * 1.5
        fig, ax = canvas()
        rm = 3.15 + 0.55 * cg.ease(u)
        ax.add_patch(Circle((0, 0), rm, fill=False, ec=cg.DIM, lw=1.5, alpha=0.45))
        bulge = math.degrees(th) + 18
        ax.add_patch(Ellipse((0, 0), 5.4, 4.5, angle=bulge, color=cg.SEA, alpha=0.45, zorder=3))
        cg.globe(ax, 0, 0, 2.1, i / cg.FPS * 1.2)
        mx, my = rm * math.cos(th), rm * math.sin(th)
        ax.imshow(moon, extent=(mx - MOON_R, mx + MOON_R, my - MOON_R, my + MOON_R), zorder=6, interpolation="bilinear")
        cg.save(fig, out, i, False)
    cg.finish(out, False)


if __name__ == "__main__":
    out, src = sys.argv[1], sys.argv[2]
    secs = float(sys.argv[3]) if len(sys.argv) > 3 else 20.0
    px = int(round(2 * MOON_R * cg.H / (2 * YR)))
    render_tides(str(Path(out) / "tides_9x16"), secs, moon_rgba(src, px * 2))
