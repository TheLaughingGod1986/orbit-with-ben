"""capability_probe: fresh known clips, graded answers, shell tools fail the probe; relay keeps a fresh probe."""
import datetime as dt
import json
import pathlib
import random
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import capability_probe as cp  # noqa: E402
import chief_relay as cr  # noqa: E402

T0 = dt.datetime(2026, 11, 5, 10, 0, tzinfo=dt.timezone.utc)
MEDIA = shutil.which("say") and shutil.which("ffmpeg")


def oracle(truth, tools=("read_file",), deaf=False, blind=False):
    """A fake worker that 'perceives' by being told the truth the probe stored."""
    def run(prompt, schema, cwd):
        if "transcript" in schema["properties"]:
            return ({"heard": not deaf, "transcript": "" if deaf else truth["phrase"]}, set(tools))
        if blind:
            return ({"watched": True, "direction": "left_to_right", "colours_in_order": ["red", "green", "blue"]}, set(tools))
        return ({"watched": True, "direction": truth["direction"], "colours_in_order": truth["order"]}, set(tools))
    return run


@unittest.skipUnless(MEDIA, "needs macOS say and ffmpeg")
class Probe(unittest.TestCase):
    def setUp(self):
        self.truth = {}
        self.mk_a, self.mk_v = cp.make_audio, cp.make_video

        def make_audio(d, rng):
            path, phrase = self.mk_a(d, rng)
            self.truth["phrase"] = phrase
            return path, phrase

        def make_video(d, rng):
            path, direction, order = self.mk_v(d, rng)
            self.truth.update(direction=direction, order=order)
            return path, direction, order
        cp.make_audio, cp.make_video = make_audio, make_video

    def tearDown(self):
        cp.make_audio, cp.make_video = self.mk_a, self.mk_v

    def test_a_worker_that_hears_and_watches_passes_both(self):
        available, evidence = cp.probe("gemini", oracle(self.truth), random.Random(1))
        self.assertEqual(available, ["audio_input", "moving_video_input"])
        self.assertIn("audio PASS", evidence)

    def test_a_wrong_motion_answer_fails_video_only(self):
        # 5 Nov 2026: agy heard the VO word for word but said a left-to-right square moved diagonally.
        rng = random.Random(7)
        available, evidence = cp.probe("gemini", oracle(self.truth, blind=True), rng)
        self.assertIn("audio_input", available)
        if (self.truth["direction"], self.truth["order"]) != ("left_to_right", ["red", "green", "blue"]):
            self.assertNotIn("moving_video_input", available)
            self.assertIn("video FAIL", evidence)

    def test_a_shell_tool_is_not_perception(self):
        available, evidence = cp.probe("gemini", oracle(self.truth, tools=("read_file", "run_command")), random.Random(2))
        self.assertEqual(available, [])
        self.assertIn("run_command", evidence)

    def test_not_hearing_fails_audio(self):
        available, _ = cp.probe("gemini", oracle(self.truth, deaf=True), random.Random(3))
        self.assertNotIn("audio_input", available)

    def test_make_video_draws_visible_coloured_square(self):
        with tempfile.TemporaryDirectory() as tmp:
            clip, _, _ = self.mk_v(tmp, random.Random(4))
            out = cp.subprocess.run(["ffmpeg", "-i", str(clip), "-vf", "signalstats,metadata=mode=print",
                                     "-frames:v", "1", "-f", "null", "-"], capture_output=True, text=True)
            self.assertRegex(out.stderr + out.stdout, r"lavfi\.signalstats\.SATMAX=[1-9]\d*")


class Grading(unittest.TestCase):
    def test_audio_match_ignores_case_and_punctuation(self):
        self.assertGreater(cp.audio_score("The violet kettle counted forty pebbles.", "the Violet kettle, counted forty pebbles"), 0.99)
        self.assertLess(cp.audio_score("The violet kettle counted forty pebbles.", "A quiet lantern beside the canal"), cp.AUDIO_PASS)
        self.assertLess(cp.audio_score("The violet kettle counted forty pebbles.", ""), cp.AUDIO_PASS)
        # 5 Nov 2026 live: agy really heard this one, with two slips
        self.assertGreaterEqual(cp.audio_score("The woollen teapot buried twelve pebbles beside the copper windmill.",
                                               "The woolen teapot buried twelve pebbles beside the copper wheel."), cp.AUDIO_PASS)


