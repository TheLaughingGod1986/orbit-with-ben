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
  --reconcile-billing --out <dir> --stem <stem> reads request history and corrects pending billing;
  use --billing-event <voice-ledger id> to select an original event after a cached retry.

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

import argparse, fcntl, hashlib, json, math, os, re, statistics, subprocess, sys, time, unicodedata, uuid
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


def billing_identity(row: dict) -> str:
    """A take invocation and its requests, independent of output location."""
    calls = row.get("new_api_calls", row.get("api_calls", [])) or []
    key = [row["stem"], row.get("at") or row["made_at"],
           sorted(c.get("history_item_id") or c.get("request_id") or c.get("text_sha256", "") for c in calls)]
    return "vo:" + hashlib.sha256(json.dumps(key).encode()).hexdigest()


def append_billing(row: dict) -> None:
    """Append once under the audio ledger lock; never rewrite historical spend."""
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = LEDGER.read_text() if LEDGER.exists() else ""
        if data and not data.endswith("\n"):
            raise ValueError("Torn voice ledger; resolve before appending")
        rows = [json.loads(line) for line in data.splitlines() if line.strip()]
        prior = [r for r in rows if row.get("id") and r.get("id") == row["id"]]
        if prior:
            if len(prior) == 1 and prior[0] == row:
                return
            raise ValueError("Conflicting voice billing identity")
        with LEDGER.open("a") as handle:
            handle.write(json.dumps(row) + "\n")
            handle.flush()
            os.fsync(handle.fileno())


def refresh_call(call: dict, token, mode) -> None:
    if billed_calls([call], 1) is not None or not call.get("history_item_id"):
        return
    history = fetch_applied_settings(token, mode, call["history_item_id"])
    if history.get("history_item_id", call["history_item_id"]) != call["history_item_id"]:
        raise ValueError("History receipt identity mismatch")
    if history.get("request_id") and call.get("request_id") and history["request_id"] != call["request_id"]:
        raise ValueError("Request receipt identity mismatch")
    # Not-yet-visible history is pending, not a replacement for captured metadata.
    if history.get("history_fetch_status") is not None:
        return
    call["history_record"] = {**(call.get("history_record") or {}), **{
        k: v for k, v in history.items() if v is not None}}
    if history.get("character_count_change") is not None:
        call["history_char_delta"] = history["character_count_change"]
    if history.get("model_id") is not None:
        call["history_model_id"] = history["model_id"]
    if history.get("settings") is not None:
        call["applied_settings"] = history["settings"]


