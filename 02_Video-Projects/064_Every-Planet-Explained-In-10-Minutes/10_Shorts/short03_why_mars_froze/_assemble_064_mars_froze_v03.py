#!/usr/bin/env python3
"""J4367 — OWB 064 backlog Short 3 v03 ("Why Did Mars Freeze?"): J4351 Chief V6 fix (uniform bt709 tags on every
segment + re-encoded picture.mp4 instead of concat -c copy, so the overlay graph never re-inits at 11.5 s) and
LONG_ID 7WOH8YGkPgU. v02 notes follow. J4351 — OWB 064 backlog Short 3 v02, fixing J4350 Acting Chief V1-V5: £0 lift from locked
064 VO (question + magnetic-field sentence + thin-atmosphere sentence),
locked 064 music bed, 064 house SFX kit, and locked 064 NASA Mars assets + native 9:16 code graphics.
Never uploads; posts cut, contact sheet and gate output on #99 and parks for Chief Short PASS.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

Image.MAX_IMAGE_PIXELS = None

HERE = Path(__file__).resolve().parent
WT = HERE.parents[3]
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
NAS_LIVE = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects")
NAS_ARCH = Path("/Volumes/data/mac-mini-archive/2026-11-05/YouTube/orbit-with-ben/02_Video-Projects")
FILM_NAS = NAS_LIVE / "064_Every-Planet-Explained-In-10-Minutes"

sys.path.insert(0, str(REPO / "04_Audio/tools"))
from orbit_cfr_delivery import shorts_encode_args  # noqa: E402

VO_WAV = FILM_NAS / "02_Voiceover/every_planet_explained_vo_v01.wav"
STT_JSON = FILM_NAS / "02_Voiceover/stt/every_planet_explained_vo_v01/stt_raw.json"
BED = FILM_NAS / "05_Music/every_planet_score_bed_v01.mp3"
KIT = FILM_NAS / "06_Sound-Effects/kit_v01"

# Existing NASA Mars assets already in 064's locked pool (pool_064_j3023_v02.json)
MSL_VID = NAS_ARCH / "025_Could-A-Robot-Survive-On-Mars/07_Edit-Project/nasa_pool_v01/gale_desert/JPL-20200303-MSLf-0001.mp4"
PIA24542 = NAS_LIVE / "025_Could-A-Robot-Survive-On-Mars/07_Edit-Project/nasa_pool_v01/ingenuity/PIA24542_full.jpg"
PIA00300 = FILM_NAS / "03_Reference-Material/harvest_J3022_v01/PIA00300.jpg"
PIA19803 = FILM_NAS / "03_Reference-Material/harvest_J3022_v01/PIA19803.jpg"
PIA19400 = NAS_LIVE / "025_Could-A-Robot-Survive-On-Mars/07_Edit-Project/nasa_pool_v01/dusk_plain/PIA19400.jpg"

OUT = HERE / "06_Final-Exports"
WORK = Path(os.environ.get("STUDIO_SCRATCH", "/Volumes/MiniWork/scratch")) / "j4367_064_mars_froze_v03"
STEM = "064_short03_why_mars_froze_v03"
SHORT_SLUG = "short03_why_mars_froze_v03"
NAS_STAGE = Path("/Volumes/data/mac-mini-archive/youtube-staging/064")
NAS_WORK = FILM_NAS / "10_Shorts/short03_why_mars_froze/06_Final-Exports"

W, H, FPS = 1080, 1920, 30
SR = 48000
AIR = "2026-12-26"  # placeholder post-064-launch slot for gate_shorts_open; Chief picks real slot
VIDEO_ID = ""  # not uploaded
LONG_TITLE = "Every Planet Explained in 12 Minutes (Mercury to Neptune)"  # locked 064 PACKAGE_MANIFEST.json title
LONG_ID = "7WOH8YGkPgU"  # J4354: 064 long uploaded, Private scheduled Wed 16 Dec 2026 18:00 London
SHORT_TITLE = "Why Did Mars Freeze?"
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
YELLOW = (255, 214, 0, 255)
WHITE = (255, 255, 255, 255)
BAND_H = round(W * 9 / 16)
BAND_Y0 = (H - BAND_H) // 2
HOOK_END = 2.0
TITLE_IN, TITLE_OUT = 9.0, 14.0
LOOP = 1.18  # J4351: 22.0 s floor with zero speed change and no new words (see meta)
XFADE = 0.012
ROOM = (285.50, 286.00)  # -80.5 dB clean room tone after S32

# Source times on every_planet_explained_vo_v01.wav (verified against 20 ms RMS envelope & STT)
SEGMENTS = [
    (242.58, 244.28, "Why did Mars freeze?"),
    (266.28, 272.36, "Mars has no global magnetic field today, though its crust preserves traces from four billion years ago."),
    (273.14, 285.36, "Its thin atmosphere has a mean surface pressure of six point three six millibars, under one percent of Earth's, and an average temperature of minus fifty-nine degrees Celsius."),
]
GAPS = {1: 0.44, 2: 0.46}
MARKS = {
    "Why": (0, 242.62),
    "Mars": (0, 243.06),
    "freeze": (0, 243.70),
    "magnetic": (1, 267.44),
    "six": (2, 276.42),
    "millibars": (2, 277.78),
    "under": (2, 278.84),
    "percent": (2, 279.44),
    "minus": (2, 283.00),
    "Celsius": (2, 284.58),
}

CROP_9 = "crop=ih*9/16:ih,eq=contrast=1.06:saturation=1.12,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
NATIVE = "fps=30,setsar=1,format=yuv420p"
# J4367 V6: one colour description on every segment so concat/overlay never re-init mid-stream
SETP = "setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv"
BT709 = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]

GFX = WORK / "gfx"
G0 = GFX / "g0_mars_open.mp4"
G1 = GFX / "g1_mars_orbit.mp4"  # v02: text-free Viking Mars magnetic-field explainer
G2 = GFX / "g2_mars_pressure.mp4"
P_JEZERO = GFX / "p_jezero.mp4"
P_OLYMPUS = GFX / "p_olympus.mp4"
P_ROCKS = GFX / "p_rocks.mp4"
P_SUNSET = GFX / "p_sunset.mp4"

# Frame 0 + 7 body shots (no two code graphics back-to-back; every still appears once; zero split seams)
FRAME0 = (0.0, G0, "Native 9:16 Mars globe open (NASA Viking PIA00407 icy north polar cap), smooth push-in", 1.0, NATIVE)
PLATES = [
    (0.0, P_JEZERO, "NASA Perseverance & Ingenuity in Jezero Crater Mars (PIA24542_full), smooth push-in", 0.25, NATIVE),
    (0.0, G1, "Native 9:16 text-free code graphic: Viking Mars (PIA00407) dipole magnetic field lines fading over ancient crust", 1.0, NATIVE),
    (0.0, P_OLYMPUS, "NASA Viking Orbiter Olympus Mons caldera (PIA00300), clean push-in", 0.55, NATIVE),
    (41.5, MSL_VID, "NASA Curiosity dusty Gale Crater rim & thin sky (JPL-20200303-MSLf-0001)", 1.78, CROP_9),
    (0.0, G2, "Native 9:16 code graphic: Earth vs Mars surface pressure bar (6.36 mbar <1% Earth)", 1.0, NATIVE),
    (0.0, P_ROCKS, "NASA Curiosity Gale Crater rocky floor (PIA19803), pure centre push-in", 0.96, NATIVE),
    (0.0, P_SUNSET, "NASA Curiosity cold blue Martian sunset over Gale Crater (PIA19400), pure centre push-in", 1.78, NATIVE),
]
STILL_MAP = {
    P_JEZERO: PIA24542.name,
    P_OLYMPUS: PIA00300.name,
    P_ROCKS: PIA19803.name,
    P_SUNSET: PIA19400.name,
}
CARD_SHOT = 5  # timeline shot s06 (G2 pressure graphic) carries the Teach card cleanly inside one shot


def render_still_pan(src: Path, dest: Path, secs: float, cx0: float, cy0: float, cx1: float, cy1: float,
                     z0: float, z1: float, sat: float = 1.15, bright: float = 1.04) -> None:
    """Float-box sub-pixel pan/zoom from a high-res NASA still to 1080x1920 (zero integer jitter, zero borders)."""
    im = Image.open(src).convert("RGB")
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bright)
    iw, ih = im.size
    # Largest 9:16 box that fits inside the image
    if iw / ih >= 9.0 / 16.0:
        bh = float(ih)
        bw = bh * 9.0 / 16.0
    else:
        bw = float(iw)
        bh = bw * 16.0 / 9.0
    n = round(secs * FPS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
        "-pix_fmt", "yuv420p", *BT709, str(dest)], stdin=subprocess.PIPE)
    for i in range(n):
        f = i / max(1, n - 1)
        z = z0 + (z1 - z0) * f
        w2, h2 = (bw / z) / 2.0, (bh / z) / 2.0
        cx = (cx0 + (cx1 - cx0) * f) * iw
        cy = (cy0 + (cy1 - cy0) * f) * ih
        cx = min(max(cx, w2), iw - w2)
        cy = min(max(cy, h2), ih - h2)
        fr = im.resize((W, H), Image.LANCZOS, box=(cx - w2, cy - h2, cx + w2, cy + h2))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit(f"still pan encode failed for {src.name}")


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
    alpha = fill[3] if len(fill) > 3 else 255  # V4: stroke fades with the fill (no black outline ghost)
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, alpha))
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


def build_vo(src: np.ndarray, words_raw: list[dict]) -> tuple[np.ndarray, dict[str, float], list[dict]]:
    fade_n = int(XFADE * SR)
    parts: list[np.ndarray] = []
    starts: list[float] = []
    cursor = 0
    cap_words: list[dict] = []
    room = src[int(ROOM[0] * SR): int(ROOM[1] * SR)]
    for i, (a, b, _label) in enumerate(SEGMENTS):
        if i:
            need = int(GAPS.get(i, 0.20) * SR)
            tone = np.resize(room, (need, 2)).astype(np.float32) * 0.35
            parts.append(tone)
            cursor += need
        clip = src[int(round(a * SR)): int(round(b * SR))].copy()
        if i and fade_n > 8:
            n = min(fade_n, len(parts[-1]) // 2, len(clip) // 2)
            ramp = np.linspace(0, 1, n, dtype=np.float32)[:, None]
            parts[-1][-n:] *= (1 - ramp)
            clip[:n] *= ramp
            parts[-1][-n:] += clip[:n]
            clip = clip[n:]
            cursor -= n
        starts.append(cursor / SR)
        picked = [w for w in words_raw if a - 0.02 <= float(w["start"]) and float(w["end"]) <= b + 0.04]
        if not picked:
            raise SystemExit(f"no words in segment {i} {_label}")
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


def plan_cuts(words: list[dict], vo_end: float, marks: dict[str, float]) -> list[float]:
    """8 shots aligned cleanly to sentence/clause breaks so shot s06 (G2 pressure) starts strictly after 14.0 s
    and spans 'six point three six millibars, under one percent of Earth's' (~14.15 - 17.75 s)."""
    # Target cut points near word ends so every hold is 2.0-3.5 s and s06 cleanly wraps the Teach card after 14.0 s.
    targets = [1.91, 4.61, 8.39, 11.61, 14.14, 16.40, 18.48]
    cuts = []
    for t_want in targets:
        # v02: cut inside the word gap that holds the target (gap midpoint); else just after the nearest word end
        gaps = [(p["end"], n["start"]) for p, n in zip(words, words[1:]) if p["end"] <= t_want <= n["start"]]
        if gaps:
            c = round((gaps[0][0] + gaps[0][1]) / 2, 3)
        else:
            best = min(words, key=lambda w: abs(w["end"] - t_want))
            c = round(best["end"] + 0.02, 3)
        cuts.append(c)
    # Enforce constraints strictly
    if cuts[0] > 2.58:
        early = [w["end"] for w in words if 1.65 <= w["end"] <= 2.54]
        cuts[0] = round(max(early) + 0.02, 3)
    # Ensure shot 6 starts strictly after 14.0 s (for clean title handoff) and before "six"
    if cuts[4] < 14.02:
        cands = [w["end"] for w in words if 14.02 <= w["end"] <= marks["six"] + 0.05]
        if cands:
            cuts[4] = round(cands[0] + 0.01, 3)
        else:
            cuts[4] = 14.05
    bounds = [0.0, *cuts, vo_end]
    holds = [round(b - a, 3) for a, b in zip(bounds, bounds[1:])]
    for idx, h in enumerate(holds):
        if h > 3.95 or h < 1.80:
            raise SystemExit(f"bad shot hold s{idx+1:02d}: {h:.3f}s (bounds={bounds})")
    return cuts


