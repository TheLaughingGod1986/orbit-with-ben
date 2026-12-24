#!/usr/bin/env python3
"""Rising-film alarm: flag any long video that gains 20+ public views overnight.

Pure analysis over daily channel snapshots (`snapshots/20*.json`):
  - A long is RISING when it gains 20 or more public views between two consecutive
    morning counts and has been public for more than two days (>48 h).
  - It stays RISING until it gains under 10 views on two mornings running.
  - A missing count (missing snapshot day, absent video, or null views) is unknown,
    never zero: the per-day average across the gap is used and explicitly reported.
  - Shorts and non-public (private/unlisted) videos are ignored.

  python3 scripts/rising.py --all                 # print currently rising longs across every channel
  python3 scripts/rising.py --all --post          # also post one studio-thread line on rise start / end
  python3 scripts/rising.py --channel ww2 --is-rising  # exit 0 if a long is rising on that channel, else 1

Read-only over snapshots; `--post` writes only to the studio thread and its own
dedupe state file. Changes nothing on YouTube.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import subprocess
import sys
import tempfile
from typing import Any, Callable, Iterable

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import channels  # noqa: E402

START_GAIN = 20.0
MIN_AGE_DAYS = 2.0
END_GAIN = 10.0
END_MORNINGS = 2
# LEARNINGS rule 57 (Ben, 24 Dec 2026): the end of a rise is when a title test may first be considered.
AFTER_RISE = "If it still averages 300 or more showings a day in Studio, it qualifies for a title test (rule 57)."
DEFAULT_MORNING_TIME = "06:40:00+00:00"
DEFAULT_STATE_NAME = "rising_state.json"


def _parse_date(snap: dict[str, Any]) -> dt.date | None:
    raw = snap.get("date") or (str(snap.get("takenAt") or "")[:10])
    if not raw or len(str(raw)) < 10:
        return None
    try:
        return dt.date.fromisoformat(str(raw)[:10])
    except ValueError:
        return None


def _parse_ts(text: Any, *, fallback_date: str | None = None) -> dt.datetime | None:
    if isinstance(text, str) and text.strip():
        try:
            parsed = dt.datetime.fromisoformat(text.strip().replace("Z", "+00:00"))
            return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
    if fallback_date:
        try:
            return dt.datetime.fromisoformat(f"{fallback_date}T{DEFAULT_MORNING_TIME}")
        except ValueError:
            return None
    return None


def _clean_title(title: Any) -> str:
    return " ".join(str(title or "Untitled").split())


def _short_date(iso_date: str) -> str:
    d = dt.date.fromisoformat(iso_date)
    return f"{d.day} {d.strftime('%b')}"


def _fmt_rate(rate: float) -> str:
    return str(int(round(rate))) if abs(rate - round(rate)) < 1e-9 else f"{rate:.1f}"


def _mornings_word(n: int) -> str:
    return "morning" if n == 1 else "mornings"


def analyse(snapshots: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Pure function over daily snapshots for one channel.

    Returns a dict with:
      - latest_date: ISO date of the newest snapshot (or None)
      - rising: currently rising public longs (sorted by latest per-day gain desc)
      - events: chronological list of all 'start' and 'end' transitions
      - latest_events: transitions that occurred on latest_date
      - videos: per-video state keyed by video id
    """
    by_date: dict[dt.date, dict[str, Any]] = {}
    for snap in snapshots:
        if not isinstance(snap, dict):
            continue
        sdate = _parse_date(snap)
        if sdate is not None:
            by_date[sdate] = snap

    ordered_dates = sorted(by_date)
    if not ordered_dates:
        return {"latest_date": None, "rising": [], "events": [], "latest_events": [], "videos": {}}

    latest_date = ordered_dates[-1]
    videos: dict[str, dict[str, Any]] = {}
    events: list[dict[str, Any]] = []

    for sdate in ordered_dates:
        snap = by_date[sdate]
        date_iso = sdate.isoformat()
        snap_ts = _parse_ts(snap.get("takenAt"), fallback_date=date_iso)

        for v in snap.get("videos") or []:
            if not isinstance(v, dict) or v.get("format") != "long":
                continue
            vid = v.get("id")
            if not vid:
                continue
            privacy = str(v.get("privacy") or "").lower()
            if privacy != "public":
                if vid in videos:
                    videos[vid]["last_seen_privacy"] = privacy
                    videos[vid]["rising"] = False
                    videos[vid]["low_streak"] = 0
                continue

            raw_views = v.get("views")
            has_count = isinstance(raw_views, (int, float)) and not isinstance(raw_views, bool)

            st = videos.get(vid)
            if st is None:
                st = {
                    "id": vid,
                    "title": _clean_title(v.get("title")),
                    "published_at": v.get("publishedAt"),
                    "last_public_date": None,
                    "last_public_views": None,
                    "last_seen_privacy": "public",
                    "rising": False,
                    "low_streak": 0,
                    "rise_start": None,
                    "last_step": None,
                    "events": [],
                }
                videos[vid] = st
            else:
                if v.get("title"):
                    st["title"] = _clean_title(v.get("title"))
                if v.get("publishedAt"):
                    st["published_at"] = v.get("publishedAt")
                st["last_seen_privacy"] = "public"

            if not has_count:
                # Missing count is unknown, never zero: keep prior baseline and rising state intact.
                continue

            views = int(raw_views)
            pub_ts = _parse_ts(v.get("publishedAt") or st.get("published_at"))
            age_days = ((snap_ts - pub_ts).total_seconds() / 86400.0) if (snap_ts and pub_ts) else None

            if st["last_public_date"] is not None:
                prev_date = dt.date.fromisoformat(st["last_public_date"])
                days = (sdate - prev_date).days
                if days > 0:
                    prev_views = int(st["last_public_views"])
                    gain = views - prev_views
                    per_day = gain / days
                    gap = days > 1
                    missing_mornings = days - 1
                    step = {
                        "date": date_iso,
                        "prev_date": st["last_public_date"],
                        "days": days,
                        "gap": gap,
                        "missing_mornings": missing_mornings,
                        "gain": gain,
                        "per_day": per_day,
                        "views": views,
                        "prev_views": prev_views,
                        "age_days": age_days,
                    }
                    st["last_step"] = step

                    if not st["rising"]:
                        if age_days is not None and age_days > MIN_AGE_DAYS and per_day >= START_GAIN:
                            st["rising"] = True
                            st["low_streak"] = 0
                            st["rise_start"] = date_iso
                            ev = {
                                "kind": "start",
                                "id": vid,
                                "title": st["title"],
                                "rise_start": date_iso,
                                **step,
                            }
                            st["events"].append(ev)
                            events.append(ev)
                    else:
                        if per_day < END_GAIN:
                            st["low_streak"] += 1
                            if st["low_streak"] >= END_MORNINGS:
                                rise_start = st["rise_start"]
                                st["rising"] = False
                                st["low_streak"] = 0
                                st["rise_start"] = None
                                ev = {
                                    "kind": "end",
                                    "id": vid,
                                    "title": st["title"],
                                    "rise_start": rise_start,
                                    **step,
                                }
                                st["events"].append(ev)
                                events.append(ev)
                        else:
                            st["low_streak"] = 0

            st["last_public_date"] = date_iso
            st["last_public_views"] = views

    latest_iso = latest_date.isoformat()
    rising: list[dict[str, Any]] = []
    for st in videos.values():
        if not st["rising"] or st["last_seen_privacy"] != "public":
            continue
        step = st["last_step"] or {}
        rising.append({
            "id": st["id"],
            "title": st["title"],
            "rise_start": st["rise_start"],
            "views": st["last_public_views"],
            "last_public_date": st["last_public_date"],
            "missing_today": st["last_public_date"] != latest_iso,
            "low_streak": st["low_streak"],
            "last_step": step,
        })

    rising.sort(key=lambda r: (-(r["last_step"].get("per_day", 0.0)), r["title"]))
    latest_events = [ev for ev in events if ev["date"] == latest_iso]
    return {
        "latest_date": latest_iso,
        "rising": rising,
        "events": events,
        "latest_events": latest_events,
        "videos": videos,
    }


