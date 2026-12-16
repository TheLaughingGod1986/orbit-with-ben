"""Withdrawn approvals must never become automatic delivery work (J5519)."""
import copy
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import approved_deliver as ad
import channels
import video_tracker as vt

NOW = datetime(2026, 12, 11, 18, tzinfo=timezone.utc)


def records(status="blocked"):
    ask = {"card": "WW2:014", "channel": "WW2", "number": "014", "type": "long",
           "title": "Dambusters", "what": "Watch Dambusters", "version": "v08",
           "file": "test/dambusters_v08.mp4"}
    source = {"id": "J5431", "repo": "ww2", "film": "014", "status": "done", "awaits_ben": ask}
    delivery = {"id": "J5515", "repo": "ww2", "status": status,
                "approved_from": {**ask, "job": "J5431", "okAt": "2026-12-11T16:54:25Z"},
                "board_ok": {"id": "WW2-014", "version": "v08", "at": "2026-12-11T16:54:25Z", "handled": True},
                "history": [{"at": "2026-12-11T17:00:00Z", "what": "cancelled: withdrawn approval"}]}
    checks = {"WW2-014": {"verdict": "ok", "version": "v08", "at": "2026-12-11T16:54:25Z"}}
    return [source, delivery], checks


class RevokedApproval(unittest.TestCase):
    def setUp(self):
        self.docs = {slug: [] for slug in channels.slugs()}
        self.docs["ww2"] = [{"film": "014", "title": "Dambusters"}]
        # No live files, network, Git history, listing or media operations in these fixtures.
        self.patches = [patch("uat_outlook.attach_all"), patch.object(vt, "folder_titles", return_value={}),
                        patch.object(vt, "snapshot_titles", return_value={}),
                        patch.object(vt, "snapshot_slots", return_value={}),
                        patch.object(vt, "public_index", return_value=({}, ""))]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)

    def build(self, jobs, checks, **kw):
        return vt.build_videos(documents=self.docs, briefs={}, jobs=[j for j in jobs if j["status"] in vt.LIVE_STATUSES],
                               alljobs=jobs, checks=checks, uploads={}, files={}, public={}, titles={},
                               scheduled_titles={}, scheduled_slots={}, asks=vt.ask_entries(jobs),
                               approved=vt.approved_entries(jobs), now=kw.pop("now", NOW),
                               overrides=kw.pop("overrides", {"lanes": {"WW2:014": "changes"}}), **kw)["videos"]

    def test_hold_wins_over_ask_oks_and_approval_metadata_after_retention(self):
        for status in ("blocked", "cancelled"):
            for days in (0, 4, 30):
                for handled in (False, True):
                    with self.subTest(status=status, days=days, handled=handled):
                        jobs, checks = records(status)
                        if not handled:
                            jobs[1].pop("board_ok")
                        before = copy.deepcopy((jobs, checks))
                        videos = self.build(jobs, checks, now=NOW + timedelta(days=days))
                        card = next(v for v in videos if v["key"] == "WW2:014")
                        self.assertEqual(card["lane"], "changes")
                        self.assertNotIn("approved", card)
                        self.assertEqual(card["check"]["verdict"], "ok")  # original evidence retained
                        self.assertEqual(ad.passed_candidates(videos), [])
                        self.assertEqual((jobs, checks), before)
                        with patch.object(ad.lp, "for_video", return_value={"complete": True}):
                            self.assertEqual(ad.plan_actions(videos, jobs, now=NOW), [])

    def test_a_fresh_cut_after_the_hold_is_cleared_goes_to_ben_not_to_upload(self):
        # 16 Dec 2026: the hold was cleared for v11. The withdrawn v08 OK must not approve v09-v11; v11 waits for Ben.
        jobs, checks = records("cancelled")
        base = {"card": "WW2:014", "channel": "WW2", "number": "014", "type": "long", "title": "Dambusters"}
        jobs.append({"id": "J5504", "repo": "ww2", "film": "014", "status": "done", "awaits_ben": [
            dict(base, what="v09", version="v09", file="test/dambusters_final_v09.mp4"),
            dict(base, what="v10", version="v10", file="test/dambusters_final_v10.mp4"),
            dict(base, what="v11", version="v11", file="test/dambusters_final_v11.mp4")]})
        videos = self.build(jobs, checks, overrides={})
        card = next(v for v in videos if v["key"] == "WW2:014")
        self.assertEqual((card["lane"], card["readyFor"], card["version"]), ("ready", "Ben", "v11"))
        self.assertNotIn("approved", card)
        self.assertEqual(ad.passed_candidates(videos), [])
        with patch.object(ad.lp, "for_video", return_value={"complete": True}):
            self.assertEqual(ad.plan_actions(videos, jobs, now=NOW), [])

    def test_board_audit_does_not_demand_a_revoked_approval_card(self):
        import board_check
        jobs, checks = records()
        videos = self.build(jobs, checks)
        with patch.object(board_check, "file_on_mini", return_value=True):
            report = board_check.check(jobs, {"tracker": {"videos": videos}, "checks": checks},
                                       site_status=lambda *a, **kw: 200, files={})
        self.assertFalse(any("approved J5515" in p for p in report["problems"]))

    def test_hold_applies_to_overlay_only_card_alias(self):
        self.docs["ww2"] = []
        jobs, checks = records()
        videos = self.build(jobs, checks)
        cards = [v for v in videos if "WW2:014" in (v.get("aliases") or [])]
        self.assertTrue(cards)
        self.assertTrue(all(v["lane"] == "changes" for v in cards))
        self.assertTrue(all(v["approvalHold"]["card"] == "WW2:014" for v in cards))
        # Handled source asks disappear; approval-only cards must keep the alias too.
        self.assertTrue(any(":OK:" in v["key"] for v in cards))

    def test_other_approvals_and_explicit_hold_removal_still_work(self):
        jobs, checks = records()
        videos = self.build(jobs, checks, overrides={})
        self.assertEqual(next(v for v in videos if v["key"] == "WW2:014")["lane"], "approved")
        jobs[1]["approved_from"]["card"] = "WW2:015"
        videos = self.build(jobs, checks)
        other = next(v for v in videos if v.get("approved"))
        self.assertEqual(other["lane"], "approved")
        self.assertNotIn("approvalHold", other)

    def test_real_live_and_scheduled_state_survives(self):
        for state in ("live", "scheduled"):
            with self.subTest(state=state):
                jobs, checks = records()
                videos = self.build(jobs, checks)
                card = next(v for v in videos if v["key"] == "WW2:014")
                yt = {"videoId": "test-id", "state": state, "privacy": "public" if state == "live" else "private",
                      "publishAt": "2026-12-19T17:00:00Z"}
                card["youtube"] = copy.deepcopy(yt)
                vt.enforce_approval_holds(videos, {"lanes": {"WW2:014": "changes"}})
                self.assertEqual(card["lane"], "done")
                self.assertEqual(card["youtube"], yt)
                self.assertEqual(ad.plan_actions(videos, jobs, now=NOW), [])

    def test_delivery_reads_supplied_root_overrides_and_never_creates_or_unblocks(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / "05_Analytics/kanban/video_overrides.json"
            p.parent.mkdir(parents=True)
            p.write_text(json.dumps({"lanes": {"WW2:014": "changes"}}))
            with patch.object(ad, "load_documents", return_value=self.docs), \
                 patch.object(ad, "load_briefs", return_value={}), \
                 patch.object(vt, "uploads_index", return_value={}), \
                 patch.object(vt, "OVERRIDES", root / "wrong-root.json"), \
                 patch.object(ad.lp, "for_video", return_value={"complete": True}):
                for status in ("blocked", "cancelled"):
                    for days in (0, 4, 30):
                        with self.subTest(status=status, days=days):
                            jobs, checks = records(status)
                            videos = ad.load_delivery_videos(root, jobs, now=NOW + timedelta(days=days), checks=checks)
                            self.assertEqual(next(v for v in videos if v["key"] == "WW2:014")["lane"], "changes")
                            self.assertEqual(ad.plan_actions(videos, jobs, root=root, now=NOW), [])


if __name__ == "__main__":
    unittest.main()
