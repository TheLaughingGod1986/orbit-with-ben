#!/usr/bin/env python3
"""034 Pluto - Short 4 (double world) v01, stage 2: 9:16 picture, overlays, SFX/bed, mux, 7 gates (J4931).

Uses the stage-1 VO stem byte-for-byte (034_short04_double_world_v01_stem_vo.wav, sha 8453369c...,
773 frames = 25.767 s) and its word map. No new VO, no speed change, no spend.

11-cut 100% full-bleed 1080x1920 (9:16) plan (sum = 773 frames = 25.767 s, max shot 3.90 s,
max upscale 1.85x <= 2.00x, zero back-to-back code graphics, zero static crop-zoom in 4-8 s):
  R01  0.00-2.40  (72f)  PIA19968 Charon M1-B opener: tight inside disc (~94% lit, ~6% sky),
                         1.00->1.18 scale in first 1.0 s (+pan +solar terminator sweep by 0.5 s)
  R02  2.40-4.00  (48f)  PIA19966 Charon + Pluto pair (star_dark navy starfield)
  R03  4.00-6.60  (78f)  Own animated binary-orbit treatment (real PIA19952 Pluto + PIA19968 Charon
                         orbiting shared external barycentre, zero text labels)
  R04  6.60-9.40  (84f)  Native New Horizons flyby video (File_The_Pluto_System...webm @ 9.40 s)
  R05  9.40-11.60 (66f)  Lowell Observatory Pluto Discovery Telescope dome (Flagstaff)
  R06 11.60-13.90 (69f)  Lowell Observatory Astrograph precision setting circles
  R07 13.90-17.30 (102f) 1978 USNO Charon discovery plate (left plate crop only, zero split gutter)
  R08 17.30-21.20 (117f) Single TEACH number object: animated 0.00 -> 6.39 DAYS orbital bulge cycle
                         with real Pluto + Charon discs (two unboxed lines, <= 0.6 W, inside 16:9 band)
  R09 21.20-23.40 (66f)  PIA19952 MVIC full-colour Pluto disk ("Pluto's rotation period")
  R10 23.40-25.10 (51f)  PIA19932 Charon Complexity ("They have discovered Charon")
  R11 25.10-25.77 (20f)  PIA19968 smooth preroll leading directly into R01 frame 0 (seamless loop)
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import shutil
import subprocess as sp
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None

REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
_S2 = (
    REPO
    / "02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/"
    "short02_water_ice_mountains/_build_034_short02_water_ice_v02.py"
)
_spec = importlib.util.spec_from_file_location("s02v02", _S2)
s2 = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(s2)

import orbit_cfr_delivery as cfr  # noqa: E402

gso, sfx_kit, shorts_encode_args = s2.gso, s2.sfx_kit, s2.shorts_encode_args
W, H, FPS, SR = s2.W, s2.H, s2.FPS, s2.SR
BAND_Y0, BAND_Y1, BAND_H = s2.BAND_Y0, s2.BAND_Y1, s2.BAND_H
WHITE, YELLOW = s2.WHITE, s2.YELLOW
FONT_BLACK, FONT_BOLD = s2.FONT_BLACK, s2.FONT_BOLD
CYAN = (120, 210, 255, 255)

NAS_FILM = s2.NAS_FILM
REPO_FILM = REPO / "02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters"
POOL_JSON = s2.POOL_JSON
BED_MP3 = REPO_FILM / "05_Music/pluto_score_bed_v01.mp3"
if not BED_MP3.exists():
    BED_MP3 = s2.BED_MP3
KIT_DIR = NAS_FILM / "06_Sound-Effects/kit_v01"
GFX_OUT = s2.GFX_OUT
EXP_DIR = NAS_FILM / "10_Shorts/short04_double_world/06_Final-Exports"
STEM = "034_short04_double_world_v01"
VO_STEM = EXP_DIR / f"{STEM}_stem_vo.wav"
WORDS_JSON = EXP_DIR / f"{STEM}_words.json"
VO_SHA = "8453369cc755655835a4f1b7e14985d6b82c419ed44771521d1f4cc0cf5d5fc5"
WORK = s2.SCRATCH_BASE / "j4931_034_short04_v01_work"

TOTAL_FRAMES = 773
TOTAL_S = TOTAL_FRAMES / FPS  # 25.767 s exact
AIR_DATE = "2026-12-27"  # reserve slot for gate calendar checks only; NOT a schedule
LONG_TITLE = "Why Pluto's Frozen Heart Has Zero Craters"
SHORT_TITLE = "Why Did a Secret 19,000 km Away Turn Pluto Into a Double World?"
ALT_TITLE = "Why Is Pluto Actually a Double World?"
HOOK_END = 2.40
TITLE_IN, TITLE_OUT = s2.TITLE_IN, s2.TITLE_OUT  # 9.50-13.50
TEACH_IN, TEACH_OUT = 17.30, 21.20
TEACH_TEXT = "6.39 DAYS"

PLUTO_SYS_VID = "File_The_Pluto_System_As_Seen_By_New_Horizons_Spacecraft.webm.webm"

# Explicit clean crops for stills that need framing or gutter removal
CUSTOM_CROPS: dict[str, tuple[int, int, int, int]] = {
    # Left plate only (vertical seam is at x=632; stay 19 px clear -> 603x1072 exact 9:16)
    "File_Charon_Discovery.jpg.jpg": (10, 0, 613, 1072),
    # Charon (top-left) + Pluto (bottom-right) pair framed cleanly in 9:16
    "PIA19966.jpg": (460, 120, 2148, 3000),
    # MVIC Pluto centered tightly on the lit disk
    "PIA19952.jpg": (1350, 950, 3750, 4950),
}

# R01 opener & R11 loop shared camera trajectory on 2000x2000 PIA19968.jpg
# At u=0 (frame 0): cw=880, ch=1564.44 centered at (945, 965) -> inside Charon's ~1600px lit disk (~94% subject, ~6% dark)
# At u=30/71 (t=1.00s): scale=1.18 (+18% in 1 s >= 15% rule) + clear pan + golden terminator sweep peaking at t=0.50 s
# At u=1 (t=2.40s): scale=1.25 -> min ch=1251.5 -> max upscale=1.53x <= 2.00x
R01_CW0 = 880.0
R01_CX0, R01_CY0 = 945.0, 965.0
R01_DX, R01_DY = -85.0, -55.0

SHOT_PLAN = [
    {
        "row": "R01", "frames": 72, "kind": "r01_open_9x16",
        "source": "code_graphic_034_short4_r01_open_9x16.mp4", "video": True, "offset": 0.0,
        "title": "Charon in Enhanced Color Opener Sweep (PIA19968, 9:16)",
        "note": "M1-B opener inside PIA19968 Charon disk (~94% lit, ~6% sky), +18% scale in 1.0 s + pan + solar terminator sweep by 0.5 s.",
    },
    {
        "row": "R02", "frames": 48, "kind": "still_cover",
        "source": "PIA19966.jpg", "video": False, "pan_x_frac": 0.50, "pan_y_frac": 0.50,
        "z1": 1.04, "star_dark": True,
        "title": "Charon and Pluto: Strikingly Different Worlds",
        "note": "Both Charon and Pluto framed together for 'kilometers away'; ends at 4.00 s (clear of 4-8 s).",
    },
    {
        "row": "R03", "frames": 78, "kind": "binary_orbit",
        "source": "code_graphic_034_short4_r03_binary_orbit_9x16.mp4", "video": True, "offset": 0.0,
        "title": "Pluto and Charon Binary Orbit Around Shared Barycentre (PIA19952, PIA19968)",
        "note": "Own animated real-body explanatory treatment (zero text labels, native frame-by-frame orbital motion in 4.0-6.6 s).",
    },
    {
        "row": "R04", "frames": 84, "kind": "video_pan",
        "source": PLUTO_SYS_VID, "video": True, "offset": 9.40,
        "x0_start": 656.0, "x0_end": 656.0, "star_dark": True,
        "title": "The Pluto System As Seen By New Horizons Spacecraft (NASA)",
        "note": "Real native New Horizons flyby motion approaching Pluto (9.40-12.20 s) across 6.60-9.40 s.",
    },
    {
        "row": "R05", "frames": 66, "kind": "still_cover",
        "source": "File_The_Telescope_that_Discovered_Pluto.jpg.jpg", "video": False,
        "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04,
        "title": "Lowell Observatory Pluto Discovery Telescope Dome, Flagstaff",
        "note": "Flagstaff observatory dome for 'six miles from Lowell Observatory' + promoted long title in.",
    },
    {
        "row": "R06", "frames": 69, "kind": "still_cover",
        "source": "File_Abbot_L._Lowell_Astrograph_-_Flickr_-_brewbooks.jpg.jpg", "video": False,
        "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04,
        "title": "Lowell Observatory Astrograph Precision Setting Circles",
        "note": "Astronomical tracking hardware for 'astronomers refining Pluto's orbit' + promoted long title out.",
    },
    {
        "row": "R07", "frames": 102, "kind": "still_cover",
        "source": "File_Charon_Discovery.jpg.jpg", "video": False,
        "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.035,
        "title": "1978 USNO Charon Discovery Photographic Plate (Left Plate)",
        "note": "Real 1978 USNO plate cropped strictly to left single plate (x=10..613, clear of x=632 seam) showing elongated Pluto+Charon bulge.",
    },
    {
        "row": "R08", "frames": 117, "kind": "teach_cycle",
        "source": "code_graphic_034_short4_r08_cycle_639_9x16.mp4", "video": True, "offset": 0.0,
        "title": "Pluto-Charon 6.39-Day Orbital Bulge Cycle (PIA19952, PIA19968)",
        "note": "Single TEACH number object (17.30-21.20 s, outside 9-14 s): rotating bulge dial + counter 0.00 -> 6.39 DAYS, two unboxed lines <= 0.6 W.",
    },
    {
        "row": "R09", "frames": 66, "kind": "still_cover",
        "source": "PIA19952.jpg", "video": False, "pan_x_frac": 0.50, "pan_y_frac": 0.50,
        "z1": 1.04, "star_dark": True,
        "title": "The Rich Color Variations of Pluto (MVIC)",
        "note": "Full-colour Pluto disk for 'Pluto's rotation period'.",
    },
    {
        "row": "R10", "frames": 51, "kind": "still_cover",
        "source": "PIA19932.jpg", "video": False, "pan_x_frac": 0.50, "pan_y_frac": 0.50,
        "z1": 1.04, "star_dark": True,
        "title": "Charon Complexity (New Horizons LORRI)",
        "note": "High-contrast Charon cratered surface reveal for 'They have discovered Charon'.",
    },
    {
        "row": "R11", "frames": 20, "kind": "r11_loop_9x16",
        "source": "code_graphic_034_short4_r11_loop_9x16.mp4", "video": True, "offset": 0.0,
        "title": "Charon in Enhanced Color Loop Preroll Into Frame 0 (PIA19968, 9:16)",
        "note": "Post-VO preroll (25.10-25.77 s) on PIA19968 ending 1 step before frame 0's exact crop and lighting for seamless loop.",
    },
]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def disc_bbox(im: Image.Image, thresh: int = 22, inset_frac: float = 0.0) -> tuple[int, int, int, int]:
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a > thresh)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    side = max(x1 - x0, y1 - y0) * (1.0 - 2.0 * inset_frac)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    lx, ty = round(cx - side / 2), round(cy - side / 2)
    return lx, ty, lx + round(side), ty + round(side)


def make_disc(img: Path, diam: int, thresh: int = 22, inset_frac: float = 0.0) -> Image.Image:
    im = Image.open(img).convert("RGB")
    im = im.crop(disc_bbox(im, thresh=thresh, inset_frac=inset_frac))
    im = ImageEnhance.Color(im).enhance(1.16)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = im.resize((diam, diam), Image.Resampling.LANCZOS)
    mask = Image.new("L", (diam, diam), 0)
    ImageDraw.Draw(mask).ellipse((2, 2, diam - 3, diam - 3), fill=255)
    rgba = im.convert("RGBA")
    rgba.putalpha(mask.filter(ImageFilter.GaussianBlur(1.2)))
    return rgba


def _r01_scale(t_s: float) -> float:
    """Scale curve: >=1.18 at t=1.0 s (+18%/s >= 15% rule), smooth continuation to 1.25 at 2.40 s.
    For negative preroll t_s in [-0.667, 0): smoothly approaches 1.00 from 0.90."""
    if t_s < 0.0:
        return 1.0 + 0.15 * t_s  # t=-0.667 -> 0.90, t=-1/30 -> 0.995
    if t_s <= 1.0:
        return 1.0 + 0.18 * t_s
    return 1.18 + 0.07 * ((t_s - 1.0) / 1.40)


def _render_charon_frame(
    src_im: Image.Image, t_s: float, xx: np.ndarray, yy: np.ndarray, star_bg: np.ndarray
) -> tuple[Image.Image, float]:
    sw, sh = src_im.size
    sc = _r01_scale(t_s)
    cw = R01_CW0 / sc
    ch = cw * (H / W)
    u = t_s / 2.40
    cx = R01_CX0 + R01_DX * u
    cy = R01_CY0 + R01_DY * u
    x0 = max(0.0, min(sw - cw, cx - cw * 0.5))
    y0 = max(0.0, min(sh - ch, cy - ch * 0.5))
    plate = src_im.transform(
        (W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.Resampling.BICUBIC
    )
    plate = plate.filter(ImageFilter.UnsharpMask(radius=1.4, percent=118, threshold=2))
    arr = np.asarray(plate, dtype=np.float32)

    # Blend any dark outer limb corner onto lifted navy starfield (never pure black)
    luma = arr.max(axis=2, keepdims=True)
    m_dark = np.clip((38.0 - luma) / 26.0, 0.0, 1.0)
    arr = arr * (1.0 - m_dark) + star_bg * m_dark

    # Visible golden solar terminator glow sweep peaking by t=0.50 s (and smoothly ramped in preroll)
    if t_s >= 0.0:
        sweep_x = 0.15 + 0.72 * min(1.0, t_s / 1.20)
        strength = 0.55 + 0.45 * math.sin(math.pi * min(1.0, t_s / 1.00))
    else:
        sweep_x = 0.15
        strength = 0.55 * max(0.0, 1.0 + t_s / 0.75)
    dist = (xx - sweep_x) + 0.22 * (yy - 0.50)
    glow = np.exp(-((dist / 0.24) ** 2)) * strength
    tint = (
        np.array([[[28.0, 18.0, -4.0]]], dtype=np.float32) * glow
        + np.array([[[-5.0, 4.0, 16.0]]], dtype=np.float32) * (1.0 - glow)
    )
    arr = s2.lift_navy(np.clip(arr + tint, 0.0, 255.0))
    fr = Image.fromarray(np.clip(arr, 28, 255).astype(np.uint8), "RGB")
    return fr, round(H / ch, 3)


def render_r01_or_r11(
    is_loop: bool, frames_n: int, dest: Path, pool: dict[str, Path], f0_out: Path | None
) -> tuple[float, dict]:
    src_im = Image.open(pool["PIA19968.jpg"]).convert("RGB")
    src_im = ImageEnhance.Color(src_im).enhance(1.18)
    src_im = ImageEnhance.Contrast(src_im).enhance(1.10)
    xx = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :, None]
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
    star_bg = s2.get_clean_starfield()

    frames: list[Image.Image] = []
    max_up = 0.0
    f0_metrics: dict = {}
    for i in range(frames_n):
        t_s = ((i - frames_n) / FPS) if is_loop else (i / FPS)
        fr, up = _render_charon_frame(src_im, t_s, xx, yy, star_bg)
        max_up = max(max_up, up)
        if not is_loop and i == 0:
            if f0_out is not None:
                fr.save(f0_out)
            # Measure actual subject vs dark sky on the raw cropped Charon disk before navy lift
            cw = R01_CW0
            ch = cw * (H / W)
            x0, y0 = R01_CX0 - cw * 0.5, R01_CY0 - ch * 0.5
            raw_c = src_im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.Resampling.BICUBIC)
            la = np.asarray(raw_c.convert("L"))
            dark_pct = round(100.0 * float((la < 25).mean()), 1)
            f0_metrics = {
                "subject_pct": round(100.0 - dark_pct, 1),
                "black_empty_sky_pct": dark_pct,
                "scale_at_1s": round(_r01_scale(1.0), 3),
                "enlargement_1s_pct": round((_r01_scale(1.0) - 1.0) * 100.0, 1),
                "terminator_sweep_peak_s": 0.50,
            }
        frames.append(fr)

    s2.pipe_frames(frames, dest)
    GFX_OUT.mkdir(parents=True, exist_ok=True)
    out_name = "code_graphic_034_short4_r11_loop_9x16.mp4" if is_loop else "code_graphic_034_short4_r01_open_9x16.mp4"
    shutil.copy2(dest, GFX_OUT / out_name)
    return max_up, f0_metrics


def render_binary_orbit(frames_n: int, dest: Path, pool: dict[str, Path]) -> float:
    """R03 (4.00-6.60 s): real NASA Pluto + Charon discs orbiting external barycentre (zero text)."""
    bg = Image.fromarray(np.clip(s2.get_clean_starfield(), 28, 255).astype(np.uint8)).convert("RGBA")
    # Subtle explainer navy grid (Polish pass §3)
    grid_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid_ov)
    for gx in range(0, W, 90):
        gd.line((gx, 0, gx, H), fill=(120, 180, 255, 22), width=1)
    for gy in range(0, H, 90):
        gd.line((0, gy, W, gy), fill=(120, 180, 255, 22), width=1)
    bg.alpha_composite(grid_ov)

    dp, dc = 450, 232  # real diameter ratio Charon/Pluto = 1212/2377 = 0.510
    g_p = make_disc(pool["PIA19952.jpg"], dp, thresh=58, inset_frac=0.045)
    g_c = make_disc(pool["PIA19968.jpg"], dc, thresh=36, inset_frac=0.02)

    cx, cy = W // 2, H // 2 - 40
    rp, rc = 155.0, 410.0  # external barycentre outside Pluto's surface!
    tilt = 0.56  # foreshortened orbital plane for strong 3D depth

    denom = float(max(1, frames_n - 1))
    frames: list[Image.Image] = []
    for fi in range(frames_n):
        u = fi / denom
        z = 1.0 + 0.03 * u
        zw, zh = W / z, H / z
        fr = bg.transform(
            (W, H), Image.Transform.EXTENT, ((W - zw) / 2, (H - zh) / 2, (W + zw) / 2, (H + zh) / 2),
            resample=Image.Resampling.BICUBIC,
        )
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)

        # Draw subtle glowing orbital ellipses around shared barycentre
        d.ellipse((cx - rc, cy - rc * tilt, cx + rc, cy + rc * tilt), outline=(120, 210, 255, 130), width=4)
        d.ellipse((cx - rp, cy - rp * tilt, cx + rp, cy + rp * tilt), outline=(255, 224, 0, 145), width=4)

        # Shared barycentre cross marker (glowing gold)
        d.line((cx - 24, cy, cx + 24, cy), fill=(255, 224, 0, 235), width=5)
        d.line((cx, cy - 24, cx, cy + 24), fill=(255, 224, 0, 235), width=5)

        ang = -0.35 + u * (math.pi * 1.15)  # strong clear continuous orbital motion
        px = cx + rp * math.cos(ang + math.pi)
        py = cy + rp * tilt * math.sin(ang + math.pi)
        chx = cx + rc * math.cos(ang)
        chy = cy + rc * tilt * math.sin(ang)

        # Glowing connecting gravity tether line through barycentre
        d.line((px, py, chx, chy), fill=(255, 255, 255, 110), width=3)
        fr.alpha_composite(ov)

        # Depth-sort Pluto vs Charon by orbital y
        bodies = [
            (py, g_p, round(px - dp / 2), round(py - dp / 2)),
            (chy, g_c, round(chx - dc / 2), round(chy - dc / 2)),
        ]
        bodies.sort(key=lambda item: item[0])
        for _, body_im, bx, by in bodies:
            fr.alpha_composite(body_im, (bx, by))
        frames.append(fr.convert("RGB"))

    s2.pipe_frames(frames, dest)
    GFX_OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(dest, GFX_OUT / "code_graphic_034_short4_r03_binary_orbit_9x16.mp4")
    return 1.0


def render_teach_cycle(frames_n: int, dest: Path, pool: dict[str, Path]) -> tuple[float, dict]:
    """R08 (17.30-21.20 s): Single TEACH number object — 6.39 DAYS bulge cycle.
    Two unboxed lines inside <= 0.6 W, sitting inside the 16:9 centre band (y=656..1264),
    with real NASA Pluto + Charon completing a full 360-degree tidal-locked rotation."""
    bg = Image.fromarray(np.clip(s2.get_clean_starfield(), 28, 255).astype(np.uint8)).convert("RGBA")
    grid_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid_ov)
    for gx in range(0, W, 90):
        gd.line((gx, 0, gx, H), fill=(120, 180, 255, 20), width=1)
    for gy in range(0, H, 90):
        gd.line((0, gy, W, gy), fill=(120, 180, 255, 20), width=1)
    bg.alpha_composite(grid_ov)

    dp, dc = 300, 156
    g_p = make_disc(pool["PIA19952.jpg"], dp, thresh=58, inset_frac=0.045)
    g_c = make_disc(pool["PIA19968.jpg"], dc, thresh=36, inset_frac=0.02)

    f_num = ImageFont.truetype(FONT_BLACK, 80)
    f_sub = ImageFont.truetype(FONT_BOLD, 44)
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while probe.textlength("6.39 DAYS", font=f_num) > W * 0.56:
        f_num = ImageFont.truetype(FONT_BLACK, f_num.size - 2)
    while probe.textlength("ORBIT CYCLE", font=f_sub) > W * 0.56:
        f_sub = ImageFont.truetype(FONT_BOLD, f_sub.size - 2)

    cx, cy = W // 2, 470  # orbital dial cleanly above centre text band
    r_dial = 290
    r_ch = 215
    r_pl = 65

    denom = float(max(1, frames_n - 1))
    frames: list[Image.Image] = []
    text_info: dict = {}
    for fi in range(frames_n):
        u_lin = fi / denom
        # Ramp counter 0.00 -> 6.39 smoothly over 0.0..0.62 of the shot, landing on 6.39 DAYS at t=19.72 s right before VO says "6.39 days" (19.80 s)
        u_cnt = min(1.0, u_lin / 0.62)
        u_ease = 0.5 - 0.5 * math.cos(math.pi * u_cnt)
        days_val = 6.39 * u_ease

        z = 1.0 + 0.025 * u_lin
        zw, zh = W / z, H / z
        fr = bg.transform(
            (W, H), Image.Transform.EXTENT, ((W - zw) / 2, (H - zh) / 2, (W + zw) / 2, (H + zh) / 2),
            resample=Image.Resampling.BICUBIC,
        )
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)

        # Base dial ring + glowing yellow progress arc sweeping 0 -> 360 deg
        d.ellipse((cx - r_dial, cy - r_dial, cx + r_dial, cy + r_dial), outline=(120, 210, 255, 95), width=6)
        sweep_deg = max(2.0, 360.0 * u_ease)
        d.arc((cx - r_dial, cy - r_dial, cx + r_dial, cy + r_dial), start=-90.0, end=-90.0 + sweep_deg,
              fill=YELLOW, width=10)

        # Rotating Pluto + Charon (1 full 360-deg cycle mirroring the 6.39-day bulge cycle)
        ang = -math.pi / 2 + 2.0 * math.pi * u_ease
        px = cx + r_pl * math.cos(ang + math.pi)
        py = cy + r_pl * math.sin(ang + math.pi)
        chx = cx + r_ch * math.cos(ang)
        chy = cy + r_ch * math.sin(ang)
        # Elongated bulge halo linking Pluto & Charon (visualises the 1978 "elongated bulge"!)
        d.line((px, py, chx, chy), fill=(255, 224, 0, 150), width=18)
        fr.alpha_composite(ov)
        fr.alpha_composite(g_p, (round(px - dp / 2), round(py - dp / 2)))
        fr.alpha_composite(g_c, (round(chx - dc / 2), round(chy - dc / 2)))

        # Two unboxed teach lines inside 16:9 centre band (y=656..1264), width <= 0.6 W, fade in over 0.35 s
        alpha = round(255 * min(1.0, (fi / FPS) / 0.35))
        t_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(t_ov)
        num_txt = f"{days_val:.2f} DAYS"
        b1 = s2.centred(td, 930, num_txt, f_num, (255, 224, 0, alpha), stroke=7)
        b2 = s2.centred(td, 1028, "ORBIT CYCLE", f_sub, (255, 255, 255, alpha), stroke=6)
        fr.alpha_composite(t_ov)
        if fi == frames_n - 1:
            text_info = {
                "line1": num_txt, "line2": "ORBIT CYCLE",
                "font_px": [f_num.size, f_sub.size],
                "bboxes": [b1, b2],
                "max_width_frac": round(max(b1[2] - b1[0], b2[2] - b2[0]) / W, 3),
                "inside_16x9_band": (b1[1] >= BAND_Y0 and b2[3] <= BAND_Y1),
            }
        frames.append(fr.convert("RGB"))

    s2.pipe_frames(frames, dest)
    GFX_OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(dest, GFX_OUT / "code_graphic_034_short4_r08_cycle_639_9x16.mp4")
    return 1.0, text_info


def render_still_custom(shot: dict, dest: Path, pool: dict[str, Path]) -> float:
    src = pool[shot["source"]]
    im = Image.open(src).convert("RGB")
    if shot["source"] in CUSTOM_CROPS:
        im = im.crop(CUSTOM_CROPS[shot["source"]])
    im = ImageEnhance.Color(im).enhance(1.14)
    im = ImageEnhance.Contrast(im).enhance(1.08)

    sw, sh = im.size
    if sw / sh >= W / H:
        ch = float(sh)
        cw = ch * (W / H)
    else:
        cw = float(sw)
        ch = cw * (H / W)
    px_frac = float(shot.get("pan_x_frac", 0.5))
    py_frac = float(shot.get("pan_y_frac", 0.5))
    x0 = max(0.0, min(sw - cw, (sw - cw) * px_frac))
    y0 = max(0.0, min(sh - ch, (sh - ch) * py_frac))
    crop = im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.Resampling.BICUBIC)
    crop = crop.filter(ImageFilter.UnsharpMask(radius=1.4, percent=118, threshold=2))
    arr = np.asarray(crop, dtype=np.float32)
    if shot.get("star_dark"):
        st = s2.get_clean_starfield()
        luma = arr.max(axis=2, keepdims=True)
        m_dark = np.clip((44.0 - luma) / 28.0, 0.0, 1.0)
        arr = arr * (1.0 - m_dark) + st * m_dark
    arr = s2.lift_navy(arr)
    z1 = float(shot.get("z1", 1.04))
    up = round((H / ch) * z1, 3)
    if up > 2.0:
        raise ValueError(f"Upscale {up} > 2.00x on {shot['source']}")
    base = Image.fromarray(np.clip(arr, 28, 255).astype(np.uint8), "RGB")
    s2.render_symmetric_still_zoom(base, shot["frames"], z1, dest)
    return up


def render_video_pan(shot: dict, dest: Path, pool: dict[str, Path]) -> float:
    raw = s2.load_raw_video_frames(pool[shot["source"]], float(shot["offset"]), shot["frames"])
    cw = 608.0
    denom = float(max(1, shot["frames"] - 1))
    st = s2.get_clean_starfield() if shot.get("star_dark") else None
    frames = []
    for i, im in enumerate(raw):
        x0 = shot["x0_start"] + (shot["x0_end"] - shot["x0_start"]) * (i / denom)
        x0 = max(0.0, min(1920.0 - cw, x0))
        c = im.transform((W, H), Image.Transform.EXTENT, (x0, 0.0, x0 + cw, 1080.0), resample=Image.Resampling.BICUBIC)
        c = ImageEnhance.Color(c).enhance(1.16)
        c = ImageEnhance.Contrast(c).enhance(1.08)
        c = c.filter(ImageFilter.UnsharpMask(radius=1.4, percent=115, threshold=2))
        arr = np.asarray(c, dtype=np.float32)
        if st is not None:
            luma = arr.max(axis=2, keepdims=True)
            # Only lift pure black space (<14), preserving Pluto's dark reddish Cthulhu Macula terrain
            m_dark = np.clip((14.0 - luma) / 10.0, 0.0, 1.0)
            arr = arr * (1.0 - m_dark) + st * m_dark
        arr = s2.lift_navy(arr)
        frames.append(Image.fromarray(np.clip(arr, 28, 255).astype(np.uint8), "RGB"))
    s2.pipe_frames(frames, dest)
    return 1.78


def make_hook(dest: Path) -> dict:
    """Two-line >=96px hook burned from t=0.00s: PLUTO'S SECRET (yellow SECRET) / DOUBLE WORLD?"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 114)
    while max(d.textlength("PLUTO'S SECRET", font=f), d.textlength("DOUBLE WORLD?", font=f)) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y0 = 225
    b0 = s2.draw_two_colour_line(d, y0, [("PLUTO'S ", WHITE), ("SECRET", YELLOW)], f, stroke=7)
    b1 = s2.centred(d, y0 + lh, "DOUBLE WORLD?", f, WHITE, stroke=7)
    im.save(dest)
    return {"text": "PLUTO'S SECRET / DOUBLE WORLD?", "yellow_word": "SECRET", "font_px": f.size, "bboxes": [b0, b1]}


