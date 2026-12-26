"""Unit tests for scripts/market_track.py (J3650 Market Intelligence)."""
from __future__ import annotations

import datetime as dt
import io
import json
import pathlib
import sys
import tempfile
import unittest

try:
    from PIL import Image
except ImportError:  # CI Ubuntu Python 3.12 runs stdlib-only without Pillow
    Image = None

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import market_track as mt  # noqa: E402


def _make_png(color: tuple[int, int, int], size: tuple[int, int] = (320, 180), fg_box: bool = False) -> bytes:
    if Image is None:
        return b"\x89PNG\r\n\x1a\n"
    img = Image.new("RGB", size, color)
    if fg_box:
        for x in range(60, 260):
            for y in range(25, 155):
                img.putpixel((x, y), (245, 220, 40))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


class BreakoutMathsTests(unittest.TestCase):
    def test_parse_iso_duration_and_format_classification(self):
        self.assertEqual(mt.parse_iso_duration("PT4M1S"), 241)
        self.assertEqual(mt.parse_iso_duration("PT4M"), 240)
        self.assertEqual(mt.parse_iso_duration("PT58S"), 58)
        self.assertEqual(mt.parse_iso_duration("PT1H2M3S"), 3723)
        self.assertEqual(mt.classify_format(241), "long")
        self.assertEqual(mt.classify_format(240), "short")
        self.assertEqual(mt.classify_format(55), "short")

    def test_channel_long_median_uses_last_20_longs_only(self):
        videos = []
        # 25 longs: newest 20 have views 1000..20000 (step 1000 -> median 10500), oldest 5 have 999999
        for i in range(25):
            views = (i + 1) * 1000 if i < 20 else 999_999
            day = 25 - i
            videos.append({
                "duration_s": 600,
                "views": views,
                "published_at": f"2026-11-{day:02d}T12:00:00Z",
            })
        # Add Shorts that must be ignored for the long median
        for i in range(5):
            videos.append({
                "duration_s": 45,
                "views": 5_000_000,
                "published_at": f"2026-11-26T0{i}:00:00Z",
            })
        self.assertEqual(mt.channel_long_median(videos, limit=20), 10500.0)

    def test_breakout_3x_at_24h(self):
        ch = {"id": "UC1", "title": "WW2 Eng", "niche": "ww2", "tier": "benchmark", "subscribers": 80_000, "median_long_views": 10_000}
        vid = {"video_id": "v1", "title": "Pearl Harbor: How 21 Winches Righted a Battleship", "duration_s": 1200, "views": 35_000, "likes": 1_800, "published_at": "2026-11-24T00:00:00Z"}
        snaps = {"24h": {"at": "2026-11-25T00:00:00Z", "age_hours": 24.0, "views": 32_000}}
        res = mt.evaluate_breakout(vid, ch, age_hours=26.0, snapshots=snaps)
        self.assertTrue(res["is_breakout"])
        self.assertIn("3x_median_24h", res["breakout_reasons"])
        self.assertEqual(res["format"], "long")
        self.assertEqual(res["multiple"], 3.5)

    def test_breakout_100k_within_72h_on_small_channel(self):
        ch = {"id": "UC2", "title": "Tiny Eng", "niche": "ww2", "tier": "rising", "subscribers": 1_410, "median_long_views": 60_000}
        vid = {"video_id": "v2", "title": "B-29 Pressurised Cabin: Why Engines Caught Fire", "duration_s": 900, "views": 115_000, "likes": 4_200, "published_at": "2026-11-23T00:00:00Z"}
        res = mt.evaluate_breakout(vid, ch, age_hours=48.0, snapshots={})
        self.assertTrue(res["is_breakout"])
        self.assertIn("100k_72h_small", res["breakout_reasons"])

    def test_non_breakout_under_threshold(self):
        ch = {"id": "UC3", "title": "Big Space", "niche": "owb", "tier": "benchmark", "subscribers": 250_000, "median_long_views": 100_000}
        vid = {"video_id": "v3", "title": "Europa Ocean Explained", "duration_s": 800, "views": 150_000, "likes": 6_000, "published_at": "2026-11-24T00:00:00Z"}
        res = mt.evaluate_breakout(vid, ch, age_hours=24.0, snapshots={"24h": {"views": 150_000}})
        self.assertFalse(res["is_breakout"])

    def test_snapshot_buckets(self):
        self.assertEqual(mt.snapshot_bucket(6.0), "6h")
        self.assertEqual(mt.snapshot_bucket(24.0), "24h")
        self.assertEqual(mt.snapshot_bucket(72.0), "72h")
        self.assertIsNone(mt.snapshot_bucket(1.0))
        self.assertIsNone(mt.snapshot_bucket(120.0))


