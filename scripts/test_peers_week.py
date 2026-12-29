#!/usr/bin/env python3
"""Tests for the weekly comparison with similar channels, and for the subscriber counts it needs."""
import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import market_track as mt  # noqa: E402
import peers_week as pw  # noqa: E402
from test_market_track import _FakeYouTubeClient, _pl_item, _video_item  # noqa: E402


def row(day, vid, cid, out, views):
    return {"date": day, "video_id": vid, "channel_id": cid, "published_at": out + "T17:00:00Z", "seconds": 900, "views": views}


WATCH = {"peer_groups": [{"channel": "x", "chosen_at": "2027-01-01", "rule": "same age.",
                          "channels": [{"id": "UCa", "title": "Alpha", "created": "2026-11-01"}]}]}


class CompareTests(unittest.TestCase):
    def test_views_gained_count_old_and_new_films_and_leave_out_what_is_unknown(self):
        rows = [row("2027-01-01", "old", "UCa", "2026-12-01", 100), row("2027-01-08", "old", "UCa", "2026-12-01", 150),
                row("2027-01-08", "new", "UCa", "2027-01-03", 40),            # out this week: all its views count
                row("2027-01-08", "gap", "UCa", "2026-12-20", 900),           # no count at the start: left out
                row("2027-01-01", "lost", "UCa", "2026-12-21", 5), row("2027-01-08", "lost", "UCa", "2026-12-21", None),
                row("2027-01-08", "ancient", "UCa", "2026-10-01", 9999)]      # past the 60 days
        got = pw.compare(rows, {("UCa", "2027-01-01"): 10, ("UCa", "2027-01-08"): 14}, "UCa", "2027-01-01", "2027-01-08")
        self.assertEqual((got["films"], got["views"], got["missing"], got["subs"], got["subs_gained"]), (1, 90, 2, 14, 4))
        self.assertEqual((got["usual"], got["settled"]), (525, 2))            # 150 and 900; the new one is too young

    def test_a_missing_subscriber_count_is_never_a_zero(self):
        rows = [row("2027-01-01", "a", "UCa", "2026-12-01", 1), row("2027-01-08", "a", "UCa", "2026-12-01", 2)]
        got = pw.compare(rows, {("UCa", "2027-01-08"): 14}, "UCa", "2027-01-01", "2027-01-08")
        self.assertIsNone(got["subs_gained"])
        self.assertIsNone(pw.compare(rows, {}, "UCz", "2027-01-01", "2027-01-08")["views"])

    def test_the_week_is_seven_days_or_the_oldest_count_there_is(self):
        self.assertEqual(pw.pick_days({"2027-01-01", "2027-01-04", "2027-01-08"}, None, 7), ("2027-01-01", "2027-01-08"))
        self.assertEqual(pw.pick_days({"2027-01-06", "2027-01-08"}, None, 7), ("2027-01-06", "2027-01-08"))
        self.assertEqual(pw.pick_days({"2027-01-01", "2027-01-04", "2027-01-08"}, "2027-01-05", 3), ("2027-01-01", "2027-01-04"))
        with self.assertRaises(SystemExit):
            pw.pick_days({"2027-01-08"}, None, 7)

    def test_the_report_places_us_and_says_when_the_stretch_is_short(self):
        rows = [row(d, "a", "UCa", "2026-12-01", v) for d, v in (("2027-01-06", 0), ("2027-01-08", 500))]
        rows += [row(d, "u", "us", "2026-12-01", v) for d, v in (("2027-01-06", 0), ("2027-01-08", 30))]
        text = pw.report(WATCH, rows, {("us", "2027-01-08"): 7}, "x", "Ours", "2026-12-01")
        self.assertIn("| 1 | Alpha | 9 | 0 | +500 (100% from one film) | 500 |", text)
        self.assertIn("| 2 | **Ours** | 5 | 0 | +30 |", text)
        self.assertIn("We were number 2 of 2", text)
        self.assertIn("Only 2 days are on file so far, not 7.", text)
        self.assertIn(pw.WAIT, text)

    def test_our_own_private_films_and_shorts_are_not_counted(self):
        v = {"id": "a", "privacy": "public", "seconds": 900, "publishedAt": "2026-12-01T17:00:00Z", "views": 3}
        rows, subs = pw.our_rows({"2027-01-01": {"totals": {"subscribers": 7}, "videos": [
            v, {**v, "id": "b", "privacy": "private"}, {**v, "id": "c", "seconds": 58}]}})
        self.assertEqual([r["video_id"] for r in rows], ["a"])
        self.assertEqual(subs, {("us", "2027-01-01"): 7})


class DailyTotalsTests(unittest.TestCase):
    def test_the_daily_job_counts_the_similar_channels_and_saves_subscribers(self):
        now = dt.datetime(2027, 1, 2, 6, 40, tzinfo=dt.timezone.utc)
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            (root / "w.json").write_text(json.dumps({"channels": [{"id": "UCb", "title": "Beta", "niche": "ww2"}], **WATCH}))
            quota = mt.QuotaGuard(state_path=root / "quota.json", today="2027-01-02")
            pub = "2026-12-30T17:00:00Z"
            yt = _FakeYouTubeClient(quota, {"UUa": [[_pl_item("v1", pub)]]}, {"v1": _video_item("v1", "UCa", pub, views="12")})
            for _ in range(2):  # a second run the same morning must not double the rows
                mt.run_daily(watchlist_path=root / "w.json", market_dir=root, client=yt, now=now, quota_guard=quota)
            self.assertEqual(pw.load_totals(root / "daily_channels"), {("UCa", "2027-01-02"): 2500, ("UCb", "2027-01-02"): 2500})
            self.assertEqual(len((root / "daily_channels" / "2027-01.csv").read_text().splitlines()), 3)
            self.assertEqual([r["views"] for r in mt.load_daily_view_rows(root / "daily_views")], [12])

    def test_the_real_list_has_a_rule_and_ids(self):
        for group in json.loads(mt.WATCHLIST_PATH.read_text(encoding="utf-8"))["peer_groups"]:
            self.assertTrue(group["rule"] and group["chosen_at"])
            self.assertTrue(all(c["id"].startswith("UC") and c["created"] for c in group["channels"]))


if __name__ == "__main__":
    unittest.main()
