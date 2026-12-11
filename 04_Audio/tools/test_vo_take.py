import pathlib, subprocess, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vo_take  # noqa: E402

SCRIPT = """# Title

Open line one.
Open line two.

[VISUAL MUST: not spoken]
[TEACH: not spoken]

[CHAPTER CARD: First Act]

Para one.

Para two continues
on a second line.

[SUBSCRIBE BEAT]
We make one of these every week.

<!-- HOOK ESCALATION -->
"""


class Chapters(unittest.TestCase):
    def test_prose_only_split_at_cards(self):
        ch = vo_take.spoken_chapters(SCRIPT)
        self.assertEqual([c["title"] for c in ch], ["open", "First Act"])
        self.assertEqual(ch[0]["text"], "Open line one. Open line two.")
        self.assertEqual(ch[1]["text"], "Para one.\n\nPara two continues on a second line.\n\nWe make one of these every week.")

    def test_matches_hand_built_026_parts(self):
        root = pathlib.Path(__file__).resolve().parents[2]
        try:
            md = subprocess.check_output(["git", "-C", str(root), "show",
                "c7ced8c:02_Video-Projects/026_How-Far-Is-The-Nearest-Star/01_Script/nearest_star_script_master_v01.md"],
                text=True, stderr=subprocess.DEVNULL)
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.skipTest("026 LOCK commit not in this checkout")
        parts = root / "02_Video-Projects/026_How-Far-Is-The-Nearest-Star/02_Voiceover/parts"
        ch = vo_take.spoken_chapters(md)
        self.assertEqual(len(ch), 6)
        for i, c in enumerate(ch):
            ref = sorted(parts.glob(f"nearest_star_vo_v01_ch{i:02d}_*.txt"))[0].read_text().strip()
            self.assertEqual(c["text"], ref)


class Checks(unittest.TestCase):
    def test_diff_ignores_punctuation(self):
        d = vo_take.script_diff("Next week: what if Earth stopped spinning?", "Next week, what if Earth stopped spinning?")
        self.assertTrue(d["exact_match"])
        self.assertEqual(d["match_rate_pct"], 100.0)

    def test_diff_reports_mismatch(self):
        d = vo_take.script_diff("a cherry far away", "a grapefruit far away")
        self.assertFalse(d["exact_match"])
        self.assertEqual(d["mismatches"], [{"op": "replace", "script": ["cherry"], "scribe": ["grapefruit"]}])

    def test_verdict(self):
        good = {"exact_match": False, "match_rate_pct": 98.6}
        self.assertEqual(vo_take.verdict(good, -20.6), "PASS")
        self.assertEqual(vo_take.verdict({"exact_match": False, "match_rate_pct": 90.0}, -20.0), "REVIEW")
        self.assertTrue(vo_take.verdict(good, -50.0).startswith("FAIL"))
        self.assertTrue(vo_take.verdict(good, None).startswith("FAIL"))

    def test_floor(self):
        self.assertIsNone(vo_take.spend_check(77_155, 6_300, 50_000))
        self.assertIn("STOP", vo_take.spend_check(52_000, 6_300, 50_000))
        self.assertIsNone(vo_take.spend_check(None, 6_300, 50_000))

    def test_cli_needs_order_and_refuses_existing_stem(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(vo_take.main(["--text", "hi", "--out", d, "--stem", "x", "--dry-run"]), 2)
            self.assertEqual(vo_take.main(["--text", "hi", "--out", d, "--stem", "x", "--order", "1", "--dry-run"]), 0)
            (pathlib.Path(d) / "x.mp3").write_bytes(b"")
            self.assertEqual(vo_take.main(["--text", "hi", "--out", d, "--stem", "x", "--order", "1", "--dry-run"]), 2)


class Loudness(unittest.TestCase):
    STDERR = ("[Parsed_ebur128_1] t: 0.1  TARGET:-23 LUFS  M: -70.0 S:-120.7  I: -70.0 LUFS  LRA:   0.0 LU\n"
              "[Parsed_ebur128_1] t: 5.9  TARGET:-23 LUFS  M: -19.9 S: -19.8  I: -19.8 LUFS  LRA:   1.2 LU\n"
              "[Parsed_volumedetect_0] mean_volume: -22.9 dB\n[Parsed_volumedetect_0] max_volume: -3.7 dB\n"
              "[Parsed_ebur128_1] Summary:\n  Integrated loudness:\n    I:         -19.7 LUFS\n    Threshold: -29.9 LUFS\n")

    def test_integrated_is_the_summary_not_the_first_frame(self):
        loud = vo_take.parse_loudness(self.STDERR)
        self.assertEqual(loud, {"lufs_integrated": -19.7, "mean_volume_db": -22.9, "max_volume_db": -3.7})

    def test_real_ffmpeg_tone(self):
        import shutil, tempfile
        if not shutil.which("ffmpeg"):
            self.skipTest("no ffmpeg")
        with tempfile.TemporaryDirectory() as d:
            wav = pathlib.Path(d) / "tone.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=440:duration=4",
                            "-ac", "2", "-ar", "48000", str(wav)], check=True)
            lufs = vo_take.loudness(wav)["lufs_integrated"]
            self.assertGreater(lufs, -35)     # a full-scale/8 sine is about -21 LUFS, never the -70 frame value
            self.assertTrue(vo_take.verdict({"exact_match": True, "match_rate_pct": 100.0}, lufs) == "PASS")

    def test_rescore_rewrites_verdict_without_spend(self):
        import json, shutil, tempfile
        if not shutil.which("ffmpeg"):
            self.skipTest("no ffmpeg")
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=440:duration=4",
                            "-ac", "2", "-ar", "48000", str(d / "x.wav")], check=True)
            (d / "x_TAKE.json").write_text(json.dumps({"vo_check": "FAIL (silent or near-silent)",
                                                       "scribe": {"exact_match": False, "match_rate_pct": 98.9}}))
            self.assertEqual(vo_take.main(["--rescore", "--out", str(d), "--stem", "x"]), 0)
            take = json.loads((d / "x_TAKE.json").read_text())
            self.assertEqual(take["vo_check"], "PASS")
            self.assertIn("rescored_at", take)


