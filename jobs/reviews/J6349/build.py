"""J6349: FOH 015 Higgins Boat thumbnails D1 (WOODEN BOAT) and D2 (no words) from LoC fsa.8b04645.
Same source/grade/band recipe as J4281 Arm B; crop widened and lowered so the band clears the steel bow ramp."""
import hashlib, json, shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps
Image.MAX_IMAGE_PIXELS = None
NAS = Path("/Volumes/data/studio-live/ww2/02_Video-Projects/015_Higgins-Boat-LCVP-D-Day-Landing-Craft")
SRC = NAS / "03_Picture/archive_raw/23_LoC-fsa-8b04645.tif"
SRC_SHA = "124ace1f7382c5de78bc0a41c9f94ac8ab34a54a97464f9d0651bb785eba5b18"
OUT = Path(__file__).parent / "out"
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
W, H, BAND_H = 1280, 720, 136
GAMMA = 0.80  # shadow lift: keeps near-black <= 30% (ww2 LAUNCH_PLAN visual foundation)
CROP = (2280, 2620, 8680, 6220)  # 6400x3600, 16:9
YELLOW, WHITE = (255, 214, 0), (255, 255, 255)
VARIANTS = [("D1", "wooden_boat", [("WOODEN", YELLOW), ("BOAT", WHITE)]), ("D2", "nowords", [])]

def sha(p):
    h = hashlib.sha256(); h.update(Path(p).read_bytes()); return h.hexdigest()

def grade(im):
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=(0.5, 0.5))
    g = ImageEnhance.Brightness(g).enhance(1.10)
    g = ImageEnhance.Contrast(g).enhance(1.08)
    g = g.point(lambda v: round(255 * (v / 255) ** GAMMA))
    return g.convert("RGB")

def band(im, words):
    if not words: return
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, BAND_H], fill=(12, 12, 12))
    f = ImageFont.truetype(FONT, 104); sp = d.textlength(" ", font=f)
    x = (W - sum(d.textlength(w, font=f) for w, _ in words) - sp * (len(words) - 1)) / 2
    for w, c in words:
        d.text((x, BAND_H / 2), w, font=f, fill=c, anchor="lm"); x += d.textlength(w, font=f) + sp

assert sha(SRC) == SRC_SHA, "source sha mismatch"
OUT.mkdir(exist_ok=True)
base = grade(Image.open(SRC).crop(CROP).convert("RGB")).resize((W, H), Image.LANCZOS)
rec = {"job": "J6349", "film": "WW2:015", "source": str(SRC), "source_sha256": SRC_SHA, "crop": CROP, "gamma": GAMMA, "band_h": BAND_H, "variants": []}
for v, name, words in VARIANTS:
    im = base.copy(); band(im, words)
    p = OUT / f"ww2_015_thumb_{v}_{name}_v01.jpg"; im.save(p, quality=90, optimize=True)
    rec["variants"].append({"variant": v, "file": p.name, "words": " ".join(w for w, _ in words), "sha256": sha(p), "bytes": p.stat().st_size})
print(json.dumps(rec, indent=2)); (OUT / "recipe.json").write_text(json.dumps(rec, indent=2) + "\n")
