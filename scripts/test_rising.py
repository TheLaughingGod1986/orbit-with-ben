#!/usr/bin/env python3
"""Tests for scripts/rising.py (J6935): real December snapshots, gaps, new/private films, Shorts, and --post."""
from __future__ import annotations

import contextlib
import io
import json
import pathlib
import re
import sys
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import rising  # noqa: E402

WW2_SNAPS = ROOT / "channels" / "ww2" / "05_Analytics" / "snapshots"
OWB_SNAPS = ROOT / "05_Analytics" / "owb" / "snapshots"

# Real December WW2 film IDs from channels/ww2/05_Analytics/snapshots/2026-12-*.json
HIGGINS = "FY9D-R2ORPo"
STUKA = "YR4Hbvg5-iw"
MOSQUITO = "9YeKm3e2xto"
DAMBUSTERS = "-wX7mzNM4DY"
B29 = "RqYjADxvJy8"
ST_NAZAIRE = "aW1cF9DPcY8"
TORPEDOES = "54sAav3iMQw"
ATLANTIC = "qfc6EBStOfo"
MULBERRY = "ek9F61FVYqY"


def make_snap(date: str, videos: list[dict], *, taken_at: str | None = None) -> dict:
    return {
        "date": date,
        "takenAt": taken_at or f"{date}T06:40:00Z",
        "videos": videos,
    }


def make_video(
    vid: str,
    title: str,
    views,
    *,
    published_at: str = "2026-12-01T17:00:00Z",
    fmt: str = "long",
    privacy: str = "public",
) -> dict:
    return {
        "id": vid,
        "title": title,
        "publishedAt": published_at,
        "format": fmt,
        "privacy": privacy,
        "views": views,
    }


class RealDecemberSnapshotsTest(unittest.TestCase):
    def _ww2_december(self, up_to: str) -> list[dict]:
        snaps = rising.load_snapshots(WW2_SNAPS, up_to=up_to)
        return [s for s in snaps if s["date"].startswith("2026-12-")]

    def test_fires_for_higgins_stuka_mosquito_on_20_december_and_never_others(self):
        res_20 = rising.analyse(self._ww2_december("2026-12-20"))
        self.assertEqual(res_20["latest_date"], "2026-12-20")
        started_20 = {ev["id"] for ev in res_20["latest_events"] if ev["kind"] == "start"}
        self.assertEqual(started_20, {HIGGINS, STUKA, MOSQUITO})
        rising_20 = {r["id"] for r in res_20["rising"]}
        self.assertEqual(rising_20, {HIGGINS, STUKA, MOSQUITO})

        # Through 23 December: never fires for Dambusters, B-29, St Nazaire, Torpedoes, Atlantic or Mulberry.
        res_23 = rising.analyse(self._ww2_december("2026-12-23"))
        ever_fired = {ev["id"] for ev in res_23["events"] if ev["kind"] == "start"}
        self.assertEqual(ever_fired, {HIGGINS, STUKA, MOSQUITO})
        never_expected = {DAMBUSTERS, B29, ST_NAZAIRE, TORPEDOES, ATLANTIC, MULBERRY}
        self.assertTrue(never_expected.issubset(set(res_23["videos"])), "all six non-rising films must be present")
        self.assertTrue(never_expected.isdisjoint(ever_fired))

        # Higgins stays rising after one morning under 10 (22 Dec: +1), and ends on the second (23 Dec: +1).
        res_22 = rising.analyse(self._ww2_december("2026-12-22"))
        self.assertIn(HIGGINS, {r["id"] for r in res_22["rising"]})
        self.assertNotIn(HIGGINS, {r["id"] for r in res_23["rising"]})
        ended_23 = [ev for ev in res_23["latest_events"] if ev["kind"] == "end"]
        self.assertEqual([ev["id"] for ev in ended_23], [HIGGINS])
        self.assertEqual({r["id"] for r in res_23["rising"]}, {STUKA, MOSQUITO})

    def test_real_october_gap_uses_per_day_average_and_says_so(self):
        # OWB has a real missing morning on 2026-10-14 (2026-10-13 -> 2026-10-15).
        # Saturn's Rings went public 2026-10-11T17:00:31Z: too new on Oct 13 (+69 at 1.5d),
        # then +125 across the 2-day gap to Oct 15 (62.5/day at 3.5d).
        snaps = rising.load_snapshots(OWB_SNAPS, up_to="2026-10-15")
        res = rising.analyse(snaps)
        starts = [ev for ev in res["events"] if ev["kind"] == "start"]
        self.assertEqual([ev["id"] for ev in starts], ["55AEQwvs36g"])
        ev = starts[0]
        self.assertEqual(ev["date"], "2026-10-15")
        self.assertTrue(ev["gap"])
        self.assertEqual(ev["days"], 2)
        self.assertAlmostEqual(ev["per_day"], 62.5)
        line = rising.format_event_line("Orbit With Ben", ev)
        self.assertIn("62.5", line)
        self.assertIn("2-day gap", line)
        self.assertIn("1 missing morning", line)
        self.assertNotIn("55AEQwvs36g", line)


