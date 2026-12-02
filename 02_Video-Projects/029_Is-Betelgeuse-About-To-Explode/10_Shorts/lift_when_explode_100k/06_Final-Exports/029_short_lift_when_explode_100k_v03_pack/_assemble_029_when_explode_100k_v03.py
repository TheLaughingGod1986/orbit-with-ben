#!/usr/bin/env python3
"""J4373 v03 (Acting Chief FIX J4369 F1-F3: eso0927e.tif opener/loop, westerlund s04, un-pasted cover, computed upscale) of J4369 v02 (Acting Chief FIX J4366 V1-V7) of J4366 — 029 backlog Short v01: lift of the long's own VO 329.0-357.7 s ("The light from Betelgeuse takes
centuries to reach us ... Not in our lifetimes, almost certainly."), minus the 351.1-353.8 s aside.
£0 local cut from existing VO and picture; house SFX kit; no upload.
Base: 028 lift_headlights_14kms v03 assembler (J4348), helpers copied verbatim except: no level match on the
first segments, first-cut window 1.20-2.58 s (first word end after the named subject), OCR allows the
Chief-ruled verbatim ESO credit "ESO/B. Tafreshi (twanight.org)" (J4317 F2).
Frame 0 = orion_rise_vlt with the tracked BETELGEUSE label, as the 029 E1 v03 Short (J4327).
Teach object: "500+ / YEARS" number card over "more than five hundred years ago". Exact long title 9-14 s.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
FILM = REPO / "02_Video-Projects/029_Is-Betelgeuse-About-To-Explode"
NAS_FILM = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode")
sys.path.insert(0, str(REPO / "04_Audio/tools"))
from orbit_cfr_delivery import shorts_encode_args  # noqa: E402

VO_WAV = FILM / "02_Voiceover/betelgeuse_vo_v01.wav"
WORDS = FILM / "07_Edit-Project/full_rough_v03b_pack/betelgeuse_words_list.json"
BED = FILM / "05_Music/betelgeuse_score_bed_v01.mp3"
KIT = FILM / "06_Sound-Effects/kit_v01"
HARV = NAS_FILM / "07_Edit-Project/harvest_v01"
CODE = FILM / "07_Edit-Project/code_graphics_v01/code_graphic_029_r29_span_astrolabe_v01.mp4"

BASE = Path(os.environ.get("J4373_BASE", "/Volumes/MiniWork/scratch/j4373_029_when_explode_v03"))
OUT = BASE / "06_Final-Exports"
WORK = BASE / "work"
STEM = "029_short_lift_when_explode_100k_v03"
SHORT_SLUG = "lift_when_explode_100k_v03"
NAS_WORK = NAS_FILM / "10_Shorts/lift_when_explode_100k/06_Final-Exports"

W, H, FPS = 1080, 1920, 30
SR = 48000
AIR = "2027-01-13"  # placeholder slot for the gate; Chief picks the real one
VIDEO_ID = ""  # not uploaded
LONG_TITLE = "Is Betelgeuse About to Explode? (We'd See It in the Daytime Sky)"
LONG_ID = "vP1BbqZ_dnM"
SHORT_TITLE = "When Will Betelgeuse Explode?"  # draft; Chief rules
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
YELLOW = (255, 214, 0, 255)
WHITE = (255, 255, 255, 255)
BAND_H = round(W * 9 / 16)
BAND_Y0 = (H - BAND_H) // 2
HOOK_END = 2.0
CAP_Y0, CAP_Y1 = 1350, 1430  # J4369 V2: as approved 029_e1_betelgeuse_v03
ESO_CREDIT_X, ESO_CREDIT_Y, ESO_CREDIT_FONT_PX = 42, 1505, 36
TITLE_IN, TITLE_OUT = 9.0, 14.0
LOOP = 1.20
XFADE = 0.012
ROOM = (350.35, 350.85)  # quiet booth between "left." and "That" on the master

SEGMENTS = [
    (329.00, 332.62, "The light from Betelgeuse takes centuries to reach us."),
    (333.66, 336.78, "If it had exploded sometime in the late Middle Ages,"),
    (337.26, 339.04, "more than five hundred years ago,"),
    (339.84, 342.18, "we would only be finding out about now."),
    (342.90, 343.22, "So"),
    (343.48, 344.50, "when will it happen?"),
    (345.38, 350.14, "The best estimates say Betelgeuse has around a hundred thousand years left."),
    (354.60, 356.08, "Not in our lifetimes,"),
    (356.44, 357.66, "almost certainly."),
]
GAPS = {1: 0.26, 2: 0.24, 3: 0.24, 4: 0.30, 5: 0.12, 6: 0.30, 7: 0.34, 8: 0.24}
MARKS = {
    "The": (0, 329.02),
    "Betelgeuse": (0, 329.76),
    "five": (2, 337.70),
    "ago": (2, 338.70),
    "hundredk": (6, 348.34),
    "left": (6, 349.70),
    "lifetimes": (7, 355.32),
}

ORION = HARV / "orion_rise_vlt.mp4"
ESO_TIF = NAS_FILM / "03_Footage/eso0927e.tif"  # J4373 F2: ESO/Digitized Sky Survey 2 wide field around Betelgeuse (7106x5332)
ESO_DSS2 = "ESO/Digitized Sky Survey 2"
WESTERLUND = HARV / "westerlund.jpg"  # J4373 F2: NASA, ESA, the Hubble Heritage Team (STScI/AURA), A. Nota (ESA/STScI), Westerlund 2 Science Team
STAR = (3545.0, 2630.0)   # Betelgeuse centre in eso0927e.tif (blurred-luma peak)
STAR_FY = 0.44            # star sits at 44% of frame height, inside the 16:9 band and above the captions
OPEN_W0, OPEN_H0 = 2025.0, 3600.0   # 9:16 start crop (0.53x) -> end crop 1237x2200 (0.87x), push toward the star
OPEN_ZOOM = OPEN_W0 / 1237.0
_ESO_IMG = None


def eso_graded() -> Image.Image:
    """Warm Betelgeuse grade on the region the opener and cover use; sky floor lifted so near-black stays low."""
    global _ESO_IMG
    if _ESO_IMG is None:
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(ESO_TIF).convert("RGB")
        arr = np.asarray(im, dtype=np.float32)
        floor = np.array([66.0, 44.0, 30.0], dtype=np.float32)
        arr = arr + np.clip(floor - arr, 0, None) * 0.70
        arr = arr * np.array([1.06, 1.0, 0.90], dtype=np.float32)
        fr = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        _ESO_IMG = ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.30)).enhance(1.05)
    return _ESO_IMG


def open_box(z: float) -> tuple:
    """Crop box at zoom z, scaled about the star so it holds its place in frame."""
    w, h = OPEN_W0 / z, OPEN_H0 / z
    x0 = STAR[0] - w * 0.5
    y0 = STAR[1] - h * STAR_FY
    return (x0, y0, x0 + w, y0 + h)
MASS = HARV / "mass_ejection.jpg"  # J4369 V5: NASA, ESA, E. Wheatley (STScI); panel 1 only (no baked labels)
CRAB = HARV / "crab.jpg"  # NASA, ESA/Hubble
DUST = HARV / "dust_impression.jpg"  # ESO, ESA/Hubble, M. Kornmesser
SPHERE = HARV / "sphere_dec.jpg"  # ESO/M. Montargès et al. (J4369: dropped, push jitter / blur-pad on a 5.6x upscale)
CASA = HARV / "casa.jpg"  # NASA/CXC/STScI/JPL-Caltech, PIA03519 (NASA, public domain): Cassiopeia A supernova remnant
V01_STEMS = NAS_FILM / "10_Shorts/lift_when_explode_100k/06_Final-Exports/029_short_lift_when_explode_100k_v01_pack/stems"
V01_VO_SHA = "8ccd9a78a794f6814bf445b71649e0deef1a70f7fd236009c21af0f8a3455ae2"
OPEN_BOX0 = (720.0, 60.0, 1209.0, 930.0)   # panel 1 "Jan-Mar 2019", 9:16, above the baked date label (y>=950)
OPEN_FOCUS = (960.0, 330.0)               # star centre the push-in heads for
OPEN_ZOOM = 1.55
STARTRAILS = HARV / "lasilla_startrails.mp4"
JWST = HARV / "jwst_pillars.jpg"
DOME = HARV / "gemini_dome.jpg"
LASILLA_MW = HARV / "lasilla_mw.mp4"
# J4366 v01b: tighter crop than the 029 E1 Short (x 240-848 full height) so the opening background differs
# (gate: 43% block match with pFLlK5T4ABk). Betelgeuse is found in the source frames, not guessed.
ORION_CROP = (420.0, 300.0, 825.0, 1020.0)
TRACK0, TRACK1 = (0.0, 0.0), (0.0, 0.0)  # set by find_betelgeuse()


def find_betelgeuse(frame: np.ndarray, guess: tuple[float, float], r: int = 45) -> tuple[float, float]:
    x0, y0 = int(guess[0]) - r, int(guess[1]) - r
    win = frame[y0:y0 + 2 * r, x0:x0 + 2 * r].astype(np.float32)
    lum = win[..., 0] * 0.6 + win[..., 1] * 0.4
    k = np.ones(5, np.float32) / 5
    lum = np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 0, lum)
    lum = np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 1, lum)
    yy, xx = np.unravel_index(int(np.argmax(lum)), lum.shape)
    return float(x0 + xx), float(y0 + yy)


def to_out(pt: tuple[float, float]) -> tuple[float, float]:
    x0, y0, x1, y1 = ORION_CROP
    return ((pt[0] - x0) * W / (x1 - x0), (pt[1] - y0) * H / (y1 - y0))
ESO_ORION = "ESO/B. Tafreshi (twanight.org)"
ESO_TRAILS = "R. Wesson/ESO"
ESO_MW = "ESO/S. Brunier"
CROP_9 = "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
CODE_VF_L = ("gblur=sigma=2,crop=ih*9/16:ih:(iw-ow)/2-iw*0.07:0,scale=1080:1920:flags=lanczos,"
             "setsar=1,fps=30,format=yuv420p")  # J4366: keeps the long's Betelgeuse label in frame
CODE_VF = "gblur=sigma=2,crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
STILL_VF = ("crop=ih*9/16:ih,scale=2160:3840:flags=lanczos,"
            "zoompan=z='1.0+0.0010*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
            "setsar=1,format=yuv420p")
# J4369 v02 (V1/V3/V4): no astrolabe code graphic, no star-trails (letterbox) plate; 10-21.6 s = Betelgeuse + supernova.
ESO_DUST = "ESO, ESA/Hubble, M. Kornmesser"
ESO_SPHERE = "ESO/M. Montargès et al."
DOME_VF = "crop=ih*9/16:ih,scale=2160:3840:flags=lanczos,zoompan=z='1.0+0.0010*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
DUST_VF = "crop=ih*0.40*9/16:ih*0.40:iw*0.47-ow/2:ih*0.50-oh/2,scale=2160:3840:flags=lanczos,zoompan=z='1.0+0.0016*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
CRAB_TIGHT_VF = "crop=ih*9/16*0.70:ih*0.70,scale=2160:3840:flags=lanczos,zoompan=z='1.0+0.0018*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
CRAB_WIDE_VF = "crop=ih*9/16:ih,scale=2160:3840:flags=lanczos,zoompan=z='1.18+-0.0016*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
SPHERE_VF = "crop=158:280:353:271,scale=2160:3840:flags=lanczos,zoompan=z='1.0+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"  # J4369: tight on the star disc (full-frame was 64% black)
MASS4_VF = "crop=489:870:2840:60,scale=2160:3840:flags=lanczos,zoompan=z='1.0+0.0014*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
def run(cmd: list) -> None:
    subprocess.run([str(c) for c in cmd], check=True)


def dur(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True).strip())


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fit_font(draw, text, size, max_w, stroke):
    while size > 28:
        font = ImageFont.truetype(FONT, size)
        if draw.textlength(text, font=font) + stroke * 2 <= max_w:
            return font
        size -= 2
    return ImageFont.truetype(FONT, 28)


def centred(draw, y, text, font, fill, stroke):
    box = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    x = (W - (box[2] - box[0])) // 2 - box[0]
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return draw.textbbox((x, y), text, font=font, stroke_width=stroke)


def read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path)) as w:
        if w.getframerate() != SR or w.getnchannels() != 2 or w.getsampwidth() != 2:
            raise SystemExit(f"expected 48 kHz stereo s16, got {w.getframerate()} {w.getnchannels()}ch")
        raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    return raw.reshape(-1, 2)


def write_wav(path: Path, audio: np.ndarray) -> None:
    pcm = np.clip(audio, -1, 1)
    pcm = (pcm * 32767.0).astype(np.int16)
    with wave.open(str(path), "w") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(x))) + 1e-9)


def build_vo(src: np.ndarray, words_raw: list[dict]) -> tuple[np.ndarray, dict[str, float], list[dict]]:
    fade_n = int(XFADE * SR)
    parts: list[np.ndarray] = []
    starts: list[float] = []
    cursor = 0
    cap_words: list[dict] = []
    room = src[int(ROOM[0] * SR): int(ROOM[1] * SR)]
    clips = []
    for a, b, _label in SEGMENTS:
        clips.append(src[int(round(a * SR)): int(round(b * SR))].copy())
    for i, (a, b, _label) in enumerate(SEGMENTS):
        if i:
            need = int(GAPS.get(i, 0.08) * SR)
            tone = np.resize(room, (need, 2)).astype(np.float32) * 0.35
            parts.append(tone)
            cursor += need
        clip = clips[i]
        if i and fade_n > 8:
            n = min(fade_n, len(parts[-1]) // 2, len(clip) // 2)
            ramp = np.linspace(0, 1, n, dtype=np.float32)[:, None]
            parts[-1][-n:] *= (1 - ramp)
            clip = clip.copy()
            clip[:n] *= ramp
            parts[-1][-n:] += clip[:n]
            clip = clip[n:]
            cursor -= n
        starts.append(cursor / SR)
        picked = []
        for w in words_raw:
            ws, we = float(w["start"]), float(w["end"])
            if a - 0.02 <= ws and we <= b + 0.04:
                picked.append(w)
        if not picked:
            raise SystemExit(f"no words in segment {i} {_label}")
        for prev, w in zip(picked, picked[1:]):
            gap = float(w["start"]) - float(prev["end"])
            if gap > 0.20:
                raise SystemExit(f"pause {gap:.2f}s inside segment {i} before {w['text']!r}")
        for w in picked:
            ws, we = float(w["start"]), float(w["end"])
            cap_words.append({
                "word": w["text"],
                "start": round(starts[-1] + (ws - a), 3),
                "end": round(starts[-1] + (we - a), 3),
            })
        parts.append(clip)
        cursor += len(clip)
    audio = np.concatenate(parts, axis=0)
    marks = {}
    for name, (seg, src_t) in MARKS.items():
        a = SEGMENTS[seg][0]
        marks[name] = round(starts[seg] + (src_t - a), 3)
    return audio, marks, cap_words


def plan_cuts(words: list[dict], vo_end: float) -> list[float]:
    """J4366: search word-end cuts. First cut 1.20-2.60 s, body holds 2.10-3.48 s, last hold 2.05-3.50 s,
    at most 8 shots (7 plates). The shot holding "five" is body shot 2 (the timeline code graphic), with no cut
    in 7.73-8.97 s so the 500+ YEARS card gets a clean >= 1 s window. Prefers cuts after punctuation."""
    ends = sorted({round(w["end"] + 0.02, 3): (w["word"][-1:] in ".,?!") for w in words}.items())
    five = next(w["end"] for w in words if w["word"] == "five")
    best = None

    def ok_cut(c: float) -> bool:
        return not (7.73 < c < 8.97)

    def walk(cuts: list[float], score: float) -> None:
        nonlocal best
        t = cuts[-1]
        tail = vo_end - t
        if 2.05 <= tail <= 3.50:
            k = sum(1 for c in cuts if c <= five)  # shot index holding "five"
            if k == 3:
                cand = (score - abs(tail - 2.9), list(cuts))
                if best is None or cand[0] > best[0]:
                    best = cand
        if len(cuts) >= 7:
            return
        for c, punct in ends:
            if t + 2.10 <= c <= t + 3.48 and c < vo_end - 2.05 and ok_cut(c):
                walk(cuts + [c], score + (1.0 if punct else 0.0) - 0.3 * abs((c - t) - 2.9))

    for c, punct in ends:
        if 1.55 <= c <= 2.60:  # frame0_diff samples 0-1.5 s
            walk([c], 1.0 if punct else 0.0)
    if best is None:
        raise SystemExit("no legal cut plan")
    return best[1]



def caption_pngs(words: list[dict], total: float) -> list[dict]:
    groups: list[list[dict]] = []
    cur: list[dict] = []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w["word"][-1:] in ".,?!":
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    caps = []
    for i, g in enumerate(groups):
        start = g[0]["start"]
        stop = groups[i + 1][0]["start"] if i + 1 < len(groups) else min(total, g[-1]["end"] + 0.35)
        if stop <= start:
            continue
        text = " ".join(w["word"].strip(",.?!") for w in g).upper()
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        font = fit_font(d, text, 54, int(W * 0.66), 6)
        tb = d.textbbox((0, 0), text, font=font, stroke_width=6)
        box = centred(d, CAP_Y0 - tb[1], text, font, WHITE, 6)
        if box[1] < CAP_Y0 or box[3] > CAP_Y1:
            raise SystemExit(f"caption {text!r} outside y {CAP_Y0}..{CAP_Y1}: {box}")
        p = WORK / f"cap_{i:02d}.png"
        im.save(p)
        caps.append({"text": text, "s": round(start, 3), "e": round(stop, 3), "png": p})
    return caps


def cut_plate(src: Path, ss: float, length: float, dest: Path, vf: str) -> None:
    frames = max(1, round(length * FPS))
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{length + 0.40:.3f}",
         "-i", str(src), "-an", "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
         "-pix_fmt", "yuv420p", "-frames:v", str(frames), str(dest)])


def black_frac(path: Path, t: float = 0.04) -> float:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
        "-vf", "scale=180:320,format=gray", "-f", "rawvideo", "-",
    ])
    pix = np.frombuffer(raw, dtype=np.uint8)
    return float(np.mean(pix[: 180 * 320] < 30))


def frame0_diff(path: Path) -> float:
    frames = []
    for t in (0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5):
        raw = subprocess.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(path), "-frames:v", "1",
            "-vf", "scale=72:128,format=gray", "-f", "rawvideo", "-",
        ])
        frames.append(np.frombuffer(raw, dtype=np.uint8)[: 72 * 128].astype(np.float32).reshape(128, 72))
    y0, y1 = int(128 * 0.28), int(128 * 0.72)
    bands = [f[y0:y1].ravel() for f in frames]
    steps = [float(np.mean(np.abs(a - b)) / 255 * 100) for a, b in zip(bands, bands[1:])]
    return min((steps[i] + steps[i + 1]) / 2 for i in range(len(steps) - 1))


def gray_frames(path: Path, ss: float, length: float) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{length:.3f}", "-i", str(path),
        "-vf", "scale=180:320,format=gray", "-f", "rawvideo", "-",
    ])
    frames = np.frombuffer(raw, dtype=np.uint8).astype(np.float32)
    frames = frames[: frames.size - (frames.size % (320 * 180))]
    return frames.reshape(-1, 320, 180)


def loop_measures(video: Path) -> dict:
    length = dur(video)
    a = gray_frames(video, 0.04, 0.04)[0]
    b = gray_frames(video, max(0.0, length - 0.08), 0.04)[0]
    diff = np.abs(a - b)
    return {
        "whole": round(float(np.mean(diff)), 2),
        "masked": round(float(np.mean(diff[110:240])), 2),
    }


def ebur128_stats(path: Path) -> tuple[float, float]:
    p = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", str(path), "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"],
        capture_output=True, text=True)
    i_lines = [ln for ln in p.stderr.splitlines() if "I:" in ln and "LUFS" in ln]
    tp_lines = [ln for ln in p.stderr.splitlines() if "Peak:" in ln and "dBFS" in ln]
    if not i_lines or not tp_lines:
        raise SystemExit(f"no ebur128 stats from {path}")
    lufs_val = float(i_lines[-1].split("I:")[1].split("LUFS")[0].strip())
    tp_val = float(tp_lines[-1].split("Peak:")[1].split("dBFS")[0].strip())
    return lufs_val, tp_val


def lufs(path: Path) -> float:
    return ebur128_stats(path)[0]


def fit_mix(vo_path: Path, bed_path: Path, sfx_path: Path, total: float, out_wav: Path) -> tuple[float, float]:
    raw_mix = WORK / "mix_raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vo_path), "-i", str(bed_path),
         "-i", str(sfx_path), "-filter_complex",
         "[0:a][1:a][2:a]amix=inputs=3:normalize=0,loudnorm=I=-14.0:TP=-2.2:LRA=11[o]",
         "-map", "[o]", "-ar", str(SR), "-t", f"{total:.3f}", str(raw_mix)])
    lim_lin = 10 ** (-2.0 / 20.0)
    for gain_db in (0.6, 0.8, 1.0, 1.2, 1.4, 1.5, 1.6, 1.8):
        run(["ffmpeg", "-y", "-v", "error", "-i", str(raw_mix),
             "-af", f"volume={gain_db:.2f}dB,aresample=192000,alimiter=limit={lim_lin:.6f}:level=disabled:attack=1:release=50:latency=1,aresample={SR}",
             "-ar", str(SR), "-t", f"{total:.3f}", str(out_wav)])
        probe_aac = WORK / "mix_probe.m4a"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(out_wav),
             "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), str(probe_aac)])
        i_val, tp_val = ebur128_stats(probe_aac)
        print(f"fit_mix probe: gain={gain_db:.2f}dB -> I={i_val:.2f} LUFS, TP={tp_val:.2f} dBTP", flush=True)
        if -14.2 <= i_val <= -13.8 and tp_val <= -1.6:
            return i_val, tp_val
    raise SystemExit(f"could not converge mix to -14.0±0.5 LUFS & TP<=-1.6 dBTP (got {i_val:.2f} LUFS, {tp_val:.2f} dBTP)")


def dark_run(video: Path) -> dict:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(video),
        "-vf", "scale=180:320,format=gray", "-f", "rawvideo", "-",
    ])
    n_pix = 180 * 320
    frames = np.frombuffer(raw, dtype=np.uint8)
    frames = frames[: (frames.size // n_pix) * n_pix].reshape(-1, n_pix)
    dark = np.mean(frames < 20, axis=1) > 0.85
    worst = cur = 0
    hits = []
    for idx, is_d in enumerate(dark):
        if is_d:
            cur += 1
            if cur >= 3:
                hits.append(round(idx / FPS, 3))
            worst = max(worst, cur)
        else:
            cur = 0
    return {"verdict": "PASS" if worst < 3 else "FAIL", "frames": int(len(frames)), "worst_run": int(worst), "hits": hits}


def ocr_every_third(video: Path) -> dict:
    ocr_dir = WORK / "ocr_frames"
    if ocr_dir.exists():
        shutil.rmtree(ocr_dir)
    ocr_dir.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(video),
         "-vf", "fps=10,scale=540:960", str(ocr_dir / "f_%04d.png")])
    bad_pat = re.compile(r"(https?://|www\.|\.com\b|\.org\b|copyright|all rights reserved|youtube|vP1BbqZ_dnM|J4366|\.mp4|\.webm|\.mov|esa\.int)", re.I)
    hits = []
    files = sorted(ocr_dir.glob("f_*.png"))
    for f in files:
        p = subprocess.run(["tesseract", str(f), "stdout", "--psm", "6"], capture_output=True, text=True)
        txt = (p.stdout or "").strip()
        m = bad_pat.search(txt.replace("twanight.org", "twanight"))  # Chief-ruled verbatim ESO credit (J4317 F2)
        if m:
            hits.append({"frame": f.name, "match": m.group(0), "text": txt})
    return {"verdict": "PASS" if not hits else "FAIL", "frames": len(files), "hits": len(hits), "details": hits}




def callout(im: Image.Image, bx: float, by: float) -> Image.Image:
    """029 E1 v03 BETELGEUSE ring + leader + pill (J4327), unchanged geometry."""
    base = im.convert("RGBA")
    d = ImageDraw.Draw(base)
    r = 26
    d.ellipse((bx - r - 2, by - r - 2, bx + r + 2, by + r + 2), outline=(16, 26, 46, 235), width=8)
    d.ellipse((bx - r, by - r, bx + r, by + r), outline=YELLOW, width=5)
    f = ImageFont.truetype(FONT, 52)
    label = "BETELGEUSE"
    tb = d.textbbox((0, 0), label, font=f)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    box_w, box_h = tw + 52, th + 32
    px0 = max(60, int(round(bx - 210 - box_w * 0.55)))
    py0 = int(round(by - 225 - box_h * 0.5))
    px1, py1 = px0 + box_w, py0 + box_h
    lx0, ly0 = px0 + int(box_w * 0.62), py1 + 2
    dx, dy = bx - lx0, by - ly0
    dist = math.hypot(dx, dy)
    lx1, ly1 = bx - dx / max(1.0, dist) * (r + 3), by - dy / max(1.0, dist) * (r + 3)
    d.line((lx0, ly0, lx1, ly1), fill=(16, 26, 46, 235), width=9)
    d.line((lx0, ly0, lx1, ly1), fill=YELLOW, width=5)
    d.rounded_rectangle((px0, py0, px1, py1), radius=16, fill=(14, 22, 38, 225), outline=YELLOW, width=4)
    d.text((px0 + 26 - tb[0], py0 + 16 - tb[1]), label, font=f, fill=YELLOW, stroke_width=2,
           stroke_fill=(12, 20, 36, 255))
    return base.convert("RGB")


def credit_png(dest: Path, text: str) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BOLD, ESO_CREDIT_FONT_PX)
    tb = d.textbbox((ESO_CREDIT_X, ESO_CREDIT_Y), text, font=f, stroke_width=4)
    if tb[1] <= CAP_Y1:
        raise SystemExit(f"credit {text!r} box {tb} overlaps the caption band")
    d.text((ESO_CREDIT_X, ESO_CREDIT_Y), text,
           font=f, fill=(255, 255, 255, 238),
           stroke_width=4, stroke_fill=(12, 20, 36, 238))
    im.save(dest)


def orion_open(dest: Path, secs: float, f0_png: Path, with_label: bool = True) -> None:
    n = max(1, round(secs * FPS))
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", "0", "-t", f"{secs + 0.6:.3f}", "-i", str(ORION),
                                   "-vf", f"fps={FPS},scale=1920:1080:flags=lanczos", "-frames:v", str(n),
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    fb = 1920 * 1080 * 3
    global TRACK0, TRACK1
    if TRACK0 == (0.0, 0.0):
        nfr = len(raw) // fb
        first = np.frombuffer(raw[:fb], np.uint8).reshape(1080, 1920, 3)
        s0 = find_betelgeuse(first, (607.0, 760.0), r=20)
        s1 = s0
        for j in range(1, nfr):  # follow the star frame to frame (a wide search jumps to a neighbour)
            fr_j = np.frombuffer(raw[j * fb:(j + 1) * fb], np.uint8).reshape(1080, 1920, 3)
            s1 = find_betelgeuse(fr_j, s1, r=12)
        TRACK0, TRACK1 = to_out(s0), to_out(s1)
        print("betelgeuse src", s0, s1, "out", TRACK0, TRACK1, flush=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                          "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)
    for i in range(n):
        chunk = raw[i * fb:(i + 1) * fb]
        if len(chunk) < fb:
            chunk = raw[-fb:]
        im = Image.frombytes("RGB", (1920, 1080), chunk)
        u = i / max(1, n - 1)
        crop = im.transform((W, H), Image.Transform.EXTENT, ORION_CROP,
                            resample=Image.Resampling.BICUBIC)
        arr = np.asarray(crop, dtype=np.float32)
        floor = np.array([28.0, 38.0, 58.0], dtype=np.float32)
        arr = arr + np.clip(floor - arr, 0, None) * 0.55
        fr = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        fr = ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(fr).enhance(1.28)).enhance(1.16)).enhance(1.10)
        if with_label:
            bx = TRACK0[0] + (TRACK1[0] - TRACK0[0]) * u
            by = TRACK0[1] + (TRACK1[1] - TRACK0[1]) * u
            fr = callout(fr, bx, by)
        if i == 0:
            fr.save(f0_png)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("orion open encode failed")


def eso_open(dest: Path, secs: float, f0_png: Path) -> float:
    """J4373 F2: eased push-in on eso0927e.tif toward Betelgeuse (0.53x -> 0.87x, always a downscale).
    Returns the true peak upscale of the shot from the smallest crop actually used."""
    n = max(1, round(secs * FPS))
    src = eso_graded()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                          "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)
    min_w, min_h = 1e9, 1e9
    for i in range(n):
        u = i / max(1, round(HOOK_END * FPS) - 1)
        u = min(1.0, u)
        ra = 0.10  # J4369: 0.2 s quadratic ramp-in so frame 1 ~ frame 0 (the loop seam lands on frame 0)
        u = (u * u / (2 * ra) if u < ra else u - ra / 2) / (1 - ra / 2)
        e = 1 - (1 - u) ** 1.6
        z = 1 + (OPEN_ZOOM - 1) * e
        box = open_box(z)
        min_w, min_h = min(min_w, box[2] - box[0]), min(min_h, box[3] - box[1])
        fr = src.transform((W, H), Image.Transform.EXTENT, box, resample=Image.Resampling.BICUBIC)
        if i == 0:
            fr.save(f0_png)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("eso open encode failed")
    return round(max(W / min_w, H / min_h), 2)


COVER_H = 4500.0   # 9:16 crop of the tif (2531x4500 -> 0.43x), star in the 16:9 band
COVER_FY = 0.405


def make_cover(dest: Path) -> float:
    """J4373 F3: one full-bleed, aspect-correct crop of the warm-graded eso0927e.tif. No paste, no stretched backdrop.
    Betelgeuse and WHEN WILL IT / EXPLODE? both inside y 656..1264. Returns the crop's peak upscale."""
    src = eso_graded()
    h = COVER_H
    w = h * 9 / 16
    x0, y0 = STAR[0] - w / 2, STAR[1] - h * COVER_FY
    y0 = min(max(0.0, y0), src.height - h)
    box = (x0, y0, x0 + w, y0 + h)
    if box[0] < 0 or box[2] > src.width:
        raise SystemExit(f"cover crop outside the plate: {box}")
    bg = src.transform((W, H), Image.Transform.EXTENT, box, resample=Image.Resampling.BICUBIC)
    star_y = (STAR[1] - y0) * H / h
    d = ImageDraw.Draw(bg)
    f = ImageFont.truetype(FONT, 104)
    y = star_y + 150
    top = star_y - 120
    for text, col in (("WHEN WILL IT", WHITE), ("EXPLODE?", YELLOW)):
        tb = d.textbbox((0, 0), text, font=f, stroke_width=8)
        x = (W - (tb[2] - tb[0])) // 2 - tb[0]
        d.text((x, y - tb[1]), text, font=f, fill=col, stroke_width=8, stroke_fill=(12, 20, 36))
        y += (tb[3] - tb[1]) + 10
    print("cover star y", round(star_y), "star top", round(top), "text bottom", y, flush=True)
    if top < 656 or y > 1264:
        raise SystemExit(f"cover outside 656..1264: {top}..{y}")
    bg.save(dest, quality=92)
    return round(max(W / w, H / h), 2)


