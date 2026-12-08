#!/usr/bin/env python3
"""J4885: v02 rebuilds of the J4876 Test & Compare B thumbnails, to the J4883 panel decision
(05_Analytics/tests/panels/owb-j4876-weekly-2026-12-05/DECISION.md). GBP0, existing imagery + code only.
v01 files are never touched: every output is written to a new J4885_v02 folder.

  T053 ziKBPJ6FY0U  BORN TOO EARLY   one red z~14 galaxy in a loupe, deep field dimmed, no Webb craft
  T054 m09jUdwC5hk  10 TRILLION YEARS  one dim red dwarf (code-drawn) on near-black, no Earth, no black disc
  T055 Yk1tLh23rko  1 SUN, 20 KM     one blue-white neutron star (own 007 frame, regraded) with code-drawn
                                     lensed-starlight ring, ~45% of frame, deep indigo; no Earth diagram

Layout change asked for by both critics: no full-width top bar. Text sits in a stacked block on the
left, the single lit subject sits right of centre.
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

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))
from thumb_preview import score as score_thumb  # noqa: E402

NAS = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
OUT_004 = NAS / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-12/J4885_v02"
OUT_005 = NAS / "005_The-Last-Star-In-The-Universe/08_Thumbnails/repackage_2026-12/J4885_v02"
OUT_007 = NAS / "007_What-Happens-To-Your-Body-Near-A-Neutron-Star/08_Thumbnails/repackage_2026-12/J4885_v02"
INPUTS_004 = NAS / "004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-11/J3088_v02/inputs"
JADES_NASA = INPUTS_004 / "JADES_GS_z14_0_NASA.png"      # 2000x1954 NASA pull-out release image
M007_FRAME = Path("/Volumes/MiniWork/scratch/j4876/plates/007_t465.jpg")  # own master frame, no Orbit
LIVE_THUMBS = Path("/Volumes/MiniWork/scratch/j4876/thumbs")
import os
if os.environ.get("J4885_SCRATCH"):  # trial renders off the NAS
    OUT_004 = OUT_005 = OUT_007 = Path(os.environ["J4885_SCRATCH"])

FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
W, H = 1280, 720
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def star_field(seed: int, base_rgb, glow_rgb, gx, gy, gr, n=260) -> Image.Image:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - gx) / gr) ** 2 + ((yy - gy) / (gr * 0.75)) ** 2))
    arr = np.zeros((H, W, 3), np.float32)
    for c in range(3):
        arr[..., c] = base_rgb[c] + glow_rgb[c] * g
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    rng = random.Random(seed)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for _ in range(n):
        x, y = rng.randint(4, W - 4), rng.randint(4, H - 4)
        r = 1 if rng.random() < 0.88 else 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=rng.randint(70, 220))
    m = m.filter(ImageFilter.GaussianBlur(0.5))
    return Image.composite(Image.new("RGB", (W, H), (226, 234, 255)), im, m)


def text_block(im: Image.Image, lines: list[list[str]], yellow: set[str], x0=48, y_mid=360, cap=104, max_w=560) -> dict:
    """Stacked left text block, one size for all lines, black stroke + soft drop shadow."""
    d = ImageDraw.Draw(im)
    size = int(cap / 0.71)
    while True:
        f = ImageFont.truetype(FONT, size)
        st = max(7, size // 13)
        widest = max(d.textbbox((0, 0), " ".join(l), font=f, stroke_width=st)[2] for l in lines)
        if widest <= max_w or size < 60:
            break
        size -= 2
    f = ImageFont.truetype(FONT, size)
    st = max(7, size // 13)
    capbb = d.textbbox((0, 0), "H", font=f)
    cap_px = capbb[3] - capbb[1]
    lh = int(cap_px * 1.32)
    total_h = lh * (len(lines) - 1) + cap_px
    y_top = y_mid - total_h // 2
    sp = d.textbbox((0, 0), " ", font=f)[2]
    rgba = im.convert("RGBA")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    bbox = [W, H, 0, 0]
    for i, line in enumerate(lines):
        y = y_top + i * lh - capbb[1]
        x = x0
        for w in line:
            col = YELLOW if w in yellow else WHITE
            sd.text((x + 5, y + 7), w, font=f, fill=(0, 0, 0, 235), stroke_width=st + 4, stroke_fill=(0, 0, 0, 235))
            fd.text((x, y), w, font=f, fill=(*col, 255), stroke_width=st, stroke_fill=(0, 0, 0, 255))
            bb = d.textbbox((x, y), w, font=f, stroke_width=st)
            bbox = [min(bbox[0], bb[0]), min(bbox[1], bb[1]), max(bbox[2], bb[2]), max(bbox[3], bb[3])]
            x = bb[2] - st + sp
    sh = sh.filter(ImageFilter.GaussianBlur(3.5))
    out = Image.alpha_composite(Image.alpha_composite(rgba, sh), fg)
    im.paste(out.convert("RGB"))
    return {"text": " ".join(" ".join(l) for l in lines), "font_size": size, "cap_px": cap_px,
            "cap_pct": round(100 * cap_px / H, 2), "bbox": bbox}


def left_scrim(im: Image.Image, width=640, strength=0.55, tint=(26, 26, 52)) -> Image.Image:
    arr = np.asarray(im, np.float32)
    xx = np.arange(W, dtype=np.float32)[None, :, None]
    a = np.clip(1 - xx / width, 0, 1) ** 1.2 * strength
    arr = arr * (1 - a) + np.array(tint, np.float32) * a
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- T053
def build_jwst() -> dict:
    raw = Image.open(JADES_NASA).convert("RGB")
    s = raw.width / 1949.0  # coords measured on the 1949-px preview
    # Background: deep field region away from the NASA pull-out box and label, dimmed.
    bx0, by0 = int(0 * s), int(900 * s)
    bw = int(1300 * s)
    bg = raw.crop((bx0, by0, bx0 + bw, by0 + int(bw * H / W))).resize((W, H), Image.Resampling.LANCZOS)
    bg = ImageEnhance.Color(bg).enhance(1.2)
    # dim the field but lift its black to deep indigo (near-black gate <= 30%)
    bg = Image.fromarray(np.clip(np.asarray(bg, np.float32) * 0.6 + np.array([30, 28, 62], np.float32), 0, 255).astype(np.uint8))
    # Loupe subject: the NASA pull-out of JADES-GS-z14-0, cropped below its label.
    lx0, ly0, lx1, ly1 = int(1395 * s), int(185 * s), int(1838 * s), int(545 * s)
    loupe = raw.crop((lx0, ly0, lx1, ly1))
    # remove the NASA white arrow annotation: replace bright near-white pixels in its box with local dark
    la = np.asarray(loupe, np.float32)
    ax0, ay0, ax1, ay1 = [int(v * s) for v in (1650 - 1395, 305 - 185, 1716 - 1395, 348 - 185)]
    box = la[ay0:ay1, ax0:ax1]
    white = (box.min(axis=2) > 120) & ((box.max(axis=2) - box.min(axis=2)) < 70)
    white = np.asarray(Image.fromarray((white * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0
    fill = np.asarray(Image.fromarray(la.astype(np.uint8)).filter(ImageFilter.MedianFilter(21)), np.float32)[ay0:ay1, ax0:ax1]
    soft = np.asarray(Image.fromarray((white * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)[..., None] / 255
    box[:] = box * (1 - soft) + fill * soft
    la[ay0:ay1, ax0:ax1] = box
    loupe = Image.fromarray(np.clip(la, 0, 255).astype(np.uint8))
    D = 470
    lsq = min(loupe.size)
    cx, cy = int(1600 * s) - lx0, int(330 * s) - ly0  # galaxy centre
    half = lsq // 2
    cx = min(max(cx, half), loupe.width - half)
    cy = min(max(cy, half), loupe.height - half)
    loupe = loupe.crop((cx - half, cy - half, cx + half, cy + half)).resize((D, D), Image.Resampling.LANCZOS)
    loupe = ImageEnhance.Brightness(loupe).enhance(1.35)
    loupe = ImageEnhance.Color(loupe).enhance(1.35)
    loupe = ImageEnhance.Contrast(loupe).enhance(1.15)
    out = bg.convert("RGBA")
    px, py = 760, (H - D) // 2 - 10
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((px - 30, py - 30, px + D + 30, py + D + 30), fill=(255, 120, 40, 110))
    out = Image.alpha_composite(out, glow.filter(ImageFilter.GaussianBlur(26)))
    mask = Image.new("L", (D, D), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, D - 1, D - 1), fill=255)
    out.paste(loupe, (px, py), mask)
    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((px - 4, py - 4, px + D + 4, py + D + 4), outline=(255, 255, 255, 255), width=8)
    out = Image.alpha_composite(out, ring)
    im = left_scrim(out.convert("RGB"), 620, 0.5)
    txt = text_block(im, [["BORN"], ["TOO"], ["EARLY"]], {"TOO", "EARLY"}, x0=56, cap=118, max_w=640)
    return finish(im, OUT_004, "ziKBPJ6FY0U", "T053", "004", txt, "TOO EARLY", [
        "NASA/ESA/CSA/STScI JADES-GS-z14-0 NIRCam pull-out release image (JADES_GS_z14_0_NASA.png, J3088_v02/inputs); "
        "pull-out enlargement used as the loupe with the NASA label cropped off and the white arrow painted out; "
        "background is a dimmed crop of the same release's deep field"])


# ---------------------------------------------------------------- T054
def build_last_light() -> dict:
    im = star_field(5401, (48, 22, 50), (30, 6, 8), 860, 380, 420, n=210)
    arr = np.asarray(im, np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy, R = 880.0, 380.0, 175.0
    r = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / R
    inside = r < 1
    mu = np.sqrt(np.clip(1 - r ** 2, 0, 1))
    limb = 0.45 + 0.55 * mu  # limb darkening
    rng = np.random.default_rng(54)
    noise = Image.fromarray((rng.random((H // 8, W // 8)) * 255).astype(np.uint8)).resize((W, H), Image.Resampling.BICUBIC)
    n = (np.asarray(noise, np.float32) / 255 - 0.5) * 0.18
    disc = np.stack([235 * (limb + n), 70 * (limb + n) ** 1.6, 30 * (limb + n) ** 2.2], -1)
    halo = np.exp(-np.clip(r - 1, 0, None) * 2.2)[..., None] * np.array([120, 22, 8], np.float32) * (~inside)[..., None]
    corona = np.exp(-np.clip(r - 1, 0, None) * 9)[..., None] * np.array([160, 40, 14], np.float32) * (~inside)[..., None]
    arr = arr + halo + corona
    arr[inside] = disc[inside]
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    im = left_scrim(im, 560, 0.35)
    txt = text_block(im, [["10"], ["TRILLION"], ["YEARS"]], {"TRILLION"}, x0=40, cap=112, max_w=640)
    return finish(im, OUT_005, "m09jUdwC5hk", "T054", "005/comp", txt, "TRILLION", [
        "Code-drawn red dwarf (limb-darkened disc + glow) and code-drawn star field; no photographic plates, no generation"])


# ---------------------------------------------------------------- T055
def build_neutron() -> dict:
    im = star_field(5501, (30, 28, 80), (24, 30, 70), 860, 360, 480, n=300)
    out = im.convert("RGBA")
    raw = Image.open(M007_FRAME).convert("RGB")
    side = int(raw.height * 0.67)
    c = (raw.width // 2, raw.height // 2)
    D = 380  # sphere; with lensed ring the subject spans ~580 px (~45% of width)
    ns = raw.crop((c[0] - side // 2, c[1] - side // 2, c[0] + side // 2, c[1] + side // 2)).resize((D, D), Image.Resampling.LANCZOS)
    g = np.asarray(ns.convert("L"), np.float32) / 255
    blue = np.stack([170 + 85 * g ** 0.8, 195 + 60 * g ** 0.7, 245 + 10 * g], -1) * (0.55 + 0.45 * g[..., None] ** 0.5)
    ns = Image.fromarray(np.clip(blue, 0, 255).astype(np.uint8))
    cx, cy = 880, 372
    # lensed starlight: thin bright arcs bent round the star (Einstein ring look)
    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rng = random.Random(55)
    for k in range(26):
        rr = D / 2 + 30 + rng.random() * 150
        a0 = rng.random() * 360
        span = 25 + rng.random() * 70
        alpha = int(80 + 150 * (1 - (rr - D / 2) / 170))
        rd.arc((cx - rr, cy - rr, cx + rr, cy + rr), a0, a0 + span, fill=(200, 225, 255, alpha), width=rng.choice([2, 2, 3, 4]))
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((cx - D, cy - D, cx + D, cy + D), fill=(110, 160, 255, 120))
    out = Image.alpha_composite(out, halo.filter(ImageFilter.GaussianBlur(70)))
    out = Image.alpha_composite(out, ring.filter(ImageFilter.GaussianBlur(1.2)))
    inner = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(inner).ellipse((cx - D / 2 - 26, cy - D / 2 - 26, cx + D / 2 + 26, cy + D / 2 + 26), fill=(230, 242, 255, 220))
    out = Image.alpha_composite(out, inner.filter(ImageFilter.GaussianBlur(16)))
    m = Image.new("L", (D, D), 0)
    ImageDraw.Draw(m).ellipse((3, 3, D - 4, D - 4), fill=255)
    out.paste(ns, (cx - D // 2, cy - D // 2), m.filter(ImageFilter.GaussianBlur(1.5)))
    im = left_scrim(out.convert("RGB"), 560, 0.4)
    txt = text_block(im, [["1", "SUN,"], ["20", "KM"]], {"20", "KM"}, x0=56, cap=128, max_w=560)
    return finish(im, OUT_007, "Yk1tLh23rko", "T055", "007", txt, "20 KM", [
        "Own master frame neutron_star_STUDIO_OWNER.mp4 t=465.0s (007_t465.jpg, no Orbit), regraded blue-white",
        "Code-drawn lensed-starlight arcs, glow and star field; no scale cue, so no planet comparison"])


def finish(im, out_dir: Path, vid, tid, film, txt, yellow, sources) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    p = out_dir / f"{vid}_B_v02.jpg"
    if p.exists() and not os.environ.get("J4885_SCRATCH"):
        raise SystemExit(f"refusing to overwrite {p}")
    im.save(p, quality=93, optimize=True)
    return {"ledger_id": tid, "video": vid, "film": film, "hook": txt["text"], "yellow": yellow, "text_meta": txt,
            "file": str(p), "bytes": p.stat().st_size, "sha256": sha256(p), "score": score_thumb(p, "long"),
            "sources": sources}


def phone_sheet(rows) -> Path:
    pad, ws, hs, wm, hm = 22, 168, 94, 352, 198
    rh = hm + 54
    sheet = Image.new("RGB", (pad * 5 + ws * 2 + wm * 2, 56 + len(rows) * rh + pad), (18, 20, 26))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 14), "J4885 v02: Live A vs B v02 (168x94 phone + 352x198 feed)", fill=(240, 240, 245))
    for i, r in enumerate(rows):
        y = 52 + i * rh
        a = Image.open(LIVE_THUMBS / f"{r['video']}.jpg").convert("RGB")
        b = Image.open(r["file"]).convert("RGB")
        xs = [pad, pad * 2 + ws, pad * 3 + ws * 2, pad * 4 + ws * 2 + wm]
        for x, src, tw, th, lbl in [(xs[0], a, ws, hs, "Live A"), (xs[1], b, ws, hs, "B v02"),
                                    (xs[2], a, wm, hm, f"Live A {r['video']}"), (xs[3], b, wm, hm, f"{r['ledger_id']} B v02: {r['hook']}")]:
            sheet.paste(src.resize((tw, th), Image.Resampling.LANCZOS), (x, y))
            bw, bh = (34, 14) if tw == ws else (52, 20)
            d.rectangle([x + tw - bw - 4, y + th - bh - 4, x + tw - 4, y + th - 4], fill=(0, 0, 0))
            d.text((x + tw - bw, y + th - bh - 3), "10:00", fill=(255, 255, 255))
            d.text((x, y + th + 6), lbl, fill=(200, 210, 220))
    p = OUT_004 / "PHONE_SHEET_v02.jpg"
    sheet.save(p, quality=92)
    return p


def score_sheet(rows) -> Path:
    parts = []
    for r in rows:
        tmp = Path(r["file"]).parent / f"{r['video']}_thumb_preview_v02.jpg"
        res = subprocess.run([sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"), "long", r["file"],
                              "--out", str(tmp), "--score"], capture_output=True, text=True, check=True)
        print(" ", res.stdout.strip())
        parts.append(Image.open(tmp).convert("RGB"))
    comb = Image.new("RGB", (max(p.width for p in parts) + 40, sum(p.height for p in parts) + 20 * (len(parts) + 1)), (16, 18, 24))
    y = 20
    for p in parts:
        comb.paste(p, (20, y))
        y += p.height + 20
    out = OUT_004 / "THUMB_PREVIEW_SCORE_SHEET_v02.jpg"
    comb.save(out, quality=92)
    return out


def main() -> int:
    only = set(sys.argv[1:])
    builders = {"T053": build_jwst, "T054": build_last_light, "T055": build_neutron}
    rows = [f() for k, f in builders.items() if not only or k in only]
    ps, ss = phone_sheet(rows), score_sheet(rows)
    man = {"job": "J4885", "decision": "05_Analytics/tests/panels/owb-j4876-weekly-2026-12-05/DECISION.md",
           "builder": "00_Brand/Channel-Setup/tools/build_weekly_thumbs_j4885_v02.py",
           "phone_sheet": {"file": str(ps), "sha256": sha256(ps)}, "score_sheet": {"file": str(ss), "sha256": sha256(ss)},
           "designs": rows}
    js = json.dumps(man, indent=2, ensure_ascii=False) + "\n"
    (OUT_004 / "DESIGN_MANIFEST_v02.json").write_text(js)
    ev = REPO / "05_Analytics/weekly_thumb_audit/OWB/2026-12-05_evidence"
    ev.mkdir(parents=True, exist_ok=True)
    (ev / "DESIGN_MANIFEST_v02.json").write_text(js)
    for r in rows:
        print(r["ledger_id"], r["video"], r["hook"], r["score"], r["sha256"][:12])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
