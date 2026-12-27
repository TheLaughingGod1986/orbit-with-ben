#!/usr/bin/env python3
"""Thumbnail phone-size preview — run on every thumb BEFORE upload.

Renders each thumb at the sizes people actually see it on a phone, next to live
thumbs if you pass them too, and writes one sheet to eyeball:

  long (16:9)   phone search / suggested row 168×94 · phone home feed 360×202
  short (9:16)  search / channel tile 110×196 · centre 16:9 crop 168×94 (Shorts list)

Every long preview draws YouTube's dark rounded time label bottom right (about 25% of
the width and 21% of the height, inset about 5% from the right and 9% from the bottom),
so overlap on small suggested-video cards is caught before upload. Shorts keep their
sheet unchanged.

The check: at 168×94 every hook word is readable, the main subject is recognisable,
the words and the main subject are clear of the time label (longs), and nothing in
the centre crop is cut off (Shorts). If you have to lean in, the text is too small
or too long.

Usage
  python3 thumb_preview.py long  thumb.jpg [other.jpg ...] --out /tmp/long_preview.jpg
  python3 thumb_preview.py long  thumb.jpg --out /tmp/long_preview.jpg --time 12:34
  python3 thumb_preview.py short thumb.jpg [other.jpg ...] --out /tmp/short_preview.jpg
  python3 thumb_preview.py long  thumb.jpg --out /tmp/x.jpg --score

--score prints, per thumb, mean HSV saturation (0-255) and the near-black share
(luma < 26), and exits 1 on a FAIL: long saturation below SAT_FAIL (default channel),
or near-black over 30%. Pass --house <slug> for channels scored on near-black only.

Needs Pillow (pip install pillow).
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    Image = ImageDraw = ImageFont = ImageOps = None  # type: ignore[assignment]

SIZES = {
    "long": [("search", (168, 94)), ("home", (360, 202))],
    "short": [("tile", (110, 196)), ("centre crop", (168, 94))],
}
GAP = 12
SAT_TARGET = 120    # target mean saturation for vivid long thumbnails
SAT_FAIL = 100      # minimum mean saturation for default long thumbnails
SAT_FAIL_PALE = 85  # --pale: naturally pale subject
NEAR_BLACK_MAX = 0.30

DEFAULT_TIME = "18:56"
# YouTube time-label footprint measured on suggested-video previews:
# ~25% wide, ~21% tall, inset ~5% from the right edge and ~9% from the bottom edge.
TIME_LABEL_W_FRAC = 0.25
TIME_LABEL_H_FRAC = 0.21
TIME_LABEL_RIGHT_FRAC = 0.05
TIME_LABEL_BOTTOM_FRAC = 0.09
TIME_LABEL_BG = (0, 0, 0, 210)
TIME_LABEL_FG = (255, 255, 255, 255)

_FONT_PATHS = (
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/SFNS.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
)


def _require_pil() -> None:
    if Image is None:
        raise RuntimeError("Pillow is required (pip install pillow)")


def _load_channels():
    scripts_dir = Path(__file__).resolve().parents[3] / "scripts"
    if not (scripts_dir / "channels.py").is_file():
        return None
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    try:
        import channels  # noqa: PLC0415
        return channels
    except Exception:
        return None


def _default_house() -> str | None:
    ch = _load_channels()
    if ch is not None:
        try:
            return ch.default()
        except Exception:
            return None
    return None


def _house_choices() -> list[str] | None:
    ch = _load_channels()
    if ch is not None:
        try:
            return ch.slugs() or None
        except Exception:
            return None
    return None


def _checks_saturation(house: str | None) -> bool:
    if not house:
        return True
    default = _default_house()
    if default is None:
        return True
    return str(house).lower() == default.lower()


def normalize_time(label: str | None) -> str:
    text = (label or "").strip()
    return text or DEFAULT_TIME


def time_label_box(width: int, height: int) -> tuple[int, int, int, int]:
    """Return (x0, y0, x1, y1) for YouTube's bottom-right time label on a long preview tile."""
    bw = max(1, round(width * TIME_LABEL_W_FRAC))
    bh = max(1, round(height * TIME_LABEL_H_FRAC))
    right = round(width * TIME_LABEL_RIGHT_FRAC)
    bottom = round(height * TIME_LABEL_BOTTOM_FRAC)
    x1 = width - right
    y1 = height - bottom
    x0 = max(0, x1 - bw)
    y0 = max(0, y1 - bh)
    return (x0, y0, x1, y1)


def time_label_notice(label: str = DEFAULT_TIME) -> str:
    text = normalize_time(label)
    return f"Time label ({text}) drawn bottom right: the words and the main subject must be clear of it."