def push_still(src: Path, length: float, dest: Path, spec: tuple) -> None:
    """J4369: sub-pixel push on a still (PIL bicubic per frame); zoompan rounds to whole pixels and jitters."""
    box_fn, z0, dz = spec
    im = Image.open(src).convert("RGB")
    bx0, by0, bx1, by1 = box_fn(*im.size)
    cx, cy, bw, bh = (bx0 + bx1) / 2, (by0 + by1) / 2, bx1 - bx0, by1 - by0
    n = max(1, round(length * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                          "-pix_fmt", "yuv420p", "-frames:v", str(n), str(dest)], stdin=subprocess.PIPE)
    for i in range(n):
        z = z0 + dz * i
        w, h = bw / z, bh / z
        fr = im.transform((W, H), Image.Transform.EXTENT, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2),
                          resample=Image.Resampling.BICUBIC)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit(f"push encode failed: {src.name}")


def _full916(iw: int, ih: int, k: float = 1.0) -> tuple:
    w, h = ih * 9 / 16 * k, ih * k
    return ((iw - w) / 2, (ih - h) / 2, (iw + w) / 2, (ih + h) / 2)


DOME_PUSH = (lambda iw, ih: _full916(iw, ih), 1.0, 0.0010)
MASS4_PUSH = (lambda iw, ih: (2840, 60, 2840 + 489, 60 + 870), 1.0, 0.0014)
CRAB_TIGHT_PUSH = (lambda iw, ih: _full916(iw, ih, 0.70), 1.0, 0.0018)
SPHERE_PUSH = (lambda iw, ih: (353, 271, 353 + 158, 271 + 280), 1.0, 0.0012)  # tight on the star disc
CASA_PUSH = (lambda iw, ih: _full916(iw, ih, 0.85), 1.0, 0.0015)
CRAB_WIDE_PUSH = (lambda iw, ih: _full916(iw, ih, 0.72), 1.12, -0.0011)  # J4369 V7: framed on the nebula, no dark edge rows


