#!/usr/bin/env python3
"""One ElevenLabs VO take, the house way. Use this instead of copying a `_generate_*.py` per take.

  # a long, straight from the script master (prose only; a 0.7 s gap at each CHAPTER CARD)
  python3 04_Audio/tools/vo_take.py --script 02_Video-Projects/027_…/01_Script/earth_spin_script_master_v01.md \
      --out 02_Video-Projects/027_…/02_Voiceover --stem earth_spin_vo_v01 --order 5996295788

  # a Short or a pickup line
  python3 04_Audio/tools/vo_take.py --text "Next week: what if Earth stopped spinning?" \
      --out 02_Video-Projects/026_…/02_Voiceover --stem 026_pickup_nextweek_v01 --order 5996295788

  add --dry-run to print the plan and character count and spend nothing.
  --rescore --out <dir> --stem <stem> re-measures an existing take's loudness and verdict (no API call).

It always:
- uses the locked voice from `orbit_voice.py` (Ben Orbit Narrator, eleven_v3; channel long preset or legacy speed 1.04). There is no voice option.
- calls the API only (never the ElevenLabs website) and makes one take. It refuses if the stem already exists, unless
  you pass --retake with Claude's comment id.
- stops before spending if the take needs more than the credits left in the month (--floor, default 0). Ben, 7 Oct:
  the plan is paid monthly, use all of it; never go past it into overage or a top-up.
- runs Scribe and diffs the transcript against the script words.
- writes one `<stem>_TAKE.json` (take, loudness, Scribe diff, vo_check verdict and credits) next to the audio, plus
  `stt/<stem>/`. Audio stays out of git.
- appends one line to `04_Audio/elevenlabs_ledger.jsonl` with submitted characters and verified billed credits (or a provisional character budget), so the account
  counter's lag never hides spend.

Run it under the pool lock on the Mini: `desk-lock elevenlabs -- python3 04_Audio/tools/vo_take.py …`.
"""
from __future__ import annotations

import argparse, hashlib, json, math, re, statistics, subprocess, sys, time, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
LEDGER = TOOLS.parent / "elevenlabs_ledger.jsonl"
sys.path.insert(0, str(TOOLS))

from orbit_voice import (  # noqa: E402
    MODEL_ID,
    SAMPLE_PRESETS,
    V3_STABILITY_VALUES,
    VOICE_ID,
    VOICE_NAME,
    VOICE_SETTINGS,
    V3_AUDIO_TAGS,
    NATURAL_VOICE_SETTINGS,
    STORYTELLER_VOICE_SETTINGS,
)


from orbit_voice import CHANNEL_LONG_SETTINGS, LEGACY_VOICE_SETTINGS

DEFAULT_CHANNEL = 'owb'
VOICE_TESTS_PATH = TOOLS / 'voice_tests.json'

# ---------- pure helpers (tested in test_vo_take.py) ----------

def infer_channel(out: Path, explicit: str | None = None) -> str:
    if explicit:
        return explicit
    parts = {p.lower() for p in out.resolve().parts}
    if parts & {"ww2", "ww2-channel", "field-order-history", "field order history", "foh"}:
        return "ww2"
    if parts & {"history of science", "history-of-science", "hos"}:
        return "hos"
    return DEFAULT_CHANNEL


def film_folder(out: Path) -> Path:
    for parent in (out, *out.parents):
        if parent.parent.name == "02_Video-Projects":
            return parent
    return out


def calm_film(out: Path) -> bool:
    film = film_folder(out)
    names = [p.name.lower() for p in (out, *out.parents)]
    if any("_sleep_video_" in n or re.match(r"j0\w*", n) for n in names):
        return True
    status = film / "status.json"
    if status.exists():
        return json.loads(status.read_text()).get("format") in ("sleep", "calm")
    return False


