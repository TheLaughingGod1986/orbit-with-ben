#!/usr/bin/env python3
"""scorecard.py: the topic score grades search, competition and busy out of 6 and checks itself against launches."""
import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import scorecard  # noqa: E402

R = scorecard.RULES


class Watching(unittest.TestCase):
    """The morning curve beside each live film (Ben, 28 Dec 2026)."""

    def read(self, views, relative=lambda i: 0.2 if 48 <= i <= 52 else 0.6, seconds=1200):
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp) / "channels/x/05_Analytics/snapshots"
            folder.mkdir(parents=True)
            curve = [{"at": i / 100, "watching": 1 - i / 200, "relative": relative(i)} for i in range(1, 101)]
            (folder / "2026-12-27.json").write_text(json.dumps({"date": "2026-12-27", "analytics": {"retention": {"v": curve}},
                                                                "videos": [{"id": "v", "seconds": seconds, "views": views}]}))
            (folder / "2026-12-28.json").write_text(json.dumps({"date": "2026-12-28", "analytics": None, "videos": []}))
            return scorecard.watching(pathlib.Path(tmp), "x", "v"), scorecard.watching(pathlib.Path(tmp), "x", "other")

    def test_shares_and_the_weakest_stretch_come_from_the_newest_curve(self):
        got, other = self.read(200)
        self.assertEqual((got["m1"], got["m10"], got["at"]), (98, 75, "2026-12-27"))
        self.assertEqual(got["low"], {"at": 600, "behind": 80})
        self.assertIsNone(other)

    def test_the_opening_and_the_outro_are_not_called_the_weakest_stretch(self):
        got, _ = self.read(200, lambda i: 0.1 if i < 5 or i > 92 else 0.4 if 30 <= i <= 34 else 0.7)
        self.assertEqual(got["low"], {"at": 384, "behind": 60})

    def test_a_small_sample_names_no_weak_stretch(self):
        got, _ = self.read(40)
        self.assertTrue(got["small"])
        self.assertIsNone(got["low"])


class Gates(unittest.TestCase):
    def test_points(self):
        self.assertEqual(scorecard.gates({"searchMonthly": 20000, "competition": 45, "busyPerDay": 3}, R),
                         {"search": 2, "competition": 2, "busy": 2})
        self.assertEqual(scorecard.gates({"searchMonthly": 6000, "competition": 53, "busyPerDay": 5}, R),
                         {"search": 1, "competition": 1, "busy": 1})
        self.assertEqual(scorecard.gates({"searchMonthly": 4000, "competition": 60, "busyPerDay": 7}, R),
                         {"search": 0, "competition": 0, "busy": 0})

    def test_unmeasured_search_scores_zero_and_unknown_stays_unknown(self):
        self.assertEqual(scorecard.gates({"searchMonthly": None, "belowFloor": True, "competition": 30, "busyPerDay": 1}, R)["search"], 0)
        self.assertIsNone(scorecard.gates({"competition": 30, "busyPerDay": 1}, R)["search"])

    def test_busy_counts_real_competitors_when_the_read_has_them(self):
        # 2 Dec 2026: 10 uploads a day, but only 1 a day from channels with 1,000+ subscribers.
        g = scorecard.gates({"searchMonthly": 20000, "competition": 40, "busyPerDay": 10, "busyRealPerDay": 1}, R)
        self.assertEqual(g["busy"], 2)
        self.assertEqual(scorecard.gates({"searchMonthly": 20000, "competition": 40, "busyPerDay": 10}, R)["busy"], 0)
        big = {"searchMonthly": 20000, "competition": 40, "busyPerDay": 10, "busyRealPerDay": 1, "bigChannel": True}
        self.assertEqual(scorecard.gates(big, R)["busy"], 0)

    def test_big_channel_makes_busy_zero(self):
        self.assertEqual(scorecard.gates({"searchMonthly": 20000, "competition": 40, "busyPerDay": 1, "bigChannel": True}, R)["busy"], 0)

    def test_lane_check_replaces_busy(self):
        score = {"searchMonthly": 20000, "competition": 40, "busyPerDay": 1}
        self.assertEqual(scorecard.gates(score, R, {"busyPerDay": 9})["busy"], 0)

    def test_verdict(self):
        self.assertEqual(scorecard.verdict({"search": 2, "competition": 2, "busy": 2}, R), (6, "pass"))
        self.assertEqual(scorecard.verdict({"search": 2, "competition": 1, "busy": 2}, R), (5, "amber"))
        self.assertEqual(scorecard.verdict({"search": 2, "competition": 2, "busy": 0}, R), (4, "fail"))
        self.assertEqual(scorecard.verdict({"search": None, "competition": 2, "busy": 2}, R), (None, "unscored"))

    def test_audience(self):
        self.assertEqual(scorecard.audience("US 40%, GB 12%"), ("english", ["US", "GB"]))
        self.assertEqual(scorecard.audience("PK 15%, BR 13%, VN 12%")[0], "other")
        self.assertEqual(scorecard.audience(""), ("unknown", []))
        self.assertEqual(scorecard.audience("none")[0], "unknown")

    def test_a_non_english_audience_fails_a_full_score(self):
        item = {"id": "X", "channel": "abc", "score": {"searchMonthly": 200000, "competition": 40, "busyPerDay": 1,
                                                       "topMarkets": "DE 30%, IN 20%, KE 10%"}}
        g = scorecard.grade(item, R, {}, dt.date(2026, 11, 30))
        self.assertEqual((g["total"], g["verdict"], g["audience"]), (6, "fail", "other"))

    def test_us_volume_passes_the_audience_check_when_other_countries_lead(self):
        # Ben, 7 Dec: the US alone counts; Stuka 51,680 a month, DE/PH/PL on top, 3,975 from the US
        self.assertEqual(scorecard.audience("DE 25%, PH 17%, PL 8%", 3975)[0], "english")
        self.assertEqual(scorecard.audience("IN 30%, VN 20%, LK 10%", None)[0], "other")
        self.assertEqual(scorecard.audience("IN 30%, VN 20%, LK 10%", 1200)[0], "other")
        item = {"id": "X", "channel": "abc", "score": {"searchMonthly": 51680, "competition": 46, "busyPerDay": 1,
                                                       "topMarkets": "DE 25%, PH 17%, PL 8%", "usMonthly": 3975}}
        g = scorecard.grade(item, R, {}, dt.date(2026, 12, 7))
        self.assertEqual((g["total"], g["verdict"], g["audience"]), (6, "pass", "english"))

    def test_prediction(self):
        self.assertEqual(scorecard.prediction("pass", "strong"), "as predicted")
        self.assertEqual(scorecard.prediction("pass", "middling"), "worse than predicted")
        self.assertEqual(scorecard.prediction("amber", "strong"), "as predicted")
        self.assertEqual(scorecard.prediction("fail", "flat"), "as predicted")
        self.assertEqual(scorecard.prediction("fail", "strong"), "better than predicted")
        self.assertIsNone(scorecard.prediction("pass", None))


