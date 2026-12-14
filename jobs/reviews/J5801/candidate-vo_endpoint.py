"""Read-only eleven_v3 endpoint checks. J2286 delivery is a separate assembly step.

Only after verifying a complete word by ear, apply a 30–50 ms qsin fade within
the final 50 ms of the chapter WAV at assembly (target below -50 dBFS).
Never pad or fade a raw take to pass this check.
"""
from __future__ import annotations

import math
import struct
import subprocess
import wave
from pathlib import Path


def around_join(levels, index):
    """All 10 ms frames from 800 ms before to 1200 ms after the join."""
    return levels[max(0, index - 80):index + 120]


def mp3_layout(data: bytes) -> tuple[int, int, int]:
    """Walk the studio's MPEG-1 Layer III frames and verify Info/Xing totals.

    A decoder alone can silently accept a short last frame or a missing whole
    frame. Require the encoder's byte and frame counts and gapless trim.
    """
    pos = 0
    if data.startswith(b"ID3"):
        if len(data) < 10 or max(data[6:10]) >= 128:
            raise ValueError("bad ID3 size")
        for byte in data[6:10]:
            pos = pos * 128 + byte
        pos += 10
    first = pos
    count = 0
    while pos < len(data):
        header = data[pos:pos + 4]
        if len(header) != 4 or header[0] != 255 or header[1] & 254 != 250:
            raise ValueError(f"invalid MPEG-1 Layer III header at {pos}")
        _, flags, fmt, mode = header
        kbps = (0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0)[fmt >> 4]
        rate = (44100, 48000, 32000, 0)[(fmt >> 2) & 3]
        channels = 1 if mode >> 6 == 3 else 2
        if not kbps or not rate:
            raise ValueError("invalid MPEG bitrate or rate")
        end = pos + 144000 * kbps // rate + ((fmt >> 1) & 1)
        if end > len(data):
            raise ValueError("incomplete final MPEG frame")
        if count == 0:
            layout = rate, channels
            offset = 4 + (0 if flags & 1 else 2) + (17 if channels == 1 else 32)
            info = data[pos + offset:end]
            if len(info) < 16 or info[:4] not in (b"Xing", b"Info"):
                raise ValueError("missing MPEG Info/Xing counts")
            fields, frames, size = struct.unpack_from(">III", info, 4)
            if fields & 3 != 3 or size != len(data) - first:
                raise ValueError("missing counts or MPEG byte count mismatch")
            trim = 16 + (100 if fields & 4 else 0) + (4 if fields & 8 else 0) + 21
            if len(info) < trim + 3:
                raise ValueError("missing MPEG delay/padding")
            packed = int.from_bytes(info[trim:trim + 3], "big")
            samples = frames * 1152 - (packed >> 12) - (packed & 4095)
        elif (rate, channels) != layout:
            raise ValueError("MPEG layout changed")
        pos = end
        count += 1
    if count < 2 or count != frames + 1:
        raise ValueError("MPEG frame count mismatch")
    return rate, channels, samples


def measure(path: Path) -> dict:
    """Check the file and measure the true final 10 ms per native channel."""
    if path.suffix.lower() == ".mp3":
        rate, channels, frames = mp3_layout(path.read_bytes())
        # No resampling or remix. In particular, mono -> stereo costs 3.01 dB.
        pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", "-i",
                                       str(path), "-f", "s16le", "-"])
    elif path.suffix.lower() == ".wav":
        with path.open("rb") as f:
            header = f.read(12)
            if len(header) != 12 or int.from_bytes(header[4:8], "little") + 8 != path.stat().st_size:
                raise ValueError("RIFF byte count mismatch")
        with wave.open(str(path), "rb") as src:
            rate, channels, frames = src.getframerate(), src.getnchannels(), src.getnframes()
            if src.getsampwidth() != 2 or channels not in (1, 2) or rate % 100:
                raise ValueError("expected mono/stereo PCM16 at a whole 10 ms sample rate")
            pcm = src.readframes(frames + 1)
    else:
        raise ValueError("expected MP3 or WAV")
    h = rate // 100
    if not h or frames < h or len(pcm) != frames * channels * 2:
        raise ValueError("short audio or decoded sample count mismatch")
    width = h * channels * 2
    trailing = 0
    for stop in range(len(pcm), width - 1, -width):
        block = struct.unpack_from(f"<{h * channels}h", pcm, stop - width)
        levels = []
        for c in range(channels):
            rms = math.sqrt(sum(x*x for x in block[c::channels]) / h) / 32768
            levels.append(20 * math.log10(max(rms, 1e-12)))
        if not trailing:
            last = levels
            samples = [x / 32768 for x in block[-channels:]]
        if max(levels) >= -45:
            break
        trailing += 1
    return dict(complete=True, sample_rate=rate, channels=channels, frames=frames,
                duration=frames / rate, last_samples=samples, last_10ms_db=last,
                natural_trailing_below_minus45_s=trailing / 100)


def check(metrics: dict, expected: str, heard: str, start: float, end: float) -> dict:
    """Use per-channel stereo WAV levels as reference for the chop threshold."""
    fails, warns = [], []
    if not metrics.get("complete"):
        fails.append("file/frame completeness unverified")
    if not expected or heard != expected:
        fails.append(f"final word mismatch: expected {expected!r}, heard {heard!r}")
    # Allow one Whisper timestamp tick at EOF. Bounds catch collapsed or
    # stretched alignments without requiring silence after the word.
    if not (isinstance(start, (int, float)) and isinstance(end, (int, float))
            and 0 <= start < end <= metrics["duration"] + .02
            and .06 - 1e-6 <= end - start <= 2):
        fails.append("implausible final word timing")
    levels = metrics["last_10ms_db"]
    if len(levels) != metrics["channels"] or not levels or not all(map(math.isfinite, levels)):
        fails.append("invalid final 10 ms RMS")
    else:
        db = max(levels)
        stereo_db = db - 10 * math.log10(2) if metrics["channels"] == 1 else db
        if stereo_db > -25:
            fails.append(f"review possible high-level chop ({db:.2f} dBFS in final 10 ms)")
        elif db > -25:
            warns.append(f"review native mono tail ({db:.2f} dBFS, {stereo_db:.2f} stereo equivalent)")
    return dict(fails=fails, warns=warns, expected=expected, heard=heard, start=start, end=end)


def measure_pair(mp3: Path, wav: Path) -> dict:
    """Measure both files independently, allowing one output sample of rounding."""
    native, converted = measure(mp3), measure(wav)
    if (converted["sample_rate"], converted["channels"]) != (48000, 2):
        raise ValueError("expected 48 kHz stereo WAV")
    if abs(converted["duration"] - native["duration"]) > 1 / 48000 + 1e-9:
        raise ValueError("native MP3 and converted WAV lengths disagree")
    return {"mp3": native, "wav": converted}
