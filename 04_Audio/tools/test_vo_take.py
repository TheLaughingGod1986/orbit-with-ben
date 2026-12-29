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



class VoicePresets(unittest.TestCase):
    def test_per_channel_long_defaults_and_locked_voice(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for channel, speed, stability in (("owb", 1.0, 0.0), ("ww2", .98, .5), ("hos", .98, .5)):
                name, settings = vo_take.select_voice_preset(pathlib.Path(d), script=True, channel=channel, tests={})
                self.assertEqual((name, settings["speed"], settings["stability"]), ("long", speed, stability))
        self.assertEqual(vo_take.VOICE_ID, "kDch6ACCIpqgQ0NsU9kk")
        self.assertEqual(vo_take.MODEL_ID, "eleven_v3")

    def test_text_legacy_existing_take_and_override(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            self.assertEqual(vo_take.select_voice_preset(out, script=False, channel="hos")[0], "legacy")
            (out / "old_TAKE.json").write_text(json.dumps({"settings": {"speed": 1.04, "stability": .34}}))
            name, settings = vo_take.select_voice_preset(out, script=True, channel="owb")
            self.assertEqual((name, settings["speed"]), ("legacy", 1.04))
            self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="owb", override="long")[0], "long")
            self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="owb", override="legacy")[0], "legacy")
            self.assertEqual(vo_take.select_voice_preset(out, script=False, channel="hos", override="long")[0], "long")

    def test_sample_receipt_is_not_a_film_pace_lock(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            (out / "sample_TAKE.json").write_text(json.dumps({"sample_preset": "control", "settings": {"speed": 1.04}}))
            self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="hos")[0], "long")

    def test_channel_inference_and_explicit_override(self):
        self.assertEqual(vo_take.infer_channel(pathlib.Path("/tmp/ww2/02_Video-Projects/001/02_Voiceover")), "ww2")
        self.assertEqual(vo_take.infer_channel(pathlib.Path("/tmp/History Of Science/02_Voiceover")), "hos")
        self.assertEqual(vo_take.infer_channel(pathlib.Path("/tmp/ww2/out"), "owb"), "owb")

    def test_cli_script_text_file_and_override_no_spend(self):
        import contextlib, io, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            script = out / "script.md"
            script.write_text("A spoken line.")
            args = ["--out", d, "--stem", "new", "--order", "test", "--dry-run"]
            for source, preset in ((["--script", str(script), "--channel", "hos"], "long"),
                                   (["--text-file", str(script)], "legacy"),
                                   (["--text", "A line.", "--voice-preset", "long", "--channel", "hos"], "long")):
                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(vo_take.main(args + source), 0)
                self.assertIn("preset:" + preset, stdout.getvalue())

    def test_storyteller_requires_tags_and_keeps_tagged_prose(self):
        import contextlib, io, tempfile
        with tempfile.TemporaryDirectory() as d:
            script = pathlib.Path(d) / "script.md"
            script.write_text("No tags here.")
            args = ["--script", str(script), "--out", d, "--stem", "new", "--channel", "owb", "--order", "test", "--dry-run"]
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    vo_take.main(args)
            script.write_text("[curious] A real question.\n\n[CHAPTER CARD: Next]\n[thoughtful] A real answer.")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(vo_take.main(args), 0)
            chapters = vo_take.spoken_chapters(script.read_text())
            self.assertEqual(len(chapters), 2)
            self.assertEqual(vo_take.strip_v3_audio_tags(chapters[0]["text"]), "A real question.")

class SpecialFilms(unittest.TestCase):
    def test_first_foh_storyteller_second_natural_and_legacy_skipped(self):
        import tempfile, json
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            state = out / "tests.json"
            state.write_text(json.dumps({"ww2": {"remaining": 1}}))
            with patch.object(vo_take, "VOICE_TESTS_PATH", state):
                self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="ww2")[0], "storyteller")
                (out / "old_TAKE.json").write_text(json.dumps({"settings": {"speed": 1.04}}))
                self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="ww2")[0], "legacy")
                (out / "old_TAKE.json").unlink()
                vo_take.consume_voice_test()
                self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="ww2")[0], "long")
                self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="ww2")[1]["speed"], .98)

    def test_sleep_journey_and_status_calm_refuse_storyteller(self):
        import tempfile, json
        with tempfile.TemporaryDirectory() as d:
            for name in ("_sleep_video_01", "J01_Journey", "099_Calm"):
                out = pathlib.Path(d) / "02_Video-Projects" / name
                out.mkdir(parents=True)
                if name == "099_Calm":
                    (out / "status.json").write_text(json.dumps({"format": "calm"}))
                self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="owb")[1]["speed"], .98)
                self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="owb", override="warm_slower")[1]["speed"], .95)
                with self.assertRaisesRegex(ValueError, "never use storyteller"):
                    vo_take.select_voice_preset(out, script=True, channel="owb", override="storyteller")



