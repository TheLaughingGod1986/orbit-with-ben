#!/usr/bin/env python3
"""J4344: native 1080x1920 code graphics for 028 Short lift_headlights_14kms v02 (J4336 FIX F1/F2/F5).

No long-form crop, no gblur, no text. Lifted-navy sky with fine per-frame grain, real star glow
(Gaussian core + halo, computed per pixel), and zero sideways drift of the subject.

  g1_approach : Gliese 710 (orange K dwarf) high in frame, background stars streaming outward
                from it (we are moving toward it). Upper third only, so the centre band stays clear
                for the 14 KM / EVERY SECOND card.
  g2_dead_ahead: the same star, fixed in place, slowly growing; field stars hold still
                ("barely moves across your view but keeps getting closer").
  g3_headlights: a straight road at night to a soft horizon; one pair of headlights at the
                vanishing point that only grows, never slides left or right.

Usage: _graphics_028_headlights_v02.py <out_dir> <seconds>
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import numpy as np

W, H, FPS = 1080, 1920, 30
NAVY_TOP = np.array([28, 38, 70], np.float32)
NAVY_BOT = np.array([40, 52, 88], np.float32)
ORANGE = np.array([255, 178, 96], np.float32)
WARM = np.array([255, 236, 200], np.float32)

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def sky(top=NAVY_TOP, bot=NAVY_BOT) -> np.ndarray:
    k = (YY / (H - 1))[..., None]
    return top * (1 - k) + bot * k


def glow(img: np.ndarray, cx: float, cy: float, core: float, halo: float, color: np.ndarray, gain: float = 1.0) -> None:
    r2 = (XX - cx) ** 2 + (YY - cy) ** 2
    a = np.exp(-r2 / (2 * core * core)) + 0.35 * np.exp(-r2 / (2 * halo * halo))
    img += (a * gain)[..., None] * color


def splat(img: np.ndarray, xs: np.ndarray, ys: np.ndarray, br: np.ndarray, size: np.ndarray) -> None:
    """Tiny Gaussian dots, drawn in a small window each (sharp, no post blur)."""
    for x, y, b, s in zip(xs, ys, br, size):
        r = int(max(2, s * 3))
        x0, x1 = int(x) - r, int(x) + r + 1
        y0, y1 = int(y) - r, int(y) + r + 1
        if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H:
            continue
        x0c, x1c, y0c, y1c = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
        gx = XX[y0c:y1c, x0c:x1c] - x
        gy = YY[y0c:y1c, x0c:x1c] - y
        a = np.exp(-(gx * gx + gy * gy) / (2 * s * s)) * b
        img[y0c:y1c, x0c:x1c] += a[..., None] * np.array([235, 240, 255], np.float32)


def finish(img: np.ndarray, rng: np.random.Generator) -> bytes:
    img = img + rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)
    return np.clip(img, 0, 255).astype(np.uint8).tobytes()


def encoder(dest: Path) -> subprocess.Popen:
    return subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
        "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)


def g1_approach(dest: Path, secs: float) -> None:
    rng = np.random.default_rng(710)
    n = round(secs * FPS)
    cx, cy = 540.0, 430.0
    m = 420
    ang = rng.uniform(0, 2 * np.pi, m)
    r0 = rng.uniform(20, 1500, m)
    br = rng.uniform(0.25, 0.9, m)
    base = sky()
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        img = base.copy()
        r = r0 * np.exp(0.42 * t)  # outward stream: closing in
        xs, ys = cx + r * np.cos(ang), cy + r * np.sin(ang)
        size = 0.8 + 1.6 * np.clip(r / 1500, 0, 1)
        splat(img, xs, ys, br * np.clip(r / 120, 0.2, 1), size)
        g = 1.0 + 0.10 * t
        glow(img, cx, cy, 16 * g, 70 * g, ORANGE, 1.0)
        glow(img, cx, cy, 6 * g, 6 * g, WARM, 0.9)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g1 encode failed")


def g2_dead_ahead(dest: Path, secs: float) -> None:
    rng = np.random.default_rng(7102)
    n = round(secs * FPS)
    cx, cy = 540.0, 470.0
    m = 300
    xs, ys = rng.uniform(0, W, m), rng.uniform(0, H, m)
    br = rng.uniform(0.25, 0.85, m)
    size = rng.uniform(0.8, 1.8, m)
    tw = rng.uniform(0, 2 * np.pi, m)
    base = sky()
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        img = base.copy()
        splat(img, xs, ys, br * (0.85 + 0.15 * np.sin(tw + 5 * t)), size)
        g = 1.0 + 0.55 * (t / secs)
        glow(img, cx, cy, 18 * g, 90 * g, ORANGE, 1.0)
        glow(img, cx, cy, 7 * g, 7 * g, WARM, 0.9)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g2 encode failed")


def g3_headlights(dest: Path, secs: float) -> None:
    rng = np.random.default_rng(7103)
    n = round(secs * FPS)
    vx, vy = 540.0, 600.0  # vanishing point, above the 16:9 centre band
    base = sky(np.array([30, 40, 72], np.float32), np.array([40, 48, 76], np.float32))
    # Soft horizon: land below vy fades in over 90 px (no hard horizontal seam).
    land = np.clip((YY - vy) / 90.0, 0, 1)[..., None]
    base = base * (1 - land * 0.25) + land * np.array([38, 42, 56], np.float32) * 0.25
    # Road: a straight wedge to the vanishing point, edges softened by distance, not blur.
    depth = np.clip(YY - vy, 1, None)
    half = 0.78 * depth  # road half-width grows toward the viewer
    edge = np.abs(XX - vx) - half
    road = np.clip(-edge / (2 + depth * 0.02), 0, 1) * (YY > vy)
    base = base * (1 - road[..., None] * 0.35) + road[..., None] * np.array([54, 58, 72], np.float32) * 0.35
    # Centre dashes (static: no sideways move).
    dash = (np.abs(XX - vx) < 1.2 + depth * 0.012) & ((np.log(depth) * 6.0) % 2 < 1) & (YY > vy + 30)
    base[dash] = base[dash] * 0.4 + np.array([200, 196, 170], np.float32) * 0.6 * np.clip(depth[dash] / 900, 0.25, 1)[..., None]
    m = 160
    sx, sy = rng.uniform(0, W, m), rng.uniform(0, vy - 40, m)
    sbr, ssz = rng.uniform(0.2, 0.7, m), rng.uniform(0.8, 1.5, m)
    splat(base, sx, sy, sbr, ssz)
    p = encoder(dest)
    for i in range(n):
        t = i / FPS
        k = (t / secs) ** 1.4
        sep = 18 + 120 * k
        y = vy + 8 + 60 * k
        core = 4 + 16 * k
        img = base.copy()
        for side in (-1, 1):
            glow(img, vx + side * sep / 2, y, core, core * 4.5, WARM, 1.0)
        p.stdin.write(finish(img, rng))
    p.stdin.close()
    if p.wait():
        raise SystemExit("g3 encode failed")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 3.6
    out.mkdir(parents=True, exist_ok=True)
    g1_approach(out / "g1_approach.mp4", secs)
    g2_dead_ahead(out / "g2_dead_ahead.mp4", secs)
    g3_headlights(out / "g3_headlights.mp4", secs)
    print("graphics ok", out)