def hook_png(dest: Path) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = fit_font(d, "WHY DID MARS", 108, int(W * 0.88), 8)
    y = int(H * 0.05)
    y += centred(d, y, "WHY DID MARS", font, WHITE, 8)[3] - y + 8
    centred(d, y, "FREEZE?", font, YELLOW, 8)
    im.save(dest)


def title_png(dest: Path) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rows = ["Every Planet Explained", "in 12 Minutes", "(Mercury to Neptune)"]
    font = fit_font(d, rows[0], 54, int(W * 0.88), 5)
    gap = d.textbbox((0, 0), "Hg", font=font)[3] + 10
    block = gap * len(rows)
    y = BAND_Y0 + (BAND_H - block) // 2
    for row in rows:
        box = centred(d, y, row, font, WHITE, 5)
        if box[1] < BAND_Y0 or box[3] > BAND_Y0 + BAND_H:
            raise SystemExit(f"title outside 16:9 band: {row} {box}")
        y += gap
    im.save(dest)


def card_frames(dest: Path, card_in: float, card_out: float) -> int:
    """Teach card strictly inside 16:9 band (y=885..1185), below g2_mars_pressure bars (y<=740) and well above
    captions (y=1498)."""
    dest.mkdir(parents=True, exist_ok=True)
    n = round((card_out - card_in) * FPS)
    probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    font_big = fit_font(probe, "6.36 MBAR", 94, int(W * 0.68), 6)
    font_sub = fit_font(probe, "< 1% OF EARTH", 64, int(W * 0.68), 6)
    for i in range(n):
        t = card_in + i / FPS
        a = min(1.0, (t - card_in) / 0.30, (card_out - t) / 0.30)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        alpha = int(255 * max(0.0, a))
        y = 900
        box = centred(d, y, "6.36 MBAR", font_big, (YELLOW[0], YELLOW[1], YELLOW[2], alpha), 6)
        box2 = centred(d, box[3] + 14, "< 1% OF EARTH", font_sub, (255, 255, 255, alpha), 6)
        if box[1] < BAND_Y0 or box2[3] > BAND_Y0 + BAND_H:
            raise SystemExit(f"card outside 16:9 band: {box} {box2}")
        im.save(dest / f"card_{i:04d}.png")
    return n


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
        centred(d, int(H * 0.78), text, font, WHITE, 6)
        p = WORK / f"cap_{i:02d}.png"
        im.save(p)
        caps.append({"text": text, "s": round(start, 3), "e": round(stop, 3), "png": p})
    return caps