def _load_font(size: int):
    for fp in _FONT_PATHS:
        if Path(fp).is_file():
            try:
                return ImageFont.truetype(fp, size)
            except OSError:
                continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _fit_font(draw, text: str, box_w: int, box_h: int):
    pad_x = max(4, round(box_w * 0.14))
    pad_y = max(2, round(box_h * 0.18))
    max_w = max(1, box_w - pad_x)
    max_h = max(1, box_h - pad_y)
    size = max(8, round(box_h * 0.68))
    while size >= 6:
        font = _load_font(size)
        x0, y0, x1, y1 = draw.textbbox((0, 0), text, font=font)
        if (x1 - x0) <= max_w and (y1 - y0) <= max_h:
            return font
        size -= 1
    return _load_font(6)


def draw_time_label(im: Image.Image, label: str = DEFAULT_TIME) -> Image.Image:
    """Draw YouTube's dark rounded time label bottom right on a long preview tile."""
    _require_pil()
    text = normalize_time(label)
    x0, y0, x1, y1 = time_label_box(im.width, im.height)
    bw, bh = x1 - x0, y1 - y0
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    radius = max(2, round(bh * 0.2))
    draw.rounded_rectangle((x0, y0, x1 - 1, y1 - 1), radius=radius, fill=TIME_LABEL_BG)
    font = _fit_font(draw, text, bw, bh)
    bx0, by0, bx1, by1 = draw.textbbox((0, 0), text, font=font)
    tx = x0 + (bw - (bx1 - bx0)) / 2 - bx0
    ty = y0 + (bh - (by1 - by0)) / 2 - by0
    draw.text((tx, ty), text, font=font, fill=TIME_LABEL_FG)
    return Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")


def score(path: Path, kind: str, house: str | None = None, pale: bool = False) -> dict:
    """Colour numbers for the packaging check. Pillow only."""
    _require_pil()
    im = Image.open(path).convert("RGB")
    sat = im.convert("HSV").getchannel("S")
    hist = sat.histogram()
    mean_sat = sum(i * n for i, n in enumerate(hist)) / max(1, sum(hist))
    lh = im.convert("L").histogram()
    nb = sum(lh[:26]) / max(1, sum(lh))
    fails = []
    if nb > NEAR_BLACK_MAX:
        fails.append(f"near-black {nb:.0%} > 30%")
    floor = SAT_FAIL_PALE if pale else SAT_FAIL
    if _checks_saturation(house) and kind == "long" and mean_sat < floor:
        fails.append(f"saturation {mean_sat:.0f} < {floor} (target {SAT_TARGET}+)")
    return {"file": str(path), "saturation": round(mean_sat, 1), "near_black": round(nb, 3), "fails": fails}


def render(path: Path, kind: str, time_label: str = DEFAULT_TIME) -> list[Image.Image]:
    _require_pil()
    im = Image.open(path).convert("RGB")
    out = []
    for name, (w, h) in SIZES[kind]:
        if kind == "short" and name == "centre crop":
            # Shorts lists show a 16:9 slice from the middle of the 9:16 thumb.
            cw, ch = im.width, im.width * 9 // 16
            top = (im.height - ch) // 2
            out.append(im.crop((0, top, cw, top + ch)).resize((w, h), Image.LANCZOS))
        else:
            tile = ImageOps.fit(im, (w, h), Image.LANCZOS)
            if kind == "long":
                tile = draw_time_label(tile, time_label)
            out.append(tile)
    return out


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=SIZES)
    ap.add_argument("thumbs", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument(
        "--time",
        default=DEFAULT_TIME,
        help=f"time label drawn bottom right on long previews (default {DEFAULT_TIME})",
    )
    ap.add_argument("--score", action="store_true", help="print saturation / near-black and FAIL on the limits")
    ap.add_argument(
        "--house",
        choices=_house_choices(),
        default=None,
        help="channel slug; non-default channels score near-black only",
    )
    ap.add_argument("--pale", action="store_true", help="naturally pale subject: saturation floor 85 instead of 100")
    return ap


def main(argv: list[str] | None = None) -> int:
    ns = build_parser().parse_args(argv)
    label = normalize_time(ns.time)

    rows = [render(p, ns.kind, time_label=label) for p in ns.thumbs]
    col_w = [max(r[i].width for r in rows) for i in range(len(SIZES[ns.kind]))]
    row_h = [max(t.height for t in r) for r in rows]
    sheet = Image.new("RGB", (sum(col_w) + GAP * (len(col_w) + 1), sum(row_h) + GAP * (len(rows) + 1)), "white")
    y = GAP
    for r, h in zip(rows, row_h):
        x = GAP
        for tile, w in zip(r, col_w):
            sheet.paste(tile, (x, y))
            x += w + GAP
        y += h + GAP
    # Show it at 2× so the pixels are honest but visible on a laptop screen.
    sheet = sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST)
    ns.out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(ns.out, quality=90)
    print(ns.out)
    if ns.kind == "long":
        print(time_label_notice(label))
    if ns.score:
        bad = 0
        for p in ns.thumbs:
            r = score(p, ns.kind, ns.house, ns.pale)
            bad += bool(r["fails"])
            verdict = "FAIL " + "; ".join(r["fails"]) if r["fails"] else "PASS"
            print(f"{verdict}  {p.name}  saturation={r['saturation']}  near_black={r['near_black']:.0%}")
        return 1 if bad else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