class SettingsReceipts(unittest.TestCase):
    def test_speak_records_history_applied_settings_without_inventing_them(self):
        import json, tempfile, types
        from unittest.mock import patch
        calls = []
        def request(method, path, token, mode, **kw):
            calls.append((method, path, kw))
            if method == "POST":
                return 200, b"audio", {"history-item-id": "test-history"}
            return 200, json.dumps({"settings": {"stability": .5, "speed": .98}, "model_id": "eleven_v3"}).encode(), {}
        with tempfile.TemporaryDirectory() as d, patch.dict(sys.modules, {"el_client": types.SimpleNamespace(request=request)}):
            settings = {"speed": .98, "stability": .5}
            meta = vo_take.speak("unused", "unused", "test words", pathlib.Path(d) / "take.mp3", settings)
        self.assertEqual(calls[0][2]["data"]["voice_settings"], settings)
        self.assertEqual(meta["settings_sent"], settings)
        self.assertEqual(meta["applied_settings"], settings)
        self.assertIn(vo_take.VOICE_ID, calls[0][1])

    def test_take_and_ledger_record_selected_and_applied_settings(self):
        import contextlib, io, json, tempfile, types
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            ledger = out / "ledger.jsonl"
            script = out / "script.md"
            script.write_text("A spoken line.")
            settings = vo_take.CHANNEL_LONG_SETTINGS["hos"]
            def fake_speak(token, mode, text, dest, voice_settings):
                self.assertEqual(voice_settings, settings)
                dest.write_bytes(b"x" * 10001)
                return {"settings_sent": dict(voice_settings), "applied_settings": {"speed": .98, "stability": .5}, "history_item_id": "test-history"}
            def fake_ff(*args, **kwargs):
                pathlib.Path(args[-1]).write_bytes(b"audio")
            with patch.dict(sys.modules, {"el_auth": types.SimpleNamespace(load_token=lambda **kw: ("unused", "unused"))}), \
                 patch.object(vo_take, "speak", side_effect=fake_speak), \
                 patch.object(vo_take, "credits", return_value={"remaining": 10000, "used": 0, "limit": 10000}), \
                 patch.object(vo_take, "ff", side_effect=fake_ff), \
                 patch.object(vo_take, "scribe", return_value="A spoken line."), \
                 patch.object(vo_take, "duration", return_value=1.0), \
                 patch.object(vo_take, "loudness", return_value={"lufs_integrated": -20}), \
                 patch.object(vo_take.time, "sleep"), \
                 patch.object(vo_take.subprocess, "run"), \
                 patch.object(vo_take, "LEDGER", ledger), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(vo_take.main(["--script", str(script), "--channel", "hos", "--out", d, "--stem", "new", "--order", "test"]), 0)
            take = json.loads((out / "new_TAKE.json").read_text())
            row = json.loads(ledger.read_text())
            self.assertEqual(take["settings_sent"], settings)
            self.assertEqual(row["settings_sent"], settings)
            self.assertEqual(row["settings_applied"], {"speed": .98, "stability": .5})
            self.assertEqual(take["settings_applied"], row["settings_applied"])