def select_voice_preset(out: Path, *, script: bool, channel: str,
                        override: str | None = None, tests: dict | None = None) -> tuple[str, dict]:
    """Choose pace, preserving voiced films; dry-run selection never consumes a test."""
    name = override or ("long" if script else "legacy")
    film_out = film_folder(out)
    existing_test = False
    if script and not override and film_out.exists():
        for path in sorted(film_out.rglob("*_TAKE.json")):
            try:
                take = json.loads(path.read_text())
            except (OSError, ValueError) as err:
                raise ValueError(f"Cannot read existing take {path}; resolve it before recording") from err
            if take.get("sample_preset"):
                continue
            settings = take.get("settings_sent") or take.get("settings") or {}
            if settings.get("speed") == LEGACY_VOICE_SETTINGS["speed"]:
                name = "legacy"
                break
            existing_test |= take.get("voice_test") == "J5550 test 8"
    if channel == "owb" and calm_film(out):
        if name == "storyteller":
            raise ValueError("Sleep and calm films never use storyteller; use natural or warm_slower")
        if name == "long":
            name = "natural"
    elif name == "long" and channel == "ww2":
        if tests is None:
            tests = json.loads(VOICE_TESTS_PATH.read_text())
        if existing_test or tests.get("ww2", {}).get("remaining", 0) > 0:
            name = "storyteller"
    settings = {"legacy": LEGACY_VOICE_SETTINGS, "long": CHANNEL_LONG_SETTINGS[channel],
                "storyteller": STORYTELLER_VOICE_SETTINGS, "natural": NATURAL_VOICE_SETTINGS,
                "warm_slower": SAMPLE_PRESETS["warm_slower"]["settings"]}[name]
    if channel == "owb" and calm_film(out) and settings["stability"] == 0.0:
        raise ValueError("Sleep and calm films never use storyteller")
    return name, dict(settings)


def consume_voice_test() -> None:
    tests = json.loads(VOICE_TESTS_PATH.read_text())
    tests["ww2"]["remaining"] = 0
    VOICE_TESTS_PATH.write_text(json.dumps(tests, indent=2) + "\n")



def spoken_chapters(markdown: str) -> list[dict]:
    """Split a script master into spoken chapters. Keeps prose only: drops headings, [MARKER] lines and comments.
    A new chapter starts at each [CHAPTER CARD: …]; the text before the first card is the open. Paragraphs are
    joined with a blank line."""
    markdown = re.sub(r"<!--.*?-->", "", markdown, flags=re.S)
    chapters = [{"title": "open", "paras": [[]]}]
    for raw in markdown.splitlines():
        line = raw.strip()
        card = re.match(r"\[CHAPTER CARD:\s*(.+?)\]\s*$", line)
        if card:
            chapters.append({"title": card.group(1).strip(), "paras": [[]]})
        elif not line or line.startswith("#") or (line.startswith("[") and not any(line.startswith(tag) for tag in V3_AUDIO_TAGS)):
            chapters[-1]["paras"].append([])  # markers and blanks end a paragraph
        else:
            chapters[-1]["paras"][-1].append(line)
    out = []
    for ch in chapters:
        text = "\n\n".join(" ".join(p) for p in ch["paras"] if p)
        if text:
            out.append({"title": ch["title"], "text": text})
    return out


def strip_v3_audio_tags(text: str) -> str:
    """Remove inline Eleven v3 bracketed audio tags (e.g. [curious], [short pause]) without changing spoken words."""
    cleaned = re.sub(r"\[[^\[\]]+\]", " ", text)
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r" ?\n ?", "\n", cleaned)
    return cleaned.strip()


def resolve_sample_out(out: Path) -> Path:
    """Enforce sampler-mode output guardrails: never write into 02_Voiceover; always write inside a voice_test/ folder."""
    raw_parts = [p.lower() for p in out.parts]
    resolved_parts = [p.lower() for p in out.resolve().parts]
    if "02_voiceover" in raw_parts or "02_voiceover" in resolved_parts:
        raise ValueError(f"sampler mode refuses to write into 02_Voiceover: {out}")
    if "voice_test" in raw_parts or "voice_test" in resolved_parts:
        return out
    return out / "voice_test"