class SamplerMode(unittest.TestCase):
    def test_presets_keep_voice_locked_and_valid_v3_stability(self):
        import orbit_voice
        self.assertEqual(orbit_voice.VOICE_ID, "kDch6ACCIpqgQ0NsU9kk")
        self.assertEqual(orbit_voice.MODEL_ID, "eleven_v3")
        for name in ("control", "storyteller", "natural", "warm_slower"):
            self.assertIn(name, orbit_voice.SAMPLE_PRESETS)
        self.assertEqual(orbit_voice.SAMPLE_PRESETS["storyteller"]["settings"]["stability"], 0.0)
        self.assertEqual(orbit_voice.SAMPLE_PRESETS["natural"]["settings"]["stability"], 0.5)
        self.assertEqual(orbit_voice.SAMPLE_PRESETS["warm_slower"]["settings"]["stability"], 0.5)
        self.assertIn(orbit_voice.SAMPLE_PRESETS["storyteller"]["settings"]["stability"], orbit_voice.V3_STABILITY_VALUES)

    def test_refuses_02_voiceover_and_routes_to_voice_test(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            base = pathlib.Path(d)
            bad1 = base / "02_Video-Projects" / "064_Test" / "02_Voiceover"
            bad2 = bad1 / "voice_test"
            self.assertEqual(
                vo_take.main(["--sample", "natural", "--text", "Hello world.", "--out", str(bad1),
                              "--stem", "t1", "--order", "J5533", "--dry-run"]),
                2,
            )
            self.assertEqual(
                vo_take.main(["--sample", "natural", "--text", "Hello world.", "--out", str(bad2),
                              "--stem", "t2", "--order", "J5533", "--dry-run"]),
                2,
            )
            self.assertEqual(vo_take.resolve_sample_out(base / "out"), base / "out" / "voice_test")
            self.assertEqual(vo_take.resolve_sample_out(base / "voice_test" / "J5533"), base / "voice_test" / "J5533")
            self.assertEqual(
                vo_take.main(["--sample", "storyteller", "--text", "[curious] Hello world.", "--out", str(base / "voice_test"),
                              "--stem", "t3", "--order", "J5533", "--dry-run"]),
                0,
            )

    def test_strip_v3_audio_tags_preserves_spoken_words(self):
        tagged = "[curious] On Mercury, why does water ice survive? [short pause] The ice hides in polar craters."
        plain = "On Mercury, why does water ice survive? The ice hides in polar craters."
        self.assertEqual(vo_take.strip_v3_audio_tags(tagged), plain)
        diff = vo_take.script_diff(vo_take.strip_v3_audio_tags(tagged), plain)
        self.assertTrue(diff["exact_match"])
        self.assertEqual(diff["match_rate_pct"], 100.0)

    def test_speak_records_sent_and_applied_settings_from_history(self):
        import json, tempfile
        from unittest import mock

        calls = []
        hist_attempts = 0

        def fake_request(method, path, token, mode, **kw):
            nonlocal hist_attempts
            calls.append((method, path, kw.get("data")))
            if method == "POST" and path.startswith("/v1/text-to-speech/"):
                return 200, b"FAKE_MP3", {"history-item-id": "hist123", "request-id": "req456", "character-cost": "10"}
            if method == "GET" and path == "/v1/history/hist123":
                hist_attempts += 1
                if hist_attempts == 1:
                    return 400, b'{"detail":"not ready"}', {}
                payload = {
                    "history_item_id": "hist123",
                    "request_id": "req456",
                    "model_id": "eleven_v3",
                    "output_format": "mp3_44100_128",
                    "settings": {"stability": 0.0},
                    "character_count_change_from": 100,
                    "character_count_change_to": 110,
                }
                return 200, json.dumps(payload).encode(), {}
            raise AssertionError(f"unexpected call {method} {path}")

        with tempfile.TemporaryDirectory() as d:
            dest = pathlib.Path(d) / "out.mp3"
            with mock.patch("el_client.request", side_effect=fake_request), mock.patch("vo_take.time.sleep"):
                sent = {"stability": 0.0, "similarity_boost": 0.78, "style": 0.55, "speed": 1.0, "use_speaker_boost": True}
                meta = vo_take.speak("tok", "api_key", "Hello", dest, voice_settings=sent)
            self.assertEqual(dest.read_bytes(), b"FAKE_MP3")
            self.assertEqual(hist_attempts, 2)
            self.assertEqual(meta["settings_sent"], sent)
            self.assertEqual(meta["applied_settings"], {"stability": 0.0})
            self.assertEqual(meta["history_item_id"], "hist123")
            self.assertEqual(meta["history_char_delta"], 10)
            self.assertIn("/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk", calls[0][1])


if __name__ == "__main__":
    unittest.main()
