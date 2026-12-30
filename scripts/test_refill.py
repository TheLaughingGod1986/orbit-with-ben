"""refill.py: the Mini never runs dry, and parked reviews escalate instead of sitting."""
import datetime as dt, pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jobs  # noqa: E402
import refill  # noqa: E402

T0 = dt.datetime(2026, 10, 12, 10, 0, tzinfo=dt.timezone.utc)
H = dt.timedelta(hours=1)
ITEMS = [{"key": k, "title": k, "needs": "mini", "body": "", "kind": "assembly", "every_h": 12} for k in "abcd"]


def empty():
    return {"next_id": 1, "jobs": []}


class Refill(unittest.TestCase):
    def test_tops_up_to_three_ready(self):
        d = empty()
        self.assertEqual(len(refill.do_refill(d, ITEMS, T0)), 3)
        self.assertEqual(len(refill.ready(d, T0)), 3)

    def test_parked_jobs_dont_count_as_ready_and_key_not_duplicated(self):
        d = empty()
        refill.do_refill(d, ITEMS, T0)
        for j in d["jobs"]:
            j.update(status="blocked", result="parked for Chief: x")
        added = refill.do_refill(d, ITEMS, T0 + H)
        self.assertEqual([d["jobs"][-1]["backlog"]], ["d"])
        self.assertEqual(len(added), 1)

    def test_cooldown(self):
        d = empty()
        refill.do_refill(d, ITEMS[:1], T0)
        d["jobs"][0]["status"] = "done"
        jobs.do_add(d, title="pipeline", needs="mini", body="", by="chief", at=T0)  # something is ready
        self.assertEqual(refill.do_refill(d, ITEMS[:1], T0 + H), [])
        self.assertEqual(len(refill.do_refill(d, ITEMS[:1], T0 + 13 * H)), 1)

    def test_one_scan_asks_for_the_acting_chief_once(self):
        # acting() parses the whole queue; once per Chief job it ran the Mini out of memory (Claude, 16 Nov 2026).
        from unittest.mock import patch
        d = empty()
        for i in range(5):
            jobs.do_add(d, title=f"rule {i}", needs="mini", body="", by="chief", at=T0, kind="chief")
        with patch.object(jobs.chief_relay, "acting", return_value=([], "gemini")) as acting, \
             patch.object(jobs.chief_relay, "worker_capabilities", return_value={}) as caps:
            refill.ready(d, T0)
        self.assertEqual(acting.call_count, 1)
        self.assertEqual(caps.call_count, 1)

    def test_backlog_file_is_valid(self):
        items = refill.load_backlog()
        for it in items:
            self.assertIn(it["needs"], jobs.NEEDS)
            self.assertIn(it["kind"], jobs.routing.KINDS)
            self.assertNotEqual(it["kind"], "video")  # backlog never spends on generation
        sr = next(it for it in items if it["key"] == "search-research")
        self.assertEqual(sr["needs"], "cloud")
        self.assertTrue(sr.get("cloud_only"))

    def test_refill_copies_cloud_only_and_mini_only_pins(self):
        d = empty()
        items = [
            {"key": "sr", "title": "search research", "needs": "cloud", "cloud_only": True, "body": "", "kind": "review", "every_h": 168},
            {"key": "mo", "title": "mini pinned", "needs": "mini", "mini_only": True, "body": "", "kind": "studio", "every_h": 24},
        ]
        refill.do_refill(d, items, T0)
        by_key = {j["backlog"]: j for j in d["jobs"]}
        self.assertTrue(by_key["sr"].get("cloud_only"))
        self.assertTrue(by_key["mo"].get("mini_only"))


class Escalate(unittest.TestCase):
    def test_escalates_once_after_stale_hours(self):
        d = empty()
        j = jobs.do_add(d, title="r", needs="mini", body="", by="chief", at=T0)
        j["status"] = "blocked"
        j["result"] = "parked for Chief: review"
        jobs.log(j, T0, "cursor", "blocked: parked for Chief: review")
        self.assertEqual(refill.do_escalate(d, T0 + H), [])
        self.assertEqual(len(refill.do_escalate(d, T0 + 3 * H)), 1)
        self.assertEqual(refill.do_escalate(d, T0 + 4 * H), [])

    def test_a_backlog_key_is_posted_at_most_once_a_day(self):
        d = empty()
        for i in range(2):
            j = jobs.do_add(d, title=f"r{i}", needs="mini", body="", by="refill", at=T0)
            j.update(status="blocked", result="parked for Chief: review", backlog="a")
            jobs.log(j, T0 + i * H, "cursor", "blocked: parked for Chief: review")
        self.assertEqual([j["title"] for j in refill.do_escalate(d, T0 + 3 * H)], ["r0"])
        self.assertEqual(refill.do_escalate(d, T0 + 10 * H), [])
        self.assertEqual([j["title"] for j in refill.do_escalate(d, T0 + 28 * H)], ["r1"])


