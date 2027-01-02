#!/usr/bin/env python3
"""Topic score for every video and idea (Ben, 30 Nov 2026): search, competition and busy, out of 6.

Ben: "find a topic with high search, low competition and not too busy" and "keep score of how the current video
is going against the score so we have an idea of how well the video should perform and can improve over time".

The ledger is 05_Analytics/scorecard/scores.json. The Chief and the weekly search research write the raw numbers;
this module grades them, uses the latest lane check's busy number when there is one, adds each aired video's
48-hour result from the channel's Studio read and its views 28 days after air from the tracker's daily snapshots
(Ben, 2 Dec: "justify that higher score does mean higher views"), and says whether the score predicted it. The board's Score tab
shows the result (board_publish.add_scorecard).

Run `python3 scripts/scorecard.py` for the same table in a terminal.
"""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import film_score  # noqa: E402
LEDGER = "05_Analytics/scorecard/scores.json"
TRACKER = "05_Analytics/dashboard/data.json"             # the tracker's channels: views, first-7-day views per video
FILM_READS = {"ww2": "channels/ww2/05_Analytics/board.json"}  # 48-hour reads: views, impressions, click rate
RULES = {"searchPass": 10000, "searchNear": 5000, "competitionPass": 50, "competitionNear": 55,
         "busyPass": 3, "busyNear": 6, "passMark": 6, "launchStrong": 1000, "launchFlat": 300,
         "usMonthlyPass": 3000,   # Ben, 7 Dec: grow the English-speaking, best-paying audience; the US alone counts
         "gapWeakMin": 3}         # Ben, 9 Dec: the title question's page one needs 3+ results a new channel can beat
ENGLISH_MARKETS = {"US", "GB", "UK", "CA", "AU", "IE", "NZ"}   # Ben, 30 Nov: the audience must be English-speaking
EXPECT = {"pass": "1,000+ impressions in 48 h", "amber": "300+ impressions in 48 h", "fail": "under 300 impressions in 48 h"}


def studio_reads(root: pathlib.Path = ROOT) -> dict:
    """{slug: the channel's Studio read, relative to root} for every channel in the registry (scripts/channels.py).
    A channel's read sits beside its other numbers, 05_Analytics/<slug>/studio_read.json; a channel whose numbers
    are cached under channels/<slug>/ keeps it there when that file exists (Field Order History)."""
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        import channels
        slugs = list(channels.slugs())
    except Exception:  # noqa: BLE001  no registry: no Studio reads
        return {}
    out = {}
    for slug in slugs:
        cached = f"channels/{slug}/05_Analytics/studio_read.json"
        out[slug] = cached if (root / cached).exists() else f"05_Analytics/{slug}/studio_read.json"
    return out


LAUNCH_WINDOW = (40, 56)   # hours after launch in which a first-day check reading counts as the 48-hour read


def launch_reads(root: pathlib.Path = ROOT) -> dict:
    """{slug: {videoId: {"impressions", "ctr", "hours"}}}: the 48-hour reading of each first-day check
    (scripts/launch_check.py writes 05_Analytics/<slug>/launch/<videoId>.json), so a long's launch numbers reach the
    Score tab without a ledger edit (9 Dec 2026: Pluto's 48-hour read sat in its launch file, missing from the tab).
    The reading nearest 48 hours inside LAUNCH_WINDOW wins."""
    out: dict = {}
    for slug in studio_reads(root):
        cached = root / f"channels/{slug}/05_Analytics/launch"
        folder = cached if cached.is_dir() else root / f"05_Analytics/{slug}/launch"
        for path in sorted(folder.glob("*.json")) if folder.is_dir() else []:
            rec = _read(path)
            if not isinstance(rec, dict) or not rec.get("id"):
                continue
            best = None
            for r in rec.get("readings") or []:
                hours, imp = _num(r.get("hours")), _num(r.get("impressions"))
                if hours is None or imp is None or not LAUNCH_WINDOW[0] <= hours <= LAUNCH_WINDOW[1]:
                    continue
                if best is None or abs(hours - 48) < abs(best["hours"] - 48):
                    best = {"impressions": imp, "ctr": _num(r.get("ctr")), "hours": hours}
            if best:
                out.setdefault(slug, {})[rec["id"]] = best
    return out


STUDIO_READS = studio_reads()
VIEWS_DAYS = 28    # lasting views: a film's total views this many days after it went public
EARLY_DAYS = 14    # the early result beside it (Chief, 23 Dec): never called flat before day 28
EARLY_HIT = 200    # public views by day 14 that count as a hit (ww2 05_Analytics/BURST_STUDY_2026-12-23.md)
WORKING_MARKS = (100, 443, 1000)   # 28-day view lines for 'Is the score working?' (J6715)
TOO_FEW = 5        # under this many films on either side the panel says "too few films to say"
MIN_CORR = 5       # fewer films than this and a correlation is not shown