class FarmFilterTests(unittest.TestCase):
    def test_drops_low_like_ratio_farm(self):
        vid = {"video_id": "f1", "title": "USS Enterprise Repair Story", "views": 100_000, "likes": 900}
        farm, reason = mt.is_farm_video(vid)
        self.assertTrue(farm)
        self.assertTrue(reason.startswith("low_like_ratio:"))

    def test_drops_templated_what_x_said_when_title(self):
        for title in (
            "What German Generals Said When They Saw the Sherman Tank",
            "What Happened When British Mechanics Opened a U-Boat Engine",
            "When Japanese Pilots Saw the P-51 Over Tokyo",
            "What Stunned Soviet Tankers Inside a Captured Tiger",
        ):
            farm, reason = mt.is_farm_video({"title": title, "views": 50_000, "likes": 2_500})
            self.assertTrue(farm, f"expected farm flag on: {title}")
            self.assertEqual(reason, "templated_title")

    def test_farm_never_marked_as_breakout(self):
        ch = {"id": "UCf", "title": "Slop Channel", "niche": "ww2", "tier": "rising", "subscribers": 5_000, "median_long_views": 1_000}
        vid = {"video_id": "f2", "title": "What German Officers Said When They Saw American Rations", "duration_s": 1200, "views": 150_000, "likes": 1_000}
        res = mt.evaluate_breakout(vid, ch, age_hours=24.0)
        self.assertTrue(res["is_farm"])
        self.assertFalse(res["is_breakout"])
        self.assertEqual(res["breakout_reasons"], [])

    def test_keeps_legitimate_high_engagement_video(self):
        farm, _ = mt.is_farm_video({"title": "How the US Raised Pearl Harbor's Sunken Battleships", "views": 100_000, "likes": 4_500})
        self.assertFalse(farm)


class QuotaGuardTests(unittest.TestCase):
    def test_enforces_1500_daily_cap_and_forbids_daily_search(self):
        with tempfile.TemporaryDirectory() as tmp:
            qpath = pathlib.Path(tmp) / "quota.json"
            q = mt.QuotaGuard(daily_cap=1500, allow_search=False, state_path=qpath, today="2026-11-25")
            with self.assertRaises(mt.QuotaError):
                q.consume("search.list", 100)
            q.consume("playlistItems.list", 90)
            q.consume("videos.list", 45)
            q.save()

            # Reloading the same UTC day continues counting against the 1,500 cap.
            q2 = mt.QuotaGuard(daily_cap=1500, allow_search=False, state_path=qpath, today="2026-11-25")
            self.assertEqual(q2.used, 135)
            with self.assertRaises(mt.QuotaError):
                q2.consume("videos.list", 1400)
            self.assertEqual(q2.used, 135)

    def test_caps_daily_limit_even_if_caller_requests_higher(self):
        q = mt.QuotaGuard(daily_cap=5000, allow_search=False, today="2026-11-25")
        self.assertEqual(q.daily_cap, 1500)