class NeverEmpty(unittest.TestCase):
    def test_nothing_ready_adds_the_oldest_key_despite_cooldown(self):
        d = empty()
        refill.do_refill(d, ITEMS[:1], T0)
        d["jobs"][0]["status"] = "done"
        self.assertEqual(refill.do_refill(d, ITEMS[:1], T0 + H), [])  # too soon after its last copy, even when empty
        self.assertEqual(len(refill.do_refill(d, ITEMS[:1], T0 + 6 * H)), 1)  # cooldown waived after the floor

    def test_nothing_ready_does_not_churn_one_key_back_to_back(self):
        d = empty()
        for minutes in (0, 5, 10, 60):
            refill.do_refill(d, ITEMS[:1], T0 + dt.timedelta(minutes=minutes))
            for j in d["jobs"]:
                j["status"] = "done"
        self.assertEqual(len(d["jobs"]), 1)  # one copy in the hour, not four

    def test_nothing_ready_never_rushes_a_weekly_item(self):
        weekly = [dict(ITEMS[0], key="audit", title="audit", every_h=168)]
        d = empty()
        refill.do_refill(d, weekly + ITEMS[1:2], T0)
        for j in d["jobs"]:
            j["status"] = "done"
        refill.do_refill(d, weekly + ITEMS[1:2], T0 + H)
        self.assertEqual(d["jobs"][-1]["backlog"], "b")  # the 12 h item's cooldown is waived, the weekly audit's is not
        for j in d["jobs"]:
            j["status"] = "done"
        self.assertEqual(refill.do_refill(d, weekly, T0 + 48 * H), [])  # only weekly items left: wait for the week
        self.assertEqual(len(refill.do_refill(d, weekly, T0 + 169 * H)), 1)

    def test_live_listing_fixes_respect_strict_cooldown_when_queue_empty(self):
        items = [it for it in refill.load_backlog()
                 if it["key"] in ("owb-live-listing-fixes", "hos-live-listing-fixes")]
        self.assertEqual({it["key"] for it in items}, {"owb-live-listing-fixes", "hos-live-listing-fixes"})
        for it in items:
            self.assertGreaterEqual(it["every_h"], refill.STRICT_EVERY_H)
        d = empty()
        self.assertEqual(len(refill.do_refill(d, items, T0)), 2)
        for j in d["jobs"]:
            j["status"] = "done"
        # Even when nothing is ready (have == 0), neither listing check churns before its own time is up. Every two weeks
        # since 30 Dec 2026: the last runs all found nothing, and a new video gets its first-day check.
        for h in (6, 48, 73, items[0]["every_h"] - 1):
            self.assertEqual(refill.do_refill(d, items, T0 + h * H), [])
        self.assertEqual(len(refill.do_refill(d, items, T0 + (max(it["every_h"] for it in items) + 1) * H)), 2)

    def test_nothing_ready_and_every_key_busy_adds_nothing(self):
        d = empty()
        refill.do_refill(d, ITEMS[:2], T0)
        d["jobs"][0].update(status="blocked", result="parked for Chief: review")
        d["jobs"][1].update(status="blocked", result="Storage prerequisite: 7.8 GiB free")
        self.assertEqual(refill.do_refill(d, ITEMS[:2], T0 + 30 * H), [])

    def test_paused_item_is_never_added(self):
        d = empty()
        items = [dict(ITEMS[0], paused="pipeline full"), ITEMS[1]]
        refill.do_refill(d, items, T0)
        self.assertEqual({j["backlog"] for j in d["jobs"]}, {"b"})

    def test_backlog_has_the_weekly_audits_and_the_search_research(self):
        keys = {it["key"]: it for it in refill.load_backlog()}
        for k in ("owb-weekly-audit", "hos-weekly-audit", "search-research", "hos-search-research"):
            self.assertIn(k, keys)
        self.assertEqual(keys["owb-weekly-audit"]["every_h"], 168)
        # 30 Dec 2026: the paused ideas, script, Shorts and plate fillers were archived; none may come back as filler.
        self.assertFalse([k for k in keys if k.endswith(("-ideas", "-next-script", "-short-from-locked"))])
        for it in refill.load_backlog():
            self.assertNotIn(it["kind"], ("video", "vo"))  # never spends on generation or TTS


