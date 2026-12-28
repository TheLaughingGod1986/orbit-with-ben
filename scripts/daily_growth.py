#!/usr/bin/env python3
"""The daily growth report Ben asked for (26 Dec 2026): views, subscribers and watch hours, day by day.

  python3 scripts/daily_growth.py                              # every channel, the last seven days
  python3 scripts/daily_growth.py --channel <slug> --days 14   # one channel, as named in channels/
  python3 scripts/daily_growth.py --channel <slug> --live      # right now, film by film, with watch hours beside the views
      [--studio <video id>=<hours>]                            # a newer watch-hour figure read in Studio for one film

Views and subscribers come from the public counts in the 06:40 daily snapshots. Watch hours come from YouTube
Analytics (`channel_daily.json`), which runs about two days late. A figure that has not arrived says "not in yet",
never zero. Read only: it changes nothing, and only `--live` uses the network (the channel's public feed).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import sys
import urllib.request
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import channels  # noqa: E402

WAIT = "not in yet"


def load(folder: pathlib.Path) -> tuple[dict[str, dict], dict[str, dict], dict]:
    """Snapshots by morning, YouTube's daily rows by day, and the board's targets (with Studio's own qualifying hours)."""
    snaps = {}
    for path in sorted((folder / "snapshots").glob("20*.json")):
        try:
            snap = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(snap.get("videos"), list):
            snaps[path.stem] = snap
    try:
        rows = {r["day"]: r for r in json.loads((folder / "channel_daily.json").read_text(encoding="utf-8"))["rows"]}
    except (OSError, ValueError, KeyError):
        rows = {}
    try:
        board = json.loads((folder / "board.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        board = {}
    try:
        read = json.loads((folder / "studio_read.json").read_text(encoding="utf-8"))
        board["qualifying"] = {"hours": read["eligibleWatchHours"], "readAt": read["eligibleWatchHoursReadAt"]}
    except (OSError, ValueError, KeyError):
        pass
    return snaps, rows, board


def counts(snap: dict) -> dict[str, int]:
    return {v["id"]: v["views"] for v in snap["videos"] if isinstance(v.get("views"), int)}


def report(snaps: dict[str, dict], rows: dict[str, dict], days: int = 7) -> list[dict]:
    """One row per day, oldest first. The count taken on a morning closes the day before it."""
    out = []
    mornings = sorted(snaps)
    for morning in mornings[-days:]:
        closes = dt.date.fromisoformat(morning) - dt.timedelta(days=1)
        before = closes.isoformat()
        row = {"day": before, "views": None, "subs": None, "hours": None, "top": []}
        if before in snaps:
            new, old = counts(snaps[morning]), counts(snaps[before])
            # A film deleted overnight takes its views with it. That is not a loss of viewers, so it is left out.
            gains = {i: n - old.get(i, 0) for i, n in new.items()}
            row["views"] = sum(gains.values())
            titles = {v["id"]: v.get("title", "") for v in snaps[morning]["videos"]}
            row["top"] = [(titles[i], g) for i, g in sorted(gains.items(), key=lambda x: -x[1]) if g > 0][:2]
            a, b = ((snaps[m].get("totals") or {}).get("subscribers") for m in (before, morning))
            if isinstance(a, int) and isinstance(b, int):
                row["subs"] = b - a
        got = rows.get(before)
        if got and isinstance(got.get("minutes"), (int, float)):
            row["hours"] = got["minutes"] / 60
        out.append(row)
    return out


def _signed(n: int | None) -> str:
    return "missing count" if n is None else f"{n:+d}" if n else "0"


def _short(title: str) -> str:
    return title if len(title) <= 44 else title[:43].rstrip() + "…"


def render(name: str, snaps: dict, rows: dict, board: dict, days: int = 7) -> str:
    if not snaps:
        return f"{name}: no daily counts found."
    table = report(snaps, rows, days)
    last = snaps[max(snaps)]
    subs = (last.get("totals") or {}).get("subscribers")
    lines = [f"{name}, counted {max(snaps)} at 06:40 UTC", "",
             f"Total views: {sum(counts(last).values()):,}. Subscribers: {subs if subs is not None else WAIT}."]
    for t in board.get("targets") or []:
        if t.get("current") is not None and t.get("target"):
            lines.append(f"Goal, {t['name'].lower()}: {t['current']:,} of {t['target']:,}.")
    own = board.get("qualifying") or {}
    if isinstance(own.get("hours"), (int, float)) and own.get("readAt"):
        read = dt.date.fromisoformat(own["readAt"][:10])
        lines.append(f"YouTube's own count towards the watch-hour goal: {own['hours']:,}, read {read:%a} {read.day} {read:%b}. This is the one "
                     "that counts. It runs several days behind and leaves out Shorts and extra people sharing a TV.")
    lines += ["", "| Day | Views | Subscribers | Watch hours | Mostly from |", "|---|---|---|---|---|"]
    for r in reversed(table):
        day = dt.date.fromisoformat(r["day"]).strftime("%a %-d %b")
        hours = WAIT if r["hours"] is None else f"{r['hours']:.1f}"
        lines.append(f"| {day} | {_signed(r['views'])} | {_signed(r['subs'])} | {hours} | "
                     f"{'; '.join(_short(t) for t, _ in r['top']) or '-'} |")
    known = [r for r in table if r["views"] is not None]
    timed = [r for r in table if r["hours"] is not None]
    gap = len(table) - len(known)
    lines += ["", f"Over {len(known)} days: {_signed(sum(r['views'] for r in known))} views, "
              f"{_signed(sum(r['subs'] or 0 for r in known))} subscribers."
              + (f" {gap} day{'s' if gap != 1 else ''} without a count." if gap else "")]
    if timed:
        lines.append(f"Watch hours so far for {len(timed)} of those days: {sum(r['hours'] for r in timed):.1f}. "
                     "YouTube sends them about two days late.")
    return "\n".join(lines)


FEED = "https://www.youtube.com/feeds/videos.xml?channel_id="
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}


def feed(channel_id: str) -> dict[str, dict]:
    """The channel's public feed: its fifteen newest videos with their view counts now. It plays nothing."""
    with urllib.request.urlopen(FEED + channel_id, timeout=20) as r:
        root = ET.fromstring(r.read())
    out = {}
    for e in root.findall("a:entry", NS):
        stat = e.find(".//m:statistics", NS)
        if stat is not None:
            out[e.findtext("yt:videoId", "", NS)] = {"title": e.findtext("a:title", "", NS), "views": int(stat.get("views", 0))}
    return out


def live(name: str, snaps: dict, now: dict[str, dict], board: dict, studio: dict[str, float] | None = None) -> str:
    """Views now against the last morning count, with each film's watch hours beside them. Ben, 28 Dec 2026: "Can we
    start to report watch hours in these number reports to". YouTube's hours stop about two days back, so a film too
    new to have any says "not in yet" unless a Studio figure is given."""
    if not snaps:
        return f"{name}: no daily counts found."
    studio = studio or {}
    last = snaps[max(snaps)]
    old = counts(last)
    got = last.get("analytics") or {}
    timed = {i: v["minutes"] / 60 for i, v in (got.get("lifetime") or {}).items() if isinstance(v.get("minutes"), (int, float))}
    films = {v["id"]: {"title": v.get("title", ""), "views": v["views"]} for v in last["videos"]
             if v["id"] in old and v.get("privacy", "public") == "public"}
    films.update(now)
    rows = []
    for i, f in films.items():
        hours, then = studio.get(i, timed.get(i)), ((got.get("lifetime") or {}).get(i) or {}).get("views")
        # Minutes a view needs both figures from the same day, so it is left out beside a newer Studio figure.
        each = hours * 60 / then if hours is not None and then and i not in studio else None
        # The public feed can lag behind the morning count; a count never goes down here.
        views = max(f["views"], old.get(i, 0))
        rows.append({"gained": views - old.get(i, 0), "views": views, "title": f["title"], "hours": hours, "each": each,
                     "star": "*" if i in studio else ""})
    rows.sort(key=lambda r: (-r["gained"], -r["views"]))
    asof = f"{dt.date.fromisoformat(got['through']):%a %-d %b}" if got.get("through") else "no date"
    lines = [f"{name}, live now against the count of {max(snaps)} at 06:40 UTC", "",
             f"Views: {sum(r['views'] for r in rows):,} ({_signed(sum(r['gained'] for r in rows))}). "
             f"Watch hours: {sum(r['hours'] or 0 for r in rows):.1f}.",
             f"Hours run to {asof}" + ("; * = read in Studio since then." if studio else "."), "",
             "| Film | Views | Gained | Watch hours | Minutes a view |", "|---|---|---|---|---|"]
    for r in rows:
        shown = WAIT if r["hours"] is None else f"{r['hours']:.1f}{r['star']}"
        lines.append(f"| {_short(r['title'])} | {r['views']:,} | {_signed(r['gained'])} | {shown} | "
                     f"{'-' if r['each'] is None else format(r['each'], '.1f')} |")
    own = board.get("qualifying") or {}
    if isinstance(own.get("hours"), (int, float)) and own.get("readAt"):
        read = dt.date.fromisoformat(own["readAt"][:10])
        goal = next((t["target"] for t in board.get("targets") or [] if "hour" in t.get("name", "").lower() and t.get("target")), None)
        lines += ["", f"YouTube's own count towards the watch-hour goal: {own['hours']:,}" + (f" of {goal:,}" if goal else "")
                  + f", read {read:%a} {read.day} {read:%b}."]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--channel", choices=channels.slugs(), help="one channel; every channel when left out")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--live", action="store_true", help="views now, film by film, with watch hours")
    ap.add_argument("--studio", action="append", default=[], metavar="ID=HOURS", help="a newer Studio watch-hour figure (with --live)")
    args = ap.parse_args(argv)
    missing = 0
    newer = {i: float(h) for i, h in (x.rsplit("=", 1) for x in args.studio)}
    for n, slug in enumerate([args.channel] if args.channel else channels.slugs()):
        snaps, rows, board = load(channels.analytics_dir(slug))
        missing += not snaps
        text = (live(channels.name(slug), snaps, feed(channels.youtube_id(slug)), board, newer) if args.live
                else render(channels.name(slug), snaps, rows, board, max(1, args.days)))
        print(("\n" if n else "") + text)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
