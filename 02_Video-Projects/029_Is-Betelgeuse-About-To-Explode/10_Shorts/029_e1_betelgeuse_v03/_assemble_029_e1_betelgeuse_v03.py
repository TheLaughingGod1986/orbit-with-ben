#!/usr/bin/env python3
"""OWB 029 Betelgeuse — E1 Short B v03 Assembler (J4327 = J4317 Acting Chief FIX).

Applies all 5 Acting Chief (`gemini`) FIX items from `jobs/reviews/J4317/CHIEF_RULING.md`
while keeping every element that already PASSed Chief review in `v02`:

  Kept verbatim from v02:
  - Chief blind-listen PASSed VO stem `029_e1_betelgeuse_v02_vo.wav`
    (SHA-256 `e187f7ac59b1dc664a6a0c44997b655a093ec3ea90ad4be7d24a2bbb6217488e`)
    and `029_e1_betelgeuse_v02_words.json` (48 words, `vo_onset 0.06 s`,
    `"dying."` complete `1.18 s`, closed 0-6 s gaps `0.28/0.28/0.29 s`,
    preserved `0.62 s` gap `7.17-7.79 s`, `last_word_end 15.23 s`, `16.08 s` total).
  - Frame-0 `orion_rise_vlt.mp4` (`ESO/B. Tafreshi (twanight.org)`, CC BY 4.0),
    9:16 crop `x=240-848`, `BETELGEUSE` label from `0.0 s` tracking
    `(652.6, 1348.1) -> (621.5, 1284.3)`, `cut_1 = 1.24 s`, own 029 bed
    `betelgeuse_score_bed_v01.mp3`, and J4293 ruling-2 wording next to gate 2.
  - All 8 cleared source shots (`orion_rise_vlt`, `sphere_dec`, `lasilla_mw`,
    `sphere_jan`, `casa`, `half_moon`, `gemini_earth_sky`, `s08_orion_loop`).

  Applied 5 FIX items in v03:
  - F1: Exact live parent long title of `vP1BbqZ_dnM` burned cleanly on 2 lines
        (`Is Betelgeuse About to Explode?` / `(We'd See It in the Daytime Sky)`)
        on both the `9.00-12.50 s` mid-Short title banner (strictly inside 9-14 s)
        and the `15.28-16.08 s` end card.
  - F2: Removed ALL non-ESO corner credits (`NASA/CXC`, `NASA/GSFC`,
        `NOIRLab/NSF/AURA`). On ESO segments ONLY (`s01`/`s08`, `s02`/`s04`, `s03`),
        display the full unaltered ESO credit legibly bottom-left clear of captions,
        subject, and Shorts UI (per Acting Chief ruling extending J4012).
  - F3: Replaced 9-word dark-boxed Teach overlay with `VISIBLE IN DAYTIME SKY`
        (4 words, yellow outlined house type, NO dark slab box, inside 16:9 centre
        band) confined cleanly to `s07_daytime_sky` at `13.10-15.10 s` (2.00 s,
        0.25 s fades).
  - F4: Reproducible assembler source committed in git and copied to NAS
        `10_Shorts/029_e1_betelgeuse_v03/`.
  - F5: Differentiated draft Short listing title set to
        `Is Betelgeuse Dying Right Now?` in `_meta.json`, `_summary.json`, and `PACK.md`.

Zero spend (£0 / 0 credits). Keeps `v01` and `v02` untouched on NAS. No upload/UAT.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import shutil
import subprocess as sp
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
NAS_FILM = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
    "029_Is-Betelgeuse-About-To-Explode"
)
NAS_HARV = NAS_FILM / "07_Edit-Project" / "harvest_v01"
NAS_SHORTS = NAS_FILM / "10_Shorts"
V02_OUT = NAS_SHORTS / "029_e1_betelgeuse_v02" / "06_Final-Exports"
V03_DIR = NAS_SHORTS / "029_e1_betelgeuse_v03"
V03_OUT = V03_DIR / "06_Final-Exports"

V02_VO_WAV = V02_OUT / "029_e1_betelgeuse_v02_vo.wav"
V02_WORDS_JSON = V02_OUT / "029_e1_betelgeuse_v02_words.json"
V02_META_JSON = V02_OUT / "029_e1_betelgeuse_v02_meta.json"
EXPECTED_VO_SHA256 = "e187f7ac59b1dc664a6a0c44997b655a093ec3ea90ad4be7d24a2bbb6217488e"

BED_MP3 = NAS_FILM / "05_Music" / "betelgeuse_score_bed_v01.mp3"
EXPECTED_BED_SHA256 = "c57755de833b12f9cccf23924958e90714654c2fbf51e5a8d1378a4b1187311b"
KIT_DIR = NAS_FILM / "06_Sound-Effects" / "kit_v01"

WORK = Path("/Volumes/MiniWork/scratch/029_e1_betelgeuse_v03_work")

sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))
sys.path.insert(0, str(REPO / "scripts"))
from orbit_cfr_delivery import shorts_encode_args  # noqa: E402
import gate_shorts_open as gso  # noqa: E402
import sfx_kit  # noqa: E402

W, H, FPS = 1080, 1920, 25
SR = 48000
BAND_H = round(W * 9 / 16)          # 608 px
BAND_Y0 = (H - BAND_H) // 2         # 656 px
BAND_Y1 = BAND_Y0 + BAND_H          # 1264 px
LINE_H = round(BAND_H * 0.115)      # 70 px (11.5% of 16:9 band height)

FONT_BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

WHITE = (255, 255, 255, 255)
YELLOW = (255, 224, 0, 255)         # #FFE000
NAVY_STROKE = (16, 26, 46, 255)
NAVY_FLOOR = np.array([28.0, 38.0, 58.0], dtype=np.float32)

STEM = "029_e1_betelgeuse_v03"
SHORT_SLUG = "029_e1_betelgeuse_v03"
SHORT_TITLE = "Is Betelgeuse Dying Right Now?"
AIR_DATE = "2027-01-06"
FALLBACK_AIR_DATE = "2027-01-11"
LONG_ID = "vP1BbqZ_dnM"
LONG_TITLE = "Is Betelgeuse About to Explode? (We'd See It in the Daytime Sky)"

TITLE_ROWS = [
    "Is Betelgeuse About to Explode?",
    "(We'd See It in the Daytime Sky)",
]
END_CARD_LINE = "Full film on the channel"
END_ROWS = [
    ("Is Betelgeuse About to Explode?", WHITE),
    ("(We'd See It in the Daytime Sky)", WHITE),
    (END_CARD_LINE, YELLOW),
]
HOOK_ROWS = [("THAT STAR", WHITE), ("IS DYING", YELLOW)]
COVER_ROWS = [("THAT STAR", WHITE), ("IS DYING", YELLOW)]

HOOK_END = 2.00
TITLE_IN, TITLE_OUT = 9.00, 12.50     # 3.50 s strictly inside 9-14 s, clear of Teach
TEACH_IN, TEACH_OUT = 13.10, 15.10    # 2.00 s strictly inside s07_daytime_sky (13.00-15.28 s)
TEACH_FADE = 0.25
TEACH_TEXT = "VISIBLE IN DAYTIME SKY"
TEACH_ROWS = ["VISIBLE IN", "DAYTIME SKY"]

TOTAL_S = 16.08                       # 402 frames at 25 fps CFR
END_CARD_IN = 15.28                   # 0.80 s loop tail

# Frame-0 Orion rising crop (ESO/B. Tafreshi) & verified Betelgeuse track
ORION_CROP_X0 = 240.0
ORION_CROP_X1 = 848.0
BETELGEUSE_TRACK_START = (652.6, 1348.1)
BETELGEUSE_TRACK_END = (621.5, 1284.3)

# Bottom-left ESO credit safe placement (clear of captions y=1350..1430 & Shorts UI y>1580)
ESO_CREDIT_X = 42
ESO_CREDIT_Y = 1505
ESO_CREDIT_FONT_PX = 36

# J4293 ruling-2 exact wording
RULING_2 = (
    '"That star is dying." surprise "dying" 1.16 s; noun "star" accepted by Chief '
    "ruling J4293-2 on condition: frame 0 real-camera night sky with Betelgeuse "
    "visible in Orion (orion_rise_vlt, ESO CC BY 4.0) and on-screen label "
    "BETELGEUSE from 0.0 s."
)

# 8-shot cut plan (exact v02 timing & sources; ESO-only on-screen credits)
SHOT_PLAN = [
    {
        "row": "s01_orion_open",
        "in": 0.00,
        "out": 1.24,
        "kind": "orion_open",
        "source": "orion_rise_vlt.mp4",
        "title": "ESO VLT Auxiliary Telescopes time-lapse of Orion rising with Betelgeuse visible",
        "credit": "ESO/B. Tafreshi (twanight.org)",
        "on_screen_credit": "ESO/B. Tafreshi (twanight.org)",
        "licence": "CC BY 4.0",
        "source_page": "https://www.eso.org/public/videos/vlttimelapseorion/",
        "offset": 0.0,
        "video": True,
    },
    {
        "row": "s02_sphere_dec",
        "in": 1.24,
        "out": 3.52,
        "kind": "sphere_field",
        "source": "sphere_dec.jpg",
        "title": "ESO VLT SPHERE observation of Betelgeuse in December 2019",
        "credit": "ESO/M. Montargès et al.",
        "on_screen_credit": "ESO/M. Montargès et al.",
        "licence": "CC BY 4.0",
        "source_page": "https://www.eso.org/public/images/eso2003a/",
        "offset": 0.0,
        "video": False,
        "scale0": 2.00,
        "scale1": 2.12,
        "dx": 22,
        "dy": -14,
    },
    {
        "row": "s03_lasilla_mw",
        "in": 3.52,
        "out": 5.44,
        "kind": "video_cover",
        "source": "lasilla_mw.mp4",
        "title": "ESO La Silla Observatory Milky Way night-sky time-lapse",
        "credit": "ESO/S. Brunier",
        "on_screen_credit": "ESO/S. Brunier",
        "licence": "CC BY 4.0",
        "source_page": "https://www.eso.org/public/videos/brunier_la_silla/",
        "offset": 1.0,
        "video": True,
        "zoom0": 1.00,
        "zoom1": 1.07,
        "pan_x0": -30.0,
        "pan_x1": 25.0,
    },
    {
        "row": "s04_sphere_jan",
        "in": 5.44,
        "out": 7.48,
        "kind": "sphere_field",
        "source": "sphere_jan.jpg",
        "title": "ESO VLT SPHERE tight view of Betelgeuse in January 2019",
        "credit": "ESO/M. Montargès et al.",
        "on_screen_credit": "ESO/M. Montargès et al.",
        "licence": "CC BY 4.0",
        "source_page": "https://www.eso.org/public/images/eso2003b/",
        "offset": 0.0,
        "video": False,
        "scale0": 1.78,
        "scale1": 1.95,
        "dx": -22,
        "dy": 14,
    },
    {
        "row": "s05_supernova",
        "in": 7.48,
        "out": 10.00,
        "kind": "still_cover",
        "source": "casa.jpg",
        "title": "NASA Chandra X-ray Observatory view of Cassiopeia A supernova remnant",
        "credit": "NASA/CXC/STScI/JPL-Caltech",
        "on_screen_credit": None,  # Shorts carry no non-ESO corner credits
        "licence": "Public domain",
        "source_page": "https://images-api.nasa.gov/search?nasa_id=PIA03519",
        "offset": 0.0,
        "video": False,
        "zoom0": 1.04,
        "zoom1": 1.15,
        "cx_frac0": 0.50,
        "cx_frac1": 0.52,
    },
    {
        "row": "s06_bright_moon",
        "in": 10.00,
        "out": 13.00,
        "kind": "moon_field",
        "source": "half_moon.jpg",
        "title": "NASA GSFC First Quarter Moon showing peak supernova brightness comparison",
        "credit": "NASA/GSFC",
        "on_screen_credit": None,  # Shorts carry no non-ESO corner credits
        "licence": "Public domain",
        "source_page": "https://images-api.nasa.gov/search?nasa_id=GSFC_20171208_Archive_e001863",
        "offset": 0.0,
        "video": False,
        "scale0": 0.37,
        "scale1": 0.41,
        "dx": 20,
        "dy": -12,
    },
    {
        "row": "s07_daytime_sky",
        "in": 13.00,
        "out": 15.28,
        "kind": "still_cover",
        "source": "gemini_earth_sky.jpg",
        "title": "NOIRLab Gemini Observatory under a bright blue daytime sky",
        "credit": "International Gemini Observatory/NOIRLab/NSF/AURA/T. Slovinský",
        "on_screen_credit": None,  # Shorts carry no non-ESO corner credits
        "licence": "CC BY 4.0",
        "source_page": "https://noirlab.edu/public/images/iotw2315a/",
        "offset": 0.0,
        "video": False,
        "zoom0": 1.02,
        "zoom1": 1.12,
        "cx_frac0": 0.725,
        "cx_frac1": 0.745,
    },
    {
        "row": "s08_orion_loop",
        "in": 15.28,
        "out": 16.08,
        "kind": "match0",
        "source": "frame0_hold_029_e1_betelgeuse.png",
        "title": "Opening Orion rising shot replayed for seamless loop",
        "credit": "ESO/B. Tafreshi (twanight.org)",
        "on_screen_credit": "ESO/B. Tafreshi (twanight.org)",
        "licence": "CC BY 4.0",
        "source_page": "https://www.eso.org/public/videos/vlttimelapseorion/",
        "offset": 0.0,
        "video": True,
    },
]

# Smooth C1 soft-knee shadow lift (same proven zero-banding lift as 033_short3_v03)
KNEE = 128.0
FLOOR_MAX = 58.0
_KB = FLOOR_MAX / (KNEE * KNEE)
_KA = 1.0 - 2.0 * FLOOR_MAX / KNEE
NAVY_TINT = NAVY_FLOOR / FLOOR_MAX


def run(cmd: list) -> None:
    sp.run([str(c) for c in cmd], check=True)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def copy_verified(src: Path, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    shutil.copy2(src, dst)
    h = sha256(src)
    if dst.stat().st_size <= 0 or sha256(dst) != h:
        raise SystemExit(f"copy mismatch: {dst}")
    return h


def read_wav(p: Path) -> np.ndarray:
    with wave.open(str(p)) as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2 and w.getnchannels() == 2
        a = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
        return a.reshape(-1, 2)


def write_wav(x: np.ndarray, dst: Path) -> None:
    pcm = (np.clip(x, -1.0, 1.0) * 32767.0).astype("<i2")
    z = (pcm[:, 0] == 0) & (pcm[:, 1] == 0)
    if z.any():
        idx = np.arange(z.sum())
        pcm[z, 0] = np.where(idx % 2 == 0, 1, -1)
        pcm[z, 1] = np.where(idx % 2 == 0, -1, 1)
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def lift_navy_floor(arr: np.ndarray) -> np.ndarray:
    arr = np.asarray(arr, dtype=np.float32)
    mx = arr.max(axis=2, keepdims=True)
    x = np.clip(mx, 0.0, KNEE)
    target = np.where(mx < KNEE, FLOOR_MAX + _KA * x + _KB * x * x, mx)
    out = arr + (target - mx) * NAVY_TINT
    short = np.clip(FLOOR_MAX - out.max(axis=2, keepdims=True), 0.0, None)
    return out + short * NAVY_TINT


_STAR_FIELD: np.ndarray | None = None


def get_star_field() -> np.ndarray:
    """Rich procedural deep-space starfield canvas (1400x2480) over lifted house navy."""
    global _STAR_FIELD
    if _STAR_FIELD is None:
        fh, fw = 2480, 1400
        yy, xx = np.mgrid[0:fh, 0:fw].astype(np.float32)
        # Subtle multi-scale galactic gradient so there is zero flat band or seam
        g1 = np.sin(xx / 420.0 + yy / 610.0) * 6.0 + np.cos(xx / 290.0 - yy / 480.0) * 5.0
        base = np.zeros((fh, fw, 3), dtype=np.float32)
        base[:, :, 0] = 30.0 + g1 * 0.6
        base[:, :, 1] = 42.0 + g1 * 0.8
        base[:, :, 2] = 66.0 + g1 * 1.1
        rng = np.random.default_rng(2903)
        for _ in range(5800):
            sy = int(rng.integers(3, fh - 4))
            sx = int(rng.integers(3, fw - 4))
            b = float(rng.uniform(55.0, 195.0))
            sz = 2 if rng.random() < 0.78 else 3
            warm = rng.random()
            if warm < 0.20:
                col = np.array([b * 1.05, b * 0.88, b * 0.70], dtype=np.float32)
            elif warm < 0.55:
                col = np.array([b * 0.85, b * 0.94, b * 1.08], dtype=np.float32)
            else:
                col = np.array([b * 0.95, b * 0.97, b * 1.00], dtype=np.float32)
            base[sy : sy + sz, sx : sx + sz] = np.maximum(base[sy : sy + sz, sx : sx + sz], col)
        _STAR_FIELD = np.clip(lift_navy_floor(base), 28.0, 255.0)
    return _STAR_FIELD


def star_crop(u: float, seed_shift: tuple[int, int] = (0, 0)) -> Image.Image:
    sf = get_star_field()
    u_c = max(0.0, min(1.0, float(u)))
    x0 = int(round(40 + seed_shift[0] + 140 * u_c)) % (sf.shape[1] - W)
    y0 = int(round(60 + seed_shift[1] + 220 * u_c)) % (sf.shape[0] - H)
    return Image.fromarray(sf[y0 : y0 + H, x0 : x0 + W].astype(np.uint8))


def font_for(line_h: float, ratio: float = 0.86, font_path: str = FONT_BLACK) -> ImageFont.FreeTypeFont:
    size = 10
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while True:
        f = ImageFont.truetype(font_path, size + 1)
        b = probe.textbbox((0, 0), "Hg", font=f)
        if b[3] - b[1] > line_h * ratio:
            return ImageFont.truetype(font_path, size)
        size += 1


def centred(
    draw: ImageDraw.ImageDraw,
    y: int,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple,
    stroke: int = 6,
) -> list[int]:
    b = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    x = (W - (b[2] - b[0])) // 2 - b[0]
    alpha = fill[3] if len(fill) == 4 else 255
    stroke_fill = (16, 26, 46, alpha)
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return list(draw.textbbox((x, y), text, font=font, stroke_width=stroke))


def draw_eso_credit(im: Image.Image, credit: str | None) -> Image.Image:
    """Burn full unaltered ESO credit bottom-left ONLY when credit is provided."""
    if not credit:
        return im
    base = im.convert("RGBA")
    d = ImageDraw.Draw(base)
    f = ImageFont.truetype(FONT_BOLD, ESO_CREDIT_FONT_PX)
    d.text(
        (ESO_CREDIT_X, ESO_CREDIT_Y),
        credit,
        font=f,
        fill=(255, 255, 255, 238),
        stroke_width=4,
        stroke_fill=(12, 20, 36, 238),
    )
    return base.convert("RGB")


def draw_betelgeuse_callout(im: Image.Image, bx: float, by: float) -> Image.Image:
    """Draw the tracking BETELGEUSE pill, leader line, and ring around Betelgeuse."""
    base = im.convert("RGBA")
    d = ImageDraw.Draw(base)

    # Ring around Betelgeuse
    r = 26
    d.ellipse((bx - r - 2, by - r - 2, bx + r + 2, by + r + 2), outline=(16, 26, 46, 235), width=8)
    d.ellipse((bx - r, by - r, bx + r, by + r), outline=YELLOW, width=5)

    # Pill box above-left of the star (stays around y=1095..1195, clear of end card y<=960)
    f = ImageFont.truetype(FONT_BLACK, 52)
    label = "BETELGEUSE"
    tb = d.textbbox((0, 0), label, font=f)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pad_x, pad_y = 26, 16
    box_w, box_h = tw + 2 * pad_x, th + 2 * pad_y
    px0 = max(60, int(round(bx - 210 - box_w * 0.55)))
    py0 = int(round(by - 225 - box_h * 0.5))
    px1, py1 = px0 + box_w, py0 + box_h

    # Leader line from pill bottom-center-right to ring top-left edge
    lx0 = px0 + int(box_w * 0.62)
    ly0 = py1 + 2
    dx, dy = bx - lx0, by - ly0
    dist = math.hypot(dx, dy)
    lx1 = bx - dx / max(1.0, dist) * (r + 3)
    ly1 = by - dy / max(1.0, dist) * (r + 3)
    d.line((lx0, ly0, lx1, ly1), fill=(16, 26, 46, 235), width=9)
    d.line((lx0, ly0, lx1, ly1), fill=YELLOW, width=5)

    # Rounded pill with dark navy fill and yellow border
    d.rounded_rectangle((px0, py0, px1, py1), radius=16, fill=(14, 22, 38, 225), outline=YELLOW, width=4)
    tx = px0 + pad_x - tb[0]
    ty = py0 + pad_y - tb[1]
    d.text((tx, ty), label, font=f, fill=YELLOW, stroke_width=2, stroke_fill=(12, 20, 36, 255))
    return base.convert("RGB")


def pipe_frames(frames: list[Image.Image], dest: Path) -> None:
    proc = sp.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
            "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
            "-pix_fmt", "yuv420p", "-video_track_timescale", "25000", str(dest),
        ],
        stdin=sp.PIPE,
    )
    assert proc.stdin is not None
    for im in frames:
        proc.stdin.write(im.convert("RGB").tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"Failed encoding {dest}")


def load_raw_video_frames(src: Path, offset: float, frames_n: int, sw: int = 1920, sh: int = 1080) -> list[Image.Image]:
    dur_need = (frames_n / FPS) + 0.6
    vf = f"fps={FPS},scale={sw}:{sh}:flags=lanczos"
    raw = sp.check_output(
        [
            "ffmpeg", "-v", "error", "-ss", f"{offset:.3f}", "-t", f"{dur_need:.3f}",
            "-i", str(src), "-vf", vf, "-frames:v", str(frames_n),
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ]
    )
    fb = sw * sh * 3
    out = []
    for i in range(frames_n):
        chunk = raw[i * fb : (i + 1) * fb]
        if len(chunk) < fb:
            chunk = raw[-fb:]
        out.append(Image.frombytes("RGB", (sw, sh), chunk))
    return out


def render_orion_open(shot: dict, dest: Path, save_f0: Path) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    raw = load_raw_video_frames(NAS_HARV / shot["source"], offset=shot["offset"], frames_n=frames_n)
    frames = []
    for i, im in enumerate(raw):
        u = i / max(1, frames_n - 1)
        crop = im.transform(
            (W, H),
            Image.Transform.EXTENT,
            (ORION_CROP_X0, 0.0, ORION_CROP_X1, 1080.0),
            resample=Image.Resampling.BICUBIC,
        )
        arr = lift_navy_floor(np.asarray(crop, dtype=np.float32))
        frame = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        frame = ImageEnhance.Brightness(frame).enhance(1.28)
        frame = ImageEnhance.Color(frame).enhance(1.16)
        frame = ImageEnhance.Contrast(frame).enhance(1.10)
        bx = BETELGEUSE_TRACK_START[0] + (BETELGEUSE_TRACK_END[0] - BETELGEUSE_TRACK_START[0]) * u
        by = BETELGEUSE_TRACK_START[1] + (BETELGEUSE_TRACK_END[1] - BETELGEUSE_TRACK_START[1]) * u
        frame = draw_betelgeuse_callout(frame, bx, by)
        frame = draw_eso_credit(frame, shot["on_screen_credit"])
        if i == 0:
            frame.save(save_f0)
        frames.append(frame)
    pipe_frames(frames, dest)
    return round(H / 1080.0, 2)


def render_sphere_field(shot: dict, dest: Path, seed_shift: tuple[int, int]) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    im = Image.open(NAS_HARV / shot["source"]).convert("RGB")
    im = ImageEnhance.Brightness(im).enhance(1.24)
    im = ImageEnhance.Color(im).enhance(1.22)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    sw, sh = im.size
    # Screen-blend glowing Betelgeuse onto lifted deep-space starfield (zero dark halo ring)
    frames = []
    max_up = 1.0
    for i in range(frames_n):
        u = i / max(1, frames_n - 1)
        scale = shot["scale0"] + (shot["scale1"] - shot["scale0"]) * u
        max_up = max(max_up, scale)
        nw, nh = round(sw * scale), round(sh * scale)
        fg = im.resize((nw, nh), Image.Resampling.LANCZOS)
        fg_arr = np.asarray(fg, dtype=np.float32)
        # Subtract residual dark background floor from the SPHERE frame so only the luminous star glow adds
        fg_clean = np.clip((fg_arr - 18.0) * (255.0 / 237.0), 0.0, 255.0)
        yy, xx = np.mgrid[0:nh, 0:nw].astype(np.float32)
        rx = (xx - nw * 0.5) / (nw * 0.46)
        ry = (yy - nh * 0.5) / (nh * 0.46)
        r = np.sqrt(rx * rx + ry * ry)
        radial = np.clip((1.0 - r) / 0.28, 0.0, 1.0)
        radial = 0.5 - 0.5 * np.cos(np.pi * radial)
        fg_glow = fg_clean * radial[:, :, None]

        bg_im = star_crop(u, seed_shift=seed_shift)
        bg_arr = np.asarray(bg_im, dtype=np.float32)
        cx = (W - nw) // 2 + int(round((u - 0.5) * shot["dx"]))
        cy = (H - nh) // 2 - 80 + int(round((u - 0.5) * shot["dy"]))
        # Safe paste intersection (nw can exceed W at 1.94x -> ~1583 px)
        x0_dst, y0_dst = max(0, cx), max(0, cy)
        x1_dst, y1_dst = min(W, cx + nw), min(H, cy + nh)
        x0_src, y0_src = x0_dst - cx, y0_dst - cy
        x1_src, y1_src = x0_src + (x1_dst - x0_dst), y0_src + (y1_dst - y0_dst)
        patch_bg = bg_arr[y0_dst:y1_dst, x0_dst:x1_dst]
        patch_fg = fg_glow[y0_src:y1_src, x0_src:x1_src]
        # Screen blend: 1 - (1 - bg)*(1 - fg) gives natural optical glow with zero dark ring
        blended = 255.0 - (255.0 - patch_bg) * (255.0 - patch_fg) / 255.0
        bg_arr[y0_dst:y1_dst, x0_dst:x1_dst] = np.clip(blended, 0.0, 255.0)
        frame = Image.fromarray(bg_arr.astype(np.uint8))
        frame = draw_eso_credit(frame, shot["on_screen_credit"])
        frames.append(frame)
    pipe_frames(frames, dest)
    return round(max_up, 2)


def render_moon_field(shot: dict, dest: Path) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    im = Image.open(NAS_HARV / shot["source"]).convert("RGB")
    sw, sh = im.size
    frames = []
    max_up = 0.0
    for i in range(frames_n):
        u = i / max(1, frames_n - 1)
        scale = shot["scale0"] + (shot["scale1"] - shot["scale0"]) * u
        max_up = max(max_up, scale)
        nw, nh = round(sw * scale), round(sh * scale)
        fg = im.resize((nw, nh), Image.Resampling.LANCZOS)
        # First-quarter Moon: keep the entire lunar disc (both lit and subtle dark hemisphere)
        # using a clean circular matte matched to the Moon's radius (~0.415 of plate width)
        yy, xx = np.mgrid[0:nh, 0:nw].astype(np.float32)
        r = np.sqrt(((xx - nw * 0.5) / (nw * 0.415)) ** 2 + ((yy - nh * 0.5) / (nh * 0.415)) ** 2)
        disc = np.clip((1.01 - r) / 0.03, 0.0, 1.0)
        fg_arr = lift_navy_floor(np.asarray(fg, dtype=np.float32))
        fg_rgba = Image.fromarray(np.clip(fg_arr, 0, 255).astype(np.uint8)).convert("RGBA")
        fg_rgba.putalpha(Image.fromarray((disc * 255.0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.0)))

        bg = star_crop(u, seed_shift=(90, 180)).convert("RGBA")
        cx = (W - nw) // 2 + int(round((u - 0.5) * shot["dx"]))
        cy = (H - nh) // 2 - 40 + int(round((u - 0.5) * shot["dy"]))
        bg.alpha_composite(fg_rgba, (cx, cy))
        frame = draw_eso_credit(bg.convert("RGB"), shot["on_screen_credit"])
        frames.append(frame)
    pipe_frames(frames, dest)
    return round(max_up, 2)


def render_video_cover(shot: dict, dest: Path) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    raw = load_raw_video_frames(NAS_HARV / shot["source"], offset=shot["offset"], frames_n=frames_n)
    frames = []
    max_up = 1.0
    for i, im in enumerate(raw):
        u = i / max(1, frames_n - 1)
        z = shot["zoom0"] + (shot["zoom1"] - shot["zoom0"]) * u
        ch = 1080.0 / z
        cw = ch * (W / H)
        max_up = max(max_up, H / ch)
        pan_x = shot["pan_x0"] + (shot["pan_x1"] - shot["pan_x0"]) * u
        cx = 1920.0 * 0.5 + pan_x
        x0 = max(0.0, min(1920.0 - cw, cx - cw * 0.5))
        y0 = max(0.0, min(1080.0 - ch, (1080.0 - ch) * 0.5))
        crop = im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.Resampling.BICUBIC)
        arr = lift_navy_floor(np.asarray(crop, dtype=np.float32))
        frame = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        frame = draw_eso_credit(frame, shot["on_screen_credit"])
        frames.append(frame)
    pipe_frames(frames, dest)
    return round(max_up, 2)


def render_still_cover(shot: dict, dest: Path) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    im = Image.open(NAS_HARV / shot["source"]).convert("RGB")
    sw, sh = im.size
    frames = []
    max_up = 0.0
    for i in range(frames_n):
        u = i / max(1, frames_n - 1)
        z = shot["zoom0"] + (shot["zoom1"] - shot["zoom0"]) * u
        ch = sh / z
        cw = ch * (W / H)
        if cw > sw:
            cw = sw / z
            ch = cw * (H / W)
        max_up = max(max_up, H / ch)
        cx_frac = shot["cx_frac0"] + (shot["cx_frac1"] - shot["cx_frac0"]) * u
        cx = sw * cx_frac
        cy = sh * 0.5
        x0 = max(0.0, min(sw - cw, cx - cw * 0.5))
        y0 = max(0.0, min(sh - ch, cy - ch * 0.5))
        crop = im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.Resampling.BICUBIC)
        arr = lift_navy_floor(np.asarray(crop, dtype=np.float32))
        frame = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        frame = draw_eso_credit(frame, shot["on_screen_credit"])
        frames.append(frame)
    pipe_frames(frames, dest)
    return round(max_up, 2)


def make_hook(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 128)
    while max(d.textlength(t, font=f) for t, _ in HOOK_ROWS) > W * 0.84:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 22
    y = 240
    boxes = []
    for t, c in HOOK_ROWS:
        boxes.append(centred(d, y, t, f, c, stroke=8))
        y += lh
    im.save(dest)
    return {"text": " / ".join(t for t, _ in HOOK_ROWS), "font_px": f.size, "bboxes": boxes}


def make_title(dest: Path) -> dict:
    """Mid-Short exact live parent long title banner (9.00-12.50 s, inside 16:9 band)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.90)
    while max(d.textlength(r, font=f) for r in TITLE_ROWS) > W * 0.90:
        f = ImageFont.truetype(FONT_BLACK, f.size - 1)
    gap = d.textbbox((0, 0), "Hg", font=f)[3] + 14
    y = BAND_Y0 + (BAND_H - gap * len(TITLE_ROWS)) // 2
    placed = []
    for r in TITLE_ROWS:
        bb = centred(d, y, r, f, WHITE, stroke=6)
        if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
            raise SystemExit(f"title outside 16:9 band: {r} {bb}")
        placed.append({"text": r, "bbox": bb})
        y += gap
    im.save(dest)
    return {"font_px": f.size, "rows": placed, "joined": LONG_TITLE}


