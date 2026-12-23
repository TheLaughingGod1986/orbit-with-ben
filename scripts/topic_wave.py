#!/usr/bin/env python3
"""Topic research on the official YouTube Data API (J6749, Ben 22 Dec 2026: new films "in the pipe line and a scoring
system").

For one topic (search phrases plus a title pattern) it reads:
  - wave:   English videos of 4 minutes or longer, published in the last 90 days, with 30,000+ views: how many, their
            views together, and how many came from channels under 25,000 subscribers;
  - rivals: English longs (4 min+) published in the last 7 days from channels with 1,000+ subscribers, per day, and any
            from a 100k+ channel (the scorecard's busy / big-channel lane check);
  - gap:    of the top 10 by relevance for the title question, how many are 3+ years old, from a channel under 50,000
            subscribers, off topic, (a union of flags, not a sum);
  - every video it counted, so a person can strike out off-topic ones (--exclude VIDEO_ID) and run it again.

Only search.list, videos.list and channels.list are called. No youtube.com page is read and nothing is played.

Quota: search.list costs 100 units, the others 1. Uploads draw on the same Google project quota, so this tool keeps its
own hard cap of 3,000 units a YouTube quota day (midnight Pacific), shared by every worktree through a locked ledger
outside the checkout (~/_desk/state/youtube_quota/topic_wave.json, override with TOPIC_WAVE_QUOTA_FILE). Units are
reserved before each request and stay spent if it fails. A run first checks that its whole plan fits in what is left;
if the cap is hit mid-run it stops, reports `complete: false`, and never writes partial numbers to the scorecard.

Limits worth knowing: the API's relevance order is not signed-out browser page one; `relevanceLanguage=en` is a
preference, so language is read from each video's audio/default language and an unset language is reported as
unknown (excluded from confirmed English counts); hidden subscriber counts are unknown and never
count as small; view counts are today's totals, not views inside the window.

  python3 scripts/topic_wave.py --topic WW2:024 --phrase "p-39 airacobra" --pattern "p-?39|airacobra"
  python3 scripts/topic_wave.py --topic WW2:024 --out read.json --write   # reviewed topicResearch config from the row
  python3 scripts/topic_wave.py --topic WW2:026 --rescore read.json --pattern "japanese zero|a6m" --exclude ID
  python3 scripts/topic_wave.py --quota                           # units used today
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import sys
import http.client
import urllib.error
from typing import Any
from zoneinfo import ZoneInfo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import market_track  # noqa: E402  (reuses its read-only API client, env loader and ISO helpers)

BASE = pathlib.Path(__file__).resolve().parents[1]
SCORES_PATH = BASE / "05_Analytics" / "scorecard" / "scores.json"
DEFAULT_QUOTA_FILE = pathlib.Path.home() / "_desk" / "state" / "youtube_quota" / "topic_wave.json"
DAILY_CAP = 3000            # brief: under 3,000 units a day; uploads share the project quota
COST = {"search.list": 100, "videos.list": 1, "channels.list": 1}
PACIFIC = ZoneInfo("America/Los_Angeles")   # YouTube Data API quota resets at midnight Pacific

LONG_MIN_S = 240            # 4 minutes or longer (inclusive, per the brief)
WAVE_DAYS = 90
WAVE_MIN_VIEWS = 30_000
WAVE_SMALL_SUBS = 25_000
RIVAL_DAYS = 7
RIVAL_MIN_SUBS = 1_000
BIG_SUBS = 100_000
GAP_TOP = 10
GAP_OLD_YEARS = 3
GAP_SMALL_SUBS = 50_000


class QuotaExhausted(RuntimeError):
    pass


def quota_day(now: dt.datetime | None = None) -> str:
    return (now or market_track.utc_now()).astimezone(PACIFIC).date().isoformat()


class QuotaLedger:
    """Daily unit cap shared across processes and worktrees (fcntl lock on a file outside the checkout)."""

    def __init__(self, path: pathlib.Path | None = None, cap: int = DAILY_CAP, now: dt.datetime | None = None) -> None:
        env = os.environ.get("TOPIC_WAVE_QUOTA_FILE", "").strip()
        self.path = path or (pathlib.Path(env) if env else DEFAULT_QUOTA_FILE)
        self.cap = min(int(cap), DAILY_CAP)
        self._now = now

    @contextlib.contextmanager
    def _locked(self):
        import fcntl
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path.with_suffix(".lock"), "a+") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            try:
                try:
                    data = json.loads(self.path.read_text())
                except FileNotFoundError:
                    data = {"schemaVersion": 1, "days": {}}
                except (OSError, ValueError):
                    raise QuotaExhausted("Quota ledger unreadable or corrupt; refusing to reset usage") from None
                if (not isinstance(data, dict) or data.get("schemaVersion") != 1 or not isinstance(data.get("days"), dict)):
                    raise QuotaExhausted("Invalid quota ledger schema; refusing to reset usage")
                for day in (data.get("days", {}) if isinstance(data, dict) else {}).values():
                    if (not isinstance(day, dict) or type(day.get("used")) is not int or day["used"] < 0
                            or not isinstance(day.get("byEndpoint"), dict)
                            or any(k not in COST or type(v) is not int or v < 0 for k, v in day["byEndpoint"].items())
                            or sum(day["byEndpoint"].values()) != day["used"]):
                        raise QuotaExhausted("Invalid quota usage; refusing to reset usage")
                days = data.get("days") if isinstance(data, dict) else None
                data = {"schemaVersion": 1, "cap": self.cap, "days": days if isinstance(days, dict) else {}}
                yield data
                keep = sorted(data["days"])[-30:]
                data["days"] = {k: data["days"][k] for k in keep}
                tmp = self.path.with_suffix(".tmp")
                tmp.write_text(json.dumps(data, indent=2) + "\n")
                tmp.replace(self.path)
            finally:
                fcntl.flock(lk, fcntl.LOCK_UN)

    def used(self) -> int:
        with self._locked() as data:
            return int((data["days"].get(quota_day(self._now)) or {}).get("used", 0))

    def remaining(self) -> int:
        return max(0, self.cap - self.used())

    def consume(self, endpoint: str, cost: int) -> None:
        """Reserve `cost` units before a request (market_track client hook). Raises QuotaExhausted at the cap."""
        if endpoint not in COST or type(cost) is not int or cost != COST.get(endpoint):
            raise QuotaExhausted(f"{endpoint} is not allowed in topic research")
        with self._locked() as data:
            day = data["days"].setdefault(quota_day(self._now), {"used": 0, "byEndpoint": {}})
            if day["used"] + cost > self.cap:
                raise QuotaExhausted(f"topic research cap reached: {day['used']} + {cost} > {self.cap} units today")
            day["used"] += cost
            day["byEndpoint"][endpoint] = day["byEndpoint"].get(endpoint, 0) + cost


class Client(market_track.YouTubeDataClient):
    """market_track's read-only client plus search.list; errors never carry the request URL (it may hold a key)."""

    def _get(self, resource, endpoint_name, params, cost=1):
        try:
            return super()._get(resource, endpoint_name, params, cost=COST[endpoint_name])
        except urllib.error.HTTPError as e:
            reason = ""
            with contextlib.suppress(Exception):
                reason = json.loads(e.read()).get("error", {}).get("errors", [{}])[0].get("reason", "")
            if reason in ("quotaExceeded", "dailyLimitExceeded"):
                raise QuotaExhausted(f"Google project quota exhausted ({reason})") from None
            raise RuntimeError(f"{endpoint_name} failed: HTTP {e.code} {reason}".strip()) from None
        except urllib.error.URLError as e:
            raise RuntimeError(f"{endpoint_name} failed: network error {type(e.reason).__name__}") from None
        except (TimeoutError, OSError, http.client.HTTPException) as e:   # J6870: socket timeouts, resets, bad replies
            raise RuntimeError(f"{endpoint_name} failed: network error {type(e).__name__}") from None

    def search(self, q: str, order: str, max_results: int, published_after: str | None = None,
               duration: str = "any") -> list[str]:
        params = {"part": "id", "q": q, "type": "video", "order": order, "maxResults": max_results,
                  "relevanceLanguage": "en", "videoDuration": duration, "safeSearch": "none"}
        if published_after:
            params["publishedAfter"] = published_after
        ids = []
        pages = []
        # Relevance is deliberately just its top ten, never a continuation page.
        limit = 1 if order == "relevance" else getattr(self, "max_search_pages", 1)
        for page in range(limit):
            res = self._get("search", "search.list", params)
            items = res.get("items") if isinstance(res, dict) else None
            got = [i["id"]["videoId"] for i in items or [] if (i.get("id") or {}).get("videoId")]
            ids.extend(got)
            token = res.get("nextPageToken") if isinstance(res, dict) else None
            # J6838/J6870: {}, an empty items list or items without usable ids is an uncertain reply, never zero.
            pages.append({"page": page + 1, "ids": got, "hasMore": bool(token), "empty": not got})
            if not token:
                break
            params["pageToken"] = token
        self.search_has_more = bool(token) and order != "relevance"
        if not hasattr(self, "search_history"):
            self.search_history = []
        self.search_history.append({"phrase": q, "order": order, "duration": duration,
                                    "publishedAfter": published_after, "pages": pages})
        return list(dict.fromkeys(ids))


