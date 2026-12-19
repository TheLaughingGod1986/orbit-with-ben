#!/usr/bin/env python3
"""033 Uranus - Short #4 v05 (J6391: v04 with the 9.00-12.35 s long-title card and the end card set to the long's
live title "Uranus Facts: What Knocked This Planet Onto Its Side?"; same footage, words, captions, SFX, bed;
air date 2027-01-18). Based on v04 (J6366, Chief FIX of v03 in jobs/reviews/J6365/CHIEF_RULING.md): Miranda ten-minute cliff.
Lifts VO 533.25-540.95, 552.42-560.10, 560.85-569.55 of uranus_vo_v01.wav. No spend, no upload, no UAT staging.

v04 changes: native 1080x1920 canyon-depth scale graphic (M05, 12.42-15.60 s), title out 12.35 s, no second
overlay; Miranda plates graded with the C1 soft-knee lift only (no luma-keyed starfield inside the moon; stars
only in exterior space found by flood fill from the plate border); every shot <= 3.90 s on word gaps.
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
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

Image.MAX_IMAGE_PIXELS = None

HERE = Path("/Users/benjaminoats/YouTube/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts")
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
NAS_FILM = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
    "033_Why-This-Planet-Has-21-Year-Winters"
)
NAS_HARV = NAS_FILM / "03_Reference-Material" / "harvest_J2299_v01"
NAS_CLIPS = NAS_FILM / "04_Generated-Clips"
NAS_SHORTS = NAS_FILM / "10_Shorts"
NAS_SUB_OUT = NAS_SHORTS / "033_short04_miranda_cliff" / "06_Final-Exports" / "v05"

GFX_NAS = NAS_CLIPS / "J6366_code_graphics_v01" / "code_graphic_033_short04_canyon_depth.mp4"
VO_WAV = NAS_FILM / "02_Voiceover" / "uranus_vo_v01.wav"
EXPECTED_VO_SHA256 = "3d73576e0c20be9030546db7bc71ea0107602d5e5fbdde37cba28c7d5b43f460"
STT_JSON = NAS_FILM / "02_Voiceover" / "stt" / "uranus_vo_v01" / "stt_raw.json"
BED_MP3 = NAS_FILM / "05_Music" / "uranus_score_bed_v01.mp3"
KIT_DIR = NAS_FILM / "06_Sound-Effects" / "kit_v01"

WORK = Path("/Volumes/MiniWork/scratch/033_short4_miranda_work_v05")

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
LINE_H = round(BAND_H * 0.115)      # 70 px

FONT_BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

WHITE = (255, 255, 255, 255)
YELLOW = (255, 224, 0, 255)         # #FFE000
CYAN = (110, 225, 250, 255)
ORANGE_CORE = (255, 145, 45, 255)
NAVY_FLOOR = np.array([28.0, 38.0, 58.0], dtype=np.float32)

STEM = "033_short04_miranda_cliff_v05"
SHORT_SLUG = "033_short04_miranda_cliff"
SHORT_TITLE = "Why Would a Rock Fall for 10 Minutes on Miranda?"
ALT_TITLE = "How Deep Are the Cliffs on Uranus's Moon Miranda?"
AIR_DATE = "2027-01-18"  # Chief ruling J6391: slot 2027-01-18T11:30:00Z
LONG_TITLE = "Uranus Facts: What Knocked This Planet Onto Its Side?"  # live API read 19 Dec 2026 00:59Z (oASsmqZfWU4, J6391)

TITLE_ROWS = [  # the long's exact title on screen at 9-14 s (brief J4282, STUDIO_PLAYBOOK)
    "Uranus Facts:",
    "What Knocked This",
    "Planet Onto Its Side?",
]
END_CARD_LINE = "Full film on the channel"
END_ROWS = [
    ("Uranus Facts:", WHITE),
    ("What Knocked This", WHITE),
    ("Planet Onto Its Side?", WHITE),
    (END_CARD_LINE, YELLOW),
]
HOOK_ROWS = [("10-MINUTE", WHITE), ("DROP", YELLOW)]
COVER_ROWS = [("10-MINUTE", WHITE), ("CLIFF", YELLOW)]

HOOK_END = 2.00
TITLE_IN, TITLE_OUT = 9.00, 12.35   # out before M05 (12.42) so the long title never overlaps the graphic
GFX_IN, GFX_OUT = 12.42, 15.60       # the Short's one Teach-on-screen number object ("12 times as deep ... Grand Canyon.")

# Spoken VO segments from uranus_vo_v01.wav (STT-aligned, 62 words, three whole sentences in the long's order):
VO_SEGMENTS = [
    (533.250, 540.950),   # "Miranda is only one-seventh ... tectonic activity." (RMS onset 533.30, tail out by 540.90)
    (552.420, 560.100),   # "Carving across ... Earth's Grand Canyon." (onset 552.49, tail ~559.95)
    (560.850, 569.550),   # "Because of Miranda's low gravity ... foot of the cliff." (onset 560.89, tail ~569.42)
]
VO_LEAD_S = 0.06
VO_GAPS = [0.18, 0.18]
TOTAL_S = 24.80               # 620 frames; last word ends 24.29, 0.51 s tail
END_CARD_IN = 24.32

GFX_FILE = "code_graphic_033_short04_canyon_depth.mp4"
GFX_SHA256 = "f00f5226138e34f2155706cbaa8309cdc883d2b3529c9b4f0c3346b5de584426"  # J6366 v04 graphic
# v04 shot plan: 8 body rows, every cut on a word gap, every shot <= 3.90 s. Stills are recorded as stills
# (video False, no offset). PIA01490 appears twice (whole disc at 0 s, interior crop at 15.6 s: limit 2);
# PIA00044 is one run of two crops (wide scarp field, then the cliff face). PIA01354 (surface cut by its own
# top and bottom edges, cannot fill 9:16 under 2.35x) is no longer used.
# view: (cx0, cy0, s0) -> (cx1, cy1, s1): plate point at frame centre and plate->frame scale; ext_thr: max(RGB)
# below which border-connected pixels count as exterior space (stars); None = no exterior (all rock).
SHOT_PLAN = [
    {"row": "M01", "in": 0.00, "out": 2.12, "kind": "plate", "source": "PIA01490.jpg", "title": "Voyager 2 south polar mosaic of Miranda (frame 0)", "view": (800, 790, 1.42, 812, 782, 1.62), "ext_thr": 22, "ease": False},
    {"row": "M02", "in": 2.12, "out": 5.94, "kind": "plate", "source": "PIA00042.jpg", "title": "Voyager 2 Miranda colour view", "view": (325, 300, 1.70, 330, 296, 1.80), "ext_thr": 72},
    {"row": "M03", "in": 5.94, "out": 9.70, "kind": "plate", "source": "PIA18185.jpg", "title": "Voyager 2 Miranda icy face mosaic", "view": (286, 287, 1.70, 280, 283, 1.82), "ext_thr": 48},
    {"row": "M04", "in": 9.70, "out": 12.42, "kind": "plate", "source": "PIA00141.jpg", "title": "Voyager 2 Miranda fault canyons", "view": (500, 287, 1.92, 510, 307, 2.00), "ext_thr": 22},
    {"row": "M05", "in": 12.42, "out": 15.60, "kind": "graphic", "source": GFX_FILE, "title": "Miranda canyon depth vs Grand Canyon (native 9:16 scale bars)", "offset": 0.0, "video": True},
    {"row": "M06", "in": 15.60, "out": 19.30, "kind": "plate", "source": "PIA01490.jpg", "title": "Miranda ridged coronae, closer", "view": (1000, 760, 1.92, 1000, 760, 1.98), "ext_thr": 22},
    {"row": "M07", "in": 19.30, "out": 21.50, "kind": "plate", "source": "PIA00044.jpg", "title": "Voyager 2 Verona Rupes scarp field", "view": (330, 501, 1.92, 350, 501, 1.98), "ext_thr": None},
    {"row": "M08", "in": 21.50, "out": 24.32, "kind": "plate", "source": "PIA00044.jpg", "title": "Verona Rupes cliff face, closer", "view": (700, 501, 1.92, 690, 505, 1.99), "ext_thr": None},
    {"row": "M01_loop", "in": 24.32, "out": 24.80, "kind": "match0", "source": "frame0_hold_033_short04_miranda_cliff.png", "title": "Opening shot replayed for the loop", "offset": 0.0, "video": True},
]


def run(cmd: list) -> None:
    sp.run([str(c) for c in cmd], check=True)


def copy_verified(src: Path, dst: Path) -> str:
    """Unlink any existing destination, copy, and verify SHA-256 (J4282 ruling item 4)."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    shutil.copy2(src, dst)
    h = sha256(src)
    if dst.stat().st_size <= 0 or sha256(dst) != h:
        raise SystemExit(f"copy mismatch: {dst}")
    return h


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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