def make_end(dest: Path) -> dict:
    """End card (15.28-16.08 s): exact live long title + yellow CTA, clearing BETELGEUSE pill."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.86)
    while max(d.textlength(r, font=f) for r, _ in END_ROWS) > W * 0.90:
        f = ImageFont.truetype(FONT_BLACK, f.size - 1)
    gap = d.textbbox((0, 0), "Hg", font=f)[3] + 14
    # Place in upper portion of 16:9 band (y=696..960) so it stays >120 px above BETELGEUSE pill (~1095)
    y = BAND_Y0 + 40
    placed = []
    for r, col in END_ROWS:
        bb = centred(d, y, r, f, col, stroke=6)
        if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
            raise SystemExit(f"end card outside 16:9 band: {r} {bb}")
        placed.append({"text": r, "bbox": bb})
        y += gap
    im.save(dest)
    return {"font_px": f.size, "rows": placed, "long_title": LONG_TITLE}


def make_teach(dest: Path) -> dict:
    """Teach overlay (F3): 4 words, yellow outlined house type, NO dark slab box, inside 16:9 band."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # 11.5% of 16:9 band height (LINE_H = 70 px)
    f = font_for(LINE_H, ratio=0.92)
    while max(d.textlength(r, font=f) for r in TEACH_ROWS) > W * 0.86:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    gap = d.textbbox((0, 0), "Hg", font=f)[3] + 10
    total_h = gap * len(TEACH_ROWS)
    # Place in lower portion of 16:9 band (off the Gemini North dome, clear of captions y=1350)
    y = BAND_Y1 - total_h - 24
    boxes = []
    for r in TEACH_ROWS:
        bb = centred(d, y, r, f, YELLOW, stroke=7)
        if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
            raise SystemExit(f"teach overlay outside 16:9 band: {r} {bb}")
        boxes.append(bb)
        y += gap
    im.save(dest)
    bbox = [
        min(b[0] for b in boxes),
        min(b[1] for b in boxes),
        max(b[2] for b in boxes),
        max(b[3] for b in boxes),
    ]
    return {"text": TEACH_TEXT, "rows": TEACH_ROWS, "font_px": f.size, "bbox": bbox, "in": TEACH_IN, "out": TEACH_OUT, "dur_s": round(TEACH_OUT - TEACH_IN, 2)}


