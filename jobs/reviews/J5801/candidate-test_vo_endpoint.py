"""Read-only census replay plus local synthetic audio. No model, network or VO."""
import contextlib
import io
import json
import runpy
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import vo_check
import vo_endpoint as endpoint

FILM = TOOLS.parents[2] / "02_Video-Projects/011_Surgery-Before-Anaesthesia"
VO = FILM / "02_Voiceover"
DATA = json.loads((VO / "J5705/DIAGNOSIS_EVIDENCE.json").read_text())


class Evidence(unittest.TestCase):
    def test_every_frame_at_join(self):
        trace = DATA["j5677_meas_stride10_bug_repro_16k"]
        levels = [-240] * 90 + list(trace.values()) + [-240] * 150
        window = endpoint.around_join(levels, 100)
        self.assertEqual(len(window), 200)
        self.assertEqual(window[70:83], list(trace.values()))
        self.assertEqual(window[79], -27.46)

    def test_join_script(self):
        audio = struct.pack("<h", 512) * (16000 * 80)
        buf = io.StringIO()
        with patch.object(subprocess, "check_output", return_value=audio), contextlib.redirect_stdout(buf):
            runpy.run_path(str(VO / "J5677/meas.py"))
        rows = [s for s in buf.getvalue().splitlines() if s.startswith("combined ")]
        self.assertEqual(len(rows), 200)
        self.assertTrue(rows[79].startswith("combined 77.35s"))

    def test_original_chapters(self):
        census = DATA["nas_eleven_v3_chapter_census"]["rows"]
        self.assertEqual(len(census), 29)
        self.assertEqual(sum(r["trailing_below_minus45_s"] < .15 for r in census), 26)
        rows = [r for r in census if r["path"].startswith("011_")]
        boundaries = DATA["orig_chapter_boundaries_48k2ch"]
        self.assertEqual(len(rows), 5)
        self.assertEqual(len(boundaries), 5)
        words = json.loads((VO / "stt/hos_011_vo_v01/stt_raw.json").read_text())["words"]
        script = FILM / "01_Script/surgery_script_master_v02.md"
        offset = 0
        for part, boundary in enumerate(boundaries, 1):
            name = boundary["chapter"]
            row = next(r for r in rows if r["path"].endswith(f"/{name}.mp3"))
            self.assertFalse(row["passes_150ms_gate"])
            duration = row["duration_s"]
            self.assertAlmostEqual(offset + duration, boundary["end_frame"] / 48000)
            word = [w for w in words if w["type"] == "word" and offset <= w["start"] < boundary["end_s"]][-1]
            expected = vo_check.final_token(vo_check.script_lines(script, part)[-1])
            for channels, db in [(1, row["last_10ms_rms_db_native"]),
                                 (2, boundary["last_10ms_rms_db_48k2ch"])]:
                with self.subTest(chapter=name, channels=channels):
                    # Census records levels and lengths, not frame headers.
                    # J2286 verified these takes. Exercise file checks separately.
                    metrics = dict(complete=True, duration=duration, channels=channels,
                                   last_10ms_db=[db] * channels)
                    result = endpoint.check(metrics, expected, vo_check.final_token(word["text"]),
                                            word["start"] - offset, word["end"] - offset)
                    self.assertEqual(result["fails"], [])
                    self.assertEqual(bool(result["warns"]), db > -25)
            offset = boundary["end_s"] + .7

    def test_take02(self):
        data = DATA["mp3_and_decoder_comparison"]["take02"]
        pair = {}
        for fmt, key, db in [("mp3", "ffmpeg_native_44k1_mono", -34.07), ("wav", "ffmpeg_48k_stereo", -37.08)]:
            m = data[key]
            self.assertEqual(m["last_10ms_rms_db"], db)
            metrics = dict(complete=True, duration=m["duration_s"], channels=m["channels"],
                           last_10ms_db=[db] * m["channels"])
            pair[fmt] = dict(metrics, last_samples=m["last_frame_samples"])
        with patch.object(endpoint, "measure_pair", return_value=pair), patch.object(wave, "open") as src:
            src.return_value.__enter__.return_value.readframes.return_value = bytes(4)
            report = runpy.run_path(str(VO / "J5702/measure_local.py"))["report"](VO, VO / "source.wav")
        for m in report["endpoints"].values():
            self.assertEqual(m["fails"], [])
            self.assertEqual(m["heard"], "earlier")
            self.assertNotIn("decay_pass", m)
        self.assertAlmostEqual(report["splice_jump"]["dbfs"], -46.17, delta=.01)

    def test_gate_rejects_bad_evidence(self):
        m = dict(complete=True, channels=2, duration=1, last_10ms_db=[-40, -25])
        def fails(metrics=m, heard="sleep", start=.55, end=.98):
            return endpoint.check(metrics, "sleep", heard, start, end)["fails"]
        self.assertFalse(fails())
        self.assertTrue(fails(dict(m, complete=False)))
        self.assertTrue(fails(heard=""))
        self.assertTrue(fails(heard="asleep"))
        self.assertTrue(fails(start=.97))
        self.assertTrue(fails(end=None))
        self.assertTrue(fails(end=1.2))
        self.assertTrue(fails(dict(m, duration=10), end=7))
        self.assertTrue(fails(dict(m, last_10ms_db=[-40, -24.99])))
        self.assertTrue(fails(dict(m, channels=1, last_10ms_db=[-15])))


