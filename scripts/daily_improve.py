#!/usr/bin/env python3
"""What is working, what to improve, and one change a day (Ben, 30 Dec 2026: "Let's build a daily report on what's doing
well, what we can improve, and then let's implement things each day to try to improve incrementally").

  python3 scripts/daily_improve.py --channel <slug>              # the facts for the morning report, and today's change
  python3 scripts/daily_improve.py add --channel <slug> --what "..." --why "..." --measure "..." [--film ID] [--job J] [--from DATE] [--read DATE]
  python3 scripts/daily_improve.py set I003 doing|done|kept|dropped|unclear [--note "..."] [--read DATE] [--job J]

The list is 05_Analytics/improvements.json, in the order things are to be done. One change a day at most, and one main
change to a film at a time, so a result can be traced to a change. A film is left alone while it rises, while a
thumbnail or title test runs on it, and for its first two days; a change already agreed as part of a test is marked
`agreed` and goes ahead. The order is clicks, then the first minute, then the middle. Reading the numbers is free and
changes nothing; `add` and `set` only write the list. A change with too few views behind it is "unclear", not a result.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import channels  # noqa: E402
import daily_growth  # noqa: E402
import scorecard  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIST = channels.studio_records("improvements.json")
TESTS = channels.studio_records("tests", "THUMB_LEDGER.json")
CLICKS = 2.0     # percent; our own alarm, not a YouTube cut-off (first-month bar, rule 8 of the main channel)
SHOWN = 300      # showings under this say nothing about a thumbnail
FIRST = 70       # percent still watching at 1:00. The three films that rose hold 79 to 92, the others 48 to 59 (30 Dec 2026)
MIDDLE = 50      # percent still watching at 10:00. The same three hold 56 to 74, the others 27 to 37
NEW_HOURS = 48
STATES = ("next", "doing", "done", "kept", "dropped", "unclear")


def clicks(folder: pathlib.Path, video: str) -> dict | None:
    """The reading with most showings behind it: Studio's windows and the first-day checks, both cumulative."""
    seen = []
    for name, rows in (("studio_read.json", lambda d: ((d.get("videos") or {}).get(video) or {}).get("windows", {}).values()),
                       (f"launch/{video}.json", lambda d: d.get("readings") or [])):
        try:
            seen += list(rows(json.loads((folder / name).read_text(encoding="utf-8"))))
        except (OSError, ValueError):
            continue
    seen = [r for r in seen if isinstance(r.get("impressions"), (int, float)) and isinstance(r.get("ctr"), (int, float))]
    return max(({"shown": r["impressions"], "ctr": r["ctr"]} for r in seen), key=lambda r: r["shown"], default=None)


def testing(path: pathlib.Path = TESTS) -> set[str]:
    try:
        return {t.get("video") for t in json.loads(path.read_text(encoding="utf-8"))["tests"] if t.get("status") == "running"}
    except (OSError, ValueError, KeyError):
        return set()


def judge(film: dict) -> dict:
    """`good` and `fix`, each in the order the work is done. A number with too little behind it is in neither."""
    good, fix = [], []
    click, watch = film.get("clicks"), film.get("watching")
    if click and click["shown"] >= SHOWN:
        (good if click["ctr"] >= CLICKS else fix).append(f"clicks {click['ctr']:g}%")
    if watch and not watch["small"]:
        for key, line, words in (("m1", FIRST, "at 1:00"), ("m10", MIDDLE, "at 10:00")):
            if watch.get(key) is not None:
                (good if watch[key] >= line else fix).append(f"{watch[key]}% still there {words}")
    return {"good": good, "fix": fix}