def make_caption(dest: Path, text: str) -> list[int]:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.86)
    shown = text.upper()
    while d.textlength(shown, font=f) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    # Placed at y=1350 (86 px below 16:9 band, 75+ px above ESO credit y=1505)
    bb = centred(d, BAND_Y1 + 86, shown, f, WHITE, stroke=6)
    im.save(dest)
    return bb


def caption_chunks(words: list[dict], vo_end: float) -> list[dict]:
    chunks, cur = [], []
    for w in words:
        # Skip sentence 1 ("That star is dying.", 0.06-1.18 s) covered by the frame-0 hook
        if w["e"] <= 1.24:
            continue
        cur.append(w)
        if len(cur) == 3 or re.search(r"[,.?!]$", w["w"]):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    out = []
    for i, c in enumerate(chunks):
        start = c[0]["s"]
        nxt = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else vo_end
        end = min(nxt, c[-1]["e"] + 0.30, vo_end)
        text = " ".join(x["w"] for x in c).rstrip(",.")
        # Hide captions while mid-Short title banner is on screen (9.00-12.50 s)
        if end <= TITLE_IN or start >= TITLE_OUT:
            if end - start >= 0.18 and start < vo_end:
                out.append({"text": text, "s": round(start, 2), "e": round(min(end, vo_end), 2)})
        else:
            if start < TITLE_IN - 0.05 and TITLE_IN - start >= 0.18:
                out.append({"text": text, "s": round(start, 2), "e": round(min(end, TITLE_IN), 2)})
            if end > TITLE_OUT + 0.05 and end - TITLE_OUT >= 0.18:
                out.append({"text": text, "s": round(max(start, TITLE_OUT), 2), "e": round(min(end, vo_end), 2)})
    return [c for c in out if c["e"] - c["s"] >= 0.18]


