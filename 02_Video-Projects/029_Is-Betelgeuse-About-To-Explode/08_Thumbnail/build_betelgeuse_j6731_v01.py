#!/usr/bin/env python3
"""J6731 — OWB 029 Betelgeuse film-score thumbnail option (time running out).

Live title (vP1BbqZ_dnM, scheduled Wed 30 Dec 2026 18:00 London):
  Betelgeuse Supernova: How Long Does It Have Left?

Live primary thumbnail (T010 Arm 1):
  BRIGHT AS MOON (tells a different story from the title; T010 is armed as a 3-arm test and untouched).

New 1280x720 option (parked for Chief; nothing set in Studio):
  TIME RUNNING OUT (yellow hook word: TIME)
  - House style (THUMBNAIL_AND_TITLE_RULES.md §2, §2.A, §2.B): Arial Black capitals, yellow hook word,
    white rest, heavy black outline + drop shadow in a clean top band clear of the subject and bottom-right
    duration badge; no Orbit; no fear framing; zero words repeated from the live title.
  - Subject: boiling red supergiant Betelgeuse filling most of the frame (upscale 1.45x <= 2.35x cap),
    from verified 029 harvest plate mass_ejection.jpg panel 3 (NASA, ESA, E. Wheatley (STScI), opo22037a).
  - £0 / 0 generation credits.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parents[1]
NAS_PROJECT = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode"
)
LOCAL_MAIN_PROJECT = (
    Path.home() / "YouTube" / "orbit-with-ben" / "02_Video-Projects" / "029_Is-Betelgeuse-About-To-Explode"
)

sys.path.insert(0, str(REPO / "00_Brand" / "Channel-Setup" / "tools"))
from thumb_preview import score as preview_score  # noqa: E402

W, H = 1280, 720
FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)
BLACK = (3, 7, 16)

OUT_NAME = "029_betelgeuse_j6731_v01_TIME-RUNNING-OUT_vP1BbqZ_dnM.jpg"
SHEET_NAME = "029_betelgeuse_j6731_v01_vs_live_168px.jpg"


def locate_file(rel: str) -> Path:
    for root in (PROJECT, LOCAL_MAIN_PROJECT, NAS_PROJECT):
        p = root / rel
        if p.exists():
            return p
    raise FileNotFoundError(f"Could not locate {rel} in checkout or NAS")


def extract_red_betelgeuse(src_path: Path, out_disc_d: int) -> tuple[Image.Image, Image.Image, float]:
    """Extract the NASA/ESA/STScI Betelgeuse red supergiant from mass_ejection.jpg panel 3."""
    raw = Image.open(src_path).convert("RGB")
    # Verified panel 3 clean interior: x=1928..2634, y=58..620; star disc center (2388, 288), radius 205 px.
    cx, cy = 2388, 288
    disc_r = 205.0
    crop_r = 226  # keeps 4 px margin inside top divider (y=56) and 20 px inside right divider (x=2635)
    crop = raw.crop((cx - crop_r, cy - crop_r, cx + crop_r, cy + crop_r))
    out_size = int(round(out_disc_d * (crop_r / disc_r)))
    upscale = out_disc_d / (2.0 * disc_r)
    crop = crop.resize((out_size, out_size), Image.Resampling.LANCZOS)

    arr = np.asarray(crop, dtype=np.float32) / 255.0
    # Rich fiery crimson-red supergiant grade while keeping the dark convective patch velvety crimson, not black specks
    r = np.clip((arr[:, :, 0] ** 0.84) * 1.14 + 0.03, 0.0, 1.0)
    g = np.clip((arr[:, :, 1] ** 1.20) * 0.78, 0.0, 1.0)
    b = np.clip((arr[:, :, 2] ** 1.42) * 0.48, 0.0, 1.0)
    graded = Image.fromarray((np.stack([r, g, b], axis=-1) * 255.0).astype(np.uint8))
    graded = ImageEnhance.Color(graded).enhance(1.20)
    graded = ImageEnhance.Contrast(graded).enhance(1.08)
    graded = graded.filter(ImageFilter.UnsharpMask(radius=1.8, percent=68, threshold=2))

    # Solid across full photosphere (r <= 0.99), smooth natural atmospheric taper to zero before crop edge
    yy, xx = np.mgrid[0:out_size, 0:out_size].astype(np.float32)
    rc = out_size / 2.0
    disc_px = out_disc_d / 2.0
    rad = np.hypot(xx - rc, yy - rc) / disc_px
    alpha = np.clip((1.095 - rad) / (1.095 - 0.985), 0.0, 1.0) ** 1.65
    mask = Image.fromarray((alpha * 255.0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))
    return graded, mask, round(upscale, 3)


def make_space_bg(star_cx: float, star_cy: float, star_d: float, seed: int = 673101) -> Image.Image:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    canvas = np.zeros((H, W, 3), dtype=np.float32)
    # Deep lifted midnight-indigo space field (no flat black slab; stays well under 30% near-black cap)
    canvas[:, :, 0] = 20.0 + 10.0 * (yy / H)
    canvas[:, :, 1] = 22.0 + 8.0 * (1.0 - yy / H)
    canvas[:, :, 2] = 52.0 + 18.0 * (1.0 - yy / H)

    # Layered fiery red-amber corona radiating from Betelgeuse across the frame
    glows = [
        (star_cx, star_cy, star_d * 1.65, (150, 26, 12), 1.65),
        (star_cx, star_cy, star_d * 1.10, (225, 62, 16), 1.55),
        (star_cx, star_cy, star_d * 0.72, (255, 130, 32), 1.85),
        (star_cx, star_cy, star_d * 0.56, (255, 195, 75), 2.10),
    ]
    for gx, gy, rad, col, pw in glows:
        dist = np.hypot(xx - gx, yy - gy) / rad
        g = np.clip(1.0 - dist, 0.0, 1.0) ** pw
        c = np.array(col, dtype=np.float32)
        canvas = 255.0 - (255.0 - canvas) * (1.0 - (c / 255.0) * g[..., None])

    rng = random.Random(seed)
    stars = Image.new("RGB", (W, H), (0, 0, 0))
    sd = ImageDraw.Draw(stars)
    tints = [(255, 246, 236), (205, 226, 255), (255, 205, 165)]
    for _ in range(340):
        x, y = rng.randrange(W), rng.randrange(H)
        if y < 140 and rng.random() < 0.65:
            continue
        r = 1 if rng.random() < 0.88 else 2
        b = rng.uniform(0.32, 0.92)
        col = tuple(int(c * b) for c in rng.choice(tints))
        sd.ellipse((x - r, y - r, x + r, y + r), fill=col)
    s_arr = np.asarray(stars.filter(ImageFilter.GaussianBlur(0.45)), dtype=np.float32)
    canvas = 255.0 - (255.0 - np.clip(canvas, 0, 255)) * (255.0 - s_arr) / 255.0
    return Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))


def draw_top_band_text(
    im: Image.Image,
    words: list[str],
    yellow_word: str,
    top_y: int = 24,
    space: int = 34,
    max_total_w: int = 1216,
) -> dict:
    """Draw 3 words across the top band in Arial Black with clean inter-word spacing and heavy outline."""
    d = ImageDraw.Draw(im)
    size = 116
    while size > 50:
        f = ImageFont.truetype(FONT_PATH, size)
        cap = f.getbbox("H")
        cap_h = cap[3] - cap[1]
        widths = [d.textlength(w, font=f) for w in words]
        total = sum(widths) + space * (len(words) - 1)
        if cap_h <= 84 and total <= max_total_w:
            break
        size -= 1

    x = (W - total) / 2.0
    y = top_y - cap[1]
    stroke = max(7, size // 14)

    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    tx = x
    for w, ww in zip(words, widths):
        sd.text((tx + 4, y + 6), w, font=f, fill=(0, 0, 0, 240), stroke_width=stroke + 4, stroke_fill=(0, 0, 0, 240))
        tx += ww + space

    out = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(3.4)))
    td = ImageDraw.Draw(out)
    tx = x
    boxes = []
    for w, ww in zip(words, widths):
        col = YELLOW if w == yellow_word else WHITE
        td.text((tx, y), w, font=f, fill=(*col, 255), stroke_width=stroke, stroke_fill=(*BLACK, 255))
        boxes.append([round(v, 1) for v in td.textbbox((tx, y), w, font=f, stroke_width=stroke)])
        tx += ww + space
    im.paste(out.convert("RGB"))
    return {
        "band": "top",
        "font": "Arial Black",
        "font_size": size,
        "stroke_width": stroke,
        "word_gap_px": space,
        "cap_height": cap_h,
        "cap_share": round(cap_h / H, 3),
        "text_boxes": boxes,
    }


def main() -> int:
    out_dir = Path(os.environ.get("J6731_OUT", str(HERE / "j6731_v01")))
    out_dir.mkdir(parents=True, exist_ok=True)

    src_plate = locate_file("07_Edit-Project/harvest_v01/mass_ejection.jpg")
    live_a = locate_file("08_Thumbnail/abc_v01/betelgeuse_thumb_A.jpg")

    star_cx, star_cy, star_d = 640, 444, 594
    bg = make_space_bg(star_cx, star_cy, star_d, seed=673101)
    star, mask, upscale = extract_red_betelgeuse(src_plate, star_d)
    bg.paste(star, (star_cx - star.width // 2, star_cy - star.height // 2), mask)

    words = ["TIME", "RUNNING", "OUT"]
    text_meta = draw_top_band_text(bg, words, "TIME", top_y=24, space=34, max_total_w=1216)

    out_path = out_dir / OUT_NAME
    bg.save(out_path, "JPEG", quality=94, subsampling=0, optimize=True)

    sheet_path = out_dir / SHEET_NAME
    res = subprocess.run(
        [
            sys.executable,
            str(REPO / "00_Brand" / "Channel-Setup" / "tools" / "thumb_preview.py"),
            "long",
            str(live_a),
            str(out_path),
            "--out",
            str(sheet_path),
            "--score",
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    sc_new = preview_score(out_path, "long", "owb", False)
    sc_live = preview_score(live_a, "long", "owb", False)
    sc_new["file"] = OUT_NAME
    sc_live["file"] = live_a.name

    star_r = star_d // 2
    star_box = [star_cx - star_r, star_cy - star_r, star_cx + star_r, star_cy + star_r]
    text_bottom = max(b[3] for b in text_meta["text_boxes"])
    badge_clear = all(b[2] < W - 150 or b[3] < H - 70 for b in text_meta["text_boxes"])

    # Mirror JPG outputs to local main checkout and NAS so Chief can inspect them anywhere
    mirror_dirs = [
        LOCAL_MAIN_PROJECT / "08_Thumbnail" / "j6731_v01",
        NAS_PROJECT / "08_Thumbnail" / "j6731_v01",
    ]
    mirrored = []
    for d in mirror_dirs:
        if d.resolve() == out_dir.resolve():
            continue
        if d.parent.exists():
            d.mkdir(parents=True, exist_ok=True)
            shutil.copy2(out_path, d / OUT_NAME)
            shutil.copy2(sheet_path, d / SHEET_NAME)
            mirrored.append(str(d))

    meta = {
        "job": "J6731",
        "film": "OWB:029",
        "video": "vP1BbqZ_dnM",
        "live_title": "Betelgeuse Supernova: How Long Does It Have Left?",
        "air_london": "2026-12-30T18:00:00Z",
        "live_test": "T010 (exp 1, 3-arm thumbnail_only: A BRIGHT AS MOON / B PAST MARS / C IT WAS DUST; untouched)",
        "option": {
            "file": OUT_NAME,
            "size": [W, H],
            "bytes": out_path.stat().st_size,
            "sha256": hashlib.sha256(out_path.read_bytes()).hexdigest(),
            "hook_text": "TIME RUNNING OUT",
            "yellow_word": "TIME",
            "title_words_repeated": [],
            "fear_framing": False,
            "orbit_present": False,
            "generation_credits": 0,
            "source_plate": "07_Edit-Project/harvest_v01/mass_ejection.jpg (panel 3 crop: x=2162..2614, y=62..514)",
            "source_credit": "NASA, ESA, E. Wheatley (STScI) — Hubble Sees Red Supergiant Star Betelgeuse (opo22037a)",
            "upscale_factor": upscale,
            "star_disc_box": star_box,
            "text_to_star_gap_px": round(star_box[1] - text_bottom, 1),
            "badge_clear": badge_clear,
            "score": sc_new,
            **text_meta,
        },
        "comparison_sheet": {
            "file": SHEET_NAME,
            "bytes": sheet_path.stat().st_size,
            "sha256": hashlib.sha256(sheet_path.read_bytes()).hexdigest(),
            "rows": [
                {"row": 1, "label": "Live A (BRIGHT AS MOON)", "file": live_a.name, "score": sc_live},
                {"row": 2, "label": "J6731 Option (TIME RUNNING OUT)", "file": OUT_NAME, "score": sc_new},
            ],
            "thumb_preview_stdout": [
                SHEET_NAME,
                *res.stdout.strip().splitlines()[1:],
            ],
        },
        "nas_dir": str(NAS_PROJECT / "08_Thumbnail" / "j6731_v01"),
    }

    (out_dir / "COVER_LAYOUT.json").write_text(json.dumps(meta, indent=2) + "\n")
    nas_out = NAS_PROJECT / "08_Thumbnail" / "j6731_v01"
    if nas_out.exists() and nas_out.resolve() != out_dir.resolve():
        shutil.copy2(out_dir / "COVER_LAYOUT.json", nas_out / "COVER_LAYOUT.json")

    print(res.stdout.strip())
    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
