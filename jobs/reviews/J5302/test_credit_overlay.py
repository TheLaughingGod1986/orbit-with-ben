"""J6145 regression (J6000 FIX): the R02 ESO credit must be on every frame 74..140 (67/67) of the master,
with frames 73 and 141 clean, no extra or missing frames, and unchanged duration.

Exercises the actual shared production path: builder.master_mux_cmd() -> overlay_filtergraph() with the
overlay list run_render builds (hook, title, a caption across R02, and credit_overlay() of make_credit()).
Only the input media is synthetic: a 710-frame 30 fps H.264 picture built from two -c copy concat pieces
(cut at frame 74, as run_render concatenates pieces) and a silent 48 kHz calibrated-audio stand-in.
Each frame's credit box is compared with the identical command minus the credit overlay.
No film, NAS path or locked input is touched.
Run: ~/_desk/venvs/owb-cg/bin/python -m unittest jobs/reviews/J5302/test_credit_overlay.py -v
"""
from __future__ import annotations

import importlib.util
import json
import subprocess as sp
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
BUILDER = (REPO / "02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/"
           "short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py")
spec = importlib.util.spec_from_file_location("short05_v03_builder_credit", BUILDER)
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

FIRST, LAST = 74, 140
CREDIT_PNG_SHA = "e50c6b9e5fba4a3135ad6005aa6f159b308d1d845a807e4203b333558f19434a"


def run(cmd):
    sp.run(cmd, check=True, stdout=sp.DEVNULL)


def probe(path: Path) -> dict:
    out = sp.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                  "stream=codec_type,nb_read_frames,r_frame_rate,duration:format=duration",
                  "-of", "json", str(path)], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def box_luma(path: Path, box: list[int]) -> np.ndarray:
    """Decode every frame's luma inside box (x0, y0, x1, y1); returns frames x h x w uint8."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    raw = sp.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v:0",
                  "-vf", f"crop={w}:{h}:{x0}:{y0},format=gray", "-f", "rawvideo", "-"],
                 check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


class CreditOverlayFrameExact(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="j6145_credit_")
        t = Path(cls.tmp.name)
        fps, n = b.FPS, b.TOTAL_FRAMES
        pieces = []
        for i, (count, colour) in enumerate([(FIRST, "0x101010"), (n - FIRST, "0x141414")]):
            p = t / f"piece_{i}.mp4"
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c={colour}:s={b.W}x{b.H}:r={fps}",
                 "-frames:v", str(count), "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                 "-video_track_timescale", "30000", str(p)])
            pieces.append(p)
        lst = t / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in pieces))
        cls.pic = t / "picture.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(cls.pic)])
        cls.wav = t / "cal.wav"
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r={b.SR}:cl=stereo",
             "-t", f"{b.TOTAL_S:.6f}", "-c:a", "pcm_s16le", str(cls.wav)])

        b.make_hook(t / "hook.png")
        b.make_title(t / "title.png")
        b.make_caption(t / "cap_00.png", "after astronomers found")
        cls.credit_png = t / "credit_r02.png"
        cls.credit_info = b.make_credit(cls.credit_png)
        timed = [(t / "hook.png", 0.0, b.HOOK_END, "hook"), (t / "title.png", b.TITLE_IN, b.TITLE_OUT, "both"),
                 (t / "cap_00.png", 2.3, 3.1, "none")]
        cls.overlays = timed + [b.credit_overlay(cls.credit_png)]
        cls.credited = t / "credited.mp4"
        cls.bare = t / "bare.mp4"
        run(b.master_mux_cmd(cls.pic, cls.overlays, cls.wav, cls.credited))
        run(b.master_mux_cmd(cls.pic, timed, cls.wav, cls.bare))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_credit_png_unchanged(self):
        self.assertEqual(self.credit_info["png_sha256"], CREDIT_PNG_SHA)

    def test_credit_overlay_entry_is_integer_frames(self):
        png, a, c, mode = b.credit_overlay(self.credit_png)
        self.assertEqual((a, c, mode), (FIRST, LAST, "frames"))
        self.assertEqual(b.R02_CREDIT["start_frame"], FIRST)
        self.assertEqual(b.R02_CREDIT["end_frame_excl"], LAST + 1)

    def test_filtergraph_has_no_rounded_or_25fps_credit_timing(self):
        inputs, fc, _ = b.overlay_filtergraph(self.pic, self.overlays)
        k = len(self.overlays)
        i = inputs.index(str(self.credit_png))
        self.assertEqual(inputs[i - 5:i], ["-loop", "1", "-framerate", str(b.FPS), "-i"])
        self.assertNotIn("-t", inputs[i - 7:i])
        credit_chain = [s for s in fc if f"[ov{k}]" in s]
        self.assertEqual(credit_chain[0], f"[{k}:v]format=rgba[ov{k}]")
        self.assertIn(f"enable='between(n,{FIRST},{LAST})'", credit_chain[1])
        self.assertNotIn("setpts", credit_chain[0])

    def test_frame_count_and_duration_stable(self):
        for path in (self.credited, self.bare):
            info = probe(path)
            v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
            self.assertEqual(int(v["nb_read_frames"]), b.TOTAL_FRAMES, path.name)
            self.assertEqual(v["r_frame_rate"], f"{b.FPS}/1")
            self.assertAlmostEqual(float(v["duration"]), b.TOTAL_S, delta=0.5 / b.FPS)
        self.assertEqual(probe(self.credited)["format"]["duration"], probe(self.bare)["format"]["duration"])

    def test_credit_on_exactly_frames_74_to_140(self):
        x0, y0, x1, y1 = self.credit_info["bbox"]
        box = [x0 - x0 % 2, y0 - y0 % 2, x1 + x1 % 2, y1 + y1 % 2]
        cred = box_luma(self.credited, box).astype(np.int16)
        bare = box_luma(self.bare, box).astype(np.int16)
        self.assertEqual(len(cred), b.TOTAL_FRAMES)
        self.assertEqual(len(bare), b.TOTAL_FRAMES)
        diff = np.abs(cred - bare).max(axis=(1, 2))
        on = [i for i, d in enumerate(diff) if d > 100]
        off_strict = [i for i, d in enumerate(diff) if d > 30 and i not in range(FIRST, LAST + 1)]
        self.assertEqual(on, list(range(FIRST, LAST + 1)), f"credited frames {on[:3]}..{on[-3:]} n={len(on)}")
        self.assertEqual(off_strict, [], "credit leaked outside 74..140")
        self.assertLessEqual(int(diff[FIRST - 1]), 30, "frame 73 must be clean")
        self.assertLessEqual(int(diff[LAST + 1]), 30, "frame 141 must be clean")
        # white credit fill is actually visible, not a faint ghost
        self.assertGreater(int(cred[FIRST].max()), 200)
        self.assertGreater(int(cred[LAST].max()), 200)


if __name__ == "__main__":
    unittest.main()
