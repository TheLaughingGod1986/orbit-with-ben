#!/usr/bin/env python3
"""The daily growth report Ben asked for (26 Dec 2026): views, subscribers and watch hours, day by day.

  python3 scripts/daily_growth.py                    # Field Order History, the last seven days
  python3 scripts/daily_growth.py --channel owb --days 14

Views and subscribers come from the public counts in the 06:40 daily snapshots. Watch hours come from YouTube
Analytics (`channel_daily.json`), which runs about two days late. A figure that has not arrived says "not in yet",
never zero. Read only: it changes nothing and needs no network.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDERS = {"ww2": "channels/ww2/05_Analytics", "owb": "05_Analytics/owb", "hos": "05_Analytics/hos"}
WAIT = "not in yet"


def load(folder: pathlib.Path) -> tuple[dict[str, dict], dict[str, dict], dict]:
    """Snapshots by morning, YouTube's daily rows by day, and the board's targets."""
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


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--channel", choices=sorted(FOLDERS), default="ww2")
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args(argv)
    names = {"ww2": "Field Order History", "owb": "Orbit With Ben", "hos": "History of Science"}
    snaps, rows, board = load(ROOT / FOLDERS[args.channel])
    print(render(names[args.channel], snaps, rows, board, max(1, args.days)))
    return 0 if snaps else 1


if __name__ == "__main__":
    sys.exit(main())