class StudioReads(unittest.TestCase):
    def test_every_registered_channel_has_a_read_path(self):
        import channels
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            reads = scorecard.studio_reads(root)
            self.assertEqual(set(reads), set(channels.slugs()), "channels come from the registry")
            for slug, rel in reads.items():
                self.assertEqual(rel, f"05_Analytics/{slug}/studio_read.json")
            (root / "channels/ww2/05_Analytics").mkdir(parents=True)
            (root / "channels/ww2/05_Analytics/studio_read.json").write_text("{}")
            self.assertEqual(scorecard.studio_reads(root)["ww2"], "channels/ww2/05_Analytics/studio_read.json")

    def test_the_repo_reads_cover_every_published_long(self):
        tracker = json.loads((scorecard.ROOT / scorecard.TRACKER).read_text())
        import channels

        def read_file(slug, rel):
            """The channel's Studio read: in this checkout, or in the channel's own checkout once the channels are
            separate repos (the split layout, J2621). None when neither has it."""
            for base in (scorecard.ROOT, channels.checkout(slug)):
                if base and (pathlib.Path(base) / rel).exists():
                    return pathlib.Path(base) / rel
            return None
        files = {slug: read_file(slug, rel) for slug, rel in scorecard.studio_reads().items()}
        reads = {slug: json.loads(f.read_text()).get("videos", {}) for slug, f in files.items() if f}
        for ch in tracker.get("channels") or []:
            if ch.get("channel") not in ("owb", "hos") or not files.get(ch["channel"]):
                continue
            read_at = json.loads(files[ch["channel"]].read_text()).get("readAt", "")
            for v in ch.get("videos") or []:
                # only longs published two days before the read: a newer long has no 48-hour window yet, so the
                # tracker gaining a video never breaks this test before the next read
                if v.get("format") == "long" and (v.get("publishedAt") or "9") < (read_at[:10] or "0") and \
                        (dt.date.fromisoformat(read_at[:10]) - dt.date.fromisoformat(v["publishedAt"][:10])).days >= 2:
                    w = reads[ch["channel"]].get(v["id"], {}).get("windows", {}).get("48h", {})
                    self.assertIsInstance(w.get("impressions"), int, f"{ch['channel']} {v['id']} has no 48h read")

    def test_published_row_takes_the_studio_48h_read(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "05_Analytics/dashboard").mkdir(parents=True)
            (root / "05_Analytics/owb").mkdir(parents=True)
            (root / scorecard.TRACKER).write_text(json.dumps({"channels": [{"channel": "owb", "videos": [
                {"id": "o1", "format": "long", "title": "Venus", "publishedAt": "2026-10-25T18:00:00Z"}]}]}))
            (root / "05_Analytics/owb/studio_read.json").write_text(json.dumps({"videos": {"o1": {"windows": {
                "48h": {"startDate": "2026-10-25", "endDate": "2026-10-26", "impressions": 384, "ctr": 1.3, "views": 66}}}}}))
            row = scorecard.published(root)[0]
        self.assertEqual((row["impressions48h"], row["ctr48h"], row["views48h"]), (384, 1.3, 66))


