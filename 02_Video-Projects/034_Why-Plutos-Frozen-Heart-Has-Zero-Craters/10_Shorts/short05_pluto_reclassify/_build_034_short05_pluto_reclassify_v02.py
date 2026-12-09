#!/usr/bin/env python3
"""034 Pluto - Short 5 (pluto reclassify) v02, stage 2: picture, overlays, SFX/bed, mux, 7 gates (J4936).

Reuses the J4931 short04 stage-2 builder (PR #1763 head 60be5b76) as a helper library:
same audio chain, captions, title card, encode and gate list. Only the shot plan, the
opener/loop renderer, the teach graphic, hook and cover are new. Stage-1 VO stem (Gemini,
sha 259ecfd7...) is used unchanged. Zero spend: existing harvested media + own bed + house kit.

v02 (J4936 run 2): the only change from v01 is R08. v01 used a native 21.40-22.00 s preroll
into frame 0, which picture_qa fails as reuse. The terminal-loop contract (scripts/terminal_loop.py)
that would exempt it only accepts the 16-19 s DUR_BAND, and this brief is 22-27 s. So R08 is now a fresh
tail on PIA19952 (R06's Pluto still, 2nd appearance). Flyby 0-12 s and 50+ s (the only stretches
10 s clear of R01/R02) are titles, flat frames or black: 11.00 s failed the polish low-detail floor. No seamless native loop.
Writes to 06_Final-Exports/v02/ so v01 files and gate evidence are never overwritten.
"""
from __future__ import annotations

import importlib.util
import math
import subprocess as sp
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
B04_REV = "60be5b767742d50d90038fb1459df64aad6d0d03"
B04_PATH = (
    "02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/"
    "short04_double_world/_build_034_short04_double_world_v01.py"
)
_helper = Path("/Volumes/MiniWork/scratch/j4936_b04_helper_v02.py")
_helper.parent.mkdir(parents=True, exist_ok=True)
_src = sp.run(["git", "-C", str(REPO), "show", f"{B04_REV}:{B04_PATH}"],
             check=True, capture_output=True, text=True).stdout
# Literal short04 metadata in b04.main() -> short05 values (exact-string swaps, each must hit once)
for _a, _b in [
    ('"id": STEM, "job": "J4931",', '"id": STEM, "job": "J4936",'),
    ('"J4931 worker build (pending Chief review): S1->S2->S3->S4 whole windows from locked v03 VO"',
     '"J4936 worker build (pending Chief review): S27[:5] + S30[3:] complete clauses from locked v03 VO"'),
    ('"short_slug": "short04_double_world"', '"short_slug": "short05_pluto_reclassify"'),
    ('"R03 (4.00-6.60 s) own animated binary orbit + R04 (6.60-9.40 s) real native New Horizons flyby video; zero static crop-zoom in 4-8 s."',
     '"R02 (2.47-4.70 s) native New Horizons flyby video + R03 (4.70-8.50 s) own animated Kuiper Belt 30-50 AU graphic; zero static crop-zoom in 4-8 s."'),
    ('"open_source": "PIA19968.jpg", "open_render": "code_graphic_034_short4_r01_open_9x16.mp4",',
     '"open_source": FLYBY_SRC, "open_render": "native flyby crop x=656 from 22.00 s",'),
    ('"preroll_render": "code_graphic_034_short4_r11_loop_9x16.mp4",', '"preroll_render": "none (v02): R08 0.6 s PIA19952 still tail, not a loop preroll",'),
    ('"preroll_frames": 20, "xfade": 0,', '"preroll_frames": 18, "xfade": 0,'),
    ('"cut_1_s": 2.40, "cut_2_s": 4.00, "max_shot_s": 3.90,', '"cut_1_s": 2.467, "cut_2_s": 4.70, "max_shot_s": 3.80,'),
    ('"loop_return_s": [25.10, round(TOTAL_S, 3)],', '"loop_return_s": [23.067, round(TOTAL_S, 3)],'),
    ('f"# Gate report: `{STEM}.mp4` (J4931)",', 'f"# Gate report: `{STEM}.mp4` (J4936)",'),
    ('times = [0.00, 1.00, 3.20, 5.20, 8.00, 10.50, 12.60, 15.50, 19.60, 22.30, 24.30, 25.60]',
     'times = [0.00, 1.00, 2.20, 3.60, 5.20, 7.80, 10.30, 13.50, 17.00, 20.50, 22.70, 23.50]'),
]:
    assert _src.count(_a) == 1, _a
    _src = _src.replace(_a, _b)
_src = _src.replace("import orbit_cfr_delivery as cfr  # noqa: E402",
                    "import orbit_cfr_delivery as cfr  # noqa: E402\nFLYBY_SRC = 'File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm'", 1)
