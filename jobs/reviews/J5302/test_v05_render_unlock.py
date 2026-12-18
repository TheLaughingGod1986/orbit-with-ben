"""J6325: Short 5 `--mode render --cut-version v05` is unlocked but stays fail-closed until enrolled.

Fake film in a temp dir, stubbed media helpers, temp test-only registry. Never touches the NAS,
real media or the real studio/terminal_loop_durations.json (only reads it for the fail-closed case).
Run: ~/_desk/venvs/owb-cg/bin/python -m unittest jobs/reviews/J5302/test_v05_render_unlock.py -v
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[3]
BUILDER = (REPO / "02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/"
           "short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py")
REAL_REGISTRY = REPO / "studio/terminal_loop_durations.json"
ENROLLMENT = REPO / "jobs/reviews/J5302/v05b_eso_credit/cuts_v05_enrollment.json"


def load_builder():
    spec = importlib.util.spec_from_file_location("short05_builder_j6325", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


class V05RenderUnlock(unittest.TestCase):
    def setUp(self):
        self.registry_before = sha(REAL_REGISTRY)
        self.b = load_builder()
        b = self.b
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name).resolve()
        self.root = base / "scratch_root"
        self.root.mkdir()
        self.film = base / "film"
        self.exports = self.film / "10_Shorts/short05_pluto_reclassify/06_Final-Exports"
        (self.exports / "v03").mkdir(parents=True)
        self.v03_sentinel = self.exports / "v03" / "SENTINEL_v03_master.txt"
        self.v03_sentinel.write_text("v03 must survive\n")
        matched = self.film / "07_Edit-Project/harvest_v01/matched"
        matched.mkdir(parents=True)
        self.r02 = self.film / b.R02_OBS_FINAL_REL
        self.r02.write_bytes(b"fake ESO paranal bytes\n")
        self.pool = {}
        for name in {b.FLYBY_NAME, "PIA01492.jpg", "File_Reworked_composite_image_of_Arrokoth_rotated.png.png",
                     "PIA19952.jpg", "PIA20198.jpg"}:
            p = matched / name
            p.write_bytes(name.encode())
            self.pool[name] = p
        locked_dir = self.film / "locked"
        locked_dir.mkdir()
        self.locked = {}
        for key in ("vo", "bed", "sfx", "v02_words"):
            p = locked_dir / f"{key}.bin"
            p.write_bytes(key.encode())
            self.locked[key] = p
        self.locked["flyby"] = self.pool[b.FLYBY_NAME]
        self.locked["words"] = (REPO / b.WORDS_REL).resolve(strict=True)
        self.locked["prescription"] = (REPO / b.PRESCRIPTION_REL).resolve(strict=True)
        self.validate_calls = []
        self.protected_seen = []
        os.environ["STUDIO_SCRATCH"] = str(self.root)

    def tearDown(self):
        os.environ.pop("STUDIO_SCRATCH", None)
        self.tmp.cleanup()
        self.assertEqual(sha(REAL_REGISTRY), self.registry_before, "real registry must never change")

    # --- stubs -------------------------------------------------------------------------------------
    def stubs(self, stack: ExitStack, registry: Path | None):
        b = self.b
        if registry is not None:
            stack.enter_context(patch.object(b.loop, "DURATION_AUTHORIZATIONS", registry))

        def fake_validate(cuts, decl, video=None):
            # Registry gate only (the media/byte checks need real sources); same fail-closed contract.
            self.validate_calls.append(len(cuts) - 1)
            try:
                b.loop.duration_band(cuts, decl)
            except ValueError as e:
                return {"status": "invalid", "eligible_cut": None, "errors": [str(e)]}
            return {"status": "source_preflight", "eligible_cut": len(cuts) - 1, "errors": []}

        def touch_last(cmd, *a, **k):
            Path(cmd[-1]).write_bytes(b"stub")

        def touch_dest(*args, **kw):
            dest = kw.get("dest") or next(a for a in args if isinstance(a, Path) and a.suffix in (".mp4", ".jpg"))
            dest.write_bytes(b"stub")
            return {}

        real_guard = b.guard_fresh_scratch

        def spy_guard(scratch, protected, root=None):
            self.protected_seen.append(list(protected))
            return real_guard(scratch, protected, root)

        stack.enter_context(patch.object(b.loop, "validate", fake_validate))
        stack.enter_context(patch.object(b, "resolve_pool", lambda film: dict(self.pool)))
        stack.enter_context(patch.object(b, "verify_locked_inputs", lambda film, pool: dict(self.locked)))
        stack.enter_context(patch.object(b, "compute_still_upscale", lambda *a: 1.0))
        stack.enter_context(patch.object(b, "run", touch_last))
        stack.enter_context(patch.object(b.loop, "probe", lambda p: {"streams": [{}]}))
        stack.enter_context(patch.object(b.loop, "scale_before_crop", lambda *a, **k: (None, [])))
        stack.enter_context(patch.object(b, "render_native_loop_piece", lambda src, off, n, dest, f: touch_dest(dest)))
        stack.enter_context(patch.object(b, "render_contiguous_r02_strip", lambda src, dest: touch_dest(dest)))
        stack.enter_context(patch.object(b, "render_kuiper_v03",
                                         lambda n, dest, pool, sample_dir=None: touch_dest(dest)))
        stack.enter_context(patch.object(b, "render_still_cover", lambda shot, dest, pool: (touch_dest(dest), 1.0)[1]))
        stack.enter_context(patch.object(b, "make_cover", lambda dest, f0: touch_dest(dest)))
        stack.enter_context(patch.object(b, "load_words", lambda p: (
            {"verbatim_text": "stub", "alignment_provenance": "stub", "e1_surprise": {}, "real_answer_markers": []},
            [], 22.94)))
        stack.enter_context(patch.object(b, "caption_chunks", lambda words, end: []))
        stack.enter_context(patch.object(b, "prepare_locked_audio",
                                         lambda work, locked: ({"stub": True}, work / "cal.wav")))
        stack.enter_context(patch.object(b, "guard_fresh_scratch", spy_guard))
        stack.enter_context(patch.object(shutil, "rmtree", side_effect=AssertionError("rmtree must never run")))

    def configure_v05(self, real_sha: bool = False):
        if not real_sha:
            self.b.R02_OBS_SHA = sha(self.r02)
        self.b.configure_v05_preparation((self.film / self.b.R02_OBS_FINAL_REL).resolve(strict=True))

    def temp_registry(self) -> Path:
        """Test-only enrolment of the exact cut the builder produces for this fake film."""
        b = self.b
        with ExitStack() as st:
            self.stubs(st, None)
            pool = b.resolve_pool(self.film)
            if b.R02_OBS_SOURCE is not None:
                pool[b.R02_OBS_NAME] = b.R02_OBS_SOURCE
            cuts, decl, _ = b.build_exact_contract(self.film, pool, b.verify_locked_inputs(self.film, pool))
        reg = Path(self.tmp.name) / "test_registry.json"
        reg.write_text(json.dumps({"version": 1, "authorizations": {b.AUTH_KEY: {
            "band": [22, 27],
            "declaration_sha256": b.loop.contract_digest(decl),
            "cuts_sha256": b.loop.contract_digest(cuts),
            "review": {"path": b.PRESCRIPTION_REL, "sha256": b.loop.digest(self.locked["prescription"])},
        }}}))
        return reg

    def assert_no_outputs(self):
        self.assertFalse(os.path.lexists(self.exports / "v05"))
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertEqual(self.v03_sentinel.read_text(), "v03 must survive\n")

    # --- tests -------------------------------------------------------------------------------------
    def test_v05_graphic_name_matches_enrollment(self):
        self.configure_v05()
        b = self.b
        self.assertEqual(b.GRAPHIC_NAME, "code_graphic_034_short5_r03_kuiper_30_50_au_v04_9x16.mp4")
        self.assertIn(b.GRAPHIC_NAME, ENROLLMENT.read_text())
        self.assertEqual(len(b.SHOT_PLAN) - 1, 7)

    def test_fail_closed_against_real_registry(self):
        self.configure_v05()
        self.assertNotIn(self.b.AUTH_KEY, json.loads(REAL_REGISTRY.read_text())["authorizations"])
        with ExitStack() as st:
            self.stubs(st, None)  # real studio/terminal_loop_durations.json (enrols v03 only)
            with self.assertRaisesRegex(RuntimeError, "Refusing production render"):
                self.b.run_render(self.film, self.root / "j6325_render")
        self.assertEqual(self.validate_calls, [7])
        self.assertEqual(self.protected_seen, [], "no scratch guard/creation before the enrolment gate")
        self.assert_no_outputs()

    def test_unlocked_v05_contract(self):
        self.configure_v05()
        b = self.b
        reg = self.temp_registry()
        with ExitStack() as st:
            self.stubs(st, reg)
            b.run_render(self.film, self.root / "j6325_render")
        self.assertEqual(self.validate_calls, [7])
        out = self.exports / "v05"
        self.assertTrue(out.is_dir())
        self.assertEqual(self.v03_sentinel.read_text(), "v03 must survive\n")
        self.assertEqual(sorted(p.name for p in (self.exports / "v03").iterdir()), ["SENTINEL_v03_master.txt"])
        for name in ("cuts_v05.json", "pool_v05.json", "terminal_loop_v05.json",
                     "034_short05_pluto_reclassify_v05.mp4", "034_short05_pluto_reclassify_v05_meta.json",
                     b.GRAPHIC_NAME):
            self.assertTrue((out / name).exists(), name)
        for stale in ("cuts_v03.json", "pool_v03.json", "terminal_loop_v03.json"):
            self.assertFalse((out / stale).exists(), stale)
        cuts = json.loads((out / "cuts_v05.json").read_text())
        self.assertEqual(len(cuts) - 1, 7)
        self.assertEqual(cuts[1]["source"], str(self.film / b.R02_OBS_FINAL_REL))
        decl = json.loads((out / "terminal_loop_v05.json").read_text())
        self.assertEqual(decl["duration_authorization"], "034_short05_pluto_reclassify_v05")
        self.assertEqual(decl["cut"], 7)
        meta = json.loads((out / "034_short05_pluto_reclassify_v05_meta.json").read_text())
        self.assertEqual(meta["id"], "034_short05_pluto_reclassify_v05")
        self.assertEqual(meta["loop_contract"]["declaration_file"], "terminal_loop_v05.json")
        self.assertEqual(meta["loop_contract"]["authorization_key"], "034_short05_pluto_reclassify_v05")
        audit = meta["window_4_8s_audit"]
        self.assertIn("R02 (2.467-4.70 s) ESO/B. Tafreshi Paranal Auxiliary Telescope", audit)
        self.assertIn("R03 (4.70-9.30 s) own animated Kuiper Belt 30-50 AU graphic", audit)
        self.assertNotIn("R02b", audit)
        self.assertEqual(meta["r02_credit"], b.R02_CREDIT)
        self.assertEqual(meta["r02_credit"]["start_frame"], 74)
        self.assertEqual(meta["r02_credit"]["end_frame_excl"], 141)
        self.assertEqual(meta["r02_source"]["path"], "<film>/" + b.R02_OBS_FINAL_REL)
        # Canonical R02 source is protected from scratch overlap.
        self.assertEqual(len(self.protected_seen), 2)
        flat = [str(p) for p in self.protected_seen[0]]
        self.assertIn(str(self.film / b.R02_OBS_FINAL_REL), flat)
        self.assertIn(str(out), flat)
        self.assertEqual(self.r02.read_bytes(), b"fake ESO paranal bytes\n")

    def test_v05_credit_overlay_frame_exact(self):
        self.configure_v05()
        b = self.b
        cmd = b.master_mux_cmd(Path("/p.mp4"), [b.credit_overlay(Path("/c.png"))], Path("/a.wav"), Path("/o.mp4"))
        self.assertIn("between(n,74,140)", ";".join(cmd))

    def unlocked_reject(self, scratch: Path):
        reg = self.temp_registry()
        with ExitStack() as st:
            self.stubs(st, reg)
            with self.assertRaises(self.b.UnsafeScratchError):
                self.b.run_render(self.film, scratch)
        self.assertEqual(self.v03_sentinel.read_text(), "v03 must survive\n")
        self.assertEqual(self.r02.read_bytes(), b"fake ESO paranal bytes\n")

    def test_v05_existing_export_dir_refused(self):
        self.configure_v05()
        (self.exports / "v05").mkdir()
        keep = self.exports / "v05" / "KEEP.txt"
        keep.write_text("keep\n")
        self.unlocked_reject(self.root / "j6325_render")
        self.assertEqual(keep.read_text(), "keep\n")
        self.assertEqual(list(self.root.iterdir()), [])

    def test_v05_film_root_scratch_refused(self):
        self.configure_v05()
        self.unlocked_reject(self.film)
        self.assert_no_outputs()

    def test_v05_symlink_alias_scratch_refused(self):
        self.configure_v05()
        alias = self.root / "film_alias"
        alias.symlink_to(self.film, target_is_directory=True)
        self.unlocked_reject(alias / "new_scratch")
        self.assertFalse(os.path.lexists(self.exports / "v05"))
        self.assertFalse(os.path.lexists(self.film / "new_scratch"))

    def test_v05_scratch_inside_canonical_source_dir_refused(self):
        self.configure_v05()
        alias = self.root / "r02_alias"
        alias.symlink_to(self.r02.parent, target_is_directory=True)
        self.unlocked_reject(alias / "new_scratch")
        self.assertFalse(os.path.lexists(self.exports / "v05"))

    def test_v05_hash_mismatch_refused(self):
        # Fake bytes against the real canonical sha256: configure refuses before any gate or output.
        with self.assertRaisesRegex(RuntimeError, "hash mismatch"):
            self.configure_v05(real_sha=True)
        self.assertIsNone(self.b.R02_OBS_SOURCE)
        self.assert_no_outputs()

    def test_v05_hash_mismatch_refused_via_cli(self):
        argv = ["builder", "--mode", "render", "--cut-version", "v05", "--film", str(self.film),
                "--scratch", str(self.root / "j6325_render")]
        with patch.object(sys, "argv", argv), self.assertRaisesRegex(RuntimeError, "hash mismatch"):
            self.b.main()
        self.assert_no_outputs()

    def test_v05_render_rejects_noncanonical_r02_source(self):
        other = Path(self.tmp.name) / "copy.mp4"
        other.write_bytes(self.r02.read_bytes())
        self.b.R02_OBS_SHA = sha(self.r02)
        argv = ["builder", "--mode", "render", "--cut-version", "v05", "--film", str(self.film),
                "--r02-source", str(other), "--scratch", str(self.root / "j6325_render")]
        with patch.object(sys, "argv", argv), self.assertRaises(SystemExit) as cm:
            self.b.main()
        self.assertNotEqual(cm.exception.code, 0)
        self.assert_no_outputs()

    def test_v05_render_fail_closed_via_cli(self):
        self.b.R02_OBS_SHA = sha(self.r02)
        argv = ["builder", "--mode", "render", "--cut-version", "v05", "--film", str(self.film),
                "--scratch", str(self.root / "j6325_render")]
        with ExitStack() as st:
            self.stubs(st, None)
            with patch.object(sys, "argv", argv), self.assertRaisesRegex(RuntimeError, "Refusing production render"):
                self.b.main()
        self.assert_no_outputs()

    def test_v03_render_paths_unchanged(self):
        b = self.b
        shutil.move(str(self.exports / "v03"), str(self.exports / "v03_old"))
        reg = self.temp_registry()
        with ExitStack() as st:
            self.stubs(st, reg)
            b.run_render(self.film, self.root / "j6325_v03")
        self.assertEqual(self.validate_calls, [8])
        out = self.exports / "v03"
        meta = json.loads((out / "034_short05_pluto_reclassify_v03_meta.json").read_text())
        self.assertEqual(meta["loop_contract"]["declaration_file"], "terminal_loop_v03.json")
        self.assertEqual(meta["window_4_8s_audit"],
                         "R02 (2.467-4.70 s) + R02b (4.70-5.50 s) contiguous native Lanczos flyby strip + "
                         "R03 (5.50-9.30 s) own animated Kuiper Belt 30-50 AU graphic.")
        self.assertNotIn("r02_credit", meta)
        for name in ("cuts_v03.json", "pool_v03.json", "terminal_loop_v03.json"):
            self.assertTrue((out / name).exists(), name)
        self.assertFalse((self.exports / "v05").exists())


if __name__ == "__main__":
    unittest.main()