class Build(unittest.TestCase):
    def test_build_joins_the_studio_read_and_calibrates(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "05_Analytics/scorecard").mkdir(parents=True)
            (root / "channels/ww2/05_Analytics").mkdir(parents=True)
            (root / scorecard.LEDGER).write_text(json.dumps({"updatedAt": "x", "items": [
                {"id": "WW2:001", "channel": "ww2", "film": "001", "title": "A", "air": "2026-11-22", "videoId": "vid1",
                 "score": {"searchMonthly": 20000, "competition": 45, "busyPerDay": 3}},
                {"id": "WW2:003", "channel": "ww2", "film": "003", "title": "B", "air": "2026-11-28", "videoId": "vid3",
                 "score": {"searchMonthly": 60000, "competition": 44, "busyPerDay": 9, "bigChannel": True},
                 "outcome": {"impressions48h": 40}},
                {"id": "WW2:015", "channel": "ww2", "film": "015", "title": "C", "air": "2026-12-29",
                 "score": {"searchMonthly": 21000, "competition": 40, "busyPerDay": 2}},
                {"id": "HOS:idea", "channel": "hos", "title": "D", "score": {"searchMonthly": 9000, "competition": 40, "busyPerDay": 1}},
            ]}))
            (root / "channels/ww2/05_Analytics/studio_read.json").write_text(json.dumps(
                {"videos": {"vid1": {"windows": {"48h": {"impressions": 1561, "ctr": 0.9}}}}}))
            data = scorecard.build(root, today=dt.date(2026, 11, 30))
        by = {i["id"]: i for i in data["items"]}
        self.assertEqual(by["WW2:001"]["outcome"]["impressions48h"], 1561)
        self.assertEqual(by["WW2:001"]["prediction"], "as predicted")
        self.assertEqual(by["WW2:003"]["verdict"], "fail")
        self.assertEqual(by["WW2:003"]["prediction"], "as predicted")
        self.assertEqual(by["WW2:015"]["stage"], "upcoming")
        self.assertEqual(by["HOS:idea"]["stage"], "idea")
        self.assertEqual(data["calibration"]["n"], 2)
        self.assertEqual(data["calibration"]["asPredicted"], 2)
        self.assertEqual(data["items"][-1]["id"], "HOS:idea", "ideas sort after dated films")

    def test_published_longs_carry_their_numbers_and_score(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "05_Analytics/scorecard").mkdir(parents=True)
            (root / "05_Analytics/dashboard").mkdir(parents=True)
            (root / "channels/ww2/05_Analytics").mkdir(parents=True)
            (root / scorecard.LEDGER).write_text(json.dumps({"items": [
                {"id": "WW2:001", "channel": "ww2", "air": "2026-11-22", "videoId": "w1",
                 "score": {"searchMonthly": 20000, "competition": 45, "busyPerDay": 3}}]}))
            (root / scorecard.TRACKER).write_text(json.dumps({"channels": [{"channel": "abc", "videos": [
                {"id": "a1", "format": "long", "title": "Long", "publishedAt": "2026-10-01T10:00:00Z", "views": 21, "d7": 6},
                {"id": "a2", "format": "short", "title": "Short", "publishedAt": "2026-10-02T10:00:00Z", "views": 900}]}]}))
            (root / scorecard.FILM_READS["ww2"]).write_text(json.dumps({"films": [
                {"id": "w1", "title": "Mulberry", "window": "48h", "startDate": "2026-11-22",
                 "metrics": {"views": 32}, "impressions": 1561, "ctr": 0.9}]}))
            data = scorecard.build(root, today=dt.date(2026, 11, 30))
        pub = {r["videoId"]: r for r in data["published"]}
        self.assertEqual(set(pub), {"a1", "w1"}, "longs only")
        self.assertEqual(pub["a1"]["views7d"], 6)
        self.assertEqual(pub["w1"]["impressions48h"], 1561)
        self.assertEqual(pub["w1"]["total"], 6)
        self.assertEqual(data["published"][0]["videoId"], "w1", "newest first")
        self.assertEqual(data["items"][0]["numbers"]["views48h"], 32)

    def test_estimate_needs_three_like_launches_then_gives_a_number(self):
        def it(i, verdict, impr=None, ch="abc", stage="out"):
            return {"id": i, "channel": ch, "verdict": verdict, "stage": stage, "outcome": {"impressions48h": impr}}
        two = [it("a", "pass", 1000), it("b", "pass", 1500)]
        new = it("n", "pass", stage="upcoming")
        scorecard.add_estimates(two + [new])
        self.assertIsNone(new["estimate"])
        self.assertIn("early guide: 1,000–1,500 impressions in 48 h (2 pass launches on this channel so far)", new["expect"])
        three = two + [it("c", "pass", 2000, ch="xyz")]
        new = it("n", "pass", stage="upcoming")
        scorecard.add_estimates(three + [new])
        self.assertIsNone(new["estimate"], "another channel's launch never counts (5 Dec 2026)")
        three = two + [it("c", "pass", 2000)]
        new = it("n", "pass", stage="upcoming")
        scorecard.add_estimates(three + [new])
        self.assertEqual((new["estimate"]["impressions48h"], new["estimate"]["n"], new["estimate"]["scope"]), (1500, 3, "this channel"))
        self.assertIn("about 1,500 impressions", new["expect"])
        four = three + [it("d", "pass", 1200)]
        scorecard.add_estimates(four)
        self.assertEqual(four[0]["estimateError"], round((1000 - 1500) / 1500 * 100), "an aired launch is checked against the others")

    def test_big_channel_long_that_ages_out_before_launch_does_not_count(self):
        item = {"id": "WW2:011", "channel": "ww2", "film": "011", "air": "2026-12-12",
                "score": {"searchMonthly": 12586, "competition": 44},
                "laneChecks": [{"at": "2026-12-06", "busyRealPerDay": 1.9, "bigChannel": True, "bigChannelUntil": "2026-12-09", "lane": "red"}]}
        g = scorecard.grade(item, scorecard.RULES, {}, dt.date(2026, 12, 6))
        self.assertEqual((g["points"]["busy"], g["verdict"], g["bigChannel"]), (2, "pass", False))
        item["air"] = "2026-12-08"
        g = scorecard.grade(item, scorecard.RULES, {}, dt.date(2026, 12, 6))
        self.assertEqual((g["points"]["busy"], g["verdict"]), (0, "fail"), "inside the window it still counts")

    def test_estimate_leaves_out_new_channel_trial_launches(self):
        def it(i, impr=None, stage="out"):
            return {"id": i, "channel": "ww2", "verdict": "pass", "stage": stage, "outcome": {"impressions48h": impr}}
        new = it("WW2:019", stage="upcoming")
        scorecard.add_estimates([it("WW2:001", 1561), it("WW2:005", 28), new])
        self.assertIsNone(new["estimate"])
        self.assertIn("early guide: about 28 impressions in 48 h (1 pass launch on this channel so far)", new["expect"])
        new = it("WW2:019", stage="upcoming")
        scorecard.add_estimates([it("WW2:002", 1044), new])
        self.assertIn("no pass launch on this channel has a 48-hour read", new["expect"])

    def test_board_dates_win_and_a_film_with_no_date_is_held(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "05_Analytics/scorecard").mkdir(parents=True)
            (root / scorecard.LEDGER).write_text(json.dumps({"items": [
                {"id": "WW2:015", "channel": "ww2", "film": "015", "air": "2026-12-29", "score": {"searchMonthly": 21000, "competition": 40, "busyPerDay": 2}},
                {"id": "WW2:017", "channel": "ww2", "film": "017", "air": "2026-12-08", "score": {"searchMonthly": 21000, "competition": 63, "busyPerDay": 5}},
                {"id": "HOS:x", "channel": "hos", "title": "An idea", "score": {"searchMonthly": 9000, "competition": 40, "busyPerDay": 1}}]}))
            data = scorecard.build(root, today=dt.date(2026, 11, 30), airs={"WW2:015": "2026-12-08", "WW2:017": ""})
        by = {i["id"]: i for i in data["items"]}
        self.assertEqual((by["WW2:015"]["air"], by["WW2:015"]["stage"]), ("2026-12-08", "upcoming"))
        self.assertEqual(by["WW2:017"]["stage"], "held")
        self.assertEqual(by["HOS:x"]["stage"], "idea")

    def test_a_live_scored_video_without_numbers_is_listed_as_pending(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "05_Analytics/scorecard").mkdir(parents=True)
            (root / scorecard.LEDGER).write_text(json.dumps({"items": [
                {"id": "WW2:003", "channel": "ww2", "film": "003", "title": "B-29", "air": "2026-11-28", "videoId": "b29",
                 "score": {"searchMonthly": 60000, "competition": 44, "busyPerDay": 9, "bigChannel": True}}]}))
            data = scorecard.build(root, today=dt.date(2026, 11, 30))
        row = [r for r in data["published"] if r["videoId"] == "b29"][0]
        self.assertEqual(row["pending"], "48-hour read due Mon 30 Nov")
        self.assertEqual(row["total"], 4)

    def test_missing_ledger_is_explicit(self):
        with tempfile.TemporaryDirectory() as d:
            data = scorecard.build(pathlib.Path(d))
        self.assertEqual(data["items"], [])
        self.assertIn("No scores", data["note"])

    def test_the_real_ledger_grades(self):
        data = scorecard.build()
        self.assertTrue(data["items"], "the ledger has items")
        self.assertTrue(all(i["verdict"] in ("pass", "amber", "fail", "unscored") for i in data["items"]))
        self.assertTrue(all("checkedAt" in i and "checkDue" in i for i in data["items"]))