WESTERLUND_PUSH = (lambda iw, ih: (4075, 700, 4075 + 2250, 700 + 4000), 1.0, 0.0014)  # J4373 F2: on the cluster


def push_peak(src: Path, length: float, spec: tuple) -> float:
    box_fn, z0, dz = spec
    with Image.open(src) as im:
        bx0, by0, bx1, by1 = box_fn(*im.size)
    n = max(1, round(length * FPS))
    zmax = max(z0, z0 + dz * (n - 1))
    return round(max(W / ((bx1 - bx0) / zmax), H / ((by1 - by0) / zmax)), 2)


def video_peak(src: Path) -> float:
    w, h = (int(v) for v in subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
         "-of", "csv=p=0", str(src)], text=True).strip().split(","))
    return round(max(W / (h * 9 / 16), H / h), 2)  # CROP_9: full-height 9:16 crop


PLATES = [
    (0.0, DOME, "Gemini Observatory dome (still), slow push-in", 1.0, DOME_PUSH, None),
    (0.0, LASILLA_MW, "ESO La Silla Milky Way time-lapse", 1.78, CROP_9, ESO_MW),
    (0.0, WESTERLUND, "Hubble Westerlund 2 massive star cluster, slow push-in", 1.0, WESTERLUND_PUSH, None),
    (0.0, CRAB, "Hubble Crab Nebula supernova remnant, tight push-in", 1.0, CRAB_TIGHT_PUSH, None),
    (0.0, CASA, "Cassiopeia A supernova remnant (NASA Great Observatories), slow push-in", 1.0, CASA_PUSH, None),
    (12.0, LASILLA_MW, "ESO La Silla Milky Way time-lapse, later", 1.78, CROP_9, ESO_MW),
    (0.0, CRAB, "Hubble Crab Nebula supernova remnant, wide pull-back", 1.0, CRAB_WIDE_PUSH, None),
]
STILLS = {JWST, DOME, MASS, CRAB, DUST, SPHERE, CASA, WESTERLUND}


