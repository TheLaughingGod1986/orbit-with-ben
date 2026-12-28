#!/usr/bin/env python3
"""Tests for scripts/daily_growth.py: the December figures, late watch hours, missing mornings and deleted films."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import daily_growth as dg  # noqa: E402


def snap(subs=3, **views):
    return {"totals": {"subscribers": subs}, "videos": [{"id": i, "title": f"Film {i}", "views": n} for i, n in views.items()]}


class DailyGrowthTest(unittest.TestCase):
    def test_real_december_week(self):
        snaps, rows, _ = dg.load(dg.channels.analytics_dir("ww2"))
        week = {k: v for k, v in snaps.items() if "2026-12-19" <= k <= "2026-12-26"}
        got = {r["day"]: r for r in dg.report(week, rows, 7)}
        self.assertEqual([got[f"2026-12-{d}"]["views"] for d in range(19, 26)], [158, 405, 228, 70, 31, 13, 7])
        self.assertEqual(got["2026-12-20"]["subs"], 1)
        self.assertAlmostEqual(got["2026-12-20"]["hours"], 91.8, delta=2)

    def test_late_hours_say_so_and_are_never_zero(self):
        text = dg.render("X", {"2026-12-01": snap(a=1), "2026-12-02": snap(a=4)}, {}, {})
        self.assertIn("| Tue 1 Dec | +3 | 0 | not in yet | Film a |", text)
        self.assertNotIn("Watch hours so far", text)

    def test_missing_morning_is_not_a_zero(self):
        snaps = {"2026-12-01": snap(a=1), "2026-12-03": snap(a=9)}
        self.assertEqual([r["views"] for r in dg.report(snaps, {}, 7)], [None, None])
        self.assertIn("missing count", dg.render("X", snaps, {}, {}))

    def test_new_comments_name_the_film_and_a_missing_morning_says_nothing(self):
        one, two = snap(a=1, b=1), snap(a=1, b=1, new=1)
        for s, counts in ((one, (1, 0)), (two, (3, 0, 1))):
            for v, n in zip(s["videos"], counts):
                v["comments"] = n
        self.assertEqual(dg.new_comments({"2026-12-01": one, "2026-12-02": two}), [("Film a", 2), ("Film new", 1)])
        self.assertIn("2 on Film a; 1 on Film new", dg.render("X", {"2026-12-01": one, "2026-12-02": two}, {}, {}))
        self.assertIn("morning before: none.", dg.render("X", {"2026-12-01": one, "2026-12-02": one}, {}, {}))
        self.assertIsNone(dg.new_comments({"2026-12-01": one, "2026-12-03": two}))
        self.assertNotIn("New comments", dg.render("X", {"2026-12-01": one, "2026-12-03": two}, {}, {}))

    def test_deleted_film_is_not_lost_viewers_and_a_correction_shows(self):
        snaps = {"2026-12-01": snap(a=10, gone=50), "2026-12-02": snap(a=9, new=2)}
        row = dg.report(snaps, {}, 1)[0]
        self.assertEqual(row["views"], 1)
        self.assertEqual(row["top"], [("Film new", 2)])

    def test_goal_line_and_no_data(self):
        board = {"targets": [{"name": "Subscribers", "current": 3, "target": 500}]}
        self.assertIn("Goal, subscribers: 3 of 500.", dg.render("X", {"2026-12-01": snap(a=1)}, {}, board))
        self.assertEqual(dg.render("X", {}, {}, {}), "X: no daily counts found.")

    def test_youtubes_own_qualifying_hours_sit_beside_our_estimate(self):
        board = {"qualifying": {"hours": 81, "readAt": "2026-12-25T08:21:19Z"}}
        self.assertIn("own count towards the watch-hour goal: 81, read Fri 25 Dec.", dg.render("X", {"2026-12-01": snap(a=1)}, {}, board))
        self.assertNotIn("own count", dg.render("X", {"2026-12-01": snap(a=1)}, {}, {}))
        self.assertGreaterEqual(dg.load(dg.channels.analytics_dir("ww2"))[2]["qualifying"]["hours"], 81)

    def hours(self, through, **minutes):
        s = snap(a=100, b=10, new=5)
        s["analytics"] = {"through": through, "lifetime": {i: {"views": 9, "minutes": m} for i, m in minutes.items()}}
        return s

    def test_live_puts_watch_hours_and_the_hours_gained_beside_the_views(self):
        snaps = {"2026-12-26": self.hours("2026-12-24", a=600, b=36), "2026-12-27": self.hours("2026-12-25", a=900, b=30)}
        now = {"a": {"title": "Film a", "views": 130}, "b": {"title": "Film b", "views": 9}, "new": {"title": "Film new", "views": 50}}
        board = {"qualifying": {"hours": 81, "readAt": "2026-12-25T08:21:19Z"}, "targets": [{"name": "Watch hours", "target": 3000}]}
        reads = dg.readings(pathlib.Path("/nowhere"), snaps)
        text = dg.live("X", snaps, now, board, reads)
        self.assertIn("Views: 190 (+75 since the count of 2026-12-27 at 06:40 UTC).", text)
        self.assertIn("Watch hours: 15.5 (+4.9).", text)
        self.assertIn("| Hours gained, Fri 25 Dec |", text)               # the hours name their own day, never the views' one
        self.assertIn("| Film new | 50 | +45 | not in yet | not in yet |", text)   # too new for YouTube's hours, never 0
        self.assertIn("| Film a | 130 | +30 | 15.0 | +5.0 |", text)
        self.assertIn("| Film b | 10 | 0 | 0.5 | -0.1 |", text)           # a lagging feed takes no views away; a correction shows
        self.assertIn("goal: 81 of 3,000, read Fri 25 Dec.", text)
        at = dg.dt.datetime(2026, 12, 27, 19, 5, tzinfo=dg.dt.timezone.utc)
        text = dg.live("X", snaps, now, {}, reads + [dg.studio_reading(at, {"new": 4.0})])
        self.assertIn("| Film new | 50 | +45 | 4.0 | +4.0* |", text)
        self.assertIn("* since launch, to Sun 27 Dec, 19:05 UTC.", text)
        self.assertEqual(dg.live("X", {}, now, {}), "X: no daily counts found.")

    def test_daily_studio_reads_give_the_gain_between_them(self):
        with tempfile.TemporaryDirectory() as d:
            films = lambda n: {"a": {"watchHours": n, "views": 1}, "b": {"watchHours": None, "views": None}}  # noqa: E731
            (pathlib.Path(d) / "film_hours.json").write_text(json.dumps({"channelId": "UC", "reads": [
                {"readAt": "2026-12-28T06:50:00Z", "films": films(16)}, {"readAt": "2026-12-29T06:50:00Z", "films": films(18.5)},
                {"readAt": "2026-12-29T09:00:00Z", "films": films(19)}]}))
            got = dg.hours_gained(dg.readings(pathlib.Path(d), {"2026-12-28": self.hours("2026-12-26", a=900, b=30)}))
        self.assertEqual(got["a"]["gained"], 3)        # against the read a day before, not the one two hours before
        self.assertEqual((got["a"]["since"], got["a"]["to"]), ("Mon 28 Dec, 06:50 UTC", "Tue 29 Dec, 09:00 UTC"))
        self.assertEqual(got["b"]["hours"], 0.5)       # hidden in Studio: YouTube's own figure stands

    def test_a_year_end_day_is_still_one_day(self):
        self.assertEqual(dg._span("Thu 31 Dec", "Fri 1 Jan"), "Fri 1 Jan")
        self.assertEqual(dg._span("Thu 24 Dec", "Sun 27 Dec"), "after Thu 24 Dec, to Sun 27 Dec")


if __name__ == "__main__":
    unittest.main()