for _a, _b in [('_v01.json"', '_v02.json"'), ('"picture_qa_v01"', '"picture_qa_v02"'), ('"GATE_REPORT_v01.md"', '"GATE_REPORT_v02.md"')]:
    assert _src.count(_a) >= 1, _a
    _src = _src.replace(_a, _b)
_helper.write_text(_src)
_spec = importlib.util.spec_from_file_location("b04", _helper)
b04 = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(b04)
s2 = b04.s2
W, H, FPS = b04.W, b04.H, b04.FPS
WHITE, YELLOW = b04.WHITE, b04.YELLOW
FONT_BLACK, FONT_BOLD = b04.FONT_BLACK, b04.FONT_BOLD

V01_DIR = b04.NAS_FILM / "10_Shorts/short05_pluto_reclassify/06_Final-Exports"
EXP_DIR = V01_DIR / "v02"
STEM = "034_short05_pluto_reclassify_v02"
FLYBY = "File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm"
OPEN_OFF = 22.00          # R01 source offset (Gemini probe: 0% black, strong motion)
OPEN_X0 = 656.0           # identical crop for R01 and R08 so the loop seam matches
PRE_FRAMES = 18           # R08 preroll = source 21.40 -> 22.00 s

# ---- module overrides (b04 functions read these globals) ----
b04.EXP_DIR = EXP_DIR
b04.STEM = STEM
b04.VO_STEM = EXP_DIR / f"{STEM}_stem_vo.wav"
b04.WORDS_JSON = EXP_DIR / f"{STEM}_words.json"
b04.VO_SHA = "259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb"
b04.WORK = s2.SCRATCH_BASE / "j4936_034_short05_v02_work"
b04.TOTAL_FRAMES = 710
b04.TOTAL_S = 710 / FPS  # 23.667 s
b04.SHORT_TITLE = "Why Did Astronomers Reclassify Pluto?"
b04.ALT_TITLE = "Why Is Pluto a Dwarf Planet Now?"
b04.HOOK_END = 2.20
b04.TEACH_IN, b04.TEACH_OUT = 4.70, 8.50
b04.TEACH_TEXT = "30-50 AU"
# Long-title banner text: the title card helper reads s2.LONG_TITLE.
# Records (PACKAGE_MANIFEST/status/UPLOADS) give the title below; live Studio must be read
# before any listing change (AGENTS.md rule 8).
b04.LONG_TITLE = "Why Does Pluto Have a Heart? (And Why It Has Zero Craters)"
s2.LONG_TITLE = b04.LONG_TITLE
s2.TITLE_ROWS = ["Why Does Pluto", "Have a Heart?", "(And Why It Has", "Zero Craters)"]

b04.SHOT_PLAN = [
    {"row": "R01", "frames": 74, "kind": "r01_open_9x16", "source": FLYBY, "video": True, "offset": OPEN_OFF,
     "title": "NASA New Horizons Pluto Flyby 14 July 2015",
     "note": "Native New Horizons flyby motion from 22.00 s, full-bleed 9:16 crop x=656; Pluto named at 1.88 s."},
    {"row": "R02", "frames": 67, "kind": "video_pan", "source": FLYBY, "video": True, "offset": 40.00,
     "x0_start": 656.0, "x0_end": 600.0, "star_dark": True,
     "title": "NASA New Horizons Pluto Flyby 14 July 2015 (later segment)",
     "note": "Native flyby motion over 'after astronomers found similar worlds'; ends 4.70 s."},
    {"row": "R03", "frames": 114, "kind": "teach_cycle", "source": "code_graphic_034_short5_r03_kuiper_30_50_au_9x16.mp4",
     "video": True, "offset": 0.0,
     "title": "Kuiper Belt 30-50 AU scale (own graphic; PIA01492 Neptune, PIA20291 Pluto)",
     "note": "Own animated teach graphic: AU counter 30->50 + belt band beyond Neptune, 4.70-8.50 s, no static crop-zoom in 4-8 s."},
    {"row": "R04", "frames": 111, "kind": "still_cover", "source": "PIA01492.jpg", "video": False,
     "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04, "star_dark": True,
     "title": "Neptune full disk (Voyager 2, PIA01492)",
     "note": "Neptune for 'beyond Neptune ... 50 astronomical units from the Sun'; long-title banner 9.50-13.50 s."},
    {"row": "R05", "frames": 111, "kind": "still_cover", "source": "File_Reworked_composite_image_of_Arrokoth_rotated.png.png",
     "video": False, "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04, "star_dark": True,
     "title": "Arrokoth, a Kuiper Belt object (New Horizons composite)",
     "note": "A real Kuiper Belt world for 'formed 4.5 billion years ago, the International Astronomical Union'."},
    {"row": "R06", "frames": 111, "kind": "still_cover", "source": "PIA19952.jpg", "video": False,
     "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04, "star_dark": True,
     "title": "The Rich Color Variations of Pluto (New Horizons MVIC, PIA19952)",
     "note": "Pluto for 'reclassified Pluto as a dwarf planet' (answer, 72-79%)."},
    {"row": "R07", "frames": 104, "kind": "still_cover", "source": "PIA20198.jpg", "video": False,
     "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04, "star_dark": True,
     "title": "Pluto (New Horizons, PIA20198)",
     "note": "Pluto for 'because other objects might cross its orbital path' (causal answer, 84.7%)."},
    {"row": "R08", "frames": PRE_FRAMES, "kind": "still_cover", "source": "PIA19952.jpg", "video": False,
     "pan_x_frac": 0.50, "pan_y_frac": 0.50, "z1": 1.04, "star_dark": True,
     "title": "The Rich Color Variations of Pluto (New Horizons MVIC, PIA19952)",
     "note": "v02: 0.6 s silent tail on R06's Pluto still (2nd appearance, within the 2-appearance limit); replaces v01's reuse-failing flyby preroll."},
]