def write_json(path: Path, row: dict) -> None:
    temp = path.with_name(path.name + ".tmp")
    with temp.open("w") as handle:
        handle.write(json.dumps(row, indent=2, ensure_ascii=False) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    temp.replace(path)


def log_billing_spend(amount: int, event: dict, *, correction: bool = False) -> None:
    ident = event.get("id") or billing_identity(event)
    args = [sys.executable, str(TOOLS.parents[1] / "scripts" / "ai_spend.py"), "spend",
            "--pool", "elevenlabs", "--amount", str(amount), "--film", event.get("film", ""),
            "--what", "VO billing " + ident, "--by", "vo_take",
            "--receipt-id", ident, "--at", event["at"]]
    if correction:
        args += ["--corrects", event["original_event_id"]]
    subprocess.run(args, check=True)


def ledger_identity(row: dict) -> str | None:
    """Ignore unrelated sparse historical records; identified candidates validate later."""
    if row.get("id"):
        return row["id"]
    if not row.get("stem") or not (row.get("at") or row.get("made_at")):
        return None
    try:
        return billing_identity(row)
    except (TypeError, AttributeError):
        return None


def recover_call_billing(parts: Path, stem: str) -> None:
    """Export durable paid CALL allocations before any retry does audio work.

    Each allocation belongs to its original invocation and date. Old cached
    receipts without allocation are never guessed to be new spend.
    """
    groups = {}
    for path in sorted(parts.glob("ch*_CALL.json")):
        call = json.loads(path.read_text())
        allocation = call.get("billing_allocation")
        if not allocation:
            continue
        if allocation["stem"] != stem:
            raise ValueError("Cached billing allocation belongs to another take")
        # An intent written before POST is not proof that the call completed.
        if "submitted_chars" not in call:
            continue
        groups.setdefault(allocation["id"], []).append(call)
    rows = [json.loads(line) for line in LEDGER.read_text().splitlines() if line.strip()] if LEDGER.exists() else []
    for ident, calls in groups.items():
        matches = [r for r in rows if r.get("id") == ident]
        if len(matches) > 1:
            raise ValueError("Duplicate original billing allocation")
        if matches:
            event = matches[0]
            allocated_ids = {c.get("history_item_id") or c.get("request_id") for c in calls}
            recorded_ids = {c.get("history_item_id") or c.get("request_id") for c in event["new_api_calls"]}
            if not allocated_ids <= recorded_ids:
                raise ValueError("Billing allocation has unrecorded requests")
        else:
            allocation = calls[0]["billing_allocation"]
            if any(c["billing_allocation"] != allocation for c in calls):
                raise ValueError("Conflicting cached billing allocations")
            n = sum(c["submitted_chars"] for c in calls)
            billed = billed_calls(calls, len(calls))
            event = {**allocation, "chars": n, "chapter_count": len(calls),
                     "api_calls": calls, "new_api_calls": calls,
                     "billing": {"billed_credits": billed, "spend_credits": billed if billed is not None else n,
                                 "submitted_chars": n, "settled": billed is not None,
                                 "basis": "request_history_counter" if billed is not None else "provisional_characters"}}
            append_billing(event)
        log_billing_spend(event["billing"]["spend_credits"], event)


def recover_billing_only(out: Path, stem: str) -> int:
    """Accounting-only recovery: no token, balance, retake order or TAKE needed."""
    parts = out / "parts" / stem
    if not parts.is_dir():
        return 0
    with (out / f"{stem}_TAKE.billing.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        recover_call_billing(parts, stem)
    return 0


def reconcile_billing(out: Path, stem: str, token, mode, event_id: str | None = None) -> int:
    """GET history only. Retry-safe across crashes between either ledger and TAKE."""
    path = out / f"{stem}_TAKE.json"
    with path.with_suffix(".billing.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        has_take = path.exists()
        receipt_paths = None
        if has_take:
            take = json.loads(path.read_text())
            current_id = take.get("billing_event_id") or billing_identity(take)
        else:
            # A crash before TAKE leaves only chapter receipts; reconcile from those.
            if not event_id:
                raise ValueError("No TAKE receipt; pass --billing-event <voice-ledger id>")
            # Keep each receipt's own path: earlier chapters may be legacy cached
            # (no CALL file) and chapter numbers may exceed two digits.
            numbered = []
            for r in (out / "parts" / stem).glob("ch*_CALL.json"):
                m = re.fullmatch(r"ch(\d+)_CALL\.json", r.name)
                if m:
                    numbered.append((int(m.group(1)), r))
            numbered.sort()
            receipt_paths = [r for _, r in numbered]
            take = {"chapters": [{"history_item_id": json.loads(r.read_text()).get("history_item_id")}
                                 for r in receipt_paths], "api_calls": []}
            current_id = None
        event_id = event_id or current_id
        rows = [json.loads(line) for line in LEDGER.read_text().splitlines() if line.strip()]
        originals = [r for r in rows if r.get("kind") != "billing_reconciliation"
                     and ledger_identity(r) == event_id]
        if len(originals) != 1:
            raise ValueError("Need one original ledger event; ambiguous billing cannot be reconciled")
        original = originals[0]
        if original["stem"] != stem:
            raise ValueError("Billing event belongs to a different take")
        billing = original.get("billing")
        if (not isinstance(billing, dict) or type(billing.get("settled")) is not bool
                or any(type(billing.get(k)) is not int or billing[k] < 0 for k in ("spend_credits", "submitted_chars"))):
            raise ValueError("Matching billing event has malformed billing amounts")
        original_calls = original.get("new_api_calls", original.get("api_calls"))
        if not isinstance(original_calls, list) or any(not isinstance(c, dict) for c in original_calls):
            raise ValueError("Matching billing event has malformed request allocation")
        if not original_calls and not billing["settled"]:
            raise ValueError("Unsettled billing has no request allocation; cannot settle provisional spend to zero")
        if billing["settled"]:
            if original.get("id"):
                log_billing_spend(billing["spend_credits"], original)
            print("Original billing already settled; no correction needed")
            return 0
        # Older receipts did not identify which chapters were newly submitted.
        # Only migrate when the original invocation submitted every chapter.
        if "new_api_calls" not in original and billing["submitted_chars"] != original["chars"]:
            raise ValueError("Legacy mixed cached/new take lacks request allocation; cannot guess billing")
        saved_adjustments = [r for r in rows if r.get("id") == event_id + ":settled"
                             or (r.get("kind") == "billing_reconciliation" and r.get("original_event_id") == event_id)]
        if len(saved_adjustments) > 1:
            raise ValueError("Duplicate settlements for one billing event")
        if saved_adjustments:
            saved = saved_adjustments[0]
            if (saved.get("id") != event_id + ":settled" or saved.get("kind") != "billing_reconciliation"
                    or saved.get("original_event_id") != event_id or saved.get("stem") != stem):
                raise ValueError("Saved settlement is not a correctly typed reconciliation of this event")
            calls = saved.get("api_calls")
            if not isinstance(calls, list) or any(not isinstance(c, dict) for c in calls):
                raise ValueError("Saved settlement has malformed request allocation")
            # The settlement must cover exactly the original request set: no substitution or drops.
            def request_key(c):
                return (c.get("history_item_id"), c.get("request_id"))
            if sorted(map(request_key, calls), key=repr) != sorted(map(request_key, original_calls), key=repr):
                raise ValueError("Saved settlement does not match the original request set")
        else:
            calls = original_calls
        ids = [c.get("history_item_id") for c in calls]
        if not all(ids) or len(set(ids)) != len(ids):
            raise ValueError("Original requests need unique history identities")
        chapter_ids = {c.get("history_item_id") for c in take["chapters"]}
        if not set(ids) <= chapter_ids:
            raise ValueError("Original requests are absent from this take; use its original receipt")
        by_id = {c["history_item_id"]: c for c in calls}
        # Validate every chapter receipt before any export or write.
        pending_writes = []
        for i, chapter in enumerate(take["chapters"]):
            ident = chapter.get("history_item_id")
            if ident not in by_id:
                continue
            receipt = receipt_paths[i] if receipt_paths is not None else out / "parts" / stem / f"ch{i:02d}_CALL.json"
            saved = json.loads(receipt.read_text())
            if saved.get("history_item_id") != ident:
                raise ValueError("Chapter receipt no longer matches original request")
            want = by_id[ident].get("request_id")
            if saved.get("request_id") and want and saved["request_id"] != want:
                raise ValueError("Chapter receipt request identity mismatch")
            pending_writes.append((i, chapter, receipt, saved))
        film = re.search(r"02_Video-Projects/(\d{3})_", str(out.resolve()))
        film_key = original.get("film") or (
            f"{take['channel'].upper()}:{film.group(1)}" if film and take.get("channel") else "")

        def build_adjustment(billed: int) -> tuple[dict, dict]:
            settled = {**billing, "billed_credits": billed, "spend_credits": billed,
                       "settled": True, "basis": "request_history_counter"}
            return settled, {"id": event_id + ":settled", "kind": "billing_reconciliation",
                             "original_event_id": event_id, "at": original["at"],
                             "stem": stem, "chars": billing["submitted_chars"],
                             "api_calls": calls, "billing": settled,
                             "prior_spend_credits": billing["spend_credits"],
                             "spend_delta": billed - billing["spend_credits"],
                             "film": film_key}

        if saved_adjustments:
            # A saved settlement is trusted only if it is complete and self-consistent;
            # check it fully before any receipt mutation or ledger export.
            billed = billed_calls(calls, len(calls))
            if billed is None:
                raise ValueError("Saved settlement is not fully settled; resolve the corrupt reconciliation row")
            settled, adjustment = build_adjustment(billed)
            if any(saved_adjustments[0].get(k) != v for k, v in adjustment.items()):
                raise ValueError("Settled billing conflicts with previous reconciliation")
        # New events have a retry-safe baseline receipt. Repair a failed initial
        # export before applying its delta. Legacy exports have no such identity.
        if original.get("id"):
            log_billing_spend(billing["spend_credits"], original)
        if not saved_adjustments:
            for call in calls:
                refresh_call(call, token, mode)
        for call in take.get("api_calls") or []:
            if call.get("history_item_id") in by_id:
                call.update(by_id[call["history_item_id"]])
        # Persist read-back to the exact chapter receipt, including pending reads.
        for i, chapter, receipt, saved in pending_writes:
            ident = chapter["history_item_id"]
            saved.update({k: v for k, v in by_id[ident].items() if v is not None})
            write_json(receipt, saved)
            chapter.update(history_char_delta=saved.get("history_char_delta"),
                           applied_settings=saved.get("applied_settings"))
        billed = billed_calls(calls, len(calls))
        if billed is None:
            if event_id == current_id:
                take["new_api_calls"] = calls
            if has_take:
                write_json(path, take)
            print("Billing still pending; no spend correction recorded")
            return 0
        settled, adjustment = build_adjustment(billed)
        # Reuse the durable adjustment on retry (including its observed time).
        existing = [r for r in rows if r.get("id") == adjustment["id"]]
        if existing:
            if any(existing[0].get(k) != v for k, v in adjustment.items()):
                raise ValueError("Settled billing conflicts with previous reconciliation")
            adjustment = existing[0]
        else:
            adjustment["observed_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        append_billing(adjustment)
        log_billing_spend(adjustment["spend_delta"], adjustment, correction=True)
        if event_id == current_id:
            take.update(billing=settled, billing_event_id=event_id, new_api_calls=calls)
        else:
            take.setdefault("billing_reconciliations", {})[event_id] = settled
        if has_take:
            write_json(path, take)
        print("Billing settled; append-only adjustment recorded")
        return 0


def estimate_credits(chars: int, ledger: Path | None = None) -> dict:
    """Median of the latest ten settled invocations, +10%; no duplicate corrections."""
    ledger = ledger or LEDGER
    samples = []
    try:
        lines = ledger.read_text().splitlines()
    except FileNotFoundError:
        lines = []
    rows = []
    for line in lines:
        try:
            row = json.loads(line)
            if isinstance(row, dict):
                rows.append(row)
        except ValueError:
            continue
    corrections = {}
    for r in rows:
        if r.get("kind") == "billing_reconciliation" and isinstance(r.get("original_event_id"), str):
            corrections.setdefault(r["original_event_id"], []).append(r)
    # Duplicate corrections are ambiguous; neither is used as a sample.
    corrected = {k: v[0] for k, v in corrections.items() if len(v) == 1}
    ambiguous = {k for k, v in corrections.items() if len(v) > 1}
    for original in rows:
        if original.get("kind") == "billing_reconciliation":
            continue
        try:
            ident = original.get("id") or (billing_identity(original) if "stem" in original else None)
            if ident in ambiguous:
                continue
            row = corrected.get(ident, original)
            if not isinstance(row.get("at", ""), str) or not isinstance(row.get("billing", {}), dict):
                continue
            n = row.get("billing", {}).get("submitted_chars", row.get("chars"))
            if type(n) is not int or n <= 0:
                continue
            calls = row.get("new_api_calls", row.get("api_calls")) or []
            if not isinstance(calls, list) or any(not isinstance(c, dict) for c in calls):
                continue
            count = len(calls) if "new_api_calls" in row or row.get("kind") == "billing_reconciliation" else row.get("chapter_count", len(calls))
            delta = billed_calls(calls, count) if calls else None
            if delta is not None and delta > 0:
                samples.append((row.get("at", ""), delta / n))
        except (ValueError, TypeError, AttributeError, KeyError):
            continue
    ratios = [ratio for _, ratio in sorted(samples, key=lambda v: v[0])[-10:]]
    ratio = statistics.median(ratios) if ratios else None
    return {"expected_billed_credits": math.ceil(chars * ratio * 1.10) if ratios else chars,
            "samples": len(ratios), "median_credits_per_char": ratio, "margin_pct": 10,
            "basis": "request_history_counter" if ratios else "conservative_characters",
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
            if item.get("history_item_id") and item["history_item_id"] != history_item_id:
                raise ValueError("History receipt identity mismatch")
            chg_from = item.get("character_count_change_from")
            chg_to = item.get("character_count_change_to")
            return {
                "history_item_id": item.get("history_item_id") or history_item_id,
                "request_id": item.get("request_id"),
                "model_id": item.get("model_id"),
                "output_format": item.get("output_format"),
                "settings": item.get("settings"),
                "character_count_change": None
                if type(chg_from) is not int or type(chg_to) is not int or chg_from < 0 or chg_to < chg_from
                else chg_to - chg_from,
            }
        if code in (400, 404) and attempt + 1 < retries:
            time.sleep(delay_s)
            continue
        if code not in (400, 404):
            raise RuntimeError(f"History GET failed HTTP {code}; retry billing read after resolving provider access/service error")
        break
    # 400/404 are the provider's not-yet-visible history responses; retry later.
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
    receipt = dest.with_name(dest.stem + "_CALL.json")
    intent = json.loads(receipt.read_text()) if receipt.exists() else {}
    call = {**intent, "settings_sent": sent, "history_item_id": history_id or None,
            "request_id": hdrs.get("request-id"), "character_cost_header": hdrs.get("character-cost"),
            "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "submitted_chars": len(text)}
    # Save the paid response before GET can fail (or any conversion/Scribe work).
    write_json(receipt, call)
    refresh_call(call, token, mode)
    write_json(receipt, call)
    return call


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
    ap.add_argument("--reconcile-billing", action="store_true", help="GET-only settlement of an existing take; no TTS, Scribe or audio work")
    ap.add_argument("--recover-billing", action="store_true",
                    help="accounting-only: export paid chapter CALL receipts to both ledgers; no API, TTS or audio work")
    ap.add_argument("--billing-event", help="original voice-ledger event id, when a cached retry superseded its TAKE receipt")
    a = ap.parse_args(argv)
    if a.billing_event and not a.reconcile_billing:
        ap.error("--billing-event requires --reconcile-billing")
    if a.recover_billing:
        if a.reconcile_billing or a.rescore or a.dry_run or a.script or a.text is not None or a.text_file or a.retake or a.sample:
            ap.error("--recover-billing only accepts an existing --out and --stem")
        return recover_billing_only(a.out, a.stem)
    if a.reconcile_billing:
        if a.rescore or a.dry_run or a.script or a.text is not None or a.text_file or a.retake or a.sample:
            ap.error("--reconcile-billing only accepts an existing --out and --stem")
        from el_auth import load_token
        token, mode = load_token(prefer_api_key=True)
        return reconcile_billing(a.out, a.stem, token, mode, a.billing_event)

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
        if not a.dry_run:
            # The output guard blocks generation, not accounting for calls already paid.
            recover_billing_only(a.out, a.stem)
        print(f"vo_take: {a.stem} already exists; one take only (pass --retake <Claude id> if cleared)", file=sys.stderr)
        return 2
    estimate = estimate_credits(chars)
    print(f"Expected billed credits: {estimate['expected_billed_credits']} "
          f"({estimate['samples']} settled takes, 10% margin; {estimate['basis']}); "
          f"hard-stop budget: {estimate['hard_stop_credits']}, reserve: {a.floor}")
    if a.dry_run:
        print("dry run: nothing spent")
        return 0

    # Account for earlier paid calls before any balance gate: recovery never needs budget.
    recover_billing_only(a.out, a.stem)
    from el_auth import load_token
    token, mode = load_token(prefer_api_key=True)
    before = credits(token, mode)
    stop = spend_check(before["remaining"], estimate["hard_stop_credits"], a.floor)
    if stop:
        print(f"vo_take: {stop}", file=sys.stderr)
        return 3

    parts = a.out / "parts" / a.stem
    parts.mkdir(parents=True, exist_ok=True)
    original_at = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    film = re.search(r"02_Video-Projects/(\d{3})_", str(a.out.resolve()))
    allocation = {"id": "vo:" + uuid.uuid4().hex, "at": original_at, "stem": a.stem,
                  "film": f"{channel.upper()}:{film.group(1)}" if film else ""}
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
            write_json(receipt, {"billing_allocation": allocation})
            call_meta = speak(token, mode, c["text"], cm, voice_settings=active_settings)
            call_meta.update(billing_allocation=allocation, submitted_chars=len(c["text"]))
            new_calls.append(call_meta)
            submitted_chars += len(c["text"])
            new_call_count += 1
            call_meta["text_sha256"] = text_sha
            write_json(receipt, call_meta)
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
    # Refresh cached and new receipts, but account only for this invocation's new requests.
    for call in api_calls:
        refresh_call(call, token, mode)
    for i, row in enumerate(meta):
        call = next((c for c in api_calls if row.get("history_item_id") and c.get("history_item_id") == row["history_item_id"]), None)
        if call:
            write_json(parts / f"ch{i:02d}_CALL.json", call)
            row.update(history_char_delta=call.get("history_char_delta"), applied_settings=call.get("applied_settings"))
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
        "api_calls": api_calls, "new_api_calls": new_calls,
        "orders": a.order, "retake_of": a.retake, "chapters": meta, "gap_s": a.gap,
        "credit_estimate": estimate, "billing": billing,
        "spoken_chars": chars, "words": len(expected_for_scribe.split()), "duration_s": round(duration(wav), 3),
        "loudness": loud, "sha256_mp3": hashlib.sha256(mp3.read_bytes()).hexdigest(),
        "scribe": {"transcript": heard, "audio_tags_stripped": tagged, **diff},
        "vo_check": verdict(diff, loud["lufs_integrated"]),
        "credits": {"before": before, "after": after, "counter_delta": None if None in (before["used"], after["used"])
                    else after["used"] - before["used"]},
        "text": full, "text_for_scribe": expected_for_scribe, "made_at": original_at,
    }
    if storyteller and any(row["vo_check"] != "PASS" for row in meta):
        take["vo_check"] = "REVIEW (chapter check; retake weak chapter once)"
    film = re.search(r"02_Video-Projects/(\d{3})_", str(a.out.resolve()))
    take["billing_event_id"] = allocation["id"]
    write_json(a.out / f"{a.stem}_TAKE.json", take)
    if voice_test:
        consume_voice_test()
    ledger_row = {"at": take["made_at"], "stem": a.stem, "chars": chars, "orders": a.order,
                  "billing": billing, "chapter_count": len(chapters), "credit_estimate": estimate,
                  "remaining_before": before["remaining"], "voice_preset": preset_name, "channel": channel,
                  "settings_sent": active_settings, "settings_applied": applied_summary, "api_calls": api_calls, "voice_test": voice_test}
    if a.sample:
        ledger_row["sample_preset"] = a.sample
        ledger_row["settings_applied"] = applied_summary
    ledger_row.update(id=take["billing_event_id"], new_api_calls=new_calls,
                      film=f"{channel.upper()}:{film.group(1)}" if film else "")
    append_billing(ledger_row)
    log_billing_spend(spend_amount, ledger_row)
    print(f"{take['vo_check']}: {a.stem} {take['duration_s']} s, LUFS {loud['lufs_integrated']}, "
          f"Scribe {diff['match_rate_pct']}% ({len(diff['mismatches'])} mismatch runs), {spend_amount} credits ({billing['basis']}), {chars} submitted chars")
    return 0 if take["vo_check"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
