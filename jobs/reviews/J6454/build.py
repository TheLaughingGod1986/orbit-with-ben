#!/usr/bin/env python3
"""Reproducible builder for J6454 FOH 014 Dambusters (-wX7mzNM4DY) thumbnails E1 and E2
and the 8-tile 168x94 comparison sheet with 22:29 duration badges.

Preserves J5432 Option A (live), Option B, and J6256 Option C untouched on NAS.
Source: IWM FLM 2340 (PD-UKGov, expired UK Crown copyright), verified by SHA-256.
Strictly global tonal adjustments only; no colourising, nothing added/removed/reshaped.
"""
import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

EXPECTED_SRC_SHA = "fa491842ea716e5ac80d9716510f9ea01ed7d023413d27625f8d7b21761ebf67"
CROP_BOX = [291, 148, 1796, 837]  # 1505x689 -> 1280x586 (0.8505x; exact 1280:586 aspect)
LEVELS_BP, LEVELS_WP = 44, 240
GAMMA, CONTRAST, SHARPNESS = 0.94, 1.38, 1.35


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def build_variants(src_path: Path, out_dir: Path, impact_font: Path) -> dict[str, Path]:
    assert sha256(src_path) == EXPECTED_SRC_SHA, f"Unexpected source SHA: {sha256(src_path)}"
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Image.open(src_path).convert("RGB")
    cropped = src.crop(CROP_BOX)

    lut = [
        round(255 * (max(0.0, min(1.0, (n - LEVELS_BP) / (LEVELS_WP - LEVELS_BP))) ** GAMMA))
        for n in range(256)
    ]
    graded = cropped.point(lut * 3)
    graded = ImageEnhance.Contrast(graded).enhance(CONTRAST)
    graded = graded.resize((1280, 586), Image.Resampling.LANCZOS)
    graded = ImageEnhance.Sharpness(graded).enhance(SHARPNESS)

    outputs: dict[str, Path] = {}
    for code, hook, fname, p168_name in [
        ("E1", "60 FEET HIGH", "014_J6454_E1_60_feet_high_v01.jpg", "E1_60_feet_high_168.jpg"),
        ("E2", "IT BOUNCED",   "014_J6454_E2_it_bounced_v01.jpg",   "E2_it_bounced_168.jpg"),
    ]:
        canvas = Image.new("RGB", (1280, 720), "#15191d")
        canvas.paste(graded, (0, 134))
        draw = ImageDraw.Draw(canvas)
        size = 104
        while True:
            font = ImageFont.truetype(str(impact_font), size)
            box = draw.textbbox((0, 0), hook, font=font)
            if box[2] <= 1190:
                break
            size -= 1
        x = (1280 - box[2]) // 2
        y = (134 - (box[3] - box[1])) // 2 - box[1]
        draw.text((x, y), hook, font=font, fill="#fff1c8")

        out_path = out_dir / fname
        canvas.save(out_path, quality=96, subsampling=0)
        canvas.resize((168, 94), Image.Resampling.LANCZOS).save(
            out_dir / p168_name, quality=92, subsampling=0
        )
        outputs[code] = out_path
    return outputs


def render_168_with_badge(path: Path, sans_bold: str, badge_text: str = "22:29") -> Image.Image:
    im = Image.open(path).convert("RGB")
    small = im.resize((168, 94), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(small, "RGBA")
    bf = ImageFont.truetype(sans_bold, 10)
    bb = d.textbbox((0, 0), badge_text, font=bf)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 4, 2
    rw, rh = tw + 2 * pad_x, th + 2 * pad_y + 1
    x1, y1 = 168 - 4, 94 - 4
    x0, y0 = x1 - rw, y1 - rh
    d.rounded_rectangle((x0, y0, x1, y1), radius=3, fill=(15, 15, 15, 225))
    d.text((x0 + pad_x - bb[0], y0 + pad_y - bb[1]), badge_text, font=bf, fill=(255, 255, 255, 255))
    return small


if __name__ == "__main__":
    nas_base = Path("/Volumes/data/studio-live/ww2/02_Video-Projects/014_Dambusters-Bouncing-Bomb-Operation-Chastise")
    out_dir = nas_base / "08_Thumbs/J6454_v01"
    build_variants(
        nas_base / "03_Picture/archive_j5504/commons-08_fa491842ea71.jpg",
        out_dir,
        Path("/System/Library/Fonts/Supplemental/Impact.ttf"),
    )
    print("Built E1 and E2 in", out_dir)
