#!/usr/bin/env python3
"""Tests for 00_Brand/Channel-Setup/tools/thumb_preview.py."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:  # CI Ubuntu Python 3.12 runs stdlib-only without Pillow
    Image = None
    HAS_PIL = False

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "00_Brand/Channel-Setup/tools/thumb_preview.py"

sys.path.insert(0, str(ROOT / "scripts"))
import channels  # noqa: E402
import test_channel_ratchet as ratchet  # noqa: E402


def _load_tool():
    spec = importlib.util.spec_from_file_location("thumb_preview", TOOL)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


tp = _load_tool()

EXTRA_CHANNEL_NAMES = re.compile(
    r"(?<![A-Za-z0-9_])(?:OWB|HOS|WW2|FOH|Orbit|Astrum)(?![A-Za-z0-9_])|"
    r"orbit-with-ben|history-of-science|ww2-channel|"
    r"Orbit With Ben|History [Oo]f Science|Field Order History",
    re.I,
)


class GeometryAndCliTests(unittest.TestCase):
    def test_time_label_box_matches_measured_proportions(self):
        for _name, (w, h) in tp.SIZES["long"]:
            x0, y0, x1, y1 = tp.time_label_box(w, h)
            bw, bh = x1 - x0, y1 - y0
            right = w - x1
            bottom = h - y1
            self.assertGreaterEqual(x0, 0)
            self.assertGreaterEqual(y0, 0)
            self.assertLessEqual(x1, w)
            self.assertLessEqual(y1, h)
            self.assertAlmostEqual(bw / w, 0.25, delta=0.015)
            self.assertAlmostEqual(bh / h, 0.21, delta=0.015)
            self.assertAlmostEqual(right / w, 0.05, delta=0.015)
            self.assertAlmostEqual(bottom / h, 0.09, delta=0.015)

    def test_cli_parser_default_and_custom_time(self):
        parser = tp.build_parser()
        ns_default = parser.parse_args(["long", "a.jpg", "--out", "sheet.jpg"])
        self.assertEqual(ns_default.time, "18:56")
        ns_custom = parser.parse_args(["long", "a.jpg", "--out", "sheet.jpg", "--time", "9:42"])
        self.assertEqual(ns_custom.time, "9:42")
        self.assertEqual(tp.normalize_time(""), "18:56")
        self.assertEqual(tp.normalize_time("   "), "18:56")
        self.assertEqual(tp.normalize_time(" 12:05 "), "12:05")

    def test_notice_states_words_and_main_subject_must_be_clear(self):
        msg = tp.time_label_notice()
        self.assertIn("18:56", msg)
        self.assertIn("words", msg.lower())
        self.assertIn("main subject", msg.lower())
        self.assertIn("clear", msg.lower())
        self.assertIn("9:42", tp.time_label_notice("9:42"))

    def test_no_channel_names_anywhere_in_script(self):
        src = TOOL.read_text()
        self.assertEqual(ratchet.channel_lines(src), {})
        self.assertIsNone(EXTRA_CHANNEL_NAMES.search(src))

    def test_checks_saturation_follows_channel_registry(self):
        self.assertTrue(tp._checks_saturation(None))
        default_slug = channels.default()
        self.assertTrue(tp._checks_saturation(default_slug))
        others = [s for s in channels.slugs() if s != default_slug]
        for slug in others:
            self.assertFalse(tp._checks_saturation(slug))


@unittest.skipUnless(HAS_PIL, "Pillow not installed")
class RenderAndCliTests(unittest.TestCase):
    def _write_img(self, path: Path, size: tuple[int, int], color: tuple[int, int, int]) -> Path:
        Image.new("RGB", size, color).save(path, quality=95)
        return path

    def test_long_preview_draws_dark_rounded_time_label_bottom_right(self):
        with tempfile.TemporaryDirectory() as tmp:
            thumb = self._write_img(Path(tmp) / "white.jpg", (1280, 720), (255, 255, 255))
            tiles = tp.render(thumb, "long")
            self.assertEqual(len(tiles), len(tp.SIZES["long"]))
            for tile, (_name, (w, h)) in zip(tiles, tp.SIZES["long"]):
                self.assertEqual(tile.size, (w, h))
                x0, y0, x1, y1 = tp.time_label_box(w, h)
                # Outside the badge remains bright white.
                self.assertGreater(min(tile.getpixel((4, 4))), 245)
                self.assertGreater(min(tile.getpixel((w - 1, h - 1))), 245)
                self.assertGreater(min(tile.getpixel((x0 - 2, (y0 + y1) // 2))), 245)
                # Rounded outer corner of bounding box is not fully filled dark.
                self.assertGreater(sum(tile.getpixel((x0, y0))) / 3, 180)
                # Inside the badge there are both dark pill pixels and bright white label glyphs.
                box_lumas = [
                    sum(tile.getpixel((x, y))) / 3
                    for y in range(y0 + 2, y1 - 2)
                    for x in range(x0 + 2, x1 - 2)
                ]
                dark_px = sum(1 for v in box_lumas if v < 80)
                bright_px = sum(1 for v in box_lumas if v > 190)
                self.assertGreater(dark_px, len(box_lumas) * 0.4)
                self.assertGreater(bright_px, 10)

    def test_custom_time_changes_label_region_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            thumb = self._write_img(Path(tmp) / "white.jpg", (1280, 720), (255, 255, 255))
            default_tiles = tp.render(thumb, "long", time_label="18:56")
            custom_tiles = tp.render(thumb, "long", time_label="0:45")
            for t1, t2 in zip(default_tiles, custom_tiles):
                x0, y0, x1, y1 = tp.time_label_box(t1.width, t1.height)
                self.assertNotEqual(t1.crop((x0, y0, x1, y1)).tobytes(), t2.crop((x0, y0, x1, y1)).tobytes())
                self.assertEqual(t1.crop((0, 0, x0, y0)).tobytes(), t2.crop((0, 0, x0, y0)).tobytes())

    def test_short_preview_keeps_sheet_unchanged_without_time_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            thumb = self._write_img(Path(tmp) / "white_short.jpg", (1080, 1920), (255, 255, 255))
            tiles = tp.render(thumb, "short")
            self.assertEqual(len(tiles), len(tp.SIZES["short"]))
            for tile in tiles:
                extrema = tile.getextrema()
                self.assertTrue(all(lo >= 250 for lo, _hi in extrema), f"unexpected dark pixel on short tile: {extrema}")

    def test_cli_long_prints_notice_and_score_uses_unmarked_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Vivid orange thumbnail: high saturation, 0% near-black.
            thumb = self._write_img(root / "vivid.jpg", (1280, 720), (240, 130, 10))
            out = root / "sheet.jpg"
            proc = subprocess.run(
                [sys.executable, str(TOOL), "long", str(thumb), "--out", str(out), "--time", "12:34", "--score"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
            self.assertTrue(out.is_file())
            self.assertIn("12:34", proc.stdout)
            self.assertIn("words", proc.stdout.lower())
            self.assertIn("main subject", proc.stdout.lower())
            self.assertIn("clear of it", proc.stdout.lower())
            self.assertIn("PASS  vivid.jpg", proc.stdout)
            self.assertIn("near_black=0%", proc.stdout)

    def test_cli_short_omits_time_label_notice(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            thumb = self._write_img(root / "short.jpg", (1080, 1920), (240, 240, 240))
            out = root / "short_sheet.jpg"
            proc = subprocess.run(
                [sys.executable, str(TOOL), "short", str(thumb), "--out", str(out)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
            self.assertTrue(out.is_file())
            self.assertNotIn("Time label", proc.stdout)

    def test_score_non_default_house_skips_saturation_floor(self):
        others = [s for s in channels.slugs() if s != channels.default()]
        if not others:
            self.skipTest("no non-default channel registered")
        with tempfile.TemporaryDirectory() as tmp:
            thumb = self._write_img(Path(tmp) / "gray.jpg", (1280, 720), (180, 180, 180))
            default_res = tp.score(thumb, "long")
            other_res = tp.score(thumb, "long", house=others[0])
            self.assertTrue(any("saturation" in f for f in default_res["fails"]))
            self.assertEqual(other_res["fails"], [])


if __name__ == "__main__":
    unittest.main()