class PureRulesEdgeCasesTest(unittest.TestCase):
    def test_missing_snapshot_day_is_unknown_never_zero(self):
        # Missing Dec 19 between 100 and 105 must NOT look like 105 - 0 = +105.
        snaps = [
            make_snap("2026-12-18", [make_video("vid00000001", "Calm Film", 100)]),
            make_snap("2026-12-20", [make_video("vid00000001", "Calm Film", 105)]),
        ]
        res = rising.analyse(snaps)
        self.assertEqual(res["rising"], [])
        self.assertEqual(res["events"], [])

        # Missing Dec 19 between 100 and 150: +50 over 2 days = 25/day average -> fires and says so.
        snaps_burst = [
            make_snap("2026-12-18", [make_video("vid00000002", "Gap Burst Film", 100)]),
            make_snap("2026-12-20", [make_video("vid00000002", "Gap Burst Film", 150)]),
        ]
        res_burst = rising.analyse(snaps_burst)
        self.assertEqual([r["id"] for r in res_burst["rising"]], ["vid00000002"])
        ev = res_burst["latest_events"][0]
        self.assertTrue(ev["gap"])
        self.assertEqual(ev["days"], 2)
        self.assertAlmostEqual(ev["per_day"], 25.0)
        self.assertIn("2-day gap", rising.format_event_line("Test Channel", ev))
        self.assertIn("missing morning", rising.format_rising_line(res_burst["rising"][0]))

    def test_null_views_count_is_unknown_never_zero_and_keeps_rising_alive(self):
        snaps = [
            make_snap("2026-12-18", [make_video("vid00000003", "Null Count Film", 100)]),
            make_snap("2026-12-19", [make_video("vid00000003", "Null Count Film", None)]),
            make_snap("2026-12-20", [make_video("vid00000003", "Null Count Film", 108)]),
        ]
        self.assertEqual(rising.analyse(snaps)["events"], [])

        # If a film is already rising and today's count is None, it stays rising (not treated as 0).
        snaps_mid = [
            make_snap("2026-12-18", [make_video("vid00000004", "Still Rising Film", 10)]),
            make_snap("2026-12-19", [make_video("vid00000004", "Still Rising Film", 40)]),
            make_snap("2026-12-20", [make_video("vid00000004", "Still Rising Film", None)]),
        ]
        res = rising.analyse(snaps_mid)
        self.assertEqual([r["id"] for r in res["rising"]], ["vid00000004"])
        self.assertTrue(res["rising"][0]["missing_today"])
        self.assertIn("missing", rising.format_rising_line(res["rising"][0]))

    def test_new_film_out_two_days_or_less_never_fires(self):
        # Published Dec 18 at 06:40Z -> at Dec 20 06:40Z it is exactly 2.0 days old (not MORE than two days).
        snaps = [
            make_snap("2026-12-19", [make_video("vidNEW00001", "Brand New Film", 5, published_at="2026-12-18T06:40:00Z")]),
            make_snap("2026-12-20", [make_video("vidNEW00001", "Brand New Film", 85, published_at="2026-12-18T06:40:00Z")]),
        ]
        self.assertEqual(rising.analyse(snaps)["events"], [])

        # Published Dec 18 at 06:00Z -> at Dec 20 06:40Z it is 2.03 days old (> 2 days) -> fires at +20.
        snaps_old_enough = [
            make_snap("2026-12-19", [make_video("vidNEW00002", "Just Old Enough", 5, published_at="2026-12-18T06:00:00Z")]),
            make_snap("2026-12-20", [make_video("vidNEW00002", "Just Old Enough", 25, published_at="2026-12-18T06:00:00Z")]),
        ]
        res = rising.analyse(snaps_old_enough)
        self.assertEqual([ev["id"] for ev in res["events"]], ["vidNEW00002"])

    def test_private_videos_and_shorts_are_ignored(self):
        snaps = [
            make_snap("2026-12-18", [
                make_video("vidPRIV0001", "Private Draft", 5, privacy="private"),
                make_video("vidPRIV0002", "Going Public Tomorrow", 0, privacy="private"),
                make_video("vidSHRT0001", "Viral Short", 10, fmt="short"),
            ]),
            make_snap("2026-12-19", [
                make_video("vidPRIV0001", "Private Draft", 65, privacy="private"),
                make_video("vidPRIV0002", "Going Public Tomorrow", 45, privacy="public"),
                make_video("vidSHRT0001", "Viral Short", 950, fmt="short"),
            ]),
        ]
        res = rising.analyse(snaps)
        self.assertEqual(res["rising"], [])
        self.assertEqual(res["events"], [])

        # A rising long that is later made private is no longer reported as rising.
        snaps_takedown = [
            make_snap("2026-12-18", [make_video("vidPRIV0003", "Pulled Film", 10)]),
            make_snap("2026-12-19", [make_video("vidPRIV0003", "Pulled Film", 50)]),
            make_snap("2026-12-20", [make_video("vidPRIV0003", "Pulled Film", 50, privacy="private")]),
        ]
        self.assertEqual(rising.analyse(snaps_takedown)["rising"], [])

    def test_stay_rising_resets_low_streak_and_allows_second_rise(self):
        counts = [
            ("2026-12-10", 10),
            ("2026-12-11", 35),   # +25 -> START #1
            ("2026-12-12", 40),   # +5  (low 1 -> still rising)
            ("2026-12-13", 50),   # +10 (resets low streak -> still rising)
            ("2026-12-14", 59),   # +9  (low 1 -> still rising)
            ("2026-12-15", 68),   # +9  (low 2 -> END #1)
            ("2026-12-16", 70),   # +2  (not rising)
            ("2026-12-17", 95),   # +25 -> START #2
        ]
        snaps = [make_snap(d, [make_video("vidWAVE0001", "Two Waves Film", v)]) for d, v in counts]
        res = rising.analyse(snaps)
        summary = [(ev["kind"], ev["date"], ev["rise_start"]) for ev in res["events"]]
        self.assertEqual(summary, [
            ("start", "2026-12-11", "2026-12-11"),
            ("end", "2026-12-15", "2026-12-11"),
            ("start", "2026-12-17", "2026-12-17"),
        ])
        self.assertEqual([r["id"] for r in res["rising"]], ["vidWAVE0001"])