def silence(n: int) -> np.ndarray:
    return np.zeros((max(0, n), 2), dtype=np.float32)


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


def build_voice_plan() -> tuple[list[dict], list[dict], float]:
    stt = json.loads(STT_JSON.read_text())
    raw_words = [w for w in stt["words"] if w.get("text", "").strip()]
    slices = []
    words = []
    local = VO_LEAD_S
    for si, (a, b) in enumerate(VO_SEGMENTS):
        dur_s = round(b - a, 3)
        slices.append({"a": a, "b": b, "local": round(local, 3)})
        for w in raw_words:
            if w["end"] <= a + 0.005 or w["start"] >= b - 0.005:
                continue
            s = round(w["start"] - a + local, 3)
            e = round(min(b, w["end"]) - a + local, 3)
            txt = w["text"].strip()
            words.append({"text": txt, "w": txt, "s": s, "e": e, "start": s, "end": e})
        local = round(local + dur_s, 3)
        if si < len(VO_GAPS):
            local = round(local + VO_GAPS[si], 3)
    last_word_end = words[-1]["e"]
    return slices, words, last_word_end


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


def load_raw_video_frames(src: Path, offset: float, frames_n: int, sw: int = 1920, sh: int = 1080, speed: float = 1.0) -> list[Image.Image]:
    dur_need = (frames_n / FPS) * speed + 0.6
    vf = f"setpts={1.0/speed:.4f}*PTS,fps={FPS},scale={sw}:{sh}:flags=lanczos"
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
        chunk = raw[i * fb:(i + 1) * fb]
        if len(chunk) < fb:
            chunk = raw[-fb:]
        out.append(Image.frombytes("RGB", (sw, sh), chunk))
    return out


KNEE = 128.0          # pixels with max(R,G,B) >= KNEE are untouched
FLOOR_MAX = 58.0      # lifted max(R,G,B) at pure black (V = 0.227 > 0.18)
_KB = FLOOR_MAX / (KNEE * KNEE)
_KA = 1.0 - 2.0 * FLOOR_MAX / KNEE
NAVY_TINT = NAVY_FLOOR / FLOOR_MAX   # (0.48, 0.66, 1.0): shadows lift toward house navy