def snapshot_dirs(root: pathlib.Path, slug: str) -> list[pathlib.Path]:
    """Where a channel's daily snapshots are kept: beside its other numbers, or under channels/<slug>/."""
    return [root / f"channels/{slug}/05_Analytics/snapshots", root / f"05_Analytics/{slug}/snapshots"]


def watching(root: pathlib.Path, slug: str, video: str, cache: dict | None = None) -> dict | None:
    """How a live film holds the people who open it, from the newest daily snapshot with its curve (Ben, 28 Dec 2026:
    "optimise ... the dashboard ... higher click and watch"). `m1` and `m10` are the share still watching. `low` is the
    weakest stretch between the first minute and the outro, and out of 100 videos of the same length on YouTube, how many
    hold people better there. Under 100 views it is a small sample, and no weakest stretch is named."""
    cache = {} if cache is None else cache
    if slug not in cache:
        cache[slug] = [snap for folder in snapshot_dirs(root, slug)
                       for snap in (_read(f) for f in sorted(folder.glob("20*.json"), reverse=True)[:7]) if isinstance(snap, dict)]
    for snap in cache[slug]:
        curve = [c for c in ((snap.get("analytics") or {}).get("retention") or {}).get(video) or []
                 if _num(c.get("at")) is not None and _num(c.get("watching")) is not None]
        row = next((v for v in snap.get("videos") or [] if v.get("id") == video), {})
        length, views = _num(row.get("seconds")), _num(row.get("views"))
        if not (curve and length and views):
            continue
        share = lambda sec: round(100 * min(curve, key=lambda c: abs(c["at"] * length - sec))["watching"])  # noqa: E731
        out = {"views": views, "at": snap.get("date", ""), "m1": share(60) if length > 90 else None,
               "m10": share(600) if length > 660 else None, "small": views < 100, "low": None}
        middle = [c for c in curve if 60 <= c["at"] * length <= 0.92 * length and _num(c.get("relative")) is not None]
        if not out["small"] and len(middle) >= 5:
            window = min((middle[i:i + 5] for i in range(len(middle) - 4)), key=lambda w: sum(c["relative"] for c in w))
            out["low"] = {"at": round(window[2]["at"] * length), "behind": round(100 * (1 - sum(c["relative"] for c in window) / 5))}
        return out
    return None


def _when(value) -> dt.datetime | None:
    """A timestamp in UTC; None for a bare date or anything unreadable (the hour matters here)."""
    if "T" not in str(value or ""):
        return None
    try:
        t = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def views_28d(root: pathlib.Path, slug: str, video: str, published, cache: dict | None = None,
              days: int = VIEWS_DAYS) -> dict | None:
    """{"views", "at"}: a public video's total views in the daily snapshot taken in the 24 hours after it had been out
    28 days. None when no snapshot covers that moment: never 0 for a missing read, and never a later read in its place
    (a longer run would look like a better film)."""
    cache = {} if cache is None else cache
    day = _day(published)
    if not (slug and video and day):
        return None
    for n in (-1, 0, 1, 2):   # snapshots are named by day; the exact window is tested on takenAt below
        name = (day + dt.timedelta(days=days + n)).isoformat() + ".json"
        for folder in snapshot_dirs(root, slug):
            path = folder / name
            if path not in cache:
                snap = _read(path)
                snap = snap if isinstance(snap, dict) else {}
                cache[path] = (_when(snap.get("takenAt")),
                               {v["id"]: v for v in snap.get("videos") or [] if isinstance(v, dict) and v.get("id")})
            taken, videos = cache[path]
            row = videos.get(video) or {}
            out = _when(row.get("publishedAt"))
            if not (taken and out) or row.get("privacy", "public") != "public" or _num(row.get("views")) is None:
                continue
            due = out + dt.timedelta(days=days)
            if due <= taken < due + dt.timedelta(days=1):
                return {"views": row["views"], "at": taken.date().isoformat()}
    return None


def channel_name(slug: str) -> str:
    """The channel's display name from the registry (scripts/channels.py); the slug if it isn't registered."""
    try:
        import channels
        return channels.name(slug)
    except Exception:  # noqa: BLE001  an unknown slug or a missing registry shows the slug
        return slug


def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def gates(score: dict, rules: dict, busy: dict | None = None) -> dict:
    """Points per gate (2 pass, 1 near, 0 fail, None unknown). `busy` overrides the score's busy number."""
    busy = busy or score
    # Busy counts real competitors (Ben, 2 Dec 2026): English longs from channels with 1,000+ subscribers. A read
    # that has that count (`busyRealPerDay`) uses it; older reads counted every upload and fall back to `busyPerDay`.
    real = _num(busy.get("busyRealPerDay"))
    s, c, b = _num(score.get("searchMonthly")), _num(score.get("competition")), real if real is not None else _num(busy.get("busyPerDay"))
    if s is None:
        search = 0 if score.get("belowFloor") else None
    else:
        search = 2 if s >= rules["searchPass"] else 1 if s >= rules["searchNear"] else 0
    comp = None if c is None else 2 if c <= rules["competitionPass"] else 1 if c <= rules["competitionNear"] else 0
    if busy.get("bigChannel"):
        crowd = 0
    else:
        crowd = None if b is None else 2 if b <= rules["busyPass"] else 1 if b <= rules["busyNear"] else 0
    return {"search": search, "competition": comp, "busy": crowd}


