#!/usr/bin/env python3
"""Tests for channel_balance.py: python3 scripts/test_channel_balance.py"""
import datetime as dt
import json
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import channel_balance as cb  # noqa: E402

T = dt.date(2026, 10, 9)


def f(i, air, done):
    return dict(id=i, title="", air=air, complete=done)


class OneAMonth(unittest.TestCase):
    def test_one_finished_long_a_month_is_enough(self):       # Ben, 23 Dec 2026
        self.assertEqual(cb.TARGET, 1)
        one = [f(m, f"2026-{m}-05", True) for m in ("10", "11", "12")]
        extra = one + [f("x", "2026-11-19", False)]            # a second film that month is never a shortfall
        self.assertIn("Both channels have 1 complete", cb.priority(one, extra, T)["why"])

    def test_a_resting_channel_owes_no_unplanned_film(self):   # Ben, 30 Dec 2026
        one = [f(m, f"2026-{m}-05", True) for m in ("10", "11", "12")]
        first, second = cb.channels.slugs()[:2]
        by = {first: one[:1], second: one[:2]}
        self.assertEqual(cb.priority_all(by, T)["first"], first)
        r = cb.priority_all(by, T, rest={first})
        self.assertEqual((r["first"], r["channels"][first]["2026-11"]["short"]), (second, 0))
        planned = {first: one[:1] + [f("x", "2026-11-19", False)], second: one[:2]}   # a film already planned is still finished
        self.assertEqual(cb.priority_all(planned, T, rest={first})["channels"][first]["2026-11"]["short"], 1)
        with tempfile.TemporaryDirectory() as d:
            wip = Path(d) / "WIP.json"
            self.assertEqual(cb.resting(T, wip), set())
            wip.write_text(json.dumps({"resting": {cb.channels.get(first)["label"]: {"until": "2026-10-10"}}}))
            self.assertEqual((cb.resting(T, wip), cb.resting(dt.date(2026, 10, 10), wip)), ({first}, set()))

    def test_a_month_with_none_is_short(self):
        one = [f(m, f"2026-{m}-05", True) for m in ("10", "11", "12")]
        r = cb.priority(one, one[:2], T)
        self.assertEqual((r["first"], r["channels"]["hos"]["2026-12"]["short"]), ("hos", 1))


class Balance(unittest.TestCase):
    """The arithmetic, at the old target of four, where a month can be part done."""
    def setUp(self):
        p = mock.patch.object(cb, "TARGET", 4)
        p.start()
        self.addCleanup(p.stop)

    def test_a_channel_with_its_four_done_yields_to_the_other(self):
        owb = [f(str(i), f"2026-11-0{i}", True) for i in range(1, 5)] + [f("9", "2026-12-06", True)] * 4
        hos = [f("a", "2026-11-05", True), f("b", "2026-11-12", False)] + [f("z", "2026-12-03", True)] * 4
        r = cb.priority(owb, hos, T)
        self.assertEqual(r["first"], "hos")
        self.assertIn("History of Science has 1 of 4 complete for 2026-11", r["why"])

    def test_the_earlier_short_month_wins_then_the_bigger_gap(self):
        owb = [f("1", "2026-11-01", False)] + [f(str(i), f"2026-11-1{i}", True) for i in range(3)]
        hos = [f("a", "2026-11-05", False), f("b", "2026-11-12", False)] + [f("c", "2026-11-19", True)] * 2
        self.assertEqual(cb.priority(owb, hos, T)["first"], "hos")  # same month: HOS is 2 short, OWB 1

    def test_a_month_with_too_few_films_planned_is_short(self):
        owb = [f(str(i), f"2026-11-0{i}", True) for i in range(1, 5)] + [f("9", "2026-12-06", True)]
        hos = [f(str(i), f"2026-11-0{i}", True) for i in range(1, 5)] + [f("z", f"2026-12-0{i}", True) for i in range(1, 5)]
        r = cb.priority(owb, hos, T)
        self.assertEqual(r["first"], "owb")
        self.assertEqual(r["channels"]["owb"]["2026-12"]["unplanned"], 3)

    def test_this_months_aired_films_missing_from_the_records_dont_count_as_short(self):
        owb = [f("21", "2026-10-11", True)] + [f(str(i), f"2026-11-0{i}", False) for i in range(1, 5)]
        hos = [f("5", "2026-10-29", True)] + [f(str(i), f"2026-11-0{i}", True) for i in range(1, 5)]
        r = cb.priority(owb, hos, T)
        self.assertEqual(r["channels"]["hos"]["2026-10"]["short"], 0)
        self.assertEqual(r["first"], "owb")

    def test_all_done(self):
        fs = [f(str(i), f"2026-{m}-0{i}", True) for m in ("10", "11", "12") for i in range(1, 5)]
        self.assertIn("Both channels", cb.priority(fs, fs, T)["why"])


if __name__ == "__main__":
    unittest.main()