def lift_navy_floor(arr: np.ndarray) -> np.ndarray:
    """Smooth C1 soft-knee shadow lift (J4307 fix 1; replaces v02's hard mx<54 snap to flat NAVY_FLOOR).

    Target max m'(x) = 58 + a*x + b*x^2 for x < 128 (m'(128) = 128, slope 1 there), identity above.
    The lift (m' - x) is added along the navy tint, so shading stays continuous: no flat patches,
    no contour edge. A final continuous top-up guarantees max(R,G,B) >= 58 (near_black 0%, visor 0)."""
    arr = np.asarray(arr, dtype=np.float32)
    mx = arr.max(axis=2, keepdims=True)
    x = np.clip(mx, 0.0, KNEE)
    target = np.where(mx < KNEE, FLOOR_MAX + _KA * x + _KB * x * x, mx)
    out = arr + (target - mx) * NAVY_TINT
    short = np.clip(FLOOR_MAX - out.max(axis=2, keepdims=True), 0.0, None)
    return out + short * NAVY_TINT


_PLATES: dict = {}
_STARS: np.ndarray | None = None


def star_field() -> np.ndarray:
    """Clean dark space: lifted house navy with a faint vertical gradient and sparse small neutral stars.
    No JWST nebula texture (no purple-green blotches). Used ONLY where a plate shows exterior space."""
    global _STARS
    if _STARS is None:
        yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
        base = NAVY_FLOOR[None, None, :] * (1.04 - 0.08 * yy) * np.ones((H, W, 3), np.float32)
        rng = np.random.default_rng(6366)
        for _ in range(900):
            y, x = int(rng.integers(2, H - 3)), int(rng.integers(2, W - 3))
            b = float(rng.uniform(70.0, 170.0)) if rng.random() < 0.85 else float(rng.uniform(170.0, 230.0))
            sz = 1 if rng.random() < 0.7 else 2
            base[y:y + sz, x:x + sz] = np.maximum(base[y:y + sz, x:x + sz], np.array([b * 0.94, b * 0.97, b], np.float32))
        _STARS = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
        _STARS = np.asarray(_STARS, dtype=np.float32)
    return _STARS


def load_plate(name: str, ext_thr):
    """Plate RGB + rock alpha (plate coords). Exterior space = dark pixels connected to the plate border
    (flood fill), so dark craters and canyon shadows INSIDE the moon stay rock. Plate edges feather 20 px."""
    key = (name, ext_thr)
    if key in _PLATES:
        return _PLATES[key]
    im = Image.open(NAS_HARV / name).convert("RGB")
    pw, ph = im.size
    if ext_thr is None:
        ext = np.zeros((ph, pw), np.float32)
    else:
        dark = (np.asarray(im, dtype=np.float32).max(axis=2) < ext_thr).astype(np.uint8) * 255
        m = Image.fromarray(255 - dark).copy()    # dark -> 0, rock -> 255 (copy: fromarray buffers are read-only to floodfill)
        border = [(x, 0) for x in range(pw)] + [(x, ph - 1) for x in range(pw)] + \
                 [(0, y) for y in range(ph)] + [(pw - 1, y) for y in range(ph)]
        for xy in border:
            if m.getpixel(xy) == 0:
                ImageDraw.floodfill(m, xy, 128)
        ext = (np.asarray(m) == 128).astype(np.float32)
        ext = np.asarray(Image.fromarray((ext * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.0)), np.float32) / 255.0
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    edge = np.minimum(np.minimum(xx, pw - 1 - xx), np.minimum(yy, ph - 1 - yy))
    feather = np.clip(edge / 20.0, 0.0, 1.0) if ext_thr is not None else np.ones_like(edge)  # full-frame plates: no edge fade
    rock = (1.0 - ext) * feather
    alpha = Image.fromarray(np.clip(rock * 255.0, 0, 255).astype(np.uint8))
    _PLATES[key] = (im, alpha)
    return _PLATES[key]


def view_frame(im: Image.Image, alpha: Image.Image, cx: float, cy: float, sc: float, darken: float = 1.0) -> Image.Image:
    """Frame centre shows plate point (cx, cy) at plate->frame scale sc. Rock gets only the C1 soft-knee lift;
    exterior space and anything off the plate show the clean star field."""
    data = (1.0 / sc, 0.0, cx - (W / 2) / sc, 0.0, 1.0 / sc, cy - (H / 2) / sc)
    rgb = im.transform((W, H), Image.Transform.AFFINE, data, resample=Image.Resampling.BICUBIC, fillcolor=(0, 0, 0))
    im_alpha = alpha.transform((W, H), Image.Transform.AFFINE, data, resample=Image.Resampling.BILINEAR, fillcolor=0)
    if sc > 1.0:
        rgb = rgb.filter(ImageFilter.UnsharpMask(radius=2.0, percent=110, threshold=2))
    rock = lift_navy_floor(np.asarray(rgb, dtype=np.float32) * darken)
    k = (np.asarray(im_alpha, dtype=np.float32) / 255.0)[:, :, None]
    out = rock * k + star_field() * (1.0 - k)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def render_plate(shot: dict, dest: Path) -> float:
    frames_n = round((shot["out"] - shot["in"]) * FPS)
    im, alpha = load_plate(shot["source"], shot["ext_thr"])
    cx0, cy0, s0, cx1, cy1, s1 = shot["view"]
    frames = []
    for i in range(frames_n):
        u = i / max(1, frames_n - 1)
        e = (0.5 - 0.5 * math.cos(math.pi * u)) if shot.get("ease", True) else u   # M01: linear, already moving at frame 0
        frames.append(view_frame(im, alpha, cx0 + (cx1 - cx0) * e, cy0 + (cy1 - cy0) * e, s0 + (s1 - s0) * e))
    pipe_frames(frames, dest)
    return round(max(1.0, s0, s1), 2)