def verdict(points: dict, rules: dict) -> tuple[int | None, str]:
    vals = list(points.values())
    if any(v is None for v in vals):
        return None, "unscored"
    total = sum(vals)
    return total, "pass" if total >= rules["passMark"] else "amber" if total == rules["passMark"] - 1 else "fail"


def rank_gap(gap, rules: dict | None = None) -> dict | None:
    """Can a new channel rank for the title question? (ww2 rule 2, Ben 9 Dec 2026: "search is our first opportunity to
    demonstrate good video".) `gap` = {"phrase", "weak", "at"}: how many of the question's signed-out top 10 are old
    (3 years+), from a channel under 50k subscribers, or off-target. Fewer than `gapWeakMin` fails the topic. A score with
    no `gap` recorded is not judged on it (films scored before 9 Dec)."""
    if not isinstance(gap, dict) or _num(gap.get("weak")) is None:
        return None
    need = (rules or {}).get("gapWeakMin", RULES["gapWeakMin"])
    return {"phrase": gap.get("phrase", ""), "weak": _num(gap["weak"]), "need": need, "at": gap.get("at", ""),
            "ok": _num(gap["weak"]) >= need}


def promise(item: dict, promises: dict | None) -> dict | None:
    """Does the film keep the channel's one promise? (Ben, 1 Jan 2027: "if you think this will have a positive effect,
    yeah, please go for it".) Of 100 small war channels, 42 of the 61 that make the same promise every film usually pass
    2,000 views, against 11 of the 39 that don't. `promises` is the ledger's {channel: {"text", "from"}}; `item["promise"]`
    is {"ok": true|false, "why", "at"}. A film airing before `from` is not judged. Not marked yet counts as not passed."""
    rule = (promises or {}).get(item.get("channel"))
    air = str(item.get("air") or "")[:10]
    if not isinstance(rule, dict) or item.get("retro") or (air and air < str(rule.get("from") or "")):
        return None
    mark = item.get("promise") if isinstance(item.get("promise"), dict) else {}
    ok = mark.get("ok") if isinstance(mark.get("ok"), bool) else None
    return {"text": rule.get("text", ""), "ok": ok, "why": mark.get("why", ""), "at": mark.get("at", "")}


def wave(raw) -> dict | None:
    """Recent popular videos on the same subject (Ben, 22 Dec 2026: new films "in a scoring system"). `raw` = {"at",
    "days", "hits", "views", "small"}: videos with 30,000+ views in the last `days`, their views together, and how many
    came from channels under 25,000 subscribers. A measure we watch, worth no points: Stuka, Higgins and Mosquito each had
    one, but so did B-29, which nobody watched."""
    if not isinstance(raw, dict) or _num(raw.get("hits")) is None:
        return None
    hits, small = _num(raw["hits"]), _num(raw.get("small")) or 0
    return {"at": raw.get("at", ""), "days": _num(raw.get("days")), "hits": hits, "views": _num(raw.get("views")), "small": small,
            "level": "strong" if small >= 3 else "some" if hits else "none"}


def audience(top_markets, us_monthly=None, us_pass: int = RULES["usMonthlyPass"]) -> tuple[str, list[str]]:
    """'english' when vidIQ's top markets include the US, UK, Canada, Australia, Ireland or New Zealand, or when the US
    alone searches the topic `us_pass`+ times a month (vidIQ country volume); 'other' when it lists markets, none is
    English and the US figure is lower or unknown; 'unknown' when it lists none (Ben, 30 Nov 2026: yes to the audience
    check; Ben, 7 Dec: English-speaking viewers pay best, so a big topic led by other countries still passes on real US
    demand: 'ju 87 stuka' is 51,680 a month with Germany, the Philippines and Poland on top but 3,975 from the US)."""
    codes = re.findall(r"\b([A-Z]{2})\b", str(top_markets or ""))
    us = _num(us_monthly)
    if us is not None and us >= us_pass:
        return "english", codes
    if not codes:
        return "unknown", []
    return ("english" if any(c in ENGLISH_MARKETS for c in codes) else "other"), codes


def outcome(item: dict, reads: dict) -> dict:
    """48-hour impressions and click rate: the Studio read first, then the first-day check's 48-hour reading, then a
    value written in the ledger."""
    manual = item.get("outcome") or {}
    out = {"impressions48h": _num(manual.get("impressions48h")), "ctr48h": _num(manual.get("ctr48h")),
           "note": manual.get("note", "")}
    w = (((reads.get(item.get("channel")) or {}).get("videos") or {}).get(item.get("videoId") or "") or {})
    w = (w.get("windows") or {}).get("48h") or {}
    first = (((reads.get(item.get("channel")) or {}).get("launch48h") or {}).get(item.get("videoId") or "") or {})
    if _num(w.get("impressions")) is not None:
        out.update(impressions48h=w["impressions"], ctr48h=_num(w.get("ctr")), source="Studio 48-hour read")
    elif _num(first.get("impressions")) is not None:
        out.update(impressions48h=first["impressions"], ctr48h=_num(first.get("ctr")),
                   source=f"first-day check at {first['hours']:g} h")
    elif out["impressions48h"] is not None:
        out["source"] = "ledger"
    return out


