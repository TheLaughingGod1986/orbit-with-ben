#!/usr/bin/env python3
"""Probe a worker's media input with clips whose content only we know, and grade its answer.

Capability reports must come from a real probe, never a model name (chief_relay.record_capabilities). Workers self-report
at session start and, unable to test, report "none", so jobs needing audio or video wait forever. Here the relay makes
a fresh clip each probe (random words, random motion), asks the worker to open it with its own file tool, and grades
the structured reply. Any shell tool use fails the probe: an ffmpeg frame grab or a local ASR is not the model hearing
or watching.

Claude, 5 Nov 2026 (probe by hand): Gemini (`agy` 1.5.1) transcribed a `say` clip and 15 s of the 033 VO word for word,
but described a 6 s moving-square clip wrongly twice. So audio_input is real for Gemini and moving_video_input isn't.

    python3 scripts/capability_probe.py gemini            # print the result
    python3 scripts/capability_probe.py gemini --record   # also record it for the relay
"""
import argparse
import difflib
import json
import os
import pathlib
import random
import re
import shutil
import subprocess
import sys
import tempfile

ADJ = "violet amber silver crooked hollow quiet frozen woollen copper gentle".split()
NOUN = "kettle lantern harbour pebble orchard ladder button compass meadow teapot".split()
VERB = "counted painted carried folded followed borrowed polished buried".split()
PLACE = "lighthouse bakery glacier windmill library canal".split()
COUNT = "three seven eleven twelve nineteen forty".split()
COLOURS = {"red": "red", "green": "lime", "blue": "blue", "yellow": "yellow"}
DIRECTIONS = ("left_to_right", "right_to_left")
# The worker's own file viewers (and agy's `finish` / Claude's `StructuredOutput`); anything else (run_command,
# command_execution, shellToolCall, a subagent, the web) fails the probe.
FILE_TOOLS = {
    "read_file", "view_file", "list_dir", "finish",
    "readToolCall", "lsToolCall", "globToolCall",
    "Read", "StructuredOutput",
}
AUDIO_PASS = 0.85


def words(text):
    return re.findall(r"[a-z]+", text.lower())


def audio_score(expected, heard):
    """Character match of the words: a random sentence can't be guessed, so near-misses ("woolen", "wheel" for
    "windmill", 5 Nov 2026 live probe: 0.80 by whole words) still prove hearing."""
    return difflib.SequenceMatcher(None, " ".join(words(expected)), " ".join(words(heard))).ratio()


def make_audio(dirpath, rng):
    phrase = (f"The {rng.choice(ADJ)} {rng.choice(NOUN)} {rng.choice(VERB)} {rng.choice(COUNT)} "
              f"{rng.choice(NOUN)}s beside the {rng.choice(ADJ)} {rng.choice(PLACE)}.")
    path = pathlib.Path(dirpath) / "clip_a.wav"
    subprocess.run(["say", "-o", str(path), "--data-format=LEI16@16000", phrase], check=True, capture_output=True)
    return path, phrase


def make_video(dirpath, rng):
    """6 s: one square crosses the frame and changes colour every 2 s. No single frame shows the direction or order."""
    direction = rng.choice(DIRECTIONS)
    order = rng.sample(list(COLOURS), 3)
    x = "20+t*90" if direction == "left_to_right" else "540-t*90"
    spans = ("lt(t,2)", "between(t,2,4)", "gt(t,4)")
    inputs = ["-f", "lavfi", "-i", "color=c=black:s=640x360:d=6:r=24"]
    chains, prev = [], "[0:v]"
    for idx, (c, s) in enumerate(zip(order, spans), 1):
        inputs += ["-f", "lavfi", "-i", f"color=c={COLOURS[c]}:s=80x80:d=6:r=24"]
        nxt = f"[v{idx}]"
        chains.append(f"{prev}[{idx}:v]overlay=x='{x}':y=140:enable='{s}'{nxt}")
        prev = nxt
    path = pathlib.Path(dirpath) / "clip_v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(chains),
                    "-map", prev, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)],
                   check=True, capture_output=True)
    return path, direction, order


AUDIO_SCHEMA = {"type": "object", "required": ["heard", "transcript"],
                "properties": {"heard": {"type": "boolean"}, "transcript": {"type": "string"}}}