class Audio(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.wav = self.folder / "pickup.wav"

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg required")
    def test_native_decode_and_frame_truncation(self):
        mp3 = self.wav.with_suffix(".mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                        "sine=frequency=500:sample_rate=44100:duration=0.8",
                        "-c:a", "libmp3lame", "-b:a", "128k", str(mp3)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ar", "48000",
                        "-ac", "2", str(self.wav)], check=True)
        pair = endpoint.measure_pair(mp3, self.wav)
        native, stereo = pair["mp3"], pair["wav"]
        self.assertEqual((native["sample_rate"], native["channels"], native["frames"]), (44100, 1, 35280))
        self.assertEqual((stereo["sample_rate"], stereo["channels"], stereo["frames"]), (48000, 2, 38400))
        self.assertAlmostEqual(native["last_10ms_db"][0] - stereo["last_10ms_db"][0], 3.01, delta=.05)
        # Even an internally valid WAV cannot substitute for the full decode.
        with wave.open(str(self.wav), "wb") as out:
            out.setparams((2, 2, 48000, 0, "NONE", ""))
            out.writeframes(bytes(480 * 4))
        with self.assertRaisesRegex(ValueError, "lengths disagree"):
            endpoint.measure_pair(mp3, self.wav)
        data = mp3.read_bytes()
        for cut in (1, 418):
            mp3.write_bytes(data[:-cut])
            with self.assertRaises(ValueError):
                endpoint.measure(mp3)

    def test_true_eof_and_partial_wav(self):
        with wave.open(str(self.wav), "wb") as out:
            out.setparams((2, 2, 48000, 0, "NONE", ""))
            out.writeframes(bytes(480 * 4) + struct.pack("<hh", 0, 20000) * 240)
        m = endpoint.measure(self.wav)
        self.assertGreater(m["last_10ms_db"][1], -10)
        self.wav.write_bytes(self.wav.read_bytes()[:-1])
        with self.assertRaises(ValueError):
            endpoint.measure(self.wav)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
    def test_cli_requires_timed_last_word(self):
        script = self.folder / "script.md"
        script.write_text("## PART 01\nSleep.")
        with wave.open(str(self.wav), "wb") as out:
            out.setparams((2, 2, 48000, 0, "NONE", ""))
            out.writeframes(struct.pack("<hh", 2400, 2400) * 43200 + struct.pack("<hh", 600, 600) * 4800)
        for words, status in [([(.6, "Sleep.", .98)], 0), ([(.97, "Sleep.", .98)], 1),
                              ([], 1), ("unavailable", 1)]:
            buf = io.StringIO()
            args = ["vo_check.py", str(self.wav), "--script", str(script), "--part", "1", "--json"]
            with patch.object(sys, "argv", args), patch.object(vo_check, "transcribe", return_value=words), \
                    contextlib.redirect_stdout(buf):
                self.assertEqual(vo_check.main(), status, buf.getvalue())
            self.assertEqual(json.loads(buf.getvalue())["endpoints"]["wav"]["natural_trailing_below_minus45_s"], 0)


if __name__ == "__main__":
    unittest.main()