PICKS_ON = 100   # Suggested + Browse impressions by day 7 at which YouTube has clearly started showing a film itself


def reach(item: dict, reads: dict) -> dict:
    """Where a launched film's impressions came from (Ben, 9 Dec 2026: "search first, then the view quality we get from
    search determines if it'll be suggested in future"). `search`: impressions from YouTube search and their click rate,
    first 48 hours where read, else the first 7 days. `picks7d`: impressions YouTube chose to show by itself (Suggested +
    Browse) in the first 7 days. The Studio read's `reachBySource` comes first; the ledger's `outcome.reach` fills gaps
    for films read before Studio reads kept impressions by source."""
    manual = (item.get("outcome") or {}).get("reach") or {}
    v = ((reads.get(item.get("channel")) or {}).get("videos") or {}).get(item.get("videoId") or "") or {}
    wins = v.get("windows") or {}
    out: dict = {}
    for label in ("48h", "7d"):
        s = ((wins.get(label) or {}).get("reachBySource") or {}).get("search") or {}
        if "search" not in out and _num(s.get("impressions")) is not None:
            out["search"] = {"window": label, "impressions": _num(s["impressions"]), "ctr": _num(s.get("ctr"))}
    week = (wins.get("7d") or {}).get("reachBySource") or {}
    picks = [_num((week.get(k) or {}).get("impressions")) for k in ("suggested", "browse")]
    if any(x is not None for x in picks):
        out["picks7d"] = sum(x or 0 for x in picks)
    m = manual.get("search") or {}
    if "search" not in out and _num(m.get("impressions")) is not None:
        out["search"] = {"window": m.get("window", "48h"), "impressions": _num(m["impressions"]), "ctr": _num(m.get("ctr"))}
    if "picks7d" not in out and _num(manual.get("picks7d")) is not None:
        out["picks7d"] = _num(manual["picks7d"])
    if "picks7d" in out:
        out["picked"] = "yes" if out["picks7d"] >= PICKS_ON else "a little" if out["picks7d"] > 0 else "no"
    for label in ("7d", "48h"):
        terms = (wins.get(label) or {}).get("searchTerms") or []
        if terms:
            out["searchTerms"] = {"window": label, "terms": [{"term": t.get("term", ""), "views": _num(t.get("views"))} for t in terms[:10]]}
            break
    # Where the film ranks for its title phrase (Ben, 9 Dec 2026): the latest dated check in the ledger.
    ranks = [r for r in item.get("rankChecks") or [] if isinstance(r, dict) and r.get("phrase")]
    if ranks:
        last = sorted(ranks, key=lambda r: str(r.get("at", "")))[-1]
        out["rank"] = {"at": last.get("at", ""), "phrase": last["phrase"], "position": _num(last.get("position")),
                       "of": _num(last.get("of")) or 50}
    if manual.get("note"):
        out["note"] = manual["note"]
    return out


# YouTube Analytics traffic sources in plain words (insightTrafficSourceType).
ROUTE_NAMES = {"RELATED_VIDEO": "Suggested", "SUBSCRIBER": "Browse", "YT_SEARCH": "Search", "EXT_URL": "External",
               "NO_LINK_OTHER": "Direct", "PLAYLIST": "Playlists", "YT_CHANNEL": "Channel page", "END_SCREEN": "End screens",
               "SHORTS": "Shorts", "NOTIFICATION": "Notifications", "YT_OTHER_PAGE": "Other YouTube"}


def view_routes(films: list[dict]) -> dict | None:
    """Where a film's views came from, from its widest API read (Ben, 9 Dec 2026: "Where are these views coming from
    then"). Counts views by route, so a viewer who came from search shows even when Studio counted no click on a search
    impression (Higgins Boat: 3 search views, 0 of 51 counted search impressions clicked)."""
    best = None
    for f in films:
        if f.get("window") in ("7d", "48h") and (best is None or (f["window"] == "7d" and best["window"] != "7d")):
            best = f
    if not best:
        return None
    routes: dict = {}
    for s in best.get("sources") or []:
        n = _num(s.get("views"))
        if n:
            name = ROUTE_NAMES.get(s.get("insightTrafficSourceType", ""), "Other")
            routes[name] = routes.get(name, 0) + n
    if not routes:
        return None
    return {"window": best["window"], "routes": dict(sorted(routes.items(), key=lambda kv: -kv[1]))}


def launch(impr, rules: dict) -> str | None:
    if impr is None:
        return None
    return "strong" if impr >= rules["launchStrong"] else "flat" if impr < rules["launchFlat"] else "middling"