def films(slug: str, now: dt.datetime) -> tuple[str, list[dict]]:
    folder = channels.analytics_dir(slug)
    snaps, _, _ = daily_growth.load(folder)
    if not snaps:
        return "", []
    last = max(snaps)
    week = daily_growth.counts(snaps.get((dt.date.fromisoformat(last) - dt.timedelta(days=7)).isoformat()) or {"videos": []})
    rising, tests, cache, out = scorecard.rising_now(ROOT, [slug]).get(slug, set()), testing(), {}, []
    for v in snaps[last]["videos"]:
        if v.get("format") != "long" or v.get("privacy") != "public" or not isinstance(v.get("views"), int):
            continue
        age = (now - dt.datetime.fromisoformat(v["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 3600
        film = {"id": v["id"], "title": v["title"], "views": v["views"], "days": age / 24, "week": v["views"] - week.get(v["id"], 0),
                "clicks": clicks(folder, v["id"]), "watching": scorecard.watching(ROOT, slug, v["id"], cache)}
        film["leave"] = ("rising" if v["id"] in rising else "test running" if v["id"] in tests else
                         "under two days old" if age < NEW_HOURS else "")
        out.append({**film, **judge(film)})
    return last, sorted(out, key=lambda f: -f["week"])


def today(items: list[dict], day: str, leave: dict[str, str]) -> dict | None:
    """The first thing on the list that may start today. While a change is still being made only an agreed one may start:
    those have their own job and date."""
    busy = any(i["state"] == "doing" for i in items)
    return next((i for i in items if i["state"] == "next" and (i.get("from") or "") <= day
                 and (i.get("agreed") or not (busy or leave.get(i.get("film") or "")))), None)


def load_list(path: pathlib.Path = LIST) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError:
        return {"items": []}


def save_list(data: dict, path: pathlib.Path = LIST) -> None:
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def render(slug: str, now: dt.datetime, data: dict) -> str:
    last, rows = films(slug, now)
    lines = [f"{channels.get(slug)['name']}: working, to improve, and today's change. Count of {last or 'no morning yet'}.", "",
             "| Film | Views | Last 7 days | Doing well | To improve | Leave alone |", "|---|---|---|---|---|---|"]
    quiet = [f for f in rows if not (f["good"] or f["fix"] or f["week"] > 0)]
    for f in (f for f in rows if f not in quiet):
        nothing = "" if f["good"] or f["fix"] else "too few showings and viewers to say"
        lines.append(f"| {f['title']} | {f['views']:,} | {f['week']:+,} | {', '.join(f['good']) or nothing or '-'} | "
                     f"{', '.join(f['fix']) or '-'} | {f['leave'] or '-'} |")
    if quiet:
        lines.append(f"\n{len(quiet)} more gained nothing this week and have too few showings and viewers to judge.")
    items = [i for i in data["items"] if i["channel"] == slug]
    day = now.date().isoformat()
    line = lambda i: f"- {i['id']} {i['what']}" + (f" [{i['job']}]" if i.get("job") else "")  # noqa: E731
    going = [i for i in items if i["state"] == "doing"]
    due = [i for i in items if i["state"] == "done" and (i.get("read") or "9") <= day]
    pick = today(items, day, {f["id"]: f["leave"] for f in rows})
    lines += ["", "Being made now (check it was done):"] + ([line(i) for i in going] or ["- nothing"])
    lines += ["", "Changes due a reading:"] + ([f"{line(i)}. Measure: {i['measure']}" for i in due] or ["- none"])
    lines += ["", "Today's change:"] + ([f"{line(pick)}. Why: {pick['why']}"] if pick else
                                         ["- finish the one being made first" if going else "- nothing on the list may start today"])
    waiting = [i for i in items if i["state"] == "next" and i is not pick]
    lines += ["", "After that:"] + ([line(i) + (f" (from {i['from']})" if (i.get("from") or "") > day else "") for i in waiting] or ["- the list is empty: add to it"])
    tally = {s: sum(i["state"] == s for i in items) for s in ("done", "kept", "dropped", "unclear")}
    lines += ["", f"So far: {tally['kept']} kept, {tally['dropped']} dropped, {tally['unclear']} unclear, {tally['done']} waiting for their reading."]
    return "\n".join(lines)


def main(argv: list[str] | None = None, path: pathlib.Path = LIST, now: dt.datetime | None = None) -> int:
    now = now or dt.datetime.now(dt.timezone.utc)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--channel")
    sub = ap.add_subparsers(dest="cmd")
    a = sub.add_parser("add")
    for flag in ("--channel", "--what", "--why", "--measure"):
        a.add_argument(flag, required=True)
    for flag in ("--film", "--job", "--from", "--read"):
        a.add_argument(flag)
    a.add_argument("--agreed", action="store_true", help="part of a test already agreed, so a running test does not hold it")
    s = sub.add_parser("set")
    s.add_argument("id")
    s.add_argument("state", choices=STATES)
    for flag in ("--note", "--read", "--job"):
        s.add_argument(flag)
    args = vars(ap.parse_args(argv))
    data = load_list(path)
    if args["cmd"] == "add":
        slug = channels.get(args["channel"])["slug"]
        n = 1 + max((int(i["id"][1:]) for i in data["items"]), default=0)
        item = {"id": f"I{n:03d}", "channel": slug, "state": "next", "added": now.date().isoformat()}
        item.update({k: args[k] for k in ("film", "what", "why", "measure", "job", "from", "read", "agreed") if args.get(k)})
        data["items"].append(item)
        save_list(data, path)
        print(item["id"])
        return 0
    if args["cmd"] == "set":
        item = next((i for i in data["items"] if i["id"] == args["id"]), None)
        if not item:
            print(f"no {args['id']} on the list", file=sys.stderr)
            return 2
        if args["state"] == "doing" and not item.get("agreed") and any(i["state"] == "doing" and i["channel"] == item["channel"] and i is not item
                                                                            for i in data["items"]):
            print("another change is still being made on this channel: finish it first", file=sys.stderr)
            return 2
        if args["state"] in ("kept", "dropped", "unclear") and not args["note"]:
            print("a result needs --note with the number it rests on", file=sys.stderr)
            return 2
        item["state"] = args["state"]
        item.update({k: args[k] for k in ("read", "job") if args.get(k)})
        item.setdefault("log", []).append({"on": now.date().isoformat(), "state": args["state"], **({"note": args["note"]} if args["note"] else {})})
        save_list(data, path)
        print(item["id"], item["state"])
        return 0
    for slug in [args["channel"]] if args["channel"] else channels.slugs():
        print(render(channels.get(slug)["slug"], now, data), end="\n\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
