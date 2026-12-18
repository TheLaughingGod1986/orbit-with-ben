#!/usr/bin/env python3
"""034 Pluto - Short 5 (pluto reclassify) v03 portable builder and enrollment prep (J5302).

Portable standalone builder using only existing 034 assets (zero spend, zero generation).
Preserves v01/v02 files, rejected Short 4, manifests and failed-gate evidence untouched.

Modes:
  --cut-version v04 is preparation only for Chief option 1 (J5957):
      drops R02b, extends R03 to 4.70-9.30 s and preserves other row contracts.

  --mode prepare-enrollment --film FILM --out NEW_DIR
      Does NOT touch the NAS or render a production master.
      Verifies existing source/VO/bed/SFX/words/prescription hashes, renders bounded
      composited R03 teaching-graphic samples (PNGs + scratch R03 mp4) and bounded
      R01/R08 overlay+grain correspondence samples into NEW_DIR, computes exact
      complete cuts + terminal_loop declaration + canonical contract_digest hashes,
      and validates source preflight against an in-memory test registry (without
      modifying studio/terminal_loop_durations.json).

  --mode render --film FILM --scratch WORK_DIR
      WORK_DIR must not exist yet and must sit under the local scratch root
      ($STUDIO_SCRATCH, else the temp dir), apart from the film, its inputs and its
      exports (symlink aliases resolved). It is created exclusively and never
      cleared or deleted by this builder.
      Refuses to run unless studio/terminal_loop_durations.json already contains a
      Chief-reviewed enrollment entry matching the exact declaration_sha256 and
      cuts_sha256, and terminal_loop.validate passes source_preflight. Renders the
      new v03 files into <FILM>/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/
      without modifying v01 or v02.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
import re
import shutil
import subprocess as sp
import sys
import tempfile
import wave
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

Image.MAX_IMAGE_PIXELS = None

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "jobs/reviews/J5302"))
sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "00_Brand/Channel-Setup/tools"))

import terminal_loop as loop  # noqa: E402
import teaching_component as tc  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
TOTAL_FRAMES = 710
TOTAL_S = TOTAL_FRAMES / FPS  # 23.666666666666668 exact

BAND_H = round(W * 9 / 16)          # 608 px
BAND_Y0 = (H - BAND_H) // 2         # 656 px
BAND_Y1 = BAND_Y0 + BAND_H          # 1264 px
LINE_H = round(BAND_H * 0.115)      # 70 px

FONT_BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

WHITE = (255, 255, 255, 255)
YELLOW = (255, 224, 0, 255)
NAVY_FLOOR = np.array([28.0, 38.0, 58.0], dtype=np.float32)

STEM = "034_short05_pluto_reclassify_v03"
AUTH_KEY = "034_short05_pluto_reclassify_v03"
SHORT_TITLE = "Why Did Astronomers Reclassify Pluto?"
ALT_TITLE = "Why Is Pluto a Dwarf Planet Now?"
LONG_TITLE = "Why Does Pluto Have a Heart? (And Why It Has Zero Craters)"
LONG_VIDEO_ID = "jaAIgi5WuSM"
TITLE_ROWS = ["Why Does Pluto", "Have a Heart?", "(And Why It Has", "Zero Craters)"]

HOOK_END = 2.20
TITLE_IN, TITLE_OUT = 9.50, 13.50
TEACH_IN, TEACH_OUT = 5.50, 9.30

FLYBY_NAME = "File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm"
GRAPHIC_NAME = "code_graphic_034_short5_r03_kuiper_30_50_au_v03_9x16.mp4"

WORDS_REL = "jobs/reviews/J5302/v03_words.json"
PRESCRIPTION_REL = "jobs/reviews/J5302/CHIEF_REVIEW.md"

EXPECTED_SHAS = {
    "flyby": "993979846dcbf0246a34de47af1bc5e7ed96fd10322e235681af8c8df82269ca",
    "vo": "259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb",
    "bed": "1912d276410f12bd1371316f6a8cfd1e89b68e2c78434bcf8414623a15481146",
    "sfx": "89f34bc039e5a98d1f30138187de4fc1fda1c662c758e772ff890c7abe6add37",
    "v02_words": "5300ad6c02995144663bc12d14b5ad1bf1c81043a65470b684779b5bba1b8941",
}

FRAMING_V2 = {
    "operations": [
        {"op": "scale", "width": 3456, "height": 1944, "interpolation": "lanczos"},
        {"op": "crop", "x": 1180, "y": 12, "width": 1080, "height": 1920},
        {"op": "setsar", "num": 1, "den": 1},
        {"op": "fps", "num": 30, "den": 1},
    ],
    "output": [1080, 1920],
    "portrait_width": "exact",
}

CONTIGUOUS_R02_FILTER = (
    "scale=3456:1944:flags=lanczos,fps=30,"
    "crop=1080:1920:x='1180-100*min(n,66)/66':y=12,setsar=1/1"
)

CUSTOM_CROPS: dict[str, tuple[int, int, int, int]] = {
    "PIA19952.jpg": (1350, 950, 3750, 4950),
}

SHOT_PLAN = [
    {
        "row": "R01", "frames": 74, "kind": "native_loop_open",
        "source_name": FLYBY_NAME, "video": True, "offset": 22.0,
        "title": "NASA New Horizons Pluto Flyby 14 July 2015",
        "note": "Native New Horizons flyby motion from 22.00 s via version-2 Lanczos 1.8x crop (1180,12); matches R08 return.",
    },
    {
        "row": "R02", "frames": 67, "kind": "native_strip_part1",
        "source_name": FLYBY_NAME, "video": True, "offset": 40.0,
        "title": "NASA New Horizons Pluto Flyby 14 July 2015 (contiguous body strip part 1)",
        "note": "Native Lanczos 1.8x strip frames 0-66 from 40.00 s panning x=1180->1080 over 'after astronomers found similar worlds'.",
    },
    {
        "row": "R02b", "frames": 24, "kind": "native_strip_part2",
        "source_name": FLYBY_NAME, "video": True, "offset": 40.0 + 67 / FPS,
        "title": "NASA New Horizons Pluto Flyby 14 July 2015 (contiguous body strip part 2)",
        "note": "Contiguous strip continuation frames 67-90 from 42.233 s holding x=1080 across 4.70-5.50 s with zero frame replay.",
    },
    {
        "row": "R03", "frames": 114, "kind": "teach_kuiper_v03",
        "source_name": GRAPHIC_NAME, "video": True, "offset": 0.0,
        "title": "Kuiper Belt 30-50 AU animated scale (own graphic; PIA01492 Neptune, PIA20291 Pluto)",
        "note": "Own animated Kuiper Belt graphic 5.50-9.30 s: 30 AU at frame 242 (8.067 s), 30-50 AU at frame 271 (9.033 s), 92 px (67 px glyph) KUIPER BELT; exits before 9.50 s title.",
    },
    {
        "row": "R04", "frames": 87, "kind": "still_cover",
        "source_name": "PIA01492.jpg", "video": False, "z1": 1.04, "star_dark": True,
        "title": "Neptune full disk (Voyager 2, PIA01492)",
        "note": "Neptune 9.30-12.20 s (2.90 s <= 4.0 s) during 'astronomical units from the Sun, formed 4.5'; promoted long title enters at 9.50 s.",
    },
    {
        "row": "R05", "frames": 111, "kind": "still_cover",
        "source_name": "File_Reworked_composite_image_of_Arrokoth_rotated.png.png",
        "video": False, "z1": 1.04, "star_dark": True,
        "title": "Arrokoth, a Kuiper Belt object (New Horizons composite)",
        "note": "Kuiper Belt object Arrokoth 12.20-15.90 s (3.70 s <= 4.0 s) during 'billion years ago, the International Astronomical Union'; title exits 13.50 s.",
    },
    {
        "row": "R06", "frames": 111, "kind": "still_cover",
        "source_name": "PIA19952.jpg", "video": False, "z1": 1.04, "star_dark": True,
        "title": "The Rich Color Variations of Pluto (New Horizons MVIC, PIA19952)",
        "note": "Pluto 15.90-19.60 s (3.70 s <= 4.0 s) during 'reclassified Pluto as a dwarf planet' (payoff after 70% mark).",
    },
    {
        "row": "R07", "frames": 104, "kind": "still_cover",
        "source_name": "PIA20198.jpg", "video": False, "z1": 1.04, "star_dark": True,
        "title": "Pluto (New Horizons, PIA20198)",
        "note": "Pluto 19.60-23.067 s (3.467 s <= 4.0 s) during 'because other objects might cross its orbital path' (causal answer).",
    },
    {
        "row": "R08", "frames": 18, "kind": "native_loop_return",
        "source_name": FLYBY_NAME, "video": True, "offset": 21.4,
        "role": "prescribed_terminal_loop", "spoken": "",
        "title": "NASA New Horizons Pluto Flyby 14 July 2015 (prescribed terminal return)",
        "note": "Post-VO 0.60 s native preroll (21.40->22.00 s) using identical version-2 Lanczos 1.8x crop (1180,12) into frame 0.",
    },
]


def run(cmd: list) -> None:
    sp.run([str(c) for c in cmd], check=True)


def lift_navy(arr: np.ndarray) -> np.ndarray:
    mx = arr.max(axis=2, keepdims=True)
    return np.where(mx < 54.0, np.maximum(arr, NAVY_FLOOR), arr)


_STAR_BG: np.ndarray | None = None


def get_clean_starfield() -> np.ndarray:
    global _STAR_BG
    if _STAR_BG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        nx = (xx - W * 0.5) / (W * 0.5)
        ny = (yy - H * 0.5) / (H * 0.5)
        rad = np.clip(1.0 - 0.65 * (nx * nx + ny * ny), 0.0, 1.0)
        rgb = np.stack(
            [29.0 + 34.0 * rad, 40.0 + 44.0 * rad, 62.0 + 58.0 * rad],
            axis=-1,
        )
        rng = np.random.default_rng(3402)
        for _ in range(2100):
            sy = int(rng.integers(4, H - 6))
            sx = int(rng.integers(4, W - 6))
            b = float(rng.uniform(85.0, 195.0))
            sz = 2 if rng.random() < 0.76 else 3
            rgb[sy : sy + sz, sx : sx + sz, 0] = np.maximum(rgb[sy : sy + sz, sx : sx + sz, 0], b * 0.90)
            rgb[sy : sy + sz, sx : sx + sz, 1] = np.maximum(rgb[sy : sy + sz, sx : sx + sz, 1], b * 0.96)
            rgb[sy : sy + sz, sx : sx + sz, 2] = np.maximum(rgb[sy : sy + sz, sx : sx + sz, 2], b * 1.05)
        _STAR_BG = np.clip(lift_navy(rgb), 28.0, 255.0)
    return _STAR_BG


def resolve_pool(film: Path) -> dict[str, Path]:
    pool_doc = json.loads((film / "07_Edit-Project/HARVEST_POOL_v01.json").read_text())
    out: dict[str, Path] = {}
    for a in pool_doc["assets"]:
        p = Path(a["local_path"])
        if not p.exists():
            rel = Path("07_Edit-Project/harvest_v01/matched") / p.name
            cand = film / rel
            if cand.exists():
                p = cand
        if p.exists():
            rp = p.resolve(strict=True)
            assert rp.is_relative_to(film), f"Asset outside film dir: {rp}"
            out[rp.name] = rp
    return out


def compute_still_upscale(path: Path, source_name: str, z1: float) -> float:
    with Image.open(path) as im:
        sw, sh = im.size
    if source_name in CUSTOM_CROPS:
        x0, y0, x1, y1 = CUSTOM_CROPS[source_name]
        sw, sh = x1 - x0, y1 - y0
    ch = float(sh) if (sw / sh) >= (W / H) else float(sw) * (H / W)
    up = round((H / ch) * z1, 3)
    if up > 2.0:
        raise ValueError(f"Upscale {up} > 2.00x on {source_name}")
    return up


def verify_locked_inputs(film: Path, pool: dict[str, Path]) -> dict[str, Path]:
    v02_dir = film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports/v02"
    paths = {
        "flyby": pool[FLYBY_NAME],
        "vo": (v02_dir / "034_short05_pluto_reclassify_v02_stem_vo.wav").resolve(strict=True),
        "bed": (v02_dir / "034_short05_pluto_reclassify_v02_stem_bed.wav").resolve(strict=True),
        "sfx": (v02_dir / "034_short05_pluto_reclassify_v02_stem_sfx.wav").resolve(strict=True),
        "v02_words": (v02_dir / "034_short05_pluto_reclassify_v02_words.json").resolve(strict=True),
        "words": (REPO / WORDS_REL).resolve(strict=True),
        "prescription": (REPO / PRESCRIPTION_REL).resolve(strict=True),
    }
    for key, expected in EXPECTED_SHAS.items():
        actual = loop.digest(paths[key])
        if actual != expected:
            raise RuntimeError(f"Locked input {key} hash mismatch: {actual} != {expected}")
    words_doc = json.loads(paths["words"].read_text())
    assert words_doc["vo_sha256"] == EXPECTED_SHAS["vo"]
    assert words_doc["source_words_sha256"] == EXPECTED_SHAS["v02_words"]
    assert float(words_doc["words"][-1]["end"]) == 22.94
    return paths


def build_exact_contract(film: Path, pool: dict[str, Path], locked: dict[str, Path]) -> tuple[list[dict], dict, list[dict]]:
    """Build exact unrounded cuts list, unsigned terminal-loop declaration, and pool metadata."""
    v03_exp = film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports" / STEM.rsplit("_", 1)[1]
    graphic_path = v03_exp / GRAPHIC_NAME
    cuts: list[dict] = []
    pool_meta: list[dict] = []
    seen: set[str] = set()
    acc = 0
    for shot in SHOT_PLAN:
        t_in = acc / FPS
        acc += shot["frames"]
        t_out = acc / FPS
        kind = shot["kind"]
        src_name = shot["source_name"]
        if kind == "teach_kuiper_v03":
            src_str = str(graphic_path)
            up = 1.0
            framing = {"offset": 0.0, "crop": "9:16 full-bleed", "mode": "code_graphic"}
        elif kind in ("native_loop_open", "native_loop_return"):
            src_str = str(pool[src_name])
            up = 1.8
            framing = {"offset": shot["offset"], **copy.deepcopy(FRAMING_V2)}
        elif kind == "native_observatory":
            # J5999: the cut binds the canonical film-pool path, not the local read copy.
            src_str = str(film / R02_OBS_FINAL_REL)
            up = R02_OBS_UPSCALE
            framing = copy.deepcopy(R02_OBS_FRAMING)
        elif kind == "native_strip_part1":
            src_str = str(pool[src_name])
            up = 1.8
            framing = {
                "offset": shot["offset"],
                "scaled": [3456, 1944],
                "crop_x": [1180, 1080],
                "crop_y": 12,
                "output": [1080, 1920],
                "contiguous_strip": "r02_r02b_91f_split_67",
            }
        elif kind == "native_strip_part2":
            src_str = str(pool[src_name])
            up = 1.8
            framing = {
                "offset": shot["offset"],
                "scaled": [3456, 1944],
                "crop_x": [1080, 1080],
                "crop_y": 12,
                "output": [1080, 1920],
                "contiguous_strip": "r02_r02b_91f_split_67",
            }
        else:
            src_path = pool[src_name]
            src_str = str(src_path)
            up = compute_still_upscale(src_path, src_name, float(shot["z1"]))
            framing = {"crop": "9:16 full-bleed", "mode": "still_cover", "z1": float(shot["z1"])}

        row: dict = {
            "row": shot["row"],
            "timeline_in": t_in,
            "timeline_out": t_out,
            "source": src_str,
            "upscale": up,
            "video": bool(shot["video"]),
            "framing": framing,
            "note": shot["note"],
        }
        if "role" in shot:
            row["role"] = shot["role"]
        if "spoken" in shot:
            row["spoken"] = shot["spoken"]
        cuts.append(row)

        if src_name not in seen:
            seen.add(src_name)
            pool_meta.append({
                "id": Path(src_name).stem,
                "file": src_name,
                "file_id": src_name,
                "source": src_str,
                "title": shot["title"],
            })

    assert acc == TOTAL_FRAMES, f"Expected {TOTAL_FRAMES} frames, got {acc}"
    declaration = {
        "version": 2,
        "format": "short",
        "cut": len(cuts) - 1,
        "duration": TOTAL_S,
        "last_vo_word": 22.94,
        "source": {"path": str(locked["flyby"]), "sha256": EXPECTED_SHAS["flyby"]},
        "vo": {"path": str(locked["vo"]), "sha256": EXPECTED_SHAS["vo"]},
        "words": {"path": WORDS_REL, "sha256": loop.digest(locked["words"])},
        "prescription": {"path": PRESCRIPTION_REL, "sha256": loop.digest(locked["prescription"])},
        "source_in": 21.4,
        "source_out": 22.0,
        "framing": copy.deepcopy(FRAMING_V2),
    }
    return cuts, declaration, pool_meta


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


def pipe_frames(frames: list[Image.Image], dest: Path) -> None:
    proc = sp.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
            "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15",
            "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", str(dest),
        ],
        stdin=sp.PIPE,
    )
    assert proc.stdin is not None
    for im in frames:
        proc.stdin.write(im.convert("RGB").tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"Failed encoding {dest}")


def render_kuiper_v03(
    frames_n: int,
    dest: Path,
    pool: dict[str, Path],
    sample_dir: Path | None = None,
) -> dict:
    """R03 (frames 165-278, 5.50-9.30 s): own animated Kuiper Belt 30-50 AU graphic.

    Uses real NASA discs (PIA01492 Neptune, PIA20291 Pluto) on lifted navy starfield,
    driven by teaching_component.state/draw so 30 AU reveals at frame 242 (8.067 s)
    and 30-50 AU reveals at frame 271 (9.033 s), with continuous animation across all
    (tc.END - tc.START) frames and zero completed 50 before frame 271.
    """
    assert frames_n == tc.END - tc.START
    bg = Image.fromarray(np.clip(get_clean_starfield(), 28, 255).astype(np.uint8)).convert("RGBA")
    g_n = make_disc(pool["PIA01492.jpg"], 156, thresh=30, inset_frac=0.02)
    g_p = make_disc(pool["PIA20291.jpg"], 68, thresh=40, inset_frac=0.03)

    sun_x, axis_y = 78, 500
    au_px = (W - 156) / 52.0  # 0..52 AU cleanly inside x=78..1002
    x30 = sun_x + 30.0 * au_px
    x50 = sun_x + 50.0 * au_px
    px_pluto = sun_x + 39.5 * au_px

    rng = np.random.default_rng(34)
    belt = [(30.0 + 20.0 * rng.random(), axis_y + rng.normal(0, 74), 2.2 + 3.0 * rng.random()) for _ in range(260)]

    key_frames = {tc.START, 203, 241, 242, 256, 270, 271, 278}
    sample_records: list[dict] = []
    frames: list[Image.Image] = []
    prev_arr: np.ndarray | None = None
    diffs: dict[str, float] = {}
    near_black_max = 0.0
    mean_luma_min = 255.0
    final_labels: list[dict] = []

    denom = float(max(1, frames_n - 1))
    for fi in range(frames_n):
        gf = tc.START + fi
        u = fi / denom
        st = tc.state(gf)
        ext = float(st["extent_au"])
        pulse = float(st["pulse"])

        # Continuous subtle starfield push across the entire graphic window
        z = 1.0 + 0.035 * u
        zw, zh = W / z, H / z
        fr = bg.transform(
            (W, H),
            Image.Transform.EXTENT,
            ((W - zw) / 2, (H - zh) / 2, (W + zw) / 2, (H + zh) / 2),
            resample=Image.Resampling.BICUBIC,
        )
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)

        # Sun glow + core
        halo_r = round(38 + 8 * pulse)
        d.ellipse((sun_x - halo_r, axis_y - halo_r, sun_x + halo_r, axis_y + halo_r), fill=(255, 214, 90, 52))
        d.ellipse((sun_x - 26, axis_y - 26, sun_x + 26, axis_y + 26), fill=(255, 220, 105, 255))

        # Reference ecliptic axis + 10/20/30/40/50 AU subtle tick guides
        d.line((sun_x, axis_y, W - 44, axis_y), fill=(120, 210, 255, 85), width=4)
        for au_mark in (10, 20, 30, 40, 50):
            mx = round(sun_x + au_mark * au_px)
            d.line((mx, axis_y - 14, mx, axis_y + 14), fill=(150, 220, 255, 115), width=3)

        # Animated distance beam from Sun to current extent_au (0 -> 30 -> 50 AU)
        x_now = sun_x + ext * au_px
        beam_end = min(x_now, x30)
        if beam_end > sun_x + 4:
            d.line((sun_x, axis_y, beam_end, axis_y), fill=(130, 225, 255, 220), width=7)
            d.ellipse((beam_end - 9, axis_y - 9, beam_end + 9, axis_y + 9), fill=(255, 240, 170, 240))

        # Subtle Neptune orbital marker ring at 30 AU
        ring_a = round(105 + 55 * pulse)
        d.ellipse((x30 - 90, axis_y - 90, x30 + 90, axis_y + 90), outline=(120, 210, 255, ring_a), width=3)

        # Kuiper Belt band + icy bodies sweep outward from 30 AU once gf >= 242
        if ext >= 30.0:
            band_fill_a = round(42 + 16 * pulse)
            band_edge_a = round(155 + 65 * pulse)
            d.rectangle((x30, axis_y - 154, max(x30 + 2, x_now), axis_y + 154), fill=(255, 224, 0, band_fill_a))
            d.line((x30, axis_y - 154, x30, axis_y + 154), fill=(255, 224, 0, band_edge_a), width=4)
            if x_now > x30 + 6:
                d.line((x_now, axis_y - 154, x_now, axis_y + 154), fill=(255, 224, 0, band_edge_a), width=4)
            for au, by, r in belt:
                if au <= ext:
                    bx = sun_x + au * au_px
                    # Subtle orbital drift using pulse so belt stays alive through frame 278
                    by_dyn = by + 4.0 * math.sin((gf - tc.START) * 0.14 + au)
                    d.ellipse((bx - r, by_dyn - r, bx + r, by_dyn + r), fill=(225, 232, 245, 215))

        fr.alpha_composite(ov)
        # Real NASA Neptune disc at 30 AU
        fr.alpha_composite(g_n, (round(x30 - 78), round(axis_y - 78)))
        # Real NASA Pluto disc at 39.5 AU once sweep crosses 39.5 AU (or faint guide after 30 AU)
        if ext >= 39.5:
            p_alpha = min(1.0, (ext - 39.5) / 2.0)
            p_im = g_p.copy()
            if p_alpha < 0.99:
                a_ch = p_im.getchannel("A").point(lambda v: int(v * p_alpha))
                p_im.putalpha(a_ch)
            py_dyn = round(axis_y + 96 - 34 + 3.0 * math.sin((gf - tc.START) * 0.12))
            fr.alpha_composite(p_im, (round(px_pluto - 34), py_dyn))

        # Composite transparent teaching_component labels (exact house bounds & timing)
        label_im, label_meta = tc.draw(gf)
        if fi < 8:
            # Smooth 0.27 s fade-in for KUIPER BELT at graphic entry; 30/50 appear crisp at 100%
            fade = (fi + 1) / 8.0
            a_ch = label_im.getchannel("A").point(lambda v: int(v * fade))
            label_im.putalpha(a_ch)
        fr.alpha_composite(label_im)

        rgb_im = fr.convert("RGB")
        arr = np.asarray(rgb_im, dtype=np.float32)
        luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
        nb = float((luma < 34.0).mean())
        ml = float(luma.mean())
        near_black_max = max(near_black_max, nb)
        mean_luma_min = min(mean_luma_min, ml)
        if prev_arr is not None and gf in (166, 203, 242, 271, 278):
            diffs[f"f{gf-1}_to_f{gf}"] = round(float(np.abs(arr - prev_arr).mean()), 3)
        prev_arr = arr

        if gf == tc.END - 1:
            final_labels = label_meta["labels"]

        if sample_dir is not None and gf in key_frames:
            png = sample_dir / f"r03_composited_f{gf}.png"
            rgb_im.save(png)
            sample_records.append({
                "frame": gf,
                "time_s": round(gf / FPS, 6),
                "label": st["label"],
                "extent_au": round(ext, 3),
                "mean_luma": round(ml, 2),
                "near_black_frac": round(nb, 4),
                "labels": label_meta["labels"],
                "png": png.name,
                "sha256": loop.digest(png),
            })

        frames.append(rgb_im)

    pipe_frames(frames, dest)
    return {
        "graphic_frames": [tc.START, tc.END],
        "number_frames": {"30": tc.THIRTY, "50": tc.FIFTY},
        "mean_luma_min": round(mean_luma_min, 2),
        "near_black_max_frac": round(near_black_max, 4),
        "step_diffs": diffs,
        "final_labels": final_labels,
        "samples": sample_records,
        "mp4_sha256": loop.digest(dest),
    }


def render_native_loop_piece(src: Path, offset: float, frames_n: int, dest: Path, filters: list[str]) -> None:
    run([
        "ffmpeg", "-nostdin", "-y", "-v", "error",
        "-ss", str(offset), "-i", str(src),
        "-vf", ",".join(filters),
        "-frames:v", str(frames_n), "-an",
        "-c:v", "libx264", "-preset", "fast", "-crf", "15",
        "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", str(dest),
    ])


def render_contiguous_r02_strip(src: Path, dest: Path) -> None:
    run([
        "ffmpeg", "-nostdin", "-y", "-v", "error",
        "-ss", "40", "-i", str(src),
        "-vf", CONTIGUOUS_R02_FILTER,
        "-frames:v", "91", "-an",
        "-c:v", "libx264", "-preset", "fast", "-crf", "15",
        "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", str(dest),
    ])


def render_still_cover(shot: dict, dest: Path, pool: dict[str, Path]) -> float:
    src = pool[shot["source_name"]]
    im = Image.open(src).convert("RGB")
    if shot["source_name"] in CUSTOM_CROPS:
        im = im.crop(CUSTOM_CROPS[shot["source_name"]])
    im = ImageEnhance.Color(im).enhance(1.14)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    sw, sh = im.size
    if sw / sh >= W / H:
        ch = float(sh)
        cw = ch * (W / H)
    else:
        cw = float(sw)
        ch = cw * (H / W)
    x0 = (sw - cw) * 0.5
    y0 = (sh - ch) * 0.5
    crop = im.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.Resampling.BICUBIC)
    crop = crop.filter(ImageFilter.UnsharpMask(radius=1.4, percent=118, threshold=2))
    arr = np.asarray(crop, dtype=np.float32)
    if shot.get("star_dark"):
        st = get_clean_starfield()
        luma = arr.max(axis=2, keepdims=True)
        m_dark = np.clip((44.0 - luma) / 28.0, 0.0, 1.0)
        arr = arr * (1.0 - m_dark) + st * m_dark
    arr = lift_navy(arr)
    z1 = float(shot["z1"])
    up = round((H / ch) * z1, 3)
    if up > 2.0:
        raise ValueError(f"Upscale {up} > 2.00x on {shot['source_name']}")
    base = Image.fromarray(np.clip(arr, 28, 255).astype(np.uint8), "RGB")
    denom = float(max(1, shot["frames"] - 1))
    frames = []
    for i in range(shot["frames"]):
        z = 1.0 + (z1 - 1.0) * (i / denom)
        zw, zh = W / z, H / z
        l, top = (W - zw) * 0.5, (H - zh) * 0.5
        frames.append(base.transform((W, H), Image.Transform.EXTENT, (l, top, l + zw, top + zh), resample=Image.Resampling.BICUBIC))
    pipe_frames(frames, dest)
    return up


def font_for(line_h: float, ratio: float = 0.86, font_path: str = FONT_BLACK) -> ImageFont.FreeTypeFont:
    size = 10
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while True:
        f = ImageFont.truetype(font_path, size + 1)
        b = probe.textbbox((0, 0), "Hg", font=f)
        if b[3] - b[1] > line_h * ratio:
            return ImageFont.truetype(font_path, size)
        size += 1


def centred(draw: ImageDraw.ImageDraw, y: int, text: str, font: ImageFont.FreeTypeFont, fill: tuple, stroke: int = 6) -> list[int]:
    b = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    x = (W - (b[2] - b[0])) // 2 - b[0]
    alpha = fill[3] if len(fill) == 4 else 255
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(16, 26, 46, alpha))
    return list(draw.textbbox((x, y), text, font=font, stroke_width=stroke))


def make_hook(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 114)
    while max(d.textlength("WHY RECLASSIFY", font=f), d.textlength("PLUTO?", font=f)) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y0 = 225
    b0 = centred(d, y0, "WHY RECLASSIFY", f, WHITE, stroke=7)
    b1 = centred(d, y0 + lh, "PLUTO?", f, YELLOW, stroke=7)
    im.save(dest)
    return {"text": "WHY RECLASSIFY / PLUTO?", "yellow_word": "PLUTO?", "font_px": f.size, "bboxes": [b0, b1]}


def make_title(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.88)
    while max(d.textlength(r, font=f) for r in TITLE_ROWS) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    gap = d.textbbox((0, 0), "Hg", font=f)[3] + 14
    y = BAND_Y0 + (BAND_H - gap * len(TITLE_ROWS)) // 2
    placed = []
    for r in TITLE_ROWS:
        bb = centred(d, y, r, f, WHITE, stroke=6)
        placed.append({"text": r, "bbox": bb})
        y += gap
    im.save(dest)
    return {"font_px": f.size, "rows": placed, "joined": LONG_TITLE}


def make_caption(dest: Path, text: str) -> list[int]:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font_for(LINE_H * 0.88)
    shown = text.upper()
    while d.textlength(shown, font=f) > W * 0.72:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    bb = centred(d, BAND_Y1 + 52, shown, f, WHITE, stroke=6)
    im.save(dest)
    return bb


def make_cover(dest: Path, f0_png: Path) -> dict:
    im = Image.open(f0_png).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.14)
    im = ImageEnhance.Contrast(im).enhance(1.10)
    d = ImageDraw.Draw(im)
    rows = [("NOT A", WHITE), ("PLANET?", YELLOW)]
    size = 96
    while size < 152 and max(d.textlength(r, font=ImageFont.truetype(FONT_BLACK, size + 2)) for r, _ in rows) < W * 0.80:
        size += 2
    f = ImageFont.truetype(FONT_BLACK, size)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y = BAND_Y0 + (BAND_H - lh * 2) // 2
    boxes = [centred(d, y + i * lh, r, f, c, stroke=8) for i, (r, c) in enumerate(rows)]
    im.save(dest, quality=94, subsampling=0)
    return {"file": dest.name, "rows": [r for r, _ in rows], "font_px": size, "bboxes": boxes}


def load_words(words_path: Path) -> tuple[dict, list[dict], float]:
    doc = json.loads(words_path.read_text())
    words = []
    for w in doc["words"]:
        txt = (w.get("word") or w.get("text") or "").strip()
        s, e = round(float(w["start"]), 3), round(float(w["end"]), 3)
        words.append({**w, "word": txt, "text": txt, "w": txt, "start": s, "end": e, "s": s, "e": e})
    return doc, words, words[-1]["e"]


def caption_chunks(words: list[dict], vo_end: float) -> list[dict]:
    chunks, cur = [], []
    for w in words:
        cand_len = sum(len(x["w"]) for x in cur) + len(cur) + len(w["w"])
        if cur and (len(cur) >= 3 or cand_len > 18):
            chunks.append(cur)
            cur = []
        cur.append(w)
        if re.search(r"[,.?!]$", w["w"]):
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


def read_wav(p: Path) -> np.ndarray:
    with wave.open(str(p), "rb") as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2 and w.getnchannels() == 2
        a = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
        return a.reshape(-1, 2)


def write_wav(x: np.ndarray, dst: Path) -> None:
    pcm = (np.clip(x, -1.0, 1.0) * 32767.0).astype("<i2")
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def prepare_locked_audio(work: Path, locked: dict[str, Path]) -> tuple[dict, Path]:
    import gate_shorts_open as gso
    import sfx_kit

    n = TOTAL_FRAMES * (SR // FPS)
    vo = read_wav(locked["vo"])
    bed = read_wav(locked["bed"])
    sfx = read_wav(locked["sfx"])
    assert len(vo) == n and len(bed) == n and len(sfx) == n

    mix_raw = work / "mix_raw.wav"
    write_wav(vo + bed + sfx, mix_raw)
    _, vo_i = sfx_kit.ebur128(locked["vo"])
    _, bed_i = sfx_kit.ebur128(locked["bed"])
    _, sfx_i = sfx_kit.ebur128(locked["sfx"])

    gain_db, limit_db, i_lufs, tp = 0.0, -2.25, -14.0, -2.0
    cal, test = work / "mix_cal.wav", work / "mix_cal_test.m4a"
    for _ in range(6):
        af = (
            f"aresample=192000,volume={gain_db:.3f}dB,"
            f"alimiter=limit={limit_db:.2f}dB:level=disabled:attack=5:release=50,aresample=48000"
        )
        run(["ffmpeg", "-y", "-v", "error", "-i", str(mix_raw), "-af", af, "-ar", str(SR), "-ac", "2",
             "-t", f"{TOTAL_S:.6f}", str(cal)])
        run(["ffmpeg", "-y", "-v", "error", "-i", str(cal), "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
             "-ac", "2", "-t", f"{TOTAL_S:.6f}", str(test)])
        m_i, m_tp = gso.aac_loudness(test)
        if m_i is not None and m_tp is not None:
            i_lufs, tp = m_i, m_tp
        if -14.15 <= i_lufs <= -13.85 and tp <= -1.85:
            break
        gain_db += (-14.0 - i_lufs)
        if tp > -1.85:
            limit_db -= max(0.15, tp - (-2.0))
    return {
        "vo_lufs": round(vo_i, 2),
        "bed_lufs": round(bed_i, 2),
        "sfx_lufs": round(sfx_i, 2),
        "aac_integrated_lufs": round(i_lufs, 2),
        "aac_true_peak_dbtp": round(tp, 2),
        "inherited_stems_byte_identical": True,
    }, cal


def redact_path(p: str, film: Path) -> str:
    film_s = str(film)
    if p.startswith(film_s):
        return "<film>" + p[len(film_s):]
    return p


class UnsafeScratchError(RuntimeError):
    """Raised before any output is written when a scratch/output path is unsafe."""


def scratch_root() -> Path:
    """Configured local scratch root: $STUDIO_SCRATCH, else the session temp dir."""
    raw = os.environ.get("STUDIO_SCRATCH") or tempfile.gettempdir()
    return Path(raw).expanduser().resolve(strict=True)


def _related(a: Path, b: Path) -> bool:
    return a == b or a in b.parents or b in a.parents


def guard_fresh_scratch(scratch: Path, protected: list[Path], root: Path | None = None) -> Path:
    """Validate a caller-supplied scratch path WITHOUT touching the filesystem.

    Rejects: an existing path (file, dir or symlink); anything outside the local
    scratch root, or the root itself; and any path equal to, an ancestor of, or a
    descendant of a protected path (film, inputs, exports), compared both literally
    and after resolving symlinks, so a symlinked alias is caught too.
    Returns the resolved path to create. Never deletes anything.
    """
    root = (root if root is not None else scratch_root()).resolve(strict=True)
    literal = Path(os.path.abspath(scratch.expanduser()))
    if os.path.lexists(literal):
        raise UnsafeScratchError(f"scratch already exists (must be fresh, never cleared): {literal}")
    resolved = literal.resolve(strict=False)
    if os.path.lexists(resolved):
        raise UnsafeScratchError(f"scratch resolves to an existing path: {resolved}")
    if resolved == root or root not in resolved.parents:
        raise UnsafeScratchError(f"scratch {resolved} is not inside the local scratch root {root}")
    for p in protected:
        cands = {Path(os.path.abspath(p))}
        try:
            cands.add(Path(p).resolve(strict=False))
        except OSError:
            pass
        for c in cands:
            if _related(literal, c) or _related(resolved, c):
                raise UnsafeScratchError(f"scratch {scratch} overlaps protected path {c}")
    return resolved


def create_fresh_scratch(scratch: Path, protected: list[Path], root: Path | None = None) -> Path:
    """Guard, then create the scratch directory exclusively (fails if it appeared meanwhile)."""
    resolved = guard_fresh_scratch(scratch, protected, root)
    resolved.parent.mkdir(parents=True, exist_ok=True)
    resolved.mkdir(exist_ok=False)
    if resolved.resolve(strict=True) != resolved:
        raise UnsafeScratchError(f"scratch {resolved} changed identity after creation")
    return resolved


def protected_paths(film: Path, pool: dict[str, Path], locked: dict[str, Path]) -> list[Path]:
    exports = film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports"
    return [film, exports, REPO, *pool.values(), *locked.values()]


def run_prepare_enrollment(film: Path, out: Path) -> dict:
    """Bounded enrollment preparation into a NEW local scratch directory. Zero NAS writes."""
    pool = resolve_pool(film)
    if R02_OBS_SOURCE is not None:
        pool[R02_OBS_NAME] = R02_OBS_SOURCE
    locked = verify_locked_inputs(film, pool)
    cuts, decl_unsigned, pool_meta = build_exact_contract(film, pool, locked)
    decl_sha = loop.contract_digest(decl_unsigned)
    cuts_sha = loop.contract_digest(cuts)

    out = create_fresh_scratch(out, protected_paths(film, pool, locked))
    # 1. Verify source_preflight passes under an in-memory synthetic registry (NEVER writes studio/terminal_loop_durations.json)
    decl_with_auth = dict(decl_unsigned, duration_authorization=AUTH_KEY)
    with tempfile.TemporaryDirectory() as td:
        tmp_reg = Path(td) / "registry.json"
        tmp_reg.write_text(json.dumps({
            "version": 1,
            "authorizations": {
                AUTH_KEY: {
                    "band": [22, 27],
                    "declaration_sha256": decl_sha,
                    "cuts_sha256": cuts_sha,
                    "review": {"path": PRESCRIPTION_REL, "sha256": loop.digest(locked["prescription"])},
                }
            },
        }))
        with patch.object(loop, "DURATION_AUTHORIZATIONS", tmp_reg):
            preflight_result = loop.validate(cuts, decl_with_auth, video=None)
    assert preflight_result["status"] == "source_preflight", preflight_result
    assert preflight_result["eligible_cut"] == len(cuts) - 1, preflight_result

    # 2. Verify picture_qa reuse rules on exact cuts list (with scratch R03 stand-in)
    import picture_qa as qa
    r03_mp4 = out / GRAPHIC_NAME
    r03_report = render_kuiper_v03(tc.END - tc.START, r03_mp4, pool, sample_dir=out)

    cuts_for_qa = copy.deepcopy(cuts)
    next(c for c in cuts_for_qa if c["row"] == "R03")["source"] = str(r03_mp4)
    if R02_OBS_SOURCE is not None:
        # Read the hash-verified local copy in place of the not-yet-placed canonical path.
        next(c for c in cuts_for_qa if c["row"] == "R02")["source"] = str(R02_OBS_SOURCE)
    qa_identities = {k: loop.digest(Path(c["source"]).resolve(strict=True)) for k, c in enumerate(cuts_for_qa)}
    reuse = qa.reuse_checks(cuts_for_qa, intentional_return=len(cuts) - 1, identities=qa_identities)
    reuse_fails = {k: f for k, (f, _) in reuse.items() if f}
    assert not reuse_fails, f"Unexpected reuse failures: {reuse_fails}"

    # 3. Verify bounded R01 (with hook + noise=alls=3) and R08 (with noise=alls=3) stay <= 8 MAE
    src_probe = loop.probe(locked["flyby"])
    _, filters = loop.scale_before_crop(FRAMING_V2, src_probe["streams"][0], version=2)
    hook_png = out / "hook.png"
    hook_info = make_hook(hook_png)
    r01_raw = out / "r01_raw.mp4"
    r01_ov = out / "r01_hook_noise.mp4"
    r08_raw = out / "r08_raw.mp4"
    r08_noise = out / "r08_noise.mp4"
    render_native_loop_piece(locked["flyby"], 22.0, 74, r01_raw, filters)
    render_native_loop_piece(locked["flyby"], 21.4, 18, r08_raw, filters)
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(r01_raw), "-loop", "1", "-t", f"{HOOK_END:.3f}", "-i", str(hook_png),
        "-filter_complex",
        f"[0:v]noise=alls=3:allf=t[base];[1:v]format=rgba,fade=t=out:st={HOOK_END - 0.25:.3f}:d=0.25:alpha=1[ov];"
        f"[base][ov]overlay=0:0:format=auto:eof_action=pass:enable='lt(t,{HOOK_END - 0.001:.3f})'[v]",
        "-map", "[v]", "-frames:v", "74", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p", str(r01_ov),
    ])
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(r08_raw), "-vf", "noise=alls=3:allf=t",
        "-frames:v", "18", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p", str(r08_noise),
    ])
    overlay_mae = {}
    for label, vid, off, ts in [
        ("r01_hook_noise", r01_ov, 22.0, [0.0, 74 / FPS - 1 / 25]),
        ("r08_noise", r08_noise, 21.4, [0.0, 18 / FPS - 1 / 25]),
    ]:
        vals = []
        for t in ts:
            exp = loop.frame(locked["flyby"], off + t, recipe=filters)
            act = loop.frame(vid, t)
            mae = round(sum(abs(a - b) for a, b in zip(exp, act)) / len(act), 4)
            assert mae <= 8.0, f"{label} t={t} MAE {mae} > 8"
            vals.append({"sample_s": round(t, 6), "mae": mae})
        overlay_mae[label] = vals

    # Save exact untracked runtime JSONs into local scratch
    (out / f"cuts_{STEM.rsplit('_', 1)[1]}_enrollment.json").write_text(json.dumps(cuts, indent=2) + "\n")
    (out / f"terminal_loop_{STEM.rsplit('_', 1)[1]}_unsigned.json").write_text(json.dumps(decl_unsigned, indent=2) + "\n")
    (out / f"pool_{STEM.rsplit('_', 1)[1]}_enrollment.json").write_text(json.dumps(pool_meta, indent=2) + "\n")

    # Build portable path-redacted enrollment candidate summary (safe for git review PR)
    redacted_cuts = copy.deepcopy(cuts)
    for c in redacted_cuts:
        c["source"] = redact_path(c["source"], film)
    redacted_decl = copy.deepcopy(decl_unsigned)
    for k in ("source", "vo", "words", "prescription"):
        redacted_decl[k]["path"] = redact_path(redacted_decl[k]["path"], film)

    r02_credit_info = None
    if R02_OBS_SOURCE is not None:
        r02_credit_info = dict(make_credit(out / "credit_r02.png"))
        r02_credit_info.update(
            canonical_source=redact_path(str(film / R02_OBS_FINAL_REL), film),
            read_copy_sha256=loop.digest(R02_OBS_SOURCE),
            canonical_source_present=(film / R02_OBS_FINAL_REL).exists(),
        )

    candidate = {
        "status": "ENROLLMENT CANDIDATE ONLY; NOT ENROLLED OR APPROVED; NO PRODUCTION MASTER RENDERED",
        "authorization_key": AUTH_KEY,
        "proposed_registry_entry_template": {
            "band": [22, 27],
            "declaration_sha256": decl_sha,
            "cuts_sha256": cuts_sha,
            "review": {
                "path": "jobs/reviews/J5302/<INDEPENDENT_CHIEF_ENROLLMENT_REVIEW.md>",
                "sha256": "<SHA256_OF_CHIEF_ENROLLMENT_REVIEW>",
            },
        },
        "canonical_digests": {
            "declaration_sha256": decl_sha,
            "cuts_sha256": cuts_sha,
            "path_basis": "Computed over exact resolved working-film store paths + checkout-relative words/prescription paths",
        },
        "evidence_hashes": {
            "flyby_source_sha256": EXPECTED_SHAS["flyby"],
            "vo_sha256": EXPECTED_SHAS["vo"],
            "bed_sha256": EXPECTED_SHAS["bed"],
            "sfx_sha256": EXPECTED_SHAS["sfx"],
            "inherited_v02_words_sha256": EXPECTED_SHAS["v02_words"],
            "v03_words_sha256": loop.digest(locked["words"]),
            "prescription_sha256": loop.digest(locked["prescription"]),
        },
        "preflight_validation": {
            "status": preflight_result["status"],
            "eligible_cut": preflight_result["eligible_cut"],
            "source_sample_sha256": preflight_result["evidence"]["source_sample_sha256"],
            "reuse_failures_on_full_cuts": len(reuse_fails),
            "overlay_and_grain_correspondence_mae": overlay_mae,
        },
        "r03_composited_graphic": r03_report,
        "r02_credit": r02_credit_info,
        "hook": hook_info,
        "corrected_metadata_fields": {
            "e1_noun": {"word": "Pluto", "onset_s": 1.88, "end_s": 2.36, "limit_s": 2.5, "pass": True},
            "e1_surprise": {
                "word": "reclassify", "onset_s": 1.14, "end_s": 1.78,
                "onset_limit_s": 1.5, "onset_pass": True, "end_pass": False,
            },
            "answer_word": "reclassified",
            "answer_start_s": 17.12,
            "answer_pct": 72.3,
            "causal_payoff": {
                "reclassified_s": 17.12, "reclassified_pct": 72.3,
                "dwarf_s": 18.74, "dwarf_pct": 79.2,
                "because_s": 20.04, "because_pct": 84.7,
                "pass_after_70pct": True,
            },
            "alignment_provenance": "Inherited locked source alignment from v01/v02; no fresh final-stem transcription.",
            "r08_return": "Prescribed native preroll 21.40->22.00 s (0.60 s, 18 f) via identical version-2 Lanczos 1.8x crop.",
            "teaching_shot": f"R03 ({TEACH_IN:.2f}-9.30 s, {tc.END - tc.START} f): Kuiper Belt 30-50 AU scale (NOT orbital-bulge dial).",
        },
        "cuts_portable_view": redacted_cuts,
        "declaration_portable_view": redacted_decl,
    }
    (out / "ENROLLMENT_CANDIDATE.json").write_text(json.dumps(candidate, indent=2) + "\n")
    return candidate


def credit_overlay(png: Path) -> tuple:
    """J6000 FIX: the R02 ESO credit is placed by integer timeline frame, never by rounded seconds.

    Inclusive frames R02_CREDIT["start_frame"] .. R02_CREDIT["end_frame_excl"] - 1 (74..140, 67 frames)."""
    return (png, R02_CREDIT["start_frame"], R02_CREDIT["end_frame_excl"] - 1, "frames")


def overlay_filtergraph(pic: Path, overlays: list) -> tuple[list[str], list[str], str]:
    """The production overlay filtergraph used by run_render (and exercised as-is by the J6145 regression).

    Timed overlays (hook/title/captions) keep their v03 seconds-based timing unchanged. A "frames" overlay
    (the R02 credit) uses an explicit FPS image loop with no -t limit (no 25 fps EOF), no setpts offset, and an
    integer frame-number enable, so it covers exactly frames a..b inclusive; shortest=1 ends it with the picture."""
    inputs = ["-y", "-v", "error", "-i", str(pic)]
    fc = ["[0:v]noise=alls=3:allf=t[base]"]
    cur = "base"
    for k, (png, a, b, mode) in enumerate(overlays, 1):
        if mode == "frames":
            if not (isinstance(a, int) and isinstance(b, int) and 0 <= a <= b < TOTAL_FRAMES):
                raise ValueError(f"frame overlay needs integer frames 0 <= a <= b < {TOTAL_FRAMES}: {a}, {b}")
            inputs += ["-loop", "1", "-framerate", str(FPS), "-i", str(png)]
            fc.append(f"[{k}:v]format=rgba[ov{k}]")
            fc.append(f"[{cur}][ov{k}]overlay=0:0:format=auto:shortest=1:enable='between(n,{a},{b})'[v{k}]")
            cur = f"v{k}"
            continue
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
    return inputs, fc, cur


def master_mux_cmd(pic: Path, overlays: list, cal_wav: Path, out_mp4: Path) -> list[str]:
    """The exact production master mux command (picture + overlay graph + calibrated audio)."""
    from orbit_cfr_delivery import shorts_encode_args

    inputs, fc, cur = overlay_filtergraph(pic, overlays)
    inputs += ["-i", str(cal_wav)]
    return [
        "ffmpeg", *inputs, "-filter_complex", ";".join(fc),
        "-map", f"[{cur}]", "-map", f"{len(overlays) + 1}:a:0",
        *shorts_encode_args(), "-frames:v", str(TOTAL_FRAMES),
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(out_mp4),
    ]


def run_render(film: Path, scratch: Path) -> None:
    """Render the configured cut (v03, or v05 via J6325) ONLY after independent Chief enrollment is merged."""
    pool = resolve_pool(film)
    has_obs = any(s["kind"] == "native_observatory" for s in SHOT_PLAN)
    extra_protected: list[Path] = []
    if has_obs:
        # J6325: v05 render binds ONLY the canonical film-pool R02 source (hash-verified in configure_v05_preparation).
        canonical = (film / R02_OBS_FINAL_REL).resolve(strict=True)
        if R02_OBS_SOURCE is None or R02_OBS_SOURCE != canonical:
            raise RuntimeError(f"v05 render needs the canonical R02 source {canonical}, got {R02_OBS_SOURCE}")
        pool[R02_OBS_NAME] = R02_OBS_SOURCE
        extra_protected = [film / R02_OBS_FINAL_REL, canonical]
    locked = verify_locked_inputs(film, pool)
    cuts, decl_unsigned, pool_meta = build_exact_contract(film, pool, locked)
    decl_with_auth = dict(decl_unsigned, duration_authorization=AUTH_KEY)

    # Hard fail-closed gate: requires real merged Chief enrollment in studio/terminal_loop_durations.json
    preflight = loop.validate(cuts, decl_with_auth, video=None)
    if preflight["status"] != "source_preflight" or preflight["eligible_cut"] != len(SHOT_PLAN) - 1:
        raise RuntimeError(
            "Refusing production render: exact-cut duration authorization is not enrolled in "
            f"studio/terminal_loop_durations.json ({preflight['errors']})"
        )

    cut_ver = STEM.rsplit("_", 1)[1]
    exp_dir = film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports" / cut_ver
    # All path checks happen before ANY output is created. No recursive cleanup, ever:
    # scratch must be a fresh, exclusively created dir under the local scratch root.
    if os.path.lexists(exp_dir):
        raise UnsafeScratchError(f"{cut_ver} export dir already exists; never overwritten: {exp_dir}")
    exp_parent = exp_dir.parent.resolve(strict=True)
    if not exp_parent.is_relative_to(film):
        raise UnsafeScratchError(f"export dir {exp_parent} resolves outside the film dir {film}")
    protected = protected_paths(film, pool, locked) + extra_protected + [exp_dir]
    guard_fresh_scratch(scratch, protected)
    scratch = create_fresh_scratch(scratch, protected)
    exp_dir.mkdir(exist_ok=False)

    # Preserve byte-identical locked stems + words copy inside the versioned export dir
    for src_key, dst_name in [
        ("vo", f"{STEM}_stem_vo.wav"),
        ("bed", f"{STEM}_stem_bed.wav"),
        ("sfx", f"{STEM}_stem_sfx.wav"),
        ("words", f"{STEM}_words.json"),
    ]:
        shutil.copy2(locked[src_key], exp_dir / dst_name)

    src_probe = loop.probe(locked["flyby"])
    _, filters = loop.scale_before_crop(FRAMING_V2, src_probe["streams"][0], version=2)

    pieces: list[Path] = []
    r02_strip = scratch / "piece_r02_r02b.mp4"
    r02_rendered = False
    r03_dest = exp_dir / GRAPHIC_NAME
    f0_png = exp_dir / f"{STEM}_frame0.png"
    teach_report: dict = {}

    for i, shot in enumerate(SHOT_PLAN):
        kind = shot["kind"]
        if kind == "native_loop_open":
            p = scratch / f"piece_{i:02d}_r01.mp4"
            render_native_loop_piece(locked["flyby"], 22.0, shot["frames"], p, filters)
            run(["ffmpeg", "-y", "-v", "error", "-i", str(p), "-frames:v", "1", str(f0_png)])
            pieces.append(p)
        elif kind == "native_strip_part1":
            render_contiguous_r02_strip(locked["flyby"], r02_strip)
            r02_rendered = True
            pieces.append(r02_strip)
        elif kind == "native_strip_part2":
            assert r02_rendered
            # Included contiguously inside r02_strip (91 frames = 67 + 24)
        elif kind == "native_observatory":
            p = scratch / f"piece_{i:02d}_r02_obs.mp4"
            render_observatory_r02(film / R02_OBS_FINAL_REL, shot["frames"], p)
            pieces.append(p)
        elif kind == "teach_kuiper_v03":
            teach_report = render_kuiper_v03(shot["frames"], r03_dest, pool, sample_dir=None)
            pieces.append(r03_dest)
        elif kind == "still_cover":
            p = scratch / f"piece_{i:02d}_{shot['row']}.mp4"
            up = render_still_cover(shot, p, pool)
            assert up == cuts[i]["upscale"], f"Upscale drift on {shot['row']}: {up} != {cuts[i]['upscale']}"
            pieces.append(p)
        elif kind == "native_loop_return":
            p = scratch / f"piece_{i:02d}_r08.mp4"
            render_native_loop_piece(locked["flyby"], 21.4, shot["frames"], p, filters)
            pieces.append(p)

    concat_list = scratch / "list.txt"
    concat_list.write_text("\n".join(f"file '{p}'" for p in pieces) + "\n")
    pic = scratch / "picture.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(pic)])

    words_doc, words, last_end = load_words(locked["words"])
    hook_info = make_hook(scratch / "hook.png")
    title_info = make_title(scratch / "title.png")
    caps = caption_chunks(words, last_end)
    overlays = [(scratch / "hook.png", 0.0, HOOK_END, "hook"), (scratch / "title.png", TITLE_IN, TITLE_OUT, "both")]
    for idx, c in enumerate(caps):
        cap_png = scratch / f"cap_{idx:02d}.png"
        make_caption(cap_png, c["text"])
        if c["e"] > HOOK_END + 0.12:
            st = max(HOOK_END, c["s"])
            if c["e"] - st >= 0.18:
                overlays.append((cap_png, round(st, 2), c["e"], "none"))
    if any(s["kind"] == "native_observatory" for s in SHOT_PLAN):
        make_credit(scratch / "credit_r02.png")
        overlays.append(credit_overlay(scratch / "credit_r02.png"))

    audio_stats, cal_wav = prepare_locked_audio(scratch, locked)
    out_mp4 = exp_dir / f"{STEM}.mp4"
    run(master_mux_cmd(pic, overlays, cal_wav, out_mp4))

    cover_jpg = exp_dir / f"{STEM}_cover.jpg"
    cover_info = make_cover(cover_jpg, f0_png)

    (exp_dir / f"cuts_{cut_ver}.json").write_text(json.dumps(cuts, indent=2) + "\n")
    (exp_dir / f"pool_{cut_ver}.json").write_text(json.dumps(pool_meta, indent=2) + "\n")
    (exp_dir / f"terminal_loop_{cut_ver}.json").write_text(json.dumps(decl_with_auth, indent=2) + "\n")

    if has_obs:
        window_audit = (
            "R02 (2.467-4.70 s) ESO/B. Tafreshi Paranal Auxiliary Telescope native time-lapse (uhd_yb_paranal_02, "
            "CC BY 4.0, credit frames 74-140) + R03 (4.70-9.30 s) own animated Kuiper Belt 30-50 AU graphic."
        )
    else:
        window_audit = (
            "R02 (2.467-4.70 s) + R02b (4.70-5.50 s) contiguous native Lanczos flyby strip + "
            "R03 (5.50-9.30 s) own animated Kuiper Belt 30-50 AU graphic."
        )

    meta = {
        "id": STEM,
        "job": "J5302",
        "film": "OWB:034",
        "short_slug": "short05_pluto_reclassify",
        "short_title": SHORT_TITLE,
        "alt_title": ALT_TITLE,
        "long_title": LONG_TITLE,
        "long_video_id": LONG_VIDEO_ID,
        "duration_s": TOTAL_S,
        "frames": TOTAL_FRAMES,
        "fps": FPS,
        "resolution": f"{W}x{H}",
        "spoken": words_doc["verbatim_text"],
        "word_count": len(words),
        "alignment_provenance": words_doc["alignment_provenance"],
        "vo_onset_s": 0.12,
        "first_word_start_s": 0.12,
        "last_word_end_s": 22.94,
        "loop_tail_s": round(TOTAL_S - 22.94, 6),
        "e1_noun": {"word": "Pluto", "onset_s": 1.88, "end_s": 2.36, "limit_s": 2.5, "pass": True},
        "e1_surprise": words_doc["e1_surprise"],
        "answer_word": "reclassified",
        "answer_start_s": 17.12,
        "answer_pct": 72.3,
        "causal_payoff": words_doc["real_answer_markers"],
        "window_4_8s_audit": window_audit,
        "teaching_shot": teach_report,
        "loop_contract": {
            "authorization_key": AUTH_KEY,
            "declaration_file": f"terminal_loop_{cut_ver}.json",
            "open_source": FLYBY_NAME,
            "open_offset_s": 22.0,
            "return_offset_s": 21.4,
            "return_frames": 18,
            "xfade": 0,
        },
        "hook": hook_info,
        "title_card": title_info,
        "cover": cover_info,
        "audio": audio_stats,
        "spend_gbp": 0.0,
        "sha256": {
            "mp4": loop.digest(out_mp4),
            "cover_jpg": loop.digest(cover_jpg),
            "r03_graphic_mp4": loop.digest(r03_dest),
            "stem_vo_wav": EXPECTED_SHAS["vo"],
            "stem_bed_wav": EXPECTED_SHAS["bed"],
            "stem_sfx_wav": EXPECTED_SHAS["sfx"],
            "words_json": loop.digest(locked["words"]),
        },
    }
    if has_obs:
        meta["r02_credit"] = copy.deepcopy(R02_CREDIT)
        meta["r02_source"] = {"path": redact_path(str(film / R02_OBS_FINAL_REL), film), "sha256": R02_OBS_SHA}
    (exp_dir / f"{STEM}_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(f"Rendered {out_mp4} sha256={meta['sha256']['mp4']}")


def configure_v04_preparation() -> None:
    """Chief option 1 (J5957): prep only; preserve all other row/audio contracts."""
    global STEM, AUTH_KEY, GRAPHIC_NAME, TEACH_IN, SHOT_PLAN
    STEM = AUTH_KEY = "034_short05_pluto_reclassify_v04"
    GRAPHIC_NAME = GRAPHIC_NAME.replace("_v03_", "_v04_")
    TEACH_IN = 4.70
    tc.START = 141
    SHOT_PLAN = [copy.deepcopy(s) for s in SHOT_PLAN if s["row"] != "R02b"]
    r03 = next(s for s in SHOT_PLAN if s["row"] == "R03")
    r03.update(frames=138, source_name=GRAPHIC_NAME,
               note="Own animated Kuiper Belt graphic 4.70-9.30 s: 30 AU at frame 242 (8.067 s), 30-50 AU at frame 271 (9.033 s), 92 px (67 px glyph) KUIPER BELT; exits before 9.50 s title.")
    assert sum(s["frames"] for s in SHOT_PLAN) == TOTAL_FRAMES


R02_OBS_NAME = "uhd_yb_paranal_02.mp4"
R02_OBS_SHA = "78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937"
R02_OBS_UPSCALE = round(1920 / 2160, 6)  # 0.888889: downscale only
R02_OBS_FILTER = "setpts=N/30/TB,scale=3413:1920:flags=lanczos,crop=1080:1920:1600:0,setsar=1/1,fps=30"
R02_OBS_FRAMING = {
    "offset": 0.0, "source_frames": [0, 66], "source_fps": 25, "retime": "consecutive native frames at 30 fps (1.2x time-lapse)",
    "scaled": [3413, 1920], "crop_x": 1600, "crop_y": 0, "output": [1080, 1920], "filter": R02_OBS_FILTER,
}
R02_OBS_SOURCE: Path | None = None
# J5999 final supported source path (relative to the film), chosen before digests. Same pool folder as every
# other R02-R08 source. Placing the file there is a separately scoped NAS job; the copy must hash to R02_OBS_SHA.
R02_OBS_FINAL_REL = "07_Edit-Project/harvest_v01/matched/uhd_yb_paranal_02.mp4"
# J5976 one-off Chief exception: full readable ESO credit throughout R02 (timeline frames 74-140), top-left sky,
# clear of captions (y >= 1316), Shorts controls (right rail, bottom, top bar) and the telescope (dome top ~y 690).
R02_CREDIT = {
    "text": "ESO/B. Tafreshi", "font": "Arial Bold", "font_px": 50, "fill": [255, 255, 255, 255],
    "stroke_px": 4, "stroke_fill": [16, 26, 46, 255], "x": 64, "y": 300,
    "start_frame": 74, "end_frame_excl": 141, "position": "top-left sky, static, no fade",
}
R02_OBS_FRAMING["credit"] = R02_CREDIT


def make_credit(dest: Path) -> dict:
    """Render the R02 ESO credit layer (transparent 1080x1920 PNG) and return its exact box."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BOLD, R02_CREDIT["font_px"])
    xy = (R02_CREDIT["x"], R02_CREDIT["y"])
    d.text(xy, R02_CREDIT["text"], font=f, fill=tuple(R02_CREDIT["fill"]),
           stroke_width=R02_CREDIT["stroke_px"], stroke_fill=tuple(R02_CREDIT["stroke_fill"]))
    im.save(dest)
    bb = list(d.textbbox(xy, R02_CREDIT["text"], font=f, stroke_width=R02_CREDIT["stroke_px"]))
    return {"text": R02_CREDIT["text"], "bbox": bb, "cap_height_px": bb[3] - bb[1],
            "png_sha256": hashlib.sha256(dest.read_bytes()).hexdigest()}