class OneLiveCopyPerKey(unittest.TestCase):
    """J0811: 16-21 Oct the refill added 28-30 copies of each of 15 keys, because a parked copy freed its key."""

    def later(self, status, result=""):
        d = empty()
        refill.do_refill(d, ITEMS[:1], T0)
        d["jobs"][0].update(status=status, result=result)
        jobs.do_add(d, title="pipeline", needs="cloud", body="", by="chief", at=T0)  # not Mini-ready
        return refill.do_refill(d, ITEMS[:1], T0 + 13 * H)  # past every_h, nothing ready

    def test_open_copy_holds_the_key(self):
        self.assertEqual(self.later("open"), [])

    def test_claimed_copy_holds_the_key(self):
        self.assertEqual(self.later("claimed"), [])

    def test_parked_for_chief_holds_the_key(self):
        self.assertEqual(self.later("blocked", "parked for Chief: script review"), [])

    def test_any_blocked_copy_holds_the_key(self):
        self.assertEqual(self.later("blocked", "Storage prerequisite: 7.8 GiB free"), [])

    def test_done_or_cancelled_frees_it_after_every_h(self):
        self.assertEqual(len(self.later("done", "PASS")), 1)
        self.assertEqual(len(self.later("cancelled", "duplicate")), 1)

    def test_daily_item_waits_for_yesterdays_blocked_copy(self):
        item = dict(Daily.ITEM)
        d = empty()
        day1 = dt.datetime(2026, 10, 13, 7, 0, tzinfo=dt.timezone.utc)  # 08:00 London
        self.assertEqual(len(refill.do_refill(d, [item], day1)), 1)
        d["jobs"][-1].update(status="blocked", result="parked for Chief: CTR readout")
        self.assertEqual(refill.do_refill(d, [item], day1 + 24 * H), [])


class Daily(unittest.TestCase):
    ITEM = {"key": "ctr", "title": "ctr", "needs": "mini", "body": "", "kind": "studio", "daily_at": "07:00"}

    def test_added_once_a_day_after_its_time_and_urgent(self):
        d = empty()
        early = dt.datetime(2026, 10, 13, 5, 30, tzinfo=dt.timezone.utc)   # 06:30 London
        self.assertEqual(refill.do_refill(d, [self.ITEM], early), [])
        late = early + H                                                      # 07:30 London
        added = refill.do_refill(d, [self.ITEM], late)
        self.assertEqual(len(added), 1)
        self.assertEqual(d["jobs"][-1]["urgent"], 0)
        d["jobs"][-1]["status"] = "done"
        self.assertEqual(refill.do_refill(d, [self.ITEM], late + 3 * H), [])  # same day: not again
        self.assertEqual(len(refill.do_refill(d, [self.ITEM], late + 24 * H)), 1)  # next day


class NoArbitraryHolds(unittest.TestCase):
    def test_no_start_time_can_be_set(self):
        d = empty()
        j = jobs.do_add(d, title="r", needs="mini", body="", by="chief", at=T0)
        with self.assertRaises(ValueError):
            jobs.do_add(d, title="x", needs="mini", body="", by="chief", at=T0, not_before="2026-10-12 15:00", reset="x")