GFX_BARS = [  # (label, colour, bar length as a share of the full 12x bar)
    ("GRAND CANYON", WHITE, ORANGE_CORE, 1.0 / 12.0),
    ("MIRANDA · 12×", YELLOW, CYAN, 1.0),
]


def render_canyon_graphic(dest: Path) -> None:
    """Native 1080x1920 animated scale bars over a darkened, lifted Miranda surface (PIA01490, slow push).
    Everything sits between y 330 and 900, well above the captions (y >= 1300) and inside the frame."""
    frames_n = round((GFX_OUT - GFX_IN) * FPS)
    im, alpha = load_plate("PIA01490.jpg", 22)
    f = ImageFont.truetype(FONT_BLACK, 96)
    x0, full = 90, 720          # bar stays under ~67% of the width: a full-width bar edge reads as a split-panel seam
    rows_y = [(360, 470), (640, 750)]          # (label top, bar top)
    bar_h = 96
    BAR_PROFILE = np.zeros(H, np.float32)
    for by in (yb for _, yb in rows_y):
        yy = np.arange(-12, bar_h + 12, dtype=np.float32)
        BAR_PROFILE[by - 12:by + bar_h + 12] = np.maximum(BAR_PROFILE[by - 12:by + bar_h + 12], np.sin(np.pi * (yy + 12) / (bar_h + 24)) ** 0.8)
    frames = []
    for i in range(frames_n):
        t = i / FPS
        u = i / max(1, frames_n - 1)
        bg = view_frame(im, alpha, 820 + 30 * u, 700 - 20 * u, 1.24 + 0.06 * u, darken=0.62).convert("RGBA")
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for k, ((label, lcol, bcol, share), (ly, by)) in enumerate(zip(GFX_BARS, rows_y)):
            a_in = min(1.0, max(0.0, (t - 0.04 * k) / 0.30))
            fill = (lcol[0], lcol[1], lcol[2], int(255 * a_in))
            d.text((x0, ly), label, font=f, fill=fill, stroke_width=6, stroke_fill=(16, 26, 46, int(255 * a_in)))
        bars = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bars)
        for k, ((label, lcol, bcol, share), (ly, by)) in enumerate(zip(GFX_BARS, rows_y)):
            g0, g1 = (0.05, 0.45) if k == 0 else (0.20, 1.40)
            g = min(1.0, max(0.0, (t - g0) / (g1 - g0)))
            ln = max(0, int(round(full * share * (0.5 - 0.5 * math.cos(math.pi * g)))))
            if ln >= 8:
                bd.rounded_rectangle((x0, by, x0 + ln, by + bar_h), radius=30, fill=(bcol[0], bcol[1], bcol[2], 255))
        bars = bars.filter(ImageFilter.GaussianBlur(4))
        ba = np.asarray(bars, dtype=np.float32).copy()
        ba[:, :, 3] *= BAR_PROFILE[:, None]                              # glow stripe: no straight top/bottom seam
        bg.alpha_composite(Image.fromarray(ba.clip(0, 255).astype(np.uint8)))
        bg.alpha_composite(lay)
        frames.append(bg.convert("RGB"))
    pipe_frames(frames, dest)


def render_standard_shot(shot: dict, dest: Path, open_f0: Path) -> float:
    kind = shot["kind"]
    if kind == "match0":
        frames_n = round((shot["out"] - shot["in"]) * FPS)
        raw = load_raw_video_frames(WORK / "piece_00.mp4", offset=0.0, frames_n=frames_n, sw=W, sh=H, speed=1.0)
        pipe_frames(raw, dest)
        return 1.0
    if kind == "plate":
        return render_plate(shot, dest)
    if kind == "graphic":
        # v05 (J6391): reuse the v04 graphic byte-for-byte; never rewrite the NAS copy.
        if sha256(GFX_NAS) != GFX_SHA256:
            raise SystemExit(f"graphic sha256 mismatch: {GFX_NAS}")
        shutil.copy2(GFX_NAS, dest)
        return 1.0
    raise ValueError(f"Unknown shot kind: {kind}")


def make_hook(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(H * 0.082 / 0.72)
    if f.size > 132:
        f = ImageFont.truetype(FONT_BLACK, 132)
    while max(d.textlength(t, font=f) for t, _ in HOOK_ROWS) > W * 0.84:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y = 220
    boxes = []
    for t, c in HOOK_ROWS:
        boxes.append(centred(d, y, t, f, c, stroke=7))
        y += lh
    im.save(dest)
    return {"text": " / ".join(t for t, _ in HOOK_ROWS), "font_px": f.size, "bboxes": boxes}


def make_title(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.90)
    while max(d.textlength(r, font=f) for r in TITLE_ROWS) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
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
    return {"font_px": f.size, "rows": placed, "joined": " ".join(TITLE_ROWS)}


def make_end(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.82)
    while max(d.textlength(r, font=f) for r, _ in END_ROWS) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    gap = d.textbbox((0, 0), "Hg", font=f)[3] + 10
    y = BAND_Y0 + (BAND_H - gap * len(END_ROWS)) // 2
    placed = []
    for r, col in END_ROWS:
        bb = centred(d, y, r, f, col, stroke=6)
        if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
            raise SystemExit(f"end card outside 16:9 band: {r} {bb}")
        placed.append({"text": r, "bbox": bb})
        y += gap
    im.save(dest)
    return {"font_px": f.size, "rows": placed, "long_title": LONG_TITLE}


def make_caption(dest: Path, text: str) -> list[int]:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.90)
    shown = text.upper()
    while d.textlength(shown, font=f) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    bb = centred(d, BAND_Y1 + 36, shown, f, WHITE, stroke=6)
    im.save(dest)
    return bb