def _flyby_shot(off: float, frames: int) -> dict:
    return {"source": FLYBY, "offset": off, "frames": frames, "x0_start": OPEN_X0, "x0_end": OPEN_X0, "star_dark": True}


def render_open_or_loop(is_loop: bool, frames_n: int, dest: Path, pool: dict, f0_out: Path | None):
    """R01 / R08 on native flyby video at one fixed crop, so preroll flows into frame 0."""
    off = OPEN_OFF - frames_n / FPS if is_loop else OPEN_OFF
    up = b04.render_video_pan(_flyby_shot(off, frames_n), dest, pool)
    metrics: dict = {}
    if f0_out is not None:
        sp.run(["ffmpeg", "-y", "-v", "error", "-i", str(dest), "-frames:v", "1", str(f0_out)], check=True)
        arr = np.asarray(Image.open(f0_out).convert("L"), dtype=np.float32)
        f30 = dest.with_suffix(".f30.png")
        sp.run(["ffmpeg", "-y", "-v", "error", "-i", str(dest), "-vf", "select=eq(n\\,30)", "-frames:v", "1", str(f30)],
               check=True)
        a30 = np.asarray(Image.open(f30).convert("L"), dtype=np.float32)
        metrics = {
            "subject_pct": round(float((arr > 60).mean() * 100), 1),
            "black_empty_sky_pct": round(float((arr < 34).mean() * 100), 1),
            "enlargement_1s_pct": None,
            "enlargement_note": "native flyby motion, no synthetic zoom; mean |frame30-frame0| luma diff below",
            "mean_abs_diff_f0_f30": round(float(np.abs(a30 - arr).mean()), 2),
            "source": FLYBY, "offset_s": OPEN_OFF, "crop_x0": OPEN_X0,
        }
    return up, metrics


