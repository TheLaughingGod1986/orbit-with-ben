#!/usr/bin/env python3
"""033 Uranus — Short #3 v03 Assembler (J4307 = J4300 Acting Chief FIX, blue-green question Short).

v03 vs v02: (1) lift_navy_floor is a smooth C1 soft-knee shadow lift (no hard mx<54 threshold, so no flat
posterised navy patch on the open, frame 0, cover or loop); cloud-deck crop ch = 960 - 60*u (upscale <= 2.13x).
(2) S033c (PIA00143 crescent) is lifted 250 px on its star field so the crescent clears the teach pill.
Everything else is v02 unchanged.


v02 vs v01: clean globe open (no drawn ring, no upscaled PIA01488 haze rim; PIA18182 on a soft dark-space
matte over moving r55_passage cloud), Shot 5 colour GSFC Hubble globe instead of grey PIA01977, teach pill
"49 K = −224.2 °C" held 3.76 s, UAT/NAS copies unlink-then-copy with SHA-256 verify.

Adapted from _assemble_033_short2_v02.py (J2869). Full-bleed 1080x1920, 25 fps CFR.
Lifts 033 sentences 030 + 031 + 033 (57 words) from the locked VO `02_Voiceover/uranus_vo_v01.wav`.
Plan: 033_short03_blue_green/SELECTION_J4282_v01.md and CUT_PLAN_J4282_v01.md. No spend, no upload.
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

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
NAS_FILM = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
    "033_Why-This-Planet-Has-21-Year-Winters"
)
NAS_HARV = NAS_FILM / "03_Reference-Material" / "harvest_J2299_v01"
NAS_CLIPS = NAS_FILM / "04_Generated-Clips"
NAS_SHORTS = NAS_FILM / "10_Shorts"
NAS_SUB_OUT = NAS_SHORTS / "033_short03_blue_green" / "06_Final-Exports"

VO_WAV = NAS_FILM / "02_Voiceover" / "uranus_vo_v01.wav"
EXPECTED_VO_SHA256 = "3d73576e0c20be9030546db7bc71ea0107602d5e5fbdde37cba28c7d5b43f460"
STT_JSON = NAS_FILM / "02_Voiceover" / "stt" / "uranus_vo_v01" / "stt_raw.json"
BED_MP3 = NAS_FILM / "05_Music" / "uranus_score_bed_v01.mp3"
KIT_DIR = NAS_FILM / "06_Sound-Effects" / "kit_v01"

WORK = Path("/Volumes/MiniWork/scratch/033_short3_blue_green_work_v03")
UAT_ICLOUD = Path("/Users/benjaminoats/Library/Mobile Documents/com~apple~CloudDocs/OWB UAT/033_shorts_v05")
UAT_NAS = Path("/Volumes/data/mac-mini-archive/OWB UAT/033_shorts_v05")

sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))
sys.path.insert(0, str(REPO / "scripts"))
from orbit_cfr_delivery import shorts_encode_args  # noqa: E402
import gate_shorts_open as gso  # noqa: E402
import sfx_kit  # noqa: E402
sys.path.insert(0, str(HERE))
import _bleed_033_v02 as bleed  # noqa: E402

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

STEM = "033_short03_blue_green_v03"
SHORT_SLUG = "033_short03_blue_green"
SHORT_TITLE = "What Gives Uranus Its Blue-Green Color?"
ALT_TITLE = "Why Is Uranus Blue-Green?"
AIR_DATE = "2026-12-12"  # placeholder for the gate lookback; slot set by Chief
LONG_TITLE = "Why Knocked-Sideways Uranus Has 21-Year Winters"

TITLE_ROWS = [  # the long's exact title on screen at 9-14 s (brief J4282, STUDIO_PLAYBOOK)
    "Why Knocked-Sideways",
    "Uranus Has",
    "21-Year Winters",
]
END_CARD_LINE = "Full film on the channel"
END_ROWS = [
    ("Why Knocked-Sideways", WHITE),
    ("Uranus Has", WHITE),
    ("21-Year Winters", WHITE),
    (END_CARD_LINE, YELLOW),
]
HOOK_ROWS = [("2.3%", WHITE), ("METHANE", YELLOW)]
COVER_ROWS = [("WHY SO", WHITE), ("BLUE?", YELLOW)]

HOOK_END = 2.00
TITLE_IN, TITLE_OUT = 9.00, 13.50
TEACH_IN, TEACH_OUT = 20.40, 24.16   # 3.76 s on screen (<= 3.80 s, RULES: no card holds > 4 s)
TEACH_FADE = 0.35
TEACH_TEXT = "49 K = −224.2 °C"   # matches the spoken "minus two hundred and twenty-four point two degrees Celsius"

# Spoken VO segments from uranus_vo_v01.wav (STT-aligned, 57 words, whole sentences, the long's order):
# S030 (6w): "What gives Uranus its blue-green color?"
# S031 (32w): "Its atmosphere is about eighty-two point five percent hydrogen ... reflects blue-green light back out."
# S033 (19w): "Uranus' atmosphere drops to a minimum temperature of 49 Kelvin, minus two hundred and twenty-four point two degrees Celsius."
VO_SEGMENTS = [
    (294.280, 296.380),
    (297.140, 311.660),
    (315.980, 325.320),
]
VO_LEAD_S = 0.06
VO_GAPS = [0.18, 0.18]
TOTAL_S = 26.88               # 672 frames; last word ends 26.38, 0.50 s tail
END_CARD_IN = 26.40

# 11-shot cut plan (10 cuts, every cut on an exact 25fps frame inside a verified Scribe silence gap,
# Cut 1 = 1.88 s <= 2.80 s, Cut 2 = 3.80 s <= 4.80 s, max shot = 3.92 s <= 4.00 s, 0 repeated stills)
# 12 shots, every cut on a 25 fps frame inside an STT silence gap (CUT_PLAN_J4282_v01.md).
SHOT_PLAN = [
    {"row": "S030a", "in": 0.00, "out": 2.24, "kind": "globe_open", "source": "PIA18182.jpg", "title": "Uranus's cyan disc pushing in over moving cloud texture (frame 0)", "offset": 0.0, "video": True},
    {"row": "S031a", "in": 2.24, "out": 4.40, "kind": "still_pan", "source": "stsci-h-p1906c-f-514x514.a.png", "title": "Hubble WFC3 Uranus cyan atmosphere and polar cap", "offset": 0.0, "video": True, "zoom0": 1.04, "zoom1": 1.2, "dx": 26, "dy": -16},
    {"row": "S031b", "in": 4.40, "out": 6.44, "kind": "still_pan", "source": "weic2332a_hires.jpg", "title": "JWST NIRCam Uranus atmosphere and rings", "offset": 0.0, "video": True, "zoom0": 1.02, "zoom1": 1.16, "dx": -24, "dy": 14},
    {"row": "S031c", "in": 6.44, "out": 9.28, "kind": "video_band", "source": "r55_cut3_pia01488_pushin_silent.mp4", "title": "Voyager 2 PIA01488 cyan haze push-in", "offset": 0.2, "video": True, "zoom0": 1.02, "zoom1": 1.14, "dx": -24, "dy": 14},
    {"row": "S031d", "in": 9.28, "out": 12.20, "kind": "still_pan", "source": "GSFC_20171208_Archive_e000100_right_globe.jpg", "title": "Hubble Uranus globe, colour (GSFC archive, single globe)", "offset": 0.0, "video": True, "zoom0": 1.03, "zoom1": 1.15, "dx": 22, "dy": -12},
    {"row": "S031e", "in": 12.20, "out": 14.12, "kind": "still_pan", "source": "stsci-h-p1906a-f_uranus_globe.png", "title": "Hubble OPAL Uranus globe", "offset": 0.0, "video": True, "zoom0": 1.04, "zoom1": 1.18, "dx": 26, "dy": -16},
    {"row": "S031f", "in": 14.12, "out": 16.96, "kind": "video_band", "source": "r55_passage_v01_silent.mp4", "title": "Uranus cloud passage, blue-green deck", "offset": 0.4, "video": True, "zoom0": 1.02, "zoom1": 1.12, "dx": 20, "dy": -12},
    {"row": "S033a", "in": 16.96, "out": 20.28, "kind": "still_pan", "source": "weic2310a_unannotated.png", "title": "JWST NIRCam Uranus and polar cap", "offset": 0.0, "video": True, "zoom0": 1.03, "zoom1": 1.16, "dx": -24, "dy": 14},
    {"row": "S033b", "in": 20.28, "out": 21.84, "kind": "video_band", "source": "r55_cut2_r55b_128x_vortex_silent.mp4", "title": "Deep Uranus vortex", "offset": 0.4, "video": True, "zoom0": 1.02, "zoom1": 1.12, "dx": -22, "dy": 14},
    {"row": "S033c", "in": 21.84, "out": 24.44, "kind": "still_pan", "source": "PIA00143.jpg", "title": "Voyager 2 Uranus", "offset": 0.0, "video": True, "zoom0": 1.03, "zoom1": 1.15, "dx": 20, "dy": -12, "lift_px": 250},
    {"row": "S033d", "in": 24.44, "out": 26.40, "kind": "still_pan", "source": "PIA00032_left_globe.jpg", "title": "Voyager 2 Uranus globe", "offset": 0.0, "video": True, "zoom0": 1.03, "zoom1": 1.15, "dx": -20, "dy": 12},
    {"row": "S030_loop", "in": 26.40, "out": 26.88, "kind": "match0", "source": "frame0_hold_033_short03_blue_green.png", "title": "Opening shot replayed for the loop", "offset": 0.0, "video": True},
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
            if si == len(VO_SEGMENTS) - 1 and txt == "Celsius,":
                txt = "Celsius."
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


def mask_16x9_corner_credit(im: Image.Image) -> Image.Image:
    """Remove any bottom-left 16:9 corner credit (Shorts carry none)."""
    arr = np.asarray(im, dtype=np.float32).copy()
    patch_bot = arr[880:950, 20:620]
    arr[950:1080, 0:620] = np.median(patch_bot.reshape(-1, 3), axis=0)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


_STAR_PLATE_16X9: Image.Image | None = None
_STAR_PLATE_9X16: Image.Image | None = None


def get_star_plates() -> tuple[Image.Image, Image.Image]:
    global _STAR_PLATE_16X9, _STAR_PLATE_9X16
    if _STAR_PLATE_16X9 is None or _STAR_PLATE_9X16 is None:
        raw = Image.open(NAS_HARV / "weic2332a_hires.jpg").convert("RGB")
        # Pure outer deep-field starfield corners with crisp stellar texture
        s16 = raw.crop((1150, 0, 2048, 505)).resize((1920, 1080), Image.Resampling.LANCZOS)
        a16 = (np.asarray(s16, dtype=np.float32) - 12.0) * 1.38 + np.array([28.0, 38.0, 58.0], dtype=np.float32)
        _STAR_PLATE_16X9 = Image.fromarray(np.clip(lift_navy_floor(a16), 28, 255).astype(np.uint8))

        s9 = raw.crop((1450, 0, 2048, 1064)).resize((W, H), Image.Resampling.LANCZOS)
        a9 = (np.asarray(s9, dtype=np.float32) - 12.0) * 1.38 + np.array([28.0, 38.0, 58.0], dtype=np.float32)
        _STAR_PLATE_9X16 = Image.fromarray(np.clip(lift_navy_floor(a9), 28, 255).astype(np.uint8))
    return _STAR_PLATE_16X9, _STAR_PLATE_9X16


def composite_band_on_natural_blur(
    fg_16x9: Image.Image,
    bg_16x9: Image.Image,
    mask_credit: bool = True,
    zoom: float = 1.0,
    pan_x: float = 0.0,
    pan_y: float = 0.0,
) -> Image.Image:
    """Full-bleed 9:16 cover of a 16:9 frame. The blur-band compositor is gone."""
    if mask_credit:
        fg_16x9 = mask_16x9_corner_credit(fg_16x9)
    return bleed.full_bleed_16x9(fg_16x9, zoom=zoom, pan_x=pan_x, pan_y=pan_y)


def prepare_16x9_from_still(src_path: Path) -> Image.Image:
    """Prepare a rich 1920x1080 plate from a verified NASA still over a seamless deep-space starfield surround
    with elliptical + dark-space feathering so square NASA plates leave zero rectangular box edges."""
    im = Image.open(src_path).convert("RGB")
    star_16x9, _ = get_star_plates()
    soft_glow = ImageOps.fit(im, (1920, 1080), method=Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(110))
    bg_arr = (
        np.asarray(star_16x9, dtype=np.float32) * 0.84
        + np.asarray(soft_glow, dtype=np.float32) * 0.16
    )
    bg_arr = lift_navy_floor(bg_arr)

    # Respect <= 1.85x upscale cap for smaller legacy Hubble/Voyager plates (e.g. 514x514 -> max 940 px)
    scale = min(1760.0 / im.width, 980.0 / im.height, 1.84)
    nw, nh = round(im.width * scale), round(im.height * scale)
    fg = im.resize((nw, nh), Image.Resampling.LANCZOS)
    fg_arr = lift_navy_floor(np.asarray(fg, dtype=np.float32))

    yy, xx = np.mgrid[0:nh, 0:nw].astype(np.float32)
    rx = (xx - nw * 0.5) / max(1.0, nw * 0.48)
    ry = (yy - nh * 0.5) / max(1.0, nh * 0.48)
    r = np.sqrt(rx * rx + ry * ry)
    radial = np.clip((1.02 - r) / 0.28, 0.0, 1.0)
    radial = 0.5 - 0.5 * np.cos(np.pi * radial)

    luma_max = np.asarray(fg, dtype=np.float32).max(axis=2)
    space_key = np.clip((luma_max - 14.0) / 38.0, 0.0, 1.0)
    core = np.clip((0.72 - r) / 0.22, 0.0, 1.0)
    alpha = radial * np.maximum(core, space_key)

    x0 = (1920 - nw) // 2
    y0 = (1080 - nh) // 2
    patch = bg_arr[y0:y0 + nh, x0:x0 + nw]
    patch[:] = patch * (1.0 - alpha[:, :, None]) + fg_arr * alpha[:, :, None]
    return Image.fromarray(np.clip(lift_navy_floor(bg_arr), 28, 255).astype(np.uint8))


def make_globe_rgba(path: Path, diameter: int) -> Image.Image:
    """Soft-feathered dark-space matte: no drawn outline, no halo (J4282 ruling item 1)."""
    im = Image.open(path).convert("RGB")
    side = min(im.size)
    left, top = (im.width - side) // 2, (im.height - side) // 2
    im = im.crop((left, top, left + side, top + side)).resize((diameter, diameter), Image.Resampling.LANCZOS)
    luma = np.asarray(im.convert("L"), dtype=np.float32)
    key = np.clip((luma - 18.0) / 40.0, 0.0, 1.0)           # smooth luma key: dark space -> transparent
    yy, xx = np.mgrid[0:diameter, 0:diameter].astype(np.float32)
    c = (diameter - 1) * 0.5
    r = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / c
    feather = np.clip((1.0 - r) / 0.03, 0.0, 1.0)           # gentle edge roll-off, no hard circle
    alpha = Image.fromarray((key * feather * 255.0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(1.0, diameter / 400)))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    return out


def render_globe_open(dur_s: float, dest: Path, save_f0: Path) -> float:
    """Frame 0: Uranus's cyan disc (PIA18182) on a soft dark-space matte, pushing in over a full-bleed
    moving cyan cloud deck (r55_passage, cloud-only crop, no limb, no secondary sphere rim)."""
    frames_n = round(dur_s * FPS)
    deck = NAS_CLIPS / "J2334_fix" / "r55_passage_v01_silent.mp4"
    raw = load_raw_video_frames(deck, offset=3.6, frames_n=frames_n, sw=1920, sh=1080, speed=1.0)
    globe_full = make_globe_rgba(NAS_HARV / "PIA18182.jpg", 1120)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    frames = []
    for i, im in enumerate(raw):
        u = i / max(1, frames_n - 1)
        e = 0.5 - 0.5 * math.cos(math.pi * u)
        ch = 960.0 - 60.0 * u                       # slow push into the cloud deck (v03: <= 2.13x)
        cw = ch * (W / H)
        x0 = 80.0 + 280.0 * u
        y0 = 1080.0 - ch                            # bottom-aligned: crop stays below the limb and stars
        bg = im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.Resampling.BICUBIC)
        a_bg = np.asarray(bg, dtype=np.float32)
        d = int(round(700 + 420 * e))
        gcx = int(W * 0.42) + int(round(60 - 120 * u))
        gcy = 1040 + int(round(40 - 80 * u))
        # Dark-space falloff around the disc (a shadow, not a ring): separates cyan disc from cyan clouds
        rr = np.sqrt((xx - gcx) ** 2 + (yy - gcy) ** 2) / (d * 0.5)
        shade = 1.0 - 0.38 * np.clip((2.1 - rr) / 1.1, 0.0, 1.0) ** 2.0
        a_bg = a_bg * shade[:, :, None]
        base = Image.fromarray(lift_navy_floor(a_bg).clip(0, 255).astype(np.uint8)).convert("RGBA")
        g = globe_full.resize((d, d), Image.Resampling.LANCZOS).rotate(-14.0 * u, resample=Image.Resampling.BICUBIC)
        base.alpha_composite(g, (gcx - d // 2, gcy - d // 2))
        frame = base.convert("RGB")
        if i == 0:
            frame.save(save_f0)
        frames.append(frame)
    pipe_frames(frames, dest)
    return round(1920.0 / 900.0, 2)  # cloud-deck video crop scale (video, not a still plate)


def frames_on_field_lifted(src: Path, frames_n: int, lift_px: int):
    """bleed._on_field (same scale, matte, drift and star field) with the plate raised lift_px (J4307 fix 2):
    PIA00143 (794x960) is too small to cover 9:16 under MAX_UP, so v02 placed it centred on the field and the
    crescent's lower limb ran through the 49 K teach pill. Raising it puts the tip above the pill."""
    im, shrink = bleed.load_plate(src)
    sw, sh = im.size
    scale = max(1.0, min(1.95, (W * 0.94) / sw, (H * 0.68) / sh))
    nw, nh = max(2, round(sw * scale)), max(2, round(sh * scale))
    fg = im.resize((nw, nh), Image.Resampling.LANCZOS)
    ellipse = Image.new("L", (nw, nh), 0)
    ImageDraw.Draw(ellipse).ellipse((12, 12, nw - 13, nh - 13), fill=255)
    ellipse = ellipse.filter(ImageFilter.GaussianBlur(18))
    sky = fg.convert("L").point(lambda p: 0 if p < 14 else 255).filter(ImageFilter.GaussianBlur(4))
    fg_rgba = fg.convert("RGBA")
    fg_rgba.putalpha(ImageChops.multiply(ellipse, sky))
    frames = []
    for i in range(frames_n):
        u = i / max(1, frames_n - 1)
        x = (W - nw) // 2 + int(round((u - 0.5) * 40))
        y = (H - nh) // 2 + int(round((0.5 - u) * 28)) - int(lift_px)
        canvas = bleed.star_base(u).convert("RGBA")
        canvas.alpha_composite(fg_rgba, (max(0, x), max(0, y)))
        frames.append(bleed.finish_rgb(canvas, u))
    return frames, round(scale * shrink, 2)