def load_snapshots(snapshots_dir: pathlib.Path, *, up_to: str | None = None) -> list[dict[str, Any]]:
    """Read daily snapshot JSONs from `snapshots_dir`, optionally capped at `up_to` (YYYY-MM-DD)."""
    if not snapshots_dir.is_dir():
        return []
    out: list[dict[str, Any]] = []
    for path in sorted(snapshots_dir.glob("20*.json")):
        if up_to and path.stem > up_to:
            continue
        snap = json.loads(path.read_text(encoding="utf-8"))
        if up_to:
            sdate = _parse_date(snap)
            if sdate and sdate.isoformat() > up_to:
                continue
        out.append(snap)
    return out


def format_event_line(channel_name: str, ev: dict[str, Any]) -> str:
    """One plain-word studio-thread line for a rise start or end (no ids anywhere)."""
    title = _clean_title(ev.get("title"))
    rate = _fmt_rate(float(ev["per_day"]))
    gain = int(ev["gain"])
    views = int(ev["views"])
    days = int(ev["days"])
    missing = int(ev.get("missing_mornings", max(0, days - 1)))
    morn = _mornings_word(missing)

    if ev["kind"] == "start":
        if ev.get("gap"):
            return (
                f"Rising film ({channel_name}): {title} averaged {rate} views a day across a "
                f"{days}-day gap ({gain} views, {missing} missing {morn}; {views} total) — "
                f"leave it alone until it gains under 10 on two mornings running."
            )
        return (
            f"Rising film ({channel_name}): {title} gained {gain} views overnight ({views} total) — "
            f"leave it alone until it gains under 10 on two mornings running."
        )

    since = _short_date(str(ev["rise_start"]))
    if ev.get("gap"):
        return (
            f"Rise ended ({channel_name}): {title} gained under 10 views a day on two mornings running "
            f"(averaged {rate} a day across a {days}-day gap, {missing} missing {morn}; "
            f"{views} total, rising since {since}). {AFTER_RISE}"
        )
    return (
        f"Rise ended ({channel_name}): {title} gained under 10 views on two mornings running "
        f"({gain} overnight, {views} total, rising since {since}). {AFTER_RISE}"
    )