def cut_still(src: Path, length: float, dest: Path, vf) -> None:
    if isinstance(vf, tuple):
        push_still(src, length, dest, vf)
        return
    frames = max(1, round(length * FPS))
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS), "-t", f"{length + 0.4:.3f}",
         "-i", str(src), "-an", "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
         "-pix_fmt", "yuv420p", "-frames:v", str(frames), str(dest)])


def two_rows(dest: Path, top: str, bottom: str, y_frac: float = 0.05, size: int = 108) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = fit_font(d, max(top, bottom, key=len), size, int(W * 0.90), 8)
    y = int(H * y_frac)
    y = centred(d, y, top, font, WHITE, 8)[3] + 8
    centred(d, y, bottom, font, YELLOW, 8)
    im.save(dest)


def title_png(dest: Path) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rows = ["Is Betelgeuse About to Explode?", "(We'd See It in the Daytime Sky)"]
    font = fit_font(d, rows[1], 52, int(W * 0.88), 5)
    gap = d.textbbox((0, 0), "Hg", font=font)[3] + 8
    y = BAND_Y0 + (BAND_H - gap * len(rows)) // 2
    for row in rows:
        box = centred(d, y, row, font, WHITE, 5)
        if box[1] < BAND_Y0 or box[3] > BAND_Y0 + BAND_H:
            raise SystemExit(f"title outside the 16:9 band: {row} {box}")
        y += gap
    if " ".join(rows) != LONG_TITLE:
        raise SystemExit("on-screen title is not the exact long title")
    im.save(dest)