def make_cover(dest: Path, f0_png: Path) -> dict:
    im = Image.open(f0_png).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.18)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 128)
    while max(d.textlength(r, font=f) for r, _ in COVER_ROWS) > W * 0.80:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 22
    # Center inside upper-middle of 16:9 band, clearly above BETELGEUSE pill (~1095)
    y = BAND_Y0 + 60
    boxes = []
    for r, col in COVER_ROWS:
        bb = centred(d, y, r, f, col, stroke=8)
        if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
            raise SystemExit(f"cover text outside 16:9 band: {r} {bb}")
        boxes.append(bb)
        y += lh
    im.save(dest, quality=94, subsampling=0)
    return {"file": str(dest), "rows": [r for r, _ in COVER_ROWS], "font_px": f.size, "bboxes": boxes}


def build_audio(work: Path, total: float) -> dict:
    """Reuse Chief-PASSED v02 VO verbatim; rebuild ducked 029 bed + aligned SFX hits."""
    vo_wav = work / "stem_vo.wav"
    copy_verified(V02_VO_WAV, vo_wav)
    vo_arr = read_wav(vo_wav)
    n = int(round(total * SR))
    if len(vo_arr) < n:
        vo_arr = np.pad(vo_arr, ((0, n - len(vo_arr)), (0, 0)))
    vo_arr = vo_arr[:n]

    vo_m, vo_i = sfx_kit.ebur128(vo_wav)
    vo_m_arr = np.array(vo_m)
    speaking = (vo_m_arr > sfx_kit.SILENT) & (vo_m_arr >= vo_i - sfx_kit.SPEAKING_WITHIN)

    # Own 029 music bed (full runtime, ducked cleanly under VO)
    bed_raw = work / "stem_bed_raw.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-ss", "22.00", "-t", f"{total:.3f}",
        "-i", str(BED_MP3),
        "-af", f"afade=t=in:d=0.10,afade=t=out:st={total - 0.45:.3f}:d=0.45",
        "-ar", str(SR), "-ac", "2", str(bed_raw),
    ])
    bed = read_wav(bed_raw)[:n]
    if len(bed) < n:
        bed = np.pad(bed, ((0, n - len(bed)), (0, 0)))
    _, bi0 = sfx_kit.ebur128(bed_raw)
    bed *= 10 ** (((vo_i - 16.5) - bi0) / 20)
    bed_wav = work / "stem_bed.wav"
    write_wav(bed, bed_wav)

    T = np.arange(n) / SR
    grid = np.arange(len(vo_m)) * 0.1
    duck = np.zeros_like(grid)
    k = int(0.35 * SR)
    for _ in range(8):
        bm, _bi = sfx_kit.ebur128(bed_wav)
        m = min(len(vo_m), len(bm))
        bm_arr = np.array(bm[:m])
        delta = vo_m_arr[:m] - bm_arr
        short = np.where(speaking[:m], np.clip(12.5 - delta, 0, None), 0)
        pause = np.where(~speaking[:m], np.clip(bm_arr - (vo_i - 12.5), 0, None), 0)
        need = np.maximum(short, pause)
        if not (delta[speaking[:m]] < 10.5).any() and not (bm_arr[~speaking[:m]] > vo_i - 11.0).any():
            break
        held = np.array([need[max(0, i - 3) : min(m, i + 4)].max() for i in range(m)])
        duck[:m] = np.minimum(duck[:m] + held, 18.0)
        env = np.convolve(np.interp(T, grid, duck, left=0, right=0), np.ones(k) / k, mode="same")
        write_wav(bed * (10 ** (-env / 20))[:, None], bed_wav)

    # 5 motivated house-kit SFX hits aligned to v03 timing
    hits = [
        ("whoosh", 0.00, -6.0),
        ("tick", 1.24, -8.5),
        ("rumble", 7.48, -9.5),
        ("tick", TITLE_IN, -8.0),
        ("tick", TEACH_IN, -8.0),
    ]
    sfx = np.zeros((n, 2), dtype=np.float32)
    kit = {
        "whoosh": KIT_DIR / "sfx_owb_whoosh_soft_v01.wav",
        "tick": KIT_DIR / "sfx_owb_tick_ui_v01.wav",
        "rumble": KIT_DIR / "sfx_owb_rumble_low_v01.wav",
    }
    for kind, at, gain in hits:
        sample = read_wav(kit[kind]) * (10 ** (gain / 20))
        i0 = int(round(at * SR))
        i1 = min(n, i0 + len(sample))
        if i1 > i0:
            sfx[i0:i1] += sample[: i1 - i0]
    sfx_wav = work / "stem_sfx.wav"
    write_wav(sfx, sfx_wav)
    _sm, si = sfx_kit.ebur128(sfx_wav)
    if si > vo_i - 22.0:
        sfx *= 10 ** ((vo_i - 22.0 - si) / 20)
        write_wav(sfx, sfx_wav)
    for _ in range(6):
        sm, _si = sfx_kit.ebur128(sfx_wav)
        m = min(len(vo_m), len(sm))
        sm_arr = np.array(sm[:m])
        over = np.where(~speaking[:m], sm_arr - (vo_i - 8.0), 0)
        under = np.where(speaking[:m], 12.5 - (vo_m_arr[:m] - sm_arr), 0)
        worst = max(float(over.max()), float(under.max()))
        if worst <= 0:
            break
        sfx *= 10 ** (-(worst + 1.0) / 20)
        write_wav(sfx, sfx_wav)

    mix_raw = work / "mix_raw.wav"
    write_wav(vo_arr + read_wav(bed_wav)[:n] + sfx[:n], mix_raw)
    mix = work / "mix.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(mix_raw),
        "-af", "loudnorm=I=-14:TP=-2.2:LRA=11",
        "-ar", str(SR), "-ac", "2", "-t", f"{total:.3f}", str(mix),
    ])
    _, mix_i = sfx_kit.ebur128(mix)
    _, bed_i = sfx_kit.ebur128(bed_wav)
    _, sfx_i = sfx_kit.ebur128(sfx_wav)
    return {
        "vo_lufs": round(vo_i, 2),
        "bed_lufs": round(bed_i, 2),
        "sfx_lufs": round(sfx_i, 2),
        "mix_lufs": round(mix_i, 2),
        "sfx_hits": [{"kind": k, "at_s": a} for k, a, _ in hits],
    }