class RollupAndTaggingTests(unittest.TestCase):
    def test_snapshot_rollup_folds_old_days_into_weekly_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            daily_dir = pathlib.Path(tmp) / "daily"
            weekly_dir = pathlib.Path(tmp) / "weekly"
            daily_dir.mkdir()
            # Two old days in ISO week 2026-W44 and one recent day kept untouched
            old1 = {"date": "2026-10-27", "quota": {"used": 120}, "breakouts": [{"video_id": "a1", "format": "long", "views": 40_000, "multiple": 4.0}], "farms": [{"video_id": "fm1"}]}
            old2 = {"date": "2026-10-28", "quota": {"used": 130}, "breakouts": [{"video_id": "a1", "format": "long", "views": 65_000, "multiple": 6.5}, {"video_id": "a2", "format": "short", "views": 120_000, "multiple": 5.0}], "farms": []}
            recent = {"date": "2026-11-24", "quota": {"used": 110}, "breakouts": [], "farms": []}
            (daily_dir / "2026-10-27.json").write_text(json.dumps(old1))
            (daily_dir / "2026-10-28.json").write_text(json.dumps(old2))
            (daily_dir / "2026-11-24.json").write_text(json.dumps(recent))

            written = mt.rollup_daily_snapshots(daily_dir=daily_dir, weekly_dir=weekly_dir, today=dt.date(2026, 11, 25), keep_days=14)
            self.assertEqual(len(written), 1)
            self.assertFalse((daily_dir / "2026-10-27.json").exists())
            self.assertFalse((daily_dir / "2026-10-28.json").exists())
            self.assertTrue((daily_dir / "2026-11-24.json").exists())

            rolled = json.loads(written[0].read_text())
            self.assertEqual(rolled["days"], ["2026-10-27", "2026-10-28"])
            self.assertEqual(rolled["quota_units_total"], 250)
            self.assertEqual(rolled["breakout_count"], 2)
            self.assertEqual(rolled["farm_count"], 1)
            # Deduplicated a1 keeps highest views and sorts long before short
            self.assertEqual(rolled["breakouts"][0]["video_id"], "a1")
            self.assertEqual(rolled["breakouts"][0]["views"], 65_000)
            self.assertEqual(rolled["breakouts"][1]["video_id"], "a2")

    def test_title_and_thumbnail_tagging_and_weekly_report(self):
        tt1 = mt.tag_title("Pearl Harbor: How 21 Winches Raised a Battleship", "ww2")
        self.assertTrue(tt1["starts_with_searched_name"])
        self.assertFalse(tt1["how_why_opener"])
        self.assertTrue(tt1["has_number"])
        self.assertEqual(tt1["word_count"], 8)

        tt2 = mt.tag_title("Why Did Saturn's Rings Appear 100 Million Years Ago?", "owb")
        self.assertTrue(tt2["how_why_opener"])
        self.assertTrue(tt2["has_number"])
        self.assertTrue(tt2["is_question"])

        raw_img = _make_png((20, 30, 50), fg_box=True)
        th = mt.tag_thumbnail(
            "https://i.ytimg.com/vi/abc/hqdefault.jpg",
            vision_fn=lambda b, u: {"main_subject": "battleship hull", "words_on_thumb": 2, "has_face": False},
            fetcher=lambda u: raw_img,
        )
        self.assertTrue(th["vision_tagged"])
        self.assertEqual(th["main_subject"], "battleship hull")
        self.assertEqual(th["words_on_thumb"], 2)
        self.assertFalse(th["has_face"])
        if Image is not None:
            self.assertIsNotNone(th["frame_fill_pct_168px"])
            self.assertGreater(th["frame_fill_pct_168px"], 25.0)

        with tempfile.TemporaryDirectory() as tmp:
            out_md = pathlib.Path(tmp) / "2026-11-25.md"
            sample = [{
                "video_id": "abc", "niche": "ww2", "format": "long", "title": "Pearl Harbor: How 21 Winches Raised a Battleship",
                "channel_title": "Test Eng", "channel_subscribers": 1410, "channel_tier": "rising",
                "views": 180000, "views_per_hour": 5000.0, "multiple": 12.0, "age_hours": 36.0,
                "title_tags": tt1, "thumb_tags": th, "angle": mt.suggest_angle({"niche": "ww2", "format": "long", "title": "Pearl Harbor: How 21 Winches Raised a Battleship"}),
            }]
            mt.write_weekly_report(sample, out_md, "2026-11-25", mt.summarize_patterns(sample))
            txt = out_md.read_text()
            self.assertIn("The angle we could take:", txt)
            self.assertIn("Pearl Harbor", txt)

    def test_monthly_discovery_enforces_40_credit_cap(self):
        wl = {"channels": [{"id": "UC1", "title": "Ch1", "niche": "ww2", "video_count": 10}]}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                mt.monthly_discovery_plan(wl, out_dir=pathlib.Path(tmp), month_str="2026-12", credit_budget=45)
            doc = mt.monthly_discovery_plan(wl, out_dir=pathlib.Path(tmp), month_str="2026-12", credit_budget=40)
            self.assertEqual(doc["credit_budget"], 40)
            self.assertTrue(doc["never_buy_credits"])
            self.assertTrue((pathlib.Path(tmp) / "2026-12.md").is_file())

    def test_board_publish_reads_market_board_json(self):
        import board_publish as bp
        self.assertIn("/05_Analytics/market/board.json", bp.STUDIO_SPARSE)
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            p = root / "05_Analytics" / "market" / "board.json"
            p.parent.mkdir(parents=True)
            p.write_text(json.dumps({"schemaVersion": 1, "watchlistTotal": 88, "breakouts": []}))
            board: dict = {}
            orig_wt = bp.wt
            try:
                bp.wt = lambda slug=None: root
                bp.add_market(board)
            finally:
                bp.wt = orig_wt
            self.assertEqual(board["market"]["watchlistTotal"], 88)


