#!/usr/bin/env python3
"""Which videos sent viewers to ours, and on which day (Ben, 23 Dec 2026: "identify what we had that burst on them 3 films").

YouTube's own daily numbers say how many views each film got. This says who handed them over: for every long film, each
day's views by source, by device, and by the video our film was suggested beside. Then it looks up those videos (when
they came out, how many views, how big the channel is), so a burst can be explained while it is happening.

  python3 scripts/burst_read.py --channel ww2 --days 14 --out channels/ww2/05_Analytics/bursts/2026-12-23.json
  python3 scripts/burst_read.py --show channels/ww2/05_Analytics/bursts/2026-12-23.json      # no network

Read only. It calls the YouTube Analytics API with the channel's own read-only sign-in, and videos.list and
channels.list through topic_wave's client and its daily unit cap (about 10 units a run). No page is opened and nothing is
played. It stores no descriptions, and an error never carries an address or a key.
"""
import argparse, collections, datetime as dt, json, os, pathlib, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
API = "https://youtubeanalytics.googleapis.com/v2/reports"
BURST_VIEWS = 20        # a film with this many views in a day, or a source sending this many in all, is worth a line
HOST_SHARE = 0.25
WIDE_HOSTS = 10         # what a rise means, fixed on 26 Dec 2026 before the next one: this many videos sending viewers in a
CARRIED_SHARE = 0.5     # day with none sending half of them = tried widely; one sending half or more = that video carries us


def seconds(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", iso or "")
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (86400, 3600, 60, 1))) if m else None


def table(t):
    head = [h["name"] for h in t.get("columnHeaders") or []]
    return [dict(zip(head, r)) for r in t.get("rows") or []]


def access_token(env, key):
    vals = [env.get(k) for k in ("GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", key)]
    if not all(vals):
        raise SystemExit(f"missing the channel's read-only analytics sign-in ({key})")
    body = urllib.parse.urlencode(dict(zip(("client_id", "client_secret", "refresh_token"), vals), grant_type="refresh_token"))
    try:
        with urllib.request.urlopen("https://oauth2.googleapis.com/token", body.encode(), timeout=20) as r:
            return json.load(r)["access_token"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"analytics sign-in refused: HTTP {e.code}") from None


def querier(token):
    def q(**p):
        url = f"{API}?{urllib.parse.urlencode({'ids': 'channel==MINE', **p})}"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return table(json.load(r))
    return q


def read_film(q, vid, start, end, failures):
    def safe(name, **p):
        try:
            return q(startDate=start, endDate=end, **p)
        except Exception as e:      # noqa: BLE001  named, never quoted: the message may hold the request
            failures.append(f"{vid}:{name}:{getattr(e, 'code', type(e).__name__)}")
            return None
    f = f"video=={vid}"
    out = {"daily": safe("daily", filters=f, dimensions="day", metrics="views,estimatedMinutesWatched,averageViewPercentage", sort="day"),
           "sources": safe("sources", filters=f, dimensions="day,insightTrafficSourceType", metrics="views,estimatedMinutesWatched", sort="day"),
           "devices": safe("devices", filters=f, dimensions="day,deviceType", metrics="views,estimatedMinutesWatched", sort="day"),
           "hosts": {}}
    for row in out["daily"] or []:
        if row.get("views"):        # YouTube gives this breakdown for one span at a time, so ask a day at a time
            day = row["day"]
            try:
                got = q(startDate=day, endDate=day, filters=f"{f};insightTrafficSourceType==RELATED_VIDEO",
                        dimensions="insightTrafficSourceDetail", metrics="views,estimatedMinutesWatched", sort="-views", maxResults="25")
                out["hosts"][day] = [{"id": r["insightTrafficSourceDetail"], "views": r["views"],
                                      "minutes": r["estimatedMinutesWatched"]} for r in got]
            except Exception as e:  # noqa: BLE001
                failures.append(f"{vid}:hosts:{day}:{getattr(e, 'code', type(e).__name__)}")
                out["hosts"][day] = None
    return out


def host_rows(films):
    """Each video that sent viewers: how many, to which of ours, first and last day."""
    rows = {}
    for vid, f in films.items():
        for day, hosts in (f.get("hosts") or {}).items():
            for h in hosts or []:
                if not h["views"]:
                    continue
                r = rows.setdefault(h["id"], {"views": 0, "minutes": 0, "to": collections.Counter(), "days": {}})
                r["views"] += h["views"]
                r["minutes"] += h["minutes"]
                r["to"][vid] += h["views"]
                r["days"][day] = r["days"].get(day, 0) + h["views"]
    return {i: {**r, "to": dict(r["to"]), "first": min(r["days"]), "last": max(r["days"])}
            for i, r in sorted(rows.items(), key=lambda kv: -kv[1]["views"])}


