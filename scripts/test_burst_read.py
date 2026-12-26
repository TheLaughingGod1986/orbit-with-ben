import json, pathlib, sys, tempfile, unittest
from unittest import mock
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import burst_read as b


def fake(**p):
    if p.get("dimensions") == "day":
        return [{"day": "2026-12-18", "views": 0}, {"day": "2026-12-19", "views": 100}, {"day": "2026-12-20", "views": 60}]
    if p.get("dimensions") == "insightTrafficSourceDetail":
        assert p["startDate"] == p["endDate"], "one day at a time"
        n = 80 if p["startDate"].endswith("19") else 40
        return [{"insightTrafficSourceDetail": "hostAAAAAAA", "views": n, "estimatedMinutesWatched": n * 10},
                {"insightTrafficSourceDetail": "goneBBBBBBB", "views": 1, "estimatedMinutesWatched": 1}]
    return []


class Client:
    def videos_by_ids(self, ids):
        return [{"id": "hostAAAAAAA", "snippet": {"title": "Tanker wreck", "description": "never stored", "channelId": "C1", "channelTitle": "Ships",
                 "publishedAt": "2026-12-18T10:00:00Z", "categoryId": "27"}, "contentDetails": {"duration": "PT1H2M3S"}, "statistics": {"viewCount": "120000"}}]

    def channels_by_ids(self, ids):
        return [{"id": "C1", "snippet": {"publishedAt": "2021-01-01T00:00:00Z"}, "statistics": {"subscriberCount": "500000", "videoCount": "900"}}]


class T(unittest.TestCase):
    def data(self, q=fake):
        fails = []
        films = {"ours": {"title": "Higgins", **b.read_film(q, "ours", "2026-12-10", "2026-12-20", fails)}}
        d = {"channel": "FOH", "start": "2026-12-10", "end": "2026-12-20", "films": films, "hosts": b.host_rows(films), "failures": fails}
        b.add_details(Client(), d["hosts"], {"ours"})
        return d

    def test_names_the_video_that_carried_the_film(self):
        d = self.data()
        h = d["hosts"]["hostAAAAAAA"]
        self.assertEqual((h["views"], h["first"], h["last"], h["seconds"], h["totalViews"]), (120, "2026-12-19", "2026-12-20", 3723, 120000))
        s = b.summary(d)
        self.assertIn("120 from Tanker wreck (Ships, 2026-12-18, 120000 views) 12-19 to 12-20 <- carried it", s)
        self.assertNotIn("12-18:0", s)

    def test_says_what_kind_of_rise_it_is(self):
        kind = lambda *views: b.rise_kind({"hosts": {"2026-12-18": [{"views": 1}], "2026-12-19": [{"views": n} for n in views]}})  # noqa: E731
        self.assertEqual(kind(20, 10, 10), {"day": "2026-12-19", "senders": 3, "topShare": 0.5, "says": "one video is carrying it"})
        self.assertEqual(kind(*[4] * 10)["says"], "tried widely")
        self.assertEqual(kind(*[4] * 9)["says"], "a few videos, too early to say")
        self.assertIsNone(kind(19))
        self.assertIsNone(b.rise_kind({"hosts": {"2026-12-19": None}}))
        self.assertIsNone(b.rise_kind({}))
        self.assertIn("busiest day 12-19: 2 videos sent viewers, the top one 99% of them: one video is carrying it", b.summary(self.data()))

    def test_a_removed_video_and_descriptions(self):
        d = self.data()
        self.assertTrue(d["hosts"]["goneBBBBBBB"]["gone"])
        self.assertNotIn("never stored", json.dumps(d))

    def test_quiet_days_are_not_asked_for(self):
        asked = []
        self.data(lambda **p: (asked.append(p), fake(**p))[1])
        self.assertEqual([p["startDate"] for p in asked if p.get("dimensions") == "insightTrafficSourceDetail"], ["2026-12-19", "2026-12-20"])

    def test_a_failed_read_is_named_without_its_message(self):
        def bad(**p):
            if p.get("dimensions") == "insightTrafficSourceDetail":
                raise RuntimeError("https://x/?key=SECRET")
            return fake(**p)
        d = self.data(bad)
        self.assertEqual(len(d["failures"]), 2)
        self.assertNotIn("SECRET", json.dumps(d) + b.summary(d))

    def test_show_needs_no_network(self):
        with tempfile.TemporaryDirectory() as t, mock.patch("urllib.request.urlopen", side_effect=AssertionError("network")):
            p = pathlib.Path(t) / "x.json"
            p.write_text(json.dumps(self.data()))
            self.assertEqual(b.main(["--show", str(p)]), 0)

    def test_missing_sign_in_stops_before_any_call(self):
        with mock.patch("urllib.request.urlopen", side_effect=AssertionError("network")), self.assertRaises(SystemExit):
            b.access_token({}, "YT_ANALYTICS_REFRESH_TOKEN_WW2")

    def test_seconds(self):
        self.assertEqual([b.seconds("PT45S"), b.seconds("P1DT1M"), b.seconds("bad")], [45, 86460, None])


if __name__ == "__main__":
    unittest.main()
