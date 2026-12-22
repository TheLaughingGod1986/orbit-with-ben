#!/usr/bin/env python3
"""Make a phone-size copy of a big cut and put it in the board's player (Ben, 22 Dec 2026, on a card that only linked to
iCloud Drive: "Film use to show and play there, no click needed").

kanban_snapshot.auto_upload sends a cut of up to WATCH_AUTO_MAX (120 MB) as it is. A finished Field Order History film is
about 1 GB, so nobody uploaded it unless a job remembered to. auto_upload now starts this script for those, in the
background, because a copy takes minutes and the board publishes every minute.

  python3 scripts/watch_phone_copy.py <watch id> <cut.mp4> <register path>

One copy at a time (a lock file). The cut itself is only read. The copy is 720p H.264 with the same length and sound, is
checked against the cut before it is uploaded with scripts/watch_upload.mjs, and is deleted from this machine afterwards.
A failure is written to the register, so the same cut is not tried again for WATCH_RETRY_S. No YouTube, no spend.
"""
from __future__ import annotations

import fcntl
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import kanban_snapshot as ks  # noqa: E402

LOCK = pathlib.Path(os.environ.get("WATCH_COPY_LOCK", str(pathlib.Path.home() / ".config" / "studio-kanban" / "watch_copy.lock")))
MAX_LENGTH_DIFF_S = 0.5
PATHS = ("/opt/homebrew/bin", "/usr/local/bin")   # launchd starts jobs without Homebrew on the PATH


def tool(name: str) -> str | None:
    return shutil.which(name) or next((f"{p}/{name}" for p in PATHS if pathlib.Path(p, name).is_file()), None)


def busy() -> bool:
    """Is a copy being made now? auto_upload asks before starting another."""
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "a") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return True
    return False


def length(path: pathlib.Path) -> float:
    r = subprocess.run([tool("ffprobe") or "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, timeout=120)
    return float(r.stdout.strip() or 0)


def copy_command(src: pathlib.Path, out: pathlib.Path) -> list[str]:
    return ["nice", "-n", "10", tool("ffmpeg") or "ffmpeg", "-v", "error", "-y", "-i", str(src), "-map", "0:v:0", "-map", "0:a:0?",
            "-vf", "scale='min(1280,iw)':-2" if not vertical(src) else "scale='min(720,iw)':-2",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
            "-movflags", "+faststart", str(out)]


def vertical(src: pathlib.Path) -> bool:
    r = subprocess.run([tool("ffprobe") or "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(src)], capture_output=True, text=True, timeout=120)
    m = re.match(r"(\d+),(\d+)", r.stdout.strip())
    return bool(m) and int(m[2]) > int(m[1])


def record(wid: str, rel: str, ok: bool) -> None:
    """Add the result to the Mini's register. Read again just before writing: the board may have added a cut meanwhile."""
    reg = ks.WATCH_LOCAL_REGISTER
    try:
        cur = json.loads(reg.read_text())
    except (OSError, ValueError):
        cur = {}
    if ok:
        cur.setdefault("files", {})[rel] = wid
        (cur.get("failed") or {}).pop(wid, None)
    else:
        cur.setdefault("failed", {})[wid] = time.time()
    reg.parent.mkdir(parents=True, exist_ok=True)
    tmp = reg.with_suffix(".tmp")
    tmp.write_text(json.dumps(cur, indent=2) + "\n")
    tmp.replace(reg)


def make(wid: str, src: pathlib.Path, rel: str) -> bool:
    if not ks.materialise(src, wait_s=1800):
        print(f"phone copy {wid}: {src.name} is still only in iCloud", file=sys.stderr)
        return False
    with tempfile.TemporaryDirectory(prefix="watch-copy-") as d:
        out = pathlib.Path(d) / f"{src.stem}_PHONE.mp4"
        r = subprocess.run(copy_command(src, out), capture_output=True, text=True, timeout=3 * 3600)
        if r.returncode or not out.is_file():
            print(f"phone copy {wid} failed: {r.stderr.strip()[-200:]}", file=sys.stderr)
            return False
        want, got = length(src), length(out)
        if not want or abs(want - got) > MAX_LENGTH_DIFF_S:
            print(f"phone copy {wid}: {got:.1f} s against {want:.1f} s in the cut", file=sys.stderr)
            return False
        r = subprocess.run([tool("node") or "node", str(HERE / "watch_upload.mjs"), wid, str(out)], capture_output=True, text=True,
                           timeout=3600, cwd=str(ROOT / "05_Analytics" / "kanban" / "board_site"))
        if r.returncode:
            print(f"phone copy {wid} upload failed: {r.stderr.strip()[-200:]}", file=sys.stderr)
        return r.returncode == 0


def main(argv: list[str]) -> int:
    from engine_guard import require_active
    require_active(ROOT)
    if len(argv) != 3:
        print("usage: watch_phone_copy.py <watch id> <cut.mp4> <register path>", file=sys.stderr)
        return 2
    wid, src, rel = argv[0], pathlib.Path(argv[1]), argv[2]
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return 0   # one copy at a time; the board asks again next minute
        if ks.watch_register().get(rel):
            return 0
        try:
            ok = make(wid, src, rel)
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            print(f"phone copy {wid} failed: {e!r}"[:300], file=sys.stderr)
            ok = False
        record(wid, rel, ok)
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