def add_details(client, hosts, own):
    vids = {v["id"]: v for v in client.videos_by_ids([*hosts, *own])}
    chans = {c["id"]: c for c in client.channels_by_ids([v["snippet"]["channelId"] for v in vids.values()])}
    num = lambda x: int(x) if x is not None else None  # noqa: E731
    for i, r in hosts.items():
        v = vids.get(i)
        if not v:
            r["gone"] = True
            continue
        c = chans.get(v["snippet"]["channelId"], {})
        s = c.get("statistics") or {}
        r.update(title=v["snippet"]["title"], channel=v["snippet"]["channelTitle"], publishedAt=v["snippet"]["publishedAt"],
                 seconds=seconds(v["contentDetails"].get("duration")), totalViews=num((v.get("statistics") or {}).get("viewCount")),
                 category=v["snippet"].get("categoryId"), channelSubs=num(s.get("subscriberCount")),
                 channelVideos=num(s.get("videoCount")), channelCreated=(c.get("snippet") or {}).get("publishedAt"), own=i in own)


def rise_kind(film):
    """On the film's best day beside other videos: how many sent viewers, the top one's share, and what that means. The
    meaning is a label for comparing rises, not a proof of why YouTube did it. None under BURST_VIEWS views."""
    days = {day: [h["views"] for h in hosts or [] if h["views"]] for day, hosts in (film.get("hosts") or {}).items()}
    day = max(sorted(days), key=lambda x: sum(days[x]), default=None)
    got = days.get(day) or []
    if sum(got) < BURST_VIEWS:
        return None
    share = max(got) / sum(got)
    says = ("one video is carrying it" if share >= CARRIED_SHARE else "tried widely" if len(got) >= WIDE_HOSTS
            else "a few videos, too early to say")
    return {"day": day, "senders": len(got), "topShare": round(share, 2), "says": says}


def summary(d):
    lines = [f"{d['channel']}: {d['start']} to {d['end']} (YouTube days, Pacific)"]
    for vid, f in d["films"].items():
        days = [(r["day"], r["views"]) for r in f.get("daily") or [] if r["views"]]
        if not days:
            continue
        total = sum(n for _, n in days)
        sent = collections.Counter({i: h["to"][vid] for i, h in d["hosts"].items() if vid in h["to"]})
        lines += ["", f"{f['title']}  {total} views, best day {max(days, key=lambda x: x[1])[0]}",
                  "  " + "  ".join(f"{day[5:]}:{n}" for day, n in days)]
        rise = rise_kind(f)
        if rise:
            lines.append(f"  busiest day {rise['day'][5:]}: {rise['senders']}{'+' if rise['senders'] >= 25 else ''} videos sent viewers, the top one "
                         f"{rise['topShare']:.0%} of them: {rise['says']}")
        for i, n in sent.most_common(4):
            h = d["hosts"][i]
            if n < 3:
                break
            big = " <- carried it" if n >= HOST_SHARE * total and n >= BURST_VIEWS else ""
            lines.append(f"  {n:>4} from {'our own ' if h.get('own') else ''}{(h.get('title') or i)[:70]} ({h.get('channel', '?')}, "
                         f"{(h.get('publishedAt') or '?')[:10]}, {h.get('totalViews', '?')} views) {h['first'][5:]} to {h['last'][5:]}{big}")
    if d["failures"]:
        lines.append(f"\nnot read: {len(d['failures'])} ({', '.join(d['failures'][:6])})")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channel", default="ww2")
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--snapshot", help="the channel's daily snapshot; default the newest")
    ap.add_argument("--out")
    ap.add_argument("--show")
    a = ap.parse_args(argv)
    if a.show:
        print(summary(json.loads(pathlib.Path(a.show).read_text())))
        return 0
    import channels, market_track, topic_wave
    folder = pathlib.Path(channels.analytics_dir(a.channel))
    folder = folder if folder.is_absolute() else ROOT / folder
    snap = json.loads(pathlib.Path(a.snapshot or max((folder / "snapshots").glob("20*.json"))).read_text())
    env = {**market_track.load_env_file(market_track.DEFAULT_ENV_PATH), **os.environ}
    q = querier(access_token(env, f"YT_ANALYTICS_REFRESH_TOKEN_{a.channel.upper()}"))
    end = dt.date.today()
    start = end - dt.timedelta(days=a.days)
    films, failures = {}, []
    for v in snap["videos"]:
        if v["privacy"] == "public" and v["format"] == "long" and v.get("publishedAt"):
            films[v["id"]] = {"title": v["title"], "publishedAt": v["publishedAt"], "seconds": v["seconds"],
                              **read_film(q, v["id"], start.isoformat(), end.isoformat(), failures)}
    d = {"channel": channels.name(a.channel), "takenAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
         "start": start.isoformat(), "end": end.isoformat(), "films": films, "hosts": host_rows(films), "failures": failures}
    ledger = topic_wave.QuotaLedger()
    try:
        add_details(topic_wave.Client(ledger), d["hosts"], set(films))
    except Exception as e:          # noqa: BLE001  the daily numbers still stand without the look-up
        failures.append(f"details:{type(e).__name__}")
    if a.out:
        p = pathlib.Path(a.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    print(summary(d))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