def prediction(v: str, result: str | None) -> str | None:
    """Did the score call it? 'as predicted', 'better than predicted' or 'worse than predicted'."""
    if result is None or v not in EXPECT:
        return None
    rank = {"flat": 0, "middling": 1, "strong": 2}[result]
    want = {"pass": 2, "amber": 1, "fail": 0}[v]
    if v == "fail":
        return "as predicted" if rank == 0 else "better than predicted"
    return "as predicted" if rank >= want else "worse than predicted"


def grade(item: dict, rules: dict, reads: dict, today: dt.date, airs: dict | None = None,
          promises: dict | None = None) -> dict:
    score = item.get("score") or {}
    if airs is not None and item.get("id") in airs:   # the board's own date for the film wins over the ledger's copy
        item = {**item, "air": airs[item["id"]] or ""}
    checks = [c for c in (item.get("laneChecks") or []) if isinstance(c, dict)]
    last = checks[-1] if checks else None
    # A 100k+ channel's long counts against a film only inside the 7 days before its launch (scorecard README, busy).
    # A read taken early can record when that long leaves the window (`bigChannelUntil`); a launch after that date
    # is not crowded by it (6 Dec 2026: Mustang, moved to 12 Dec, showed 'fail' for a 2 Dec film gone by 9 Dec).
    air_day = str(item.get("air") or "")[:10]
    if last and last.get("bigChannel") and last.get("bigChannelUntil") and air_day and air_day > str(last["bigChannelUntil"])[:10]:
        last = {**last, "bigChannel": False}
    pts = gates(score, rules, last)
    total, v = verdict(pts, rules)
    aud, markets = audience(score.get("topMarkets"), score.get("usMonthly"), rules.get("usMonthlyPass", RULES["usMonthlyPass"]))
    if aud == "other" and v in ("pass", "amber"):
        v = "fail"   # a topic searched mostly outside English-speaking countries fails whatever its points
    gap = rank_gap(score.get("gap"), rules)
    if gap and not gap["ok"] and v in ("pass", "amber"):
        v = "fail"   # page one for the title question has too few results we could beat (ww2 rule 2, Ben 9 Dec)
    kept = promise(item, promises)
    if kept and v in ("pass", "amber"):   # off the channel's one promise fails; not marked yet cannot pass (Ben, 1 Jan 2027)
        v = "fail" if kept["ok"] is False else v if kept["ok"] else "amber"
    air = item.get("air") or ""
    try:
        aired = bool(air) and dt.date.fromisoformat(air[:10]) <= today
    except ValueError:
        aired = False
    res = outcome(item, reads)
    result = launch(res.get("impressions48h"), rules)
    return {
        "id": item.get("id", ""), "channel": item.get("channel", ""),
        "channelName": channel_name(item.get("channel", "")),
        "film": item.get("film", ""), "title": item.get("title", ""), "phrase": item.get("phrase", ""),
        "air": air, "aired": aired, "videoId": item.get("videoId", ""),
        # A film scored after the fact (J4163 backtest, `retro`) is history: it tests the score in the published list and
        # calibration, never in the schedule.
        "stage": "history" if item.get("retro") else ("making" if _num(item.get("making")) else "held" if item.get("film") else "idea") if not air else "out" if aired else "upcoming",
        "searchMonthly": _num(score.get("searchMonthly")), "belowFloor": bool(score.get("belowFloor")),
        "competition": _num(score.get("competition")),
        "busyPerDay": _num((last or score).get("busyPerDay")), "busyRealPerDay": _num((last or score).get("busyRealPerDay")),
        "bigChannel": bool((last or score).get("bigChannel")),
        "busyFrom": f"lane check {last.get('at', '')}".strip() if last else f"score {score.get('at', '')}".strip(),
        "topMarkets": score.get("topMarkets", ""), "audience": aud, "markets": markets, "gap": gap,
        "promise": kept,
        "wave": wave(item.get("wave")), "making": _num(item.get("making")),
        "basis": score.get("basis", ""), "note": item.get("note", ""),
        "points": pts, "total": total, "verdict": v, "expect": EXPECT.get(v, ""),
        "outcome": res, "result": result, "prediction": prediction(v, result), "reach": reach(item, reads),
        "laneChecks": checks,
        **freshness(item, score, last, air, aired, today),
    }


RECHECK_DAYS = 7     # Ben, 30 Nov: "the topic score seems very dynamic ... time stamp these and check them regularly"
PRELAUNCH_DAYS = 2   # "... definitely before launch": a film this close to air needs a check within the last day


def _day(value) -> dt.date | None:
    try:
        return dt.date.fromisoformat(str(value or "")[:10])
    except ValueError:
        return None