def render_observatory_r02(src: Path, frames_n: int, dest: Path) -> None:
    if loop.digest(src) != R02_OBS_SHA:
        raise RuntimeError(f"R02 observatory source hash mismatch at {src}")
    run([
        "ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(src),
        "-vf", R02_OBS_FILTER, "-frames:v", str(frames_n), "-an",
        "-c:v", "libx264", "-preset", "fast", "-crf", "15",
        "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", str(dest),
    ])


def configure_v05_preparation(r02_source: Path) -> None:
    """J5975: v04 plus the observatory R02 replacement (ESO/B. Tafreshi, CC BY 4.0); prep only."""
    global STEM, AUTH_KEY, R02_OBS_SOURCE
    configure_v04_preparation()
    STEM = AUTH_KEY = "034_short05_pluto_reclassify_v05"
    src = r02_source.resolve(strict=True)
    if loop.digest(src) != R02_OBS_SHA:
        raise RuntimeError("R02 observatory source hash mismatch")
    R02_OBS_SOURCE = src
    r02 = next(s for s in SHOT_PLAN if s["row"] == "R02")
    r02.clear()
    r02.update(row="R02", frames=67, kind="native_observatory", source_name=R02_OBS_NAME, video=True, offset=0.0,
               title="Auxiliary Telescope at work at Paranal (ESO/B. Tafreshi, CC BY 4.0)",
               note="ESO uhd_yb_paranal_02 native time-lapse, source frames 0-66 retimed 25->30 fps, static downscale crop x=1600; observation behind 'after astronomers found similar worlds'; credit ESO/B. Tafreshi.")
    assert sum(s["frames"] for s in SHOT_PLAN) == TOTAL_FRAMES


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mode", choices=("prepare-enrollment", "render"), required=True)
    p.add_argument("--r02-source", type=Path, help="v05 only: hash-verified local read copy of ESO uhd_yb_paranal_02.mp4 (the cut binds <film>/" + R02_OBS_FINAL_REL + ")")
    p.add_argument("--cut-version", choices=("v03", "v04", "v05"), default="v03",
                   help="v04 is Chief option 1 enrollment preparation only (J5957); v05 render stays fail-closed "
                        "until its exact cut is enrolled in studio/terminal_loop_durations.json (J6325)")
    p.add_argument("--film", type=Path, required=True)
    p.add_argument("--out", type=Path, help="New local scratch dir (required for prepare-enrollment)")
    p.add_argument("--scratch", type=Path, help="Local scratch dir (required for render)")
    args = p.parse_args()
    if args.cut_version == "v04":
        if args.mode != "prepare-enrollment":
            p.error("v04 is preparation only; independent enrollment review required")
        configure_v04_preparation()
    film = args.film.resolve(strict=True)
    if args.cut_version == "v05":
        if args.mode == "prepare-enrollment":
            if args.r02_source is None:
                p.error("v05 prepare-enrollment needs --r02-source")
            configure_v05_preparation(args.r02_source)
        else:
            # J6325: render binds the canonical film-pool R02 source; any --r02-source must BE that file.
            canonical = (film / R02_OBS_FINAL_REL).resolve(strict=True)
            if args.r02_source is not None and args.r02_source.resolve(strict=True) != canonical:
                p.error(f"v05 render uses only the canonical R02 source <film>/{R02_OBS_FINAL_REL}")
            configure_v05_preparation(canonical)
    if args.mode == "prepare-enrollment":
        if args.out is None:
            p.error("--out is required for prepare-enrollment")
        res = run_prepare_enrollment(film, args.out)
        print(json.dumps(res["canonical_digests"], indent=2))
    else:
        if args.scratch is None:
            p.error("--scratch is required for render")
        run_render(film, args.scratch)


if __name__ == "__main__":
    main()