def calibrate_aac_wav(work: Path, src_wav: Path, total: float) -> tuple[Path, float, float]:
    gain_db = 0.0
    limit_db = -2.25
    cal_wav = work / "mix_cal.wav"
    test_m4a = work / "mix_cal_test.m4a"
    i_lufs, tp = -14.0, -2.0
    for it in range(6):
        af = (
            f"aresample=192000,volume={gain_db:.3f}dB,"
            f"alimiter=limit={limit_db:.2f}dB:level=disabled:attack=5:release=50,"
            "aresample=48000"
        )
        run(["ffmpeg", "-y", "-v", "error", "-i", str(src_wav), "-af", af, "-ar", str(SR), "-ac", "2", "-t", f"{total:.3f}", str(cal_wav)])
        run(["ffmpeg", "-y", "-v", "error", "-i", str(cal_wav), "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", "-t", f"{total:.3f}", str(test_m4a)])
        m_i, m_tp = gso.aac_loudness(test_m4a)
        if m_i is not None and m_tp is not None:
            i_lufs, tp = m_i, m_tp
        print(f"  aac cal iter {it}: gain={gain_db:+.2f}dB limit={limit_db:.2f}dB -> I={i_lufs:.2f} LUFS, TP={tp:.2f} dBTP", flush=True)
        if -14.15 <= i_lufs <= -13.85 and tp <= -1.85:
            break
        gain_db += (-14.0 - i_lufs)
        if tp > -1.85:
            limit_db -= max(0.15, tp - (-2.0))
    return cal_wav, round(i_lufs, 2), round(tp, 2)