def cut_plate(src: Path, ss: float, length: float, dest: Path, vf: str) -> None:
    frames = max(1, round(length * FPS))
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{length + 0.40:.3f}",
         "-i", str(src), "-an", "-vf", f"{vf},{SETP}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
         "-pix_fmt", "yuv420p", *BT709, "-frames:v", str(frames), str(dest)])


def showinfo_single_instance(path: Path, expect_frames: int) -> dict:
    """J4367 V6: decode with showinfo; one filter instance from n:0 to the last frame, no mid-stream re-init."""
    err = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-vf", "showinfo", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ns = [int(m) for m in re.findall(r"Parsed_showinfo_0 @ [^\]]*\] n:\s*(\d+)", err)]
    inst = set(re.findall(r"Parsed_showinfo_0 @ (0x[0-9a-f]+)\] n:", err))
    resets = sum(1 for a, b in zip(ns, ns[1:]) if b <= a)
    res = {"file": path.name, "frames": len(ns), "first_n": ns[0] if ns else None,
           "last_n": ns[-1] if ns else None, "instances": len(inst), "resets": resets}
    print("showinfo", res, flush=True)
    if resets or len(inst) != 1 or not ns or ns[0] != 0 or abs(len(ns) - expect_frames) > 1:
        raise SystemExit(f"picture showinfo continuity failed: {res}")
    return res


