#!/usr/bin/env python3
"""The daily growth report Ben asked for (26 Dec 2026): views, subscribers and watch hours, day by day.

  python3 scripts/daily_growth.py                              # every channel, the last seven days
  python3 scripts/daily_growth.py --channel <slug> --days 14   # one channel, as named in channels/
  python3 scripts/daily_growth.py --channel <slug> --live      # right now, film by film, with watch hours beside the views
      [--studio <video id>=<hours>]                            # a newer watch-hour figure read in Studio for one film

`--live` also shows the hours each film gained, to the minute where both readings are exact: today's in the evening,
yesterday's in the morning, from the Studio readings, or else YouTube's own newest day.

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


def new_comments(snaps: dict[str, dict]) -> list[tuple[str, int]] | None:
    """Films with more comments than the morning before, most first; None when a morning is missing. Ben, 28 Dec 2026:
    viewers' comments get an answer. YouTube's count includes our own pinned question and replies."""
    if not snaps or (before := (dt.date.fromisoformat(max(snaps)) - dt.timedelta(days=1)).isoformat()) not in snaps:
        return None
    old = {v["id"]: v.get("comments") or 0 for v in snaps[before]["videos"]}
    rises = [(v.get("title", ""), (v.get("comments") or 0) - old.get(v["id"], 0)) for v in snaps[max(snaps)]["videos"]]
    return sorted((r for r in rises if r[1] > 0), key=lambda r: -r[1])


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
    said = new_comments(snaps)
    if said is not None:
        lines.append("New comments since the morning before: " + ("; ".join(f"{n} on {_short(t)}" for t, n in said)
                     + ". A new film's first one is usually our own pinned question." if said else "none."))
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


def readings(folder: pathlib.Path, snaps: dict) -> list[dict]:
    """Every dated reading of the films' lifetime watch hours, oldest first: YouTube's own (in the snapshots, closing a
    Pacific day about two days back) and the daily Studio reads (`film_hours.json`), which are fresher."""
    out = {}
    for snap in snaps.values():
        got = snap.get("analytics") or {}
        films = {i: v["minutes"] / 60 for i, v in (got.get("lifetime") or {}).items() if isinstance(v.get("minutes"), (int, float))}
        if films and got.get("through"):
            day = dt.date.fromisoformat(got["through"])
            out[got["through"]] = {"at": dt.datetime.combine(day + dt.timedelta(days=1), dt.time(8), dt.timezone.utc),
                                   "label": f"{day:%a} {day.day} {day:%b}", "studio": False, "films": films}
    try:
        reads = json.loads((folder / "film_hours.json").read_text(encoding="utf-8"))["reads"]
    except (OSError, ValueError, KeyError):
        reads = []
    for r in reads:
        # A figure from a table that stops short of the read counts from the end of the day it covers, not from the read.
        ends: dict[str | None, dict[str, float]] = {}
        for i, v in r["films"].items():
            if isinstance(v.get("watchHours"), (int, float)):
                ends.setdefault(v.get("through"), {})[i] = v["watchHours"]
        for end, films in ends.items():
            day = dt.date.fromisoformat(end) if end else None
            at = (dt.datetime.combine(day + dt.timedelta(days=1), dt.time(8), dt.timezone.utc) if day
                  else dt.datetime.fromisoformat(r["readAt"].replace("Z", "+00:00")))
            got = studio_reading(at, films)
            out[r["readAt"] + (end or "")] = {**got, "label": f"the end of {day:%a} {day.day} {day:%b}"} if day else got
    return sorted(out.values(), key=lambda r: r["at"])


def studio_reading(at: dt.datetime, films: dict[str, float]) -> dict:
    return {"at": at, "label": f"{at:%a} {at.day} {at:%b, %H:%M} UTC", "studio": True, "films": films}


def _rounded(hours: float) -> bool:
    """Studio's screens show one decimal. The figure behind them, and YouTube's own minutes, are finer."""
    return abs(hours * 10 - round(hours * 10)) < 1e-6


def hours_gained(reads: list[dict]) -> dict[str, dict]:
    """Per film: its newest hours, and the gain since the first reading of an earlier morning or day, at least six hours
    before, so a check in the evening shows today and a check in the morning shows yesterday. Studio and YouTube's daily
    figures count the same film slightly differently (Higgins Boat, 26 Dec 2026: 65.0 and 64.2 hours), so a gain never
    sets one against the other. Hours are never guessed from views: tried on 28 Dec 2026, a day's guess was out by two
    to six times, either way."""
    out = {}
    for film in {i for r in reads for i in r["films"]}:
        mine = [r for r in reads if film in r["films"]]
        newest = mine[-1]
        old = new = None
        for studio in (newest["studio"], not newest["studio"]):
            same = [r for r in mine if r["studio"] == studio]
            firsts = {r["at"].date(): r for r in reversed(same)}
            before = [r for d, r in sorted(firsts.items()) if same and same[-1]["at"] - r["at"] >= dt.timedelta(hours=6)]
            if before:
                old, new = before[-1], same[-1]
                break
        a, b = (old["films"][film] if old else 0, (new or newest)["films"][film])
        out[film] = {"hours": newest["films"][film], "gained": b - a, "since": old["label"] if old else "launch",
                     "to": (new or newest)["label"], "studio": newest["studio"],
                     "exact": not (new or newest)["studio"] or not (_rounded(b) or (old and _rounded(a)))}
    return out


def _span(since: str, to: str) -> str:
    """"Fri 25 Dec" for one of YouTube's own days, "since launch, to ..." or "... to ..." for anything longer."""
    if since == "launch":
        return f"since launch, to {to}"
    try:
        a, b = (dt.datetime.strptime(x + " 2028", "%a %d %b %Y") for x in (since, to))
        return to if (b - a).days in (1, -365, -364) else f"after {since}, to {to}"
    except ValueError:
        return f"{since} to {to}"