class _FakeYouTubeClient:
    """In-memory YouTube Data API mock backed by a real QuotaGuard (playlistItems.list + videos.list + channels.list)."""

    def __init__(
        self,
        quota: mt.QuotaGuard,
        pages_by_playlist: dict[str, list[list[dict]]],
        videos_by_id: dict[str, dict],
        failing_playlists: set[str] | None = None,
    ) -> None:
        self.quota = quota
        self.pages_by_playlist = pages_by_playlist
        self.videos_by_id = videos_by_id
        self.failing_playlists = set(failing_playlists or set())
        self.calls: list[tuple[str, object]] = []

    def channels_by_ids(self, ids: list[str]) -> list[dict]:
        out = []
        unique = list(dict.fromkeys(i for i in ids if i))
        for i in range(0, len(unique), 50):
            batch = unique[i : i + 50]
            self.quota.consume("channels.list", 1)
            self.calls.append(("channels.list", list(batch)))
            for cid in batch:
                out.append({
                    "id": cid,
                    "statistics": {"subscriberCount": "2500"},
                    "contentDetails": {"relatedPlaylists": {"uploads": f"UU{cid[2:]}" if cid.startswith("UC") else f"PL_{cid}"}},
                })
        return out

    def playlist_items_page(
        self,
        playlist_id: str,
        max_results: int = 50,
        page_token: str | None = None,
    ) -> tuple[list[dict], str | None]:
        self.quota.consume("playlistItems.list", 1)
        self.calls.append(("playlistItems.list", (playlist_id, max_results, page_token)))
        if playlist_id in self.failing_playlists:
            raise OSError(f"simulated network error for {playlist_id}")
        pages = self.pages_by_playlist.get(playlist_id) or []
        idx = int(page_token) if page_token is not None else 0
        if idx >= len(pages):
            return [], None
        items = pages[idx][:max_results]
        next_tok = str(idx + 1) if (idx + 1) < len(pages) else None
        return items, next_tok

    def playlist_items(self, playlist_id: str, max_results: int = 25) -> list[dict]:
        items, _ = self.playlist_items_page(playlist_id, max_results=max_results)
        return items

    def videos_by_ids(self, ids: list[str]) -> list[dict]:
        out = []
        unique = list(dict.fromkeys(i for i in ids if i))
        for i in range(0, len(unique), 50):
            batch = unique[i : i + 50]
            self.quota.consume("videos.list", 1)
            self.calls.append(("videos.list", list(batch)))
            for vid in batch:
                if vid in self.videos_by_id:
                    out.append(self.videos_by_id[vid])
        return out


def _pl_item(vid: str, pub_iso: str) -> dict:
    return {"contentDetails": {"videoId": vid, "videoPublishedAt": pub_iso}, "snippet": {"publishedAt": pub_iso}}


def _video_item(
    vid: str,
    cid: str,
    pub_iso: str,
    duration_iso: str = "PT10M0S",
    views: str | int | None = "1000",
    omit_views: bool = False,
) -> dict:
    stats: dict = {"likeCount": "60"}
    if not omit_views:
        stats["viewCount"] = views
    return {
        "id": vid,
        "snippet": {"channelId": cid, "title": f"Film {vid}", "publishedAt": pub_iso},
        "contentDetails": {"duration": duration_iso},
        "statistics": stats,
    }