class Freshness(unittest.TestCase):
    """Ben, 30 Nov: 'time stamp these and check them regularly, definitely before launch'."""
    def g(self, score_at, air, today, checks=None):
        item = {"id": "WW2:900", "channel": "ww2", "film": "900", "title": "T", "air": air,
                "score": {"at": score_at, "searchMonthly": 20000, "competition": 40, "busyPerDay": 1}}
        if checks:
            item["laneChecks"] = checks
        return scorecard.grade(item, R, {}, today)

    def test_dates_come_from_the_score_and_the_latest_lane_check(self):
        g = self.g("2026-11-20", "2026-12-20", dt.date(2026, 11, 30), [{"at": "2026-11-27", "busyPerDay": 2}])
        self.assertEqual((g["scoredAt"], g["checkedAt"], g["checkDue"]), ("2026-11-20", "2026-11-27", ""))

    def test_a_week_old_check_is_due_again(self):
        g = self.g("2026-11-20", "2026-12-20", dt.date(2026, 11, 30))
        self.assertTrue(g["checkDue"].startswith("Re-check due"), g["checkDue"])

    def test_the_last_two_days_before_air_need_a_fresh_check(self):
        self.assertEqual(self.g("2026-11-29", "2026-12-01", dt.date(2026, 11, 30))["checkDue"], "Pre-launch check due")
        self.assertEqual(self.g("2026-11-30", "2026-12-01", dt.date(2026, 11, 30))["checkDue"], "")

    def test_a_back_scored_film_is_history_not_schedule(self):
        item = {"id": "OWB:023", "channel": "owb", "film": "023", "title": "T", "air": "2026-10-25", "retro": True,
                "score": {"at": "2026-11-30", "searchMonthly": 53864, "competition": 46}}
        g = scorecard.grade(item, R, {}, dt.date(2026, 11, 30))
        self.assertEqual((g["stage"], g["checkDue"]), ("history", ""))

    def test_aired_films_are_never_due(self):
        self.assertEqual(self.g("2026-11-01", "2026-11-10", dt.date(2026, 11, 30))["checkDue"], "")