def card_frames(dest: Path, card_in: float, card_out: float) -> int:
    dest.mkdir(parents=True, exist_ok=True)
    n = round((card_out - card_in) * FPS)
    probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    font = fit_font(probe, "500+", 120, int(W * 0.55), 6)
    text_h = probe.textbbox((0, 0), "Hg", font=font)[3]
    for i in range(n):
        t = card_in + i / FPS
        a = min(1.0, (t - card_in) / 0.30, (card_out - t) / 0.30)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        alpha = int(255 * max(0.0, a))
        y = BAND_Y0 + (BAND_H - (text_h * 2 + 16)) // 2
        box = centred(d, y, "500+", font, YELLOW, 6)  # J4369 V4: opaque, then whole-layer alpha (J4367)
        box2 = centred(d, box[3] + 8, "YEARS", font, WHITE, 6)
        arr = np.array(im)
        arr[..., 3] = (arr[..., 3].astype(np.float32) * (alpha / 255.0)).astype(np.uint8)
        im = Image.fromarray(arr, "RGBA")
        if box[1] < BAND_Y0 or box2[3] > BAND_Y0 + BAND_H:
            raise SystemExit(f"card outside the 16:9 band: {box} {box2}")
        im.save(dest / f"card_{i:04d}.png")
    return n