def format_rising_line(item: dict[str, Any]) -> str:
    """Human-readable status line for `rising.py --all`."""
    title = _clean_title(item.get("title"))
    since = item.get("rise_start") or "?"
    views = item.get("views")
    if item.get("missing_today"):
        return (
            f"  {title}: today's count missing (unknown; last seen {item['last_public_date']} "
            f"at {views} views, rising since {since})"
        )
    step = item.get("last_step") or {}
    if step.get("gap"):
        days = int(step["days"])
        missing = int(step.get("missing_mornings", days - 1))
        morn = _mornings_word(missing)
        return (
            f"  {title}: +{step['gain']} over {days} days ({_fmt_rate(float(step['per_day']))}/day avg "
            f"across {missing} missing {morn}; {views} views, rising since {since})"
        )
    return f"  {title}: +{step.get('gain', 0)} overnight ({views} views, rising since {since})"


def format_report(channel_results: list[tuple[str, str, dict[str, Any]]]) -> str:
    """Format `--all` / `--channel` stdout report across one or more channels."""
    lines: list[str] = []
    any_rising = False
    for _slug, cname, res in channel_results:
        rising = res.get("rising") or []
        ended = [ev for ev in (res.get("latest_events") or []) if ev["kind"] == "end"]
        if rising:
            any_rising = True
            lines.append(f"{cname} — RISING ({len(rising)}):")
            for item in rising:
                lines.append(format_rising_line(item))
        if ended:
            lines.append(f"{cname} — RISE ENDED ({len(ended)}):")
            for ev in ended:
                lines.append(f"  {format_event_line(cname, ev)}")
    if not any_rising and not lines:
        return "No rising long films."
    if not any_rising:
        lines.insert(0, "No rising long films.")
    return "\n".join(lines)