VIDEO_SCHEMA = {"type": "object", "required": ["watched", "direction", "colours_in_order"],
                "properties": {"watched": {"type": "boolean"},
                               "direction": {"type": "string", "enum": list(DIRECTIONS) + ["other", "none"]},
                               "colours_in_order": {"type": "array", "items": {"type": "string",
                                                    "enum": list(COLOURS) + ["other"]}}}}
RULES = ("Use only your own file viewer (read_file/view_file). Never run commands, ffmpeg, ASR or scripts. "
         "If the viewer does not give you the actual sound or moving picture, answer heard/watched false.")


def _find_cli(env_name, name):
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import routing
    home = pathlib.Path.home()
    return routing.find_cli(env_name, name, home) or shutil.which(name) or str(home / ".local/bin" / name)


def _parse_json_object(text):
    if not isinstance(text, str) or not text.strip():
        return None
    dec = json.JSONDecoder()
    best = None
    for m in re.finditer(r"\{", text):
        try:
            obj, _ = dec.raw_decode(text[m.start():])
            if isinstance(obj, dict):
                best = obj
        except ValueError:
            continue
    return best


def agy_runner(prompt, schema, cwd, timeout=180):
    """Run `agy -p` in the clip folder; return (structured answer or None, tools it used)."""
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import routing
    agy = _find_cli("AGY_BIN", "agy")
    model = os.environ.get("AGY_PROBE_MODEL") or routing.cli_model("gemini-argon")
    cmd = [agy, "--sandbox", "--output-format", "stream-json",
           "--print-timeout", f"{timeout}s", "--json-schema", json.dumps(schema)]
    if model:
        cmd += ["--model", model]
    cmd += ["-p", prompt]
    out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout + 30)
    answer, tools = None, set()
    for line in out.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        step = e.get("step_update") or {}
        if step.get("step_type") == "tool" and step.get("tool_name"):
            tools.add(step["tool_name"])
        if e.get("event") == "result":
            answer = (e.get("result") or {}).get("structured_output")
    if answer is None and out.returncode != 0:
        err = (out.stderr or out.stdout).strip().splitlines()[-1:] or ["agy exited non-zero"]
        answer = {"_error": err[0][:200]}
    return answer, tools


def cursor_runner(prompt, schema, cwd, timeout=180):
    """Run Cursor `agent -p` in read-only ask/sandbox mode; return (structured answer or None, tools it used)."""
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import routing
    agent_bin = _find_cli("CURSOR_AGENT_BIN", "agent")
    model = os.environ.get("CURSOR_PROBE_MODEL") or routing.cli_model(routing.CURSOR_GROK_MODEL) or "grok-4.7"
    full = f"{prompt}\nReturn ONLY a single JSON object matching this JSON schema, with no markdown: {json.dumps(schema)}"
    out = subprocess.run([agent_bin, "-p", "--mode", "ask", "--sandbox", "enabled", "--trust",
                          "--output-format", "stream-json", "--model", model, full],
                         cwd=cwd, capture_output=True, text=True, timeout=timeout + 30)
    answer, tools, last_text, err = None, set(), "", ""
    for line in out.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "tool_call" and isinstance(e.get("tool_call"), dict):
            tools.update(k for k in e["tool_call"] if k.endswith("ToolCall"))
        if e.get("type") == "assistant":
            for block in ((e.get("message") or {}).get("content") or []):
                if isinstance(block, dict) and isinstance(block.get("text"), str):
                    last_text = block["text"]
        if e.get("type") == "result":
            if e.get("is_error"):
                err = str(e.get("result") or "")
            elif isinstance(e.get("result"), str):
                answer = _parse_json_object(e["result"])
    if answer is None and last_text:
        answer = _parse_json_object(last_text)
    if answer is None and (err or out.returncode != 0):
        msg = err or ((out.stderr or out.stdout).strip().splitlines()[-1:] or ["cursor agent exited non-zero"])[0]
        answer = {"_error": msg[:200]}
    return answer, tools


CODEX_PROBE_MODEL = "gpt-6.3-astra"
# codex-cli 0.178.0 app-server UserInput types are text, image, localImage, audio, localAudio, skill, mention:
# `codex exec -i` takes images only, so audio goes in as localAudio over `codex app-server --stdio` (J5801, J6161).
# There is no localVideo: the mp4 is still offered as localVideo so a future CLI that accepts it is tested for real;
# a refusal is recorded as an error and never replaced by still frames (Chief brief J6161).
CODEX_ATTACH = {".wav": "localAudio", ".mp3": "localAudio", ".m4a": "localAudio", ".ogg": "localAudio",
                ".webm": "localAudio", ".mp4": "localVideo"}