class MonthlyReviews(unittest.TestCase):
    def item(self):
        return {"key":"monthly-test", "title":"Review", "needs":"mini", "body":"Read data", "monthly_on":1,"monthly_at":"09:00","start_month":"2026-11"}
    def test_calendar_catchup_even_with_full_queue_and_once_after_completion(self):
        d=empty(); it=self.item()
        for _ in range(4): jobs.do_add(d,title="pipeline",needs="mini",body="",by="codex",at=T0)
        at=dt.datetime(2026,11,3,10,tzinfo=dt.timezone.utc)
        self.assertEqual(len(refill.do_refill(d,[it],at)),1)
        j=d['jobs'][-1];self.assertEqual(j['report_month'],'2026-10');self.assertIn('2026-10',j['body'])
        j['status']='done';self.assertEqual(refill.do_refill(d,[it],at+H),[])
        d['backlog_last']={};self.assertEqual(refill.do_refill(d,[it],at+H),[])
    def test_first_day_time_and_next_month_despite_previous_hold(self):
        d=empty();it=self.item();at=dt.datetime(2026,11,1,8,59,tzinfo=dt.timezone.utc)
        self.assertEqual(refill.do_refill(d,[it],at),[])
        self.assertEqual(len(refill.do_refill(d,[it],at+dt.timedelta(minutes=1))),1)
        d['jobs'][-1]['status']='blocked'
        self.assertEqual(len(refill.do_refill(d,[it],dt.datetime(2026,12,1,9,tzinfo=dt.timezone.utc))),1)
        self.assertEqual(d['jobs'][-1]['report_month'],'2026-11')
    def test_summer_london_time_and_no_early_fallback(self):
        d=empty();it=self.item();at=dt.datetime(2027,6,1,7,59,tzinfo=dt.timezone.utc)
        self.assertEqual(refill.do_refill(d,[it],at),[])
        self.assertEqual(len(refill.do_refill(d,[it],at+dt.timedelta(minutes=1))),1)

    def test_first_monday_monthly_start_catchup_and_summer(self):
        d=empty();it={**self.item(),"monthly_weekday":0,"start_month":"2027-01"}
        del it['monthly_on']
        for at in [dt.datetime(2026,12,7,9,tzinfo=dt.timezone.utc), dt.datetime(2027,1,1,9,tzinfo=dt.timezone.utc), dt.datetime(2027,1,4,8,59,tzinfo=dt.timezone.utc)]:
            self.assertEqual(refill.do_refill(d,[it],at),[])
        at=dt.datetime(2027,1,4,9,tzinfo=dt.timezone.utc)
        self.assertEqual(len(refill.do_refill(d,[it],at)),1)
        self.assertEqual(d['jobs'][-1]['report_month'],'2026-12')
        d['jobs'][-1]['status']='done'
        self.assertEqual(refill.do_refill(d,[it],at+H),[])
        self.assertEqual(len(refill.do_refill(d,[it],dt.datetime(2027,2,2,9,tzinfo=dt.timezone.utc))),1)
        self.assertEqual(d['jobs'][-1]['report_month'],'2027-01')
        fresh=empty()
        self.assertEqual(refill.do_refill(fresh,[it],dt.datetime(2027,6,7,7,59,tzinfo=dt.timezone.utc)),[])
        self.assertEqual(len(refill.do_refill(fresh,[it],dt.datetime(2027,6,7,8,tzinfo=dt.timezone.utc))),1)


