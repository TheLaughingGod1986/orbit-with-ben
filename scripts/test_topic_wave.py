#!/usr/bin/env python3
"""Fixture tests for topic_wave.py (no network, no quota)."""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest
import subprocess
import concurrent.futures
import topic_research as workflow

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
for i in range(4, 11):
    VIDEOS[f"g{i}"] = vid(f"g{i}", "P-39 history", 100, 900, 5000, "big")

CHANNELS = {"small": 5_000, "big": 500_000, "mid": 20_000, "tiny": 400, "hidden": None}


REVIEW = {"reviewedBy": "tester", "reviewedAt": "2026-12-22"}


def bound(result):
    return tw.bind_evidence(result, "WW2:024", {"phrases": result["phrases"], "pattern": result["pattern"],
        "gapPhrase": result["gapPhrase"], "exclude": result["exclude"], **REVIEW})


def write_scores(result, topic, path, now=None, evidence=None):
    """Legacy fixtures: give rows their phrase and the read an evidence file, as a reviewed write needs."""
    if path.exists() and result.get("topic") == topic and result.get("topicResearch"):
        doc = json.loads(path.read_text())
        for row in doc.get("items", []):
            if row.get("id") == topic and "phrase" not in row and result.get("phrases"):
                row["phrase"] = result["phrases"][0]
        path.write_text(json.dumps(doc))
    if evidence is None:
        evidence = path.with_name("evidence.json")
        evidence.write_text(json.dumps(result))
    return tw.write_scores(result, topic, path, now=now, evidence=evidence)