def overlay_continuity(final: Path, title: Path, caps: list[dict], total: float) -> dict:
    """J4367 V6 guard: title held 9.2-13.8 s (min_white > 100) and no 1-3 frame caption blinks, every frame."""
    def mask(png: Path) -> np.ndarray:
        a = np.asarray(Image.open(png).convert("RGBA"))
        lum = a[..., :3].astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)
        return (a[..., 3] > 250) & (lum > 200)
    t_mask = mask(title)
    c_masks = [mask(c["png"]) for c in caps]
    n = round(total * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(final), "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         stdout=subprocess.PIPE)
    title_min, title_drop, blinks, cap_miss = 10 ** 9, [], [], []
    shown: list[bool] = []
    expected: list[bool] = []
    i = 0
    while True:
        buf = p.stdout.read(W * H)
        if len(buf) < W * H:
            break
        g = np.frombuffer(buf, np.uint8).reshape(H, W)
        t = (i + 0.5) / FPS
        if 9.2 <= t <= 13.8:
            white = int(np.count_nonzero(g[t_mask] > 200))
            title_min = min(title_min, white)
            if white <= 100:
                title_drop.append(i)
        on = [k for k, c in enumerate(caps) if c["s"] + 0.002 <= i / FPS < c["e"] - 0.002]  # skip edge-rounding frames
        if on:
            m = c_masks[on[0]]
            frac = float(np.mean(g[m] > 180)) if m.any() else 1.0
            ok = frac >= 0.5
            expected.append(True)
            shown.append(ok)
            if not ok:
                cap_miss.append(i)
        else:
            expected.append(False)
            shown.append(False)
        i += 1
    p.wait()
    # a blink = a 1-3 frame run where a caption should show but does not, between frames where it shows
    run_start = None
    for k in range(len(shown) + 1):
        miss = k < len(shown) and expected[k] and not shown[k]
        if miss and run_start is None:
            run_start = k
        elif not miss and run_start is not None:
            if k - run_start <= 3:
                blinks.append([run_start, k - 1])
            run_start = None
    res = {"frames": i, "expect_frames": n, "title_window_s": [9.2, 13.8], "title_min_white": title_min,
           "title_dropout_frames": title_drop, "caption_missing_frames": cap_miss, "caption_blinks": blinks,
           "verdict": "PASS" if (abs(i - n) <= 1 and not title_drop and not cap_miss and not blinks) else "FAIL"}
    print("overlay_continuity", {k: v for k, v in res.items()}, flush=True)
    return res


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
    return float(i_lines[-1].split("I:")[1].split("LUFS")[0].strip()), float(tp_lines[-1].split("Peak:")[1].split("dBFS")[0].strip())


def lufs(path: Path) -> float:
    return ebur128_stats(path)[0]


def fit_mix(vo_path: Path, bed_path: Path, sfx_path: Path, total: float, out_wav: Path) -> tuple[float, float]:
    raw_mix = WORK / "mix_raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vo_path), "-i", str(bed_path),
         "-i", str(sfx_path), "-filter_complex",
         "[0:a][1:a][2:a]amix=inputs=3:normalize=0,loudnorm=I=-14.0:TP=-2.2:LRA=11[o]",
         "-map", "[o]", "-ar", str(SR), "-t", f"{total:.3f}", str(raw_mix)])
    lim_lin = 10 ** (-2.0 / 20.0)
    for gain_db in (0.0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8, -0.3):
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
    raise SystemExit(f"could not converge mix (got {i_val:.2f} LUFS, {tp_val:.2f} dBTP)")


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
    bad_pat = re.compile(r"(https?://|www\.|\.com\b|\.org\b|copyright|all rights reserved|youtube|slangpos|vasavada|crater rim|greenheugh|tubes|wires|\.mp4|\.webm|\.mov)", re.I)
    hits = []
    files = sorted(ocr_dir.glob("f_*.png"))
    for f in files:
        p = subprocess.run(["tesseract", str(f), "stdout", "--psm", "6"], capture_output=True, text=True)
        txt = (p.stdout or "").strip()
        m = bad_pat.search(txt)
        if m:
            hits.append({"frame": f.name, "match": m.group(0), "text": txt})
    return {"verdict": "PASS" if not hits else "FAIL", "frames": len(files), "hits": len(hits), "details": hits}