def event_key(slug: str, ev: dict[str, Any]) -> str:
    return f"{slug}:{ev['id']}:{ev['rise_start']}:{ev['kind']}"


def default_state_path() -> pathlib.Path:
    return channels.studio_records(DEFAULT_STATE_NAME)


def load_state(path: pathlib.Path) -> dict[str, Any]:
    if not path.is_file():
        return {"schemaVersion": 1, "posted": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("posted"), dict):
        return {"schemaVersion": 1, "posted": {}}
    return data


def save_state(path: pathlib.Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(path)


def _post_to_studio_thread(text: str) -> None:
    script = ROOT / "scripts" / "studio_thread.py"
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as tf:
        tf.write(text)
        tmp_path = pathlib.Path(tf.name)
    try:
        r = subprocess.run(
            [sys.executable, str(script), "post", "-f", str(tmp_path)],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if r.returncode != 0:
            msg = (r.stderr or r.stdout or f"exit {r.returncode}").strip()
            raise RuntimeError(f"studio_thread post failed: {msg}")
    finally:
        tmp_path.unlink(missing_ok=True)


def post_updates(
    channel_results: list[tuple[str, str, dict[str, Any]]],
    *,
    state_path: pathlib.Path | None = None,
    poster: Callable[[str], None] | None = None,
) -> list[str]:
    """Post one thread line per newly started or ended rise on the latest morning count.

    Deduplicates with `state_path` so repeated runs on the same day never double-post.
    State is updated only after posting succeeds.
    """
    spath = state_path or default_state_path()
    state = load_state(spath)
    posted: dict[str, Any] = state["posted"]

    pending: list[tuple[str, str, str, dict[str, Any]]] = []
    for slug, cname, res in channel_results:
        for ev in res.get("latest_events") or []:
            key = event_key(slug, ev)
            if key in posted:
                continue
            pending.append((key, slug, format_event_line(cname, ev), ev))

    if not pending:
        return []

    lines = [line for _, _, line, _ in pending]
    body = "\n".join(lines) + "\n"
    (poster or _post_to_studio_thread)(body)

    for key, slug, _line, ev in pending:
        posted[key] = {
            "channel": slug,
            "date": ev["date"],
            "rise_start": ev["rise_start"],
            "kind": ev["kind"],
        }
    save_state(spath, state)
    return lines


def inspect_channels(slugs: Iterable[str], *, up_to: str | None = None) -> list[tuple[str, str, dict[str, Any]]]:
    out: list[tuple[str, str, dict[str, Any]]] = []
    for slug in slugs:
        folder = pathlib.Path(channels.analytics_dir(slug))
        folder = folder if folder.is_absolute() else ROOT / folder
        snaps = load_snapshots(folder / "snapshots", up_to=up_to)
        out.append((slug, channels.name(slug), analyse(snaps)))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true", help="check every plugged-in channel")
    ap.add_argument("--channel", action="append", dest="channels_list", help="check a specific channel slug")
    ap.add_argument("--as-of", dest="as_of", help="evaluate snapshots up to YYYY-MM-DD inclusive")
    ap.add_argument("--post", action="store_true", help="post rise start/end lines to the studio thread")
    ap.add_argument("--state", help="path to posted-events state JSON")
    ap.add_argument("--is-rising", action="store_true", help="exit 0 if any checked channel has a rising long, else 1")
    ap.add_argument("--json", action="store_true", dest="as_json", help="output JSON")
    a = ap.parse_args(argv)

    slugs = a.channels_list if a.channels_list else channels.slugs()
    results = inspect_channels(slugs, up_to=a.as_of)

    if a.post:
        state_path = pathlib.Path(a.state) if a.state else default_state_path()
        post_updates(results, state_path=state_path)

    if a.is_rising:
        return 0 if any(res["rising"] for _, _, res in results) else 1

    if a.as_json:
        payload = {slug: {"channel": cname, **res} for slug, cname, res in results}
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(format_report(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