class FakeClient:
    def __init__(self, ledger):
        self.ledger, self.calls = ledger, []

    def search(self, q, order, n, after=None, duration="any"):
        self.ledger.consume("search.list", 100)
        self.calls.append((order, duration))
        return {"viewCount": ["w1", "w2", "w3", "w4", "w5", "w6", "w7"], "date": ["r1", "r2", "r3"],
                "relevance": ["g1", "g2", "g3"] + [f"g{i}" for i in range(4, 11)]}[order]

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
        self.assertEqual([v["id"] for v in r["videos"]["wave"]], ["w1", "w2"])
        self.assertEqual(r["wave"]["hits"], 2)
        self.assertEqual(r["wave"]["views"], 540_000)
        self.assertEqual(r["wave"]["small"], 1)          # hidden subs never count as small
        self.assertEqual(r["wave"]["langUnknown"], 1)
        self.assertEqual(r["rivals"]["count"], 2)
        self.assertTrue(r["rivals"]["bigChannel"])
        self.assertEqual(r["rivals"]["bigChannelUntil"], "2026-12-26")
        self.assertEqual(r["gap"]["weak"], 2)            # g1 old, g3 off topic; g2 strong
        self.assertEqual(r["quotaUsedToday"], 502)

    def test_exclude_strikes_video(self):
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], r"p-?39|airacobra", exclude={"w1", "g2"}, now=NOW)
        self.assertEqual(r["wave"]["hits"], 1)
        self.assertEqual(r["gap"]["weak"], 3)

    def test_rescore_offline(self):
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], r"p-?39|airacobra", now=NOW)
        used = self.ledger.used()
        r2 = tw.rescore(json.loads(json.dumps(r)), r"airacobra", {"w5"})
        self.assertEqual([v["id"] for v in r2["videos"]["wave"]], ["w1"])
        self.assertEqual(r2["gap"]["weak"], 10)          # g2 'Bell P-39 history' now off topic
        self.assertEqual(self.ledger.used(), used)

    def test_exact_window_boundaries_are_not_rounded_in(self):
        for days, group in ((90.01, "wave"), (7.01, "rivals")):
            v = vid("edge", "P-39", days, 600, 50000, "small")
            row = tw.video_row(v, {"small": 5000}, __import__("re").compile("P-39"), NOW)
            result = tw.summarise([row], [row], [], set(), NOW, "P-39")
            self.assertEqual(result["wave"]["hits"] if group == "wave" else result["rivals"]["count"], 0)

    def test_cli_preserves_existing_evidence_before_read(self):
        from unittest.mock import patch
        out = self.tmp / "saved.json"
        out.with_suffix(".md").write_text("original evidence")
        with patch.object(tw, "Client") as client, self.assertRaises(SystemExit):
            tw.main(["--topic", "WW2:024", "--out", str(out)])
        client.assert_not_called()
        self.assertFalse(out.exists())
        self.assertEqual(out.with_suffix(".md").read_text(), "original evidence")

    def test_search_continuation_records_pages_and_exhaustion(self):
        from unittest.mock import Mock
        client = object.__new__(tw.Client)
        client.max_search_pages = 3
        client._get = Mock(side_effect=[
            {"items": [{"id": {"videoId": "a"}}], "nextPageToken": "next"},
            {"items": [{"id": {"videoId": "b"}}]}])
        self.assertEqual(client.search("p-39", "date", 50), ["a", "b"])
        self.assertFalse(client.search_has_more)
        self.assertEqual(len(client.search_history[0]["pages"]), 2)
        self.assertEqual(client._get.call_count, 2)

    def test_search_page_limit_retains_incomplete_flag(self):
        from unittest.mock import Mock
        client = object.__new__(tw.Client)
        client.max_search_pages = 2
        client._get = Mock(return_value={"items": [], "nextPageToken": "next"})
        self.assertEqual(client.search("p-39", "date", 50), [])
        self.assertTrue(client.search_has_more)
        self.assertEqual(client._get.call_count, 2)
        client._get.reset_mock()
        client.search("p-39", "relevance", 10)
        self.assertEqual(client._get.call_count, 1)
        self.assertFalse(client.search_has_more)

    def test_multipage_plan_refused_before_any_api_call(self):
        client = FakeClient(self.ledger)
        client.max_search_pages = 4
        result = tw.run(client, self.ledger, ["p-39", "p39"], "p-39", now=NOW)
        self.assertFalse(result["complete"])
        self.assertEqual(client.calls, [])
        self.assertEqual(self.ledger.used(), 0)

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
            write_scores(r, "WW2:024", self.tmp / "none.json")

    def test_cap_never_above_3000_and_search_only_listed_endpoints(self):
        self.assertEqual(tw.QuotaLedger(self.tmp / "x.json", cap=9999).cap, 3000)
        with self.assertRaises(tw.QuotaExhausted):
            self.ledger.consume("playlistItems.insert", 50)

    def test_corrupt_ledger_fails_closed(self):
        self.ledger.path.write_text("broken json")
        with self.assertRaises(tw.QuotaExhausted):
            self.ledger.consume("search.list", 100)
        self.assertEqual(self.ledger.path.read_text(), "broken json")

    def test_invalid_quota_schema_fails_closed(self):
        for value in ({}, [], "", [1], {"days": {}}, {"schemaVersion": 1, "days": {"today": {"used": -1, "byEndpoint": {}}}},
                      {"schemaVersion": 1, "days": {"today": {"used": 100, "byEndpoint": {}}}}):
            text = json.dumps(value)
            self.ledger.path.write_text(text)
            with self.assertRaises(tw.QuotaExhausted):
                self.ledger.used()
            self.assertEqual(self.ledger.path.read_text(), text)

    def test_incorrect_endpoint_cost_refused(self):
        for cost in (0, -100, 1, True, 100.0):
            with self.assertRaises(tw.QuotaExhausted):
                self.ledger.consume("search.list", cost)
        self.assertEqual(self.ledger.used(), 0)

    def test_incomplete_coverage_preserves_scorecard(self):
        scores = self.tmp / "scores.json"
        scores.write_text('{"items": []}')
        with self.assertRaises(ValueError):
            write_scores({"complete": True, "coverageComplete": False}, "WW2:024", scores)
        self.assertEqual(scores.read_text(), '{"items": []}')

    def test_quota_day_is_pacific(self):
        self.assertEqual(tw.quota_day(dt.datetime(2026, 12, 23, 5, 0, tzinfo=dt.timezone.utc)), "2026-12-22")

    def test_write_scores(self):
        scores = self.tmp / "scores.json"
        scores.write_text(json.dumps({"rules": {"busyPass": 3, "busyNear": 6}, "items": [
            {"id": "WW2:024", "air": "2026-12-24", "score": {"at": "x"}, "laneChecks": [{"at": "2026-12-01", "lane": "green"}],
             "other": 1}, {"id": "WW2:025"}]}))
        r = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], r"p-?39|airacobra", now=NOW)
        write_scores(bound(r), "WW2:024", scores, now=NOW)
        write_scores(bound(r), "WW2:024", scores, now=NOW)   # same-day rerun replaces, not duplicates
        row = json.loads(scores.read_text())["items"][0]
        self.assertEqual(row["other"], 1)
        self.assertEqual(row["wave"]["hits"], 2)
        self.assertEqual(row["apiGap"]["weak"], 2)
        self.assertEqual(row["score"]["at"], "x")
        self.assertEqual(len(row["laneChecks"]), 2)
        self.assertEqual(row["laneChecks"][-1]["lane"], "red")   # 100k+ channel
        self.assertEqual(row["laneChecks"][-1]["daysBefore"], 2)

    def test_concurrent_quota_reservations(self):
        script = """import sys
from pathlib import Path
from topic_wave import QuotaLedger, QuotaExhausted
q=QuotaLedger(Path(sys.argv[1]))
for _ in range(20):
 try: q.consume('search.list',100)
 except QuotaExhausted: break
"""
        def worker(_):
            return subprocess.run([sys.executable, "-c", script, str(self.tmp / "parallel.json")],
                                  cwd=pathlib.Path(tw.__file__).parent, capture_output=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(worker, range(4)))
        self.assertTrue(all(r.returncode == 0 for r in results), [r.stderr for r in results])
        self.assertEqual(tw.QuotaLedger(self.tmp / "parallel.json").used(), 3000)

    def test_full_wave_page_and_missing_metadata_prevent_write(self):
        class Full(FakeClient):
            def search(self, q, order, *args):
                ids = super().search(q, order, *args)
                return [f"absent{i}" for i in range(50)] if order == "viewCount" else ids
        r = tw.run(Full(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)
        self.assertFalse(r["coverageComplete"])
        self.assertFalse(r["coverage"]["wave"]["complete"])
        self.assertTrue(r["coverage"]["rivals"]["complete"] and r["coverage"]["gap"]["complete"])
        self.assertTrue(any("metadata missing" in n for n in r["notes"]))
        scores = self._scores()
        row = write_scores(bound(r), "WW2:024", scores, now=NOW)
        self.assertEqual(row["_written"], ["apiGap", "laneChecks"])
        saved = json.loads(scores.read_text())["items"][0]
        self.assertEqual(saved["wave"], {"at": "2026-11-01", "hits": 9})   # bounded wave never overwrites
        self.assertEqual(saved["gap"], {"weak": 1})                       # browser gap untouched

    def _scores(self):
        scores = self.tmp / "scores-partial.json"
        scores.write_text(json.dumps({"rules": {"busyPass": 3, "busyNear": 6}, "items": [
            {"id": "WW2:024", "air": "2026-12-24", "wave": {"at": "2026-11-01", "hits": 9}, "gap": {"weak": 1},
             "laneChecks": [{"at": "2026-12-01", "lane": "green"}]}]}))
        return scores

    def _full_wave(self, low_views):
        """viewCount page of 50 with nextPageToken; the lowest result has low_views."""
        extra = {f"f{i}": vid(f"f{i}", "P-39 film", 30, 900, 100_000 if i < 49 else low_views, "small") for i in range(50)}
        class FullFloor(FakeClient):
            def search(self, q, order, *args):
                ids = super().search(q, order, *args)
                self.search_has_more = order == "viewCount"
                return list(extra) if order == "viewCount" else ids
            def videos_by_ids(self, ids):
                self.ledger.consume("videos.list", 1)
                return [extra.get(i) or VIDEOS[i] for i in ids if i in extra or i in VIDEOS]
        return tw.run(FullFloor(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)

    def test_full_wave_page_below_view_floor_stays_bounded(self):
        r = self._full_wave(5_000)
        self.assertFalse(r["coverage"]["wave"]["complete"])
        self.assertTrue(any("pending continuation" in n for n in r["notes"]))
        self.assertEqual(r["wave"]["hits"], 49)

    def test_full_wave_page_near_view_floor_is_bounded(self):
        r = self._full_wave(15_000)      # under 30k but inside the order-inversion margin: not proof
        self.assertFalse(r["coverage"]["wave"]["complete"])

    def test_full_wave_page_above_view_floor_is_bounded(self):
        r = self._full_wave(31_000)
        self.assertFalse(r["coverage"]["wave"]["complete"])
        self.assertTrue(any("pending continuation" in n for n in r["coverage"]["wave"]["notes"]))
        row = write_scores(bound(r), "WW2:024", self._scores(), now=NOW)
        self.assertNotIn("wave", row["_written"])
        self.assertIn("wave", row["_skipped"])

    def test_uncertain_rival_skips_lane_but_writes_wave_and_rescore_clears_it(self):
        class Unknown(FakeClient):
            def videos_by_ids(self, ids):
                result = super().videos_by_ids(ids)
                return [dict(v, snippet={k: val for k, val in v["snippet"].items() if k != "defaultAudioLanguage"})
                        if v["id"] == "r2" else v for v in result]
        r = tw.run(Unknown(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)
        self.assertFalse(r["coverage"]["rivals"]["complete"])
        self.assertIn("r2", r["coverage"]["rivals"]["notes"][0])
        scores = self._scores()
        row = write_scores(bound(r), "WW2:024", scores, now=NOW)
        self.assertEqual(row["_written"], ["wave", "apiGap"])
        self.assertEqual(json.loads(scores.read_text())["items"][0]["laneChecks"], [{"at": "2026-12-01", "lane": "green"}])
        struck = tw.rescore(r, exclude={"r2"})      # a person strikes the uncertain one out: lane can now be written
        self.assertTrue(struck["coverage"]["rivals"]["complete"])
        self.assertTrue(struck["coverageComplete"])

    def test_older_saved_read_without_components_uses_overall_flag(self):
        self.assertFalse(any(c["complete"] for c in tw.coverage_of({"coverageComplete": False}).values()))
        self.assertTrue(all(c["complete"] for c in tw.coverage_of({"coverageComplete": True}).values()))

    def test_unknown_rival_is_not_a_green_lane(self):
        class Unknown(FakeClient):
            def videos_by_ids(self, ids):
                result = super().videos_by_ids(ids)
                return [dict(v, snippet={k: val for k, val in v["snippet"].items() if k != "defaultAudioLanguage"})
                        if v["id"] == "r2" else v for v in result]
        r = tw.run(Unknown(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)
        self.assertFalse(r["coverageComplete"])
        self.assertEqual(r["rivals"]["count"], 1)

    def test_next_page_token_blocks_write_even_on_short_page(self):
        class Paged(FakeClient):
            search_has_more = True
        r = tw.run(Paged(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)
        self.assertFalse(r["coverageComplete"])

    def test_corrupt_ledger_returns_clean_stop_before_api(self):
        self.ledger.path.write_text("[]")
        client = FakeClient(self.ledger)
        result = tw.run(client, self.ledger, ["p-39"], "p-39", now=NOW)
        self.assertFalse(result["complete"])
        self.assertEqual(client.calls, [])

    def test_workflow_preserves_existing_evidence_before_read(self):
        out = self.tmp / "out"
        out.mkdir()
        (out / "WW2-024.json").write_text("original")
        tasks = workflow.plan({"items": [{"id": "WW2:024", "topicResearch": {
            "phrases": ["p-39"], "pattern": "p-39"}}]}, NOW.date(), "weekly")
        client = FakeClient(self.ledger)
        with self.assertRaises(ValueError):
            workflow.execute(tasks, client, self.ledger, out, NOW)
        self.assertEqual(client.calls, [])
        self.assertEqual((out / "WW2-024.json").read_text(), "original")

    def test_workflow_deadline_priority_and_milestones(self):
        doc = {"items": [
            {"id": "weekly", "topicResearch": {"phrases": ["p-39"], "pattern": "p-39"}},
            {"id": "two", "air": "2026-12-24", "laneChecks": [{"at": "2026-12-17"}]},
            {"id": "seven", "air": "2026-12-29"},
            {"id": "done", "air": "2026-12-24", "wave": {"at": "2026-12-22"}, "laneChecks": [{"at": "2026-12-22"}]},
            {"id": "past", "air": "2026-12-21"}]}
        tasks = workflow.plan(doc, NOW.date(), "weekly")
        self.assertEqual([t["topic"] for t in tasks], ["two", "seven", "weekly"])
        self.assertEqual([t["topic"] for t in workflow.plan(doc, NOW.date(), "due")], ["two", "seven"])

    def test_workflow_budget_defers_without_score_changes(self):
        config = {"phrases": ["p-39"], "pattern": "p-39"}
        tasks = workflow.plan({"items": [{"id": "lane", "air": "2026-12-24", "topicResearch": config},
                                        {"id": "weekly", "topicResearch": config}]}, NOW.date(), "weekly")
        ledger = tw.QuotaLedger(self.tmp / "small-budget.json", cap=500, now=NOW)
        client = FakeClient(ledger)
        result = workflow.execute(tasks, client, ledger, self.tmp / "out", NOW)
        self.assertEqual(result[0]["status"], "quota deferred")
        self.assertEqual(result[1]["status"], "deferred behind quota stop")
        self.assertEqual(client.calls, [])

    def test_low_result_cannot_bound_unseen_qualifier(self):
        first = self._full_wave(5000)
        self.assertEqual(first["wave"]["hits"], 49)
        self.assertFalse(first["coverage"]["wave"]["complete"])
        # A later search page can contain a qualifying result despite the earlier low count.
        later = tw.video_row(vid("later", "P-39", 2, 900, 50000, "small"),
                             {"small": 5000}, __import__("re").compile("P-39"), NOW)
        observed = tw.summarise(first["raw"]["wave"] + [later], [], [], set(), NOW, "P-39")
        self.assertEqual(observed["wave"]["hits"], 50)
        row = write_scores(bound(first), "WW2:024", self._scores())
        self.assertEqual(row["wave"]["hits"], 9)
        self.assertEqual(row["_written"], ["apiGap", "laneChecks"])

    def test_topic_mismatch_and_unbound_evidence_leave_file_unchanged(self):
        result = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        path = self._scores()
        before = path.read_bytes()
        for bad in ({**result, "topic": "WW2:027"}, {**result, "topic": None},
                    {**result, "topicResearch": None}, {**result, "pattern": "japanese|zero"}):
            with self.assertRaises(ValueError):
                tw.write_scores(bad, "WW2:024", path, evidence=path)
            self.assertEqual(path.read_bytes(), before)

    def test_shared_config_validation_and_workflow_topic_binding(self):
        config = {"phrases": ["japanese zero"], "pattern": "japanese zero|a6m", "exclude": ["r2"]}
        row = {"id": "WW2:026", "topicResearch": config}
        loaded = tw.load_config(row)
        task = workflow.plan({"items": [row]}, NOW.date(), "weekly")[0]
        self.assertEqual(task["config"], loaded)
        workflow.execute([task], FakeClient(self.ledger), self.ledger, self.tmp / "out", NOW)
        saved = json.loads((self.tmp / "out/WW2-026.json").read_text())
        self.assertEqual(saved["topic"], "WW2:026")
        self.assertEqual(saved["pattern"], config["pattern"])
        self.assertEqual(saved["exclude"], ["r2"])
        for invalid in ({}, {"phrases": ["japanese zero"]}, {**config, "exclude": "r2"}):
            with self.assertRaises(ValueError):
                tw.validate_config(invalid)

    def test_cli_requires_reviewed_config_before_api_or_write(self):
        from unittest.mock import patch
        path = self._scores()
        with patch.object(tw, "Client") as client, self.assertRaises(SystemExit):
            tw.main(["--topic", "WW2:024", "--scores", str(path), "--write"])
        client.assert_not_called()

    def test_cli_direct_uses_reviewed_config_and_preserves_exclusions(self):
        from unittest.mock import patch
        config = {"phrases": ["p-39"], "pattern": "p-39|airacobra", "exclude": ["r2"]}
        path = self._scores()
        doc = json.loads(path.read_text())
        doc["items"][0]["topicResearch"] = config
        path.write_text(json.dumps(doc))
        out = self.tmp / "direct.json"
        with patch.object(tw, "QuotaLedger", return_value=self.ledger), patch.object(tw, "Client", FakeClient):
            self.assertEqual(tw.main(["--topic", "WW2:024", "--scores", str(path), "--exclude", "w1", "--out", str(out)]), 0)
        saved = json.loads(out.read_text())
        self.assertEqual(saved["topic"], "WW2:024")
        self.assertEqual(saved["exclude"], ["r2", "w1"])
        self.assertEqual(saved["pattern"], config["pattern"])

    def test_explicit_legacy_migration_preserves_original_and_timestamp(self):
        saved = tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)
        # Historical heuristic claimed complete despite a continuation token.
        saved["coverage"]["wave"] = {"complete": True, "notes": []}
        saved["searchPages"] = [{"order": "viewCount", "pages": [{"hasMore": True}]}]
        source = self.tmp / "legacy.json"
        source.write_text(json.dumps(saved))
        before = source.read_bytes()
        migrated = tw.migrate_evidence(saved, source, "WW2:024", {
            "phrases": ["p-39"], "pattern": "p-39", "exclude": ["r2"]}, "J6838 fixture review")
        self.assertEqual(source.read_bytes(), before)
        self.assertEqual(migrated["readAt"], saved["readAt"])
        self.assertFalse(migrated["coverage"]["wave"]["complete"])
        self.assertEqual(migrated["topic"], "WW2:024")
        self.assertIn("sha256", migrated["migration"])
        with self.assertRaises(ValueError):
            tw.bind_evidence(migrated, "WW2:027", migrated["topicResearch"])
        with self.assertRaises(ValueError):
            tw.migrate_evidence(saved, source, "WW2:024", {"phrases": ["other"], "pattern": "other"}, "review")

    def test_missing_gap_metadata_does_not_replace_advisory_gap(self):
        class MissingGap(FakeClient):
            def videos_by_ids(self, ids):
                return [v for v in super().videos_by_ids(ids) if v["id"] != "g1"]
        result = bound(tw.run(MissingGap(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        path = self._scores()
        doc = json.loads(path.read_text())
        doc["items"][0]["apiGap"] = {"weak": 99}
        path.write_text(json.dumps(doc))
        row = write_scores(result, "WW2:024", path)
        self.assertEqual(row["_written"], ["wave", "laneChecks"])
        self.assertEqual(row["apiGap"], {"weak": 99})

    def test_cli_rescore_rejects_other_topic_before_mutation(self):
        from unittest.mock import patch
        result = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        source = self.tmp / "bound.json"
        source.write_text(json.dumps(result))
        path = self._scores()
        before = path.read_bytes()
        config = self.tmp / "config.json"
        config.write_text(json.dumps({"WW2:027": {"phrases": ["pby catalina"], "pattern": "catalina"}}))
        with patch.object(tw, "Client") as client, self.assertRaises(SystemExit):
            tw.main(["--topic", "WW2:027", "--scores", str(path), "--config", str(config),
                     "--rescore", str(source), "--write"])
        client.assert_not_called()
        self.assertEqual(path.read_bytes(), before)

    def test_external_config_overrides_row_consistently(self):
        row = {"id": "WW2:026", "topicResearch": {"phrases": ["zero"], "pattern": "zero"}}
        external = {"WW2:026": {"phrases": ["japanese zero"], "pattern": "japanese zero|a6m", "exclude": ["x"]}}
        config = tw.load_config(row, external)
        self.assertEqual(config["phrases"], ["japanese zero"])
        tasks = workflow.plan({"items": [{**row, "topicResearch": external[row["id"]]}]}, NOW.date(), "weekly")
        self.assertEqual(tasks[0]["config"], config)



    # ---- J6838 Chief fixes (PR 2229 merged read-only, 23 Dec) ----
    def _reviewed_write(self, result, rows_extra=None, evidence_name="ev.json"):
        path = self.tmp / "s6838.json"
        row = {"id": "WW2:024", "phrase": "p-39", "air": "2026-12-30", **(rows_extra or {})}
        path.write_text(json.dumps({"updatedAt": "2026-12-01", "rules": {"busyPass": 3, "busyNear": 6}, "items": [row]}))
        ev = self.tmp / evidence_name
        ev.write_text(json.dumps(result))
        return path, ev

    def test_fix1_older_read_never_replaces_newer(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        path, ev = self._reviewed_write(r, {"wave": {"at": "2026-12-23", "hits": 9}, "apiGap": {"at": "2026-12-23"},
            "laneChecks": [{"at": "2026-12-23", "lane": "red", "source": "vidiq"}, {"at": "2026-12-01", "lane": "green"}]})
        before = path.read_bytes()
        row = tw.write_scores(r, "WW2:024", path, now=NOW, evidence=ev)
        self.assertEqual(row["_written"], [])
        self.assertIn("wave", row["_skipped"]); self.assertIn("apiGap", row["_skipped"]); self.assertIn("laneChecks", row["_skipped"])
        self.assertEqual(path.read_bytes(), before)

    def test_fix1_same_day_other_source_refused_and_checks_in_date_order(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        path, ev = self._reviewed_write(r, {"laneChecks": [{"at": "2026-12-22", "lane": "amber", "source": "vidiq"}]})
        self.assertIn("laneChecks", tw.write_scores(r, "WW2:024", path, now=NOW, evidence=ev)["_skipped"])
        path, ev = self._reviewed_write(r, {"laneChecks": [{"at": "2026-12-20", "lane": "amber", "source": "vidiq"},
                                                           {"at": "2026-12-01", "lane": "green", "source": "vidiq"}]})
        tw.write_scores(r, "WW2:024", path, now=NOW, evidence=ev)
        ats = [c["at"] for c in json.loads(path.read_text())["items"][0]["laneChecks"]]
        self.assertEqual(ats, sorted(ats)); self.assertEqual(ats[-1], "2026-12-22")

    def test_fix1_api_green_never_replaces_other_red(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        r["rivals"] = {**r["rivals"], "busyRealPerDay": 0.1, "bigChannel": False, "count": 1}
        r["rivals"].pop("bigChannelUntil", None)
        path, ev = self._reviewed_write(r, {"laneChecks": [{"at": "2026-12-20", "lane": "red", "source": "vidiq"}]})
        row = tw.write_scores(r, "WW2:024", path, now=NOW, evidence=ev)
        self.assertNotIn("laneChecks", row["_written"]); self.assertIn("confirm", row["_skipped"]["laneChecks"][0])

    def test_fix2_empty_reply_and_missing_fields_are_uncertain(self):
        class Empty(FakeClient):
            def search(self, q, order, n, after=None, duration="any"):
                self.search_history = getattr(self, "search_history", [])
                self.search_history.append({"phrase": q, "order": order, "duration": duration,
                                            "pages": [{"page": 1, "ids": [], "hasMore": False, "empty": True}]})
                self.search_has_more = False
                return []
        r = tw.run(Empty(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW)
        cov = tw.coverage_of(r)
        self.assertFalse(any(c["complete"] for c in cov.values()))
        client = tw.Client(self.ledger)
        from unittest.mock import Mock
        for reply in ({}, {"items": []}):
            client._get = Mock(return_value=reply)
            client.search("x", "viewCount", 50)
            self.assertTrue(client.search_history[-1]["pages"][0]["empty"])
        row = tw.video_row({"id": "m", "snippet": {"channelId": "c"}}, {}, __import__("re").compile("x"), NOW)
        self.assertEqual(row["missing"], ["length", "title", "published"])
        self.assertEqual(tw.missing_fields([row]), ["m"])
        saved = {"coverage": {k: {"complete": True, "notes": []} for k in ("wave", "rivals", "gap")},
                 "raw": {"wave": [{**row, "missing": []}], "rivals": [], "gap": []}}
        self.assertFalse(tw.coverage_of(saved)["wave"]["complete"])

    def test_fix3_strike_outs_recorded_with_evidence_and_big_printed(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", exclude={"g2", "w1"}, now=NOW))
        path, ev = self._reviewed_write(r)
        row = tw.write_scores(r, "WW2:024", path, now=NOW, evidence=ev)
        saved = json.loads(path.read_text())["items"][0]["strikeOuts"]
        self.assertEqual({s["id"] for s in saved}, {"g2", "w1"})
        import hashlib
        self.assertTrue(all(s["sha256"] == hashlib.sha256(ev.read_bytes()).hexdigest() and s["evidence"] == ev.name
                            and s["pattern"] == "p-39" and s["readAt"] == "2026-12-22" for s in saved))
        self.assertEqual([s["id"] for s in row["_bigStrikes"]], ["g2"])

    def test_fix4_config_must_match_row_phrase_and_carry_review(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        path, ev = self._reviewed_write(r, {"phrase": "bell airacobra"})
        with self.assertRaises(ValueError):
            tw.write_scores(r, "WW2:024", path, evidence=ev)
        for drop in ("reviewedBy", "reviewedAt"):
            cfg = dict(r["topicResearch"]); cfg.pop(drop)
            path, ev = self._reviewed_write(r)
            before = path.read_bytes()
            with self.assertRaises(ValueError):
                tw.write_scores({**r, "topicResearch": cfg}, "WW2:024", path, evidence=ev)
            self.assertEqual(path.read_bytes(), before)

    def test_fix5_one_space_layout_date_format_atomic(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39", now=NOW))
        path, ev = self._reviewed_write(r)
        tw.write_scores(r, "WW2:024", path, now=NOW, evidence=ev)
        text = path.read_text()
        self.assertTrue(text.startswith('{\n "updatedAt": "2026-12-22",'))
        self.assertEqual(text, json.dumps(json.loads(text), indent=1, ensure_ascii=False) + "\n")
        self.assertEqual([p.name for p in path.parent.iterdir() if p.name.endswith(".tmp")], [])

    def test_fix6_api_error_does_not_end_batch_and_unknown_topic_refused(self):
        class Flaky(FakeClient):
            def search(self, q, order, n, after=None, duration="any"):
                if q == "bad":
                    raise RuntimeError("search.list failed: HTTP 500")
                return super().search(q, order, n, after, duration)
        tasks = [{"topic": "A", "ready": True, "config": {"phrases": ["bad"], "pattern": "p-39"}},
                 {"topic": "B", "ready": True, "config": {"phrases": ["p-39"], "pattern": "p-39"}}]
        out = workflow.execute(tasks, Flaky(self.ledger), self.ledger, self.tmp / "batch", NOW)
        self.assertEqual([o["status"] for o in out], ["api error", "review"])
        scores = self.tmp / "s.json"
        scores.write_text(json.dumps({"items": [{"id": "WW2:024"}]}))
        with self.assertRaises(SystemExit):
            tw.main(["--topic", "WW2:999", "--scores", str(scores), "--phrase", "x", "--pattern", "x"])
        cfg = self.tmp / "cfg.json"
        cfg.write_text(json.dumps({"WW2:999": {"phrases": ["x"], "pattern": "x"}}))
        res = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("topic_research.py")),
                              "--scores", str(scores), "--config", str(cfg), "--run", "--out", str(self.tmp / "o")],
                             capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0); self.assertIn("unknown topic", res.stderr)

    def test_fix7_weekly_planner_oldest_api_read_first(self):
        cfg = {"phrases": ["p"], "pattern": "p"}
        doc = {"items": [{"id": "A", "air": "2027-02-01", "topicResearch": cfg,
                          "wave": {"at": "2026-12-10", "source": "youtube-data-api"}},
                         {"id": "Z", "air": "2027-03-01", "topicResearch": cfg,
                          "wave": {"at": "2026-11-01", "source": "youtube-data-api"}},
                         {"id": "N", "air": "2027-04-01", "topicResearch": cfg}]}
        self.assertEqual([t["topic"] for t in workflow.plan(doc, NOW.date(), "weekly")], ["N", "Z", "A"])

    def test_report_lists_in_window_unmatched(self):
        r = bound(tw.run(FakeClient(self.ledger), self.ledger, ["p-39"], "p-39|airacobra", now=NOW))
        md = tw.markdown(r, "WW2:024")
        self.assertIn("did not match", md); self.assertIn("w6 | Spitfire story", md)


if __name__ == "__main__":
    unittest.main()