class Views28(unittest.TestCase):
    """28-day views come from the daily snapshot taken in the 24 hours after a film has been out 28 days."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = pathlib.Path(d.name)

    def snap(self, day, views, vid="v1", out="2026-10-25T18:00:04Z", hour="06:40", slug="abc", folder=None, **more):
        folder = self.root / (folder or f"05_Analytics/{slug}/snapshots")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{day}.json").write_text(json.dumps({"takenAt": f"{day}T{hour}:00.000Z", "videos": [
            {"id": vid, "publishedAt": out, "views": views, "privacy": "public", **more}]}))

    def get(self, published="2026-10-25T18:00:04Z", slug="abc"):
        return scorecard.views_28d(self.root, slug, "v1", published)

    def test_takes_the_first_snapshot_after_28_full_days(self):
        self.snap("2026-11-22", 200)   # 06:40 on day 28: 11 hours short
        self.snap("2026-11-23", 210)
        self.snap("2026-11-24", 220)
        self.assertEqual(self.get(), {"views": 210, "at": "2026-11-23"})
        self.assertEqual(self.get("2026-10-25"), {"views": 210, "at": "2026-11-23"}, "a bare air date finds it too")

    def test_a_missing_day_is_blank_not_a_later_read_and_not_zero(self):
        self.snap("2026-11-22", 200)
        self.snap("2026-11-24", 220)
        self.assertIsNone(self.get())

    def test_blank_without_snapshots_a_count_or_a_date(self):
        self.assertIsNone(self.get())
        self.snap("2026-11-23", None)
        self.assertIsNone(self.get())
        self.assertIsNone(self.get(""))

    def test_a_video_taken_private_is_blank_and_a_measured_zero_stays(self):
        self.snap("2026-11-23", 210, privacy="private")
        self.assertIsNone(self.get())
        self.snap("2026-11-23", 0)
        self.assertEqual(self.get()["views"], 0)

    def test_channels_folder_is_read_too(self):
        self.snap("2026-11-23", 77, slug="ww2", folder="channels/ww2/05_Analytics/snapshots")
        self.assertEqual(self.get(slug="ww2")["views"], 77)

    def test_an_unreadable_snapshot_is_blank(self):
        self.snap("2026-11-23", 1)
        (self.root / "05_Analytics/abc/snapshots/2026-11-23.json").write_text("[]")
        self.assertIsNone(self.get())

    def test_build_adds_it_to_items_and_published_rows(self):
        (self.root / "05_Analytics/scorecard").mkdir(parents=True)
        (self.root / "05_Analytics/dashboard").mkdir(parents=True)
        score = {"searchMonthly": 20000, "competition": 45, "busyPerDay": 3}
        (self.root / scorecard.LEDGER).write_text(json.dumps({"items": [
            {"id": "ABC:1", "channel": "abc", "air": "2026-10-24", "videoId": "v1", "score": score},
            {"id": "ABC:2", "channel": "abc", "air": "2026-11-20", "videoId": "v2", "score": score}]}))
        (self.root / scorecard.TRACKER).write_text(json.dumps({"channels": [{"channel": "abc", "videos": [
            {"id": "v1", "format": "long", "publishedAt": "2026-10-25T18:00:04Z", "views": 232},
            {"id": "v2", "format": "long", "publishedAt": "2026-11-20T18:00:00Z", "views": 9}]}]}))
        self.snap("2026-11-23", 210)
        data = scorecard.build(self.root, today=dt.date(2026, 12, 2))
        by = {i["id"]: i["outcome"] for i in data["items"]}
        self.assertEqual((by["ABC:1"]["views28d"], by["ABC:1"]["views28dAt"]), (210, "2026-11-23"))
        self.assertIsNone(by["ABC:2"]["views28d"], "under 28 days old")
        self.assertEqual({r["videoId"]: r["views28d"] for r in data["published"]}, {"v1": 210, "v2": None})
        self.assertEqual(data["calibration"]["correlation"]["views28d"], {"r": None, "n": 1})


class Correlation(unittest.TestCase):
    def test_ranks_ties_and_blanks(self):
        rc = scorecard.rank_correlation
        self.assertEqual(rc([(n, n * n) for n in range(6)]), 1.0)
        self.assertEqual(rc([(n, -n) for n in range(6)]), -1.0)
        self.assertEqual(rc([(1, 1), (1, 2), (2, 3), (2, 4), (3, 5)]), 0.95)
        self.assertIsNone(rc([(1, 1), (2, 2), (3, 3), (4, 4)]), "too few")
        self.assertIsNone(rc([(4, n) for n in range(6)]), "every score the same")

    def test_only_films_with_a_score_and_a_result_count(self):
        def it(total, views):
            return {"total": total, "outcome": {"views28d": views}}
        rows = [it(n, n * 10) for n in range(1, 6)] + [it(None, 500), it(6, None)]
        self.assertEqual(scorecard.score_against(rows, "views28d"), {"r": 1.0, "n": 5})


class RankGap(unittest.TestCase):
    """ww2 rule 2 (Ben, 9 Dec 2026): the title question's page one needs 3+ results a new channel can beat."""

    def test_gap_fails_a_passing_topic_and_is_ignored_when_unrecorded(self):
        self.assertIsNone(scorecard.rank_gap(None))
        self.assertTrue(scorecard.rank_gap({"phrase": "how many higgins boats were built", "weak": 4})["ok"])
        self.assertFalse(scorecard.rank_gap({"phrase": "st nazaire raid", "weak": 2})["ok"])
        base = {"id": "WW2:099", "channel": "ww2", "title": "t", "phrase": "p",
                "score": {"at": "2026-12-09", "searchMonthly": 20000, "competition": 40, "busyPerDay": 1, "topMarkets": "US 30%"}}
        reads, today = {}, dt.date(2026, 12, 9)
        self.assertEqual(scorecard.grade(base, scorecard.RULES, reads, today)["verdict"], "pass")
        weak = {**base, "score": {**base["score"], "gap": {"phrase": "p", "weak": 2, "at": "2026-12-09"}}}
        self.assertEqual(scorecard.grade(weak, scorecard.RULES, reads, today)["verdict"], "fail")
        good = {**base, "score": {**base["score"], "gap": {"phrase": "p", "weak": 3, "at": "2026-12-09"}}}
        self.assertEqual(scorecard.grade(good, scorecard.RULES, reads, today)["verdict"], "pass")