def caption_chunks(words: list[dict], vo_end: float) -> list[dict]:
    chunks, cur = [], []
    for w in words:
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
        end = min(nxt, c[-1]["e"] + 0.35, vo_end)
        text = " ".join(x["w"] for x in c).rstrip(",.")
        if end <= TITLE_IN or start >= TITLE_OUT:
            if TITLE_IN < start < TITLE_OUT:
                continue
            if start < TITLE_OUT < end:
                start = TITLE_OUT
            if end - start >= 0.18 and start < vo_end:
                out.append({"text": text, "s": round(start, 2), "e": round(min(end, vo_end), 2)})
        else:
            if start < TITLE_IN - 0.05 and TITLE_IN - start >= 0.18:
                out.append({"text": text, "s": round(start, 2), "e": round(min(end, TITLE_IN), 2)})
            if end > TITLE_OUT + 0.05:
                out.append({"text": text, "s": round(max(start, TITLE_OUT), 2), "e": round(min(end, vo_end), 2)})
    return [c for c in out if c["e"] - c["s"] >= 0.18]


def make_cover(dest: Path, f0_png: Path) -> dict:
    im = Image.open(f0_png).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.24)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    d = ImageDraw.Draw(im)
    size = 72
    while size < 128:
        trial = ImageFont.truetype(FONT_BLACK, size + 2)
        if max(d.textlength(r, font=trial) for r, _ in COVER_ROWS) > W * 0.78:
            break
        size += 2
    f = ImageFont.truetype(FONT_BLACK, size)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y = BAND_Y0 + (BAND_H - lh * len(COVER_ROWS)) // 2
    boxes = []
    for r, col in COVER_ROWS:
        bb = centred(d, y, r, f, col, stroke=8)
        if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
            raise SystemExit(f"cover text outside 16:9 band: {r} {bb}")
        boxes.append(bb)
        y += lh
    im.save(dest, quality=94, subsampling=0)
    return {"file": str(dest), "rows": [r for r, _ in COVER_ROWS], "font_px": size, "bboxes": boxes}


