#!/usr/bin/env python3
"""034 Pluto - Short 3 (frozen fossil) v01, stage 2: 9:16 picture, overlays, SFX/bed, mux, gates (J4113).

Uses the stage-1 VO stem byte-for-byte (034_short03_frozen_fossil_v01_stem_vo.wav, sha 3e75bd09...,
713 frames = 23.767 s) and its word map. No new VO, no speed change, no spend.

Picture is the house full-bleed 1080x1920 way, reusing the short02 v02 helpers (imported, not copied):
  R01 0.00-2.50  LORRI flyby video, offset 13.000 s (old cratered terrain; short01/02 open at 16.0 s)
  R02 2.50-4.70  PIA20291 colour Pluto disk                    "With an equatorial diameter"
  R03 4.70-8.60  9:16 scale beat: Pluto disk + caliper 0 -> 2,377 KM   (the single teach number object)
  R04 8.60-11.50 9:16 scale beat: Earth vs Pluto at true scale  "one-fifth the width of Earth"
  R05 11.50-14.10 9:16 scale beat: Moon vs Pluto at true scale  "two-thirds the diameter of Earth's moon"
  R06 14.10-16.83 PIA18033 North America                         "half the width of the United States"
  R07 16.83-19.90 PIA19842 mountain range                         "When the pictures came down"
  R08 19.90-23.167 PIA20726 convection cells                      "how active Pluto's surface is"
  R09 23.167-23.767 LORRI flyby native preroll 12.400->13.000 s at R01's fixed crop, after the last word (23.16 s), so the last frame
                  runs straight into frame 0 (terminal-loop contract: same source, same pan, real preroll).
Hook 0.00-2.40, exact long title 9.50-13.50, captions from the stage-1 word map.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import shutil
import subprocess as sp
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
_S2 = HERE.parent / "short02_water_ice_mountains" / "_build_034_short02_water_ice_v02.py"
_spec = importlib.util.spec_from_file_location("s02v02", _S2)
s2 = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(s2)

REPO, gso, sfx_kit, shorts_encode_args = s2.REPO, s2.gso, s2.sfx_kit, s2.shorts_encode_args
W, H, FPS, SR = s2.W, s2.H, s2.FPS, s2.SR
BAND_Y0, BAND_Y1, BAND_H = s2.BAND_Y0, s2.BAND_Y1, s2.BAND_H
WHITE, YELLOW = s2.WHITE, s2.YELLOW
FONT_BLACK, FONT_BOLD = s2.FONT_BLACK, s2.FONT_BOLD
CYAN = (120, 210, 255, 255)

NAS_FILM = s2.NAS_FILM
POOL_JSON = s2.POOL_JSON
BED_MP3 = s2.BED_MP3
KIT_DIR = NAS_FILM / "06_Sound-Effects" / "kit_v01"
GFX_OUT = s2.GFX_OUT
EXP_DIR = NAS_FILM / "10_Shorts" / "short03_frozen_fossil" / "06_Final-Exports"
STEM = "034_short03_frozen_fossil_v01"
VO_STEM = EXP_DIR / f"{STEM}_stem_vo.wav"
WORDS_JSON = EXP_DIR / f"{STEM}_words.json"
VO_SHA = "3e75bd097cae30849799586cbad1fc320b6775624053eb4fc2db4d53c37ebed7"
WORK = s2.SCRATCH_BASE / "j4113_034_short03_v01_work"

TOTAL_FRAMES = 713
TOTAL_S = TOTAL_FRAMES / FPS  # 23.767 s
AIR_DATE = "2026-12-25"  # plan reserve slot, used only for the gate's calendar checks; NOT a schedule
LONG_TITLE = "Why Pluto's Frozen Heart Has Zero Craters"
SHORT_TITLE = "Was Pluto a Frozen Fossil Where Nothing Changes?"  # proposal for Chief
ALT_TITLE = "Why Did Pluto Surprise Scientists So Much?"
HOOK_END = 2.40
TITLE_IN, TITLE_OUT = s2.TITLE_IN, s2.TITLE_OUT  # 9.50-13.50
TEACH_IN, TEACH_OUT = 4.70, 8.60
TEACH_TEXT = "2,377 KM"

FLY = "File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm"
OPEN_OFF = 13.0  # cratered terrain; 10.0 s plains failed the low-detail floor in the tail
OPEN_X0, PAN_PX_PER_F = 560.0, 0.0  # fixed crop: the loop contract needs identical framing
CROP_W = 608

KM_PLUTO, KM_EARTH, KM_MOON = 2377.0, 12742.0, 3474.8

SHOT_PLAN = [
    {"row": "R01", "frames": 75, "kind": "video_pan", "source": FLY, "video": True, "offset": OPEN_OFF,
     "x0_start": OPEN_X0, "x0_end": OPEN_X0,
     "title": "New Horizons LORRI Pluto Flyby Sequence (14 July 2015)",
     "note": "Native flyby motion over old cratered plains ('frozen fossil'); offset 13.0 s, not short01/02's 16.0 s."},
    {"row": "R02", "frames": 66, "kind": "still_cover", "source": "PIA20291.jpg", "video": False,
     "pan_x_frac": 0.5, "pan_y_frac": 0.5, "z1": 1.04, "star_dark": True,
     "title": "Color Image of Pluto", "note": "Whole Pluto disk for 'equatorial diameter'."},
    {"row": "R03", "frames": 117, "kind": "scale", "phase": 0, "source": "code_graphic_034_short3_r03_diameter_9x16.mp4",
     "video": True, "offset": 0.0, "title": "Pluto 2,377 km diameter caliper (9:16 code graphic over PIA20291)",
     "note": "Single teach number object: caliper grows 0 -> 2,377 KM across the disk."},
    {"row": "R04", "frames": 87, "kind": "scale", "phase": 1, "source": "code_graphic_034_short3_r04_earth_9x16.mp4",
     "video": True, "offset": 0.0, "title": "Earth vs Pluto at true scale (PIA18033, PIA20291)",
     "note": "True-scale discs (Pluto/Earth = 0.187) in the top zone; centre band left clear for the title."},
    {"row": "R05", "frames": 78, "kind": "scale", "phase": 2, "source": "code_graphic_034_short3_r05_moon_9x16.mp4",
     "video": True, "offset": 0.0, "title": "Moon vs Pluto at true scale (as11-44-6667, PIA20291)",
     "note": "True-scale discs (Pluto/Moon = 0.684)."},
    {"row": "R06", "frames": 82, "kind": "still_cover", "source": "PIA18033.jpg", "video": False,
     "pan_x_frac": 0.5, "pan_y_frac": 0.5, "z1": 1.04,
     "title": "Blue Marble Earth (NASA)", "note": "North America for 'half the width of the United States'."},
    {"row": "R07", "frames": 92, "kind": "still_cover", "source": "PIA19842.jpg", "video": False,
     "pan_x_frac": 0.5, "pan_y_frac": 0.5, "z1": 1.035,
     "title": "A Mountain Range within Pluto Heart",
     "note": "The long's own close-up (PIA19842, 364.97 s in the long); PIA19710 needs 2.69x in 9:16, over the 2.00x limit."},
    {"row": "R08", "frames": 98, "kind": "still_cover", "source": "PIA20726.jpg", "video": False,
     "pan_x_frac": 0.5, "pan_y_frac": 0.5, "z1": 1.04,
     "title": "Pluto Heart: Like a Cosmic Lava Lamp", "note": "Active convecting ice for 'how active'."},
    {"row": "R09", "frames": 18, "kind": "video_pan", "source": FLY, "video": True,
     "offset": round(OPEN_OFF - 18 / FPS, 3), "role": "prescribed_terminal_loop",
     "x0_start": OPEN_X0, "x0_end": OPEN_X0,
     "title": "New Horizons LORRI Pluto Flyby Sequence (14 July 2015)",
     "note": "Forward preroll on R01's source and pan line; last frame is one step before frame 0."},
]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def disc_bbox(im: Image.Image, thresh: int = 20) -> tuple[int, int, int, int]:
    """Square box around the lit disk: centre of the >thresh bounding box, side = its longer edge."""
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a > thresh)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    side = max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    lx, ty = round(cx - side / 2), round(cy - side / 2)
    return lx, ty, lx + side, ty + side


def disc(img: Path, diam: int, crop_box=None) -> Image.Image:
    im = Image.open(img).convert("RGB")
    # Crop to the measured disk so the masked circle IS the body (no black ring, true-scale ratios hold).
    im = im.crop(crop_box or disc_bbox(im))
    im = ImageEnhance.Color(im).enhance(1.12)
    im = im.resize((diam, diam), Image.Resampling.LANCZOS)
    mask = Image.new("L", (diam, diam), 0)
    ImageDraw.Draw(mask).ellipse((1, 1, diam - 2, diam - 2), fill=255)
    rgba = im.convert("RGBA")
    rgba.putalpha(mask.filter(ImageFilter.GaussianBlur(1.2)))
    return rgba


def label(d: ImageDraw.ImageDraw, y: int, txt: str, font, col, cx: int = W // 2) -> None:
    bb = d.textbbox((0, 0), txt, font=font, stroke_width=6)
    d.text((cx - (bb[2] - bb[0]) // 2 - bb[0], y), txt, font=font, fill=col, stroke_width=6,
           stroke_fill=(16, 26, 46, 255))


def render_scale(phase: int, frames_n: int, dest: Path, pool: dict[str, Path]) -> float:
    st = s2.get_clean_starfield()
    bg = Image.fromarray(np.clip(st, 28, 255).astype(np.uint8)).convert("RGBA")
    # PIA20291 is a 1024 px frame; the disk spans only about 61% of it, so disc() measures the disk.
    pluto_src = pool["PIA20291.jpg"]
    f_big = ImageFont.truetype(FONT_BLACK, 76)
    f_sub = ImageFont.truetype(FONT_BOLD, 48)
    if phase == 0:
        dp = 780
        g_p = disc(pluto_src, dp)
    elif phase == 1:
        de = 600
        dp = round(de * KM_PLUTO / KM_EARTH)
        g_e = disc(pool["PIA18033.jpg"], de)
        g_p = disc(pluto_src, dp)
    else:
        dm = 540
        dp = round(dm * KM_PLUTO / KM_MOON)
        g_m = disc(pool["as11-44-6667.jpg"], dm)
        g_p = disc(pluto_src, dp)
    denom = float(max(1, frames_n - 1))
    frames = []
    for fi in range(frames_n):
        u_lin = fi / denom
        u = 0.5 - 0.5 * math.cos(math.pi * min(1.0, u_lin / 0.70))
        z = 1.0 + 0.03 * u_lin
        zw, zh = W / z, H / z
        fr = bg.transform((W, H), Image.Transform.EXTENT, ((W - zw) / 2, (H - zh) / 2, (W + zw) / 2, (H + zh) / 2),
                          resample=Image.Resampling.BICUBIC)
        if phase == 0:
            gx, gy = (W - dp) // 2, 330
            fr.alpha_composite(g_p, (gx, gy))
            d = ImageDraw.Draw(fr)
            cy = gy + dp + 70
            x0, x1 = gx, gx + max(24, round(dp * u))
            d.line((x0, gy + dp // 2, x0, cy + 22), fill=(255, 255, 255, 200), width=4)
            d.line((x1, gy + dp // 2, x1, cy + 22), fill=YELLOW, width=4)
            d.line((x0, cy, x1, cy), fill=YELLOW, width=10)
            label(d, 170, f"{round(KM_PLUTO * u):,} KM", f_big, YELLOW)
        else:
            d = ImageDraw.Draw(fr)
            big, bigd = (g_e, de) if phase == 1 else (g_m, dm)
            top = 150 if phase == 1 else 170
            gap = 70
            tot = bigd + gap + dp
            bx = (W - tot) // 2
            fr.alpha_composite(big, (bx, top))
            px = bx + bigd + gap
            py = top + bigd - dp  # bottoms aligned
            fr.alpha_composite(g_p, (px, py))
            d = ImageDraw.Draw(fr)
            ybar = top + bigd + 40
            d.line((bx, ybar, bx + bigd, ybar), fill=CYAN, width=10)
            d.line((px, ybar, px + max(12, round(dp * u)), ybar), fill=YELLOW, width=10)
            txt = "1/5 EARTH'S WIDTH" if phase == 1 else "2/3 THE MOON"
            label(d, 60, txt, f_sub if phase == 1 else f_sub, YELLOW)
        frames.append(fr.convert("RGB"))
    s2.pipe_frames(frames, dest)
    GFX_OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(dest, GFX_OUT / SHOT_PLAN[2 + phase]["source"])
    return 1.0


def render_video_pan(shot: dict, dest: Path, pool: dict[str, Path], f0: Path | None) -> float:
    raw = s2.load_raw_video_frames(pool[shot["source"]], float(shot["offset"]), shot["frames"])
    cw = float(CROP_W)
    denom = float(max(1, shot["frames"] - 1))
    frames = []
    for i, im in enumerate(raw):
        x0 = shot["x0_start"] + (shot["x0_end"] - shot["x0_start"]) * (i / denom)
        x0 = max(0.0, min(1920.0 - cw, x0))
        c = im.transform((W, H), Image.Transform.EXTENT, (x0, 0.0, x0 + cw, 1080.0), resample=Image.Resampling.BICUBIC)
        c = ImageEnhance.Contrast(c).enhance(1.08).filter(ImageFilter.UnsharpMask(radius=1.4, percent=115, threshold=2))
        fr = Image.fromarray(np.clip(s2.lift_navy(np.asarray(c, dtype=np.float32)), 28, 255).astype(np.uint8), "RGB")
        if i == 0 and f0 is not None:
            fr.save(f0)
        frames.append(fr)
    s2.pipe_frames(frames, dest)
    return 1.78


def make_hook(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 112)
    r0, r1 = "PLUTO: A FROZEN", "FOSSIL?"
    while d.textlength(r0, font=f) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    b0 = s2.centred(d, 225, r0, f, WHITE, stroke=7)
    b1 = s2.centred(d, 225 + lh, r1, f, YELLOW, stroke=7)
    im.save(dest)
    return {"text": "PLUTO: A FROZEN FOSSIL?", "yellow_word": "FOSSIL", "font_px": f.size, "bboxes": [b0, b1]}


def make_cover(dest: Path, f0: Path) -> dict:
    im = Image.open(f0).convert("RGB")
    im = ImageEnhance.Contrast(im).enhance(1.10)
    d = ImageDraw.Draw(im)
    rows = [("FROZEN", WHITE), ("FOSSIL?", YELLOW)]
    size = 96
    while size < 150 and max(d.textlength(r, font=ImageFont.truetype(FONT_BLACK, size + 2)) for r, _ in rows) < W * 0.82:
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

    bed_raw = work / "stem_bed_raw.wav"
    s2.run(["ffmpeg", "-y", "-v", "error", "-ss", "120.0", "-t", f"{TOTAL_S:.3f}", "-i", str(BED_MP3),
            "-af", f"afade=t=in:d=0.10,afade=t=out:st={TOTAL_S - 0.35:.3f}:d=0.35",
            "-ar", str(SR), "-ac", "2", str(bed_raw)])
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

    hits = [("whoosh", 0.00, -6.5), ("tick", TEACH_IN, -8.5), ("tick", TITLE_IN, -8.0), ("tick", 16.83, -8.5)]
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
    # AAC calibration (same loop as short02 v02 prepare_locked_audio)
    gain_db, limit_db, i_lufs, tp = 0.0, -2.25, -14.0, -2.0
    cal, test = work / "mix_cal.wav", work / "mix_cal_test.m4a"
    for _ in range(6):
        af = (f"aresample=192000,volume={gain_db:.3f}dB,"
              f"alimiter=limit={limit_db:.2f}dB:level=disabled:attack=5:release=50,aresample=48000")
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
    return ({"vo_lufs": round(vo_i, 2), "bed_lufs": round(bed_i, 2), "sfx_lufs": round(sfx_i, 2),
             "aac_integrated_lufs": round(i_lufs, 2), "aac_true_peak_dbtp": round(tp, 2),
             "sfx_hits": hits, "bed_offset_s": 120.0}, cal, bed_wav)


def main() -> None:
    assert sha256(VO_STEM) == VO_SHA, "stage-1 VO stem changed"
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    pool = s2.load_pool_map()
    words_doc, words, last_end = load_words()
    f0 = WORK / "open_f0.png"
    lines, cuts, pool_meta, seen = [], [], [], set()
    acc = 0
    for i, shot in enumerate(SHOT_PLAN):
        t_in = round(acc / FPS, 3)
        acc += shot["frames"]
        t_out = round(acc / FPS, 3)
        piece = WORK / f"piece_{i:02d}.mp4"
        if shot["kind"] == "video_pan":
            up = render_video_pan(shot, piece, pool, f0 if i == 0 else None)
        elif shot["kind"] == "scale":
            up = render_scale(shot["phase"], shot["frames"], piece, pool)
        else:
            base, up = s2.build_base_9x16_cover(shot, pool)
            s2.render_symmetric_still_zoom(base, shot["frames"], float(shot["z1"]), piece)
        print(f"  {shot['row']} {t_in:.3f}-{t_out:.3f} up={up}", flush=True)
        lines.append(f"file '{piece.name}'")
        cuts.append({"row": shot["row"], "timeline_in": t_in, "timeline_out": t_out, "source": shot["source"],
                     "upscale": up, "video": bool(shot["video"]),
                     "framing": ({"offset": shot["offset"], "crop": [int(OPEN_X0), 0, CROP_W, 1080], "output": [W, H]}
                                 if shot["kind"] == "video_pan" else
                                 {"offset": shot.get("offset", 0.0), "crop": "9:16 full-bleed", "mode": "cover"}
                                 if shot["video"] else {"crop": "9:16 full-bleed", "mode": "cover"}),
                     "note": shot["note"]})
        if shot.get("role"):
            cuts[-1]["role"] = shot["role"]
        if shot["source"] not in seen:
            seen.add(shot["source"])
            pool_meta.append({"id": Path(shot["source"]).stem, "file": shot["source"], "file_id": shot["source"],
                              "source": shot["source"], "title": shot["title"]})
    assert acc == TOTAL_FRAMES, acc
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
    inputs, fc, cur = ["-y", "-v", "error", "-i", str(pic)], [], "0:v"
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
        fc.append(f"[{cur}][ov{k}]overlay=0:0:format=auto:eof_action=pass:"
                  f"enable='gte(t,{a:.3f})*lt(t,{b - 0.001:.3f})'[v{k}]")
        cur = f"v{k}"

    audio, cal, bed_wav = build_audio(WORK)
    inputs += ["-i", str(cal)]
    out = EXP_DIR / f"{STEM}.mp4"
    s2.run(["ffmpeg", *inputs, "-filter_complex", ";".join(fc), "-map", f"[{cur}]", "-map", f"{len(overlays) + 1}:a:0",
            *shorts_encode_args(), "-frames:v", str(TOTAL_FRAMES), "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            "-ac", "2", "-shortest", "-movflags", "+faststart", str(out)])

    cover = EXP_DIR / f"{STEM}_cover.jpg"
    cover_prev = EXP_DIR / f"{STEM}_cover_preview.jpg"
    cover_info = make_cover(cover, f0)
    shutil.copy2(f0, EXP_DIR / f"{STEM}_frame0.png")
    cuts_p, pool_p, meta_p = EXP_DIR / "cuts_v01.json", EXP_DIR / "pool_v01.json", EXP_DIR / f"{STEM}_meta.json"
    cuts_p.write_text(json.dumps(cuts, indent=2) + "\n")
    pool_p.write_text(json.dumps(pool_meta, indent=2) + "\n")
    sfx_wav = EXP_DIR / f"{STEM}_stem_sfx.wav"
    meta = {
        "id": STEM, "job": "J4113", "ruling": "J4117 KEEP S1->S2->S3; Chief handoff 29 Nov",
        "film": "034_Why-Plutos-Frozen-Heart-Has-Zero-Craters", "short_slug": "short03_frozen_fossil", "short_id": STEM,
        "format": "Keeper Question Short (OWB-2026-11-E1, full-bleed 9:16, no end card, no loop xfade)",
        "air_date": AIR_DATE, "air_slot": None, "air_note": "reserve slot for gate calendar checks only; not scheduled",
        "title": SHORT_TITLE, "alt_title": ALT_TITLE, "long_title": LONG_TITLE, "promoted_long_title": LONG_TITLE,
        "promoted_long_window_s": [TITLE_IN, TITLE_OUT],
        "hook_caption": "PLUTO: A FROZEN FOSSIL?", "hook_yellow_word": "FOSSIL",
        "single_teach_overlay": {"text": TEACH_TEXT, "kind": "animated caliper number object (in R03 graphic)",
                                 "window_s": [TEACH_IN, TEACH_OUT]},
        "duration_s": round(TOTAL_S, 3), "frames": TOTAL_FRAMES, "fps": FPS, "resolution": f"{W}x{H}",
        "scribe_words": len(words), "spoken_words": 59, "word_count": len(words),
        "spoken": " ".join(w["w"] for w in words),
        "vo": VO_STEM.name, "words_file": WORDS_JSON.name,
        "vo_onset_s": words[0]["s"], "first_word_start_s": words[0]["s"], "last_word_end_s": last_end,
        "loop_tail_s": round(TOTAL_S - last_end, 3),
        "e1_surprise": words_doc.get("e1_surprise"), "answer_start_s": words_doc.get("answer_start_s"),
        "answer_pct": words_doc.get("answer_pct"),
        "loop_contract": {"open_source": FLY, "open_offset_s": OPEN_OFF, "open_x0": OPEN_X0,
                          "preroll_offset_s": SHOT_PLAN[-1]["offset"], "preroll_x0_end": SHOT_PLAN[-1]["x0_end"],
                          "pan_px_per_frame": PAN_PX_PER_F, "xfade": 0},
        "cut_1_s": 2.50, "cut_2_s": 4.70, "max_shot_s": 3.90, "loop_return_s": [round(695 / FPS, 3), round(TOTAL_S, 3)],
        "hook": hook, "title_card": title, "cover": cover_info, "audio": audio,
        "loudness": {"integrated_lufs": audio["aac_integrated_lufs"], "true_peak_dbtp": audio["aac_true_peak_dbtp"]},
        "spend_gbp": 0.0,
        "sha256": {"mp4": sha256(out), "cover_jpg": sha256(cover), "stem_vo_wav": sha256(VO_STEM),
                   "stem_sfx_wav": sha256(sfx_wav), "stem_bed_wav": sha256(bed_wav)},
    }
    meta_p.write_text(json.dumps(meta, indent=2) + "\n")

    py = sys.executable
    gates = [
        ("gate_shorts_open.py", [py, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", out,
                                 "--air-date", AIR_DATE, "--meta", meta_p, "--vo", VO_STEM, "--sheet-dir", EXP_DIR]),
        ("picture_qa.py", [py, REPO / "scripts/picture_qa.py", out, "--cuts", cuts_p, "--pool", pool_p,
                           "--pool", POOL_JSON, "--out-dir", EXP_DIR / "picture_qa_v01"]),
        ("polish_gate.py", [py, REPO / "scripts/polish_gate.py", out, "--cuts", cuts_p,
                            "--out", EXP_DIR / "polish_gate_v01.json"]),
        ("music_gate.py", [py, REPO / "scripts/music_gate.py", NAS_FILM, "--bed", BED_MP3, "--video", out,
                           "--out", EXP_DIR / "music_gate_v01.json"]),
        ("sfx_kit.py level", [py, REPO / "scripts/sfx_kit.py", "level", "--vo", VO_STEM, "--sfx", sfx_wav,
                              "--bed", bed_wav, "--minutes", f"{TOTAL_S / 60:.3f}",
                              "--out", EXP_DIR / "sfx_level_v01.json"]),
        ("thumb_preview.py short", [py, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", cover,
                                    "--out", cover_prev]),
    ]
    (EXP_DIR / "picture_qa_v01").mkdir(exist_ok=True)
    rep = [f"# Gate report: `{STEM}.mp4` (J4113)", "", f"- sha256 `{meta['sha256']['mp4']}`",
           f"- {TOTAL_FRAMES} frames, {TOTAL_S:.3f} s, AAC {audio['aac_integrated_lufs']} LUFS / "
           f"{audio['aac_true_peak_dbtp']} dBTP", ""]
    rcs = []
    for name, cmd in gates:
        g = sp.run([str(c) for c in cmd], capture_output=True, text=True)
        rcs.append(g.returncode)
        rep += [f"## {name} (rc={g.returncode})", "```text", (g.stdout + "\n" + g.stderr).strip()[-2500:], "```", ""]
    (EXP_DIR / "GATE_REPORT_v01.md").write_text("\n".join(rep) + "\n")
    print("\n".join(rep), flush=True)
    if any(rcs):
        raise SystemExit(f"gate rcs {rcs}")
    shutil.rmtree(WORK, ignore_errors=True)


if __name__ == "__main__":
    main()