class CreditAccounting(unittest.TestCase):
    @staticmethod
    def call(delta=44, ident="history"):
        return {"history_item_id": ident, "history_char_delta": delta,
                "history_model_id": vo_take.MODEL_ID}

    def test_last_ten_median_margin_and_no_history_fallback(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as d:
            ledger = pathlib.Path(d) / "ledger.jsonl"
            self.assertEqual(vo_take.estimate_credits(100, ledger)["hard_stop_credits"], 100)
            rows = [{"at": f"2026-12-{i:02d}", "chars": 100,
                     "api_calls": [self.call(100 if i == 1 else 44, str(i))]}
                    for i in range(1, 12)]
            # A missing/reset/header-only/partial receipt never trains the estimator.
            rows += [{"at": "2026-12-30", "chars": 100, "api_calls": [self.call(-10)]},
                     {"at": "2026-12-30", "chars": 100, "chapter_count": 2,
                      "api_calls": [self.call(90)]}]
            ledger.write_text("\n".join(json.dumps(r) for r in reversed(rows)) + "\ninvalid\n")
            estimate = vo_take.estimate_credits(100, ledger)
            self.assertEqual(estimate["samples"], 10)
            self.assertEqual(estimate["expected_billed_credits"], 49)
            self.assertEqual(estimate["hard_stop_credits"], 100)
            self.assertIn("STOP", vo_take.spend_check(10099, estimate["hard_stop_credits"], 10000))
            self.assertIsNone(vo_take.spend_check(10100, estimate["hard_stop_credits"], 10000))

    def test_incomplete_reset_duplicate_and_wrong_model_not_settled(self):
        self.assertEqual(vo_take.billed_calls([self.call(44)], 1), 44)
        self.assertEqual(vo_take.billed_calls([], 0), 0)
        for calls, count in (([self.call(None)], 1), ([self.call(-1)], 1),
                             ([self.call(True)], 1), ([self.call()], 2),
                             ([self.call(), self.call()], 2),
                             ([{**self.call(), "history_model_id": "other"}], 1),
                             ([{"character_cost_header": "44"}], 1)):
            self.assertIsNone(vo_take.billed_calls(calls, count))

    def test_dry_run_never_loads_auth_and_prints_billing(self):
        import contextlib, io, tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d, patch.object(vo_take, "credits", side_effect=AssertionError("API")):
            ledger = pathlib.Path(d) / "empty.jsonl"
            with patch.object(vo_take, "LEDGER", ledger), contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(vo_take.main(["--text", "Hello", "--out", d, "--stem", "test",
                                               "--order", "J7359", "--floor", "10000", "--dry-run"]), 0)
            self.assertIn("Expected billed credits: 5", output.getvalue())
            self.assertIn("reserve: 10000", output.getvalue())
            self.assertFalse(ledger.exists())

    def test_real_path_logs_settled_or_provisional_and_cached_zero(self):
        import contextlib, io, json, tempfile, types
        from unittest.mock import patch
        for scenario in ("settled", "pending", "cached", "late"):
            with self.subTest(scenario=scenario), tempfile.TemporaryDirectory() as d:
                out = pathlib.Path(d)
                ledger = out / "ledger.jsonl"
                settings = vo_take.LEGACY_VOICE_SETTINGS
                def fake_speak(token, mode, text, dest, voice_settings):
                    dest.write_bytes(b"x" * 10001)
                    return {**self.call(2 if scenario == "settled" else None),
                            "settings_sent": settings}
                def fake_ff(*args, **kwargs):
                    pathlib.Path(args[-1]).write_bytes(b"audio")
                if scenario == "cached":
                    parts = out / "parts" / "new"
                    parts.mkdir(parents=True)
                    (parts / "ch00.mp3").write_bytes(b"x" * 10001)
                    (parts / "ch00_CALL.json").write_text(json.dumps({
                        **self.call(2), "settings_sent": settings,
                        "text_sha256": vo_take.hashlib.sha256(b"Hello").hexdigest()}))
                with patch.dict(sys.modules, {"el_auth": types.SimpleNamespace(load_token=lambda **kw: ("unused", "unused"))}), \
                     patch.object(vo_take, "speak", side_effect=fake_speak) as speak, \
                     patch.object(vo_take, "credits", return_value={"remaining": 20000, "used": 0, "limit": 20000}), \
                     patch.object(vo_take, "fetch_applied_settings", return_value={"character_count_change": 2, "model_id": vo_take.MODEL_ID} if scenario == "late" else {}), \
                     patch.object(vo_take, "ff", side_effect=fake_ff), \
                     patch.object(vo_take, "scribe", return_value="Hello"), \
                     patch.object(vo_take, "duration", return_value=1.0), \
                     patch.object(vo_take, "loudness", return_value={"lufs_integrated": -20}), \
                     patch.object(vo_take.time, "sleep"), \
                     patch.object(vo_take.subprocess, "run") as run, \
                     patch.object(vo_take, "LEDGER", ledger), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(vo_take.main(["--text", "Hello", "--out", d, "--stem", "new", "--order", "J7359", "--floor", "10000"]), 0)
                billing = json.loads((out / "new_TAKE.json").read_text())["billing"]
                expected = {"settled": 2, "pending": 5, "cached": 0, "late": 2}[scenario]
                self.assertEqual(billing["spend_credits"], expected)
                self.assertEqual(billing["settled"], scenario != "pending")
                self.assertEqual(json.loads(ledger.read_text())["billing"], billing)
                command = run.call_args.args[0]
                self.assertEqual(command[command.index("--amount") + 1], str(expected))
                if scenario == "cached":
                    speak.assert_not_called()

if __name__ == "__main__":
    unittest.main()