def check_words(marks: dict, cap_words: list[dict], total: float, cuts: list[float]) -> None:
    spoken = " ".join(w["word"] for w in cap_words)
    low = spoken.lower()
    for need in ("the light from betelgeuse takes centuries to reach us", "five hundred years ago",
                 "when will it happen", "hundred thousand years left", "not in our lifetimes, almost certainly."):
        if need not in low:
            raise SystemExit(f"locked line missing: {need}")
    if "that is the answer" in low:
        raise SystemExit("dropped aside leaked in")
    if marks["The"] > 0.15:
        raise SystemExit(f"first word at {marks['The']}s")
    if marks["Betelgeuse"] > 1.15:
        raise SystemExit(f"Betelgeuse at {marks['Betelgeuse']}s")
    if cuts[0] > 2.60:
        raise SystemExit(f"first cut {cuts[0]}s")
    if marks["lifetimes"] < 0.70 * total:
        raise SystemExit(f"payoff at {marks['lifetimes']}s is before 70%")
    if not (22.0 <= total <= 27.0):
        raise SystemExit(f"runtime {total}s outside 22-27")
    for prev, w in zip(cap_words, cap_words[1:]):
        if w["start"] - prev["end"] > 0.40:
            raise SystemExit(f"pause before {w['word']}")
    print("spoken", spoken, flush=True)