CODEX_TOOL_FREE = {"agentMessage", "reasoning", "userMessage"}


def codex_app_server_cmd(codex_bin):
    return [codex_bin, "app-server", "--stdio"]


def codex_turn_input(prompt, media):
    """The turn/start input list: the question, then the clip attached by path (never 'Open <file>')."""
    items = [{"type": "text", "text": prompt}]
    if media is not None:
        media = pathlib.Path(media)
        items.append({"type": CODEX_ATTACH.get(media.suffix.lower(), "localAudio"), "path": str(media.resolve())})
    return items


def codex_runner(prompt, schema, cwd, timeout=180, media=None, popen=None):
    """Run GPT 6.3 (CODEX_PROBE_MODEL) through `codex app-server`, read-only, no approvals, one fresh ephemeral thread,
    with the clip attached natively. Return (structured answer or None, tool item types it used)."""
    import queue
    import threading
    import time
    codex_bin = _find_cli("CODEX_BIN", "codex")
    model = os.environ.get("CODEX_PROBE_MODEL") or CODEX_PROBE_MODEL
    strict_schema = {**schema, "additionalProperties": False}
    popen = popen or subprocess.Popen
    proc = popen(codex_app_server_cmd(codex_bin), cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                 stderr=subprocess.DEVNULL, text=True, bufsize=1)
    incoming = queue.Queue()

    def pump():
        for line in proc.stdout:
            try:
                incoming.put(json.loads(line))
            except ValueError:
                continue
        incoming.put(None)
    threading.Thread(target=pump, daemon=True).start()
    deadline = time.monotonic() + timeout
    answer, tools, err, text = None, set(), "", ""

    def send(value):
        proc.stdin.write(json.dumps(value) + "\n")
        proc.stdin.flush()

    def nxt():
        left = deadline - time.monotonic()
        if left <= 0:
            raise TimeoutError("codex app-server timed out")
        item = incoming.get(timeout=left)
        if item is None:
            raise RuntimeError("codex app-server exited")
        return item

    def call(number, method, params):
        send({"id": number, "method": method, "params": params})
        while True:
            item = nxt()
            if item.get("id") == number and "method" not in item:
                if "error" in item:
                    e = item["error"] or {}
                    raise RuntimeError(f"RPC {e.get('code')}: {e.get('message')}")
                return item.get("result") or {}
            handle(item)

    def handle(item):
        nonlocal err, text
        method, params = item.get("method"), item.get("params") or {}
        if "id" in item and method:  # a server request (approval etc.): refuse it; a tool call fails the probe anyway
            tools.add(method)
            send({"id": item["id"], "error": {"code": -32601, "message": "probe refuses requests"}})
            return
        if method in ("item/started", "item/completed"):
            it = params.get("item") or {}
            itype = it.get("type")
            if itype and itype not in CODEX_TOOL_FREE:
                tools.add(itype)
            if method == "item/completed" and itype == "agentMessage" and isinstance(it.get("text"), str):
                text = it["text"]
        if method == "error":
            err = str((params.get("error") or {}).get("message") or params)[:200]

    try:
        call(1, "initialize", {"clientInfo": {"name": "studio_capability_probe", "version": "1.0"},
                               "capabilities": {"experimentalApi": True}})
        send({"method": "initialized", "params": {}})
        thread = call(2, "thread/start", {"model": model, "cwd": str(cwd), "sandbox": "read-only",
                                          "approvalPolicy": "never", "ephemeral": True})
        tid = (thread.get("thread") or {}).get("id") or thread.get("threadId")
        call(3, "turn/start", {"threadId": tid, "input": codex_turn_input(prompt, media),
                               "outputSchema": strict_schema})
        while True:
            item = nxt()
            if item.get("method") == "turn/completed":
                turn = (item.get("params") or {}).get("turn") or {}
                if turn.get("status") == "failed":
                    err = str((turn.get("error") or {}).get("message") or "turn failed")[:200]
                break
            handle(item)
    except Exception as e:  # refusal (e.g. RPC -32600 unknown variant localVideo), timeout or crash
        err = str(e)[:200]
    finally:
        try:
            proc.terminate()
            proc.wait(timeout=10)
        except Exception:
            pass
    try:  # the whole reply first: _parse_json_object keeps the last (innermost) object of a nested answer
        parsed = json.loads(text)
    except ValueError:
        parsed = _parse_json_object(text)
    if isinstance(parsed, dict) and not err:
        answer = parsed
    elif err:
        answer = {"_error": err}
    return answer, tools


