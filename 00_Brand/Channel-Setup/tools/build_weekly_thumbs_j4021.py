#!/usr/bin/env python3
"""J4021 weekly OWB thumbnail audit (28 Nov 2026) — build 3 new Test & Compare B drafts:
1. VBaYRPp85Sw (023 What Happened to Venus?): 'VENUS LOST WATER' (yellow WATER)
   Plates: NASA/JPL Magellan PIA00104 (Venus global view) + NASA Apollo 17 as17-148-22727 (Earth).
2. 55AEQwvs36g (021 How Long Do Saturn's Rings Have Left?): "SATURN'S RING RAIN" (yellow RAIN)
   Plates: NASA/JPL-Caltech/SSI Cassini PIA14943 (Saturn + rings) + NASA Apollo 17 as17-148-22727 (Earth).
3. h8HGfyShEHI (022 Is the Sun Getting Brighter?): 'SUN RUNS LOW' (yellow LOW)
   Plates: NASA/GSFC/SDO GSFC_20171208_Archive_e002069 (Full-disk Sun AIA 304 A) + NASA Apollo 17 as17-148-22727 (Earth).

House rules (THUMBNAIL_AND_TITLE_RULES.md §§2, 2.A, 2.B):
- 1280x720 RGB JPEG, < 2 MB
- 2-3 words in a clean top band, off the subject, one yellow hook word, white rest, heavy black stroke
- Mean HSV saturation >= 100 (target 120+), near-black <= 30%
- Scale/story reference (Earth) present and clear of bottom-right duration badge
- No Orbit on long thumbs; zero generation spend; does not touch YouTube Studio.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
SYS_TOOLS = ROOT / "00_Brand/Channel-Setup/tools"
sys.path.insert(0, str(SYS_TOOLS))
from thumb_preview import score as score_thumb  # noqa: E402

DESK = Path("/Users/ben/_desk/j4021")
PLATES = DESK / "plates"
LIVE = DESK / "live"
OUT = DESK / "designs"
EARTH_SRC = Path("/Users/ben/_desk/J2141-bodies-source-macbook-v01/as17-148-22727.jpg")
FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Black.ttf"

W, H = 1280, 720
BAND_H = 148
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def starfield_bg(seed: int, base_rgb: tuple[int, int, int], glow_rgb: tuple[int, int, int],
                 gx: float = 720.0, gy: float = 440.0, gr: float = 520.0) -> Image.Image:
    """Pure-Pillow graded space backdrop (no flat black slabs, passes near-black <= 30%)."""
    # Build smooth radial/top glow at 1/4 res then upscale smoothly
    sw, sh = W // 4, H // 4
    bg = Image.new("RGB", (sw, sh))
    px = bg.load()
    sgx, sgy, sgr = gx / 4.0, gy / 4.0, gr / 4.0
    for y in range(sh):
        top_lift = math.exp(-((y / 60.0) ** 2)) * 0.28
        dy2 = ((y - sgy) / (sgr * 0.72)) ** 2
        for x in range(sw):
            g = math.exp(-(((x - sgx) / sgr) ** 2 + dy2))
            r = int(min(255, base_rgb[0] + glow_rgb[0] * (g + top_lift)))
            gg = int(min(255, base_rgb[1] + glow_rgb[1] * (g + top_lift)))
            b = int(min(255, base_rgb[2] + glow_rgb[2] * (g + top_lift)))
            px[x, y] = (r, gg, b)
    im = bg.resize((W, H), Image.Resampling.BICUBIC)
    rng = random.Random(seed)
    d = ImageDraw.Draw(im)
    for _ in range(130):
        sx = rng.randint(18, W - 18)
        sy = rng.randint(135, H - 18)
        sv = rng.randint(110, 225)
        rad = 1 if rng.random() < 0.80 else 2
        d.ellipse((sx, sy, sx + rad, sy + rad), fill=(sv, sv, min(255, sv + 25)))
    return im


def extract_disc(path: Path, size: int, thresh: int = 16) -> tuple[Image.Image, Image.Image]:
    raw = Image.open(path).convert("RGB")
    bbox = raw.convert("L").point(lambda v: 255 if v > thresh else 0).getbbox()
    if bbox:
        # Make square crop around bbox centre
        x0, y0, x1, y1 = bbox
        bw, bh = x1 - x0, y1 - y0
        side = max(bw, bh)
        cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        sq = (
            max(0, int(cx - side / 2)),
            max(0, int(cy - side / 2)),
            min(raw.width, int(cx + side / 2)),
            min(raw.height, int(cy + side / 2)),
        )
        raw = raw.crop(sq)
    crop = raw.resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((3, 3, size - 4, size - 4), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.5))
    return crop, mask


def paste_earth_reference(im: Image.Image, diam: int = 180, pos: tuple[int, int] = (72, 465)) -> None:
    earth, emask = extract_disc(EARTH_SRC, diam, thresh=14)
    earth = ImageEnhance.Color(ImageEnhance.Contrast(earth).enhance(1.18)).enhance(1.60)
    glow = Image.new("RGBA", (diam + 28, diam + 28), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((6, 6, diam + 21, diam + 21), fill=(65, 175, 255, 115))
    glow = glow.filter(ImageFilter.GaussianBlur(7))
    im.paste(glow.convert("RGB"), (pos[0] - 14, pos[1] - 14), glow.getchannel("A"))
    im.paste(earth, pos, emask)


def draw_top_band(im: Image.Image, words: list[str], yellow_word: str) -> list[int]:
    d = ImageDraw.Draw(im)
    text = " ".join(words)
    size, stroke = 104, 7
    while size > 64:
        font = ImageFont.truetype(FONT_PATH, size)
        bb = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
        if bb[2] - bb[0] <= W * 0.90 and bb[3] - bb[1] <= BAND_H - 22:
            break
        size -= 3
    space = d.textbbox((0, 0), " ", font=font)[2]
    widths = [d.textbbox((0, 0), w, font=font, stroke_width=stroke)[2] for w in words]
    total_w = sum(widths) + space * (len(words) - 1)
    x = (W - total_w) // 2
    x0 = x
    top_bb = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    y = (BAND_H - (top_bb[3] - top_bb[1])) // 2 - top_bb[1] + 6
    for w, ww in zip(words, widths):
        fill = YELLOW if w == yellow_word else WHITE
        d.text((x + 3, y + 4), w, font=font, fill=BLACK, stroke_width=stroke, stroke_fill=BLACK)
        d.text((x, y), w, font=font, fill=fill, stroke_width=stroke, stroke_fill=BLACK)
        x += ww + space
    return [int(x0), int(y), int(x), int(y + (top_bb[3] - top_bb[1]))]


def build_venus() -> dict:
    """VBaYRPp85Sw (023 Venus): VENUS LOST WATER (yellow WATER)."""
    im = starfield_bg(40211, base_rgb=(18, 22, 56), glow_rgb=(135, 58, 18), gx=790, gy=435, gr=480)
    # Hero Venus globe (505 px diameter, whole disc below top band, vivid Magellan golden-lava grade)
    diam = 505
    venus, vmask = extract_disc(PLATES / "venus_PIA00104.jpg", diam, thresh=18)
    venus = ImageEnhance.Contrast(venus).enhance(1.22)
    venus = ImageEnhance.Color(venus).enhance(1.45)
    venus = ImageEnhance.Brightness(venus).enhance(1.06)
    vx, vy = 560, 178
    # Warm volcanic rim glow behind Venus
    glow = Image.new("RGBA", (diam + 70, diam + 70), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((16, 16, diam + 53, diam + 53), fill=(255, 130, 35, 145))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    im.paste(glow.convert("RGB"), (vx - 35, vy - 35), glow.getchannel("A"))
    im.paste(venus, (vx, vy), vmask)

    # Foreground Blue Marble Earth scale/story reference on the left (vivid ocean contrast vs dry Venus!)
    paste_earth_reference(im, diam=245, pos=(92, 345))

    bbox = draw_top_band(im, ["VENUS", "LOST", "WATER"], yellow_word="WATER")
    out_path = OUT / "VBaYRPp85Sw_B_v01.jpg"
    im.save(out_path, "JPEG", quality=93, subsampling=0)
    sc = score_thumb(out_path, "long", "owb", pale=False)
    return {
        "video": "VBaYRPp85Sw",
        "film": "023",
        "title": "What Happened to Venus?",
        "title_b": "How Did Venus Lose All Its Water? (Earth's Scorched Twin)",
        "hook": "VENUS LOST WATER",
        "yellow_word": "WATER",
        "file": str(out_path),
        "bytes": out_path.stat().st_size,
        "sha256": sha256(out_path),
        "score": sc,
        "text_bbox": bbox,
        "plates": ["NASA/JPL PIA00104 (Magellan Venus global view)", "NASA/JSC AS17-148-22727 (Apollo 17 Blue Marble Earth)"],
    }


def build_saturn() -> dict:
    """55AEQwvs36g (021 Saturn's Rings): SATURN'S RING RAIN (yellow RAIN)."""
    im = starfield_bg(40212, base_rgb=(12, 24, 62), glow_rgb=(45, 92, 155), gx=690, gy=445, gr=580)
    # NASA/JPL/SSI Cassini PIA11141 (1920x929 complete sunlit Saturn + full rings, distinct from live A PIA06193)
    raw = Image.open(PLATES / "saturn_PIA11141.jpg").convert("RGB")
    bbox_r = raw.convert("L").point(lambda v: 255 if v > 14 else 0).getbbox()
    if bbox_r:
        raw = raw.crop(bbox_r)
    tw = 1140
    th = int(raw.height * (tw / raw.width))
    if th > 515:
        th = 515
        tw = int(raw.width * (th / raw.height))
    sat = raw.resize((tw, th), Image.Resampling.LANCZOS)
    sat = ImageEnhance.Contrast(sat).enhance(1.22)
    sat = ImageEnhance.Color(sat).enhance(1.85)
    sat = ImageEnhance.Brightness(sat).enhance(1.10)
    # Mask non-black Saturn + rings cleanly onto deep sapphire starfield (keeps planet shadow crisp without washing out)
    luma = sat.convert("L")
    smask = luma.point(lambda v: 0 if v < 10 else min(255, int((v - 10) * 14)))
    smask = smask.filter(ImageFilter.GaussianBlur(0.8))
    sx = (W - tw) // 2 + 45
    sy = BAND_H + (H - BAND_H - th) // 2 + 6
    im.paste(sat, (min(W - tw - 12, sx), sy), smask)

    # Crisp Apollo 17 Blue Marble Earth scale reference in lower-left (clear of rings & duration badge)
    paste_earth_reference(im, diam=172, pos=(66, 492))

    bbox = draw_top_band(im, ["SATURN'S", "RING", "RAIN"], yellow_word="RAIN")
    out_path = OUT / "55AEQwvs36g_B_v01.jpg"
    im.save(out_path, "JPEG", quality=93, subsampling=0)
    sc = score_thumb(out_path, "long", "owb", pale=False)
    return {
        "video": "55AEQwvs36g",
        "film": "021",
        "title": "How Long Do Saturn's Rings Have Left?",
        "title_b": "Why Are Saturn's Rings Raining Into the Planet?",
        "hook": "SATURN'S RING RAIN",
        "yellow_word": "RAIN",
        "file": str(out_path),
        "bytes": out_path.stat().st_size,
        "sha256": sha256(out_path),
        "score": sc,
        "text_bbox": bbox,
        "plates": ["NASA/JPL/SSI PIA11141 (Cassini whole Saturn and rings)", "NASA/JSC AS17-148-22727 (Apollo 17 Blue Marble Earth)"],
    }


def build_sun() -> dict:
    """h8HGfyShEHI (022 Is the Sun Getting Brighter?): SUN RUNS LOW (yellow LOW)."""
    im = starfield_bg(40213, base_rgb=(12, 18, 52), glow_rgb=(175, 82, 16), gx=785, gy=440, gr=500)
    # NASA/GSFC/SDO AIA 304 A full-disk Sun with solar prominence (GSFC_20171208_Archive_e002069)
    raw = Image.open(PLATES / "sun_GSFC_e002069.jpg").convert("RGB")
    bbox_s = raw.convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if bbox_s:
        raw = raw.crop(bbox_s)
    th = 525
    tw = int(raw.width * (th / raw.height))
    sun = raw.resize((tw, th), Image.Resampling.LANCZOS)
    # Warm golden-orange solar grade (boost green channel slightly so AIA 304A reads fiery golden-orange, not pink)
    r, g, b = sun.split()
    g = g.point(lambda v: min(255, int(v * 1.28)))
    b = b.point(lambda v: int(v * 0.72))
    sun = Image.merge("RGB", (r, g, b))
    sun = ImageEnhance.Contrast(sun).enhance(1.18)
    sun = ImageEnhance.Color(sun).enhance(1.30)
    sun = ImageEnhance.Brightness(sun).enhance(1.06)
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    sx = 515
    sy = 168
    layer.paste(sun, (min(W - tw - 20, sx), sy))
    im = ImageChops.screen(im, layer)

    # Foreground Blue Marble Earth scale/story reference in lower-left (clear of Sun & duration badge)
    paste_earth_reference(im, diam=205, pos=(92, 425))

    bbox = draw_top_band(im, ["SUN", "RUNS", "LOW"], yellow_word="LOW")
    out_path = OUT / "h8HGfyShEHI_B_v01.jpg"
    im.save(out_path, "JPEG", quality=93, subsampling=0)
    sc = score_thumb(out_path, "long", "owb", pale=False)
    return {
        "video": "h8HGfyShEHI",
        "film": "022",
        "title": "Is the Sun Getting Brighter?",
        "title_b": "Why the Sun Gets Brighter as It Runs Out of Fuel",
        "hook": "SUN RUNS LOW",
        "yellow_word": "LOW",
        "file": str(out_path),
        "bytes": out_path.stat().st_size,
        "sha256": sha256(out_path),
        "score": sc,
        "text_bbox": bbox,
        "plates": ["NASA/GSFC/SDO GSFC_20171208_Archive_e002069 (Full-disk Sun AIA 304 A)", "NASA/JSC AS17-148-22727 (Apollo 17 Blue Marble Earth)"],
    }


def make_phone_sheet(items: list[dict]) -> Path:
    """Side-by-side Live A vs Proposed B at 168x94 (with 10:00 duration badge) and 352x198."""
    pad = 16
    row_h = 228
    cw = pad + 168 + pad + 168 + pad + 352 + pad + 352 + pad
    ch = pad + 28 + len(items) * row_h + pad
    sheet = Image.new("RGB", (cw, ch), (242, 242, 245))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 8), "Live A (168x94)        Proposed B (168x94+badge)    Live A (352x198)                              Proposed B (352x198)", fill=(20, 20, 20))

    def stamp_badge(tile: Image.Image) -> Image.Image:
        t = tile.copy()
        td = ImageDraw.Draw(t)
        bw, bh = 36, 14
        td.rectangle((t.width - bw - 4, t.height - bh - 4, t.width - 4, t.height - 4), fill=(15, 15, 15))
        td.text((t.width - bw - 1, t.height - bh - 3), "10:00", fill=(255, 255, 255))
        return t

    y = pad + 28
    for it in items:
        live_p = LIVE / f"{it['video']}.jpg"
        prop_p = Path(it["file"])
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
        sc = it["score"]
        d.text((pad, y + 142), f"sat={sc['saturation']}  blk={sc['near_black']*100:.0f}%", fill=(0, 110, 0) if not sc["fails"] else (180, 0, 0))
        y += row_h

    out = OUT / "PHONE_SHEET_v01.jpg"
    sheet.save(out, "JPEG", quality=92)
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    items = [build_venus(), build_saturn(), build_sun()]
    phone_sheet = make_phone_sheet(items)
    # Run official thumb_preview.py --score gate
    score_sheet = OUT / "THUMB_PREVIEW_SCORE_SHEET.jpg"
    cmd = [
        sys.executable,
        str(SYS_TOOLS / "thumb_preview.py"),
        "long",
        *[it["file"] for it in items],
        "--out",
        str(score_sheet),
        "--score",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    print(proc.stdout.strip())
    if proc.stderr.strip():
        print(proc.stderr.strip(), file=sys.stderr)
    manifest = {
        "job": "J4021",
        "date": "2026-11-28",
        "phone_sheet": str(phone_sheet),
        "phone_sheet_sha256": sha256(phone_sheet),
        "score_sheet": str(score_sheet),
        "score_sheet_sha256": sha256(score_sheet),
        "gate_exit": proc.returncode,
        "gate_stdout": proc.stdout.strip(),
        "designs": items,
    }
    (OUT / "DESIGN_MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