class Promise(unittest.TestCase):
    """Ben, 1 Jan 2027: one promise, every film. Off it fails, whatever the topic scored."""

    def test_off_promise_fails_and_an_unmarked_topic_cannot_pass(self):
        rule = {"ww2": {"text": "Inside one famous machine", "from": "2027-02-01"}}
        base = {"id": "WW2:099", "channel": "ww2", "title": "t", "phrase": "p",
                "score": {"at": "2027-01-01", "searchMonthly": 20000, "competition": 40, "busyPerDay": 1, "topMarkets": "US 30%"}}
        today = dt.date(2027, 1, 1)

        def verdict(**kw):
            return scorecard.grade({**base, **kw}, scorecard.RULES, {}, today, None, rule)["verdict"]
        self.assertEqual(verdict(promise={"ok": True}), "pass")
        self.assertEqual(verdict(promise={"ok": False, "why": "a factory"}), "fail")
        self.assertEqual(verdict(), "amber")
        self.assertEqual(verdict(promise={"ok": "yes"}), "amber")                       # only a real yes or no counts
        self.assertEqual(verdict(air="2027-01-26", promise={"ok": False}), "pass")     # before the rule starts
        self.assertEqual(verdict(channel="hos"), "pass")                               # a channel with no promise recorded
        self.assertIsNone(scorecard.promise({**base, "retro": True}, rule))