class RelayKeepsAFreshProbe(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.old = cr.STATE
        cr.STATE = self.tmp / "state"
        cr.d().mkdir(parents=True)

    def tearDown(self):
        cr.STATE = self.old
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_a_session_saying_none_does_not_wipe_a_fresh_probe(self):
        cr.record_capabilities("gemini", "audio_input", "probe: heard the clip", 60, T0, source="probe")
        cr.record_capabilities("gemini", "", "session start: no media probed", 30, T0 + dt.timedelta(minutes=5))
        rep = json.loads(cr.d("capabilities.json").read_text())["gemini"]
        self.assertEqual(rep["available"], ["audio_input"])
        self.assertEqual(rep["source"], "probe")
        self.assertIn("session start", rep["evidence"])

    def test_after_the_probe_expires_a_session_report_stands_and_keeps_last_shown(self):
        cr.record_capabilities("gemini", "audio_input", "probe: heard the clip", 60, T0, source="probe")
        cr.record_capabilities("gemini", "", "session start: none", 30, T0 + dt.timedelta(minutes=61))
        rep = json.loads(cr.d("capabilities.json").read_text())["gemini"]
        self.assertEqual(rep["available"], [])
        self.assertEqual(rep["last_shown"]["audio_input"], cr.iso(T0))


class RunnersCoverEveryMiniWorker(unittest.TestCase):
    def test_every_mini_worker_has_a_runner(self):
        import routing
        self.assertEqual(set(cp.RUNNERS), set(routing.MINI_WORKERS))

    def test_cursor_codex_and_claude_runners_parse_structured_replies_and_flag_shell_tools(self):
        from unittest.mock import MagicMock, patch
        cur_lines = "\n".join([
            json.dumps({"type": "tool_call", "tool_call": {"readToolCall": {}, "shellToolCall": {}, "toolCallId": "1"}}),
            json.dumps({"type": "result", "is_error": False, "result": '{"heard": true, "transcript": "hello"}'}),
        ])
        with patch.object(cp.subprocess, "run", return_value=MagicMock(returncode=0, stdout=cur_lines, stderr="")):
            ans, tools = cp.cursor_runner("p", cp.AUDIO_SCHEMA, "/tmp")
        self.assertEqual(ans, {"heard": True, "transcript": "hello"})
        self.assertEqual(tools, {"readToolCall", "shellToolCall"})
        self.assertEqual(set(tools) - cp.FILE_TOOLS, {"shellToolCall"})

        cl_lines = "\n".join([
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Read", "input": {}},
                {"type": "tool_use", "name": "StructuredOutput", "input": {"watched": False, "direction": "none", "colours_in_order": []}},
            ]}}),
            json.dumps({"type": "result", "is_error": False, "structured_output": {"watched": False, "direction": "none", "colours_in_order": []}}),
        ])
        with patch.object(cp.subprocess, "run", return_value=MagicMock(returncode=0, stdout=cl_lines, stderr="")):
            ans, tools = cp.claude_runner("p", cp.VIDEO_SCHEMA, "/tmp")
        self.assertEqual(ans["watched"], False)
        self.assertEqual(set(tools) - cp.FILE_TOOLS, set())

        fake = FakeAppServer(reply_text="", extra_item="commandExecution", turn_error="You hit your usage limit")
        old_find = cp._find_cli
        cp._find_cli = lambda env, name: "/fake/codex"
        try:
            ans, tools = cp.codex_runner("p", cp.AUDIO_SCHEMA, "/tmp", popen=fake)
        finally:
            cp._find_cli = old_find
        self.assertIn("usage limit", ans["_error"])
        self.assertEqual(set(tools) - cp.FILE_TOOLS, {"commandExecution"})

        agy_lines = "\n".join([
            json.dumps({"step_update": {"step_type": "tool", "tool_name": "read_file"}}),
            json.dumps({"event": "result", "result": {"structured_output": {"watched": True, "direction": "right_to_left",
                                                                            "colours_in_order": ["green", "yellow", "blue"]}}}),
        ])
        with patch.object(cp.subprocess, "run", return_value=MagicMock(returncode=0, stdout=agy_lines, stderr="")) as m_run:
            ans, tools = cp.agy_runner("p", cp.VIDEO_SCHEMA, "/tmp")
        called_cmd = m_run.call_args[0][0]
        self.assertIn("--model", called_cmd)
        self.assertEqual(called_cmd[called_cmd.index("--model") + 1], "gemini-4-neon-high")
        self.assertEqual(called_cmd[-2:], ["-p", "p"])
        self.assertEqual(ans["direction"], "right_to_left")
        self.assertEqual(tools, {"read_file"})



