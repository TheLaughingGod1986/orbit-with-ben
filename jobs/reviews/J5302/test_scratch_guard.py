"""J5302 Chief FIX (13 Dec 2026): the Short 5 v03 builder must never delete or reuse
caller-supplied scratch, and must reject unsafe scratch before any output is written.

Sentinel directories only; no real film, media, NAS path or render is touched.
Run: ~/_desk/venvs/owb-cg/bin/python -m unittest jobs/reviews/J5302/test_scratch_guard.py -v
"""
from __future__ import annotations

import importlib.util
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[3]
BUILDER = (REPO / "02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/"
           "short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py")
spec = importlib.util.spec_from_file_location("short05_v03_builder", BUILDER)
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)


class ScratchGuard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name).resolve()
        self.root = base / "scratch_root"
        self.root.mkdir()
        # Fake film lives OUTSIDE the scratch root, like the NAS working store.
        self.film = base / "film"
        self.exports = self.film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports"
        (self.exports / "v02").mkdir(parents=True)
        self.film_sentinel = self.exports / "v02" / "SENTINEL_v02_master.txt"
        self.film_sentinel.write_text("old media must survive\n")
        self.input = self.film / "input_vo.wav"
        self.input.write_text("locked vo\n")
        self.protected = [self.film, self.exports, self.input]

    def tearDown(self):
        self.tmp.cleanup()

    def assert_untouched(self):
        self.assertEqual(self.film_sentinel.read_text(), "old media must survive\n")
        self.assertFalse((self.exports / "v03").exists())

    def reject(self, scratch: Path):
        with patch.object(shutil, "rmtree", side_effect=AssertionError("rmtree must never run")):
            with self.assertRaises(b.UnsafeScratchError):
                b.create_fresh_scratch(scratch, self.protected, root=self.root)
        self.assert_untouched()

    def test_existing_scratch_rejected_and_kept(self):
        old = self.root / "old_job"
        old.mkdir()
        keep = old / "SENTINEL_unrelated.txt"
        keep.write_text("unrelated work\n")
        self.reject(old)
        self.assertEqual(keep.read_text(), "unrelated work\n")

    def test_film_root_rejected(self):
        self.reject(self.film)

    def test_inside_film_rejected(self):
        self.reject(self.exports / "v03_scratch")

    def test_ancestor_of_film_rejected(self):
        with self.assertRaises(b.UnsafeScratchError):
            b.guard_fresh_scratch(self.film.parent, self.protected, root=self.film.parent.parent)
        self.assert_untouched()

    def test_ancestor_inside_root_rejected(self):
        # Protected input placed under the root: a fresh scratch that is its ancestor is refused.
        inner = self.root / "inputs" / "deep"
        inner.mkdir(parents=True)
        (inner / "word.json").write_text("{}")
        with self.assertRaises(b.UnsafeScratchError):
            b.guard_fresh_scratch(self.root / "inputs" / "new", [self.root / "inputs" / "new" / "x.wav"],
                                  root=self.root)

    def test_symlink_alias_to_film_rejected(self):
        link = self.root / "alias"
        os.symlink(self.film, link)
        self.reject(link)                      # the link itself exists
        self.reject(link / "fresh_job")        # a fresh path that resolves inside the film

    def test_symlink_to_root_elsewhere_rejected(self):
        link = self.root / "alias_out"
        os.symlink(self.film.parent, link)
        self.reject(link / "fresh_job")        # resolves outside the scratch root

    def test_outside_root_rejected(self):
        self.reject(Path(self.tmp.name) / "elsewhere_job")

    def test_root_itself_rejected(self):
        with self.assertRaises(b.UnsafeScratchError):
            b.guard_fresh_scratch(self.root, self.protected, root=self.root)

    def test_valid_fresh_scratch_created_exclusively(self):
        target = self.root / "j5302_render_1"
        made = b.create_fresh_scratch(target, self.protected, root=self.root)
        self.assertEqual(made, target.resolve())
        self.assertTrue(made.is_dir())
        self.assertEqual(list(made.iterdir()), [])
        with self.assertRaises(b.UnsafeScratchError):   # a retry never reuses or clears it
            b.create_fresh_scratch(target, self.protected, root=self.root)
        self.assert_untouched()


class RenderRejectsBeforeOutput(unittest.TestCase):
    """run_render with the enrollment gate stubbed open: unsafe scratch is refused
    before the v03 export dir is made or any stem is copied."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name).resolve()
        self.root = base / "scratch_root"
        self.root.mkdir()
        self.film = base / "film"
        self.exports = self.film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports"
        (self.exports / "v02").mkdir(parents=True)
        self.sentinel = self.exports / "v02" / "SENTINEL.txt"
        self.sentinel.write_text("keep\n")
        vo = self.exports / "v02" / "vo.wav"
        vo.write_text("vo\n")
        self.locked = {k: vo for k in ("flyby", "vo", "bed", "sfx", "v02_words", "words", "prescription")}

    def tearDown(self):
        self.tmp.cleanup()

    def run_render(self, scratch: Path):
        ok = {"status": "source_preflight", "eligible_cut": 8, "errors": []}
        with patch.dict(os.environ, {"STUDIO_SCRATCH": str(self.root)}), \
             patch.object(b, "resolve_pool", return_value={"flyby": self.locked["flyby"]}), \
             patch.object(b, "verify_locked_inputs", return_value=self.locked), \
             patch.object(b, "build_exact_contract", return_value=([], {}, [])), \
             patch.object(b.loop, "validate", return_value=ok), \
             patch.object(b.shutil, "rmtree", side_effect=AssertionError("rmtree must never run")), \
             patch.object(b.shutil, "copy2", side_effect=AssertionError("no copy before guard")):
            b.run_render(self.film, scratch)

    def assert_untouched(self):
        self.assertEqual(self.sentinel.read_text(), "keep\n")
        self.assertFalse((self.exports / "v03").exists())

    def test_film_as_scratch_rejected_before_output(self):
        with self.assertRaises(b.UnsafeScratchError):
            self.run_render(self.film)
        self.assert_untouched()

    def test_symlinked_film_alias_rejected_before_output(self):
        link = self.root / "alias"
        os.symlink(self.film, link)
        with self.assertRaises(b.UnsafeScratchError):
            self.run_render(link)
        self.assert_untouched()

    def test_existing_scratch_rejected_before_output(self):
        old = self.root / "old"
        old.mkdir()
        (old / "SENTINEL.txt").write_text("x")
        with self.assertRaises(b.UnsafeScratchError):
            self.run_render(old)
        self.assertEqual((old / "SENTINEL.txt").read_text(), "x")
        self.assert_untouched()

    def test_existing_v03_export_rejected_before_scratch(self):
        (self.exports / "v03").mkdir()
        target = self.root / "fresh"
        with self.assertRaises(b.UnsafeScratchError):
            self.run_render(target)
        self.assertFalse(target.exists())

    def test_valid_scratch_passes_guard_then_reaches_first_copy(self):
        target = self.root / "fresh"
        with self.assertRaisesRegex(AssertionError, "no copy before guard"):
            self.run_render(target)   # the copy stub fires only after the guard passed
        self.assertTrue(target.is_dir())
        self.assertTrue((self.exports / "v03").is_dir())
        self.assertEqual(self.sentinel.read_text(), "keep\n")


if __name__ == "__main__":
    unittest.main()
