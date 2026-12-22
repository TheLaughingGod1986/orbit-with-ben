#!/usr/bin/env python3
"""Fixture tests for topic_wave.py (no network, no quota)."""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import topic_wave as tw  # noqa: E402

NOW = dt.datetime(2026, 12, 22, 20, 0, tzinfo=dt.timezone.utc)


def vid(i, title, days, secs, views, ch, lang="en"):
    pub = (NOW - dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    sn = {"title": title, "publishedAt": pub, "channelId": ch, "channelTitle": ch}
    if lang:
        sn["defaultAudioLanguage"] = lang
    return {"id": i, "snippet": sn, "contentDetails": {"duration": f"PT{secs // 60}M{secs % 60}S"},
            "statistics": {"viewCount": str(views)}}


VIDEOS = {
    "w1": vid("w1", "P-39 Airacobra: the engine behind the pilot", 20, 900, 500_000, "small"),
    "w2": vid("w2", "Why the Soviets loved the P-39", 60, 1200, 40_000, "big"),
    "w3": vid("w3", "P-39 short clip", 10, 59, 900_000, "small"),          # Short: not a wave hit
    "w4": vid("w4", "P-39 old hit", 120, 900, 900_000, "small"),            # outside 90 days
    "w5": vid("w5", "Airacobra deep dive", 30, 240, 30_000, "hidden", None),  # exactly 4 min, lang unknown, subs hidden
    "w6": vid("w6", "Spitfire story", 30, 900, 90_000, "small"),            # off topic
    "w7": vid("w7", "P-39 en español", 30, 900, 90_000, "small", "es"),     # not English
    "r1": vid("r1", "P-39 cockpit tour", 2, 600, 1000, "mid"),
    "r2": vid("r2", "P-39 explained", 3, 600, 1000, "big"),
    "r3": vid("r3", "P-39 tiny channel", 1, 600, 1000, "tiny"),             # under 1k subs
    "g1": vid("g1", "P-39 Airacobra documentary", 2000, 1800, 2_000_000, "big"),  # old
    "g2": vid("g2", "Bell P-39 history", 100, 1800, 200_000, "big"),        # strong
    "g3": vid("g3", "Some other plane", 100, 1800, 200_000, "big"),         # off topic
}
CHANNELS = {"small": 5_000, "big": 500_000, "mid": 20_000, "tiny": 400, "hidden": None}


class FakeClient:
    def __init__(self, ledger):
        self.ledger, self.calls = ledger, []

    def search(self, q, order, n, after=None, duration="any"):
        self.ledger.consume("search.list", 100)
        self.calls.append((order, duration))
        return {"viewCount": ["w1", "w2", "w3", "w4", "w5", "w6", "w7"], "date": ["r1", "r2", "r3"],
                "relevance": ["g1", "g2", "g3"]}[order]

    def videos_by_ids(self, ids):
        self.ledger.consume("videos.list", 1)
        return [VIDEOS[i] for i in ids if i in VIDEOS]

    def channels_by_ids(self, ids):
        self.ledger.consume("channels.list", 1)
        out = []
        for c in dict.fromkeys(ids):
            s = CHANNELS[c]
            out.append({"id": c, "statistics": {"hiddenSubscriberCount": True} if s is None else {"subscriberCount": str(s)}})
        return out


class TopicWaveTest(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.ledger = tw.QuotaLedger(self.tmp / "q.json", now=NOW)

    def test_wave_rivals_gap(self):
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39 airacobra"], r"p-?39|airacobra", now=NOW)
        self.assertTrue(r["complete"])
        self.assertEqual([v["id"] for v in r["videos"]["wave"]], ["w1", "w2", "w5"])
        self.assertEqual(r["wave"]["hits"], 3)
        self.assertEqual(r["wave"]["views"], 570_000)
        self.assertEqual(r["wave"]["small"], 1)          # hidden subs never count as small
        self.assertEqual(r["wave"]["langUnknown"], 1)
        self.assertEqual(r["rivals"]["count"], 2)
        self.assertTrue(r["rivals"]["bigChannel"])
        self.assertEqual(r["rivals"]["bigChannelUntil"], "2026-12-26")
        self.assertEqual(r["gap"]["weak"], 2)            # g1 old, g3 off topic; g2 strong
        self.assertEqual(r["quotaUsedToday"], 502)

    def test_exclude_strikes_video(self):
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], r"p-?39|airacobra", exclude={"w1", "g2"}, now=NOW)
        self.assertEqual(r["wave"]["hits"], 2)
        self.assertEqual(r["gap"]["weak"], 3)

    def test_rescore_offline(self):
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], r"p-?39|airacobra", now=NOW)
        used = self.ledger.used()
        r2 = tw.rescore(json.loads(json.dumps(r)), r"airacobra", {"w5"})
        self.assertEqual([v["id"] for v in r2["videos"]["wave"]], ["w1"])
        self.assertEqual(r2["gap"]["weak"], 3)          # g2 'Bell P-39 history' now off topic
        self.assertEqual(self.ledger.used(), used)

    def test_plan_too_big_reads_nothing(self):
        ledger = tw.QuotaLedger(self.tmp / "q.json", cap=500, now=NOW)
        c = FakeClient(ledger)
        r = tw.run(c, ledger, ["a", "b"], "a", now=NOW)
        self.assertFalse(r["complete"])
        self.assertEqual(c.calls, [])
        self.assertEqual(ledger.used(), 0)

    def test_cap_mid_run_stops_and_refuses_write(self):
        ledger = tw.QuotaLedger(self.tmp / "q.json", now=NOW)
        ledger.consume("search.list", 100)
        for _ in range(26):
            ledger.consume("search.list", 100)
        self.assertEqual(ledger.used(), 2700)
        c = FakeClient(ledger)
        orig = tw.plan_cost
        tw.plan_cost = lambda *a: 0   # force a start, then hit the cap mid-run
        try:
            r = tw.run(c, ledger, ["p-39"], "p-?39", now=NOW)
        finally:
            tw.plan_cost = orig
        self.assertFalse(r["complete"])
        self.assertLessEqual(ledger.used(), tw.DAILY_CAP)
        with self.assertRaises(ValueError):
            tw.write_scores(r, "WW2:024", self.tmp / "none.json")

    def test_cap_never_above_3000_and_search_only_listed_endpoints(self):
        self.assertEqual(tw.QuotaLedger(self.tmp / "x.json", cap=9999).cap, 3000)
        with self.assertRaises(tw.QuotaExhausted):
            self.ledger.consume("playlistItems.insert", 50)

    def test_quota_day_is_pacific(self):
        self.assertEqual(tw.quota_day(dt.datetime(2026, 12, 23, 5, 0, tzinfo=dt.timezone.utc)), "2026-12-22")

    def test_write_scores(self):
        scores = self.tmp / "scores.json"
        scores.write_text(json.dumps({"rules": {"busyPass": 3, "busyNear": 6}, "items": [
            {"id": "WW2:024", "air": "2026-12-24", "score": {"at": "x"}, "laneChecks": [{"at": "2026-12-01", "lane": "green"}],
             "other": 1}, {"id": "WW2:025"}]}))
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], r"p-?39|airacobra", now=NOW)
        tw.write_scores(r, "WW2:024", scores, now=NOW)
        tw.write_scores(r, "WW2:024", scores, now=NOW)   # same-day rerun replaces, not duplicates
        row = json.loads(scores.read_text())["items"][0]
        self.assertEqual(row["other"], 1)
        self.assertEqual(row["wave"]["hits"], 3)
        self.assertEqual(row["score"]["gap"]["weak"], 2)
        self.assertEqual(row["score"]["at"], "x")
        self.assertEqual(len(row["laneChecks"]), 2)
        self.assertEqual(row["laneChecks"][-1]["lane"], "red")   # 100k+ channel
        self.assertEqual(row["laneChecks"][-1]["daysBefore"], 2)


if __name__ == "__main__":
    unittest.main()