class FakeAppServer:
    """A mocked `codex app-server --stdio`: records what the probe sends, answers like 0.178.0 (J6161)."""
    def __init__(self, reply_text='{"heard": true, "transcript": "x"}', refuse_video=True, extra_item=None, turn_error=None):
        import io
        import queue
        self.sent, self.reply_text, self.refuse_video, self.extra_item = [], reply_text, refuse_video, extra_item
        self.turn_error = turn_error
        self.out = queue.Queue()
        self.argv = None
        test = self

        class In(io.StringIO):
            def write(self, s):
                for line in s.splitlines():
                    if line.strip():
                        test._on(json.loads(line))
                return len(s)

            def flush(self):
                pass

        class Out:
            def __iter__(self):
                while True:
                    item = test.out.get()
                    if item is None:
                        return
                    yield json.dumps(item) + "\n"
        self.stdin, self.stdout = In(), Out()

    def __call__(self, argv, **kw):
        self.argv, self.kw = argv, kw
        return self

    def _on(self, msg):
        self.sent.append(msg)
        method, mid = msg.get("method"), msg.get("id")
        if method == "initialize":
            self.out.put({"id": mid, "result": {}})
        elif method == "thread/start":
            self.out.put({"id": mid, "result": {"thread": {"id": "t1"}}})
        elif method == "turn/start":
            kinds = [i["type"] for i in msg["params"]["input"]]
            if "localVideo" in kinds and self.refuse_video:
                self.out.put({"id": mid, "error": {"code": -32600, "message": "Invalid request: unknown variant `localVideo`"}})
                return
            self.out.put({"id": mid, "result": {"turn": {"id": "u1"}}})
            if self.extra_item:
                self.out.put({"method": "item/started", "params": {"item": {"type": self.extra_item}}})
            if self.turn_error:
                self.out.put({"method": "turn/completed", "params": {"turn": {"status": "failed",
                                                                              "error": {"message": self.turn_error}}}})
                return
            self.out.put({"method": "item/completed", "params": {"item": {"type": "agentMessage", "text": self.reply_text}}})
            self.out.put({"method": "turn/completed", "params": {"turn": {"status": "completed"}}})

    def terminate(self):
        self.out.put(None)

    def wait(self, timeout=None):
        return 0


