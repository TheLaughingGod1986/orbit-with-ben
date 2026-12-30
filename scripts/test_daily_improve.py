#!/usr/bin/env python3
"""Tests for scripts/daily_improve.py: what counts as working, what is left alone, and one change at a time."""
from __future__ import annotations

import contextlib
import datetime as dt
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import daily_improve as di  # noqa: E402

NOW = dt.datetime(2026, 12, 30, 9, tzinfo=dt.timezone.utc)
SLUG = next(iter(di.channels.slugs()))


def item(n, state="next", **kw):
    return {"id": f"I{n:03d}", "channel": SLUG, "state": state, "what": f"change {n}", "why": "w", "measure": "m", **kw}


class DailyImproveTest(unittest.TestCase):
    def test_judge_orders_the_work_and_ignores_thin_numbers(self):
        weak = {"clicks": {"shown": 5306, "ctr": 1.8}, "watching": {"small": False, "m1": 56, "m10": 37}}
        self.assertEqual(di.judge(weak), {"good": [], "fix": ["clicks 1.8%", "56% still there at 1:00", "37% still there at 10:00"]})
        good = {"clicks": {"shown": 1744, "ctr": 2}, "watching": {"small": False, "m1": 79, "m10": 56}}
        self.assertEqual(di.judge(good)["fix"], [])
        thin = {"clicks": {"shown": 118, "ctr": 0}, "watching": {"small": True, "m1": 10, "m10": None}}
        self.assertEqual(di.judge(thin), {"good": [], "fix": []})
        self.assertEqual(di.judge({}), {"good": [], "fix": []})

    def test_clicks_takes_the_reading_with_most_showings(self):
        with tempfile.TemporaryDirectory() as d:
            folder = pathlib.Path(d)
            (folder / "launch").mkdir()
            (folder / "studio_read.json").write_text(json.dumps({"videos": {"a": {"windows": {
                "48h": {"impressions": 105, "ctr": 0}, "7d": {"impressions": 1744, "ctr": 2}, "x": {"impressions": None, "ctr": None}}}}}))
            (folder / "launch/a.json").write_text(json.dumps({"readings": [{"hours": 6, "impressions": 950, "ctr": 2.6}]}))
            self.assertEqual(di.clicks(folder, "a"), {"shown": 1744, "ctr": 2})
            self.assertIsNone(di.clicks(folder, "b"))

    def test_today_waits_for_dates_frozen_films_and_the_change_being_made(self):
        items = [item(1, film="hot"), item(2, **{"from": "2026-12-31"}), item(3, film="cold")]
        self.assertEqual(di.today(items, "2026-12-30", {"hot": "rising"})["id"], "I003")
        items[0]["agreed"] = True
        self.assertEqual(di.today(items, "2026-12-30", {"hot": "test running"})["id"], "I001")
        self.assertEqual(di.today(items + [item(4, "doing")], "2026-12-30", {})["id"], "I001")
        self.assertIsNone(di.today(items[1:] + [item(4, "doing")], "2026-12-31", {}))

    def test_list_round_trip_one_at_a_time_and_a_result_needs_its_number(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "list.json"

            def run(*a):
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    return di.main(list(a), path=path, now=NOW)

            for what in ("one", "two"):
                self.assertEqual(run("add", "--channel", SLUG, "--what", what, "--why", "w", "--measure", "m"), 0)
            self.assertEqual(run("set", "I001", "doing", "--job", "J1"), 0)
            self.assertEqual(run("set", "I002", "doing"), 2)
            self.assertEqual(run("set", "I001", "done", "--read", "2027-01-23"), 0)
            self.assertEqual(run("set", "I001", "kept"), 2)
            self.assertEqual(run("set", "I001", "kept", "--note", "9 in 400"), 0)
            self.assertEqual(run("set", "I009", "done"), 2)
            first = di.load_list(path)["items"][0]
            self.assertEqual((first["state"], first["job"], [x["state"] for x in first["log"]]), ("kept", "J1", ["doing", "done", "kept"]))

    def test_report_says_what_is_due_and_what_is_next(self):
        rows = [{"id": "a", "title": "Film A", "views": 12, "week": 3, "good": [], "fix": [], "leave": "rising"},
                {"id": "b", "title": "Film B", "views": 5, "week": 0, "good": [], "fix": [], "leave": ""}]
        data = {"items": [item(1, "done", read="2026-12-30"), item(2, "done", read="2027-01-05"), item(3), item(4, **{"from": "2027-01-02"})]}
        with mock.patch.object(di, "films", return_value=("2026-12-30", rows)):
            text = di.render(SLUG, NOW, data)
        self.assertIn("| Film A | 12 | +3 | too few showings and viewers to say | - | rising |", text)
        self.assertNotIn("Film B", text)
        self.assertIn("1 more gained nothing this week", text)
        self.assertIn("Changes due a reading:\n- I001", text)
        self.assertNotIn("- I002", text)
        self.assertIn("Today's change:\n- I003 change 3. Why: w", text)
        self.assertIn("- I004 change 4 (from 2027-01-02)", text)
        self.assertIn("2 waiting for their reading", text)

    def test_a_guess_is_written_once_before_release_and_read_at_day_14(self):
        snaps = {d: {"videos": [{"id": "v1", "privacy": "public", "publishedAt": "2026-12-10T17:00:00Z", "views": n}]}
                 for d, n in (("2026-12-23", 90), ("2026-12-24", 120), ("2026-12-30", 400))}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(di.daily_growth, "load", return_value=(snaps, [], [])), \
                mock.patch.object(di, "clicks", return_value={"shown": 900, "ctr": 1.5}), \
                mock.patch.object(di.scorecard, "watching", return_value={"m1": 60}), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            files = {"path": pathlib.Path(d) / "i.json", "guess_path": pathlib.Path(d) / "g.json", "now": NOW}
            words = ["--title", "T", "--why", "w", "--views", "60", "--low", "40", "--high", "100", "--clicks", "2", "--first", "70"]
            self.assertEqual(di.main(["guess", "--channel", SLUG, "--video", "v2", *words], **files), 0)
            self.assertEqual(di.main(["guess", "--channel", SLUG, "--video", "v2", *words], **files), 2)
            self.assertEqual(di.main(["guess", "--channel", SLUG, "--video", "v1", *words], **files), 2)
            guess = di.load_list(files["guess_path"])["items"][0]
            self.assertIn("Not out yet", di.guess_lines(SLUG, [guess], NOW)[0])
            line = di.guess_lines(SLUG, [{**guess, "video": "v1"}], NOW)[0]
            self.assertIn("DUE: it got 120, so the guess was too low. Clicks 1.5% against 2%. At 1:00 60% against 70%.", line)
            self.assertEqual(di.main(["learned", "G001", "--note", "n"], **files), 0)
            self.assertEqual(di.guess_lines(SLUG, di.load_list(files["guess_path"])["items"], NOW), [])

    def test_only_new_full_length_hits_on_smaller_channels_are_listed(self):
        def hit(vid, **kw):
            return {"video_id": vid, "niche": SLUG, "format": "long", "channel_subscribers": 900, "multiple": 4.0, **kw}
        with tempfile.TemporaryDirectory() as d:
            folder = pathlib.Path(d)
            self.assertEqual(di.breakouts(SLUG, folder), ("", []))
            (folder / "2026-12-29.json").write_text(json.dumps({"breakouts": [hit("old")]}))
            (folder / "2026-12-30.json").write_text(json.dumps({"breakouts": [
                hit("old"), hit("new"), hit("short", format="short"), hit("big", channel_subscribers=600_000), hit("else", niche="other")]}))
            day, new = di.breakouts(SLUG, folder)
        self.assertEqual((day, [b["video_id"] for b in new]), ("2026-12-30", ["new"]))

    def test_the_real_list_is_sound(self):
        items = di.load_list()["items"]
        self.assertEqual(len({i["id"] for i in items}), len(items))
        for i in items:
            self.assertIn(i["state"], di.STATES)
            self.assertIn(i["channel"], list(di.channels.slugs()))
            self.assertTrue(i["what"] and i["why"] and i["measure"])
        for slug in di.channels.slugs():
            self.assertLessEqual(sum(i["state"] == "doing" and i["channel"] == slug and not i.get("agreed") for i in items), 1)


if __name__ == "__main__":
    unittest.main()