def _hours(n: float, exact: bool = False, watched: bool = False) -> str:
    """Two decimals when both readings are exact; one when Studio only gave a rounded figure, where a small gain hides."""
    if exact:
        return "0" if abs(n) < 0.005 else f"{n:+.2f}"
    return ("under 0.1" if watched else "0") if abs(n) < 0.05 else f"{n:+.1f}"


def live(name: str, snaps: dict, now: dict[str, dict], board: dict, reads: list[dict] | None = None) -> str:
    """Views now against the last morning count, with each film's watch hours and hours gained beside them. Ben,
    28 Dec 2026: "Can we start to report watch hours in these number reports to" and "The FOH gains please show for
    time to". YouTube's hours stop about two days back, so a film too new to have any says "not in yet"."""
    if not snaps:
        return f"{name}: no daily counts found."
    last = snaps[max(snaps)]
    old = counts(last)
    timed = hours_gained(reads or [])
    films = {v["id"]: {"title": v.get("title", ""), "views": v["views"]} for v in last["videos"]
             if v["id"] in old and v.get("privacy", "public") == "public"}
    films.update(now)
    rows = []
    for i, f in films.items():
        # The public feed can lag behind the morning count; a count never goes down here.
        views = max(f["views"], old.get(i, 0))
        rows.append({"gained": views - old.get(i, 0), "views": views, "title": f["title"], "time": timed.get(i)})
    rows.sort(key=lambda r: (-r["gained"], -r["views"]))
    known = [r["time"] for r in rows if r["time"]]
    spans = [(r["since"], r["to"]) for r in known]
    whole = f" ({_hours(sum(t['gained'] for t in known), all(t['exact'] for t in known))})" if len(set(spans)) == 1 else ""
    lines = [f"{name}, live now", "",
             f"Views: {sum(r['views'] for r in rows):,} ({_signed(sum(r['gained'] for r in rows))} since the count of {max(snaps)} at 06:40 UTC).",
             f"Watch hours: {sum(t['hours'] for t in known):.1f}{whole}.", "",
             ""]
    # Views and hours never cover the same stretch, so the heading names the hours' own. Films read over another stretch are starred.
    usual = max(spans, key=spans.count) if spans else None
    others = {k: "*" * n for n, k in enumerate(dict.fromkeys(s for s in spans if s != usual), 1)}
    lines[-1:] = [f"| Film | Views | Views gained | Watch hours | Hours gained{', ' + _span(*usual) if usual else ''} |", "|---|---|---|---|---|"]
    for r in rows:
        t = r["time"]
        shown = (f"{t['hours']:.1f}", _hours(t["gained"], t["exact"], r["gained"] > 0) + others.get((t["since"], t["to"]), "")) if t else (WAIT, WAIT)
        lines.append(f"| {_short(r['title'])} | {r['views']:,} | {_signed(r['gained'])} | {shown[0]} | {shown[1]} |")
    lines += [""] * bool(others) + [f"{star} {_span(*k)}." for k, star in others.items()]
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
    clock = dt.datetime.now(dt.timezone.utc)
    for n, slug in enumerate([args.channel] if args.channel else channels.slugs()):
        snaps, rows, board = load(channels.analytics_dir(slug))
        missing += not snaps
        folder = channels.analytics_dir(slug)
        reads = readings(folder, snaps) + ([studio_reading(clock, newer)] if newer else [])
        text = (live(channels.name(slug), snaps, feed(channels.youtube_id(slug)), board, reads) if args.live
                else render(channels.name(slug), snaps, rows, board, max(1, args.days)))
        print(("\n" if n else "") + text)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
