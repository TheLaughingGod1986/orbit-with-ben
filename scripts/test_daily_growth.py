#!/usr/bin/env python3
"""Tests for scripts/daily_growth.py: the December figures, late watch hours, missing mornings and deleted films."""
from __future__ import annotations

import pathlib
import sys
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


if __name__ == "__main__":
    unittest.main()