def render_standard_shot(shot: dict, dest: Path, open_f0: Path) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    kind = shot["kind"]

    if kind == "match0":
        src = WORK / "piece_00.mp4"
        raw = load_raw_video_frames(src, offset=0.0, frames_n=frames_n, sw=W, sh=H, speed=1.0)
        pipe_frames(raw, dest)
        return 1.0

    if kind == "still_pan" and shot.get("lift_px"):
        frames, up = frames_on_field_lifted(NAS_HARV / shot["source"], frames_n, shot["lift_px"])
        pipe_frames(frames, dest)
        return up

    if kind == "still_pan":
        src_path = NAS_HARV / shot["source"]
        frames, up = bleed.frames_from_still(
            src_path, frames_n, shot["zoom0"], shot["zoom1"], shot["dx"], shot["dy"]
        )
        pipe_frames(frames, dest)
        return up

    if kind == "video_band":
        src_path = NAS_CLIPS / "J2334_fix" / shot["source"]
        raw = load_raw_video_frames(src_path, offset=shot.get("offset", 0.0), frames_n=frames_n, sw=1920, sh=1080, speed=1.0)
        z0, z1 = shot["zoom0"], shot["zoom1"]
        dx, dy = shot["dx"], shot["dy"]
        frames = []
        for i, im in enumerate(raw):
            u = i / max(1, frames_n - 1)
            z = z0 + (z1 - z0) * u
            px = -dx * 0.5 + dx * u
            py = -dy * 0.5 + dy * u
            # Ensure crisp stellar/cloud edge detail by blending subtle starfield texture in outer surround
            star_16x9, _ = get_star_plates()
            a_im = np.asarray(im, dtype=np.float32)
            a_st = np.asarray(star_16x9, dtype=np.float32)
            # Keep cyan-aquamarine palette clean (suppress any warm orange channel)
            r = np.clip(a_im[:, :, 0] * 0.68 + a_st[:, :, 0] * 0.24, 28.0, 255.0)
            g = np.clip(a_im[:, :, 1] * 0.88 + a_st[:, :, 1] * 0.24, 38.0, 255.0)
            b = np.clip(a_im[:, :, 2] * 0.94 + a_st[:, :, 2] * 0.24, 58.0, 255.0)
            fg_clean = Image.fromarray(lift_navy_floor(np.stack([r, g, b], axis=-1)).astype(np.uint8))
            frames.append(
                composite_band_on_natural_blur(
                    fg_clean, fg_clean, mask_credit=False, zoom=z, pan_x=px, pan_y=py
                )
            )
        pipe_frames(frames, dest)
        return 1.50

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
    return {"font_px": f.size, "rows": placed, "joined": SHORT_TITLE}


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