def check_words(marks: dict, cap_words: list[dict], total: float, cuts: list[float]) -> None:
    spoken = " ".join(w["word"] for w in cap_words)
    low = spoken.lower()
    for need in ("why did mars freeze?", "no global magnetic field today", "four billion years ago",
                 "six point three six millibars", "under one percent of earth's", "minus fifty-nine degrees celsius"):
        if need not in low:
            raise SystemExit(f"locked line missing: {need}")
    if marks["Why"] > 0.15:
        raise SystemExit(f"first word at {marks['Why']}s")
    if marks["Mars"] > 1.00 or marks["freeze"] > 1.50:
        raise SystemExit(f"Mars/freeze late: {marks['Mars']} / {marks['freeze']}")
    if cuts[0] > 2.60:
        raise SystemExit(f"first cut {cuts[0]}s")
    if marks["minus"] < 0.70 * total:
        raise SystemExit(f"payoff at {marks['minus']}s is before 70% ({0.70 * total:.2f}s)")
    if not (22.0 <= total <= 27.0):
        raise SystemExit(f"runtime {total}s outside 22-27")
    for prev, w in zip(cap_words, cap_words[1:]):
        gap = w["start"] - prev["end"]
        if gap > 0.70:
            raise SystemExit(f"pause {gap:.2f}s before {w['word']}")
    print("spoken:", spoken, flush=True)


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
        f"{STEM}_continuity.txt",
        "stems_v03/stem_vo.wav",
        "stems_v03/stem_sfx.wav",
        "stems_v03/stem_bed.wav",
        "cuts_v03.json",
        "pool_v03.json",
        "polish_gate_v03.json",
        "polish_gate_v03.txt",
        "picture_qa_v03.txt",
    ]
    entries = {}
    for name in manifest_files:
        p = OUT / name
        if p.exists():
            entries[name] = {"sha256": sha256(p), "bytes": p.stat().st_size}
    manifest = {
        "job": "J4367",
        "film": "064",
        "short": SHORT_SLUG,
        "stem": STEM,
        "video_id": VIDEO_ID,
        "files": entries,
    }
    (OUT / "sha256_manifest_v03.json").write_text(json.dumps(manifest, indent=2) + "\n")
    manifest_files.append("sha256_manifest_v03.json")

    for tgt in (NAS_WORK, NAS_STAGE / SHORT_SLUG):
        tgt.mkdir(parents=True, exist_ok=True)
        for name in manifest_files:
            src = OUT / name
            dst = tgt / name
            if src.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                if sha256(dst) != sha256(src):
                    raise SystemExit(f"sha256 mismatch after copy: {dst}")
        pqa_src = OUT / "picture_qa_v03"
        if pqa_src.exists():
            pqa_dst = tgt / "picture_qa_v03"
            pqa_dst.mkdir(parents=True, exist_ok=True)
            for item in pqa_src.iterdir():
                if item.is_file():
                    shutil.copy2(item, pqa_dst / item.name)
    print("published to NAS working folder and staging", flush=True)