def main() -> None:
    vo_sha = sha256(V02_VO_WAV)
    if vo_sha != EXPECTED_VO_SHA256:
        raise SystemExit(f"v02 VO sha256 mismatch: {vo_sha} != {EXPECTED_VO_SHA256}")
    bed_sha = sha256(BED_MP3)
    if bed_sha != EXPECTED_BED_SHA256:
        raise SystemExit(f"bed sha256 mismatch: {bed_sha} != {EXPECTED_BED_SHA256}")
    print(f"Verified verbatim v02 VO SHA-256: {vo_sha}", flush=True)
    print(f"Verified 029 bed SHA-256:         {bed_sha}", flush=True)

    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    V03_OUT.mkdir(parents=True, exist_ok=True)

    words = json.loads(V02_WORDS_JSON.read_text())
    v02_meta = json.loads(V02_META_JSON.read_text())
    joined = " ".join(w["w"] for w in words)
    last_word_end = float(words[-1]["e"])
    vo_onset_s = float(words[0]["s"])
    print(f"Spoken words: {len(words)} | VO: {vo_onset_s:.2f}-{last_word_end:.2f} s | Total: {TOTAL_S:.2f} s", flush=True)

    # Verify zero word splits across all 7 cut boundaries
    for shot in SHOT_PLAN[:-1]:
        cut_t = shot["out"]
        for w in words:
            if w["s"] + 0.005 < cut_t < w["e"] - 0.005:
                raise SystemExit(f"Cut at {cut_t:.2f}s splits word {w['w']!r} ({w['s']:.3f}-{w['e']:.3f}s)")
    print("Verified 0 spoken words split across all 7 cut boundaries.", flush=True)

    open_f0 = WORK / "open_f0.png"
    concat_lines = []
    cuts_meta = []
    pool_meta = []
    seen_sources = set()

    for idx, shot in enumerate(SHOT_PLAN):
        piece = WORK / f"piece_{idx:02d}.mp4"
        kind = shot["kind"]
        if kind == "orion_open":
            up = render_orion_open(shot, piece, open_f0)
        elif kind == "sphere_field":
            shift = (20, 40) if shot["row"] == "s02_sphere_dec" else (160, 260)
            up = render_sphere_field(shot, piece, seed_shift=shift)
        elif kind == "video_cover":
            up = render_video_cover(shot, piece)
        elif kind == "still_cover":
            up = render_still_cover(shot, piece)
        elif kind == "moon_field":
            up = render_moon_field(shot, piece)
        elif kind == "match0":
            frames_n = round((shot["out"] - shot["in"]) * FPS)
            raw = load_raw_video_frames(WORK / "piece_00.mp4", offset=0.0, frames_n=frames_n, sw=W, sh=H)
            pipe_frames(raw, piece)
            up = 1.0
        else:
            raise ValueError(f"Unknown shot kind: {kind}")

        concat_lines.append(f"file '{piece.name}'")
        cuts_meta.append({
            "row": shot["row"],
            "timeline_in": shot["in"],
            "timeline_out": shot["out"],
            "source": shot["source"],
            "credit": shot["credit"],
            "on_screen_credit": shot["on_screen_credit"],
            "upscale": up,
            "video": bool(shot["video"]),
            "framing": {"offset": shot["offset"]},
        })
        if shot["source"] not in seen_sources:
            seen_sources.add(shot["source"])
            pool_meta.append({
                "id": Path(shot["source"]).stem,
                "file": shot["source"],
                "file_id": shot["source"],
                "source": shot["source"],
                "title": shot["title"],
                "credit": shot["credit"],
                "licence": shot["licence"],
                "source_page": shot["source_page"],
            })
        print(f"  rendered {shot['row']} ({shot['in']:.2f}-{shot['out']:.2f} s) upscale={up} on_screen_credit={shot['on_screen_credit']!r}", flush=True)

    (WORK / "list.txt").write_text("\n".join(concat_lines) + "\n")
    pic_mp4 = WORK / "picture.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(WORK / "list.txt"), "-c", "copy", str(pic_mp4)])

    hook_info = make_hook(WORK / "hook.png")
    title_info = make_title(WORK / "title.png")
    end_info = make_end(WORK / "end_card.png")
    teach_info = make_teach(WORK / "teach.png")
    caps = caption_chunks(words, last_word_end)
    for i, c in enumerate(caps):
        c["bbox"] = make_caption(WORK / f"cap_{i:02d}.png", c["text"])

    aud = build_audio(WORK, TOTAL_S)
    cal_wav, aac_i, aac_tp = calibrate_aac_wav(WORK, WORK / "mix.wav", TOTAL_S)
    aud["aac_lufs"] = aac_i
    aud["aac_tp_dbtp"] = aac_tp
    aud["silences_0_6s_minus35db"] = v02_meta["e1_gate_3"]["silences_0_6s_minus35db"]
    aud["max_acoustic_silence_0_6s"] = v02_meta["e1_gate_3"]["max_acoustic_silence_0_6s_minus35db"]

    final_mp4 = V03_OUT / f"{STEM}.mp4"
    inputs = ["-t", f"{TOTAL_S:.3f}", "-i", str(pic_mp4)]
    for name in ("hook.png", "title.png", "end_card.png", "teach.png"):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_S:.3f}", "-i", str(WORK / name)]
    inputs += ["-i", str(cal_wav)]
    base_idx = 6
    for i in range(len(caps)):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_S:.3f}", "-i", str(WORK / f"cap_{i:02d}.png")]

    fc = [
        f"[0:v]fps={FPS},setsar=1,format=yuv420p[v0]",
        f"[1:v]format=rgba,fade=t=out:st={HOOK_END - 0.25:.2f}:d=0.25:alpha=1[hk]",
        f"[v0][hk]overlay=0:0:enable='gte(t,0)*lt(t,{HOOK_END})'[v1]",
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN:.2f}:d=0.25:alpha=1,fade=t=out:st={TITLE_OUT - 0.25:.2f}:d=0.25:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{TITLE_OUT})'[v2]",
        f"[3:v]format=rgba,fade=t=in:st={END_CARD_IN:.2f}:d=0.20:alpha=1[ec]",
        f"[v2][ec]overlay=0:0:enable='gte(t,{END_CARD_IN})'[v3]",
        f"[4:v]format=rgba,fade=t=in:st={TEACH_IN:.2f}:d={TEACH_FADE:.2f}:alpha=1,fade=t=out:st={TEACH_OUT - TEACH_FADE:.2f}:d={TEACH_FADE:.2f}:alpha=1[th]",
        f"[v3][th]overlay=0:0:enable='gte(t,{TEACH_IN})*lt(t,{TEACH_OUT})'[v4]",
    ]
    last_v = "v4"
    for i, c in enumerate(caps):
        fc.append(f"[{last_v}][{base_idx + i}:v]overlay=0:0:enable='gte(t,{c['s']})*lt(t,{c['e']})'[c{i}]")
        last_v = f"c{i}"
    fc.append(f"[{last_v}]noise=alls=2:allf=t,format=yuv420p[v]")

    run([
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc),
        "-map", "[v]", "-map", "5:a",
        *shorts_encode_args(fps=FPS),
        "-t", f"{TOTAL_S:.3f}", str(final_mp4),
    ])

    # Save sidecar files BEFORE running gate_shorts_open.py
    words_path = V03_OUT / f"{STEM}_words.json"
    transcript_path = V03_OUT / f"{STEM}_transcript.txt"
    cuts_path = V03_OUT / f"{STEM}_cuts.json"
    pool_path = V03_OUT / f"{STEM}_pool.json"
    meta_path = V03_OUT / f"{STEM}_meta.json"
    vo_stem_out = V03_OUT / f"{STEM}_vo.wav"
    sfx_stem_out = V03_OUT / f"{STEM}_sfx.wav"
    bed_stem_out = V03_OUT / f"{STEM}_bed.wav"
    copy_verified(WORK / "stem_vo.wav", vo_stem_out)
    copy_verified(WORK / "stem_sfx.wav", sfx_stem_out)
    copy_verified(WORK / "stem_bed.wav", bed_stem_out)
    assert sha256(vo_stem_out) == EXPECTED_VO_SHA256

    words_path.write_text(json.dumps(words, indent=2) + "\n")
    transcript_path.write_text(joined + "\n")
    cuts_path.write_text(json.dumps(cuts_meta, indent=2) + "\n")
    pool_path.write_text(json.dumps(pool_meta, indent=2, ensure_ascii=False) + "\n")
    meta_payload = {
        "slug": SHORT_SLUG,
        "stem": STEM,
        "film": "029",
        "e1_cohort": True,
        "e1_cut_id": "B",
        "title": SHORT_TITLE,
        "air_date": AIR_DATE,
        "fallback_air_date": FALLBACK_AIR_DATE,
        "test_a": False,
        "parent_long_title": LONG_TITLE,
        "parent_long_video_id": LONG_ID,
        "label_0s": "BETELGEUSE",
        "corner_credits_policy": "ESO segments only (full unaltered ESO credit per J4317/J4012); zero non-ESO corner credits",
        "eso_on_screen_credits": {
            "s01_orion_open": "ESO/B. Tafreshi (twanight.org)",
            "s02_sphere_dec": "ESO/M. Montargès et al.",
            "s03_lasilla_mw": "ESO/S. Brunier",
            "s04_sphere_jan": "ESO/M. Montargès et al.",
            "s08_orion_loop": "ESO/B. Tafreshi (twanight.org)",
        },
        "spoken": joined,
        "vo_onset_s": vo_onset_s,
        "last_word_end_s": last_word_end,
        "duration_s": TOTAL_S,
        "loop_tail_s": round(TOTAL_S - last_word_end, 2),
        "cut_1_s": SHOT_PLAN[0]["out"],
        "e1_gate_2": {
            "first_word_onset_s": vo_onset_s,
            "surprise_word": "dying.",
            "surprise_complete_s": 1.18,
            "raw_4p54_surprise_complete_s": 1.16,
            "ruling_2": RULING_2,
        },
        "e1_gate_3": v02_meta["e1_gate_3"],
        "betelgeuse_track_9x16": {
            "frame_0": list(BETELGEUSE_TRACK_START),
            "frame_end": list(BETELGEUSE_TRACK_END),
            "crop_x": [int(ORION_CROP_X0), int(ORION_CROP_X1)],
        },
        "mid_short_title": {
            "text": LONG_TITLE,
            "rows": TITLE_ROWS,
            "in": TITLE_IN,
            "out": TITLE_OUT,
            "dur_s": round(TITLE_OUT - TITLE_IN, 2),
        },
        "teach_overlay": teach_info,
        "end_card": {
            "start_s": END_CARD_IN,
            "len_s": round(TOTAL_S - END_CARD_IN, 2),
            "text": LONG_TITLE,
            "cta": END_CARD_LINE,
        },
        "words_file": str(words_path),
        "vo": str(vo_stem_out),
        "audio": aud,
    }
    meta_path.write_text(json.dumps(meta_payload, indent=2, ensure_ascii=False) + "\n")

    # Frame 0 (from actual encoded video at 0.04 s) and cover JPEG
    frame0_jpg = V03_OUT / f"{STEM}_frame0.jpg"
    run(["ffmpeg", "-y", "-v", "error", "-ss", "0.04", "-i", str(final_mp4), "-frames:v", "1", "-q:v", "2", str(frame0_jpg)])
    cover_jpg = V03_OUT / f"{STEM}_cover.jpg"
    cover_info = make_cover(cover_jpg, open_f0)

    # 8-shot mid-frame contact sheet
    shot_tiles = []
    for idx, shot in enumerate(SHOT_PLAN):
        mid_t = round((shot["in"] + shot["out"]) / 2.0, 2)
        if idx == 0:
            mid_t = 0.04
        elif idx == 7:
            mid_t = 15.68
        raw_t = sp.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{mid_t:.2f}", "-i", str(final_mp4),
            "-frames:v", "1", "-vf", "scale=360:640", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
        ])
        im_t = Image.frombytes("RGB", (360, 640), raw_t)
        d_t = ImageDraw.Draw(im_t)
        d_t.rectangle((0, 0, 360, 32), fill=(0, 0, 0))
        d_t.text((8, 8), f"{idx+1:02d} {shot['row']} ({mid_t:.2f}s)", fill=(255, 255, 255))
        shot_tiles.append(im_t)
    cols_s = 4
    rows_s = (len(shot_tiles) + cols_s - 1) // cols_s
    sheet_8 = Image.new("RGB", (360 * cols_s, 640 * rows_s), (18, 22, 30))
    for idx, im_t in enumerate(shot_tiles):
        sheet_8.paste(im_t, ((idx % cols_s) * 360, (idx // cols_s) * 640))
    sheet_8_path = V03_OUT / f"{STEM}_review_8shots.jpg"
    sheet_8.save(sheet_8_path, quality=92)

    # Extract full-res key verification frames for visual QA
    proof_times = [
        ("f0_0p04s", 0.04),
        ("s02_2p40s", 2.40),
        ("s03_4p50s", 4.50),
        ("s05_title_9p50s", 9.50),
        ("s06_moon_title_11p20s", 11.20),
        ("s06_moon_clear_12p70s", 12.70),
        ("s07_teach_14p10s", 14.10),
        ("s08_endcard_15p70s", 15.70),
    ]
    for tag, t_s in proof_times:
        run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{t_s:.2f}", "-i", str(final_mp4),
            "-frames:v", "1", "-q:v", "2", str(V03_OUT / f"{STEM}_proof_{tag}.jpg"),
        ])

    # Run all 7 gates
    def run_gate(cmd: list) -> sp.CompletedProcess:
        return sp.run([str(x) for x in cmd], capture_output=True, text=True)

    g_txt = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", final_mp4, "--air-date", AIR_DATE, "--sheet-dir", V03_OUT])
    g_json = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", final_mp4, "--air-date", AIR_DATE, "--sheet-dir", V03_OUT, "--json"])
    (V03_OUT / f"{STEM}_gate.txt").write_text((g_txt.stdout or "") + (g_txt.stderr or ""))
    (V03_OUT / f"{STEM}_gate.json").write_text(g_json.stdout or g_json.stderr)
    print(g_txt.stdout, end="", flush=True)

    tp_f0 = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", frame0_jpg, "--out", V03_OUT / f"{STEM}_frame0_preview.jpg", "--score"])
    tp_cov = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", cover_jpg, "--out", V03_OUT / f"{STEM}_cover_preview.jpg", "--score"])
    (V03_OUT / f"{STEM}_thumb_preview.txt").write_text(
        "=== FRAME 0 ===\n" + (tp_f0.stdout or "") + (tp_f0.stderr or "") +
        "\n=== COVER ===\n" + (tp_cov.stdout or "") + (tp_cov.stderr or "")
    )
    print(tp_f0.stdout, end="", flush=True)
    print(tp_cov.stdout, end="", flush=True)

    sfx_res = run_gate([
        sys.executable, REPO / "scripts/sfx_kit.py", "level",
        "--vo", vo_stem_out, "--sfx", sfx_stem_out, "--bed", bed_stem_out,
        "--minutes", f"{TOTAL_S / 60:.3f}",
        "--out", V03_OUT / f"{STEM}_sfx_level.json",
    ])
    (V03_OUT / f"{STEM}_sfx.txt").write_text((sfx_res.stdout or "") + (sfx_res.stderr or ""))
    print(sfx_res.stdout, end="", flush=True)

    local_film = REPO / "02_Video-Projects" / "029_Is-Betelgeuse-About-To-Explode"
    local_bed = local_film / "05_Music" / "betelgeuse_score_bed_v01.mp3"
    mg_film = local_film if local_bed.exists() else NAS_FILM
    mg_bed = local_bed if local_bed.exists() else BED_MP3
    mg_res = run_gate([
        sys.executable, REPO / "scripts/music_gate.py", mg_film,
        "--bed", mg_bed, "--video", final_mp4,
        "--out", V03_OUT / f"{STEM}_music_gate.json",
    ])
    (V03_OUT / f"{STEM}_music_gate.txt").write_text((mg_res.stdout or "") + (mg_res.stderr or ""))
    print(mg_res.stdout, end="", flush=True)

    pg_res = run_gate([
        sys.executable, REPO / "scripts/polish_gate.py", final_mp4,
        "--cuts", cuts_path,
        "--out", V03_OUT / f"{STEM}_polish_gate.json",
    ])
    (V03_OUT / f"{STEM}_polish_gate.txt").write_text((pg_res.stdout or "") + (pg_res.stderr or ""))
    print(pg_res.stdout, end="", flush=True)

    pqa_dir = V03_OUT / f"{STEM}_picture_qa"
    pqa_res = run_gate([
        sys.executable, REPO / "scripts/picture_qa.py", final_mp4,
        "--cuts", cuts_path, "--pool", pool_path, "--out-dir", pqa_dir,
    ])
    (V03_OUT / f"{STEM}_picture_qa.txt").write_text((pqa_res.stdout or "") + (pqa_res.stderr or ""))
    print(pqa_res.stdout, end="", flush=True)

    # Copy this assembler script itself to NAS 10_Shorts/029_e1_betelgeuse_v03/ (F4)
    copy_verified(Path(__file__).resolve(), V03_DIR / Path(__file__).name)

    summary = {
        "stem": STEM,
        "film": "029",
        "e1_cohort": True,
        "title": SHORT_TITLE,
        "parent_long_title": LONG_TITLE,
        "parent_long_video_id": LONG_ID,
        "mp4_path": str(final_mp4),
        "mp4_sha256": sha256(final_mp4),
        "frame0_jpg_sha256": sha256(frame0_jpg),
        "cover_jpg_sha256": sha256(cover_jpg),
        "vo_stem_sha256": sha256(vo_stem_out),
        "bed_source_sha256": bed_sha,
        "assembler_sha256": sha256(Path(__file__).resolve()),
        "duration_s": TOTAL_S,
        "words_count": len(words),
        "vo_onset_s": vo_onset_s,
        "surprise_complete_s": 1.18,
        "ruling_2": RULING_2,
        "last_word_end_s": last_word_end,
        "tail_gap_s": round(TOTAL_S - last_word_end, 2),
        "cut_1_s": SHOT_PLAN[0]["out"],
        "audio": aud,
        "hook": hook_info,
        "title_banner": title_info,
        "end_card": end_info,
        "teach": teach_info,
        "cover": cover_info,
        "gates": {
            "gate_shorts_open_rc": g_txt.returncode,
            "thumb_preview_frame0_rc": tp_f0.returncode,
            "thumb_preview_cover_rc": tp_cov.returncode,
            "sfx_level_rc": sfx_res.returncode,
            "music_gate_rc": mg_res.returncode,
            "polish_gate_rc": pg_res.returncode,
            "picture_qa_rc": pqa_res.returncode,
        },
    }
    (V03_OUT / f"{STEM}_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print("SUMMARY GATES:", json.dumps(summary["gates"], indent=2), flush=True)
    if any(v != 0 for v in summary["gates"].values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