def render_kuiper(frames_n: int, dest: Path, pool: dict):
    """R03 4.70-8.50 s: one teach number, 30 -> 50 AU, belt band beyond Neptune's orbit."""
    bg = Image.fromarray(np.clip(s2.get_clean_starfield(), 28, 255).astype(np.uint8)).convert("RGBA")
    g_n = b04.make_disc(pool["PIA01492.jpg"], 150, thresh=30, inset_frac=0.02)
    g_p = b04.make_disc(pool["PIA20291.jpg"], 64, thresh=40, inset_frac=0.03)
    f_num = ImageFont.truetype(FONT_BLACK, 84)
    f_sub = ImageFont.truetype(FONT_BOLD, 46)
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while probe.textlength("50 AU", font=f_num) > W * 0.56:
        f_num = ImageFont.truetype(FONT_BLACK, f_num.size - 2)
    while probe.textlength("KUIPER BELT", font=f_sub) > W * 0.56:
        f_sub = ImageFont.truetype(FONT_BOLD, f_sub.size - 2)
    sun_x, axis_y = 70, 470
    au_px = (W - 140) / 52.0       # 0..52 AU across the frame
    rng = np.random.default_rng(34)
    belt = [(30 + 20 * rng.random(), axis_y + rng.normal(0, 70), 2 + 3 * rng.random()) for _ in range(260)]
    denom = float(max(1, frames_n - 1))
    frames, info = [], {}
    for fi in range(frames_n):
        u = fi / denom
        u_c = min(1.0, u / 0.65)
        ue = 0.5 - 0.5 * math.cos(math.pi * u_c)
        au_now = 30.0 + 20.0 * ue
        z = 1.0 + 0.03 * u
        zw, zh = W / z, H / z
        fr = bg.transform((W, H), Image.Transform.EXTENT, ((W - zw) / 2, (H - zh) / 2, (W + zw) / 2, (H + zh) / 2),
                          resample=Image.Resampling.BICUBIC)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.ellipse((sun_x - 26, axis_y - 26, sun_x + 26, axis_y + 26), fill=(255, 214, 90, 255))
        d.line((sun_x, axis_y, W - 40, axis_y), fill=(120, 210, 255, 90), width=4)
        x30 = sun_x + 30 * au_px
        x_now = sun_x + au_now * au_px
        d.rectangle((x30, axis_y - 150, x_now, axis_y + 150), fill=(255, 224, 0, 38))
        for au, y, r in belt:
            if au <= au_now:
                x = sun_x + au * au_px
                d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 225, 235, 210))
        fr.alpha_composite(ov)
        fr.alpha_composite(g_n, (round(x30 - 75), round(axis_y - 75)))
        px = sun_x + 39.5 * au_px
        fr.alpha_composite(g_p, (round(px - 32), round(axis_y + 95 - 32)))
        alpha = round(255 * min(1.0, (fi / FPS) / 0.35))
        t_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(t_ov)
        num = f"30-{au_now:.0f} AU"
        b1 = s2.centred(td, 930, num, f_num, (255, 224, 0, alpha), stroke=7)
        b2 = s2.centred(td, 1032, "KUIPER BELT", f_sub, (255, 255, 255, alpha), stroke=6)
        fr.alpha_composite(t_ov)
        if fi == frames_n - 1:
            info = {"line1": num, "line2": "KUIPER BELT", "font_px": [f_num.size, f_sub.size], "bboxes": [b1, b2],
                    "max_width_frac": round(max(b1[2] - b1[0], b2[2] - b2[0]) / W, 3),
                    "inside_16x9_band": bool(b1[1] >= b04.BAND_Y0 and b2[3] <= b04.BAND_Y1)}
        frames.append(fr.convert("RGB"))
    s2.pipe_frames(frames, dest)
    b04.GFX_OUT.mkdir(parents=True, exist_ok=True)
    import shutil
    shutil.copy2(dest, b04.GFX_OUT / "code_graphic_034_short5_r03_kuiper_30_50_au_9x16.mp4")
    return 1.0, info


def make_hook(dest: Path) -> dict:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BLACK, 114)
    while max(d.textlength("WHY RECLASSIFY", font=f), d.textlength("PLUTO?", font=f)) > W * 0.88:
        f = ImageFont.truetype(FONT_BLACK, f.size - 2)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y0 = 225
    b0 = s2.centred(d, y0, "WHY RECLASSIFY", f, WHITE, stroke=7)
    b1 = s2.centred(d, y0 + lh, "PLUTO?", f, YELLOW, stroke=7)
    im.save(dest)
    return {"text": "WHY RECLASSIFY / PLUTO?", "yellow_word": "PLUTO?", "font_px": f.size, "bboxes": [b0, b1]}


def make_cover(dest: Path, f0: Path) -> dict:
    im = Image.open(f0).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.14)
    im = ImageEnhance.Contrast(im).enhance(1.10)
    d = ImageDraw.Draw(im)
    rows = [("NOT A", WHITE), ("PLANET?", YELLOW)]
    size = 96
    while size < 152 and max(d.textlength(r, font=ImageFont.truetype(FONT_BLACK, size + 2)) for r, _ in rows) < W * 0.80:
        size += 2
    f = ImageFont.truetype(FONT_BLACK, size)
    lh = d.textbbox((0, 0), "Hg", font=f)[3] + 16
    y = b04.BAND_Y0 + (b04.BAND_H - lh * 2) // 2
    boxes = [s2.centred(d, y + i * lh, r, f, c, stroke=8) for i, (r, c) in enumerate(rows)]
    im.save(dest, quality=94, subsampling=0)
    return {"file": str(dest), "rows": [r for r, _ in rows], "font_px": size, "bboxes": boxes}


b04.render_r01_or_r11 = render_open_or_loop
b04.render_teach_cycle = render_kuiper
b04.make_hook = make_hook
b04.make_cover = make_cover

def stage_vo_copy() -> None:
    """Byte-identical copies of the v01 stage-1 VO stem + word map under v02 names (v01 untouched)."""
    import shutil
    EXP_DIR.mkdir(parents=True, exist_ok=True)
    for src, dst in [(V01_DIR / "034_short05_pluto_reclassify_v01_stem_vo.wav", b04.VO_STEM),
                     (V01_DIR / "034_short05_pluto_reclassify_v01_words.json", b04.WORDS_JSON)]:
        assert not dst.exists() or b04.sha256(dst) == b04.sha256(src), f"{dst} exists and differs"
        if not dst.exists():
            shutil.copy2(src, dst)
    assert b04.sha256(b04.VO_STEM) == b04.VO_SHA


if __name__ == "__main__":
    stage_vo_copy()
    b04.main()