class StoreRoom(unittest.TestCase):
    def test_a_clear_out_is_queued_before_the_store_is_full_once_a_day(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            f = pathlib.Path(tmp) / "watch_storage.json"
            d = empty()
            self.assertEqual(refill.store_room(d, T0, f), [])                     # not on the Mini
            f.write_text(json.dumps({"bytes": 6_304_064_389, "held": False}))
            self.assertEqual(refill.store_room(d, T0, f), [])
            f.write_text(json.dumps({"bytes": 6_450_000_000, "held": False}))
            self.assertEqual(len(refill.store_room(d, T0, f)), 1)
            j = d["jobs"][0]
            self.assertTrue(j["mini_only"] and j["storeRoom"] and j["plain"])
            for status in ("open", "claimed", "blocked", "done"):
                j["status"] = status
                self.assertEqual(refill.store_room(d, T0 + H, f), [], status)
            j["status"] = "blocked"
            self.assertEqual(refill.store_room(d, T0 + 30 * H, f), [])            # one at a time, however old
            j["status"] = "done"
            self.assertEqual(len(refill.store_room(d, T0 + 30 * H, f)), 1)
            f.write_text("{broken")
            self.assertEqual(refill.store_room(d, T0 + 60 * H, f), [])            # a bad file never stops the refill


class FailedTransaction(unittest.TestCase):
    def test_cli_reports_metadata_failure(self):
        from unittest.mock import patch
        with patch.object(refill, 'run', side_effect=RuntimeError('metadata push rejected')):
            self.assertEqual(refill.main(['refill', '--git']), 1)


class CapabilityTrap(unittest.TestCase):
    def test_unshown_capability_parks_for_chief_after_24h_and_reaches_chief(self):
        import json as _json, shutil, tempfile
        from unittest.mock import patch
        import chief_relay as cr, workflow_state as w
        d = empty()
        j = jobs.do_add(d, title="moving video review", needs="mini", body="", by="chief", at=T0,
                        kind="review", requires=["audio_input", "moving_video_input"])
        caps = {"gemini": {"at": jobs.studio.iso(T0 + 23 * H), "expiresAt": jobs.studio.iso(T0 + 24 * H),
                           "available": ["audio_input"], "last_shown": {"audio_input": jobs.studio.iso(T0 + 23 * H)},
                           "evidence": "probe"}}
        self.assertEqual(refill.do_escalate(d, T0 + 23 * H, capabilities=caps), [])
        self.assertEqual(j["status"], "open")

        escalated = refill.do_escalate(d, T0 + 24 * H, capabilities=caps)
        self.assertEqual([x["id"] for x in escalated], [j["id"]])
        self.assertEqual(j["status"], "blocked")
        self.assertIn("parked for Chief: no worker has shown moving_video_input in 24 h", j["result"])
        self.assertNotIn("audio_input", j["capability_escalated"]["missing"])
        # Idempotent: does not re-post on the next relay sweep.
        self.assertEqual(refill.do_escalate(d, T0 + 27 * H, capabilities=caps), [])

        # Reaches Chief dispatch and pending_chief_reviews even though Chief also lacks moving_video_input.
        pick = w.select_dispatch(d, T0 + 24 * H, "codex", {"codex", "gemini"}, lambda _, up: "gemini", capabilities=caps)
        self.assertEqual((pick["job"]["id"], pick["worker"], pick["mode"]), (j["id"], "codex", "review"))
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            (tmp / "jobs").mkdir()
            (tmp / "jobs" / "queue.json").write_text(_json.dumps(d))
            with patch.object(cr, "STUDIO", tmp), patch.object(cr, "worker_capabilities", return_value=caps), \
                 patch.object(cr, "acting", return_value=([], "codex")):
                self.assertEqual([x["id"] for x in cr.pending_chief_reviews(T0 + 24 * H)], [j["id"]])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

        # Reopening clears the escalation marker and gives a fresh 24 h window.
        with patch.object(cr, "elected_for", return_value=True):
            jobs.do_reopen(j, "codex", "re-scoped", T0 + 25 * H)
        self.assertNotIn("capability_escalated", j)
        self.assertEqual(refill.do_escalate(d, T0 + 40 * H, capabilities=caps), [])

    def test_capability_shown_within_24h_stays_open_even_after_lease_expiry(self):
        d = empty()
        j = jobs.do_add(d, title="listen", needs="mini", body="", by="chief", at=T0, requires=["audio_input"])
        caps = {"gemini": {"at": jobs.studio.iso(T0 + 25 * H), "expiresAt": jobs.studio.iso(T0 + 25 * H),
                           "available": [], "last_shown": {"audio_input": jobs.studio.iso(T0 + 20 * H)},
                           "evidence": "session"}}
        self.assertEqual(refill.do_escalate(d, T0 + 30 * H, capabilities=caps), [])
        self.assertEqual(j["status"], "open")

    def test_capability_hold_collapses_recheck_stub_and_escalates_parent(self):
        from unittest.mock import patch
        import chief_relay as cr
        d = empty()
        parent = jobs.do_add(d, title="held recut", needs="mini", body="", by="chief", at=T0,
                             requires=["moving_video_input"])
        parent["status"] = "claimed"
        parent["by"] = "codex"
        with patch.object(cr, "is_elected_chief", return_value=True):
            jobs.set_wait(parent, "codex", T0, {"type": "capability", "condition": "No video viewer",
                                                "requires": ["moving_video_input"], "check_at": jobs.studio.iso(T0)})
        jobs.reconcile_holds(d, T0)
        stub = d["jobs"][1]
        self.assertEqual(stub["recheck_of"], parent["id"])
        escalated = refill.do_escalate(d, T0 + 25 * H, capabilities={})
        self.assertEqual([x["id"] for x in escalated], [parent["id"]])
        self.assertNotIn("hold", parent)
        self.assertEqual(stub["status"], "cancelled")

    def test_prerequisite_completion_starts_the_24h_clock(self):
        d = empty()
        pre = jobs.do_add(d, title="render", needs="mini", body="", by="chief", at=T0)
        rev = jobs.do_add(d, title="review", needs="mini", body="", by="chief", at=T0,
                          after=pre["id"], requires=["moving_video_input"])
        self.assertEqual(refill.do_escalate(d, T0 + 30 * H, capabilities={}), [])
        pre["status"] = "done"
        jobs.log(pre, T0 + 20 * H, "cursor", "done: rendered")
        self.assertEqual(refill.do_escalate(d, T0 + 35 * H, capabilities={}), [])
        self.assertEqual([x["id"] for x in refill.do_escalate(d, T0 + 45 * H, capabilities={})], [rev["id"]])


if __name__ == "__main__":
    unittest.main()