class CodexAttachesMedia(unittest.TestCase):
    """J6161: GPT 6.3 gets the clip natively (localAudio over app-server), never an 'Open <file>' prompt."""
    def setUp(self):
        self.old_find, self.old_env = cp._find_cli, cp.os.environ.pop("CODEX_PROBE_MODEL", None)
        cp._find_cli = lambda env, name: "/fake/codex"
        self.tmp = pathlib.Path(tempfile.mkdtemp())

    def tearDown(self):
        cp._find_cli = self.old_find
        if self.old_env is not None:
            cp.os.environ["CODEX_PROBE_MODEL"] = self.old_env
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_command_line_model_and_attachment(self):
        clip = self.tmp / "clip_a.wav"
        clip.write_bytes(b"RIFF")
        fake = FakeAppServer('{"heard": true, "transcript": "the copper teapot"}')
        ans, tools = cp.codex_runner("Listen to the attached clip", cp.AUDIO_SCHEMA, self.tmp, media=clip, popen=fake)
        self.assertEqual(fake.argv, ["/fake/codex", "app-server", "--stdio"])
        start = next(m for m in fake.sent if m.get("method") == "thread/start")["params"]
        self.assertEqual((start["model"], start["sandbox"], start["approvalPolicy"], start["ephemeral"]),
                         ("gpt-6.3-astra", "read-only", "never", True))
        turn = next(m for m in fake.sent if m.get("method") == "turn/start")["params"]
        self.assertEqual(turn["input"][1], {"type": "localAudio", "path": str(clip.resolve())})
        self.assertNotIn("Open ", turn["input"][0]["text"])
        self.assertFalse(turn["outputSchema"]["additionalProperties"])
        self.assertEqual(ans, {"heard": True, "transcript": "the copper teapot"})
        self.assertEqual(tools, set())

    def test_a_nested_answer_is_kept_whole(self):
        fake = FakeAppServer('{"heard": true, "transcript": "a", "longest_pause": {"start_s": 1, "end_s": 2}}')
        ans, _ = cp.codex_runner("q", cp.AUDIO_SCHEMA, self.tmp, popen=fake)
        self.assertEqual(ans["transcript"], "a")
        self.assertEqual(ans["longest_pause"], {"start_s": 1, "end_s": 2})

    def test_model_comes_from_env(self):
        cp.os.environ["CODEX_PROBE_MODEL"] = "gpt-9-test"
        try:
            fake = FakeAppServer()
            cp.codex_runner("q", cp.AUDIO_SCHEMA, self.tmp, popen=fake)
        finally:
            del cp.os.environ["CODEX_PROBE_MODEL"]
        self.assertEqual(next(m for m in fake.sent if m.get("method") == "thread/start")["params"]["model"], "gpt-9-test")

    def test_mp4_goes_as_video_and_a_refusal_is_an_error_not_frames(self):
        clip = self.tmp / "clip_v.mp4"
        clip.write_bytes(b"\0")
        fake = FakeAppServer()
        ans, _ = cp.codex_runner("Watch the attached clip", cp.VIDEO_SCHEMA, self.tmp, media=clip, popen=fake)
        turn = next(m for m in fake.sent if m.get("method") == "turn/start")["params"]
        self.assertEqual([i["type"] for i in turn["input"]], ["text", "localVideo"])
        self.assertIn("-32600", ans["_error"])

    def test_a_tool_item_is_reported(self):
        fake = FakeAppServer(extra_item="commandExecution")
        _, tools = cp.codex_runner("q", cp.AUDIO_SCHEMA, self.tmp, media=None, popen=fake)
        self.assertEqual(tools, {"commandExecution"})

    @unittest.skipUnless(MEDIA, "needs macOS say and ffmpeg")
    def test_a_failed_attach_never_records_a_capability(self):
        truth = {}
        real = cp.make_audio

        def make_audio(d, rng):
            path, phrase = real(d, rng)
            truth["phrase"] = phrase
            return path, phrase

        def runner(prompt, schema, cwd, media=None):
            self.assertIsNotNone(media)
            self.assertNotIn("Open ", prompt)
            # even a right-looking transcript alongside an attach error proves nothing
            return {"heard": True, "transcript": truth.get("phrase", ""), "_error": "Codex cannot attach audio at x"}, set()
        runner.attaches_media = True
        cp.make_audio = make_audio
        try:
            available, evidence = cp.probe("codex", runner, random.Random(5))
        finally:
            cp.make_audio = real
        self.assertEqual(available, [])
        self.assertIn("cannot attach audio", evidence)


if __name__ == "__main__":
    unittest.main()