def publish() -> None:
    manifest_files = [
        f"{STEM}.mp4",
        f"{STEM}_PHONE.mp4",
        f"{STEM}_2fps.jpg",
        f"{STEM}_PHONE.jpg",
        f"{STEM}_open.jpg",
        f"{STEM}_open_sheet.jpg",
        f"{STEM}_meta.json",
        f"{STEM}_gate.txt",
        f"{STEM}_sfx.txt",
        f"{STEM}_music.txt",
        f"{STEM}_dark.txt",
        f"{STEM}_ocr.txt",
        f"{STEM}_cover.jpg",
        f"{STEM}_cover_preview.jpg",
        f"{STEM}_cover_score.txt",
        "stems/stem_vo.wav",
        "stems/stem_sfx.wav",
        "stems/stem_bed.wav",
        "_assemble_029_when_explode_100k_v03.py",
        "cuts_v03.json",
        "pool_v03.json",
        "polish_gate_v03.json",
        "polish_gate_v03.txt",
        "picture_qa_v03.txt",
    ]
    # J4369 V7: the script copy lands before the manifest, so the manifest hashes the script that ran.
    shutil.copy2(Path(__file__), OUT / "_assemble_029_when_explode_100k_v03.py")
    entries = {}
    for name in manifest_files:
        p = OUT / name
        if p.exists():
            entries[name] = {"sha256": sha256(p), "bytes": p.stat().st_size}
    manifest = {
        "job": "J4373",
        "film": "029",
        "short": SHORT_SLUG,
        "stem": STEM,
        "video_id": VIDEO_ID,
        "files": entries,
    }
    (OUT / "sha256_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    manifest_files.append("sha256_manifest.json")

    # J4366: master + pack to the film's NAS working folder (new folder, no earlier version to overwrite).
    for tgt in [NAS_WORK]:
        tgt.mkdir(parents=True, exist_ok=True)
        pack = tgt / f"{STEM}_pack"
        for name in manifest_files:
            src = OUT / name
            dst = (tgt if name.startswith(STEM) else pack) / name
            if src.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                if sha256(dst) != sha256(src):
                    raise SystemExit(f"sha256 mismatch after copy: {dst}")
        pqa_src = OUT / "picture_qa_v03"
        if pqa_src.exists():
            pqa_dst = pack / "picture_qa_v03"
            pqa_dst.mkdir(parents=True, exist_ok=True)
            for item in pqa_src.iterdir():
                if item.is_file():
                    shutil.copy2(item, pqa_dst / item.name)
    print("published to NAS working folder", flush=True)


def main() -> None:
    for p in (VO_WAV, WORDS, BED, ESO_TIF, WESTERLUND, CRAB, CASA, DOME, LASILLA_MW, V01_STEMS / "stem_vo.wav"):
        if not p.exists():
            raise SystemExit(f"missing {p}")
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    words_raw = json.loads(WORDS.read_text())
    src = read_wav(VO_WAV)
    audio, marks, cap_words = build_vo(src, words_raw)
    vo_end = round(len(audio) / SR, 3)
    total = round(vo_end + LOOP, 3)
    cuts = plan_cuts(cap_words, vo_end)
    print("marks", json.dumps(marks), "vo_end", vo_end, "total", total, flush=True)
    bounds = [0.0, *cuts, vo_end]
    holds = [round(b - a, 3) for a, b in zip(bounds, bounds[1:])]
    print("cuts", cuts, "holds", holds, flush=True)
    check_words(marks, cap_words, total, cuts)
    # F3: the card lives inside one shot (the G1 graphic), clear of both cuts, the 9-14 s title,
    # and of the caption that says EVERY SECOND.
    k = max(i for i in range(len(bounds) - 1) if bounds[i] <= marks["five"])
    shot_in, shot_out = bounds[k], bounds[k + 1]
    # The card says what is spoken while it shows: "500+ YEARS" over "more than five hundred years ago".
    card_in = round(max(shot_in + 0.12, marks["five"] - 0.20), 3)
    card_out = round(min(shot_out - 0.12, TITLE_IN - 0.15, 8.85), 3)
    if card_in < HOOK_END + 0.2 or card_out > TITLE_IN - 0.15:
        raise SystemExit(f"teach card {card_in}-{card_out} hits the hook or the 9-14 s title")
    if card_out - card_in < 1.0:
        raise SystemExit(f"teach card only {card_out - card_in:.2f}s in shot {shot_in}-{shot_out}")
    print("card", card_in, card_out, flush=True)
    if "--vo-only" in sys.argv:
        print("vo-only ok", flush=True)
        return

    tail = np.zeros((int(round(LOOP * SR)), 2), np.float32)
    write_wav(WORK / "stem_vo.wav", np.concatenate([audio, tail], axis=0))
    spoken = " ".join(w["word"] for w in cap_words)

    body_n = len(holds) - 1
    if body_n > len(PLATES):
        raise SystemExit(f"{body_n} body shots and only {len(PLATES)} plates")
    chosen = list(PLATES[:body_n])
    for i in range(1, body_n):
        if chosen[i][1] == chosen[i - 1][1]:
            raise SystemExit(f"back-to-back plates at body shot {i}: {chosen[i][1].name}")

    print("cutting frame 0", flush=True)
    f0_ss, f0_src, f0_title = 0.0, ESO_TIF, "ESO/Digitized Sky Survey 2 wide field of Betelgeuse, warm grade, eased push-in"
    f0_up = eso_open(WORK / "s00.mp4", holds[0], WORK / "frame0.png")
    shutil.copy2(WORK / "frame0.png", WORK / "cover_plate.png")
    blk = black_frac(WORK / "s00.mp4")
    motion = frame0_diff(WORK / "s00.mp4")
    print(f"frame0 black {blk:.3f} diff {motion:.2f}", flush=True)
    if blk > 0.28:
        raise SystemExit(f"frame 0 is {blk:.0%} black")
    if motion < 1.50:
        raise SystemExit(f"frame 0 diff {motion:.2f} under 1.50")

    rows = [{
        "row": "s01_eso_open",
        "timeline_in": 0.0, "timeline_out": holds[0],
        "source": f0_src.name, "upscale": f0_up, "video": True,
        "framing": {"offset": f0_ss},
    }]
    lines = ["file 's00.mp4'"]
    credit_spans = [(0.0, round(holds[0], 3), ESO_DSS2)]  # J4373: ESO credit on the ESO opener
    for i, (ss, source, _title, up, vf, cred) in enumerate(chosen):
        length = holds[i + 1]
        t0 = bounds[i + 1]
        print(f"cutting s{i+2:02d} {source.name} @{ss} {length}s", flush=True)
        dest = WORK / f"s{i+1:02d}.mp4"
        if source in STILLS:
            cut_still(source, length, dest, vf)
            up = push_peak(source, length, vf)
        else:
            up = video_peak(source)
        if source in STILLS:
            pass
        else:
            cut_plate(source, ss, length, dest, vf)
        if cred:
            credit_spans.append((round(t0, 3), round(t0 + length, 3), cred))
        b = black_frac(dest)
        print(f"  black {b:.3f}", flush=True)
        if b > 0.30:
            raise SystemExit(f"{source.name} @{ss} is {b:.0%} black")
        lines.append(f"file 's{i+1:02d}.mp4'")
        rows.append({
            "row": f"s{i+2:02d}_{source.stem}",
            "timeline_in": round(t0, 3), "timeline_out": round(t0 + length, 3),
            "source": source.name, "upscale": up,
            "video": source not in STILLS,
            "framing": ({} if source in STILLS else {"offset": ss}),
        })

    print("cutting loop", flush=True)
    # J4369: reverse the opener push-in, then hold frame 0 for the last 0.2 s so the seam lands on frame 0.
    run(["ffmpeg", "-y", "-v", "error", "-t", f"{LOOP - 0.2:.3f}", "-i", str(WORK / "s00.mp4"),
         "-vf", "reverse,tpad=stop_mode=clone:stop_duration=0.4,fps=30,format=yuv420p", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
         "-frames:v", str(round(LOOP * FPS)), str(WORK / "s_loop.mp4")])
    lines.append("file 's_loop.mp4'")
    credit_spans.append((round(vo_end, 3), round(total + 0.5, 3), ESO_DSS2))
    max_up = max(r["upscale"] for r in rows)
    print("upscales", {r["row"]: r["upscale"] for r in rows}, "max", max_up, flush=True)
    if max_up > 2.35:
        raise SystemExit(f"peak upscale {max_up} over 2.35")
    rows.append({
        "row": "s_loop", "timeline_in": round(vo_end, 3), "timeline_out": total,
        "source": "loop_eso_open.mp4", "upscale": f0_up, "video": True,
        "framing": {"offset": f0_ss},
    })
    (WORK / "list.txt").write_text("\n".join(lines) + "\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(WORK / "list.txt"),
         "-c", "copy", str(WORK / "picture.mp4")])

    two_rows(WORK / "hook.png", "WHEN WILL IT", "EXPLODE?")
    title_png(WORK / "title.png")
    print("card frames", card_in, card_out, flush=True)
    card_frames(WORK / "card", card_in, card_out)
    caps = caption_pngs(cap_words, vo_end)
    title_out = TITLE_OUT

    vo_path = WORK / "stem_vo.wav"
    vo_i = lufs(vo_path)
    bed_raw = WORK / "stem_bed_raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", str(BED),
         "-t", f"{total:.3f}", "-ac", "2", "-ar", str(SR), str(bed_raw)])
    bed_gain = (vo_i - 20.0) - lufs(bed_raw)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(bed_raw),
         "-af", f"volume={bed_gain:.2f}dB,afade=t=in:st=0:d=0.20,afade=t=out:st={max(0.1, total - 0.55):.3f}:d=0.45",
         str(WORK / "stem_bed.wav")])
    whoosh = KIT / "sfx_owb_whoosh_soft_v01.wav"
    tick = KIT / "sfx_owb_tick_ui_v01.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(whoosh), "-i", str(tick), "-i", str(tick),
         "-filter_complex",
         f"[0:a]aresample={SR},aformat=channel_layouts=stereo,adelay=0|0[w];"
         f"[1:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(card_in * 1000)}|{int(card_in * 1000)}[c];"
         f"[2:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(TITLE_IN * 1000)}|{int(TITLE_IN * 1000)}[t];"
         f"[w][c][t]amix=inputs=3:normalize=0,apad=whole_dur={total:.3f}[o]",
         "-map", "[o]", "-t", f"{total:.3f}", str(WORK / "stem_sfx_raw.wav")])
    sfx_gain = (vo_i - 18.0) - lufs(WORK / "stem_sfx_raw.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(WORK / "stem_sfx_raw.wav"),
         "-af", f"volume={sfx_gain:.2f}dB", str(WORK / "stem_sfx.wav")])
    # J4369: AUDIO PASS (J4366) — the v01 stems verbatim, byte for byte.
    for nm in ("stem_vo.wav", "stem_bed.wav", "stem_sfx.wav"):
        shutil.copy2(V01_STEMS / nm, WORK / nm)
    if sha256(WORK / "stem_vo.wav") != V01_VO_SHA:
        raise SystemExit("v01 stem_vo.wav sha256 mismatch")
    fit_mix(vo_path, WORK / "stem_bed.wav", WORK / "stem_sfx.wav", total, WORK / "mix.wav")

    final = OUT / f"{STEM}.mp4"
    ff_in = ["-i", str(WORK / "picture.mp4"),
             "-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(WORK / "hook.png"),
             "-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(WORK / "title.png"),
             "-framerate", str(FPS), "-i", str(WORK / "card" / "card_%04d.png"),
             "-i", str(WORK / "mix.wav")]
    cred_pngs = {}
    for _a, _b, ctext in credit_spans:
        if ctext not in cred_pngs:
            cp = WORK / f"credit_{len(cred_pngs)}.png"
            credit_png(cp, ctext)
            cred_pngs[ctext] = (cp, 5 + len(cred_pngs))
            ff_in += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(cp)]
    base = 5 + len(cred_pngs)
    for c in caps:
        ff_in += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(c["png"])]
    fc = [
        f"[1:v]format=rgba,fade=t=out:st={HOOK_END - 0.20:.2f}:d=0.20:alpha=1[hk]",
        f"[0:v][hk]overlay=0:0:enable='lt(t,{HOOK_END})'[v1]",
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN}:d=0.20:alpha=1,fade=t=out:st={title_out - 0.20:.2f}:d=0.20:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{title_out})'[v2]",
        f"[3:v]setpts=PTS-STARTPTS+{card_in}/TB,format=rgba[cd]",
        f"[v2][cd]overlay=0:0:enable='gte(t,{card_in})*lt(t,{card_out})':eof_action=pass[v3]",
    ]
    last = "v3"
    for j, (ca, cb, ctext) in enumerate(credit_spans):
        fc.append(f"[{last}][{cred_pngs[ctext][1]}:v]overlay=0:0:enable='gte(t,{ca})*lt(t,{cb})'[k{j}]")
        last = f"k{j}"
    for i, c in enumerate(caps):
        fc.append(f"[{last}][{base + i}:v]overlay=0:0:enable='gte(t,{c['s']})*lt(t,{c['e']})'[c{i}]")
        last = f"c{i}"
    fc.append(f"[{last}]setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv,format=yuv420p[v]")
    print("encoding", flush=True)
    run(["ffmpeg", "-y", "-v", "error", *ff_in, "-filter_complex", ";".join(fc),
         "-map", "[v]", "-map", "4:a", *shorts_encode_args(fps=FPS),
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
         "-t", f"{total:.3f}", "-movflags", "+faststart", str(final)])

    final_lufs, final_tp = ebur128_stats(final)
    print(f"final AAC ebur128: I={final_lufs:.2f} LUFS, TP={final_tp:.2f} dBTP", flush=True)
    if not (-14.5 <= final_lufs <= -13.5) or final_tp > -1.6:
        raise SystemExit(f"final AAC audio out of c59 spec: {final_lufs:.2f} LUFS, {final_tp:.2f} dBTP")

    phone_mp4 = OUT / f"{STEM}_PHONE.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
         "-vf", "scale=720:1280:flags=lanczos,setsar=1,fps=30,format=yuv420p",
         "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-c:a", "copy",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
         "-movflags", "+faststart", str(phone_mp4)])

    loop = loop_measures(final)
    print("loop_diff", loop, flush=True)
    if loop["masked"] > 15:
        raise SystemExit(f"text-masked loop_diff {loop['masked']} over 15")

    d_res = dark_run(final)
    (OUT / f"{STEM}_dark.txt").write_text(json.dumps(d_res, indent=2) + "\n")
    print("dark_run", d_res, flush=True)
    if d_res["verdict"] != "PASS":
        raise SystemExit(f"dark_run failed: {d_res}")

    o_res = ocr_every_third(final)
    (OUT / f"{STEM}_ocr.txt").write_text(json.dumps(o_res, indent=2) + "\n")
    print("ocr", {k: v for k, v in o_res.items() if k != "details"}, flush=True)
    if o_res["verdict"] != "PASS":
        raise SystemExit(f"ocr failed: {o_res}")

    run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
         "-vf", "fps=2,scale=180:320,tile=8x4", "-frames:v", "1", str(OUT / f"{STEM}_2fps.jpg")])
    run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
         "-vf", "fps=1,scale=135:240,tile=6x4", "-frames:v", "1", str(OUT / f"{STEM}_PHONE.jpg")])
    run(["ffmpeg", "-y", "-v", "error", "-ss", "0.04", "-i", str(final), "-frames:v", "1",
         str(OUT / f"{STEM}_open.jpg")])
    run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
         "-vf", "select='eq(n,0)+eq(n,7)+eq(n,30)+eq(n,60)+eq(n,90)',scale=270:480,tile=5x1",
         "-frames:v", "1", str(OUT / f"{STEM}_open_sheet.jpg")])

    cuts_path = OUT / "cuts_v03.json"
    pool_path = OUT / "pool_v03.json"
    cuts_path.write_text(json.dumps(rows, indent=2) + "\n")
    pool = [
        {"file_id": f0_src.name, "title": f0_title},
        {"file_id": "loop_eso_open.mp4", "title": "Loop back to the ESO Betelgeuse opener"},
    ]
    seen = {f0_src.name, "loop_eso_open.mp4"}
    for _ss, source, title, _up, _vf, _cr in chosen:
        name = source.name
        if name in seen:
            continue
        seen.add(name)
        pool.append({"file_id": name, "title": title})
    pool_path.write_text(json.dumps(pool, indent=2) + "\n")

    meta = {
        "job": "J4373",
        "version": "v03",
        "air": AIR,
        "youtube_id": VIDEO_ID,
        "related": LONG_ID,
        "planned_title": SHORT_TITLE,
        "file": str(NAS_WORK / final.name),
        "phone_file": str(NAS_WORK / phone_mp4.name),
        "archive_dir": "/Volumes/data/mac-mini-archive/youtube-staging/029/lift_when_explode_100k_v03",
        "sha256": sha256(final),
        "phone_sha256": sha256(phone_mp4),
        "duration_s": round(dur(final), 3),
        "spoken": spoken,
        "spend": "none",
        "orbit": "none on screen",
        "bed": BED.name,
        "brief": {
            "frame_0": "ESO/Digitized Sky Survey 2 wide field of Betelgeuse (eso0927e.tif), warm grade, eased push-in 0.53x->0.87x; hook WHEN WILL IT / EXPLODE?.",
            "frame_0_black": round(blk, 3),
            "frame_0_diff": round(motion, 2),
            "first_word_s": marks["The"],
            "subject_betelgeuse_s": marks["Betelgeuse"],
            "surprise_s": marks["five"],
            "first_cut_s": cuts[0],
            "last_word_to_loop_s": LOOP,
            "meta_promise": False,
            "payoff_number_s": marks["lifetimes"],
            "payoff_vs_70pct": round(0.70 * total, 2),
            "loop_diff_whole": loop["whole"],
            "loop_diff_masked": loop["masked"],
            "loop_diff": loop["masked"],
            "lufs": final_lufs,
            "true_peak_dbtp": final_tp,
            "runtime_s": total,
            "longest_plate_s": round(max(holds), 3),
            "dark_run": d_res["verdict"],
            "ocr": o_res["verdict"],
            "loop_sentence": "Not in our lifetimes, almost certainly. The light from Betelgeuse takes centuries to reach us.",
        },
        "long_title_on_screen": {
            "title": LONG_TITLE,
            "from_s": TITLE_IN, "to_s": round(title_out, 3),
        },
        "long_in_description": {"title": LONG_TITLE, "id": LONG_ID},
        "hook": "WHEN WILL IT / EXPLODE? (yellow EXPLODE?), 0-2.0 s",
        "teach_card": f"500+ / YEARS (spoken: more than five hundred years ago), inside the 16:9 band, {card_in}-{card_out} s",
    }
    (OUT / f"{STEM}_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta["brief"], indent=2), flush=True)

    gate = subprocess.run(
        [sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py"),
         "check", str(final), "--air-date", AIR, "--id", VIDEO_ID,
         "--sheet-dir", str(OUT), "--vo", str(vo_path), "--meta", str(OUT / f"{STEM}_meta.json")],
        capture_output=True, text=True)
    (OUT / f"{STEM}_gate.txt").write_text(gate.stdout + gate.stderr)
    print(gate.stdout[-2500:], gate.stderr[-400:], flush=True)

    sfx = subprocess.run(
        [sys.executable, str(REPO / "scripts/sfx_kit.py"), "level",
         "--vo", str(vo_path), "--sfx", str(WORK / "stem_sfx.wav"),
         "--bed", str(WORK / "stem_bed.wav"), "--minutes", f"{total / 60:.3f}"],
        capture_output=True, text=True)
    (OUT / f"{STEM}_sfx.txt").write_text(sfx.stdout + sfx.stderr)
    music = subprocess.run(
        [sys.executable, str(REPO / "scripts/music_gate.py"), str(FILM),
         "--bed", str(BED), "--video", str(final)],
        capture_output=True, text=True)
    (OUT / f"{STEM}_music.txt").write_text(music.stdout + music.stderr)
    polish = subprocess.run(
        [sys.executable, str(REPO / "scripts/polish_gate.py"), str(final),
         "--cuts", str(cuts_path), "--out", str(OUT / "polish_gate_v03.json")],
        capture_output=True, text=True)
    (OUT / "polish_gate_v03.txt").write_text(polish.stdout + polish.stderr)
    pqa = subprocess.run(
        [sys.executable, str(REPO / "scripts/picture_qa.py"), str(final),
         "--cuts", str(cuts_path), "--pool", str(pool_path),
         "--out-dir", str(OUT / "picture_qa_v03")],
        capture_output=True, text=True)
    (OUT / "picture_qa_v03.txt").write_text(pqa.stdout + pqa.stderr)
    print("gate", gate.returncode, "sfx", sfx.returncode, "music", music.returncode,
          "polish", polish.returncode, "picture_qa", pqa.returncode, flush=True)
    print((sfx.stdout or sfx.stderr or "")[-500:], flush=True)
    print((music.stdout or music.stderr or "")[-700:], flush=True)
    print((polish.stdout or polish.stderr or "")[-500:], flush=True)
    print((pqa.stdout or pqa.stderr or "")[-900:], flush=True)
    # F6: stems in the pack, custom cover scored.
    (OUT / "stems").mkdir(exist_ok=True)
    for st in ("stem_vo.wav", "stem_sfx.wav", "stem_bed.wav"):
        shutil.copy2(WORK / st, OUT / "stems" / st)
    cover = OUT / f"{STEM}_cover.jpg"
    # J4373 F3: one full-bleed crop of eso0927e.tif, no paste.
    cover_up = make_cover(cover)
    print("cover upscale", cover_up, flush=True)
    if cover_up > 2.0:
        raise SystemExit(f"cover upscale {cover_up}")
    cov = subprocess.run(
        [sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"), "short", str(cover),
         "--out", str(OUT / f"{STEM}_cover_preview.jpg"), "--score"], capture_output=True, text=True)
    (OUT / f"{STEM}_cover_score.txt").write_text(cov.stdout + cov.stderr)
    print("cover", cov.returncode, cov.stdout[-600:], flush=True)
    publish()
    if not all(r.returncode == 0 for r in (gate, sfx, music, polish, pqa)):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