def build_audio(work: Path, slices: list[dict], total: float) -> dict:
    parts = []
    cursor = 0.0
    for i, sl in enumerate(slices):
        gap_n = int(round((sl["local"] - cursor) * SR))
        if gap_n > 0:
            parts.append(silence(gap_n))
        seg = sl["b"] - sl["a"]
        p = work / f"vo_{i}.wav"
        run([
            "ffmpeg", "-y", "-v", "error", "-i", str(VO_WAV),
            "-ss", f"{sl['a']:.3f}", "-t", f"{seg:.3f}",
            "-ar", str(SR), "-ac", "2", str(p),
        ])
        wav_seg = read_wav(p)
        # Apply micro 8 ms cosine fade at slice edges to guarantee zero click
        fade_len = min(int(0.008 * SR), len(wav_seg) // 4)
        if fade_len > 1:
            ramp = (0.5 - 0.5 * np.cos(np.pi * np.linspace(0.0, 1.0, fade_len, dtype=np.float32)))[:, None]
            wav_seg[:fade_len] *= ramp
            wav_seg[-fade_len:] *= ramp[::-1]
        parts.append(wav_seg)
        cursor = sl["local"] + seg
    vo = np.concatenate(parts, axis=0)
    n = int(round(total * SR))
    if len(vo) < n:
        vo = np.concatenate([vo, silence(n - len(vo))], axis=0)
    vo = vo[:n]
    raw = work / "stem_vo_raw.wav"
    write_wav(vo, raw)
    vo_wav = work / "stem_vo.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(raw),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", str(SR), "-ac", "2", "-t", f"{total:.3f}", str(vo_wav),
    ])
    vo_norm = read_wav(vo_wav)[:n]
    if len(vo_norm) < n:
        vo_norm = np.pad(vo_norm, ((0, n - len(vo_norm)), (0, 0)))
    write_wav(vo_norm, vo_wav)
    vo_m, vo_i = sfx_kit.ebur128(vo_wav)
    vo_m_arr = np.array(vo_m)
    speaking = (vo_m_arr > sfx_kit.SILENT) & (vo_m_arr >= vo_i - sfx_kit.SPEAKING_WITHIN)

    # Use Ch 5 explain section (444.70 s) of uranus_score_bed_v01.mp3
    bed_raw = work / "stem_bed_raw.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-ss", "444.70", "-t", f"{total:.3f}",
        "-i", str(BED_MP3),
        "-af", f"afade=t=in:d=0.10,afade=t=out:st={total - 0.45:.3f}:d=0.45",
        "-ar", str(SR), "-ac", "2", str(bed_raw),
    ])
    bed = read_wav(bed_raw)[:n]
    if len(bed) < n:
        bed = np.pad(bed, ((0, n - len(bed)), (0, 0)))
    _, bi0 = sfx_kit.ebur128(bed_raw)
    bed *= 10 ** (((vo_i - 16.0) - bi0) / 20)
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
        if not (delta[speaking[:m]] < 10.5).any() and not (bm_arr[~speaking[:m]] > vo_i - 11).any():
            break
        held = np.array([need[max(0, i - 3):min(m, i + 4)].max() for i in range(m)])
        duck[:m] = np.minimum(duck[:m] + held, 18)
        env = np.convolve(np.interp(T, grid, duck, left=0, right=0), np.ones(k) / k, mode="same")
        write_wav(bed * (10 ** (-env / 20))[:, None], bed_wav)

    hits = [
        ("whoosh", 0.00, -6.0),
        ("rumble", 0.30, -10.0),
        ("tick", TITLE_IN, -8.0),
        ("tick", GFX_IN + 0.06, -8.0),     # scale labels land
        ("tick", GFX_IN + 1.40, -8.5),     # Miranda bar reaches 12x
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
            sfx[i0:i1] += sample[:i1 - i0]
    sfx_wav = work / "stem_sfx.wav"
    write_wav(sfx, sfx_wav)
    _sm, si = sfx_kit.ebur128(sfx_wav)
    if si > vo_i - 22:
        sfx *= 10 ** ((vo_i - 22 - si) / 20)
        write_wav(sfx, sfx_wav)
    for _ in range(6):
        sm, _si = sfx_kit.ebur128(sfx_wav)
        m = min(len(vo_m), len(sm))
        sm_arr = np.array(sm[:m])
        over = np.where(~speaking[:m], sm_arr - (vo_i - 8), 0)
        under = np.where(speaking[:m], 12.5 - (vo_m_arr[:m] - sm_arr), 0)
        worst = max(float(over.max()), float(under.max()))
        if worst <= 0:
            break
        sfx *= 10 ** (-(worst + 1) / 20)
        write_wav(sfx, sfx_wav)

    mix_raw = work / "mix_raw.wav"
    write_wav(read_wav(vo_wav)[:n] + read_wav(bed_wav)[:n] + sfx[:n], mix_raw)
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
    vo_sha = sha256(VO_WAV)
    if vo_sha != EXPECTED_VO_SHA256:
        raise SystemExit(f"VO sha256 mismatch: {vo_sha} != {EXPECTED_VO_SHA256}")
    print(f"Verified locked VO SHA-256: {vo_sha}", flush=True)

    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    NAS_SUB_OUT.mkdir(parents=True, exist_ok=True)

    slices, words, last_word_end = build_voice_plan()
    joined = " ".join(w["w"] for w in words)
    print(f"Spoken words: {len(words)} | VO: {VO_LEAD_S:.2f}-{last_word_end:.2f} s | Total: {TOTAL_S:.2f} s", flush=True)

    # Verify zero word splits across all shot boundaries
    for shot in SHOT_PLAN[:-1]:
        cut_t = shot["out"]
        for w in words:
            if w["s"] + 0.005 < cut_t < w["e"] - 0.005:
                raise SystemExit(f"Cut at {cut_t:.2f}s splits word {w['w']!r} ({w['s']:.3f}-{w['e']:.3f}s)")
    print(f"Verified 0 spoken words split across all {len(SHOT_PLAN) - 1} cut boundaries.", flush=True)

    open_f0 = WORK / "open_f0.png"
    concat_lines = []
    cuts_meta = []
    pool_meta = []
    seen_sources = set()

    for idx, shot in enumerate(SHOT_PLAN):
        piece = WORK / f"piece_{idx:02d}.mp4"
        up = render_standard_shot(shot, piece, open_f0)
        if idx == 0 and not open_f0.exists():
            run(["ffmpeg", "-y", "-v", "error", "-i", str(piece), "-frames:v", "1", str(open_f0)])
        concat_lines.append(f"file '{piece.name}'")
        c_entry = {
            "row": shot["row"],
            "timeline_in": shot["in"],
            "timeline_out": shot["out"],
            "source": shot["source"],
            "upscale": up,
            "video": bool(shot.get("video", False)),
            "framing": {"offset": shot["offset"]} if shot.get("offset") is not None else {"crop": "9:16 full-bleed", "view": list(shot.get("view", []))},
        }
        cuts_meta.append(c_entry)
        if shot["source"] not in seen_sources:
            seen_sources.add(shot["source"])
            pool_meta.append({
                "id": Path(shot["source"]).stem,
                "file": shot["source"],
                "file_id": shot["source"],
                "source": shot["source"],
                "title": shot["title"],
            })
        print(f"  rendered {shot['row']} ({shot['in']:.2f}-{shot['out']:.2f} s) upscale={up}", flush=True)

    (WORK / "list.txt").write_text("\n".join(concat_lines) + "\n")
    pic_mp4 = WORK / "picture.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(WORK / "list.txt"), "-c", "copy", str(pic_mp4)])

    hook_info = make_hook(WORK / "hook.png")
    title_info = make_title(WORK / "title.png")
    end_info = make_end(WORK / "end_card.png")
    caps = caption_chunks(words, last_word_end)
    for i, c in enumerate(caps):
        c["bbox"] = make_caption(WORK / f"cap_{i:02d}.png", c["text"])

    aud = build_audio(WORK, slices, TOTAL_S)
    cal_wav, aac_i, aac_tp = calibrate_aac_wav(WORK, WORK / "mix.wav", TOTAL_S)
    aud["aac_lufs"] = aac_i
    aud["aac_tp_dbtp"] = aac_tp

    final_mp4 = NAS_SUB_OUT / f"{STEM}.mp4"
    inputs = ["-t", f"{TOTAL_S:.3f}", "-i", str(pic_mp4)]
    for name in ("hook.png", "title.png", "end_card.png"):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_S:.3f}", "-i", str(WORK / name)]
    inputs += ["-i", str(cal_wav)]
    base_idx = 5
    for i in range(len(caps)):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_S:.3f}", "-i", str(WORK / f"cap_{i:02d}.png")]

    fc = [
        f"[0:v]fps={FPS},setsar=1,format=yuv420p[v0]",
        f"[1:v]format=rgba,fade=t=out:st={HOOK_END - 0.25:.2f}:d=0.25:alpha=1[hk]",
        f"[v0][hk]overlay=0:0:enable='gte(t,0)*lt(t,{HOOK_END})'[v1]",
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN}:d=0.30:alpha=1,fade=t=out:st={TITLE_OUT - 0.30:.2f}:d=0.30:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{TITLE_OUT})'[v2]",
        f"[3:v]format=rgba,fade=t=in:st={END_CARD_IN:.2f}:d=0.28:alpha=1[ec]",
        f"[v2][ec]overlay=0:0:enable='gte(t,{END_CARD_IN})'[v3]",
    ]
    last_v = "v3"
    for i, c in enumerate(caps):
        fc.append(f"[{last_v}][{base_idx + i}:v]overlay=0:0:enable='gte(t,{c['s']})*lt(t,{c['e']})'[c{i}]")
        last_v = f"c{i}"
    fc.append(f"[{last_v}]noise=alls=2:allf=t,format=yuv420p[v]")

    run([
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc),
        "-map", "[v]", "-map", "4:a",
        *shorts_encode_args(fps=FPS),
        "-t", f"{TOTAL_S:.3f}", str(final_mp4),
    ])

    # Save sidecar files next to final_mp4 BEFORE running gate_shorts_open.py
    words_path = NAS_SUB_OUT / f"{STEM}_words.json"
    transcript_path = NAS_SUB_OUT / f"{STEM}_transcript.txt"
    cuts_path = NAS_SUB_OUT / f"{STEM}_cuts.json"
    pool_path = NAS_SUB_OUT / f"{STEM}_pool.json"
    meta_path = NAS_SUB_OUT / f"{STEM}_meta.json"
    vo_stem_out = NAS_SUB_OUT / f"{STEM}_vo.wav"
    sfx_stem_out = NAS_SUB_OUT / f"{STEM}_sfx.wav"
    bed_stem_out = NAS_SUB_OUT / f"{STEM}_bed.wav"
    copy_verified(WORK / "stem_vo.wav", vo_stem_out)
    copy_verified(WORK / "stem_sfx.wav", sfx_stem_out)
    copy_verified(WORK / "stem_bed.wav", bed_stem_out)

    words_path.write_text(json.dumps(words, indent=2) + "\n")
    transcript_path.write_text(joined + "\n")
    cuts_path.write_text(json.dumps(cuts_meta, indent=2) + "\n")
    pool_path.write_text(json.dumps(pool_meta, indent=2) + "\n")
    meta_path.write_text(json.dumps({
        "slug": SHORT_SLUG,
        "stem": STEM,
        "title": SHORT_TITLE,
        "alt_title": ALT_TITLE,
        "air_date": AIR_DATE,
        "test_a": False,
        "parent_long_title": LONG_TITLE,
        "spoken": joined,
        "vo_onset_s": VO_LEAD_S,
        "last_word_end_s": last_word_end,
        "duration_s": TOTAL_S,
        "end_card": {"start_s": END_CARD_IN, "len_s": round(TOTAL_S - END_CARD_IN, 3)},
        "words_file": str(words_path),
        "vo": str(vo_stem_out),
        "audio": aud,
    }, indent=2) + "\n")

    # Save frame 0 JPEG (from actual encoded video at 0.30 s) and cover JPEG
    frame0_jpg = NAS_SUB_OUT / f"{STEM}_frame0.jpg"
    run(["ffmpeg", "-y", "-v", "error", "-ss", "0.30", "-i", str(final_mp4), "-frames:v", "1", "-q:v", "2", str(frame0_jpg)])
    cover_jpg = NAS_SUB_OUT / f"{STEM}_cover.jpg"
    cover_info = make_cover(cover_jpg, open_f0)

    # Build an 11-shot mid-frame contact sheet for visual QA
    shot_tiles = []
    for idx, shot in enumerate(SHOT_PLAN):
        mid_t = round((shot["in"] + shot["out"]) / 2.0, 2)
        raw_t = sp.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{mid_t:.2f}", "-i", str(final_mp4),
            "-frames:v", "1", "-vf", "scale=360:640", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
        ])
        im_t = Image.frombytes("RGB", (360, 640), raw_t)
        d_t = ImageDraw.Draw(im_t)
        d_t.rectangle((0, 0, 360, 32), fill=(0, 0, 0))
        d_t.text((8, 8), f"{idx+1:02d} {shot['row']} ({mid_t:.1f}s)", fill=(255, 255, 255))
        shot_tiles.append(im_t)
    cols_s = 4
    rows_s = (len(shot_tiles) + cols_s - 1) // cols_s
    sheet_11 = Image.new("RGB", (360 * cols_s, 640 * rows_s), (18, 22, 30))
    for idx, im_t in enumerate(shot_tiles):
        sheet_11.paste(im_t, ((idx % cols_s) * 360, (idx // cols_s) * 640))
    sheet_11_path = NAS_SUB_OUT / f"{STEM}_review_11shots.jpg"
    sheet_11.save(sheet_11_path, quality=92)

    # Run all gates
    def run_gate(cmd: list) -> sp.CompletedProcess:
        return sp.run([str(x) for x in cmd], capture_output=True, text=True)

    g_txt = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", final_mp4, "--air-date", AIR_DATE, "--sheet-dir", NAS_SUB_OUT])
    g_json = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", final_mp4, "--air-date", AIR_DATE, "--sheet-dir", NAS_SUB_OUT, "--json"])
    (NAS_SUB_OUT / f"{STEM}_gate.txt").write_text((g_txt.stdout or "") + (g_txt.stderr or ""))
    (NAS_SUB_OUT / f"{STEM}_gate.json").write_text(g_json.stdout or g_json.stderr)
    print(g_txt.stdout, end="", flush=True)

    tp_f0 = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", frame0_jpg, "--out", NAS_SUB_OUT / f"{STEM}_frame0_preview.jpg", "--score"])
    tp_cov = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", cover_jpg, "--out", NAS_SUB_OUT / f"{STEM}_cover_preview.jpg", "--score"])
    print(tp_f0.stdout, end="", flush=True)
    print(tp_cov.stdout, end="", flush=True)

    sfx_res = run_gate([
        sys.executable, REPO / "scripts/sfx_kit.py", "level",
        "--vo", vo_stem_out, "--sfx", sfx_stem_out, "--bed", bed_stem_out,
        "--minutes", f"{TOTAL_S / 60:.3f}",
        "--out", NAS_SUB_OUT / f"{STEM}_sfx_level.json",
    ])
    (NAS_SUB_OUT / f"{STEM}_sfx.txt").write_text((sfx_res.stdout or "") + (sfx_res.stderr or ""))
    print(sfx_res.stdout, end="", flush=True)

    mg_res = run_gate([
        sys.executable, REPO / "scripts/music_gate.py", NAS_FILM,
        "--bed", BED_MP3, "--video", final_mp4,
        "--out", NAS_SUB_OUT / f"{STEM}_music_gate.json",
    ])
    (NAS_SUB_OUT / f"{STEM}_music_gate.txt").write_text((mg_res.stdout or "") + (mg_res.stderr or ""))
    print(mg_res.stdout, end="", flush=True)

    pg_res = run_gate([
        sys.executable, REPO / "scripts/polish_gate.py", final_mp4,
        "--cuts", cuts_path,
        "--out", NAS_SUB_OUT / f"{STEM}_polish_gate.json",
    ])
    (NAS_SUB_OUT / f"{STEM}_polish_gate.txt").write_text((pg_res.stdout or "") + (pg_res.stderr or ""))
    print(pg_res.stdout, end="", flush=True)

    pqa_dir = NAS_SUB_OUT / f"{STEM}_picture_qa"
    pqa_res = run_gate([
        sys.executable, REPO / "scripts/picture_qa.py", final_mp4,
        "--cuts", cuts_path, "--pool", pool_path, "--out-dir", pqa_dir,
    ])
    (NAS_SUB_OUT / f"{STEM}_picture_qa.txt").write_text((pqa_res.stdout or "") + (pqa_res.stderr or ""))
    print(pqa_res.stdout, end="", flush=True)

    # Publish to the 10_Shorts root only when every gate passed. No OWB UAT staging before Chief Short PASS (J6365 ruling 4).
    _rcs = [x.returncode for x in (g_txt, sfx_res, mg_res, pg_res, pqa_res)]
    print("GATE RCS (open, sfx, music, polish, picture_qa):", _rcs, flush=True)
    if any(_rcs):
        raise SystemExit(f"gate failure, not publishing: {_rcs}")
    for f in [
        final_mp4, frame0_jpg, cover_jpg,
        NAS_SUB_OUT / f"{STEM}_frame0_preview.jpg",
        NAS_SUB_OUT / f"{STEM}_cover_preview.jpg",
        sheet_11_path,
        meta_path, words_path, transcript_path, cuts_path, pool_path,
        NAS_SUB_OUT / f"{STEM}_gate.txt", NAS_SUB_OUT / f"{STEM}_gate.json",
    ]:
        copy_verified(f, NAS_SHORTS / f.name)


    summary = {
        "stem": STEM,
        "mp4_path": str(final_mp4),
        "mp4_sha256": sha256(final_mp4),
        "frame0_jpg_sha256": sha256(frame0_jpg),
        "cover_jpg_sha256": sha256(cover_jpg),
        "vo_sha256": vo_sha,
        "bed_sha256": sha256(BED_MP3),
        "duration_s": TOTAL_S,
        "words_count": len(words),
        "vo_onset_s": VO_LEAD_S,
        "last_word_end_s": last_word_end,
        "tail_gap_s": round(TOTAL_S - last_word_end, 2),
        "audio": aud,
        "hook": hook_info,
        "title": title_info,
        "teach": {"graphic": GFX_FILE, "graphic_nas": str(GFX_NAS), "graphic_sha256": sha256(GFX_NAS), "in": GFX_IN, "out": GFX_OUT, "second_overlay": None},
        "end_card": {"start_s": END_CARD_IN, "len_s": round(TOTAL_S - END_CARD_IN, 3)},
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
    (NAS_SUB_OUT / f"{STEM}_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    report = NAS_SUB_OUT / f"{STEM}_BUILD_REPORT.md"
    report.write_text(
        f"# {STEM}\n\nDuration {TOTAL_S}s. Last word {last_word_end}s. "
        f"End card {END_CARD_IN}s. Slices whole sentences.\n\nGates: {json.dumps(summary['gates'])}\n"
        f"mp4 {summary['mp4_sha256']}\n"
    )
    print("SUMMARY:", json.dumps(summary["gates"], indent=2), flush=True)
    if any(v != 0 for v in summary["gates"].values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