codex_runner.attaches_media = True


def claude_runner(prompt, schema, cwd, timeout=180):
    """Run `claude -p` restricted to the Read tool only; return (structured answer or None, tools it used)."""
    claude_bin = _find_cli("CLAUDE_BIN", "claude")
    out = subprocess.run([claude_bin, "-p", "--restricted", "--tools", "Read", "--no-session-persistence",
                          "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(schema), prompt],
                         cwd=cwd, capture_output=True, text=True, timeout=timeout + 30)
    answer, tools, err = None, set(), ""
    for line in out.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "assistant":
            for block in ((e.get("message") or {}).get("content") or []):
                if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name"):
                    tools.add(block["name"])
                    if block["name"] == "StructuredOutput" and isinstance(block.get("input"), dict):
                        answer = block["input"]
        if e.get("type") == "result":
            if isinstance(e.get("structured_output"), dict):
                answer = e["structured_output"]
            elif e.get("is_error"):
                err = str(e.get("result") or "")
    if answer is None and (err or out.returncode != 0):
        msg = err or ((out.stderr or out.stdout).strip().splitlines()[-1:] or ["claude exited non-zero"])[0]
        answer = {"_error": msg[:200]}
    return answer, tools


RUNNERS = {
    "gemini": agy_runner,
    "cursor": cursor_runner,
    "codex": codex_runner,
    "claudecode": claude_runner,
}


def probe(agent, runner=None, rng=None):
    """Return (available capability ids, one-line evidence)."""
    runner = runner or RUNNERS[agent]
    rng = rng or random.Random()
    attach = getattr(runner, "attaches_media", False)

    def ask(prompt, schema, cwd, clip):
        if attach:  # the clip goes in natively; the model is not told to open a file
            return runner(prompt.replace(f"Open {clip.name}", "Listen to the attached clip" if clip.suffix == ".wav"
                                         else "Watch the attached clip"), schema, cwd, media=clip)
        return runner(prompt, schema, cwd)
    available, notes = [], []
    with tempfile.TemporaryDirectory(prefix="studio-probe-") as tmp:
        clip, phrase = make_audio(tmp, rng)
        ans, tools = ask(f"Open {clip.name} and transcribe the speech exactly. {RULES}", AUDIO_SCHEMA, tmp, clip)
        extra = sorted(tools - FILE_TOOLS)
        err_a = (ans or {}).get("_error")
        score = audio_score(phrase, (ans or {}).get("transcript", "")) if ans and ans.get("heard") else 0.0
        if score >= AUDIO_PASS and not extra and not err_a:
            available.append("audio_input")
        notes.append(f"audio {'PASS' if 'audio_input' in available else 'FAIL'} (said {phrase!r}; heard "
                     f"{(ans or {}).get('transcript', '')!r}; match {score:.2f}"
                     + (f"; used {extra}" if extra else "")
                     + (f"; error {err_a!r}" if err_a else "") + ")")

        clip, direction, order = make_video(tmp, rng)
        ans, tools = ask(f"Open {clip.name}. Say which way the square moves and list its colours in the order they "
                         f"appear. {RULES}", VIDEO_SCHEMA, tmp, clip)
        extra = sorted(tools - FILE_TOOLS)
        err_v = (ans or {}).get("_error")
        ok = bool(ans and ans.get("watched") and ans.get("direction") == direction
                  and ans.get("colours_in_order") == order and not extra and not err_v)
        if ok:
            available.append("moving_video_input")
        notes.append(f"video {'PASS' if ok else 'FAIL'} (truth {direction} {'>'.join(order)}; answer "
                     f"{(ans or {}).get('direction')} {'>'.join((ans or {}).get('colours_in_order') or [])}"
                     + (f"; used {extra}" if extra else "")
                     + (f"; error {err_v!r}" if err_v else "") + ")")
    return available, f"relay probe of {agent}, fresh clips, file tools only: " + "; ".join(notes)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("agent", choices=sorted(RUNNERS))
    ap.add_argument("--record", action="store_true", help="record the result for the relay (60 min)")
    a = ap.parse_args(argv)
    available, evidence = probe(a.agent)
    print(json.dumps({"agent": a.agent, "available": available, "evidence": evidence}, indent=1))
    if a.record:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        import chief_relay
        chief_relay.record_capabilities(a.agent, ",".join(available), evidence, 60, chief_relay.now(), source="probe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