def freshness(item: dict, score: dict, last: dict | None, air: str, aired: bool, today: dt.date) -> dict:
    """When the score was taken and last checked, and whether a re-check is due. Aired films are history: they keep
    their dates and are never due. Unaired films are due a week after their last check, and daily in the last two
    days before air (the 2-day lane check and the launch-morning check)."""
    scored = _day(score.get("at"))
    checked = max([d for d in (scored, _day((last or {}).get("at"))) if d], default=None)
    due = ""
    if not aired and score:
        air_day = _day(air)
        if checked is None:
            due = "Never checked"
        elif air_day and 0 <= (air_day - today).days <= PRELAUNCH_DAYS and (today - checked).days >= 1:
            due = "Pre-launch check due"
        elif (today - checked).days > RECHECK_DAYS:
            due = f"Re-check due: last checked {(today - checked).days} days ago"
    return {"scoredAt": scored.isoformat() if scored else "", "checkedAt": checked.isoformat() if checked else "",
            "checkDue": due}


MIN_LIKE = 3   # launches needed before the score gives a number instead of a range
# Launches that rode YouTube's new-channel trial, not their score: Field Order History's two pilots got 1,000+
# Suggested impressions in their first 48 hours as a new channel, which no later film has seen (AUDIT_LOG.md). Kept
# out of the estimate pool so one trial launch can't stretch every card's range (Ben, 5 Dec 2026: "The expected range
# is the same on all, is this a error").
TRIAL_LAUNCHES = {"WW2:001", "WW2:002"}


def estimate(item: dict, launched: list[dict]) -> dict | None:
    """Expected 48-hour impressions for an item, from launches with the same verdict on the same channel (Ben, 30 Nov:
    "worth estimating the impressions we will get"). Channels are never pooled: an Orbit launch says nothing about a
    Field Order History film (5 Dec 2026: pooling gave every pass card the same 28-1,561 range from 3 launches on two
    channels). None until MIN_LIKE comparable launches have a 48-hour read, so the score never shows a number it can't
    back."""
    pool = [i for i in launched if i["verdict"] == item["verdict"] and i["id"] != item["id"]
            and i["channel"] == item["channel"] and i["id"] not in TRIAL_LAUNCHES]
    vals = sorted(i["outcome"]["impressions48h"] for i in pool)
    if len(vals) >= MIN_LIKE:
        return {"impressions48h": round(statistics.median(vals)), "low": vals[0], "high": vals[-1],
                "n": len(vals), "scope": "this channel"}
    return None


def _so_far(item: dict, launched: list[dict]) -> str:
    """What the channel has so far for the item's verdict, in plain words, while there are too few for a number."""
    vals = sorted(i["outcome"]["impressions48h"] for i in launched if i["verdict"] == item["verdict"]
                  and i["id"] != item["id"] and i["channel"] == item["channel"] and i["id"] not in TRIAL_LAUNCHES)
    if not vals:
        return f"no guide yet: no {item['verdict']} launch on this channel has a 48-hour read; a firm number once 3 do"
    # Ben, 8 Dec: "why no estimated [impressions]". Until 3 launches back a number, show what the earlier ones got as
    # an early guide rather than nothing.
    one = len(vals) == 1
    guide = f"about {vals[0]:,}" if one else f"{vals[0]:,}–{vals[-1]:,}"
    return (f"early guide: {guide} impressions in 48 h ({len(vals)} {item['verdict']} launch{'' if one else 'es'} "
            f"on this channel so far); a firm number once 3 do")


def add_estimates(items: list[dict]) -> None:
    launched = [i for i in items if i["outcome"].get("impressions48h") is not None and i["verdict"] in EXPECT]
    for it in items:
        est = estimate(it, launched)
        it["estimate"] = est
        if est and it["stage"] != "out":
            it["expect"] = (f"about {est['impressions48h']:,} impressions in 48 h (range {est['low']:,}–{est['high']:,}, "
                            f"from {est['n']} {it['verdict']} launches, {est['scope']})")
        elif est and it["outcome"].get("impressions48h") is not None:
            got = it["outcome"]["impressions48h"]
            it["estimateError"] = round((got - est["impressions48h"]) / max(est["impressions48h"], 1) * 100)
        elif it["stage"] != "out" and it["verdict"] in EXPECT:
            it["expect"] = _so_far(it, launched)


def rank_correlation(pairs: list[tuple]) -> float | None:
    """Spearman rank correlation, ties sharing their average rank. None under MIN_CORR pairs or when either side never
    changes."""
    if len(pairs) < MIN_CORR:
        return None
    def ranks(vals):
        order = sorted(vals)
        return [order.index(v) + (order.count(v) + 1) / 2 for v in vals]
    try:
        return round(statistics.correlation(ranks([p[0] for p in pairs]), ranks([p[1] for p in pairs])), 2)
    except statistics.StatisticsError:   # every score, or every result, is the same
        return None


def score_against(items: list[dict], field: str) -> dict:
    """{"r", "n"}: how a film's score ranks with one of its results, over the films that have both."""
    pairs = [(i["total"], i["outcome"][field]) for i in items
             if i.get("total") is not None and i["outcome"].get(field) is not None]
    return {"r": rank_correlation(pairs), "n": len(pairs)}