def norm_words(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = text.lower().replace("\u2019", "'")
    text = re.sub(r"[^a-z0-9' ]+", " ", text)
    return [w for w in text.split() if w]


def script_diff(script: str, heard: str) -> dict:
    sw, ww = norm_words(script), norm_words(heard)
    ops = SequenceMatcher(None, sw, ww, autojunk=False).get_opcodes()
    equal = sum(i2 - i1 for tag, i1, i2, _, _ in ops if tag == "equal")
    return {
        "script_words": len(sw),
        "scribe_words": len(ww),
        "match_rate_pct": round(100.0 * equal / max(len(sw), 1), 2),
        "exact_match": sw == ww,
        "mismatches": [{"op": t, "script": sw[i1:i2], "scribe": ww[j1:j2]} for t, i1, i2, j1, j2 in ops if t != "equal"],
    }


def verdict(diff: dict, lufs: float | None) -> str:
    """PASS needs ≥95% word match and a non-silent file. Claude still reads the mismatches before Locked."""
    if lufs is None or lufs < -35:
        return "FAIL (silent or near-silent)"
    return "PASS" if diff["exact_match"] or diff["match_rate_pct"] >= 95 else "REVIEW"


def spend_check(remaining: int | None, chars: int, floor: int) -> str | None:
    if remaining is None:
        return None
    if remaining - chars < floor:
        return f"STOP: {remaining} left, this take needs {chars}, floor is {floor}"
    return None


def billed_calls(calls: list[dict], expected_calls: int) -> int | None:
    """Only a complete set of request-specific history counters proves TTS billing.

    The subscription counter can lag, reset, or include Scribe/other requests.
    A response header alone is not a settled history receipt.
    """
    if len(calls) != expected_calls:
        return None
    if not expected_calls:
        return 0
    ids = [c.get("history_item_id") for c in calls]
    if not all(ids) or len(set(ids)) != len(ids):
        return None
    values = [c.get("history_char_delta") for c in calls]
    if any(type(v) is not int or v < 0 for v in values):
        return None
    if any(c.get("history_model_id") != MODEL_ID for c in calls):
        return None
    return sum(values)


def estimate_credits(chars: int, ledger: Path | None = None) -> dict:
    """Median credit/character ratio of the latest ten verified takes, +10%."""
    ledger = ledger or LEDGER
    samples = []
    try:
        lines = ledger.read_text().splitlines()
    except FileNotFoundError:
        lines = []
    for line in lines:
        try:
            row = json.loads(line)
            n = row.get("chars")
            if type(n) is not int or n <= 0:
                continue
            calls = row.get("api_calls") or []
            # Old rows have request history counters but no aggregate billing field.
            delta = billed_calls(calls, row.get("chapter_count", len(calls))) if calls else None
            if delta is not None and delta > 0:
                samples.append((row.get("at", ""), delta / n))
        except (ValueError, TypeError, AttributeError):
            continue
    ratios = [ratio for _, ratio in sorted(samples, key=lambda v: v[0])[-10:]]
    ratio = statistics.median(ratios) if ratios else None
    return {"expected_billed_credits": math.ceil(chars * ratio * 1.10) if ratios else chars,
            "samples": len(ratios), "median_credits_per_char": ratio, "margin_pct": 10,
            "basis": "request_history_counter" if ratios else "conservative_characters",
            # Keep the existing no-overage hard stop, including caller's reserve.
            "hard_stop_credits": max(chars, math.ceil(chars * ratio * 1.10)) if ratios else chars}


# ---------- audio and API ----------

def ff(*args, **kw):
    return subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True, **kw)


def duration(path: Path) -> float:
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "default=noprint_wrappers=1:nokey=1", str(path)], text=True))


def parse_loudness(stderr: str) -> dict:
    """ebur128 prints a running "I: … LUFS" on every frame line (the first reads -70.0 at t=0.1 s); the integrated
    value is the LAST match, in the Summary block (bug fixed 5 Oct 2026, #106)."""
    def num(rx):
        m = re.findall(rx, stderr)
        return float(m[-1]) if m else None
    return {"lufs_integrated": num(r"I:\s+(-?[\d.]+)\s+LUFS"), "mean_volume_db": num(r"mean_volume: (-?[\d.]+)"),
            "max_volume_db": num(r"max_volume: (-?[\d.]+)")}