def make_teach(dest: Path, text: str) -> list[int]:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.92)
    while d.textlength(text, font=f) > W * 0.82:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    bb = centred(d, BAND_Y1 - 90, text, f, YELLOW, stroke=7)
    pad = 18
    d.rounded_rectangle((bb[0] - pad, bb[1] - 10, bb[2] + pad, bb[3] + 10), radius=18, outline=(255, 224, 0, 230), width=4)
    if bb[1] < BAND_Y0 or bb[3] > BAND_Y1:
        raise SystemExit(f"teach pill outside 16:9 band: {text} {bb}")
    im.save(dest)
    return bb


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
        ("tick", 2.24, -8.5),
        ("tick", TITLE_IN, -8.0),
        ("tick", TEACH_IN, -8.0),
        ("tick", 16.96, -8.5),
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
    print("Verified 0 spoken words split across all 11 cut boundaries.", flush=True)

    open_f0 = WORK / "open_f0.png"
    concat_lines = []
    cuts_meta = []
    pool_meta = []
    seen_sources = set()

    for idx, shot in enumerate(SHOT_PLAN):
        piece = WORK / f"piece_{idx:02d}.mp4"
        if shot["kind"] == "globe_open":
            up = render_globe_open(round(shot["out"] - shot["in"], 3), piece, open_f0)
        else:
            up = render_standard_shot(shot, piece, open_f0)
        concat_lines.append(f"file '{piece.name}'")
        c_entry = {
            "row": shot["row"],
            "timeline_in": shot["in"],
            "timeline_out": shot["out"],
            "source": shot["source"],
            "upscale": up,
            "video": bool(shot.get("video", False)),
            "framing": {"offset": shot["offset"]} if shot.get("offset") is not None else {"crop": "9:16 full-bleed"},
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
    teach_bb = make_teach(WORK / "teach.png", TEACH_TEXT)
    caps = caption_chunks(words, last_word_end)
    for i, c in enumerate(caps):
        c["bbox"] = make_caption(WORK / f"cap_{i:02d}.png", c["text"])

    aud = build_audio(WORK, slices, TOTAL_S)
    cal_wav, aac_i, aac_tp = calibrate_aac_wav(WORK, WORK / "mix.wav", TOTAL_S)
    aud["aac_lufs"] = aac_i
    aud["aac_tp_dbtp"] = aac_tp

    final_mp4 = NAS_SUB_OUT / f"{STEM}.mp4"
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
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN}:d=0.30:alpha=1,fade=t=out:st={TITLE_OUT - 0.30:.2f}:d=0.30:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{TITLE_OUT})'[v2]",
        f"[3:v]format=rgba,fade=t=in:st={END_CARD_IN:.2f}:d=0.28:alpha=1[ec]",
        f"[v2][ec]overlay=0:0:enable='gte(t,{END_CARD_IN})'[v3]",
        f"[4:v]format=rgba,fade=t=in:st={TEACH_IN}:d={TEACH_FADE}:alpha=1,fade=t=out:st={TEACH_OUT - TEACH_FADE:.2f}:d={TEACH_FADE}:alpha=1[th]",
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

    # Mirror primary export and key sidecars directly into NAS 10_Shorts/ root and UAT folders
    for f in [
        final_mp4, frame0_jpg, cover_jpg,
        NAS_SUB_OUT / f"{STEM}_frame0_preview.jpg",
        NAS_SUB_OUT / f"{STEM}_cover_preview.jpg",
        sheet_11_path,
        meta_path, words_path, transcript_path, cuts_path, pool_path,
        NAS_SUB_OUT / f"{STEM}_gate.txt", NAS_SUB_OUT / f"{STEM}_gate.json",
    ]:
        copy_verified(f, NAS_SHORTS / f.name)

    staged = (final_mp4, frame0_jpg, cover_jpg, meta_path)
    for uat_dir in (UAT_NAS, UAT_ICLOUD):
        uat_dir.mkdir(parents=True, exist_ok=True)
        for src in staged:
            copy_verified(src, uat_dir / src.name)
        print(f"UAT staged and hashed: {uat_dir}", flush=True)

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
        "teach": {"text": TEACH_TEXT, "in": TEACH_IN, "out": TEACH_OUT, "bbox": teach_bb},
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
    for uat_dir in (UAT_NAS, UAT_ICLOUD):
        copy_verified(report, uat_dir / report.name)
    print("SUMMARY:", json.dumps(summary["gates"], indent=2), flush=True)
    if any(v != 0 for v in summary["gates"].values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