def calibration(items: list[dict]) -> dict:
    scored = [i for i in items if i["result"] and i["verdict"] in EXPECT]
    by = {}
    for v in ("pass", "amber", "fail"):
        rows = [i["outcome"]["impressions48h"] for i in scored if i["verdict"] == v]
        by[v] = {"n": len(rows), "medianImpressions48h": statistics.median(rows) if rows else None}
    right = sum(1 for i in scored if i["prediction"] == "as predicted")
    errs = [abs(i["estimateError"]) for i in items if i.get("estimateError") is not None]
    return {"n": len(scored), "asPredicted": right, "byVerdict": by,
            "correlation": {"impressions48h": score_against(items, "impressions48h"),
                            "views28d": score_against(items, "views28d")},
            "estimateErrorPct": round(statistics.median(errs)) if errs else None, "estimated": len(errs),
            "note": ("Too few launches to trust the numbers yet: re-tune the rules after about 10 scored launches."
                     if len(scored) < 10 else "")}


def _read(path: pathlib.Path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def published(root: pathlib.Path) -> list[dict]:
    """Every published long video the studio has numbers for, newest first (Ben, 30 Nov: "add published video and
    number here for reference")."""
    rows: dict[tuple, dict] = {}
    tracker = _read(root / TRACKER) or {}
    for ch in tracker.get("channels") or []:
        slug = ch.get("channel") or ""
        for v in ch.get("videos") or []:
            if v.get("format") != "long" or not v.get("id"):
                continue
            rows[(slug, v["id"])] = {"channel": slug, "channelName": channel_name(slug), "videoId": v["id"],
                                     "title": v.get("title", ""), "publishedAt": v.get("publishedAt", ""),
                                     "views": _num(v.get("views")), "views7d": _num(v.get("d7"))}
    for slug, rel in FILM_READS.items():
        for f in (_read(root / rel) or {}).get("films") or []:
            if not f.get("id"):
                continue
            row = rows.setdefault((slug, f["id"]), {"channel": slug, "channelName": channel_name(slug),
                                                    "videoId": f["id"], "title": f.get("title", ""),
                                                    "publishedAt": f.get("startDate", "")})
            if f.get("window") == "48h":
                row.update(views48h=_num((f.get("metrics") or {}).get("views")),
                           impressions48h=_num(f.get("impressions")), ctr48h=_num(f.get("ctr")))
    for slug, rel in studio_reads(root).items():  # a Studio 48-hour read fills what the board reads lack
        for vid, v in ((_read(root / rel) or {}).get("videos") or {}).items():
            w = ((v or {}).get("windows") or {}).get("48h") or {}
            row = rows.get((slug, vid))
            if row is None or w.get("impressions") is None:
                continue
            for key, field in (("impressions48h", "impressions"), ("ctr48h", "ctr"), ("views48h", "views")):
                if row.get(key) is None and _num(w.get(field)) is not None:
                    row[key] = _num(w.get(field))
    return sorted(rows.values(), key=lambda r: r.get("publishedAt") or "", reverse=True)


def rising_now(root: pathlib.Path, slugs) -> dict:
    """{channel: {video ids rising now}}, from scripts/rising.py itself so the board flag and the alarm never disagree."""
    import rising
    out = {}
    for slug in slugs:
        folder = next((d for d in snapshot_dirs(root, slug) if d.is_dir()), None)
        if folder:
            out[slug] = {r["id"] for r in rising.analyse(rising.load_snapshots(folder)).get("rising") or []}
    return out


def score_working(items: list[dict]) -> dict:
    """'Is the score working?' (J6715): films that passed both scores against films that did not, by their 14-day
    views (200 is a hit) and their 28-day views (100, 443, 1,000). A side with fewer than TOO_FEW films says so."""
    def side(group, field, marks):
        have = [i["outcome"][field] for i in group if i["outcome"].get(field) is not None]
        return {"n": len(have), "enough": len(have) >= TOO_FEW, "reached": {str(m): sum(v >= m for v in have) for m in marks}}
    marked = [i for i in items if i["aired"] and i.get("filmScore") and not i["filmScore"].get("calm")
              and i["filmScore"].get("ready") is not None and (i.get("firstScore") or {}).get("ready") is not None]
    passed = [i for i in marked if i["filmScore"]["ready"] and i["firstScore"]["ready"]]
    failed = [i for i in marked if i not in passed]
    out = {"tooFew": TOO_FEW}
    for name, group in (("passed", passed), ("notPassed", failed)):
        out[name] = {"day14": side(group, "views14d", (EARLY_HIT,)), "day28": side(group, "views28d", WORKING_MARKS)}
    return out


def build(root: pathlib.Path = ROOT, today: dt.date | None = None, airs: dict | None = None) -> dict:
    """`airs`: {film key ("WW2:015"): air date or "" for no date}, from the board's tracker, so the Score tab follows
    every re-plan without a ledger edit (Ben, 30 Nov: "in some form of order")."""
    today = today or dt.datetime.now(dt.timezone.utc).date()
    ledger = _read(root / LEDGER)
    if not isinstance(ledger, dict):
        return {"schemaVersion": 1, "updatedAt": "", "rules": RULES, "items": [],
                "calibration": calibration([]), "note": "No scores recorded yet.", "published": published(root)}
    rules = {**RULES, **(ledger.get("rules") or {})}
    reads = {ch: _read(root / rel) or {} for ch, rel in studio_reads(root).items()}
    for slug, vids in launch_reads(root).items():
        reads.setdefault(slug, {})["launch48h"] = vids
    items = [grade(i, rules, reads, today, airs, ledger.get("promises")) for i in ledger.get("items") or [] if isinstance(i, dict)]
    film_reads: dict = {}
    for slug, rel in FILM_READS.items():
        for f in (_read(root / rel) or {}).get("films") or []:
            film_reads.setdefault((slug, f.get("id")), []).append(f)
    for it in items:
        routes = view_routes(film_reads.get((it["channel"], it.get("videoId")), []))
        if routes:
            it["reach"]["views"] = routes
    items.sort(key=lambda i: (i["air"] or "9999", i["id"]))
    add_estimates(items)
    pub = published(root)
    have = {r["videoId"] for r in pub}
    snaps: dict = {}
    for row in pub:
        row["views28d"] = (views_28d(root, row["channel"], row["videoId"], row["publishedAt"], snaps) or {}).get("views")
    out_on = {(r["channel"], r["videoId"]): r["publishedAt"] for r in pub}   # the real date wins over the planned one
    for it in items:
        got = views_28d(root, it["channel"], it["videoId"], out_on.get((it["channel"], it["videoId"])) or it["air"],
                        snaps) if it["aired"] else None
        it["outcome"].update(views28d=got["views"] if got else None, views28dAt=got["at"] if got else None)
        early = views_28d(root, it["channel"], it["videoId"], out_on.get((it["channel"], it["videoId"])) or it["air"],
                          snaps, EARLY_DAYS) if it["aired"] else None
        it["outcome"].update(views14d=early["views"] if early else None, views14dAt=early["at"] if early else None)
    rise = rising_now(root, {it["channel"] for it in items if it["aired"]})
    for it in items:
        it["rising"] = bool(it["aired"] and it.get("videoId") in rise.get(it["channel"], set()))
    for it in items:   # a scored video that is live but has no numbers yet still belongs in the list (Ben, 30 Nov: B-29)
        if it["stage"] == "out" and it["videoId"] and it["videoId"] not in have:
            due = (dt.date.fromisoformat(it["air"][:10]) + dt.timedelta(days=2)).strftime("%a %-d %b")
            pub.append({"channel": it["channel"], "channelName": it["channelName"], "videoId": it["videoId"],
                        "title": it["title"], "publishedAt": it["air"], "pending": f"48-hour read due {due}"})
    pub.sort(key=lambda r: r.get("publishedAt") or "", reverse=True)
    by_video = {i["videoId"]: i for i in items if i["videoId"]}
    for row in pub:
        it = by_video.get(row["videoId"])
        if it:
            it["numbers"] = row
            row.update(scoredId=it["id"], total=it["total"], verdict=it["verdict"])
    curves: dict = {}
    for row in pub:
        row["watching"] = watching(root, row["channel"], row["videoId"], curves)
        if row["watching"] and row.get("views") is None:
            row["views"] = row["watching"]["views"]
    films = film_score.build(root)   # how well the finished film is made, beside how good its topic is (Ben, 22 Dec)
    for it in items:
        it["filmScore"] = films["films"].get(it["id"])
        if it["filmScore"]:
            it["firstScore"] = film_score.first_score(it["total"], it["filmScore"]["packaging"], films["rules"])
    return {"schemaVersion": 1, "updatedAt": ledger.get("updatedAt", ""), "rules": rules, "items": items,
            "calibration": calibration(items), "expect": EXPECT, "published": pub, "working": score_working(items),
            "filmScores": {k: films[k] for k in ("updatedAt", "provisional", "rules", "channels", "records")}}


def main() -> int:
    data = build()
    for i in data["items"]:
        res = i["outcome"].get("impressions48h")
        late = i["outcome"].get("views28d")
        print(f"{i['id']:9} {i['air'] or 'idea':10} {i['total'] if i['total'] is not None else '?'}/6 "
              f"{i['verdict']:8} search={i['searchMonthly'] if i['searchMonthly'] is not None else ('<750' if i['belowFloor'] else '?')} "
              f"comp={i['competition']} busy={i['busyPerDay']}{'+big' if i['bigChannel'] else ''} "
              f"48h={res if res is not None else '-'} "
              f"28d={late if late is not None else '-'} {i['prediction'] or ''}  {i['title']}")
    c = data["calibration"]
    print(f"\nscored launches: {c['n']}, as predicted: {c['asPredicted']}")
    for field, label in (("impressions48h", "48-hour impressions"), ("views28d", "28-day views")):
        r = c["correlation"][field]
        print(f"score against {label}: {'-' if r['r'] is None else format(r['r'], '+.2f')} ({r['n']} films)")
    pub = data["published"]
    print(f"published longs with numbers: {len(pub)} ({sum(1 for r in pub if r.get('scoredId'))} scored)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