def loudness(path: Path) -> dict:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "volumedetect,ebur128",
                          "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
    return parse_loudness(err)


def rescore(out: Path, stem: str) -> int:
    """Re-measure loudness and re-run the verdict on an existing take. No API call, no spend."""
    take_path, wav = out / f"{stem}_TAKE.json", out / f"{stem}.wav"
    if not take_path.exists() or not wav.exists():
        print(f"vo_take: need {take_path.name} and {wav.name} in {out}", file=sys.stderr)
        return 2
    take = json.loads(take_path.read_text())
    loud = loudness(wav)
    before = take.get("vo_check")
    take["loudness"] = loud
    take["vo_check"] = verdict(take["scribe"], loud["lufs_integrated"])
    take["rescored_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    take_path.write_text(json.dumps(take, indent=2, ensure_ascii=False) + "\n")
    print(f"rescored {stem}: {before} -> {take['vo_check']} (LUFS {loud['lufs_integrated']})")
    return 0


def credits(token, mode):
    from el_client import request
    code, body, _ = request("GET", "/v1/user/subscription", token, mode, accept="application/json", timeout=60)
    if code != 200:
        raise SystemExit(f"subscription check failed {code}")
    d = json.loads(body)
    used, limit = d.get("character_count"), d.get("character_limit")
    return {"used": used, "limit": limit, "remaining": None if used is None or limit is None else limit - used}


def fetch_applied_settings(token, mode, history_item_id: str, *, retries: int = 4, delay_s: float = 2.0) -> dict:
    """Query ElevenLabs /v1/history/{id} to capture the exact settings the API actually applied."""
    if not history_item_id:
        return {}
    from el_client import request
    last_code = None
    for attempt in range(retries):
        code, body, _ = request(
            "GET",
            f"/v1/history/{history_item_id}",
            token,
            mode,
            accept="application/json",
            timeout=60,
        )
        last_code = code
        if code == 200:
            item = json.loads(body)
            chg_from = item.get("character_count_change_from")
            chg_to = item.get("character_count_change_to")
            return {
                "history_item_id": history_item_id,
                "request_id": item.get("request_id"),
                "model_id": item.get("model_id"),
                "output_format": item.get("output_format"),
                "settings": item.get("settings"),
                "character_count_change": None
                if None in (chg_from, chg_to)
                else chg_to - chg_from,
            }
        if code in (400, 404) and attempt + 1 < retries:
            time.sleep(delay_s)
            continue
        break
    return {"history_item_id": history_item_id, "history_fetch_status": last_code}


def speak(token, mode, text: str, dest: Path, voice_settings: dict | None = None) -> dict:
    from el_client import request
    sent = dict(voice_settings if voice_settings is not None else VOICE_SETTINGS)
    code, body, hdrs = request("POST", f"/v1/text-to-speech/{VOICE_ID}", token, mode,
                               data={"text": text, "model_id": MODEL_ID, "voice_settings": sent},
                               query="output_format=mp3_44100_128", accept="audio/mpeg", timeout=600)
    if code != 200:
        raise SystemExit(f"TTS failed {code}: {body[:300]!r}")
    dest.write_bytes(body)
    history_id = hdrs.get("history-item-id") or ""
    applied = fetch_applied_settings(token, mode, history_id) if history_id else {}
    return {
        "settings_sent": sent,
        "history_item_id": history_id or None,
        "request_id": hdrs.get("request-id") or applied.get("request_id"),
        "character_cost_header": hdrs.get("character-cost"),
        "applied_settings": applied.get("settings"),
        "history_char_delta": applied.get("character_count_change"),
        "history_model_id": applied.get("model_id"),
        "history_record": applied or None,
    }


def scribe(token, mode, audio: Path, stt_dir: Path) -> str:
    from el_client import multipart_post
    from transcribe_vo import words_to_srt
    code, body = multipart_post("/v1/speech-to-text", token, mode,
                                fields={"model_id": "scribe_v2", "language_code": "eng",
                                        "timestamps_granularity": "word", "diarize": "false"},
                                files=[("file", audio)], timeout=900)
    if code != 200:
        raise SystemExit(f"Scribe failed {code}: {body[:300]!r}")
    data = json.loads(body)
    stt_dir.mkdir(parents=True, exist_ok=True)
    (stt_dir / "stt_raw.json").write_text(json.dumps(data, indent=2) + "\n")
    (stt_dir / "words.srt").write_text(words_to_srt(data.get("words") or []))
    return (data.get("text") or "").strip()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--script", type=Path, help="script master .md (prose only, chapters at CHAPTER CARD)")
    src.add_argument("--text")
    src.add_argument("--text-file", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--stem", required=True)
    ap.add_argument("--order", action="append", default=[], help="Claude comment id(s) that cleared this take")
    ap.add_argument("--gap", type=float, default=0.7, help="seconds of silence between chapters")
    ap.add_argument("--floor", type=int, default=0)
    ap.add_argument("--retake", metavar="CLAUDE_COMMENT_ID", help="allow replacing an existing stem")
    ap.add_argument("--sample", choices=sorted(SAMPLE_PRESETS.keys()),
                    help="voice-test sampler preset from orbit_voice.SAMPLE_PRESETS (writes only to voice_test/, never 02_Voiceover)")
    ap.add_argument("--channel", choices=("owb", "ww2", "hos"), help="channel; otherwise inferred from output path")
    ap.add_argument("--voice-preset", choices=("long", "legacy", "storyteller", "natural", "warm_slower"), help="explicit pace override")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--rescore", action="store_true", help="re-measure loudness + verdict of an existing --stem; no spend")
    a = ap.parse_args(argv)

    if a.rescore:
        return rescore(a.out, a.stem)
    if not (a.script or a.text is not None or a.text_file):
        ap.error("one of --script, --text or --text-file is required")

    channel = infer_channel(a.out, a.channel)
    if a.sample and a.voice_preset:
        ap.error("--sample and --voice-preset cannot be combined")
    if a.sample:
        preset_name = "sample:" + a.sample
        try:
            a.out = resolve_sample_out(a.out)
        except ValueError as err:
            print(f"vo_take: {err}", file=sys.stderr)
            return 2
        preset = SAMPLE_PRESETS[a.sample]
        active_settings = dict(preset["settings"])
    else:
        preset = None
        try:
            preset_name, active_settings = select_voice_preset(a.out, script=bool(a.script), channel=channel, override=a.voice_preset)
        except ValueError as err:
            ap.error(str(err))

    if a.script:
        chapters = spoken_chapters(a.script.read_text())
    else:
        chapters = [{"title": "take", "text": (a.text if a.text is not None else a.text_file.read_text()).strip()}]
    full = "\n\n".join(c["text"] for c in chapters)
    storyteller = not a.sample and active_settings["stability"] == 0.0
    voice_test = "J5550 test 8" if (a.script and channel == "ww2" and storyteller) else None
    if voice_test:
        print("VOICE TEST: J5550 test 8 — FOH storyteller; commit remaining=0 with this film")
    if a.sample == "storyteller" and channel == "owb" and calm_film(a.out):
        ap.error("Sleep and calm films never use storyteller")
    tagged = storyteller or bool(preset and preset.get("allows_tags"))
    if storyteller and any(not any(tag in c["text"] for tag in V3_AUDIO_TAGS) for c in chapters):
        ap.error("Storyteller requires v3 audio tags in every chapter; add approved tags without changing words, or use --voice-preset legacy")
    expected_for_scribe = strip_v3_audio_tags(full) if tagged else full
    if not chapters or not full.strip():
        ap.error("No spoken text found; nothing will be recorded")
    chars = sum(len(c["text"]) for c in chapters)
    mode_tag = f" [channel:{channel} preset:{preset_name}]"
    print(f"{VOICE_NAME} / {MODEL_ID} / stability {active_settings['stability']} / speed {active_settings['speed']}{mode_tag}: "
          f"{len(chapters)} chapter(s), {chars} chars, {len(expected_for_scribe.split())} words -> {a.out / a.stem}.wav")
    for c in chapters:
        print(f"  {c['title'][:40]:<40} {len(c['text']):>5} chars  {c['text'][:60]!r}")
    if not a.order:
        print("vo_take: give --order <Claude comment id> (the Locked: VO or PASS that cleared this take)", file=sys.stderr)
        return 2
    mp3, wav = a.out / f"{a.stem}.mp3", a.out / f"{a.stem}.wav"
    if (mp3.exists() or wav.exists()) and not a.retake:
        print(f"vo_take: {a.stem} already exists; one take only (pass --retake <Claude id> if cleared)", file=sys.stderr)
        return 2
    estimate = estimate_credits(chars)
    print(f"Expected billed credits: {estimate['expected_billed_credits']} "
          f"({estimate['samples']} settled takes, 10% margin; {estimate['basis']}); "
          f"hard-stop budget: {estimate['hard_stop_credits']}, reserve: {a.floor}")
    if a.dry_run:
        print("dry run: nothing spent")
        return 0

    from el_auth import load_token
    token, mode = load_token(prefer_api_key=True)
    before = credits(token, mode)
    stop = spend_check(before["remaining"], estimate["hard_stop_credits"], a.floor)
    if stop:
        print(f"vo_take: {stop}", file=sys.stderr)
        return 3

    parts = a.out / "parts" / a.stem
    parts.mkdir(parents=True, exist_ok=True)
    gap = parts / "gap.wav"
    ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(a.gap), "-c:a", "pcm_s16le", str(gap))
    pieces, meta = [], []
    api_calls = []
    new_calls = []
    submitted_chars = 0
    new_call_count = 0
    for i, c in enumerate(chapters):
        cm, cw = parts / f"ch{i:02d}.mp3", parts / f"ch{i:02d}.wav"
        receipt = parts / f"ch{i:02d}_CALL.json"
        text_sha = hashlib.sha256(c["text"].encode()).hexdigest()
        call_meta = json.loads(receipt.read_text()) if receipt.exists() else None
        cached = cm.exists() and cm.stat().st_size > 10_000
        if cached:
            if call_meta and (call_meta.get("settings_sent") != active_settings or call_meta.get("text_sha256") != text_sha):
                raise SystemExit("Cached chapter has different text or voice settings; use a new stem")
            if not call_meta and active_settings != LEGACY_VOICE_SETTINGS:
                raise SystemExit("Cached chapter has no settings receipt; use legacy or a new stem")
        else:
            call_meta = speak(token, mode, c["text"], cm, voice_settings=active_settings)
            new_calls.append(call_meta)
            submitted_chars += len(c["text"])
            new_call_count += 1
            call_meta["text_sha256"] = text_sha
            receipt.write_text(json.dumps(call_meta, indent=2) + "\n")
        if call_meta:
            api_calls.append(call_meta)
        ff("-i", str(cm), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(cw))
        row = {"title": c["title"], "chars": len(c["text"]), "duration_s": round(duration(cw), 3)}
        if call_meta:
            row["history_item_id"] = call_meta.get("history_item_id")
            row["request_id"] = call_meta.get("request_id")
            row["applied_settings"] = call_meta.get("applied_settings")
            row["history_char_delta"] = call_meta.get("history_char_delta")
        if storyteller:
            chapter_heard = scribe(token, mode, cm, a.out / "stt" / a.stem / f"ch{i:02d}")
            chapter_diff = script_diff(strip_v3_audio_tags(c["text"]), chapter_heard)
            chapter_loud = loudness(cw)
            row["scribe"] = chapter_diff
            row["loudness"] = chapter_loud
            row["vo_check"] = verdict(chapter_diff, chapter_loud["lufs_integrated"])
        meta.append(row)
        pieces += [cw] + ([gap] if i < len(chapters) - 1 else [])
    (parts / "concat.txt").write_text("".join(f"file '{p.name}'\n" for p in pieces))
    ff("-f", "concat", "-safe", "0", "-i", "concat.txt", "-c:a", "pcm_s16le", str(wav.resolve()), cwd=str(parts))
    ff("-i", str(wav), "-c:a", "libmp3lame", "-b:a", "128k", str(mp3))

    heard = scribe(token, mode, mp3, a.out / "stt" / a.stem)
    diff = script_diff(expected_for_scribe, heard)
    loud = loudness(wav)
    time.sleep(4)
    after = credits(token, mode)
    # Retry only missing request receipts, read-only; never regenerate audio.
    for call in new_calls:
        if call.get("history_char_delta") is None and call.get("history_item_id"):
            history = fetch_applied_settings(token, mode, call["history_item_id"])
            call["history_record"] = history
            call["history_char_delta"] = history.get("character_count_change")
            call["history_model_id"] = history.get("model_id")
    billed = billed_calls(new_calls, new_call_count)
    spend_amount = billed if billed is not None else submitted_chars
    billing = {"billed_credits": billed, "spend_credits": spend_amount,
               "settled": billed is not None, "submitted_chars": submitted_chars,
               "basis": "request_history_counter" if billed is not None else "provisional_characters"}
    applied_list = [c["applied_settings"] for c in api_calls if c.get("applied_settings") is not None]
    applied_summary = applied_list[0] if len(applied_list) == 1 else (applied_list or None)
    take = {
        "stem": a.stem, "channel": channel, "voice_preset": preset_name, "voice": VOICE_NAME, "voice_id": VOICE_ID, "model_id": MODEL_ID,
        "voice_test": voice_test, "sample_preset": a.sample, "settings": active_settings, "settings_sent": active_settings,
        "settings_applied": applied_summary, "v3_accepted_stability_values": list(V3_STABILITY_VALUES),
        "api_calls": api_calls,
        "orders": a.order, "retake_of": a.retake, "chapters": meta, "gap_s": a.gap,
        "credit_estimate": estimate, "billing": billing,
        "spoken_chars": chars, "words": len(expected_for_scribe.split()), "duration_s": round(duration(wav), 3),
        "loudness": loud, "sha256_mp3": hashlib.sha256(mp3.read_bytes()).hexdigest(),
        "scribe": {"transcript": heard, "audio_tags_stripped": tagged, **diff},
        "vo_check": verdict(diff, loud["lufs_integrated"]),
        "credits": {"before": before, "after": after, "counter_delta": None if None in (before["used"], after["used"])
                    else after["used"] - before["used"]},
        "text": full, "text_for_scribe": expected_for_scribe, "made_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    if storyteller and any(row["vo_check"] != "PASS" for row in meta):
        take["vo_check"] = "REVIEW (chapter check; retake weak chapter once)"
    (a.out / f"{a.stem}_TAKE.json").write_text(json.dumps(take, indent=2, ensure_ascii=False) + "\n")
    if voice_test:
        consume_voice_test()
    ledger_row = {"at": take["made_at"], "stem": a.stem, "chars": chars, "orders": a.order,
                  "billing": billing, "chapter_count": len(chapters), "credit_estimate": estimate,
                  "remaining_before": before["remaining"], "voice_preset": preset_name, "channel": channel,
                  "settings_sent": active_settings, "settings_applied": applied_summary, "api_calls": api_calls, "voice_test": voice_test}
    if a.sample:
        ledger_row["sample_preset"] = a.sample
        ledger_row["settings_applied"] = applied_summary
    with LEDGER.open("a") as f:
        f.write(json.dumps(ledger_row) + "\n")
    film = re.search(r"02_Video-Projects/(\d{3})_", str(a.out.resolve()))
    what = f"VO sample ({a.sample}) {a.stem}" if a.sample else f"VO take {a.stem}"
    subprocess.run([sys.executable, str(TOOLS.parents[1] / "scripts" / "ai_spend.py"), "spend", "--pool", "elevenlabs",
                    "--amount", str(spend_amount), "--film", f"{channel.upper()}:{film.group(1)}" if film else "",
                    "--what", what + (" (settled TTS billing)" if billed is not None else " (provisional character budget; counter pending)"), "--by", "vo_take"])
    print(f"{take['vo_check']}: {a.stem} {take['duration_s']} s, LUFS {loud['lufs_integrated']}, "
          f"Scribe {diff['match_rate_pct']}% ({len(diff['mismatches'])} mismatch runs), {spend_amount} credits ({billing['basis']}), {chars} submitted chars")
    return 0 if take["vo_check"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
