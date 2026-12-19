#!/usr/bin/env python3
"""031 Magnetic Field Flip — Backlog Short #4 v05 Assembler (J6393).

Title: Could Earth's Magnetic Flip Bring Auroras to the Whole World?
Slug / Stem: global_auroras / 031_short_global_auroras_v05
Parent Long (031): What Happens When Earth's Magnetic Field Flips? (183 Times So Far) (G5uMANXHtNU)

v05 targeted FIX from non-producer QA J6392 (PR #2117) & J6382 (PR #2111):
- Replaces ONE row only: S08 (19.40-22.08 s), replacing the soft 2.00x HDEV crop
  (`hdev_earth_views_orig.mp4`, native 720p) with razor-sharp 2048x2048 NASA DSCOVR/VIIRS
  Blue Marble Western Hemisphere (`GSFC_20171208_Archive_e000678.jpg`, 0.45x-0.47x downsampled,
  zero upscale) composited into a settled, vertically inverted NASA SVS 3822 magnetic dipole
  (`svs_3822_magfield_left.mp4` t=63.8-66.9 s, electric-blue north / golden-amber south) matching
  "settled and locked the compass south" with smooth settle motion and zero back-to-back graphics.
- Keeps S01-S07, S01_loop, VO, captions, SRT, title window, hook, end card, score bed and SFX
  100% unchanged from v04, in its own `v05` folder so v04 on the NAS is untouched.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess as sp
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NAS_FILM = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
    "031_What-Happens-When-Earths-Magnetic-Field-Flips"
)
NAS_EDIT = NAS_FILM / "07_Edit-Project"
NAS_SHORTS = NAS_FILM / "10_Shorts"
SHORT_SLUG = "global_auroras"
STEM = "031_short_global_auroras_v05"
NAS_SUB_OUT = NAS_SHORTS / SHORT_SLUG / "06_Final-Exports" / "v05"

SVS_ORIG = NAS_EDIT / "svs_moving_v01" / "originals"
HARVEST = NAS_EDIT / "harvest_v01"
V02_CUTS = NAS_EDIT / "full_master_v02_work" / "cuts"
NAS_PLATES = NAS_EDIT / "nas_plates_v01"

VO_WAV = NAS_FILM / "02_Voiceover" / "magnetic_field_flip_vo_v02a.wav"
EXPECTED_VO_SHA256 = "3444635a3efa951a1031d6681390053abd9cdd3cc1ed97d537086ee7de86b3c6"
STT_JSON = NAS_FILM / "02_Voiceover" / "stt" / "magnetic_field_flip_vo_v02a" / "stt_raw.json"
BED_MP3 = NAS_FILM / "05_Music" / "magnetic_field_flip_score_bed_v01.mp3"
KIT_DIR = NAS_FILM / "06_Sound-Effects" / "kit_v01"

SCRATCH_ROOT = Path(os.environ.get("STUDIO_SCRATCH", "/Volumes/MiniWork/scratch"))
WORK = SCRATCH_ROOT / "j6393_work" / "build_v05"
LOCAL_OUT = SCRATCH_ROOT / "j6393_work" / "out_v05"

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
YELLOW = (255, 224, 0, 255)
NAVY_FLOOR = np.array([28.0, 38.0, 58.0], dtype=np.float32)

SHORT_TITLE = "Could Earth's Magnetic Flip Bring Auroras to the Whole World?"
AIR_DATE = "2026-12-26"
LONG_TITLE = "What Happens When Earth's Magnetic Field Flips? (183 Times So Far)"
TITLE_ROWS = [
    "What Happens When",
    "Earth's Magnetic",
    "Field Flips?",
    "(183 Times So Far)",
]
END_CARD_LINE = "Full film on the channel"
END_ROWS = [
    ("What Happens When", WHITE),
    ("Earth's Magnetic", WHITE),
    ("Field Flips?", WHITE),
    ("(183 Times So Far)", WHITE),
    (END_CARD_LINE, YELLOW),
]
HOOK_ROWS = [("GLOBAL", WHITE), ("AURORAS?", YELLOW)]
COVER_ROWS = [("GLOBAL", WHITE), ("AURORAS?", YELLOW)]

HOOK_END = 1.76
TITLE_IN, TITLE_OUT = 10.08, 13.32

VO_SEGMENTS = [
    (480.80, 484.74),  # s78 (3.94 s, 12w)
    (493.66, 499.28),  # s80 (5.62 s, 20w)
    (534.48, 546.38),  # s84 (11.90 s, 30w)
]
VO_LEAD_S = 0.08
VO_GAPS = [0.22, 0.22]
TOTAL_S = 23.00
END_CARD_IN = 22.08

CODE_GRAPHIC_NAME = "code_graphic_031_short4_generations_scale_v05.mp4"

SHOT_PLAN = [
    {
        "row": "S01",
        "in": 0.00,
        "out": 1.80,
        "kind": "s01_iss_aurora_open",
        "source": "plate_031_r02a_iss_aurora_v01.mp4",
        "title": "Green Aurora Curtain Over Night Cities from the International Space Station (NASA ISS)",
        "offset": 0.10,
    },
    {
        "row": "S02",
        "in": 1.80,
        "out": 4.12,
        "kind": "s02_magnetosphere",
        "source": "svs_20297_van_allen_earth_only.mp4",
        "title": "Earth Magnetosphere and Solar Wind Stream (NASA SVS 20297)",
        "offset": 6.4,
    },
    {
        "row": "S03",
        "in": 4.12,
        "out": 6.40,
        "kind": "s03_africa",
        "source": "GSFC_20171208_Archive_e001788.jpg",
        "title": "Blue Marble Eastern Hemisphere Over Africa (NASA VIIRS GSFC e001788)",
        "offset": 0.0,
    },
    {
        "row": "S04",
        "in": 6.40,
        "out": 10.08,
        "kind": "s04_pacific",
        "source": "svs_12312_epic_earth_timelapse.mp4",
        "title": "One Year in the Life of Earth Over the Pacific Ocean (NASA DSCOVR EPIC 12312)",
        "offset": 25.0,
    },
    {
        "row": "S05",
        "in": 10.08,
        "out": 13.36,
        "kind": "s05_night_cities_aurora",
        "source": "iss052e007857_aurora_timelapse.mp4",
        "title": "Earth Night Lights and Aurora from the International Space Station (NASA ISS052E007857)",
        "offset": 0.20,
    },
    {
        "row": "S06",
        "in": 13.36,
        "out": 16.76,
        "kind": "s06_generations_graphic",
        "source": CODE_GRAPHIC_NAME,
        "title": "Global Auroras 40-400 Generations Vertical Animated Scale Graphic (031 Short 4 S06)",
        "offset": 0.0,
    },
    {
        "row": "S07",
        "in": 16.76,
        "out": 19.40,
        "kind": "s07_liquid_core",
        "source": "svs_12296_earth_interior_cutaway.mp4",
        "title": "Earth Interior Cutaway Showing Liquid Iron Outer Core (NASA SVS 12296)",
        "offset": 1.60,
    },
    {
        "row": "S08",
        "in": 19.40,
        "out": 22.08,
        "kind": "s08_settled_dipole",
        "source": "GSFC_20171208_Archive_e000678.jpg",
        "title": "Blue Marble Western Hemisphere Over Settled Dipole Field Lines (NASA VIIRS GSFC e000678 + NASA SVS 3822)",
        "offset": 63.8,
    },
    {
        "row": "S01_loop",
        "in": 22.08,
        "out": 23.00,
        "kind": "match0",
        "source": f"frame0_hold_{SHORT_SLUG}_v05.png",
        "title": "Opening frame held for seamless loop",
        "offset": 0.0,
    },
]


def run(cmd: list) -> None:
    sp.run([str(c) for c in cmd], check=True)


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
    stroke_fill = (16, 24, 48, alpha)
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return list(draw.textbbox((x, y), text, font=font, stroke_width=stroke))


def lift_navy_floor(arr: np.ndarray) -> np.ndarray:
    knee = 96.0
    t = np.clip(arr / knee, 0.0, 1.0)
    s = t * t * (3.0 - 2.0 * t)
    lifted = NAVY_FLOOR + (knee - NAVY_FLOOR) * (0.35 * s) + 0.65 * arr
    w = np.clip((arr - knee) / 48.0, 0.0, 1.0)
    w = w * w * (3.0 - 2.0 * w)
    out = lifted * (1.0 - w) + arr * w
    return np.clip(np.maximum(out, NAVY_FLOOR), 28.0, 255.0)


def crop_affine_9x16(im: Image.Image, cx: float, cy: float, cw: float, ch: float) -> Image.Image:
    sx = cw / W
    sy = ch / H
    tx = cx - cw / 2.0
    ty = cy - ch / 2.0
    return im.transform((W, H), Image.Transform.AFFINE, (sx, 0.0, tx, 0.0, sy, ty), resample=Image.Resampling.BICUBIC)


def load_raw_video_frames(src: Path, offset: float, frames_n: int, sw: int = 1920, sh: int = 1080, speed: float = 1.0) -> list[Image.Image]:
    dur_need = (frames_n / FPS) * speed + 0.8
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


def pipe_frames(frames: list[Image.Image], dest: Path) -> None:
    proc = sp.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
            "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-video_track_timescale", "25000", str(dest),
        ],
        stdin=sp.PIPE,
    )
    assert proc.stdin is not None
    for im in frames:
        proc.stdin.write(im.convert("RGB").tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"Failed encoding {dest}")


def grade_svs3822_vertical(im_16x9: Image.Image, cx: float, cy: float, ch: float) -> np.ndarray:
    cw = ch * 9.0 / 16.0
    crop = crop_affine_9x16(im_16x9, cx, cy, cw, ch)
    a = np.asarray(crop, dtype=np.float32) / 255.0
    r = 28.0 + 216.0 * np.power(np.clip(a[:, :, 0], 0, 1), 0.48)
    g = 38.0 + 212.0 * np.power(np.clip(a[:, :, 1], 0, 1), 0.48)
    b = 58.0 + 194.0 * np.power(np.clip(a[:, :, 2], 0, 1), 0.46)
    return lift_navy_floor(np.stack([r, g, b], axis=-1))


def build_voice_plan() -> tuple[list[dict], list[dict], float]:
    stt = json.loads(STT_JSON.read_text())
    raw_words = [w for w in stt["words"] if w.get("type") == "word" and w.get("text", "").strip()]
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


def render_shot(shot: dict, dest: Path, open_f0: Path, graphic_out: Path) -> float:
    dur_s = round(shot["out"] - shot["in"], 3)
    frames_n = round(dur_s * FPS)
    kind = shot["kind"]

    if kind == "match0":
        im = Image.open(open_f0).convert("RGB")
        pipe_frames([im] * frames_n, dest)
        return 1.99

    if kind == "s01_iss_aurora_open":
        # Real NASA ISS night aurora arching over glowing golden city lights & textured clouds.
        # Unique opener (distinct from 031 Short 1 svs_3822 and Short 2 Sun); zero ISS hull/watermark.
        src = NAS_PLATES / "plate_031_r02a_iss_aurora_v01.mp4"
        raw = load_raw_video_frames(src, offset=shot["offset"], frames_n=frames_n, sw=1920, sh=1080, speed=1.75)
        frames = []
        for i, im in enumerate(raw):
            u = i / max(1, frames_n - 1)
            ch = 1040.0 - 75.0 * u          # upscale 1.85x -> 1.99x <= 2.00x
            cw = ch * 9.0 / 16.0
            cx = 1240.0 + 240.0 * u         # frame 0 starts over bright city lights + green aurora
            cy = 550.0 + 18.0 * u
            crop = crop_affine_9x16(im, cx, cy, cw, ch)
            crop = ImageEnhance.Color(crop).enhance(1.32)
            crop = ImageEnhance.Contrast(crop).enhance(1.18)
            crop = crop.filter(ImageFilter.UnsharpMask(radius=1.4, percent=145, threshold=2))
            arr = lift_navy_floor(np.asarray(crop, dtype=np.float32))
            frame = Image.fromarray(arr.astype(np.uint8))
            if i == 0:
                frame.save(open_f0)
            frames.append(frame)
        pipe_frames(frames, dest)
        return 1.99

    if kind == "s02_magnetosphere":
        # 4K NASA SVS 20297 glowing solar wind & Earth magnetosphere bow shock (upscale 1.04x).
        # Bright orange/gold solar limb on entry gives a strong visual cut from night aurora S01.
        src = SVS_ORIG / "svs_20297_van_allen_earth_only.mp4"
        raw = load_raw_video_frames(src, offset=shot["offset"], frames_n=frames_n, sw=3840, sh=2160, speed=2.2)
        frames = []
        for i, im in enumerate(raw):
            u = i / max(1, frames_n - 1)
            ch = 1960.0 - 120.0 * u
            cw = ch * 9.0 / 16.0
            cx = 620.0 + 1140.0 * u         # sweeps cleanly from fiery Sun into Earth's dipole field
            cy = 1020.0 + 20.0 * u
            crop = crop_affine_9x16(im, cx, cy, cw, ch)
            a = np.asarray(crop, dtype=np.float32) / 255.0
            r = 28.0 + 224.0 * np.power(np.clip(a[:, :, 0], 0, 1), 0.50)
            g = 38.0 + 212.0 * np.power(np.clip(a[:, :, 1], 0, 1), 0.48) + 18.0 * a[:, :, 0]
            b = 58.0 + 195.0 * np.power(np.clip(a[:, :, 2], 0, 1), 0.44) + 28.0 * a[:, :, 1]
            arr = lift_navy_floor(np.stack([r, g, b], axis=-1))
            frames.append(Image.fromarray(arr.astype(np.uint8)))
        pipe_frames(frames, dest)
        return 1.04

    if kind == "s03_africa":
        bm_src = Image.open(HARVEST / "GSFC_20171208_Archive_e001788.jpg").convert("RGB")
        bm_5k = bm_src.resize((5750, 5750), Image.Resampling.LANCZOS)
        frames = []
        for i in range(frames_n):
            u = i / max(1, frames_n - 1)
            ch = 3600.0 - 340.0 * u
            cw = ch * 9.0 / 16.0
            cx = 2360.0 - 150.0 * u
            cy = 2780.0 - 140.0 * u
            crop = crop_affine_9x16(bm_5k, cx, cy, cw, ch)
            crop = ImageEnhance.Color(crop).enhance(1.12)
            crop = ImageEnhance.Contrast(crop).enhance(1.08)
            crop = crop.filter(ImageFilter.UnsharpMask(radius=1.4, percent=120, threshold=2))
            arr = lift_navy_floor(np.asarray(crop, dtype=np.float32))
            frames.append(Image.fromarray(arr.astype(np.uint8)))
        pipe_frames(frames, dest)
        return 0.29

    if kind == "s04_pacific":
        src_fg = SVS_ORIG / "svs_12312_epic_earth_timelapse.mp4"
        src_bg = SVS_ORIG / "svs_3822_magfield_left.mp4"
        raw_fg = load_raw_video_frames(src_fg, offset=shot["offset"], frames_n=frames_n, sw=1920, sh=1080, speed=1.4)
        raw_bg = load_raw_video_frames(src_bg, offset=50.0, frames_n=frames_n, sw=1920, sh=1080, speed=1.6)
        yy_f, xx_f = np.mgrid[:H, :W].astype(np.float32)
        frames = []
        for i in range(frames_n):
            u = i / max(1, frames_n - 1)
            bg_arr = grade_svs3822_vertical(raw_bg[i], cx=1050.0 + 110.0 * u, cy=540.0, ch=1040.0 - 50.0 * u)
            ch = 1380.0 - 95.0 * u
            cw = ch * 9.0 / 16.0
            fg_crop = crop_affine_9x16(raw_fg[i], cx=960.0, cy=540.0, cw=cw, ch=ch)
            fg_crop = ImageEnhance.Contrast(ImageEnhance.Color(fg_crop).enhance(1.16)).enhance(1.10)
            fg_arr = np.asarray(fg_crop, dtype=np.float32)
            earth_r = 376.0 * (H / ch)
            dist = np.sqrt((xx_f - W / 2.0) ** 2 + (yy_f - H / 2.0) ** 2)
            limb_glow = np.exp(-((dist - earth_r) / 42.0) ** 2)[:, :, None] * np.array([36.0, 68.0, 118.0], dtype=np.float32)
            earth_alpha = np.clip((earth_r + 4.0 - dist) / 14.0, 0.0, 1.0)[:, :, None]
            comp = (bg_arr + limb_glow) * (1.0 - earth_alpha) + lift_navy_floor(fg_arr) * earth_alpha
            comp = lift_navy_floor(comp)
            frames.append(Image.fromarray(comp.astype(np.uint8)))
        pipe_frames(frames, dest)
        return 1.49

    if kind == "s05_night_cities_aurora":
        src = V02_CUTS / "109_R52_c2.mp4"
        raw = load_raw_video_frames(src, offset=shot["offset"], frames_n=frames_n, sw=1920, sh=1080, speed=1.25)
        frames = []
        for i, im in enumerate(raw):
            u = i / max(1, frames_n - 1)
            ch = 980.0 - 20.0 * u           # upscale 1.96x -> 2.00x; 100% clear of top-left ISS truss
            cw = ch * 9.0 / 16.0
            cx = 1320.0 + 140.0 * u         # frames emerald aurora arc + glowing city lights
            cy = 560.0 - 10.0 * u
            crop = crop_affine_9x16(im, cx, cy, cw, ch)
            crop = ImageEnhance.Color(crop).enhance(1.26)
            crop = ImageEnhance.Contrast(crop).enhance(1.16)
            arr = lift_navy_floor(np.asarray(crop, dtype=np.float32))
            frames.append(Image.fromarray(arr.astype(np.uint8)))
        pipe_frames(frames, dest)
        return 2.00

    if kind == "s06_generations_graphic":
        src_bg = SVS_ORIG / "svs_3822_magfield_left.mp4"
        raw_bg = load_raw_video_frames(src_bg, offset=30.0, frames_n=frames_n, sw=1920, sh=1080, speed=1.6)

        f_kicker = ImageFont.truetype(FONT_BOLD, 42)
        f_label = ImageFont.truetype(FONT_BOLD, 38)
        f_big = ImageFont.truetype(FONT_BLACK, 58)
        f_sub = ImageFont.truetype(FONT_BOLD, 40)

        grid_mask = np.zeros((H, W, 1), dtype=np.float32)
        grid_mask[:, ::90, 0] = 1.0
        grid_mask[::90, :, 0] = 1.0
        grid_col = np.array([48.0, 78.0, 118.0], dtype=np.float32)

        frames = []
        for i in range(frames_n):
            u = i / max(1, frames_n - 1)
            t_loc = i / FPS
            bg_arr = grade_svs3822_vertical(raw_bg[i], cx=1010.0 + 100.0 * u, cy=540.0, ch=1040.0 - 45.0 * u)
            bg_arr = bg_arr * 0.64 + np.array([12.0, 18.0, 32.0], dtype=np.float32)
            bg_arr = bg_arr * (1.0 - 0.25 * grid_mask) + grid_col * (0.25 * grid_mask)
            bg_arr = lift_navy_floor(bg_arr)
            im = Image.fromarray(bg_arr.astype(np.uint8)).convert("RGBA")

            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)

            fade_in = min(1.0, max(0.0, t_loc / 0.30))
            fade_out = min(1.0, max(0.0, (dur_s - t_loc) / 0.25))
            a_master = min(fade_in, fade_out)
            al = int(round(255 * a_master))

            if al > 4:
                bx0 = 220
                centred(od, 690, "GLOBAL AURORAS", f_kicker, (215, 232, 255, al), stroke=6)

                p1 = min(1.0, max(0.0, (t_loc - 0.10) / 0.40))
                p1 = 1.0 - (1.0 - p1) ** 3
                a1 = int(round(al * min(1.0, max(0.0, (t_loc - 0.05) / 0.25))))
                if a1 > 4:
                    od.text((bx0, 775), "1 GENERATION", font=f_label, fill=(195, 220, 255, a1), stroke_width=5, stroke_fill=(16, 24, 48, a1))
                    w1 = max(8, int(round(88 * p1)))
                    od.rounded_rectangle((bx0, 828, bx0 + w1, 862), radius=10, fill=(96, 198, 255, a1))

                p2 = min(1.0, max(0.0, (t_loc - 0.28) / 1.10))
                p2 = 1.0 - (1.0 - p2) ** 3
                a2 = int(round(al * min(1.0, max(0.0, (t_loc - 0.20) / 0.28))))
                if a2 > 4:
                    centred(od, 905, "40–400 GENERATIONS", f_big, (255, 224, 0, a2), stroke=7)
                    w2 = max(12, int(round(640 * p2)))
                    od.rounded_rectangle((bx0, 988, bx0 + w2, 1034), radius=14, fill=(255, 212, 0, a2))
                    if w2 > 40:
                        od.ellipse((bx0 + w2 - 18, 993, bx0 + w2 + 6, 1029), fill=(255, 250, 185, a2))

                a3 = int(round(al * min(1.0, max(0.0, (t_loc - 0.65) / 0.35))))
                if a3 > 4:
                    centred(od, 1072, "A FEW THOUSAND YEARS", f_sub, (255, 255, 255, a3), stroke=6)

            im.alpha_composite(ov)
            frames.append(im.convert("RGB"))
        pipe_frames(frames, dest)
        shutil.copy2(dest, graphic_out)
        return 1.00

    if kind == "s07_liquid_core":
        src_fg = SVS_ORIG / "svs_12296_earth_interior_cutaway.mp4"
        src_bg = SVS_ORIG / "svs_3822_magfield_left.mp4"
        raw_fg = load_raw_video_frames(src_fg, offset=shot["offset"], frames_n=frames_n, sw=1920, sh=1080, speed=1.6)
        raw_bg = load_raw_video_frames(src_bg, offset=58.0, frames_n=frames_n, sw=1920, sh=1080, speed=1.6)
        yy_f, xx_f = np.mgrid[:H, :W].astype(np.float32)
        frames = []
        for i in range(frames_n):
            u = i / max(1, frames_n - 1)
            bg_arr = grade_svs3822_vertical(raw_bg[i], cx=1060.0 + 90.0 * u, cy=540.0, ch=1040.0 - 45.0 * u)
            ch = 1140.0 - 80.0 * u
            cw = ch * 9.0 / 16.0
            fg_crop = crop_affine_9x16(raw_fg[i], cx=960.0, cy=540.0, cw=cw, ch=ch)
            fg_crop = ImageEnhance.Color(fg_crop).enhance(1.16)
            fg_crop = ImageEnhance.Contrast(fg_crop).enhance(1.10)
            fg_arr = np.asarray(fg_crop, dtype=np.float32)
            earth_r = 304.0 * (H / ch)
            dist = np.sqrt((xx_f - W / 2.0) ** 2 + (yy_f - H / 2.0) ** 2)
            limb_glow = np.exp(-((dist - earth_r) / 38.0) ** 2)[:, :, None] * np.array([62.0, 52.0, 96.0], dtype=np.float32)
            earth_alpha = np.clip((earth_r + 3.0 - dist) / 12.0, 0.0, 1.0)[:, :, None]
            comp = (bg_arr + limb_glow) * (1.0 - earth_alpha) + lift_navy_floor(fg_arr) * earth_alpha
            comp = lift_navy_floor(comp)
            frames.append(Image.fromarray(comp.astype(np.uint8)))
        pipe_frames(frames, dest)
        return 1.81

    if kind == "s08_settled_dipole":
        # Razor-sharp 2048x2048 NASA Blue Marble Western Hemisphere (0.45x-0.47x downsampled)
        # centered inside a settled, vertically inverted NASA SVS 3822 magnetic dipole
        # (electric-blue top pole, golden-amber bottom pole = compass locked south).
        src_bg = SVS_ORIG / "svs_3822_magfield_left.mp4"
        raw_bg = load_raw_video_frames(src_bg, offset=shot["offset"], frames_n=frames_n, sw=1920, sh=1080, speed=1.15)
        earth_src = Image.open(HARVEST / "GSFC_20171208_Archive_e000678.jpg").convert("RGB")
        # Measured true Earth disc in 2048x2048 e000678: center=(1038.5, 1038.0), radius=817.2 px.
        ecx, ecy, r_true = 1038.5, 1038.0, 817.2
        pad = Image.new("RGB", (6000, 6000), (0, 0, 0))
        pad.paste(earth_src, (int(round(3000 - ecx)), int(round(3000 - ecy))))
        yy_f, xx_f = np.mgrid[:H, :W].astype(np.float32)
        frames = []
        for i in range(frames_n):
            u = i / max(1, frames_n - 1)
            bg_raw = raw_bg[i].transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            cx_p = 969.4 - 10.9 * u
            cy_p = 417.0 + 6.1 * u
            bg_ch = 1040.0 - 24.0 * u
            bg_cw = bg_ch * 9.0 / 16.0
            bg_cy = max(bg_ch / 2.0, min(1080.0 - bg_ch / 2.0, cy_p + 35.0))
            bg_crop = crop_affine_9x16(bg_raw, cx=cx_p, cy=bg_cy, cw=bg_cw, ch=bg_ch)
            bg_crop = bg_crop.filter(ImageFilter.UnsharpMask(radius=1.2, percent=135, threshold=2))
            a = np.asarray(bg_crop, dtype=np.float32) / 255.0
            r = 28.0 + 216.0 * np.power(np.clip(a[:, :, 0], 0, 1), 0.48)
            g = 38.0 + 212.0 * np.power(np.clip(a[:, :, 1], 0, 1), 0.48)
            b = 58.0 + 194.0 * np.power(np.clip(a[:, :, 2], 0, 1), 0.46)
            bg_arr = lift_navy_floor(np.stack([r, g, b], axis=-1))

            earth_cy_out = H / 2.0 + (cy_p - bg_cy) * (H / bg_ch)
            earth_cx_out = W / 2.0
            target_r = 368.0 + 14.0 * u     # gentle monotonic settle (upscale 0.45x -> 0.47x)
            ch_e = r_true * H / target_r
            cw_e = ch_e * 9.0 / 16.0
            dy_src = (H / 2.0 - earth_cy_out) * (ch_e / H)
            fg_crop = crop_affine_9x16(pad, cx=3000.0, cy=3000.0 + dy_src, cw=cw_e, ch=ch_e)
            fg_crop = ImageEnhance.Color(fg_crop).enhance(1.24)
            fg_crop = ImageEnhance.Contrast(fg_crop).enhance(1.16)
            fg_crop = fg_crop.filter(ImageFilter.UnsharpMask(radius=1.0, percent=130, threshold=2))
            fg_arr = np.asarray(fg_crop, dtype=np.float32)

            earth_r = target_r - 3.0
            dist = np.sqrt((xx_f - earth_cx_out) ** 2 + (yy_f - earth_cy_out) ** 2)
            limb_glow = np.exp(-((dist - earth_r) / 36.0) ** 2)[:, :, None] * np.array([36.0, 88.0, 158.0], dtype=np.float32)
            earth_alpha = np.clip((earth_r + 1.5 - dist) / 7.0, 0.0, 1.0)[:, :, None]
            comp = (bg_arr + limb_glow) * (1.0 - earth_alpha) + np.clip(fg_arr, 20.0, 255.0) * earth_alpha
            comp = np.clip(comp, 24.0, 255.0)
            frames.append(Image.fromarray(comp.astype(np.uint8)))
        pipe_frames(frames, dest)
        return 0.47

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
    f = font_for(LINE_H * 0.86)
    while max(d.textlength(r, font=f) for r in TITLE_ROWS) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    gap = d.textbbox((0, 0), "Hg", font=f)[3] + 12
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
    f = font_for(LINE_H * 0.76)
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


def full_caption_chunks(words: list[dict], vo_end: float) -> list[dict]:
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
        end = min(nxt, c[-1]["e"] + 0.30, vo_end)
        text = " ".join(x["w"] for x in c).strip()
        out.append({"text": text, "s": round(start, 2), "e": round(max(start + 0.20, min(end, vo_end)), 2)})
    return out


def burned_caption_chunks(all_chunks: list[dict]) -> list[dict]:
    out = []
    for c in all_chunks:
        s, e = c["s"], c["e"]
        if e <= TITLE_IN or s >= TITLE_OUT:
            out.append({"text": c["text"].rstrip(",."), "s": s, "e": e})
    return [c for c in out if c["e"] - c["s"] >= 0.18]


def _fmt_srt_ts(t: float) -> str:
    ms = int(round(max(0.0, t) * 1000))
    hh, rem = divmod(ms, 3600000)
    mm, rem = divmod(rem, 60000)
    ss, ms = divmod(rem, 1000)
    return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"


def write_srt(chunks: list[dict], dest: Path) -> None:
    lines = []
    for idx, c in enumerate(chunks, 1):
        lines.append(f"{idx}\n{_fmt_srt_ts(c['s'])} --> {_fmt_srt_ts(c['e'])}\n{c['text']}\n")
    dest.write_text("\n".join(lines), encoding="utf-8")


def make_cover(dest: Path, f0_png: Path) -> dict:
    im = Image.open(f0_png).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.16)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    d = ImageDraw.Draw(im)
    size = 72
    while size < 132:
        trial = ImageFont.truetype(FONT_BLACK, size + 2)
        if max(d.textlength(r, font=trial) for r, _ in COVER_ROWS) > W * 0.80:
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
        parts.append(read_wav(p))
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

    bed_raw = work / "stem_bed_raw.wav"
    run([
        "ffmpeg", "-y", "-v", "error", "-ss", "480.0", "-t", f"{total:.3f}",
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
        ("tick", TITLE_IN, -8.5),
        ("tick", 13.46, -8.0),
        ("tick", 13.96, -8.0),
        ("rumble", 16.78, -10.5),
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
        "sfx_hits": len(hits),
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


def make_review_contact_sheet(mp4_path: Path, out_jpg: Path) -> None:
    cols, rows_n = 5, 2
    tw, th = 360, 640
    header_h = 28
    sheet = Image.new("RGB", (cols * tw, rows_n * (th + header_h)), (14, 18, 26))
    dr = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(FONT_BOLD, 16)
    for idx, shot in enumerate(SHOT_PLAN):
        mid_t = round(0.5 * (shot["in"] + shot["out"]), 2)
        raw = sp.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{mid_t:.2f}", "-i", str(mp4_path),
            "-vf", f"scale={tw}:{th}:flags=lanczos", "-frames:v", "1",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ])
        im = Image.frombytes("RGB", (tw, th), raw)
        c = idx % cols
        r = idx // cols
        x0 = c * tw
        y0 = r * (th + header_h)
        dr.text((x0 + 8, y0 + 5), f"{idx+1:02d} {shot['row']} ({mid_t:.1f}s) {shot['source'][:18]}", font=f, fill=(235, 240, 250))
        sheet.paste(im, (x0, y0 + header_h))
    sheet.save(out_jpg, quality=92)


def main() -> None:
    vo_sha = sha256(VO_WAV)
    if vo_sha != EXPECTED_VO_SHA256:
        raise SystemExit(f"VO sha256 mismatch: {vo_sha} != {EXPECTED_VO_SHA256}")
    print(f"Verified locked VO SHA-256: {vo_sha}", flush=True)

    for d in (WORK, LOCAL_OUT):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    NAS_SUB_OUT.mkdir(parents=True, exist_ok=True)

    slices, words, last_word_end = build_voice_plan()
    joined = " ".join(w["w"] for w in words)
    print(f"Spoken words: {len(words)} | VO: {VO_LEAD_S:.2f}-{last_word_end:.2f} s | Total: {TOTAL_S:.2f} s", flush=True)

    open_f0 = WORK / "open_f0.png"
    graphic_out = LOCAL_OUT / CODE_GRAPHIC_NAME
    concat_lines = []
    cuts_meta = []
    pool_meta = []
    seen_sources = set()

    for idx, shot in enumerate(SHOT_PLAN):
        piece = WORK / f"piece_{idx:02d}.mp4"
        up = render_shot(shot, piece, open_f0, graphic_out)
        concat_lines.append(f"file '{piece.name}'")
        cuts_meta.append({
            "row": shot["row"],
            "timeline_in": shot["in"],
            "timeline_out": shot["out"],
            "source": shot["source"],
            "upscale": up,
            "framing": {"offset": shot["offset"]},
            "video": True,
        })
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
    all_caps = full_caption_chunks(words, last_word_end)
    caps = burned_caption_chunks(all_caps)
    for i, c in enumerate(caps):
        c["bbox"] = make_caption(WORK / f"cap_{i:02d}.png", c["text"])

    aud = build_audio(WORK, slices, TOTAL_S)
    cal_wav, aac_i, aac_tp = calibrate_aac_wav(WORK, WORK / "mix.wav", TOTAL_S)
    aud["aac_lufs"] = aac_i
    aud["aac_tp_dbtp"] = aac_tp

    local_mp4 = LOCAL_OUT / f"{STEM}.mp4"
    inputs = ["-t", f"{TOTAL_S:.3f}", "-i", str(pic_mp4)]
    for name in ("hook.png", "title.png", "end_card.png"):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_S:.3f}", "-i", str(WORK / name)]
    inputs += ["-i", str(cal_wav)]
    base_idx = 5
    for i in range(len(caps)):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_S:.3f}", "-i", str(WORK / f"cap_{i:02d}.png")]

    fc = [
        f"[0:v]fps={FPS},setsar=1,format=yuv420p[v0]",
        f"[1:v]format=rgba,fade=t=out:st={HOOK_END - 0.24:.2f}:d=0.24:alpha=1[hk]",
        f"[v0][hk]overlay=0:0:enable='gte(t,0)*lt(t,{HOOK_END})'[v1]",
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN}:d=0.28:alpha=1,fade=t=out:st={TITLE_OUT - 0.28:.2f}:d=0.28:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{TITLE_OUT})'[v2]",
        f"[3:v]format=rgba,fade=t=in:st={END_CARD_IN:.2f}:d=0.24:alpha=1[ec]",
        f"[v2][ec]overlay=0:0:enable='gte(t,{END_CARD_IN})'[v3]",
    ]
    last_v = "v3"
    for i, c in enumerate(caps):
        fc.append(f"[{last_v}][{base_idx + i}:v]overlay=0:0:enable='gte(t,{c['s']})*lt(t,{c['e']})'[c{i}]")
        last_v = f"c{i}"
    fc.append(f"[{last_v}]noise=alls=3:allf=t,format=yuv420p[v]")

    run([
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc),
        "-map", "[v]", "-map", "4:a",
        *shorts_encode_args(fps=FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-t", f"{TOTAL_S:.3f}", str(local_mp4),
    ])

    words_path = LOCAL_OUT / f"{STEM}_words.json"
    transcript_path = LOCAL_OUT / f"{STEM}_transcript.txt"
    srt_path = LOCAL_OUT / f"{STEM}_en-GB.srt"
    cuts_path = LOCAL_OUT / f"{STEM}_cuts.json"
    pool_path = LOCAL_OUT / f"{STEM}_pool.json"
    meta_path = LOCAL_OUT / f"{STEM}_meta.json"
    vo_stem_out = LOCAL_OUT / f"{STEM}_vo.wav"
    sfx_stem_out = LOCAL_OUT / f"{STEM}_sfx.wav"
    bed_stem_out = LOCAL_OUT / f"{STEM}_bed.wav"
    shutil.copy2(WORK / "stem_vo.wav", vo_stem_out)
    shutil.copy2(WORK / "stem_sfx.wav", sfx_stem_out)
    shutil.copy2(WORK / "stem_bed.wav", bed_stem_out)

    words_path.write_text(json.dumps(words, indent=2) + "\n")
    transcript_path.write_text(joined + "\n")
    write_srt(all_caps, srt_path)
    cuts_path.write_text(json.dumps(cuts_meta, indent=2) + "\n")
    pool_path.write_text(json.dumps(pool_meta, indent=2) + "\n")
    meta_path.write_text(json.dumps({
        "slug": SHORT_SLUG,
        "stem": STEM,
        "title": SHORT_TITLE,
        "air_date": AIR_DATE,
        "parent_long_title": LONG_TITLE,
        "parent_long_id": "G5uMANXHtNU",
        "spoken": joined,
        "vo_onset_s": VO_LEAD_S,
        "last_word_end_s": last_word_end,
        "duration_s": TOTAL_S,
        "end_card": {"start_s": END_CARD_IN},
        "words_file": str(NAS_SUB_OUT / words_path.name),
        "srt_file": str(NAS_SUB_OUT / srt_path.name),
        "vo": str(vo_stem_out),
        "audio": aud,
    }, indent=2) + "\n")

    frame0_jpg = LOCAL_OUT / f"{STEM}_frame0.jpg"
    run(["ffmpeg", "-y", "-v", "error", "-ss", "0.30", "-i", str(local_mp4), "-frames:v", "1", "-q:v", "2", str(frame0_jpg)])
    cover_jpg = LOCAL_OUT / f"{STEM}_cover.jpg"
    cover_info = make_cover(cover_jpg, open_f0)
    review_sheet_jpg = LOCAL_OUT / f"{STEM}_review_9shots.jpg"
    make_review_contact_sheet(local_mp4, review_sheet_jpg)
    s08_full_jpg = LOCAL_OUT / f"{STEM}_s08_full.jpg"
    s08_crop_jpg = LOCAL_OUT / f"{STEM}_s08_crop720.jpg"
    run(["ffmpeg", "-y", "-v", "error", "-ss", "20.70", "-i", str(local_mp4), "-frames:v", "1", "-q:v", "2", str(s08_full_jpg)])
    Image.open(s08_full_jpg).convert("RGB").crop((180, 420, 900, 1140)).save(s08_crop_jpg, quality=95, subsampling=0)

    def run_gate(cmd: list) -> sp.CompletedProcess:
        return sp.run([str(x) for x in cmd], capture_output=True, text=True)

    g_txt = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", local_mp4, "--air-date", AIR_DATE, "--sheet-dir", LOCAL_OUT])
    g_json = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", local_mp4, "--air-date", AIR_DATE, "--sheet-dir", LOCAL_OUT, "--json"])
    (LOCAL_OUT / f"{STEM}_gate.txt").write_text((g_txt.stdout or "") + (g_txt.stderr or ""))
    (LOCAL_OUT / f"{STEM}_gate.json").write_text(g_json.stdout or g_json.stderr)
    print(g_txt.stdout, end="", flush=True)

    tp_f0 = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", frame0_jpg, "--out", LOCAL_OUT / f"{STEM}_frame0_preview.jpg", "--score"])
    tp_cov = run_gate([sys.executable, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", cover_jpg, "--out", LOCAL_OUT / f"{STEM}_cover_preview.jpg", "--score"])
    (LOCAL_OUT / f"{STEM}_frame0_preview.txt").write_text((tp_f0.stdout or "") + (tp_f0.stderr or ""))
    (LOCAL_OUT / f"{STEM}_cover_preview.txt").write_text((tp_cov.stdout or "") + (tp_cov.stderr or ""))
    print(tp_f0.stdout, end="", flush=True)
    print(tp_cov.stdout, end="", flush=True)

    sfx_res = run_gate([
        sys.executable, REPO / "scripts/sfx_kit.py", "level",
        "--vo", vo_stem_out, "--sfx", sfx_stem_out, "--bed", bed_stem_out,
        "--minutes", f"{TOTAL_S / 60:.3f}",
        "--out", LOCAL_OUT / f"{STEM}_sfx_level.json",
    ])
    (LOCAL_OUT / f"{STEM}_sfx.txt").write_text((sfx_res.stdout or "") + (sfx_res.stderr or ""))
    print(sfx_res.stdout, end="", flush=True)

    mg_res = run_gate([
        sys.executable, REPO / "scripts/music_gate.py", NAS_FILM,
        "--bed", BED_MP3, "--video", local_mp4,
        "--out", LOCAL_OUT / f"{STEM}_music_gate.json",
    ])
    (LOCAL_OUT / f"{STEM}_music_gate.txt").write_text((mg_res.stdout or "") + (mg_res.stderr or ""))
    print(mg_res.stdout, end="", flush=True)

    pg_res = run_gate([
        sys.executable, REPO / "scripts/polish_gate.py", local_mp4,
        "--cuts", cuts_path,
        "--out", LOCAL_OUT / f"{STEM}_polish_gate.json",
    ])
    (LOCAL_OUT / f"{STEM}_polish_gate.txt").write_text((pg_res.stdout or "") + (pg_res.stderr or ""))
    print(pg_res.stdout, end="", flush=True)

    pqa_dir = LOCAL_OUT / f"{STEM}_picture_qa"
    pqa_res = run_gate([
        sys.executable, REPO / "scripts/picture_qa.py", local_mp4,
        "--cuts", cuts_path, "--pool", pool_path, "--out-dir", pqa_dir,
    ])
    (LOCAL_OUT / f"{STEM}_picture_qa.txt").write_text((pqa_res.stdout or "") + (pqa_res.stderr or ""))
    print(pqa_res.stdout, end="", flush=True)

    meta_obj = json.loads(meta_path.read_text())
    meta_obj["vo"] = str(NAS_SUB_OUT / vo_stem_out.name)
    meta_path.write_text(json.dumps(meta_obj, indent=2) + "\n")

    for item in LOCAL_OUT.iterdir():
        dst = NAS_SUB_OUT / item.name
        if item.is_dir():
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(item, dst)
        else:
            shutil.copy2(item, dst)

    final_mp4_nas = NAS_SUB_OUT / local_mp4.name
    for name in [
        local_mp4.name, frame0_jpg.name, cover_jpg.name, review_sheet_jpg.name, srt_path.name,
        s08_full_jpg.name, s08_crop_jpg.name,
        f"{STEM}_frame0_preview.jpg", f"{STEM}_cover_preview.jpg",
        meta_path.name, words_path.name, transcript_path.name, cuts_path.name, pool_path.name,
        f"{STEM}_gate.txt", f"{STEM}_gate.json",
    ]:
        shutil.copy2(NAS_SUB_OUT / name, NAS_SHORTS / name)

    mp4_sha = sha256(final_mp4_nas)
    nas_root_sha = sha256(NAS_SHORTS / local_mp4.name)
    assert mp4_sha == sha256(local_mp4) == nas_root_sha, "NAS SHA-256 verification failed"

    summary = {
        "stem": STEM,
        "slug": SHORT_SLUG,
        "short_title": SHORT_TITLE,
        "parent_long_id": "G5uMANXHtNU",
        "mp4_path": str(final_mp4_nas),
        "mp4_sha256": mp4_sha,
        "nas_shorts_mp4_sha256": nas_root_sha,
        "code_graphic_path": str(NAS_SUB_OUT / CODE_GRAPHIC_NAME),
        "code_graphic_sha256": sha256(NAS_SUB_OUT / CODE_GRAPHIC_NAME),
        "frame0_jpg_sha256": sha256(NAS_SUB_OUT / frame0_jpg.name),
        "cover_jpg_sha256": sha256(NAS_SUB_OUT / cover_jpg.name),
        "review_sheet_jpg_sha256": sha256(NAS_SUB_OUT / review_sheet_jpg.name),
        "s08_full_jpg_sha256": sha256(NAS_SUB_OUT / s08_full_jpg.name),
        "s08_crop720_jpg_sha256": sha256(NAS_SUB_OUT / s08_crop_jpg.name),
        "srt_sha256": sha256(NAS_SUB_OUT / srt_path.name),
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
        "teach": {
            "graphic": CODE_GRAPHIC_NAME,
            "in": 13.36,
            "out": 16.76,
            "labels": ["GLOBAL AURORAS", "1 GENERATION", "40–400 GENERATIONS", "A FEW THOUSAND YEARS"],
        },
        "end_card": end_info,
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
    print("SUMMARY:", json.dumps(summary["gates"], indent=2), flush=True)
    if all(v == 0 for v in summary["gates"].values()):
        shutil.rmtree(WORK, ignore_errors=True)
        shutil.rmtree(LOCAL_OUT, ignore_errors=True)
    else:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