class PostAndCliTest(unittest.TestCase):
    def test_post_emits_one_plain_line_per_start_and_end_without_ids_and_dedupes(self):
        posted_bodies: list[str] = []
        snaps_all = [s for s in rising.load_snapshots(WW2_SNAPS, up_to="2026-12-23") if s["date"].startswith("2026-12-")]

        with tempfile.TemporaryDirectory() as tmp:
            state_path = pathlib.Path(tmp) / "rising_state.json"

            # 20 Dec: three starts posted once, plain words, no IDs in first line (or any line).
            res_20 = [("ww2", "Field Order History", rising.analyse([s for s in snaps_all if s["date"] <= "2026-12-20"]))]
            lines_20 = rising.post_updates(res_20, state_path=state_path, poster=posted_bodies.append)
            self.assertEqual(len(lines_20), 3)
            self.assertEqual(len(posted_bodies), 1)
            body_lines = posted_bodies[0].strip().splitlines()
            self.assertEqual(len(body_lines), 3)
            for line in body_lines:
                for forbidden in (HIGGINS, STUKA, MOSQUITO, "J6935", "ww2", "UC"):
                    self.assertNotIn(forbidden, line)
            self.assertIsNone(re.search(r"\b(?:WW2|OWB|HOS):\d{3}\b", body_lines[0]))

            # Re-running on 20 Dec posts nothing (deduped by state).
            self.assertEqual(rising.post_updates(res_20, state_path=state_path, poster=posted_bodies.append), [])
            self.assertEqual(len(posted_bodies), 1)

            # 21 Dec: all three still rising, no transition -> posts nothing.
            res_21 = [("ww2", "Field Order History", rising.analyse([s for s in snaps_all if s["date"] <= "2026-12-21"]))]
            self.assertEqual(rising.post_updates(res_21, state_path=state_path, poster=posted_bodies.append), [])
            self.assertEqual(len(posted_bodies), 1)

            # 23 Dec: Higgins ends -> exactly one end line posted, plain words, no IDs.
            res_23 = [("ww2", "Field Order History", rising.analyse(snaps_all))]
            lines_23 = rising.post_updates(res_23, state_path=state_path, poster=posted_bodies.append)
            self.assertEqual(len(lines_23), 1)
            self.assertEqual(len(posted_bodies), 2)
            self.assertIn("Higgins Boat", lines_23[0])
            self.assertIn("Rise ended", lines_23[0])
            self.assertIn("300 or more showings a day", lines_23[0])   # when a title test may be considered (rule 57)
            self.assertNotIn(HIGGINS, lines_23[0])

            # Re-running on 23 Dec posts nothing.
            self.assertEqual(rising.post_updates(res_23, state_path=state_path, poster=posted_bodies.append), [])
            self.assertEqual(len(posted_bodies), 2)

    def test_failed_post_does_not_mark_events_as_posted(self):
        snaps_20 = [s for s in rising.load_snapshots(WW2_SNAPS, up_to="2026-12-20") if s["date"].startswith("2026-12-")]
        res_20 = [("ww2", "Field Order History", rising.analyse(snaps_20))]
        with tempfile.TemporaryDirectory() as tmp:
            state_path = pathlib.Path(tmp) / "rising_state.json"
            with self.assertRaises(RuntimeError):
                rising.post_updates(res_20, state_path=state_path, poster=mock.Mock(side_effect=RuntimeError("offline")))
            self.assertFalse(state_path.exists())

    def test_cli_all_and_is_rising_make_no_network_calls(self):
        buf = io.StringIO()
        with mock.patch("urllib.request.urlopen", side_effect=AssertionError("network")), contextlib.redirect_stdout(buf):
            rc = rising.main(["--all", "--as-of", "2026-12-20"])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn("Higgins Boat", out)
        self.assertIn("De Havilland Mosquito", out)
        self.assertIn("The Dive Bomber Built to Pull Out", out)

        with mock.patch("urllib.request.urlopen", side_effect=AssertionError("network")):
            self.assertEqual(rising.main(["--channel", "ww2", "--as-of", "2026-12-20", "--is-rising"]), 0)
            self.assertEqual(rising.main(["--channel", "ww2", "--as-of", "2026-12-19", "--is-rising"]), 1)


if __name__ == "__main__":
    unittest.main()
