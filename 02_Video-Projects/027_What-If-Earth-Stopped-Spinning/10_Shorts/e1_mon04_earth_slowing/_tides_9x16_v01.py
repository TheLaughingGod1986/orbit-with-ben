#!/usr/bin/env python3
"""J4316: render the long film's `tides` code graphic natively at 1080x1920 for the E1 Short (no crop/upscale).

Imports 07_Edit-Project/code_graphics.py unchanged and swaps only the frame size and the axis box (x -4.5..4.5,
y -8..8), so the Moon's orbit (r <= 3.7 + 0.7) stays in a 9:16 frame. Usage: _tides_9x16_v01.py <out_dir> [seconds]
"""
import importlib.util, sys
from pathlib import Path
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cg", HERE.parents[1] / "07_Edit-Project/code_graphics.py")
cg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)
cg.W, cg.H = 1080, 1920
cg._BED = None


def canvas():
    fig = plt.figure(figsize=(cg.W / cg.DPI, cg.H / cg.DPI), dpi=cg.DPI, facecolor=cg.BG)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=cg.BG)
    ax.imshow(cg.star_bed(), extent=(-4.5, 4.5, -8, 8), zorder=0, interpolation="nearest")
    ax.set_xlim(-4.5, 4.5); ax.set_ylim(-8, 8); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


cg.canvas = canvas
cg.LABELS[:] = ["", ""]
out = sys.argv[1]; secs = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
cg.render_tides(str(Path(out) / "tides_9x16"), secs, False)
