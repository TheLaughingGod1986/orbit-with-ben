#!/usr/bin/env python3
"""J4376 v03: rebuild of the J4374 028 Scholz's Star lift on the locked question-led excerpt (jobs/reviews/J4376/EXCERPT_LOCK.md):
VO 378.25-382.75 + 387.45-398.60 + 426.55-434.80, whole sentences only, Gliese 710 never named. Teach card 70,000 / YEARS AGO.
Fixes: SDO cropped past its letterbox, NEOWISE and ESO plates dropped, sharp sun frame 0, no air date, corrected meta.
Older doc follows.
J4348 — 028 backlog Short v03 (J4344 FIX of v02; v02 doc kept below): lift of the long's own VO 79.0-109.3 s ("Gliese 710 hardly drifts ...
They just grow."). £0 local cut from existing VO and picture; house SFX kit; no upload.
Base: 10_Shorts/lift_night_sky_35yr/_assemble_028_night_sky_35yr_v03.py (J0936), re-targeted.
Teach object: "14 KM / EVERY SECOND" number card. Exact long title on screen 9-14 s.
v02: native 9:16 code graphics (no 16:9 crops, no gblur), ESO dropped, Gaia zoomed to fill with a push-in,
teach card confined to one graphic shot clear of cuts and captions, stems + cover in the pack.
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
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent  # this worktree: outputs land here, never in the shared checkout
WT = HERE.parents[3]
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")  # inputs + unmodified gate tools
FILM = REPO / "02_Video-Projects/028_A-Star-Is-Coming-Toward-Us"
sys.path.insert(0, str(REPO / "04_Audio/tools"))
from orbit_cfr_delivery import shorts_encode_args  # noqa: E402

VO_WAV = FILM / "02_Voiceover/star_coming_vo_v01.wav"
WORDS = FILM / "07_Edit-Project/full_master_v03_pack/gliese_words_list.json"
BED = FILM / "05_Music/gliese_score_bed_v03.mp3"
KIT = FILM / "06_Sound-Effects/kit_v01"
HDIR = FILM / "07_Edit-Project/nasa_pool_v01/028_harvest_v01"

OUT = HERE / "06_Final-Exports"
WORK = Path(os.environ.get("STUDIO_SCRATCH", "/private/tmp")) / "j4376_scholz_70k_v03"
STEM = "028_short_lift_scholz_70k_v03"
SHORT_SLUG = "lift_scholz_70k_v03"
UAT = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/OWB UAT"
NAS_UAT = Path("/Volumes/data/mac-mini-archive/YouTube/orbit-with-ben/OWB UAT")
NAS_STAGE = Path("/Volumes/data/mac-mini-archive/youtube-staging/028")
NAS_WORK = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/10_Shorts/lift_scholz_70k/06_Final-Exports")

W, H, FPS = 1080, 1920, 30
SR = 48000
AIR = ""  # no air date: none approved (J4376); the gate runs with --air-date only when set
VIDEO_ID = ""  # not uploaded
LONG_TITLE = "What Happens When a Star Enters Our Solar System?"  # live title, 05_Analytics snapshot 1 Dec
LONG_ID = "F-jImX5h7ws"
SHORT_TITLE = "Has a Star Come This Close Before?"  # recommended question title; Chief picks
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
YELLOW = (255, 214, 0, 255)
WHITE = (255, 255, 255, 255)
BAND_H = round(W * 9 / 16)
BAND_Y0 = (H - BAND_H) // 2
HOOK_END = 2.0
TITLE_IN, TITLE_OUT = 9.0, 14.0
LOOP = 1.00
XFADE = 0.012
# Quiet booth between "years." and "Now" on the master.
ROOM = (344.22, 344.72)

# Source times on star_coming_vo_v01.wav.
SEGMENTS = [
    (378.26, 380.98, "Is this the first time a star has come this close?"),
    (381.78, 382.48, "Not at all."),
    (387.68, 388.00, "About"),
    (388.18, 389.50, "70,000 years ago,"),
    (389.90, 390.38, "a dim"),
    (390.52, 391.80, "red pair of stars,"),
    (391.90, 393.56, "now called Scholz's Star,"),
    (394.06, 396.20, "skimmed through the outer Oort cloud"),
    (396.54, 398.40, "less than a light-year from the sun."),
    (426.70, 429.20, "The sun is one star among billions,"),
    (429.70, 430.76, "all of them moving,"),
    (431.24, 432.92, "and every few million years,"),
    (433.20, 434.84, "one of them brushes past."),
]
GAPS = {1: 0.32, 2: 0.28, 3: 0.14, 4: 0.16, 5: 0.10, 6: 0.08, 7: 0.18, 8: 0.14, 9: 0.24, 10: 0.30, 11: 0.32, 12: 0.32}
MARKS = {
    "Is": (0, 378.30),
    "notatall": (1, 381.80),
    "seventyk": (3, 388.22),
    "scholz": (6, 392.56),
    "oort": (7, 395.50),
    "lightyear": (8, 397.14),
    "sunstar": (9, 426.74),
    "brushes": (12, 433.76),
}

SDO = HDIR / "sdo_solar_flare.mp4"
GAIA = HDIR / "gaia_motion_1_6my.mp4"
SDO_CROP = "crop=1000*9/16:1000:(iw-ow)/2:40,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"  # J4376: past the 58-60 px letterbox
SDO_TIGHT = "crop=760*9/16:760:(iw-ow)/2:160,eq=brightness=0.02:saturation=1.05,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
CROP_9 = "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
# F4: 1.20x zoom pushing to ~1.30x so the star-field fills 1080x1920 (no Mollweide oval bands) and moves.
GAIA_CROP = ("crop=ih*9/16:ih,eq=brightness=0.04:gamma=1.18:saturation=1.08,scale=2160:3840:flags=lanczos,"
             "zoompan=z='1.20+0.0014*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
             "setsar=1,format=yuv420p")
GFX = WORK / "gfx"
G1 = GFX / "g1_approach.mp4"
G2 = GFX / "g2_dead_ahead.mp4"
G3 = GFX / "g3_headlights.mp4"
NEO_SRC = HDIR / "neowise_dc.tif"
NEO = GFX / "neowise_pushin.mp4"
NATIVE = "fps=30,setsar=1,format=yuv420p"
# Offsets of one file stay at least 10 s apart (picture_qa same-stretch rule). Gaia 10.0 and 20.0 sit in
# the clean 4-24 s star-field. Every code graphic is separated by real NASA/ESA footage (F2/F5).
R33 = FILM / "07_Edit-Project/code_graphics_v02/code_graphic_028_r33_traffic_v02.mp4"
R34 = FILM / "07_Edit-Project/code_graphics_v02/code_graphic_028_r34_traffic_v02.mp4"
NTT = HDIR / "eso_lasilla_ntt.mp4"
CG_16 = "gblur=sigma=2,scale=-2:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
FRAME0_CROP = ("crop=ih*0.5*9/16:ih*0.5:iw*0.42:ih*0.12,eq=brightness=0.05:gamma=1.22:saturation=1.10,"
               "scale=2160:3840:flags=lanczos,"
               "zoompan=z='1.05+0.0016*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
               "gblur=sigma=1.5,setsar=1,format=yuv420p")  # run 3: soften dense star speckle (OCR misread '.com')
# Offsets of one file stay at least 10 s apart (picture_qa same-stretch rule); code graphics sit between real footage.
SDO_F0 = ("crop=840*9/16:840:1280:160,setpts=1.25*PTS,minterpolate=fps=30:mi_mode=blend,eq=brightness=0.02:saturation=1.05,scale=2160:3840:flags=lanczos,"
          "zoompan=z='1.00+0.0030*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
          "setsar=1,format=yuv420p")  # J4376 run 3: 43.72-45.50 s is the only clean flare stretch (hard cut at 43.67, fade to black from 45.5 tripped dark_run), slowed 1.25x
R15 = FILM / "07_Edit-Project/code_graphics_v02/code_graphic_028_r15_16_path_v02.mp4"
R04 = FILM / "07_Edit-Project/code_graphics_v02/code_graphic_028_r04_shower_shell_v02.mp4"
R20 = FILM / "07_Edit-Project/code_graphics_v02/code_graphic_028_r20_21_oort_shell_v02.mp4"
R09 = FILM / "07_Edit-Project/code_graphics_v02/code_graphic_028_r09_drift_v02.mp4"
FRAME0 = (43.72, SDO, "NASA SDO: the surface of a star (our sun) with a flare, cropped inside the letterbox, push-in", 2.29, SDO_F0)
PLATES = [
    (0.0, R09, "Code graphic r09: the sun among drifting stars (label-free 0-4.1 s; r15 dropped run 3: band seam + unspoken 1/5 light-year label)", 1.78, CG_16),
    (14.5, GAIA, "ESA Gaia: stars in motion (teach card 70,000 / YEARS AGO)", 0.53, GAIA_CROP),
    (11.2, R20, "Code graphic r20/21: the Oort cloud shell around the sun (label-free 9.0-14.6 s)", 1.78, CG_16),
    (33.0, SDO, "NASA SDO: the sun (spoken: from the sun / the sun is one star)", 1.92, SDO_CROP),
    (30.0, GAIA, "ESA Gaia: stars in motion (spoken: one star among billions, all moving)", 0.53, GAIA_CROP),
    (4.5, R04, "Code graphic r04: a red star passing the sun (label-free 3.8-8.2 s; spoken: one of them brushes past)", 1.78, CG_16),
    (58.0, SDO, "NASA SDO: the sun, later in the clip (spoken: one of them brushes past)", 1.92, SDO_CROP),
]
STILLS = {NEO}


def neowise_plate(dest: Path, secs: float) -> None:
    """Full-height 9:16 window around the comet (x ~1500 of 4998), pure centre zoom 1.00 -> 1.06 with float
    crop boxes (sub-pixel, no integer jitter). Downscale only (3664 -> 1920 rows)."""
    Image.MAX_IMAGE_PIXELS = None
    im = Image.open(NEO_SRC).convert("RGB")
    iw, ih = im.size
    cw = ih * 9 / 16
    cx = min(max(1500.0, cw / 2), iw - cw / 2)
    cy = ih / 2
    n = round(secs * FPS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                          "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)
    for i in range(n):
        z = 1.0 + 0.06 * i / max(1, n - 1)
        w2, h2 = cw / z / 2, ih / z / 2
        fr = im.resize((W, H), Image.LANCZOS, box=(cx - w2, cy - h2, cx + w2, cy + h2))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("neowise plate encode failed")


def make_cover(dest: Path) -> None:
    """Caption-free cover: a clean Gaia star-field frame (not a grab of the subtitled MP4) plus two big lines."""
    raw = WORK / "cover_raw.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", "45.0", "-i", str(SDO), "-frames:v", "1",
         "-vf", "crop=1000*9/16:1000:1200:40,eq=brightness=-0.04,scale=1080:1920:flags=lanczos",
         str(raw)])
    im = Image.open(raw).convert("RGBA")
    d = ImageDraw.Draw(im)
    font = fit_font(d, "70,000 YEARS", 150, int(W * 0.86), 10)
    y = int(H * 0.30)
    y = centred(d, y, "A STAR", font, WHITE, 10)[3] + 16
    y = centred(d, y, "PASSED US", font, WHITE, 10)[3] + 16
    y = centred(d, y, "70,000 YEARS", font, YELLOW, 10)[3] + 16
    centred(d, y, "AGO", font, YELLOW, 10)
    im.convert("RGB").save(dest, quality=95)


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
    # Match "Gliese" and "710" to the brightness sentence so the splice does not jump in level.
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
    """First cut on a word end at or before 2.58 s. Later holds stay at or under 3.50 s."""
    ends = [w["end"] for w in words]
    early = [e for e in ends if 2.05 <= e <= 2.58]
    if not early:
        raise SystemExit(f"no word end inside 2.05–2.58 s: {[round(e, 2) for e in ends[:14]]}")
    first = round(max(early) + 0.02, 3)
    if first > 2.60:
        raise SystemExit(f"first cut {first}s is past 2.60")
    cuts = [first]
    t = first
    guard = 0
    while vo_end - t > 3.50:
        guard += 1
        if guard > 14:
            raise SystemExit(f"cut planner stuck at {t}")
        cands = [w for w in words if t + 2.40 <= w["end"] <= t + 3.42]
        if not cands:
            cands = [w for w in words if t + 2.10 <= w["end"] <= t + 3.42]
        if not cands:
            raise SystemExit(f"no legal cut after {t:.2f} before {vo_end:.2f}")
        punct = [w for w in cands if w["word"][-1:] in ".,?!"]
        pick = (punct or cands)[-1]
        nxt = round(min(pick["end"] + 0.02, t + 3.48), 3)
        if nxt <= t + 0.4:
            raise SystemExit(f"cut did not advance at {t}")
        cuts.append(nxt)
        t = nxt
    tail = vo_end - t
    if tail < 2.05 and len(cuts) >= 2:
        cuts.pop()
        t = cuts[-1]
        tail = vo_end - t
    if tail > 3.50:
        # J4376: split the long last shot on the word end nearest its middle (both halves 1.2-3.5 s).
        mids = [w for w in words if t + 1.2 <= w["end"] + 0.02 <= vo_end - 1.2]
        if mids:
            pick = min(mids, key=lambda w: abs(w["end"] - (t + vo_end) / 2))
            cuts.append(round(pick["end"] + 0.02, 3))
            t = cuts[-1]
            tail = vo_end - t
    if tail > 3.50:
        raise SystemExit(f"last shot {tail:.2f}s over 3.50")
    return cuts


def hook_png(dest: Path) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = fit_font(d, "THIS CLOSE BEFORE?", 108, int(W * 0.90), 8)
    y = int(H * 0.05)
    y += centred(d, y, "HAS A STAR COME", font, WHITE, 8)[3] - y + 8
    centred(d, y, "THIS CLOSE BEFORE?", font, YELLOW, 8)
    im.save(dest)


def title_png(dest: Path) -> None:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rows = ["What Happens When a Star", "Enters Our", "Solar System?"]
    font = fit_font(d, rows[0], 52, int(W * 0.88), 5)
    gap = d.textbbox((0, 0), "Hg", font=font)[3] + 8
    block = gap * len(rows)
    y = BAND_Y0 + (BAND_H - block) // 2
    for row in rows:
        box = centred(d, y, row, font, WHITE, 5)
        if box[1] < BAND_Y0 or box[3] > BAND_Y0 + BAND_H:
            raise SystemExit(f"title outside the 16:9 band: {row} {box}")
        y += gap
    im.save(dest)


def card_frames(dest: Path, card_in: float, card_out: float) -> int:
    dest.mkdir(parents=True, exist_ok=True)
    n = round((card_out - card_in) * FPS)
    probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    font = fit_font(probe, "70,000", 110, int(W * 0.62), 6)
    text_h = probe.textbbox((0, 0), "Hg", font=font)[3]
    for i in range(n):
        t = card_in + i / FPS
        a = min(1.0, (t - card_in) / 0.30, (card_out - t) / 0.30)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        alpha = int(255 * max(0.0, a))
        fill = (YELLOW[0], YELLOW[1], YELLOW[2], alpha)
        block = text_h * 2 + 16
        y = BAND_Y0 + (BAND_H - block) // 2
        box = centred(d, y, "70,000", font, fill, 6)
        box2 = centred(d, box[3] + 8, "YEARS AGO", font, (255, 255, 255, alpha), 6)
        if box[1] < BAND_Y0 or box2[3] > BAND_Y0 + BAND_H:
            raise SystemExit(f"card outside the 16:9 band: {box} {box2}")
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
    bad_pat = re.compile(r"(https?://|www\.|\.com\b|\.org\b|copyright|all rights reserved|youtube|X768qs8sNQs|F-jImX5h7ws|J0936|\.mp4|\.webm|\.mov|esa\.int)", re.I)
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
    for need in ("is this the first time a star has come this close?", "not at all.", "70,000 years ago",
                 "scholz's star", "outer oort cloud", "light-year from the sun.", "one star among billions",
                 "brushes past."):
        if need not in low:
            raise SystemExit(f"locked line missing: {need}")
    if "gliese" in low or "710" in low:
        raise SystemExit("Gliese 710 is spoken: the locked excerpt never names it")
    if not low.startswith("is this the first time"):
        raise SystemExit(f"line 1 is not the question: {spoken[:80]}")
    if marks["Is"] > 0.15:
        raise SystemExit(f"first word at {marks['Is']}s")
    if cuts[0] > 2.60:
        raise SystemExit(f"first cut {cuts[0]}s")
    if not (22.0 <= total <= 27.0):
        raise SystemExit(f"runtime {total}s outside 22-27")
    if not 60 <= len(cap_words) <= 62:  # 61 words; the words list splits one token differently
       
        raise SystemExit(f"{len(cap_words)} words, locked excerpt has 61")
    for prev, w in zip(cap_words, cap_words[1:]):
        gap = w["start"] - prev["end"]
        if gap > 0.40:
            raise SystemExit(f"pause {gap:.2f}s before {w['word']}")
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
        "job": "J4376",
        "film": "028",
        "short": SHORT_SLUG,
        "stem": STEM,
        "video_id": VIDEO_ID,
        "files": entries,
    }
    (OUT / "sha256_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    manifest_files.append("sha256_manifest.json")

    # J4348 brief: NAS working folder + staging only (no UAT, no watch card). v01/v02 files are left as they are.
    targets = [NAS_WORK, NAS_STAGE / SHORT_SLUG]
    for tgt in targets:
        tgt.mkdir(parents=True, exist_ok=True)
        # The NAS working folder is shared with v01/v02, whose stems/, manifest and gate reports use the same
        # names: v03's copies of those go to <STEM>_pack/ there so v02 is never overwritten (J4348).
        pack = tgt / f"{STEM}_pack" if tgt == NAS_WORK else tgt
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
    print("published to NAS working folder and staging", flush=True)


def main() -> None:
    for p in (VO_WAV, WORDS, BED, SDO, GAIA, R04, R20, R09):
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
    # Teach card: "70,000 / YEARS AGO" while it is spoken, after the 2 s hook, clear of the 9-14 s title.
    k = max(i for i in range(len(bounds) - 1) if bounds[i] <= marks["seventyk"])
    shot_in, shot_out = bounds[k], bounds[k + 1]
    card_in = round(max(shot_in + 0.12, marks["seventyk"] - 0.25, HOOK_END + 0.15), 3)
    card_out = round(min(shot_out - 0.12, card_in + 2.4, TITLE_IN - 0.15), 3)
    if card_out - card_in < 1.2 and k + 2 < len(bounds):
        k += 1  # the number lands late in its shot: carry the card in the next shot while "years ago" is spoken
        shot_in, shot_out = bounds[k], bounds[k + 1]
        card_in = round(shot_in + 0.12, 3)
        card_out = round(min(shot_out - 0.12, card_in + 2.4, TITLE_IN - 0.15), 3)
    if card_out - card_in < 1.2:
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
        "row": "s01_sdo_sun",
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
        rows.append({
            "row": f"s{i+2:02d}_{source.stem}",
            "timeline_in": round(t0, 3), "timeline_out": round(t0 + length, 3),
            "source": (NEO_SRC.name if source in STILLS else source.name), "upscale": up,
            "video": source not in STILLS,
            "framing": ({} if source in STILLS else {"offset": ss}),
        })

    print("cutting loop", flush=True)
    run(["ffmpeg", "-y", "-v", "error", "-t", f"{LOOP:.3f}", "-i", str(WORK / "s00.mp4"),
         "-vf", "reverse,fps=30,format=yuv420p", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
         "-frames:v", str(round(LOOP * FPS)), str(WORK / "s_loop.mp4")])
    lines.append("file 's_loop.mp4'")
    rows.append({
        "row": "s_loop", "timeline_in": round(vo_end, 3), "timeline_out": total,
        "source": "loop_sdo_sun.mp4", "upscale": f0_up, "video": True,
        "framing": {"offset": f0_ss},
    })
    (WORK / "list.txt").write_text("\n".join(lines) + "\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(WORK / "list.txt"),
         "-c", "copy", str(WORK / "picture.mp4")])

    hook_png(WORK / "hook.png")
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
        f"[2:v]format=rgba,fade=t=in:st={TITLE_IN}:d=0.20:alpha=1,fade=t=out:st={title_out - 0.20:.2f}:d=0.20:alpha=1[tt]",
        f"[v1][tt]overlay=0:0:enable='gte(t,{TITLE_IN})*lt(t,{title_out})'[v2]",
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

    final_lufs, final_tp = ebur128_stats(final)
    print(f"final AAC ebur128: I={final_lufs:.2f} LUFS, TP={final_tp:.2f} dBTP", flush=True)
    if not (-14.5 <= final_lufs <= -13.5) or final_tp > -1.6:
        raise SystemExit(f"final AAC audio out of c59 spec: {final_lufs:.2f} LUFS, {final_tp:.2f} dBTP")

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
        {"file_id": "loop_sdo_sun.mp4", "title": "Loop back to the frame-0 sun"},
    ]
    seen = {f0_src.name, "loop_sdo_sun.mp4"}
    for _ss, source, title, _up, _vf in chosen:
        name = NEO_SRC.name if source in STILLS else source.name  # rows name the still's source file
        if name in seen:
            continue
        seen.add(name)
        pool.append({"file_id": name, "title": title})
    pool_path.write_text(json.dumps(pool, indent=2) + "\n")

    meta = {
        "job": "J4376 (rebuild of J4374)",
        "version": "v03",
        "air": None,
        "youtube_id": VIDEO_ID,
        "related": LONG_ID,
        "planned_title": SHORT_TITLE,
        "replaces_for_review": "v02 (J4374), rebuilt per the J4374 acting-Chief FIX on the J4376 locked excerpt",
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
            "frame_0": "NASA SDO sun surface with flare at 43.72-45.50 s slowed 1.25x, cropped inside the letterbox, 1.00x pushing in; the question is spoken from 0.04 s and the hook asks it.",
            "frame_0_black": round(blk, 3),
            "frame_0_diff": round(motion, 2),
            "first_word_s": marks["Is"],
            "surprise_s": marks["notatall"],
            "seventyk_s": marks["seventyk"],
            "scholz_s": marks["scholz"],
            "lightyear_s": marks["lightyear"],
            "first_cut_s": cuts[0],
            "last_word_to_loop_s": LOOP,
            "meta_promise": False,
            "payoff_number_s": marks["lightyear"],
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
            "loop_sentence": "...one of them brushes past. Is this the first time a star has come this close?",
        },
        "long_title_on_screen": {
            "title": LONG_TITLE,
            "from_s": TITLE_IN, "to_s": round(title_out, 3),
        },
        "long_in_description": {"title": LONG_TITLE, "id": LONG_ID},
        "hook": "HAS A STAR COME / THIS CLOSE BEFORE? (yellow second line), 0-2.0 s",
        "teach_card": f"70,000 / YEARS AGO (spoken: about 70,000 years ago), inside the 16:9 band, {card_in}-{card_out} s",
    }
    (OUT / f"{STEM}_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta["brief"], indent=2), flush=True)

    gate = subprocess.run(
        [sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py"),
         "check", str(final), *(["--air-date", AIR] if AIR else []), "--id", VIDEO_ID,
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
    # V1: dedicated caption-free cover from the graphics script, never a frame grab of the subtitled MP4.
    make_cover(cover)
    cov = subprocess.run(
        [sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"), "short", str(cover),
         "--out", str(OUT / f"{STEM}_cover_preview.jpg"), "--score"], capture_output=True, text=True)
    (OUT / f"{STEM}_cover_score.txt").write_text(cov.stdout + cov.stderr)
    print("cover", cov.returncode, cov.stdout[-600:], flush=True)
    if not all(r.returncode == 0 for r in (gate, sfx, music, polish, pqa)):
        raise SystemExit("a gate failed: not publishing (J4374 v01 was published before its gates passed)")
    publish()
    if not all(r.returncode == 0 for r in (gate, sfx, music, polish, pqa)):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