def main() -> None:
    for p in (VO_WAV, STT_JSON, BED, MSL_VID, PIA24542, PIA00300, PIA19803, PIA19400):
        if not p.exists():
            raise SystemExit(f"missing {p}")
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    if not all(g.exists() for g in (G0, G1, G2)):
        run([sys.executable, HERE / "_graphics_064_mars_froze_v02.py", GFX, "4.0"])
    if not P_JEZERO.exists():
        # Pure centre push-in on Perseverance & Ingenuity in Jezero Crater (PIA24542_full, 12341x9076)
        render_still_pan(PIA24542, P_JEZERO, 4.0, 0.56, 0.52, 0.56, 0.52, 1.04, 1.11, sat=1.16, bright=1.05)
    if not P_OLYMPUS.exists():
        # Stay cleanly inside right/centre of PIA00300 (avoid bottom-left dark wedge!)
        render_still_pan(PIA00300, P_OLYMPUS, 4.0, 0.56, 0.48, 0.56, 0.48, 1.18, 1.32, sat=1.18, bright=1.08)
    if not P_ROCKS.exists():
        # Pure centre push-in on Curiosity Gale Crater rocky floor (PIA19803, 7765x2000) -> zero push jitter
        render_still_pan(PIA19803, P_ROCKS, 4.0, 0.45, 0.52, 0.45, 0.52, 1.04, 1.12, sat=1.15, bright=1.05)
    if not P_SUNSET.exists():
        # Pure centre push-in onto Curiosity's cold blue Martian sunset (PIA19400, 1344x1080) -> zero push jitter
        render_still_pan(PIA19400, P_SUNSET, 4.0, 0.36, 0.50, 0.36, 0.50, 1.02, 1.09, sat=1.22, bright=1.06)

    stt = json.loads(STT_JSON.read_text())
    words_raw = [w for w in stt.get("words", []) if (w.get("type") in (None, "word")) and (w.get("text") or "").strip()]
    src = read_wav(VO_WAV)
    audio, marks, cap_words = build_vo(src, words_raw)
    vo_end = round(len(audio) / SR, 3)
    total = round(vo_end + LOOP, 3)
    cuts = plan_cuts(cap_words, vo_end, marks)
    bounds = [0.0, *cuts, vo_end]
    holds = [round(b - a, 3) for a, b in zip(bounds, bounds[1:])]
    print("marks", json.dumps(marks), "vo_end", vo_end, "total", total, flush=True)
    print("cuts", cuts, "holds", holds, flush=True)
    check_words(marks, cap_words, total, cuts)

    shot_in, shot_out = bounds[CARD_SHOT], bounds[CARD_SHOT + 1]
    card_in = round(max(shot_in + 0.12, TITLE_OUT + 0.15), 3)
    card_out = round(shot_out - 0.12, 3)
    if card_in <= TITLE_OUT or card_out - card_in < 1.5 or card_out - card_in > 3.9:
        raise SystemExit(f"bad teach card window {card_in}-{card_out} in shot {shot_in}-{shot_out}")
    print("teach card:", card_in, card_out, f"({card_out - card_in:.2f}s)", flush=True)

    tail = np.zeros((int(round(LOOP * SR)), 2), np.float32)
    write_wav(WORK / "stem_vo.wav", np.concatenate([audio, tail], axis=0))
    spoken = " ".join(w["word"] for w in cap_words)

    body_n = len(holds) - 1
    chosen = list(PLATES[:body_n])
    print("cutting frame 0", flush=True)
    f0_ss, f0_src, f0_title, f0_up, f0_vf = FRAME0
    cut_plate(f0_src, f0_ss, holds[0], WORK / "s00.mp4", f0_vf)
    blk = black_frac(WORK / "s00.mp4")
    motion = frame0_diff(WORK / "s00.mp4")
    print(f"frame0 black {blk:.3f} diff {motion:.2f}", flush=True)
    if blk > 0.28:
        raise SystemExit(f"frame 0 is {blk:.0%} black")
    if motion < 1.50:
        raise SystemExit(f"frame 0 diff {motion:.2f} under 1.50")

    rows = [{
        "row": "s01_g0_mars_open",
        "timeline_in": 0.0, "timeline_out": holds[0],
        "source": f0_src.name, "upscale": f0_up, "video": True,
        "framing": {"offset": f0_ss},
    }]
    lines = ["file 's00.mp4'"]
    for i, (ss, source, _title, up, vf) in enumerate(chosen):
        length = holds[i + 1]
        t0 = bounds[i + 1]
        print(f"cutting s{i+2:02d} {source.name} @{ss} {length}s", flush=True)
        dest = WORK / f"s{i+1:02d}.mp4"
        cut_plate(source, ss, length, dest, vf)
        b = black_frac(dest)
        print(f"  black {b:.3f}", flush=True)
        if b > 0.30:
            raise SystemExit(f"{source.name} @{ss} is {b:.0%} black")
        lines.append(f"file 's{i+1:02d}.mp4'")
        is_still = source in STILL_MAP
        rows.append({
            "row": f"s{i+2:02d}_{source.stem}",
            "timeline_in": round(t0, 3), "timeline_out": round(t0 + length, 3),
            "source": STILL_MAP[source] if is_still else source.name,
            "upscale": up,
            "video": not is_still,
            "framing": {} if is_still else {"offset": ss},
        })

    print("cutting loop", flush=True)
    run(["ffmpeg", "-y", "-v", "error", "-t", f"{LOOP:.3f}", "-i", str(WORK / "s00.mp4"),
         "-vf", f"reverse,fps=30,format=yuv420p,{SETP}", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", *BT709,
         "-frames:v", str(round(LOOP * FPS)), str(WORK / "s_loop.mp4")])
    lines.append("file 's_loop.mp4'")
    rows.append({
        "row": "s_loop", "timeline_in": round(vo_end, 3), "timeline_out": total,
        "source": "loop_g0_mars_open.mp4", "upscale": f0_up, "video": True,
        "framing": {"offset": 0.0},
    })
    (WORK / "list.txt").write_text("\n".join(lines) + "\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(WORK / "list.txt"),
         # per-shot frame rounding leaves the concat 1-2 frames short of total; clone the last frame (as v02's
         # overlay did implicitly) so picture.mp4 itself runs n:0..n:total*30-1 under one showinfo instance
         "-vf", f"fps=30,format=yuv420p,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1,{SETP}", "-an",
         "-frames:v", str(round(total * FPS)),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", *BT709,
         str(WORK / "picture.mp4")])
    showinfo_single_instance(WORK / "picture.mp4", round(total * FPS))

    hook_png(WORK / "hook.png")
    title_png(WORK / "title.png")
    card_frames(WORK / "card", card_in, card_out)
    caps = caption_pngs(cap_words, vo_end)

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
         f"[1:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(TITLE_IN * 1000)}|{int(TITLE_IN * 1000)}[t];"
         f"[2:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(card_in * 1000)}|{int(card_in * 1000)}[c];"
         f"[w][t][c]amix=inputs=3:normalize=0,apad=whole_dur={total:.3f}[o]",
         "-map", "[o]", "-t", f"{total:.3f}", str(WORK / "stem_sfx_raw.wav")])
    sfx_gain = (vo_i - 18.0) - lufs(WORK / "stem_sfx_raw.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(WORK / "stem_sfx_raw.wav"),
         "-af", f"volume={sfx_gain:.2f}dB", str(WORK / "stem_sfx.wav")])
    fit_mix(vo_path, WORK / "stem_bed.wav", WORK / "stem_sfx.wav", total, WORK / "mix.wav")

    final = OUT / f"{STEM}.mp4"
    ff_in = ["-i", str(WORK / "picture.mp4"),
             "-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(WORK / "hook.png"),
             "-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(WORK / "title.png"),
             "-framerate", str(FPS), "-i", str(WORK / "card" / "card_%04d.png"),
             "-i", str(WORK / "mix.wav")]
    base = 5
    for c in caps:
        ff_in += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(c["png"])]
    fc = [
        f"[1:v]format=rgba,fade=t=out:st={HOOK_END - 0.20:.2f}:d=0.20:alpha=1[hk]",
        f"[0:v][hk]overlay=0:0:enable='lt(t,{HOOK_END})'[v1]",
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN}:d=0.20:alpha=1,fade=t=out:st={TITLE_OUT - 0.20:.2f}:d=0.20:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{TITLE_OUT})'[v2]",
        f"[3:v]setpts=PTS-STARTPTS+{card_in}/TB,format=rgba[cd]",
        f"[v2][cd]overlay=0:0:enable='gte(t,{card_in})*lt(t,{card_out})':eof_action=pass[v3]",
    ]
    last = "v3"
    for i, c in enumerate(caps):
        fc.append(f"[{last}][{base + i}:v]overlay=0:0:enable='gte(t,{c['s']})*lt(t,{c['e']})'[c{i}]")
        last = f"c{i}"
    fc.append(f"[{last}]format=yuv420p[v]")
    print("encoding", flush=True)
    run(["ffmpeg", "-y", "-v", "error", *ff_in, "-filter_complex", ";".join(fc),
         "-map", "[v]", "-map", "4:a", *shorts_encode_args(fps=FPS),
         "-t", f"{total:.3f}", "-movflags", "+faststart", str(final)])

    oc = overlay_continuity(final, WORK / "title.png", caps, total)
    (OUT / f"{STEM}_continuity.txt").write_text(json.dumps(oc, indent=2) + "\n")
    if oc["verdict"] != "PASS":
        raise SystemExit(f"overlay continuity failed: {oc}")

    final_lufs, final_tp = ebur128_stats(final)
    print(f"final AAC ebur128: I={final_lufs:.2f} LUFS, TP={final_tp:.2f} dBTP", flush=True)
    if not (-14.5 <= final_lufs <= -13.5) or final_tp > -1.6:
        raise SystemExit(f"final AAC out of spec: {final_lufs:.2f} LUFS, {final_tp:.2f} dBTP")

    phone_mp4 = OUT / f"{STEM}_PHONE.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
         "-vf", "scale=720:1280:flags=lanczos,setsar=1,fps=30,format=yuv420p",
         "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-c:a", "copy",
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
        {"file_id": "loop_g0_mars_open.mp4", "title": "Loop back to Viking Mars polar cap open"},
    ]
    seen = {f0_src.name, "loop_g0_mars_open.mp4"}
    for _ss, source, title, _up, _vf in chosen:
        name = STILL_MAP[source] if source in STILL_MAP else source.name
        if name in seen:
            continue
        seen.add(name)
        pool.append({"file_id": name, "title": title})
    pool_path.write_text(json.dumps(pool, indent=2) + "\n")

    meta = {
        "job": "J4367",
        "version": "v03",
        "air": AIR,
        "youtube_id": VIDEO_ID,
        "related": LONG_ID,
        "planned_title": SHORT_TITLE,
        "file": str(final.relative_to(WT)),
        "phone_file": str(phone_mp4.relative_to(WT)),
        "sha256": sha256(final),
        "phone_sha256": sha256(phone_mp4),
        "duration_s": round(dur(final), 3),
        "spoken": spoken,
        "spend": "none",
        "orbit": "none on screen",
        "bed": BED.name,
        "brief": {
            "frame_0": "Real NASA Viking Mars (PIA00407) with icy north polar cap pushing smoothly over textured starfield; 'Why did Mars freeze?' spoken at 0.04s.",
            "frame_0_black": round(blk, 3),
            "frame_0_diff": round(motion, 2),
            "first_word_s": marks["Why"],
            "subject_mars_s": marks["Mars"],
            "surprise_freeze_s": marks["freeze"],
            "first_cut_s": cuts[0],
            "last_word_to_loop_s": LOOP,
            "meta_promise": False,
            "payoff_number_s": marks["minus"],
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
            "loop_sentence": "and an average temperature of minus fifty-nine degrees Celsius. Why did Mars freeze?",
        },
        "long_title_on_screen": {
            "title": LONG_TITLE,
            "from_s": TITLE_IN, "to_s": TITLE_OUT,
        },
        "long_in_description": {"title": LONG_TITLE, "id": LONG_ID},
        "hook": "WHY DID MARS / FREEZE? (yellow FREEZE?), 0-2.0 s",
        "teach_card": f"6.36 MBAR / < 1% OF EARTH (spoken: six point three six millibars, under one percent of Earth's), inside 16:9 band, {card_in}-{card_out} s",
    }
    (OUT / f"{STEM}_meta.json").write_text(json.dumps(meta, indent=2) + "\n")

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
        [sys.executable, str(REPO / "scripts/music_gate.py"), str(FILM_NAS),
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

    (OUT / "stems_v03").mkdir(exist_ok=True)
    for st in ("stem_vo.wav", "stem_sfx.wav", "stem_bed.wav"):
        shutil.copy2(WORK / st, OUT / "stems_v03" / st)
    cover = OUT / f"{STEM}_cover.jpg"
    run([sys.executable, HERE / "_graphics_064_mars_froze_v02.py", GFX, "4.0", "--cover", cover])
    cov = subprocess.run(
        [sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"), "short", str(cover),
         "--out", str(OUT / f"{STEM}_cover_preview.jpg"), "--score"], capture_output=True, text=True)
    (OUT / f"{STEM}_cover_score.txt").write_text(cov.stdout + cov.stderr)
    print("cover", cov.returncode, cov.stdout[-600:], flush=True)
    if not all(r.returncode == 0 for r in (gate, sfx, music, polish, pqa, cov)):
        raise SystemExit("a gate failed: not published to the NAS (v03 names are write-once)")
    publish()


if __name__ == "__main__":
    main()