class Reach(unittest.TestCase):
    """Ben, 9 Dec 2026: search first, then does YouTube pick the film up by itself within a week."""

    def test_first_day_check_fills_the_48_hour_read_after_studio_and_before_the_ledger(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "05_Analytics/scorecard").mkdir(parents=True)
            launch = root / "05_Analytics/owb/launch"
            launch.mkdir(parents=True)
            (root / scorecard.LEDGER).write_text(json.dumps({"updatedAt": "x", "items": [
                {"id": "OWB:034", "channel": "owb", "film": "034", "title": "A", "air": "2026-12-06", "videoId": "pluto",
                 "score": {"searchMonthly": 0, "competition": 47, "busyPerDay": 1}, "outcome": {"impressions48h": 7}},
                {"id": "OWB:035", "channel": "owb", "film": "035", "title": "B", "air": "2026-12-06", "videoId": "early",
                 "score": {"searchMonthly": 0, "competition": 47, "busyPerDay": 1}, "outcome": {"impressions48h": 3}},
                {"id": "OWB:036", "channel": "owb", "film": "036", "title": "C", "air": "2026-12-06", "videoId": "both",
                 "score": {"searchMonthly": 0, "competition": 47, "busyPerDay": 1}},
            ]}))
            (launch / "pluto.json").write_text(json.dumps({"id": "pluto", "readings": [
                {"hours": 6, "impressions": 9, "ctr": 0}, {"hours": 48, "impressions": 60, "ctr": 0}]}))
            (launch / "early.json").write_text(json.dumps({"id": "early", "readings": [{"hours": 6, "impressions": 9}]}))
            (launch / "both.json").write_text(json.dumps({"id": "both", "readings": [{"hours": 47, "impressions": 20}]}))
            (root / "05_Analytics/owb/studio_read.json").write_text(json.dumps(
                {"videos": {"both": {"windows": {"48h": {"impressions": 25, "ctr": 4.0}}}}}))
            data = scorecard.build(root, today=dt.date(2026, 12, 9))
        by = {i["id"]: i["outcome"] for i in data["items"]}
        self.assertEqual((by["OWB:034"]["impressions48h"], by["OWB:034"]["source"]), (60, "first-day check at 48 h"))
        self.assertEqual((by["OWB:035"]["impressions48h"], by["OWB:035"]["source"]), (3, "ledger"),
                         "a 6-hour reading is not a 48-hour read")
        self.assertEqual((by["OWB:036"]["impressions48h"], by["OWB:036"]["source"]), (25, "Studio 48-hour read"))

    def test_studio_read_comes_first_then_the_ledger_fills_gaps(self):
        reads = {"ww2": {"videos": {"vid00000001": {"windows": {
            "48h": {"reachBySource": {"search": {"impressions": 51, "ctr": 0}}},
            "7d": {"reachBySource": {"suggested": {"impressions": 120, "ctr": 1.1}, "browse": {"impressions": 14, "ctr": 14.3}}}}}}}}
        item = {"channel": "ww2", "videoId": "vid00000001",
                "outcome": {"reach": {"search": {"window": "7d", "impressions": 9, "ctr": 5}, "picks7d": 3, "note": "old read"}}}
        r = scorecard.reach(item, reads)
        self.assertEqual(r["search"], {"window": "48h", "impressions": 51, "ctr": 0})
        self.assertEqual(r["picks7d"], 134)
        self.assertEqual(r["picked"], "yes")
        self.assertEqual(r["note"], "old read")

    def test_views_by_route_prefer_the_week_and_name_routes_plainly(self):
        films = [{"window": "48h", "sources": [{"insightTrafficSourceType": "YT_SEARCH", "views": 3}]},
                 {"window": "7d", "sources": [{"insightTrafficSourceType": "RELATED_VIDEO", "views": 29},
                                              {"insightTrafficSourceType": "SUBSCRIBER", "views": 22},
                                              {"insightTrafficSourceType": "NO_LINK_OTHER", "views": 0},
                                              {"insightTrafficSourceType": "SOMETHING_NEW", "views": 1}]}]
        r = scorecard.view_routes(films)
        self.assertEqual(r["window"], "7d")
        self.assertEqual(list(r["routes"].items()), [("Suggested", 29), ("Browse", 22), ("Other", 1)])
        self.assertEqual(scorecard.view_routes([films[0]])["routes"], {"Search": 3})
        self.assertIsNone(scorecard.view_routes([]))

    def test_rank_and_search_terms(self):
        reads = {"ww2": {"videos": {"vid00000002": {"windows": {
            "48h": {"searchTerms": [{"term": "higgins boat d day", "views": 2}]},
            "7d": {"searchTerms": [{"term": "higgins boat", "views": 3}, {"term": "lcvp", "views": None}]}}}}}}
        item = {"channel": "ww2", "videoId": "vid00000002", "rankChecks": [
            {"at": "2026-12-09", "phrase": "higgins boat", "position": None, "of": 50},
            {"at": "2026-12-12", "phrase": "higgins boat", "position": 31, "of": 50}]}
        r = scorecard.reach(item, reads)
        self.assertEqual(r["searchTerms"]["window"], "7d")
        self.assertEqual(r["searchTerms"]["terms"][1], {"term": "lcvp", "views": None})
        self.assertEqual(r["rank"], {"at": "2026-12-12", "phrase": "higgins boat", "position": 31, "of": 50})

    def test_ledger_only_and_thresholds(self):
        item = {"channel": "ww2", "videoId": "", "outcome": {"reach": {"search": {"window": "7d", "impressions": 17, "ctr": 0}, "picks7d": 32}}}
        r = scorecard.reach(item, {})
        self.assertEqual(r["search"]["window"], "7d")
        self.assertEqual(r["picked"], "a little")
        self.assertEqual(scorecard.reach({"outcome": {"reach": {"picks7d": 0}}}, {})["picked"], "no")
        self.assertEqual(scorecard.reach({}, {}), {})