class DailyViewsPanelTests(unittest.TestCase):
    def test_watchlist_daily_view_panel_is_fixed_small_ww2(self):
        wl = json.loads(mt.WATCHLIST_PATH.read_text())
        panel = wl.get("daily_view_tracking")
        self.assertIsInstance(panel, dict)
        p_channels = panel.get("channels") or []
        self.assertGreaterEqual(len(p_channels), 8)
        self.assertLessEqual(len(p_channels), 12)
        self.assertEqual(panel.get("window_days"), 60)
        self.assertEqual(panel.get("min_duration_seconds"), 240)
        self.assertEqual(panel.get("min_rises_for_review"), 15)

        by_id = {c["id"]: c for c in wl.get("channels") or []}
        seen: set[str] = set()
        for ch in p_channels:
            cid = ch["id"]
            self.assertNotIn(cid, seen)
            seen.add(cid)
            self.assertIn(cid, by_id)
            self.assertEqual(by_id[cid]["niche"], "ww2")
            self.assertLess(int(by_id[cid]["subscribers"]), 50_000)
            self.assertTrue(str(ch.get("reason") or "").strip())
            self.assertTrue(str(ch.get("uploads_playlist") or "").startswith("UU"))

    def test_parse_view_count_distinguishes_missing_from_zero(self):
        self.assertIsNone(mt.parse_view_count(None))
        self.assertIsNone(mt.parse_view_count(""))
        self.assertIsNone(mt.parse_view_count("   "))
        self.assertIsNone(mt.parse_view_count(False))
        self.assertIsNone(mt.parse_view_count("-1"))
        self.assertIsNone(mt.parse_view_count("not-a-number"))
        self.assertEqual(mt.parse_view_count("0"), 0)
        self.assertEqual(mt.parse_view_count(0), 0)
        self.assertEqual(mt.parse_view_count("12345"), 12345)

    def test_daily_views_60_day_window_duration_filter_and_pagination(self):
        now = dt.datetime(2026, 12, 26, 6, 40, 0, tzinfo=dt.timezone.utc)
        cid_panel = "UCpanel0000000000000001"
        pl_panel = "UUpanel0000000000000001"
        cid_other = "UCother0000000000000002"
        pl_other = "UUother0000000000000002"

        # Page 1: 50 items spanning 1..50 days ago (so oldest on page 1 is still inside 60 days -> must fetch page 2).
        page1_items = []
        videos: dict[str, dict] = {}
        for day_ago in range(1, 51):
            vid = f"v_p1_{day_ago:02d}"
            pub_iso = mt.iso_utc(now - dt.timedelta(days=day_ago))
            page1_items.append(_pl_item(vid, pub_iso))
            # Make day_ago == 2 an exact 4:00 (240s, excluded) and day_ago == 3 a Short (55s, excluded).
            dur = "PT4M" if day_ago == 2 else ("PT55S" if day_ago == 3 else "PT12M0S")
            videos[vid] = _video_item(vid, cid_panel, pub_iso, duration_iso=dur, views=str(1000 + day_ago))

        # Page 2: exact 60d boundary (included), 60d+1s (excluded), and 75d (excluded -> stops before page 3).
        pub_60d_exact = mt.iso_utc(now - dt.timedelta(days=60))
        pub_60d_plus_1s = mt.iso_utc(now - dt.timedelta(days=60, seconds=1))
        pub_75d = mt.iso_utc(now - dt.timedelta(days=75))
        page2_items = [
            _pl_item("v_exact_60d", pub_60d_exact),
            _pl_item("v_past_60d", pub_60d_plus_1s),
            _pl_item("v_75d", pub_75d),
        ]
        videos["v_exact_60d"] = _video_item("v_exact_60d", cid_panel, pub_60d_exact, duration_iso="PT4M1S", views="5555")
        videos["v_past_60d"] = _video_item("v_past_60d", cid_panel, pub_60d_plus_1s, duration_iso="PT15M", views="9999")
        videos["v_75d"] = _video_item("v_75d", cid_panel, pub_75d, duration_iso="PT15M", views="8888")

        # Page 3 should NEVER be fetched because page 2 already passed the 60-day cutoff.
        page3_items = [_pl_item("v_90d", mt.iso_utc(now - dt.timedelta(days=90)))]

        # Non-panel channel video must never land in daily_views CSV.
        pub_other = mt.iso_utc(now - dt.timedelta(days=4))
        videos["v_other"] = _video_item("v_other", cid_other, pub_other, duration_iso="PT18M", views="77777")

        wl = {
            "channels": [
                {"id": cid_panel, "title": "Small WW2 Panel", "niche": "ww2", "tier": "rising", "subscribers": 2500, "uploads_playlist": pl_panel},
                {"id": cid_other, "title": "Big Space", "niche": "owb", "tier": "benchmark", "subscribers": 500000, "uploads_playlist": pl_other},
            ],
            "daily_view_tracking": {
                "name": "ww2_small_rise_panel",
                "window_days": 60,
                "min_duration_seconds": 240,
                "channels": [{"id": cid_panel, "title": "Small WW2 Panel", "uploads_playlist": pl_panel, "reason": "test"}],
            },
        }

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            wl_path = root / "watchlist.json"
            wl_path.write_text(json.dumps(wl))
            quota = mt.QuotaGuard(daily_cap=mt.DAILY_QUOTA_CAP, allow_search=False, state_path=root / "quota.json", today="2026-12-26")
            fake = _FakeYouTubeClient(
                quota=quota,
                pages_by_playlist={pl_panel: [page1_items, page2_items, page3_items], pl_other: [[_pl_item("v_other", pub_other)]]},
                videos_by_id=videos,
            )

            doc = mt.run_daily(watchlist_path=wl_path, market_dir=root, client=fake, now=now, quota_guard=quota)
            # Only channels.list, playlistItems.list and videos.list may ever be used (never search.list).
            endpoints = {ep for ep, _ in fake.calls}
            self.assertNotIn("search.list", endpoints)
            self.assertLessEqual(endpoints, {"channels.list", "playlistItems.list", "videos.list"})
            # Panel playlist fetched page 1 and page 2, stopped before page 3.
            panel_pl_calls = [c for ep, c in fake.calls if ep == "playlistItems.list" and c[0] == pl_panel]
            self.assertEqual(len(panel_pl_calls), 2)

            # 48 longs from page 1 (50 minus 240s and 55s) + 1 exact 60-day 241s long from page 2 = 49 rows.
            dv = doc["daily_views"]
            self.assertEqual(dv["rows_written"], 49)
            self.assertEqual(dv["missing_views_count"], 0)
            self.assertEqual(dv["extra_by_endpoint"]["playlistItems.list"], 1)  # page 2 only; page 1 shared
            self.assertEqual(dv["extra_by_endpoint"]["videos.list"], 1)  # 26 base + 26 extra = 52 -> 2 batches vs 1 base
            self.assertEqual(dv["extra_quota_units"], 2)
            self.assertFalse(dv["cap_hit"])

            csv_path = root / "daily_views" / "2026-12.csv"
            self.assertTrue(csv_path.is_file())
            rows = mt.load_daily_view_rows(root / "daily_views")
            self.assertEqual(len(rows), 49)
            by_vid = {r["video_id"]: r for r in rows}
            self.assertIn("v_exact_60d", by_vid)
            self.assertEqual(by_vid["v_exact_60d"]["seconds"], 241)
            self.assertEqual(by_vid["v_exact_60d"]["views"], 5555)
            self.assertNotIn("v_past_60d", by_vid)
            self.assertNotIn("v_75d", by_vid)
            self.assertNotIn("v_p1_02", by_vid)  # exact 240s excluded
            self.assertNotIn("v_p1_03", by_vid)  # 55s Short excluded
            self.assertNotIn("v_other", by_vid)  # non-panel channel excluded

            # Running a second time on the same day is idempotent (no duplicate rows).
            mt.run_daily(watchlist_path=wl_path, market_dir=root, client=fake, now=now, quota_guard=quota)
            self.assertEqual(len(mt.load_daily_view_rows(root / "daily_views")), 49)

    def test_daily_views_missing_count_and_gap_never_recorded_as_zero(self):
        day1 = dt.datetime(2026, 12, 26, 6, 40, 0, tzinfo=dt.timezone.utc)
        day2 = dt.datetime(2026, 12, 27, 6, 40, 0, tzinfo=dt.timezone.utc)
        cid1 = "UCpanelA000000000000001"
        pl1 = "UUpanelA000000000000001"
        cid2 = "UCpanelB000000000000002"
        pl2 = "UUpanelB000000000000002"

        pub_recent = mt.iso_utc(day1 - dt.timedelta(days=10))
        pub_expiring = mt.iso_utc(day1 - dt.timedelta(days=60))  # in window on day1, 61d old (out) on day2

        wl = {
            "channels": [
                {"id": cid1, "title": "WW2 A", "niche": "ww2", "tier": "rising", "subscribers": 1500, "uploads_playlist": pl1},
                {"id": cid2, "title": "WW2 B", "niche": "ww2", "tier": "rising", "subscribers": 1800, "uploads_playlist": pl2},
            ],
            "daily_view_tracking": {
                "name": "ww2_small_rise_panel",
                "window_days": 60,
                "min_duration_seconds": 240,
                "channels": [
                    {"id": cid1, "title": "WW2 A", "uploads_playlist": pl1, "reason": "test"},
                    {"id": cid2, "title": "WW2 B", "uploads_playlist": pl2, "reason": "test"},
                ],
            },
        }

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            wl_path = root / "watchlist.json"
            wl_path.write_text(json.dumps(wl))

            # Day 1: normal count, explicit zero, omitted viewCount, blank viewCount, plus a 60d-old film on ch2.
            q1 = mt.QuotaGuard(daily_cap=mt.DAILY_QUOTA_CAP, allow_search=False, state_path=root / "quota.json", today="2026-12-26")
            fake1 = _FakeYouTubeClient(
                quota=q1,
                pages_by_playlist={
                    pl1: [[
                        _pl_item("v_ok", pub_recent),
                        _pl_item("v_zero", pub_recent),
                        _pl_item("v_no_vc", pub_recent),
                        _pl_item("v_blank_vc", pub_recent),
                    ]],
                    pl2: [[
                        _pl_item("v_ch2_live", pub_recent),
                        _pl_item("v_ch2_exp", pub_expiring),
                    ]],
                },
                videos_by_id={
                    "v_ok": _video_item("v_ok", cid1, pub_recent, duration_iso="PT11M", views="4200"),
                    "v_zero": _video_item("v_zero", cid1, pub_recent, duration_iso="PT9M", views="0"),
                    "v_no_vc": _video_item("v_no_vc", cid1, pub_recent, duration_iso="PT10M", omit_views=True),
                    "v_blank_vc": _video_item("v_blank_vc", cid1, pub_recent, duration_iso="PT8M", views=""),
                    "v_ch2_live": _video_item("v_ch2_live", cid2, pub_recent, duration_iso="PT14M", views="900"),
                    "v_ch2_exp": _video_item("v_ch2_exp", cid2, pub_expiring, duration_iso="PT13M", views="3100"),
                },
            )
            doc1 = mt.run_daily(watchlist_path=wl_path, market_dir=root, client=fake1, now=day1, quota_guard=q1)
            self.assertEqual(doc1["daily_views"]["rows_written"], 6)
            self.assertEqual(doc1["daily_views"]["missing_views_count"], 2)

            rows_d1 = {r["video_id"]: r for r in mt.load_daily_view_rows(root / "daily_views") if r["date"] == "2026-12-26"}
            self.assertEqual(rows_d1["v_ok"]["views"], 4200)
            self.assertEqual(rows_d1["v_zero"]["views"], 0)
            self.assertIsNone(rows_d1["v_no_vc"]["views"])
            self.assertIsNone(rows_d1["v_blank_vc"]["views"])

            # Verify raw CSV cells: missing is empty (trailing comma), explicit zero is "0".
            raw_lines = (root / "daily_views" / "2026-12.csv").read_text().splitlines()
            line_by_vid = {ln.split(",")[1]: ln for ln in raw_lines[1:]}
            self.assertTrue(line_by_vid["v_no_vc"].endswith(","))
            self.assertTrue(line_by_vid["v_blank_vc"].endswith(","))
            self.assertTrue(line_by_vid["v_zero"].endswith(",0"))

            # Day 2: videos.list omits v_ok AND pl2 fails with network error AND videos.list omits v_ch2_live.
            # Known in-window films must be recorded with missing views (None), never 0; v_ch2_exp (61d) drops out.
            q2 = mt.QuotaGuard(daily_cap=mt.DAILY_QUOTA_CAP, allow_search=False, state_path=root / "quota.json", today="2026-12-27")
            fake2 = _FakeYouTubeClient(
                quota=q2,
                pages_by_playlist={pl1: [[_pl_item("v_ok", pub_recent), _pl_item("v_zero", pub_recent)]], pl2: []},
                videos_by_id={"v_zero": _video_item("v_zero", cid1, pub_recent, duration_iso="PT9M", views="15")},
                failing_playlists={pl2},
            )
            doc2 = mt.run_daily(watchlist_path=wl_path, market_dir=root, client=fake2, now=day2, quota_guard=q2)
            rows_d2 = {r["video_id"]: r for r in mt.load_daily_view_rows(root / "daily_views") if r["date"] == "2026-12-27"}
            self.assertEqual(rows_d2["v_zero"]["views"], 15)
            self.assertIsNone(rows_d2["v_ok"]["views"])
            self.assertIsNone(rows_d2["v_ch2_live"]["views"])
            self.assertNotIn("v_ch2_exp", rows_d2)  # aged past 60 days on day2
            self.assertEqual(doc2["daily_views"]["missing_views_count"], 4)  # v_ok, v_no_vc, v_blank_vc, v_ch2_live

    def test_daily_views_respects_1500_quota_cap_and_records_gap_as_missing(self):
        day1 = dt.datetime(2026, 12, 26, 6, 40, 0, tzinfo=dt.timezone.utc)
        day2 = dt.datetime(2026, 12, 27, 6, 40, 0, tzinfo=dt.timezone.utc)
        cid = "UCcap000000000000000001"
        pl = "UUcap000000000000000001"
        pub = mt.iso_utc(day1 - dt.timedelta(days=5))

        wl = {
            "channels": [{"id": cid, "title": "Cap WW2", "niche": "ww2", "tier": "rising", "subscribers": 2000, "uploads_playlist": pl}],
            "daily_view_tracking": {
                "name": "ww2_small_rise_panel",
                "window_days": 60,
                "min_duration_seconds": 240,
                "channels": [{"id": cid, "title": "Cap WW2", "uploads_playlist": pl, "reason": "test"}],
            },
        }

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            wl_path = root / "watchlist.json"
            wl_path.write_text(json.dumps(wl))
            # Seed day 1 with one known long film.
            mt.write_daily_view_rows(
                root / "daily_views",
                "2026-12-26",
                [{"video_id": "v_known", "channel_id": cid, "published_at": pub, "seconds": 900, "views": 1200}],
            )

            # Day 2 starts with 1,499 of 1,500 daily units already consumed (only 1 unit left).
            qpath = root / "quota.json"
            qpath.write_text(json.dumps({
                "schema_version": 1,
                "daily_cap": 1500,
                "days": {"2026-12-27": {"used": 1499, "cap": 1500, "by_endpoint": {"videos.list": 1499}}},
            }))
            q2 = mt.QuotaGuard(daily_cap=1500, allow_search=False, state_path=qpath, today="2026-12-27")
            fake2 = _FakeYouTubeClient(
                quota=q2,
                pages_by_playlist={pl: [[_pl_item("v_known", pub)], [_pl_item("v_page2", pub)]]},
                videos_by_id={"v_known": _video_item("v_known", cid, pub, duration_iso="PT15M", views="1800")},
            )
            doc2 = mt.run_daily(watchlist_path=wl_path, market_dir=root, client=fake2, now=day2, quota_guard=q2)
            # Never exceeds 1,500 cap; flags cap_hit; records v_known as missing (None), never 0.
            self.assertLessEqual(q2.used, 1500)
            self.assertEqual(doc2["quota"]["used"], 1500)
            self.assertTrue(doc2["daily_views"]["cap_hit"])
            rows_d2 = [r for r in mt.load_daily_view_rows(root / "daily_views") if r["date"] == "2026-12-27"]
            self.assertEqual(len(rows_d2), 1)
            self.assertEqual(rows_d2[0]["video_id"], "v_known")
            self.assertIsNone(rows_d2[0]["views"])

    def test_daily_views_never_rolled_into_weekly_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            daily_dir = root / "daily"
            daily_views_dir = root / "daily_views"
            weekly_dir = root / "weekly"
            daily_dir.mkdir()
            (daily_dir / "2026-10-27.json").write_text(json.dumps({"date": "2026-10-27", "quota": {"used": 100}, "breakouts": [], "farms": []}))
            csv_path = mt.write_daily_view_rows(
                daily_views_dir,
                "2026-10-27",
                [{"video_id": "v_old", "channel_id": "UC1", "published_at": "2026-10-20T12:00:00Z", "seconds": 600, "views": 2500}],
            )
            before = csv_path.read_text()

            written = mt.rollup_daily_snapshots(daily_dir=daily_dir, weekly_dir=weekly_dir, today=dt.date(2026, 12, 26), keep_days=14)
            self.assertEqual(len(written), 1)
            self.assertFalse((daily_dir / "2026-10-27.json").exists())
            self.assertTrue(csv_path.is_file())
            self.assertEqual(csv_path.read_text(), before)
            self.assertNotIn("v_old", written[0].read_text())


if __name__ == "__main__":
    unittest.main()