def make_cover(dest: Path, f0: Path) -> dict:
    """Custom 9:16 cover on clean frame 0: HIDDEN / TWIN? (does not repeat title words)."""
    im = Image.open(f0).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.14)
    im = ImageEnhance.Contrast(im).enhance(1.10)
    d = ImageDraw.Draw(im)
    rows = [("HIDDEN", WHITE), ("TWIN?", YELLOW)]
    size = 96
    while size < 152 and max(d.textlength(r, font=ImageFont.truetype(FONT_BLACK, size + 2)) for r, _ in rows) < W * 0.80:
        size += 2
    f = ImageFont.truetype(FONT_BLACK, size)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y = BAND_Y0 + (BAND_H - lh * 2) // 2
    boxes = [s2.centred(d, y + i * lh, r, f, c, stroke=8) for i, (r, c) in enumerate(rows)]
    im.save(dest, quality=94, subsampling=0)
    return {"file": str(dest), "rows": [r for r, _ in rows], "font_px": size, "bboxes": boxes}


def load_words() -> tuple[dict, list[dict], float]:
    doc = json.loads(WORDS_JSON.read_text())
    words = []
    for w in doc["words"]:
        t = (w.get("word") or w.get("text") or "").strip()
        s, e = round(float(w["start"]), 3), round(float(w["end"]), 3)
        words.append({**w, "word": t, "text": t, "w": t, "start": s, "end": e, "s": s, "e": e})
    return doc, words, words[-1]["e"]