class Wave(unittest.TestCase):
    """Recent hits on the same subject are shown and never scored (22 Dec 2026)."""

    def item(self, **over):
        return {"id": "WW2:X", "channel": "ww2", "film": "X", "title": "T", "air": None, "score": {}, **over}

    def grade(self, **over):
        return scorecard.grade(self.item(**over), scorecard.RULES, {}, dt.date(2026, 12, 22))

    def test_levels(self):
        for hits, small, level in ((3, 3, "strong"), (7, 1, "some"), (0, 0, "none")):
            self.assertEqual(scorecard.wave({"hits": hits, "small": small})["level"], level)
        for bad in (None, {}, {"hits": None}, {"hits": True}, 4):
            self.assertIsNone(scorecard.wave(bad))

    def test_it_adds_no_points_and_changes_no_verdict(self):
        with_wave = self.grade(wave={"hits": 9, "views": 9, "small": 9, "days": 90})
        self.assertEqual((with_wave["points"], with_wave["total"], with_wave["verdict"]), (self.grade()["points"], None, "unscored"))

    def test_a_film_being_made_is_not_on_hold(self):
        self.assertEqual(self.grade(making=5)["stage"], "making")
        self.assertEqual(self.grade()["stage"], "held")
        self.assertEqual(self.grade(making=5, air="2027-01-16")["stage"], "upcoming")


class EarlyResult(Views28):
    """J6715: the 14-day result sits beside the 28-day one, read the same way."""

    def test_takes_the_first_snapshot_after_14_full_days(self):
        self.snap("2026-11-08", 150)   # 06:40 on day 14: short
        self.snap("2026-11-09", 205)
        got = scorecard.views_28d(self.root, "abc", "v1", "2026-10-25T18:00:04Z", None, scorecard.EARLY_DAYS)
        self.assertEqual(got, {"views": 205, "at": "2026-11-09"})


class RisingNow(Views28):
    """J6715: the board's Rising now flag is scripts/rising.py's own answer."""

    def test_matches_rising_py(self):
        import rising
        for day, views in (("2026-11-01", 10), ("2026-11-02", 40), ("2026-11-03", 70)):
            self.snap(day, views, out="2026-10-25T18:00:04Z", slug="ww2", format="long")
        folder = self.root / "05_Analytics/ww2/snapshots"
        want = {r["id"] for r in rising.analyse(rising.load_snapshots(folder))["rising"]}
        self.assertEqual(want, {"v1"})
        self.assertEqual(scorecard.rising_now(self.root, {"ww2", "none"}), {"ww2": {"v1"}})


class ScoreWorking(unittest.TestCase):
    """J6715: films that passed both scores against the rest, with film counts and too few under 5."""

    @staticmethod
    def item(ok_first, ok_film, v14, v28=None, aired=True, calm=False):
        return {"aired": aired, "outcome": {"views14d": v14, "views28d": v28},
                "firstScore": {"ready": ok_first}, "filmScore": {"ready": ok_film, "calm": calm}}

    def test_counts_each_side(self):
        items = [self.item(True, True, 250, 1200), self.item(True, True, 90, 120), self.item(True, False, 300),
                 self.item(False, True, 5, 50), self.item(None, True, 999), self.item(True, True, 999, aired=False),
                 self.item(True, True, 999, calm=True)]
        w = scorecard.score_working(items)
        self.assertEqual(w["passed"]["day14"], {"n": 2, "enough": False, "reached": {"200": 1}})
        self.assertEqual(w["notPassed"]["day14"], {"n": 2, "enough": False, "reached": {"200": 1}})
        self.assertEqual(w["passed"]["day28"]["reached"], {"100": 2, "443": 1, "1000": 1})
        self.assertEqual(w["notPassed"]["day28"], {"n": 1, "enough": False, "reached": {"100": 0, "443": 0, "1000": 0}})

    def test_enough_at_five(self):
        w = scorecard.score_working([self.item(True, True, 10) for _ in range(5)])
        self.assertTrue(w["passed"]["day14"]["enough"])
        self.assertFalse(w["notPassed"]["day14"]["enough"])


if __name__ == "__main__":
    unittest.main()
