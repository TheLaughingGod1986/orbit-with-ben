#!/usr/bin/env python3
"""J6424 — OWB weekly Test & Compare B thumbnails (19 December 2026).

Step-4 shortlist (05_Analytics/weekly_thumb_audit/OWB/2026-12-19.md): style FAIL, no running test.
  1. rVqgtkBV3jc (024 Near Light Speed): live A `YOU: 1 YEAR / EARTH: 7 YEARS` is six tokens (§2.B.2).
     B: same ship picture, old two-line text painted out row by row; one line `EARTH AGES 7X` (yellow 7X).
  2. Mo93x0fxB1Q (001 Fermi Paradox): live A is 42% near-black with the vague one-word `SILENCE`.
     B: same night-sky + watcher picture, `SILENCE` painted out, picture lifted above the near-black gate;
     hook names the object in 3 words: `NO ALIENS. / WHY?` (yellow ALIENS; v01 `WHERE ARE THE ALIENS?` was 4 words, set aside), top-left, off the watcher.
  3. 3xrxdmaOwJI: carried over unchanged from J5630 v01 (`INSIDE A BLACK HOLE`, never armed).

Competitor patterns used (PATTERNS.md): (a) the hook names the object; (b) one big number.
Plates are the live A pictures only (no generation, GBP0). Outputs go to each film's NAS folder
08_Thumbnails/repackage_2026-12/J6424_v01/; set J6424_OUT=<dir> for a trial render elsewhere.
Reuses the J5630 builder's text and scrim helpers.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_weekly_thumbs_j5630 import H, NAS, W, text_line  # noqa: E402
from thumb_preview import score as score_thumb  # noqa: E402

LIVE = Path(os.environ.get("J6424_LIVE", "/Users/benjaminoats/_desk/J6424/thumbs"))
TARGETS = {
    "rVqgtkBV3jc": ("024_What-Happens-If-You-Travel-Near-Light-Speed", "024_lightspeed_B_v01_EARTH-AGES-7X"),
    "Mo93x0fxB1Q": ("001_Will-We-Ever-Meet-Aliens", "001_fermi_B_v02_NO-ALIENS-WHY"),
}


def out_dir(film: str) -> Path:
    d = Path(os.environ["J6424_OUT"]) if os.environ.get("J6424_OUT") else NAS / film / "08_Thumbnails/repackage_2026-12/J6424_v01"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _relax(p: np.ndarray, mask: np.ndarray, iters: int) -> np.ndarray:
    for _ in range(iters):
        avg = 0.25 * (np.roll(p, 1, 0) + np.roll(p, -1, 0) + np.roll(p, 1, 1) + np.roll(p, -1, 1))
        p = np.where(mask[..., None], avg, p)
    return p


def diffuse_fill(a: np.ndarray, box: tuple[int, int, int, int]) -> np.ndarray:
    """Coarse-to-fine harmonic fill of box from its surroundings (no seam, no flat patch), then grain."""
    x0, y0, x1, y1 = box
    m = 40
    X0, Y0, X1, Y1 = x0 - m, y0 - m, x1 + m, y1 + m
    p = a[Y0:Y1, X0:X1].copy()
    mask = np.zeros(p.shape[:2], bool)
    mask[m:-m, m:-m] = True
    est = None
    for f in (16, 4, 1):
        h, w = p.shape[0] // f, p.shape[1] // f
        small = np.asarray(Image.fromarray(p.clip(0, 255).astype(np.uint8)).resize((w, h), Image.BOX), np.float32)
        mk = np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).resize((w, h), Image.NEAREST)) > 0
        if est is not None:
            init = np.asarray(Image.fromarray(est.clip(0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR), np.float32)
            small = np.where(mk[..., None], init, small)
        est = _relax(small, mk, 300)
    # Texture: high-pass detail (stars, haze lines) from the same-size sky patch 150 px above.
    src = a[Y0 - 150:Y1 - 150, X0:X1]
    blur = np.asarray(Image.fromarray(src.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)), np.float32)
    detail = src - blur
    feather = np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(8)), np.float32)[..., None] / 255
    out = a.copy()
    out[Y0:Y1, X0:X1] = np.where(mask[..., None], est, a[Y0:Y1, X0:X1]) + detail * feather
    return out


def stars(im: Image.Image, box, n: int, seed: int) -> None:
    rng = random.Random(seed)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.randrange(x0, x1), rng.randrange(y0, y1)
        v = rng.randrange(140, 240)
        r = rng.choice((0, 0, 0, 1))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 20)))


def build_lightspeed(src: Image.Image):
    a = np.asarray(src, dtype=np.float32)
    box = (60, 0, 1220, 250)
    # Row by row: blend the medians just left and right of the old text, then smooth vertically.
    left = np.median(a[:, 20:56], axis=1)
    right = np.median(a[:, 1224:1270], axis=1)
    t = (np.arange(box[2] - box[0]) / (box[2] - box[0] - 1))[None, :, None]
    fill = left[:box[3], None, :] * (1 - t) + right[:box[3], None, :] * t
    out = a.copy()
    out[:box[3], box[0]:box[2]] = fill
    # Feather the bottom edge into the live picture over 40 px.
    for i, y in enumerate(range(box[3], box[3] + 40)):
        w = 1 - (i + 1) / 41
        out[y, box[0]:box[2]] = out[box[3] - 1, box[0]:box[2]] * w + a[y, box[0]:box[2]] * (1 - w)
    im = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    stars(im, (box[0], 0, box[2], box[3]), 90, 6424)
    im = ImageEnhance.Color(im).enhance(1.15)
    b = text_line(im, ["EARTH", "AGES", "7X"], {"7X"}, 118, 50)
    return im, {"hook": "EARTH AGES 7X", "yellow": "7X", "plate": "live A ship picture, old text rows 0-250 repainted", "text_boxes": [b]}


def build_fermi(src: Image.Image):
    a = np.asarray(src, dtype=np.float32)
    box = (370, 315, 890, 440)  # old SILENCE + stroke/shadow
    a = diffuse_fill(a, box)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    # Lift shadows above the near-black gate (luma<26 >30% fails), keep the sky's colour.
    arr = np.asarray(im, dtype=np.float32) / 255.0
    arr = arr ** 0.72
    im = Image.fromarray((arr * 255).clip(0, 255).astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(1.35)
    b1 = text_line(im, ["NO", "ALIENS."], {"ALIENS."}, 112, 40, x=44, max_w=760)
    b2 = text_line(im, ["WHY?"], set(), 112, 190, x=44, max_w=760)
    return im, {"hook": "NO ALIENS. WHY?", "yellow": "ALIENS.", "plate": "live A picture, SILENCE painted out, gamma 0.72 lift", "text_boxes": [b1, b2]}


def main() -> int:
    report = {}
    for vid, (film, stem) in TARGETS.items():
        src = Image.open(LIVE / f"{vid}.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
        im, meta = (build_lightspeed if vid == "rVqgtkBV3jc" else build_fermi)(src)
        p = out_dir(film) / f"{stem}_{vid}.jpg"
        q = 92
        while True:
            im.save(p, "JPEG", quality=q, optimize=True)
            if p.stat().st_size < 2_000_000 or q <= 70:
                break
            q -= 4
        meta.update({"video": vid, "file": str(p), "bytes": p.stat().st_size, "size": list(im.size),
                     "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "score": score_thumb(p, "long"),
                     "badge_clear": all(b[2] < W - 150 or b[3] < H - 70 for b in meta["text_boxes"])})
        report[vid] = meta
        print(vid, p.name, meta["bytes"], meta["score"])
    Path(os.environ.get("J6424_REPORT", "/Users/benjaminoats/_desk/J6424/bs_v01.json")).write_text(json.dumps(report, indent=1, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
