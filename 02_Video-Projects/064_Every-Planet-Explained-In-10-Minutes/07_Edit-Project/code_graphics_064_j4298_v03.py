#!/usr/bin/env python3
"""J4298 (E2 Gate 3): re-render cut 135 r62 exploration timeline WITHOUT the black rectangular inset box.

Same layout, labels, seed and tint as code_graphics_064_j3022_v01.py r62_timeline. The only change: the
PIA02215 Neptune/Triton crescent is luminance-keyed (black space -> alpha 0) with a feathered edge, so the
crescents sit directly on the cosmic navy backdrop. Never upscaled past 1.0x. £0.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cg01", HERE / "code_graphics_064_j3022_v01.py")
cg = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(cg)

OUT_NAS = cg.OUT_NAS.parent / "J4298_code_graphics_v03"
NAME = "code_graphic_064_r62_solar_comparison_timeline_v03.mp4"


def keyed_inset(path: Path, max_w: int, max_h: int) -> Image.Image:
    im = Image.open(path).convert("RGB")
    s = min(max_w / im.width, max_h / im.height, 1.0)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.Resampling.LANCZOS)
    a = np.asarray(im, dtype=np.float32)
    luma = 0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]
    key = np.clip((luma - 30.0) / 45.0, 0.0, 1.0)
    key_im = Image.fromarray((key * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(1.5))
    key = np.asarray(key_im, dtype=np.float32) / 255.0
    h, w = key.shape
    ex = np.minimum(np.arange(w), np.arange(w)[::-1]).astype(np.float32)
    ey = np.minimum(np.arange(h), np.arange(h)[::-1]).astype(np.float32)
    edge = np.outer(np.clip(ey / 60.0, 0, 1), np.clip(ex / 60.0, 0, 1))
    alpha = (key * edge * 255).astype(np.uint8)
    out = im.convert("RGBA")
    out.putalpha(Image.fromarray(alpha, "L"))
    return out


def main() -> int:
    OUT_NAS.mkdir(parents=True, exist_ok=True)
    cg.OUT_NAS = OUT_NAS
    in_far = keyed_inset(cg.HARV_064 / "PIA02215.jpg", 640, 480)

    def r62_timeline(frame: Image.Image, t: float, dur: float):
        p = cg.ease(t, 0.3, 4.0)
        frame.alpha_composite(in_far, (110, 240))
        d = ImageDraw.Draw(frame)
        cg.pill(d, 110, 74, "EXPLORATION TIMELINE · 1610–2024", col=cg.GOLD, sz=48)
        events = [
            ("1610", "GALILEO · JUPITER"),
            ("1781", "HERSCHEL · URANUS"),
            ("1846", "LE VERRIER & GALLE"),
            ("1965", "COLOMBO · MERCURY"),
            ("1982", "VENERA 13 · VENUS"),
            ("1989", "VOYAGER 2 · NEPTUNE"),
            ("2015", "NEW HORIZONS · PLUTO"),
            ("2024", "INGENUITY · 72 FLIGHTS"),
        ]
        n_show = max(1, int(round(len(events) * p)))
        for idx, (yr, lbl) in enumerate(events[:n_show]):
            yy = 215 + idx * 82
            d.rounded_rectangle((820, yy, 1800, yy + 66), radius=10, fill=cg.NAVY_CARD, outline=cg.CYAN, width=2)
            d.text((845, yy + 14), yr, font=cg.fnt(34), fill=cg.GOLD)
            d.text((985, yy + 14), lbl, font=cg.fnt(34), fill=cg.WHITE)
        cg.draw_progress_bar(d, 8, 1.0, y=940)

    rec = cg.render_mp4(NAME, 8.00, 6427, (22, 40, 80), r62_timeline)
    rec["note"] = "J4298 v03: PIA02215 crescent luma-keyed + feathered onto navy; zero black inset box"
    (OUT_NAS / "CODE_GRAPHICS_J4298_v03.json").write_text(json.dumps([rec], indent=2) + "\n", encoding="utf-8")
    (HERE / "CODE_GRAPHICS_J4298_v03.json").write_text(json.dumps([rec], indent=2) + "\n", encoding="utf-8")
    print(f"OK {NAME} sha={rec['sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
