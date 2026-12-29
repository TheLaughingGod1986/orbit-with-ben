#!/usr/bin/env python3
"""The weekly comparison Ben asked for (29 Dec 2026): how much similar channels grew, and how much we grew.

  python3 scripts/peers_week.py --channel <slug>                      # the seven days to the newest morning count
  python3 scripts/peers_week.py --channel <slug> --end 2027-01-04     # the seven days to that morning

The similar channels are `peer_groups` in 05_Analytics/market/watchlist.json. Every figure is a public count saved by
the 06:40 job, counted the same way for them and for us: full-length films (over 4 minutes) released in the last 60
days. A missing count is left out and said so, never shown as 0. Read only, no network.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import pathlib
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import channels  # noqa: E402
import daily_growth  # noqa: E402
import market_track as mt  # noqa: E402

WAIT = "not in yet"


def load_totals(folder: pathlib.Path) -> dict[tuple[str, str], int]:
    """Subscribers by (channel, morning)."""
    out = {}
    for path in sorted(folder.glob("20*.csv")) if folder.is_dir() else []:
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["subscribers"]:
                    out[r["channel_id"], r["date"]] = int(r["subscribers"])
    return out


def our_rows(snaps: dict[str, dict]) -> tuple[list[dict], dict[tuple[str, str], int]]:
    """Our own films and subscribers in the same shape as the saved counts of the others."""
    rows, subs = [], {}
    for day, snap in snaps.items():
        count = (snap.get("totals") or {}).get("subscribers")
        if isinstance(count, int):
            subs["us", day] = count
        for v in snap["videos"]:
            if v.get("privacy") == "public" and (v.get("seconds") or 0) > mt.LONG_MIN_SECONDS:
                rows.append({"date": day, "video_id": v["id"], "channel_id": "us", "published_at": v["publishedAt"],
                             "seconds": v["seconds"], "views": v.get("views")})
    return rows, subs


def compare(rows: list[dict], subs: dict[tuple[str, str], int], cid: str, start: str, end: str) -> dict:
    """One channel's week: films out, views gained, the usual film a week or more old, subscribers."""
    cutoff = (dt.date.fromisoformat(end) - dt.timedelta(days=mt.DAILY_VIEWS_WINDOW_DAYS)).isoformat()
    mine = [r for r in rows if r["channel_id"] == cid and r["published_at"][:10] > cutoff]
    before = {r["video_id"]: r["views"] for r in mine if r["date"] == start}
    after = {r["video_id"]: r for r in mine if r["date"] == end}
    gains, missing = {}, 0
    for vid, r in after.items():
        was = before.get(vid, 0 if r["published_at"][:10] >= start else None)
        if r["views"] is None or was is None:
            missing += 1
        else:
            gains[vid] = r["views"] - was
    week_ago = (dt.date.fromisoformat(end) - dt.timedelta(days=7)).isoformat()
    settled = [r["views"] for r in after.values() if r["views"] is not None and r["published_at"][:10] <= week_ago]
    total, now, then = sum(gains.values()), subs.get((cid, end)), subs.get((cid, start))
    return {
        "films": sum(1 for r in after.values() if r["published_at"][:10] >= start),
        "views": total if after else None,
        "top": max(gains.values()) / total if total > 0 else 0.0,
        "usual": statistics.median(settled) if settled else None,
        "settled": len(settled),
        "subs": now,
        "subs_gained": now - then if now is not None and then is not None else None,
        "missing": missing,
    }


def pick_days(days: set[str], end: str | None, length: int) -> tuple[str, str]:
    """The morning asked for (or the newest), and the one `length` days before it, or the oldest there is."""
    known = sorted(d for d in days if end is None or d <= end)
    if len(known) < 2:
        raise SystemExit("Two morning counts are needed to compare; there are not two yet.")
    last = known[-1]
    target = (dt.date.fromisoformat(last) - dt.timedelta(days=length)).isoformat()
    return ([d for d in known if d <= target] or known)[-1 if known[0] <= target else 0], last


def report(watchlist: dict, rows: list[dict], subs: dict[tuple[str, str], int], slug: str, us: str,
           opened: str, end: str | None = None, length: int = 7) -> str:
    group = next((g for g in watchlist.get("peer_groups") or [] if g["channel"] == slug), None)
    if not group:
        raise SystemExit(f"No similar channels are listed for {slug} in the watchlist (peer_groups).")
    theirs = {r["date"] for r in rows if r["channel_id"] != "us"}
    start, last = pick_days(theirs & {r["date"] for r in rows if r["channel_id"] == "us"}, end, length)
    named = [{"id": "us", "title": us, "created": opened}, *group["channels"]]
    lines = [(c, compare(rows, subs, c["id"], start, last)) for c in named]
    lines.sort(key=lambda x: (x[1]["views"] is None, -(x[1]["views"] or 0)))
    span = (dt.date.fromisoformat(last) - dt.date.fromisoformat(start)).days
    out = [f"{us} beside similar channels, {start} to {last} ({span} days)", "",
           "| | Channel | Weeks old | Films out | Views gained | Usual film | Subscribers | Gained |",
           "|---|---|---|---|---|---|---|---|"]
    for n, (c, r) in enumerate(lines, 1):
        weeks = (dt.date.fromisoformat(last) - dt.date.fromisoformat(c["created"][:10])).days // 7
        name = f"**{c['title']}**" if c["id"] == "us" else c["title"]
        views = "no count" if r["views"] is None else f"{r['views']:+,}" + (
            f" ({r['top']:.0%} from one film)" if r["top"] > .6 and r["views"] >= 100 else "")
        out.append(f"| {n} | {name} | {weeks} | {r['films']} | {views} | "
                   f"{'too new' if r['usual'] is None else format(int(r['usual']), ',')} | "
                   f"{WAIT if r['subs'] is None else format(r['subs'], ',')} | "
                   f"{WAIT if r['subs_gained'] is None else format(r['subs_gained'], '+,')} |")
    place = next(n for n, (c, _) in enumerate(lines, 1) if c["id"] == "us")
    out += ["", f"We were number {place} of {len(lines)} for views gained."]
    if span < length:
        out.append(f"Only {span} days are on file so far, not {length}.")
    lost = sum(r["missing"] for _, r in lines)
    if lost:
        out.append(f"{lost} film{'s' if lost > 1 else ''} had no count on one of the two mornings and {'are' if lost > 1 else 'is'} left out.")
    out += ["Views gained: full-length films released in the last 60 days, public counts. Usual film: the middle one of "
            "those out a week or more. YouTube rounds subscriber counts over 1,000, so small gains there do not show.",
            f"How they were chosen ({group['chosen_at']}): {group['rule']}"]
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channel", required=True, choices=channels.slugs())
    ap.add_argument("--end", help="the morning the week ends on, YYYY-MM-DD (default: the newest)")
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args()
    watchlist = json.loads(mt.WATCHLIST_PATH.read_text(encoding="utf-8"))
    snaps, _, _ = daily_growth.load(channels.analytics_dir(args.channel))
    ours, our_subs = our_rows(snaps)
    if not ours:
        raise SystemExit("There is no saved count of our own films.")
    opened = min(r["published_at"] for r in ours)[:10]
    subs = {**load_totals(mt.MARKET_DIR / "daily_channels"), **our_subs}
    print(report(watchlist, mt.load_daily_view_rows() + ours, subs, args.channel,
                 channels.name(args.channel), opened, args.end, args.days))


if __name__ == "__main__":
    main()