def plan_cost(phrases: list[str], wave_durations: list[str], max_pages: int = 1) -> int:
    """Units a full run needs: searches plus a generous allowance for videos.list/channels.list batches."""
    searches = len(phrases) * 2 * len(wave_durations) * max_pages + 1
    ids = searches * 50
    return searches * COST["search.list"] + 2 * (ids // 50 + 1)


def language(v: dict) -> str:
    sn = v.get("snippet") or {}
    lang = str(sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
    if not lang:
        return "unknown"
    return "en" if lang == "en" or lang.startswith("en-") else "other"


def video_row(v: dict, subs: dict[str, int | None], pattern: re.Pattern, now: dt.datetime) -> dict:
    sn, st = v.get("snippet") or {}, v.get("statistics") or {}
    pub = market_track.parse_iso_utc(sn.get("publishedAt"))
    cid = sn.get("channelId", "")
    duration = (v.get("contentDetails") or {}).get("duration")
    seconds = market_track.parse_iso_duration(duration if isinstance(duration, str) else None)
    # J6870: a zero or unreadable length (P0D, PT0S, a live stream, junk) is missing, never a 0-second video.
    missing = [k for k, ok in (("length", isinstance(seconds, int) and seconds > 0),
                               ("title", bool(sn.get("title"))), ("published", bool(pub))) if not ok]
    return {"missing": missing,
        "id": v.get("id", ""), "title": sn.get("title", ""), "channel": sn.get("channelTitle", ""), "channelId": cid,
        "published": market_track.iso_utc(pub) if pub else "", "ageDays": (now - pub).total_seconds() / 86400 if pub else None,
        "seconds": seconds if isinstance(seconds, int) and seconds > 0 else 0,
        "views": int(st["viewCount"]) if str(st.get("viewCount", "")).isdigit() else None,
        "subs": subs.get(cid), "lang": language(v), "onTopic": bool(pattern.search(sn.get("title", ""))),
    }


def subscriber_map(channels: list[dict]) -> dict[str, int | None]:
    out: dict[str, int | None] = {}
    for c in channels:
        st = c.get("statistics") or {}
        hidden = st.get("hiddenSubscriberCount") or not str(st.get("subscriberCount", "")).isdigit()
        out[c.get("id", "")] = None if hidden else int(st["subscriberCount"])
    return out


def fetch_rows(client: Client, ids: list[str], pattern: re.Pattern, now: dt.datetime) -> dict[str, dict]:
    ids = list(dict.fromkeys(ids))
    vids = client.videos_by_ids(ids)
    subs = subscriber_map(client.channels_by_ids([(v.get("snippet") or {}).get("channelId", "") for v in vids]))
    return {v["id"]: video_row(v, subs, pattern, now) for v in vids if v.get("id")}


def missing_fields(rows: list[dict]) -> list[str]:
    """Ids whose length, title or publish date is absent: uncertain, never counted as zero or short."""
    return [r["id"] for r in rows if r.get("missing")]


def empty_searches(history: list[dict], order: str) -> list[str]:
    return [f"'{h.get('phrase')}' ({h.get('duration')})" for h in history
            if h.get("order") == order and any(pg.get("empty") for pg in h.get("pages") or [])]


def english(r: dict) -> bool:
    """Only declared English counts as confirmed English; raw rows retain unknowns."""
    return r["lang"] == "en"


def summarise(wave_rows: list[dict], rival_rows: list[dict], gap_rows: list[dict], exclude: set[str],
              now: dt.datetime, gap_phrase: str) -> dict:
    today = now.date().isoformat()
    hits = [r for r in wave_rows if r["id"] not in exclude and r["onTopic"] and english(r)
            and r["seconds"] >= LONG_MIN_S and (r["views"] or 0) >= WAVE_MIN_VIEWS
            and r["ageDays"] is not None and 0 <= r["ageDays"] <= WAVE_DAYS]
    hits.sort(key=lambda r: -(r["views"] or 0))
    wave = {"at": today, "days": WAVE_DAYS, "hits": len(hits), "views": sum(r["views"] or 0 for r in hits),
            "small": sum(1 for r in hits if r["subs"] is not None and r["subs"] < WAVE_SMALL_SUBS),
            "langUnknown": sum(1 for r in wave_rows if r["lang"] == "unknown" and r["onTopic"] and r["id"] not in exclude),
            "subsUnknown": sum(1 for r in hits if r["subs"] is None), "source": "youtube-data-api"}

    rivals = [r for r in rival_rows if r["id"] not in exclude and r["onTopic"] and english(r)
              and r["seconds"] >= LONG_MIN_S and r["subs"] is not None and r["subs"] >= RIVAL_MIN_SUBS
              and r["ageDays"] is not None and 0 <= r["ageDays"] <= RIVAL_DAYS]
    rivals.sort(key=lambda r: r["published"], reverse=True)
    big = [r for r in rivals if r["subs"] >= BIG_SUBS]
    rival = {"at": today, "days": RIVAL_DAYS, "count": len(rivals), "busyRealPerDay": round(len(rivals) / RIVAL_DAYS, 1),
             "bigChannel": bool(big)}
    if big:
        last_big = max(market_track.parse_iso_utc(r["published"]) for r in big)
        rival["bigChannelUntil"] = (last_big + dt.timedelta(days=RIVAL_DAYS)).date().isoformat()

    ranked = []
    for pos, r in enumerate(gap_rows[:GAP_TOP], 1):
        flags = []
        if r["ageDays"] is not None and r["ageDays"] >= GAP_OLD_YEARS * 365.25:
            flags.append("old")
        if r["subs"] is not None and r["subs"] < GAP_SMALL_SUBS:
            flags.append("small")
        if r["id"] in exclude or not r["onTopic"]:
            flags.append("offTopic")
        ranked.append({**r, "rank": pos, "weak": flags})
    gap = {"phrase": gap_phrase, "weak": sum(1 for r in ranked if r["weak"]), "of": len(ranked), "at": today,
           "source": "youtube-data-api relevance (not signed-out browser page one)"}
    return {"wave": wave, "rivals": rival, "gap": gap,
            "videos": {"wave": hits, "rivals": rivals, "gap": ranked}}


def run(client: Client, ledger: QuotaLedger, phrases: list[str], pattern: str, gap_phrase: str | None = None,
        exclude: set[str] | None = None, wave_durations: tuple[str, ...] = ("medium", "long"),
        now: dt.datetime | None = None) -> dict:
    now = now or market_track.utc_now()
    history_start = len(getattr(client, "search_history", []))
    pages = getattr(client, "max_search_pages", 1)
    if type(pages) is not int or not 1 <= pages <= 5:
        raise ValueError("max_search_pages must be an integer from 1 to 5")
    pat = re.compile(pattern, re.I)
    gap_phrase = gap_phrase or phrases[0]
    try:
        need, left = plan_cost(phrases, list(wave_durations), getattr(client, "max_search_pages", 1)), ledger.remaining()
    except QuotaExhausted as e:
        return {"complete": False, "stopped": str(e)}
    if need > left:
        return {"complete": False, "stopped": f"plan needs about {need} units, {left} left today; nothing read"}
    wave_after = market_track.iso_utc(now - dt.timedelta(days=WAVE_DAYS))
    rival_after = market_track.iso_utc(now - dt.timedelta(days=RIVAL_DAYS))
    wave_ids, rival_ids = [], []
    cov: dict[str, list[str]] = {"wave": [], "rivals": [], "gap": []}
    try:
        for p in phrases:
            for d in wave_durations:
                got = client.search(p, "viewCount", 50, wave_after, d)
                if getattr(client, "search_has_more", len(got) == 50):
                    cov["wave"].append(f"wave search '{p}' ({d}) has pending continuation; observed counts are bounded")
                wave_ids += got
            for d in wave_durations:   # medium (4-20 min) + long (20+): Shorts cannot crowd out the 50-result page
                got = client.search(p, "date", 50, rival_after, d)
                if getattr(client, "search_has_more", len(got) == 50):
                    cov["rivals"].append(f"rivals search '{p}' ({d}) reached its page limit; the 7-day count may be low")
                rival_ids += got
        gap_ids = client.search(gap_phrase, "relevance", GAP_TOP)
        rows = fetch_rows(client, wave_ids + rival_ids + gap_ids, pat, now)
        for name, ids in (("wave", wave_ids), ("rivals", rival_ids), ("gap", gap_ids)):
            missing = set(ids) - rows.keys()
            if missing:
                cov[name].append(f"{name}: metadata missing for {len(missing)} videos")
        if len(gap_ids) < GAP_TOP:
            cov["gap"].append(f"gap has only {len(gap_ids)} of {GAP_TOP} requested results")
    except QuotaExhausted as e:
        return {"complete": False, "stopped": str(e)}
    pick = lambda ids: [rows[i] for i in dict.fromkeys(ids) if i in rows]  # noqa: E731
    raw = {"wave": pick(wave_ids), "rivals": pick(rival_ids), "gap": pick(gap_ids)}
    history = getattr(client, "search_history", [])[history_start:]
    for name, order in (("wave", "viewCount"), ("rivals", "date"), ("gap", "relevance")):
        empty = empty_searches(history, order)
        if empty:
            cov[name].append(f"{name}: empty API reply for {', '.join(empty)}; uncertain, not zero")
        gaps = missing_fields(raw[name])
        if gaps:
            cov[name].append(f"{name}: length, title or publish date missing for {', '.join(gaps)}; uncertain")
    out = summarise(raw["wave"], raw["rivals"], raw["gap"], exclude or set(), now, gap_phrase)
    coverage = {k: {"complete": not v, "notes": v} for k, v in cov.items()}
    coverage = with_uncertain_rivals(coverage, raw["rivals"], exclude or set())
    coverage = with_uncertain_wave(coverage, raw["wave"], exclude or set())
    return {"complete": True, "readAt": market_track.iso_utc(now), "phrases": phrases, "pattern": pattern,
            "gapPhrase": gap_phrase, "exclude": sorted(exclude or ()), **coverage_fields(coverage, []), **out, "raw": raw,
            "searchPages": getattr(client, "search_history", [])[history_start:],
            "quotaUsedToday": ledger.used(), "quotaCap": ledger.cap}


UNCERTAIN = "potential rivals have unknown language, subscribers or date"


def with_uncertain_rivals(coverage: dict, rival_rows: list[dict], exclude: set[str]) -> dict:
    """Recompute the uncertain-rival note (it depends on pattern and strike-outs, so --rescore can clear it)."""
    uncertain = [r for r in rival_rows if r["id"] not in exclude and r["onTopic"]
                 and r["seconds"] >= LONG_MIN_S and r["lang"] != "other"
                 and (r["lang"] == "unknown" or r["subs"] is None or r["ageDays"] is None)]
    notes = [n for n in coverage["rivals"]["notes"] if UNCERTAIN not in n]
    if uncertain:
        notes.append(f"{len(uncertain)} {UNCERTAIN}: {', '.join(r['id'] for r in uncertain)}")
    return {**coverage, "rivals": {"complete": not notes, "notes": notes}}


UNCERTAIN_WAVE = "potential wave hits have unknown language"


def with_uncertain_wave(coverage: dict, wave_rows: list[dict], exclude: set[str]) -> dict:
    """J6838: an on-topic long at the view floor inside the window with no language set may be a hit; the wave count is
    then uncertain, never complete. Its own earlier note is removed first, so --rescore can clear it."""
    uncertain = [r for r in wave_rows if r["id"] not in exclude and r["onTopic"] and r["lang"] == "unknown"
                 and (r.get("seconds") or 0) >= LONG_MIN_S and (r.get("views") or 0) >= WAVE_MIN_VIEWS
                 and r.get("ageDays") is not None and 0 <= r["ageDays"] <= WAVE_DAYS]
    notes = [n for n in coverage["wave"]["notes"] if UNCERTAIN_WAVE not in n]
    if uncertain:
        notes.append(f"{len(uncertain)} {UNCERTAIN_WAVE}: {', '.join(r['id'] for r in uncertain)}")
    return {**coverage, "wave": {"complete": not notes, "notes": notes}}


def coverage_fields(coverage: dict, info: list[str]) -> dict:
    notes = [n for c in coverage.values() for n in c["notes"]]
    return {"coverage": coverage, "notes": notes + info,
            "coverageComplete": all(c["complete"] for c in coverage.values())}


def coverage_of(result: dict) -> dict:
    """Per-component coverage; reads saved before 23 Dec carry only the overall flag, applied to all three."""
    if isinstance(result.get("coverage"), dict):
        cov = {k: {"complete": bool(result["coverage"].get(k, {}).get("complete", False)),
                   "notes": list(result["coverage"].get(k, {}).get("notes", []))}
               for k in ("wave", "rivals", "gap")}
        for search in result.get("searchPages", []):
            component = {"viewCount": "wave", "date": "rivals"}.get(search.get("order"))
            pages = search.get("pages") or []
            if component and pages and pages[-1].get("hasMore"):
                cov[component]["complete"] = False
                note = "pending continuation in saved search provenance; observed counts are bounded"
                if note not in cov[component]["notes"]:
                    cov[component]["notes"].append(note)
            component = {"viewCount": "wave", "date": "rivals", "relevance": "gap"}.get(search.get("order"))
            if component and (not pages or any(pg.get("empty") for pg in pages)):
                cov[component]["complete"] = False
                note = "empty API reply in saved search provenance; uncertain, not zero"
                if note not in cov[component]["notes"]:
                    cov[component]["notes"].append(note)
        for name in ("wave", "rivals", "gap"):
            rows = (result.get("raw") or {}).get(name) or []
            if any(r.get("missing") or not r.get("title") or not r.get("published") or not r.get("seconds")
                   for r in rows):
                cov[name]["complete"] = False
                note = "length, title or publish date missing in saved rows; uncertain"
                if note not in cov[name]["notes"]:
                    cov[name]["notes"].append(note)
        return cov
    ok = bool(result.get("coverageComplete", False))
    return {k: {"complete": ok, "notes": [] if ok else ["older read: overall coverage incomplete"]}
            for k in ("wave", "rivals", "gap")}


ROW_KEYS = ("missing", "id", "title", "channel", "channelId", "published", "ageDays", "seconds", "views", "subs",
            "lang", "onTopic")
RESULT_KEYS = ("complete", "stopped", "readAt", "phrases", "pattern", "gapPhrase", "exclude", "coverage", "notes",
               "coverageComplete", "wave", "rivals", "gap", "videos", "raw", "searchPages", "quotaUsedToday", "quotaCap",
               "topic", "topicResearch", "migration", "rescored")
SEARCH_KEYS = ("phrase", "order", "duration", "publishedAfter", "pages")
PAGE_KEYS = ("page", "ids", "hasMore", "empty")


def known_row(r: dict) -> dict:
    """J6870: only the fields video_row makes; a description (or anything else) in saved JSON is never carried on."""
    return {k: r[k] for k in ROW_KEYS if k in r}


def known_fields(saved: dict) -> dict:
    out = {k: saved[k] for k in RESULT_KEYS if k in saved}
    if isinstance(out.get("searchPages"), list):
        out["searchPages"] = [{**{k: h[k] for k in SEARCH_KEYS if k in h and k != "pages"},
                               **({"pages": [{k: pg[k] for k in PAGE_KEYS if k in pg} for pg in h["pages"]
                                             if isinstance(pg, dict)]} if isinstance(h.get("pages"), list) else {})}
                              for h in out["searchPages"] if isinstance(h, dict)]
    return out


def rescore(saved: dict, pattern: str | None = None, exclude: set[str] | None = None) -> dict:
    """Re-apply a tighter title pattern or strike-outs to a saved read: no API call, no quota."""
    if not saved.get("complete") or "raw" not in saved:
        raise ValueError("saved read is incomplete or has no raw rows")
    saved = known_fields(saved)
    pat = re.compile(pattern or saved["pattern"], re.I)
    raw = {k: [{**known_row(r), "onTopic": bool(pat.search(r["title"]))} for r in rows]
           for k, rows in saved["raw"].items() if k in ("wave", "rivals", "gap")}
    now = market_track.parse_iso_utc(saved["readAt"])
    ex = set(saved.get("exclude") or ()) | set(exclude or ())
    out = summarise(raw["wave"], raw["rivals"], raw["gap"], ex, now, saved["gapPhrase"])
    coverage = with_uncertain_rivals(coverage_of(saved), raw["rivals"], ex)
    coverage = with_uncertain_wave(coverage, raw["wave"], ex)
    return {**saved, **out, **coverage_fields(coverage, []), "pattern": pat.pattern, "exclude": sorted(ex),
            "raw": raw, "rescored": True}


def validate_config(config: dict) -> dict:
    """Reviewed configuration is explicit; a phrase is never expanded into word-OR matching."""
    if not isinstance(config, dict):
        raise ValueError("reviewed topicResearch configuration required")
    phrases, pattern = config.get("phrases"), config.get("pattern")
    if (not isinstance(phrases, list) or not phrases
            or any(not isinstance(p, str) or not p.strip() for p in phrases)
            or not isinstance(pattern, str) or not pattern.strip()):
        raise ValueError("reviewed phrases and explicit pattern required")
    re.compile(pattern)
    exclude = config.get("exclude", [])
    if not isinstance(exclude, list) or any(not isinstance(i, str) or not i for i in exclude):
        raise ValueError("exclude must be a list of video ids")
    gap = config.get("gapPhrase", phrases[0])
    if not isinstance(gap, str) or not gap.strip():
        raise ValueError("gapPhrase must be nonempty")
    out = {"phrases": phrases, "pattern": pattern, "exclude": sorted(set(exclude)), "gapPhrase": gap}
    for k in ("reviewedBy", "reviewedAt"):
        if k in config:
            out[k] = config[k]
    return out


def check_reviewed(config: dict, row: dict) -> None:
    """J6838: a write config must name the row's own phrase and carry who reviewed it and when."""
    if not str(config.get("reviewedBy") or "").strip() or not str(config.get("reviewedAt") or "").strip():
        raise ValueError("config lacks reviewedBy/reviewedAt; a person must review it before any write")
    if dt_or_none(config["reviewedAt"]) is None:
        raise ValueError("config reviewedAt is not a date")
    phrase = str(row.get("phrase") or "").strip().lower()
    if not phrase or phrase not in [p.strip().lower() for p in config["phrases"]]:
        raise ValueError(f"config phrases do not include the row's own phrase {row.get('phrase')!r}")
    if not re.search(config["pattern"], phrase, re.I):   # J6838: the pattern must match the row's own phrase too
        raise ValueError(f"config pattern {config['pattern']!r} does not match the row's own phrase {row.get('phrase')!r}")


def dt_or_none(value) -> dt.date | None:
    try:
        return dt.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def load_config(row: dict, configs: dict | None = None) -> dict:
    return validate_config((configs or {}).get(row.get("id"), row.get("topicResearch")))


def bind_evidence(result: dict, topic: str, config: dict) -> dict:
    config = validate_config(config)
    if result.get("topic") not in (None, topic):
        raise ValueError("saved evidence topic does not match target")
    if result.get("complete") and (result.get("phrases") != config["phrases"]
                                   or result.get("gapPhrase") != config["gapPhrase"]):
        raise ValueError("saved search phrases do not match reviewed configuration; fresh read required")
    return {**result, "topic": topic, "topicResearch": config}


def migrate_evidence(saved: dict, source: pathlib.Path, topic: str, config: dict, review: str) -> dict:
    """Explicit reviewed copy of legacy evidence; caller saves to a new path, never over the source."""
    if saved.get("topic"):
        raise ValueError("migration is only for legacy evidence without topic identity")
    if not review.strip():
        raise ValueError("legacy migration requires a review reference")
    config = validate_config(config)
    result = bind_evidence(rescore(saved, config["pattern"], set(config["exclude"])), topic, config)
    return {**result, "migration": {"source": evidence_ref(source),
            "sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "review": review,
            "at": market_track.iso_utc(market_track.utc_now())}}


def lane(busy: float, big: bool, rules: dict) -> str:
    if big or busy > rules.get("busyNear", 6):
        return "red"
    return "green" if busy <= rules.get("busyPass", 3) else "amber"


def evidence_ref(evidence: pathlib.Path) -> str:
    """J6870: a repo-relative POSIX path (absolute outside the repo), never just a file name."""
    full = evidence.resolve()
    try:
        return full.relative_to(BASE.resolve()).as_posix()
    except ValueError:
        return full.as_posix()


def strike_outs(result: dict, evidence: pathlib.Path) -> list[dict]:
    """Every struck-out video seen in the read, with the evidence file, its sha256, the pattern and the read date."""
    sha, ref = hashlib.sha256(evidence.read_bytes()).hexdigest(), evidence_ref(evidence)
    seen: dict[str, dict] = {}
    for rows in (result.get("raw") or {}).values():
        for r in rows:
            seen.setdefault(r["id"], r)
    out = []
    for vid_id in result.get("exclude") or []:
        r = seen.get(vid_id, {})
        out.append({"id": vid_id, "title": r.get("title", ""), "channel": r.get("channel", ""), "subs": r.get("subs"),
                    "evidence": ref, "sha256": sha, "pattern": result.get("pattern"),
                    "readAt": str(result.get("readAt", ""))[:10]})
    return out


def dump_scores(doc: dict, path: pathlib.Path) -> None:
    """scores.json keeps its 1-space layout; write a temporary file beside it, then swap."""
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
        os.replace(tmp, path)
    finally:
        with contextlib.suppress(FileNotFoundError):
            tmp.unlink()


def write_scores(result: dict, topic: str, path: pathlib.Path = SCORES_PATH, now: dt.datetime | None = None,
                 evidence: pathlib.Path | None = None) -> dict:
    """Put each component whose coverage is complete on the row: wave, advisory apiGap, lane check.

    A component with incomplete coverage is skipped and its existing scorecard field left untouched (a bounded rival
    page never becomes a green lane; a bounded wave page never becomes a wave count). Nothing complete: nothing written.
    An older read never replaces a newer one; an API lane check is refused when another source checked the same day or
    later, and an API green never replaces another source's red (a person confirms that by hand).
    The browser `gap` and score.gap are never touched. Returns the row with `_written` / `_skipped` / `_bigStrikes`."""
    if not result.get("complete"):
        raise ValueError("incomplete result; scorecard not written")
    if result.get("topic") != topic:
        raise ValueError("saved evidence topic missing or mismatched; explicit migration required")
    if evidence is None or not evidence.is_file():
        raise ValueError("write needs the saved evidence file (--out or --rescore) for the strike-out record")
    config = validate_config(result.get("topicResearch"))
    if (result.get("phrases") != config["phrases"] or result.get("pattern") != config["pattern"]
            or result.get("gapPhrase") != config["gapPhrase"]
            or sorted(set(result.get("exclude") or [])) != config["exclude"]):
        # J6870: strike-outs must be exactly the reviewed ones; an unreviewed --exclude can never flip a lane.
        raise ValueError("evidence differs from reviewed configuration")
    try:
        on_disk = json.loads(evidence.read_text())
    except (OSError, ValueError):
        on_disk = None
    if on_disk != json.loads(json.dumps(result)):
        # J6870: the hashed file must be this result, never an older file it was rescored from.
        raise ValueError("evidence file does not hold this result; save it with a new --out first")
    cov = coverage_of(result)
    if not any(c["complete"] for c in cov.values()):
        raise ValueError("coverage incomplete; scorecard not written")
    doc = json.loads(path.read_text())
    row = next((r for r in doc["items"] if r.get("id") == topic), None)
    if row is None:
        raise KeyError(f"{topic} not in {path.name}")
    check_reviewed(config, row)
    w, g, rv = result["wave"], result["gap"], result["rivals"]
    written, skipped = [], {k: c["notes"] for k, c in cov.items() if not c["complete"]}

    def newer(field: str, at: str) -> bool:
        held = dt_or_none((row.get(field) or {}).get("at"))
        if held and held > dt.date.fromisoformat(at):
            skipped[field] = [f"row holds a newer read ({held}) than this one ({at})"]
            return True
        return False

    if cov["wave"]["complete"] and not newer("wave", w["at"]):
        row["wave"] = {k: w[k] for k in ("at", "days", "hits", "views", "small", "langUnknown", "subsUnknown")} | {"source": w["source"]}
        written.append("wave")
    if cov["gap"]["complete"] and not newer("apiGap", g["at"]):
        flagged = [f"{r['rank']}:{'/'.join(r['weak'])}" for r in result["videos"]["gap"] if r["weak"]]
        row["apiGap"] = {"phrase": g["phrase"], "weak": g["weak"], "at": g["at"],
                         "basis": f"YouTube Data API relevance top {g['of']} (topic_wave.py): {', '.join(flagged) or 'none weak'}."}
        written.append("apiGap")
    if cov["rivals"]["complete"]:
        at = dt.date.fromisoformat(rv["at"])
        prior = row.get("laneChecks") or []
        later = [c for c in prior if (dt_or_none(c.get("at")) or dt.date.min) > at
                 or (c.get("source") != "topic_wave" and dt_or_none(c.get("at")) == at)]
        lane_now = lane(rv["busyRealPerDay"], rv["bigChannel"], doc.get("rules") or {})
        others = sorted((c for c in prior if c.get("source") != "topic_wave" and dt_or_none(c.get("at"))),
                        key=lambda c: dt_or_none(c.get("at")))
        dated = sorted((c for c in prior if dt_or_none(c.get("at"))), key=lambda c: dt_or_none(c.get("at")))
        latest = dated[-1] if dated else {}
        until = dt_or_none(latest.get("bigChannelUntil"))
        air_day = dt_or_none(row.get("air"))
        if air_day and air_day < at:   # J6838: a lane check after the film aired decides nothing
            skipped["laneChecks"] = [f"the film aired on {air_day}; no lane check after air"]
        elif later:
            skipped["laneChecks"] = [f"a lane check dated {later[0].get('at')} ({later[0].get('source', 'unknown source')}) "
                                     "is the same day or later; older API read refused"]
        elif lane_now == "green" and others and others[-1].get("lane") == "red":
            skipped["laneChecks"] = [f"API green would replace a red from {others[-1].get('source', 'another source')} "
                                     f"({others[-1].get('at')}); a person must confirm by hand"]
        elif (lane_now in ("green", "amber") and latest.get("lane") == "red" and until and until >= at
              and dt_or_none(latest.get("at")) < at):
            # J6838: a big-channel red still running is never lifted by a newer read; a person confirms.
            skipped["laneChecks"] = [f"API {lane_now} would replace a red from {latest.get('at')} whose big channel "
                                     f"counts until {until}; a person must confirm by hand"]
        else:
            check = {"at": rv["at"], "busyRealPerDay": rv["busyRealPerDay"], "bigChannel": rv["bigChannel"],
                     "lane": lane_now,
                     "basis": f"YouTube Data API (topic_wave.py): {rv['count']} English longs 4 min+ from 1k+ channels in 7 days"
                              + (f"; a 100k+ channel posted, counts until {rv['bigChannelUntil']}" if rv["bigChannel"] else "") + "."}
            if rv.get("bigChannelUntil"):
                check["bigChannelUntil"] = rv["bigChannelUntil"]
            air = market_track.parse_iso_utc(str(row.get("air") or "")[:10] + "T00:00:00Z") if row.get("air") else None
            if air:
                check["daysBefore"] = (air.date() - at).days
            checks = [c for c in prior if c.get("at") != rv["at"] or c.get("source") != "topic_wave"]
            checks.append(check | {"source": "topic_wave"})
            row["laneChecks"] = sorted(checks, key=lambda c: str(c.get("at") or ""))
            written.append("laneChecks")
    strikes = strike_outs(result, evidence)
    if written:
        ref = evidence_ref(evidence)
        kept = [s for s in row.get("strikeOuts") or [] if s.get("evidence") != ref]
        if kept or strikes:
            row["strikeOuts"] = kept + strikes
        else:
            row.pop("strikeOuts", None)   # J6870: no empty strikeOuts list
        doc["updatedAt"] = (now or market_track.utc_now()).date().isoformat()
        dump_scores(doc, path)
    big = [s for s in strikes if (s.get("subs") or 0) >= BIG_SUBS]
    return {**row, "_written": written, "_skipped": skipped, "_bigStrikes": big}


def unmatched_in_window(result: dict) -> list[dict]:
    """Wave/rival rows inside their window and 4 min+ that the title pattern missed, for a person to check."""
    out, seen = [], set()
    for name, days in (("wave", WAVE_DAYS), ("rivals", RIVAL_DAYS)):
        for r in (result.get("raw") or {}).get(name) or []:
            if (not r.get("onTopic") and r["id"] not in seen and r.get("ageDays") is not None
                    and 0 <= r["ageDays"] <= days and (r.get("seconds") or 0) >= LONG_MIN_S):
                seen.add(r["id"])
                out.append(r)
    return out


def markdown(result: dict, topic: str) -> str:
    if not result.get("complete"):
        return f"# {topic}: not read\n\n{result.get('stopped', '')}\n"
    w, rv, g = result["wave"], result["rivals"], result["gap"]
    lines = [f"# {topic}: topic research {w['at']} (YouTube Data API)", "",
             f"- Observed wave: {w['hits']} videos 4 min+ with 30k+ views in 90 days, {w['views']:,} views, {w['small']} from channels under 25k"
             f" (language unset on {w['langUnknown']}, subscribers hidden on {w['subsUnknown']}).",
             f"- Observed rivals: {rv['count']} English longs from 1k+ channels in 7 days = {rv['busyRealPerDay']}/day; 100k+ channel: {'yes' if rv['bigChannel'] else 'no'}.",
             f"- Gap: {g['weak']} of {g['of']} beatable for '{g['phrase']}' (API relevance, not browser page one).", ""]
    cov = coverage_of(result)
    lines += ["Coverage: " + ", ".join(f"{k} {'complete' if c['complete'] else 'INCOMPLETE (not written)'}" for k, c in cov.items()), ""]
    lines += [f"- {n}" for n in result.get("notes") or []]
    unmatched = unmatched_in_window(result)
    lines += ["", "## in-window videos the pattern did not match (check for misses)", ""]
    lines += [f"- {r['id']} | {r['title'].replace('|', '/')} | {r['channel'].replace('|', '/')} | {r['views']} views"
              for r in unmatched] or ["- none"]
    for name, rows in result["videos"].items():   # raw rows stay in the JSON only
        lines += ["", f"## {name} (strike off-topic ones with --exclude ID)", "", "| id | title | channel | subs | views | min | age d | lang | flags |", "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            t = r["title"].replace("|", "/")
            lines.append(f"| {r['id']} | {t} | {r['channel'].replace('|', '/')} | {r['subs'] if r['subs'] is not None else '?'} | {r['views']} | {r['seconds'] // 60} | {r['ageDays']} | {r['lang']} | {'/'.join(r.get('weak') or [])} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--topic", help="scorecard row id, e.g. WW2:024")
    ap.add_argument("--phrase", action="append", default=[], help="explicit exploratory search phrase (repeat); default: reviewed configuration")
    ap.add_argument("--pattern", help="explicit title regex for an exploratory read; writes require reviewed configuration")
    ap.add_argument("--gap-phrase", help="title question for the page-one gap; default: first phrase")
    ap.add_argument("--exclude", action="append", default=[], help="video id struck out as off-topic (repeat)")
    ap.add_argument("--write", action="store_true", help="write wave, advisory apiGap and a lane check to scores.json")
    ap.add_argument("--scores", type=pathlib.Path, default=SCORES_PATH)
    ap.add_argument("--out", type=pathlib.Path, help="write the full JSON result here (and a .md beside it)")
    ap.add_argument("--pages", type=int, choices=range(1, 6), default=1, help="maximum pages per wave/rival query (1-5); whole plan must fit quota")
    ap.add_argument("--quota", action="store_true", help="print units used today and stop")
    ap.add_argument("--rescore", type=pathlib.Path, help="re-apply --pattern/--exclude to a saved --out JSON (no quota)")
    ap.add_argument("--config", type=pathlib.Path, help="topic-id to reviewed topicResearch configuration")
    ap.add_argument("--migrate-legacy", metavar="REVIEW", help="review reference for binding a legacy read to --topic; requires --rescore and new --out")
    a = ap.parse_args(argv)
    if a.write and not a.out:   # J6838: a write without saved evidence would spend units and save nothing
        ap.error("--write needs a new --out, so the hashed evidence is this result")
    if a.out and (a.out.exists() or a.out.with_suffix(".md").exists()):
        ap.error("--out evidence already exists; choose a new path")
    ledger = QuotaLedger()
    if a.quota:
        print(json.dumps({"day": quota_day(), "used": ledger.used(), "cap": ledger.cap}))
        return 0
    if not a.topic:
        ap.error("--topic is required")
    row = next((r for r in json.loads(a.scores.read_text())["items"] if r.get("id") == a.topic), None)
    if row is None:   # J6838: refused before any API call
        ap.error(f"unknown topic {a.topic}: not a row in {a.scores.name}")
    configs = json.loads(a.config.read_text()) if a.config else None
    if configs is not None and (not isinstance(configs, dict) or a.topic not in configs):
        ap.error(f"--config has no entry for {a.topic}")
    try:
        # J6870: a config from the row or --config must name the row's own phrase and carry its review before any
        # API call; only an explicit --phrase + --pattern read (never written) may go without one.
        try:
            base = load_config(row, configs)
            check_reviewed(base, row)
        except ValueError:
            base = None
            if a.write or a.migrate_legacy or not (a.phrase and a.pattern):
                raise
        config = base or validate_config({"phrases": a.phrase, "pattern": a.pattern,
                                          "gapPhrase": a.gap_phrase or a.phrase[0], "exclude": a.exclude})
        if a.phrase or a.pattern or a.gap_phrase:
            overridden = validate_config({**config, "phrases": a.phrase or config["phrases"],
                "pattern": a.pattern or config["pattern"], "gapPhrase": a.gap_phrase or config["gapPhrase"]})
            if a.write and overridden != config:
                raise ValueError("write overrides require updating the reviewed configuration first")
            config = overridden
        reviewed = base is not None and config == base
        if a.write and set(a.exclude) - set(config["exclude"]):
            raise ValueError("write refuses --exclude not in the reviewed configuration: "
                             + ", ".join(sorted(set(a.exclude) - set(config["exclude"]))))
        config = {**config, "exclude": sorted(set(config["exclude"]) | set(a.exclude))}
        if a.migrate_legacy and (not a.rescore or not a.out or a.write):
            raise ValueError("legacy migration requires --rescore, new --out, and no --write")
        if a.rescore:
            saved = json.loads(a.rescore.read_text())
            if a.migrate_legacy:
                result = migrate_evidence(saved, a.rescore, a.topic, config, a.migrate_legacy)
            else:
                if saved.get("topic") != a.topic:
                    raise ValueError("saved evidence topic missing or mismatched; use explicit legacy migration")
                result = bind_evidence(rescore(saved, config["pattern"], set(config["exclude"])), a.topic,
                                       base if reviewed else config)
        else:
            client = Client(ledger)
            client.max_search_pages = a.pages
            result = bind_evidence(run(client, ledger, config["phrases"], config["pattern"],
                                   config["gapPhrase"], set(config["exclude"])), a.topic, base if reviewed else config)
        if not reviewed:
            result.pop("topicResearch", None)  # exploratory reads cannot become operational writes
    except (ValueError, re.error) as e:
        ap.error(str(e))
    md = markdown(result, a.topic)
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        a.out.with_suffix(".md").write_text(md)
    print(md)
    if a.write:
        if not result.get("complete"):
            print("not written: incomplete read", file=sys.stderr)
            return 3
        try:
            row = write_scores(result, a.topic, a.scores, evidence=a.out)
        except ValueError as e:
            print(f"not written: {e}", file=sys.stderr)
            return 4
        print(f"wrote {', '.join(row['_written']) or 'nothing'} for {a.topic} to {a.scores}")
        for s in row["_bigStrikes"]:
            print(f"struck out from a 100k+ channel: {s['id']} {s['channel']} ({s['subs']:,} subs) '{s['title']}'")
        for k, why in row["_skipped"].items():
            print(f"skipped {k} (coverage incomplete): {'; '.join(why)}", file=sys.stderr)
    return 0 if result.get("complete") else 3


if __name__ == "__main__":
    raise SystemExit(main())