def build_audio(work: Path) -> tuple[dict, Path, Path]:
    n = TOTAL_FRAMES * (SR // FPS)
    vo = s2.read_wav(VO_STEM)
    assert len(vo) == n, len(vo)
    vo_m, vo_i = sfx_kit.ebur128(VO_STEM)
    vo_m_arr = np.array(vo_m)
    speaking = (vo_m_arr > sfx_kit.SILENT) & (vo_m_arr >= vo_i - sfx_kit.SPEAKING_WITHIN)

    bed_offset = 210.0  # distinct section of 034's own pluto_score_bed_v01.mp3
    bed_raw = work / "stem_bed_raw.wav"
    s2.run([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{bed_offset:.1f}", "-t", f"{TOTAL_S:.3f}", "-i", str(BED_MP3),
        "-af", f"afade=t=in:d=0.10,afade=t=out:st={TOTAL_S - 0.35:.3f}:d=0.35",
        "-ar", str(SR), "-ac", "2", str(bed_raw),
    ])
    bed = s2.read_wav(bed_raw)[:n]
    if len(bed) < n:
        bed = np.pad(bed, ((0, n - len(bed)), (0, 0)))
    _, bi0 = sfx_kit.ebur128(bed_raw)
    bed *= 10 ** (((vo_i - 16.5) - bi0) / 20)
    bed_wav = EXP_DIR / f"{STEM}_stem_bed.wav"
    s2.write_wav(bed, bed_wav)
    T = np.arange(n) / SR
    grid = np.arange(len(vo_m)) * 0.1
    duck = np.zeros_like(grid)
    k = int(0.35 * SR)
    for _ in range(8):
        bm, _ = sfx_kit.ebur128(bed_wav)
        m = min(len(vo_m), len(bm))
        bm_arr = np.array(bm[:m])
        delta = vo_m_arr[:m] - bm_arr
        short = np.where(speaking[:m], np.clip(12.5 - delta, 0, None), 0)
        pause = np.where(~speaking[:m], np.clip(bm_arr - (vo_i - 12.5), 0, None), 0)
        need = np.maximum(short, pause)
        if not (delta[speaking[:m]] < 10.5).any() and not (bm_arr[~speaking[:m]] > vo_i - 11).any():
            break
        held = np.array([need[max(0, i - 3): min(m, i + 4)].max() for i in range(m)])
        duck[:m] = np.minimum(duck[:m] + held, 18)
        env = np.convolve(np.interp(T, grid, duck, left=0, right=0), np.ones(k) / k, mode="same")
        s2.write_wav(bed * (10 ** (-env / 20))[:, None], bed_wav)

    hits = [
        ("whoosh", 0.00, -6.5),
        ("tick", 4.00, -8.5),
        ("tick", TITLE_IN, -8.0),
        ("tick", TEACH_IN, -8.0),
        ("tick", 23.40, -8.5),
    ]
    kit = {"whoosh": KIT_DIR / "sfx_owb_whoosh_soft_v01.wav", "tick": KIT_DIR / "sfx_owb_tick_ui_v01.wav"}
    sfx = np.zeros((n, 2), dtype=np.float32)
    for kind, at, gain in hits:
        smp = s2.read_wav(kit[kind]) * (10 ** (gain / 20))
        i0 = int(round(at * SR))
        i1 = min(n, i0 + len(smp))
        sfx[i0:i1] += smp[: i1 - i0]
    sfx_wav = EXP_DIR / f"{STEM}_stem_sfx.wav"
    s2.write_wav(sfx, sfx_wav)
    _, si = sfx_kit.ebur128(sfx_wav)
    if si > vo_i - 22:
        sfx *= 10 ** ((vo_i - 22 - si) / 20)
        s2.write_wav(sfx, sfx_wav)
    for _ in range(6):
        sm, _ = sfx_kit.ebur128(sfx_wav)
        m = min(len(vo_m), len(sm))
        sm_arr = np.array(sm[:m])
        over = np.where(~speaking[:m], sm_arr - (vo_i - 8), 0)
        under = np.where(speaking[:m], 12.5 - (vo_m_arr[:m] - sm_arr), 0)
        worst = max(float(over.max()), float(under.max()))
        if worst <= 0:
            break
        sfx *= 10 ** (-(worst + 1) / 20)
        s2.write_wav(sfx, sfx_wav)

    mix_raw = work / "mix_raw.wav"
    s2.write_wav(vo + s2.read_wav(bed_wav)[:n] + s2.read_wav(sfx_wav)[:n], mix_raw)
    gain_db, limit_db, i_lufs, tp = 0.0, -2.25, -14.0, -2.0
    cal, test = work / "mix_cal.wav", work / "mix_cal_test.m4a"
    for _ in range(6):
        af = (
            f"aresample=192000,volume={gain_db:.3f}dB,"
            f"alimiter=limit={limit_db:.2f}dB:level=disabled:attack=5:release=50,aresample=48000"
        )
        s2.run(["ffmpeg", "-y", "-v", "error", "-i", str(mix_raw), "-af", af, "-ar", str(SR), "-ac", "2",
                "-t", f"{TOTAL_S:.3f}", str(cal)])
        s2.run(["ffmpeg", "-y", "-v", "error", "-i", str(cal), "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
                "-ac", "2", "-t", f"{TOTAL_S:.3f}", str(test)])
        m_i, m_tp = gso.aac_loudness(test)
        if m_i is not None and m_tp is not None:
            i_lufs, tp = m_i, m_tp
        if -14.15 <= i_lufs <= -13.85 and tp <= -1.85:
            break
        gain_db += (-14.0 - i_lufs)
        if tp > -1.85:
            limit_db -= max(0.15, tp - (-2.0))
    _, bed_i = sfx_kit.ebur128(bed_wav)
    _, sfx_i = sfx_kit.ebur128(sfx_wav)
    return (
        {
            "vo_lufs": round(vo_i, 2), "bed_lufs": round(bed_i, 2), "sfx_lufs": round(sfx_i, 2),
            "aac_integrated_lufs": round(i_lufs, 2), "aac_true_peak_dbtp": round(tp, 2),
            "sfx_hits": hits, "bed_offset_s": bed_offset,
        },
        cal,
        bed_wav,
    )


def build_contact_sheet(video: Path, dest: Path) -> None:
    """12-frame contact sheet sampling frame 0, hook, every shot, teach overlay and terminal loop."""
    times = [0.00, 1.00, 3.20, 5.20, 8.00, 10.50, 12.60, 15.50, 19.60, 22.30, 24.30, 25.60]
    tiles = []
    tw, th = 270, 480
    f = ImageFont.truetype(FONT_BOLD, 20)
    for t in times:
        raw = sp.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(video),
            "-frames:v", "1", "-vf", f"scale={tw}:{th}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ])
        im = Image.frombytes("RGB", (tw, th), raw)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 110, 30), fill=(12, 18, 30))
        d.text((8, 4), f"{t:05.2f}s", font=f, fill=(255, 224, 0))
        tiles.append(im)
    sheet = Image.new("RGB", (tw * 4, th * 3), (12, 18, 30))
    for i, tile in enumerate(tiles):
        sheet.paste(tile, ((i % 4) * tw, (i // 4) * th))
    sheet.save(dest, quality=92, subsampling=0)


def main() -> None:
    assert sha256(VO_STEM) == VO_SHA, "stage-1 VO stem changed"
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    pool = s2.load_pool_map()
    words_doc, words, last_end = load_words()

    f0 = WORK / "open_f0.png"
    lines, cuts, pool_meta, seen = [], [], [], set()
    f0_metrics: dict = {}
    teach_info: dict = {}
    acc = 0
    for i, shot in enumerate(SHOT_PLAN):
        t_in = round(acc / FPS, 3)
        acc += shot["frames"]
        t_out = round(acc / FPS, 3)
        piece = WORK / f"piece_{i:02d}.mp4"
        kind = shot["kind"]
        if kind == "r01_open_9x16":
            up, f0_metrics = render_r01_or_r11(False, shot["frames"], piece, pool, f0)
        elif kind == "r11_loop_9x16":
            up, _ = render_r01_or_r11(True, shot["frames"], piece, pool, None)
        elif kind == "binary_orbit":
            up = render_binary_orbit(shot["frames"], piece, pool)
        elif kind == "teach_cycle":
            up, teach_info = render_teach_cycle(shot["frames"], piece, pool)
        elif kind == "video_pan":
            up = render_video_pan(shot, piece, pool)
        else:
            up = render_still_custom(shot, piece, pool)

        print(f"  {shot['row']} {t_in:6.3f}-{t_out:6.3f} ({shot['frames']:3d}f) up={up:.3f}x  {shot['source']}", flush=True)
        lines.append(f"file '{piece.name}'")
        cuts.append({
            "row": shot["row"], "timeline_in": t_in, "timeline_out": t_out,
            "source": shot["source"], "upscale": up, "video": bool(shot["video"]),
            "framing": (
                {"offset": shot["offset"], "crop": [int(shot["x0_start"]), 0, 608, 1080], "output": [W, H]}
                if kind == "video_pan"
                else {"offset": shot.get("offset", 0.0), "crop": "9:16 full-bleed", "mode": "cover"}
                if shot["video"]
                else {"crop": "9:16 full-bleed", "mode": "cover"}
            ),
            "note": shot["note"],
        })
        if shot["source"] not in seen:
            seen.add(shot["source"])
            pool_meta.append({
                "id": Path(shot["source"]).stem, "file": shot["source"],
                "file_id": shot["source"], "source": shot["source"], "title": shot["title"],
            })

    assert acc == TOTAL_FRAMES, f"Expected {TOTAL_FRAMES} frames, got {acc}"
    (WORK / "list.txt").write_text("\n".join(lines) + "\n")
    pic = WORK / "picture.mp4"
    s2.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", WORK / "list.txt", "-c", "copy", pic])

    hook = make_hook(WORK / "hook.png")
    title = s2.make_title(WORK / "title.png")
    caps = s2.caption_chunks(words, last_end)
    overlays = [(WORK / "hook.png", 0.0, HOOK_END, "hook"), (WORK / "title.png", TITLE_IN, TITLE_OUT, "both")]
    for i, c in enumerate(caps):
        s2.make_caption(WORK / f"cap_{i:02d}.png", c["text"])
        if c["e"] > HOOK_END + 0.12:
            st = max(HOOK_END, c["s"])
            if c["e"] - st >= 0.18:
                overlays.append((WORK / f"cap_{i:02d}.png", round(st, 2), c["e"], "none"))

    # Apply subtle fine film grain to picture stream (Polish pass item 3: no banding on dark space) BEFORE crisp overlays
    inputs = ["-y", "-v", "error", "-i", str(pic)]
    fc = ["[0:v]noise=alls=3:allf=t[base]"]
    cur = "base"
    for k, (png, a, b, mode) in enumerate(overlays, 1):
        hold = max(0.18, b - a)
        inputs += ["-loop", "1", "-t", f"{hold:.3f}", "-i", str(png)]
        ch = ["format=rgba"]
        if mode == "hook":
            ch.append(f"fade=t=out:st={max(0.10, hold - 0.25):.3f}:d=0.25:alpha=1")
        elif mode == "both" and hold > 0.5:
            ch += ["fade=t=in:st=0:d=0.22:alpha=1", f"fade=t=out:st={hold - 0.22:.3f}:d=0.22:alpha=1"]
        ch.append(f"setpts=PTS+{a:.3f}/TB")
        fc.append(f"[{k}:v]{','.join(ch)}[ov{k}]")
        fc.append(
            f"[{cur}][ov{k}]overlay=0:0:format=auto:eof_action=pass:"
            f"enable='gte(t,{a:.3f})*lt(t,{b - 0.001:.3f})'[v{k}]"
        )
        cur = f"v{k}"

    audio, cal, bed_wav = build_audio(WORK)
    inputs += ["-i", str(cal)]
    out = EXP_DIR / f"{STEM}.mp4"
    s2.run([
        "ffmpeg", *inputs, "-filter_complex", ";".join(fc),
        "-map", f"[{cur}]", "-map", f"{len(overlays) + 1}:a:0",
        *shorts_encode_args(), "-frames:v", str(TOTAL_FRAMES),
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(out),
    ])

    cover = EXP_DIR / f"{STEM}_cover.jpg"
    cover_prev = EXP_DIR / f"{STEM}_cover_preview.jpg"
    contact = EXP_DIR / f"{STEM}_contact.jpg"
    cover_info = make_cover(cover, f0)
    shutil.copy2(f0, EXP_DIR / f"{STEM}_frame0.png")
    build_contact_sheet(out, contact)

    cuts_p, pool_p, meta_p = EXP_DIR / "cuts_v01.json", EXP_DIR / "pool_v01.json", EXP_DIR / f"{STEM}_meta.json"
    cuts_p.write_text(json.dumps(cuts, indent=2) + "\n")
    pool_p.write_text(json.dumps(pool_meta, indent=2) + "\n")
    sfx_wav = EXP_DIR / f"{STEM}_stem_sfx.wav"

    cfr_health = cfr.assess_file(out)
    (EXP_DIR / "cfr_health_v01.json").write_text(json.dumps(cfr_health, indent=2) + "\n")

    meta = {
        "id": STEM, "job": "J4931",
        "ruling": "J4931 worker build (pending Chief review): S1->S2->S3->S4 whole windows from locked v03 VO",
        "film": "034_Why-Plutos-Frozen-Heart-Has-Zero-Craters", "short_slug": "short04_double_world", "short_id": STEM,
        "format": "Keeper Question Short (OWB-2026-11-E1, full-bleed 9:16, no end card, no loop xfade)",
        "air_date": AIR_DATE, "air_slot": None, "air_note": "reserve slot for gate calendar checks only; not scheduled",
        "title": SHORT_TITLE, "alt_title": ALT_TITLE, "long_title": LONG_TITLE, "promoted_long_title": LONG_TITLE,
        "promoted_long_window_s": [TITLE_IN, TITLE_OUT],
        "hook_caption": hook["text"], "hook_yellow_word": hook["yellow_word"],
        "single_teach_overlay": {
            "text": TEACH_TEXT, "kind": "animated orbital bulge cycle dial + counter (in R08)",
            "window_s": [TEACH_IN, TEACH_OUT], **teach_info,
        },
        "frame0_e1_audit": f0_metrics,
        "window_4_8s_audit": "R03 (4.00-6.60 s) own animated binary orbit + R04 (6.60-9.40 s) real native New Horizons flyby video; zero static crop-zoom in 4-8 s.",
        "duration_s": round(TOTAL_S, 3), "frames": TOTAL_FRAMES, "fps": FPS, "resolution": f"{W}x{H}",
        "scribe_words": len(words), "spoken_words": words_doc.get("spoken_word_count"), "word_count": len(words),
        "spoken": " ".join(w["w"] for w in words),
        "vo": VO_STEM.name, "words_file": WORDS_JSON.name,
        "vo_onset_s": words[0]["s"], "first_word_start_s": words[0]["s"], "last_word_end_s": last_end,
        "loop_tail_s": round(TOTAL_S - last_end, 3),
        "e1_noun": words_doc.get("e1_noun"), "e1_surprise": words_doc.get("e1_surprise"),
        "answer_word": words_doc.get("answer_word"), "answer_start_s": words_doc.get("answer_start_s"),
        "answer_pct": words_doc.get("answer_pct"),
        "loop_contract": {
            "open_source": "PIA19968.jpg", "open_render": "code_graphic_034_short4_r01_open_9x16.mp4",
            "preroll_render": "code_graphic_034_short4_r11_loop_9x16.mp4",
            "preroll_frames": 20, "xfade": 0,
        },
        "cut_1_s": 2.40, "cut_2_s": 4.00, "max_shot_s": 3.90,
        "max_upscale": max(c["upscale"] for c in cuts),
        "loop_return_s": [25.10, round(TOTAL_S, 3)],
        "hook": hook, "title_card": title, "cover": cover_info, "audio": audio,
        "loudness": {"integrated_lufs": audio["aac_integrated_lufs"], "true_peak_dbtp": audio["aac_true_peak_dbtp"]},
        "cfr_health_ok": bool(cfr_health.get("ok")),
        "spend_gbp": 0.0,
        "sha256": {
            "mp4": sha256(out), "cover_jpg": sha256(cover), "contact_jpg": sha256(contact),
            "stem_vo_wav": sha256(VO_STEM), "stem_sfx_wav": sha256(sfx_wav), "stem_bed_wav": sha256(bed_wav),
        },
    }
    meta_p.write_text(json.dumps(meta, indent=2) + "\n")

    py = sys.executable
    (EXP_DIR / "picture_qa_v01").mkdir(exist_ok=True)
    gates = [
        ("1. gate_shorts_open.py", [py, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", out,
                                    "--air-date", AIR_DATE, "--meta", meta_p, "--vo", VO_STEM, "--sheet-dir", EXP_DIR]),
        ("2. picture_qa.py", [py, REPO / "scripts/picture_qa.py", out, "--cuts", cuts_p, "--pool", pool_p,
                              "--pool", POOL_JSON, "--out-dir", EXP_DIR / "picture_qa_v01"]),
        ("3. polish_gate.py", [py, REPO / "scripts/polish_gate.py", out, "--cuts", cuts_p,
                               "--out", EXP_DIR / "polish_gate_v01.json"]),
        ("4. music_gate.py", [py, REPO / "scripts/music_gate.py", REPO_FILM, "--bed", BED_MP3, "--video", out,
                              "--out", EXP_DIR / "music_gate_v01.json"]),
        ("5. sfx_kit.py level", [py, REPO / "scripts/sfx_kit.py", "level", "--vo", VO_STEM, "--sfx", sfx_wav,
                                 "--bed", bed_wav, "--minutes", f"{TOTAL_S / 60:.3f}",
                                 "--out", EXP_DIR / "sfx_level_v01.json"]),
        ("6. thumb_preview.py short", [py, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", cover,
                                       "--out", cover_prev]),
    ]
    rep = [
        f"# Gate report: `{STEM}.mp4` (J4931)",
        "",
        f"- File: `{out}`",
        f"- sha256 `{meta['sha256']['mp4']}`",
        f"- {TOTAL_FRAMES} frames, {TOTAL_S:.3f} s, AAC {audio['aac_integrated_lufs']} LUFS / {audio['aac_true_peak_dbtp']} dBTP",
        f"- Frame-0 E1 audit: subject={f0_metrics['subject_pct']}% (>=60%), empty_sky={f0_metrics['black_empty_sky_pct']}% (<=30%), 1s_enlargement={f0_metrics['enlargement_1s_pct']}% (>=15%), max_upscale={meta['max_upscale']}x (<=2.00x)",
        "",
    ]
    rcs = []
    for name, cmd in gates:
        g = sp.run([str(c) for c in cmd], capture_output=True, text=True)
        rcs.append(g.returncode)
        rep += [f"## {name} (rc={g.returncode})", "```text", (g.stdout + "\n" + g.stderr).strip()[-2500:], "```", ""]
    cfr_rc = 0 if cfr_health.get("ok") else 1
    rcs.append(cfr_rc)
    rep += [
        f"## 7. orbit_cfr_delivery.assess_file (rc={cfr_rc})",
        "```json",
        json.dumps(cfr_health, indent=2),
        "```",
        "",
    ]
    (EXP_DIR / "GATE_REPORT_v01.md").write_text("\n".join(rep) + "\n")
    print("\n".join(rep), flush=True)
    if any(rcs):
        raise SystemExit(f"gate rcs {rcs}")
    shutil.rmtree(WORK, ignore_errors=True)


if __name__ == "__main__":
    main()
