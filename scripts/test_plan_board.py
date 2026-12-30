#!/usr/bin/env python3
"""The plan block (scripts/plan_board.py): dates, job ids, stands, the 14-day verdict, missing figures, a quiet publish."""
import datetime as dt
import json
import pathlib
import unittest

import plan_board
import queue_store

ROOT = pathlib.Path(__file__).resolve().parents[1]
NOW = dt.datetime(2026, 11, 14, 23, 0, tzinfo=dt.timezone.utc)
PUBLISHED = "2026-12-08T18:00:00Z"


def job(job_id, status="open", kind="studio", **extra):
    row = {"id": job_id, "status": status, "kind": kind, "title": job_id, "remaining_action": ""}
    row.update(extra)
    return row


def video(key, **youtube):
    return {"key": key, "number": key.split(":")[-1], "jobs": [], "youtube": youtube or None}


def real_plans():
    """The studio's real plans as they stood on 30 Dec 2026, with every finished step, so these checks run on real words
    and dates. They are kept in the archive; the plans on the board today have their own check below."""
    old = ROOT / "_archive" / "studio"
    return json.loads((old / "plan_longs-2026-11.json").read_text()) \
        + json.loads((old / "plan_2026-12-30_before_trim.json").read_text())


def every_job(plans, overrides=()):
    """A queue holding every job the plans name, with the given jobs' states."""
    given = {item["id"]: item for item in overrides}
    names = [job_id for plan in plans for step in plan.get("steps") or [] for job_id in step.get("jobs") or []]
    return list(given.values()) + [job(job_id) for job_id in dict.fromkeys(names) if job_id not in given]


class PlanBoardTest(unittest.TestCase):
    def test_real_plan_jobs_exist_and_dates_parse(self):
        plans = real_plans()
        queue = queue_store.load(ROOT / "jobs" / "queue.json")   # a plan step may name a job that is now archived
        plan_board.validate(plans, {row["id"] for row in queue["jobs"]})
        block = plan_board.section(plans, queue["jobs"], [], None, "2026-11-14T23:00:00Z", now=NOW)
        card = block["plans"][0]["card"]
        self.assertEqual(card["title"], "Plan: getting our long videos seen")
        self.assertEqual(card["next"], "Next: Journey film, Tue 8 Dec")
        # Ben locked the every-planet film on 17 Nov, so the plan asks him for nothing.
        self.assertEqual(card["needs"], "")
        self.assertEqual(card["score"], "No test film is public yet. Best long so far: 230 views")
        self.assertEqual(block["plans"][0]["baseline"]["showings"],
                         "All 16 longs: about 4,050 showings (read 12 Nov)")
        texts = [row["text"] for row in block["plans"][0]["decisions"]]
        self.assertTrue(any(t.startswith("Pluto moved up") for t in texts), "4 Dec lane-check swap recorded")
        self.assertTrue(any(t.startswith("Lock the every-planet film") for t in texts))
        self.assertTrue(any(t.startswith("Pause") for t in texts))
        self.assertTrue(texts[-1].startswith("Titles"))
        jan = block["plans"][1]
        self.assertEqual(jan["id"], "orbit-search-2027-01")
        self.assertEqual(jan["channel"], "owb")
        self.assertEqual(jan["card"]["title"], "Plan: orbit from January: films people search for")
        self.assertEqual(jan["card"]["next"], "Next: First weekly search research, Mon 7 Dec")
        self.assertEqual(jan["card"]["needs"], "")
        self.assertEqual(jan["card"]["score"], "No test film is public yet. Best long so far: 230 views")
        self.assertEqual(len(jan["steps"]), 6)
        self.assertEqual(jan["baseline"]["showings"],
                         "All 16 longs: about 4,050 showings (read 12 Nov)")
        ww2 = block["plans"][2]
        # Ben, 16 Dec 2026: "remember this plan and not another". The breakout tests replace the launch plan.
        self.assertEqual(ww2["id"], "ww2-breakout-2026-12")
        self.assertEqual(ww2["channel"], "ww2")
        self.assertEqual(ww2["card"]["title"], "Plan: do what the breakout channels do (Field Order History)")
        self.assertEqual(len(ww2["steps"]), 12)
        ids = [step["id"] for step in ww2["steps"]]
        # Ben, 26 Dec: the hour film comes after the title trial is read.
        self.assertEqual(ids[ids.index("p2-readout") + 1], "hour-film")
        self.assertEqual([s["id"] for s in ww2["steps"]][:3], ["study", "p1-mosquito", "p1-stuka"])
        self.assertEqual(ww2["baseline"]["best"], "Best long so far: 88 views")
        # Newest first: a new boost, the hour film, the new goal (Ben, all 26 Dec 2026), and his 16 Dec decisions.
        said = [d["text"] for d in ww2["decisions"]]
        self.assertIn("get a new boost", said[0])
        self.assertIn("make one hour-long film", said[1])
        self.assertTrue(said[2].startswith("Yes to a new goal: 500 subscribers and 3,000 watch hours"))
        self.assertTrue(any(t.startswith("Yes to part two") for t in said))
        self.assertTrue(any(t.startswith('"Remember') for t in said))
        hos = block["plans"][3]
        self.assertEqual(hos["id"], "hos-search-2027-01")
        self.assertEqual(hos["channel"], "hos")
        # Ben approved the plan in chat on 24 Nov 2026, so its lock step is done and it asks him for nothing.
        self.assertEqual(hos["steps"][0]["stand"], "Done")
        self.assertFalse(hos["steps"][0]["needsYou"])
        self.assertEqual(hos["card"]["needs"], "")
        self.assertEqual(hos["baseline"]["best"], "Best long so far: 162 views")
        self.assertEqual(hos["baseline"]["showings"],
                         "All 7 longs: about 2,185 showings (read 20 Nov)")
        self.assertEqual(len(hos["steps"]), 14)

    def test_todays_plans_build_and_ask_ben_for_nothing_old(self):
        """The plans on the board now: every one builds, has words, and names only jobs that are in the queue."""
        plans = json.loads((ROOT / "studio" / "plan.json").read_text())
        jobs = queue_store.load(ROOT / "jobs" / "queue.json")["jobs"]   # archived jobs count too
        block = plan_board.section(plans, jobs, [], None, "2026-12-30T21:00:00Z",
                                   now=dt.datetime(2026, 12, 30, 21, tzinfo=dt.timezone.utc))
        self.assertEqual([p["id"] for p in block["plans"]], [p["id"] for p in plans])
        self.assertEqual(len({p["id"] for p in plans}), len(plans))
        for plan in block["plans"]:
            self.assertTrue(plan["card"]["title"].startswith("Plan: "), plan["id"])
            self.assertTrue(plan["steps"], plan["id"])
            for step in plan["steps"]:
                self.assertTrue(step["name"] and step["stand"], (plan["id"], step["id"]))
        for plan in plans:
            for step in plan["steps"]:
                if step.get("when"):
                    dt.datetime.fromisoformat(step["when"].replace("Z", "+00:00"))

    def test_stands_from_jobs_and_the_tracker(self):
        plans = real_plans()
        jobs = [
            job("J2859", "done", "listing"),
            job("J2857", "open", "studio"),
            job("J2860", "claimed", "studio", progress={"step": 1, "of": 5},
                title="Repair the sleep opening", remaining_action="Repair the first minute"),
            job("J2861", "open", "listing"),
            job("J2863", "done", "review"),
            job("J2864", "open", "studio"),
            job("J2989", "done", "studio"),
        ]
        jobs = every_job(plans, jobs)
        videos = [
            {"key": "OWB:064", "jobs": [{"id": "J2863"}], "youtube": {}},
        ]
        block = plan_board.section(plans, jobs, videos, None, "2026-11-14T23:00:00Z", now=NOW)
        stands = {step["id"]: step["stand"] for step in block["plans"][0]["steps"]}
        self.assertEqual(stands["journey"], "Listing ready")
        self.assertEqual(stands["sleep"], "Being repaired, step 1 of 5")
        self.assertEqual(stands["planets"], "Waiting its turn")
        self.assertEqual(stands["pause"], "Waiting its turn")
        planets = next(step for step in block["plans"][0]["steps"] if step["id"] == "planets")
        self.assertFalse(planets["needsYou"])
        self.assertEqual(planets["videoKey"], "OWB:064")
        # A step that still needs Ben's lock, with no date yet, says so and counts on the card.
        waiting = json.loads(json.dumps(plans))
        step = next(step for step in waiting[0]["steps"] if step["id"] == "planets")
        step["needsBen"], step["when"] = "Lock or decline this film on its card", ""
        block = plan_board.section(waiting, jobs, videos, None, "2026-11-14T23:00:00Z", now=NOW)
        planets = next(step for step in block["plans"][0]["steps"] if step["id"] == "planets")
        self.assertEqual(planets["stand"], "Waiting for your lock")
        self.assertTrue(planets["needsYou"])
        self.assertEqual(block["plans"][0]["card"]["needs"], "1 thing needs you: lock the every-planet film")

    def test_a_film_is_read_in_the_plans_own_channel_and_a_watch_needs_ben(self):
        # 16 Dec 2026: FOH's Dambusters (WW2:014) must never pick Orbit's 014, and a cut waiting for
        # Ben's watch says so on the plan and on its card.
        plan = {"id": "f", "channel": "ww2", "title": "FOH test", "agreed": "2026-12-16", "goal": "", "why": [],
                "baseline": {"bestLongViews": 88, "longShowingsTotal": 3770, "longs": 7, "readAt": "2026-12-14"},
                "decisions": [],
                "steps": [{"id": "dam", "name": "Part one · Dambusters: people-led title", "what": "",
                           "when": "2026-12-19T17:00Z", "film": "014", "test": {"days": 7, "keep": 100, "drop": 100}},
                          {"id": "job", "name": "Readout", "what": "", "when": "2026-12-24T19:00Z", "jobs": ["J1"]}]}
        videos = [video("OWB:014", privacy="public", publishAt="2026-01-01T18:00:00Z", videoId="x"),
                  {"key": "WW2:014", "number": "014", "jobs": [], "youtube": None, "lane": "ready", "readyFor": "Ben"}]
        jobs = [job("J1", "blocked", "review", film="014", repo="owb")]
        at = dt.datetime(2026, 12, 16, 22, tzinfo=dt.timezone.utc)
        block = plan_board.section([plan], jobs, videos, None, "2026-12-16T22:00:00Z", now=at)
        steps = {step["id"]: step for step in block["plans"][0]["steps"]}
        self.assertEqual(steps["dam"]["videoKey"], "WW2:014")
        self.assertEqual(steps["dam"]["stand"], "Waiting for your watch")
        self.assertTrue(steps["dam"]["needsYou"])
        self.assertEqual(block["plans"][0]["card"]["needs"], "1 thing needs you: watch Dambusters")
        # A job's film is read in the job's own channel: an Orbit job's 014 is Orbit's film.
        self.assertEqual(steps["job"]["videoKey"], "OWB:014")
        # After Ben's pass, before the upload.
        videos[1].update(lane="approved", readyFor="")
        block = plan_board.section([plan], jobs, videos, None, "2026-12-16T22:00:00Z", now=at)
        self.assertEqual(block["plans"][0]["steps"][0]["stand"], "Passed, being uploaded")
        self.assertEqual(block["plans"][0]["card"]["needs"], "")

    def test_a_studio_wide_plan_needs_no_baseline_and_scores_nothing(self):
        # 24 Nov 2026 (Ben: monthly scorecard, fade what isn't working): a plan for the whole studio, not one channel.
        plan = {"id": "s", "scope": "studio", "channel": "", "title": "Grow what works", "agreed": "2026-11-24",
                "goal": "Effort where it grows.", "why": ["Because."], "decisions": [],
                "steps": [{"id": "first-review", "name": "First monthly review", "what": "Verdicts for Ben.", "when": "2027-01-04T09:00Z", "jobs": []}]}
        block = plan_board.section([plan], [], [], {}, "2026-11-24T10:00:00Z", now=dt.datetime(2026, 11, 24, 10, tzinfo=dt.timezone.utc))
        card = block["plans"][0]["card"]
        self.assertEqual(card["score"], "")
        self.assertEqual(block["plans"][0]["baseline"], {})
        self.assertEqual(card["title"], "Plan: grow what works")

    def test_youtube_states_and_the_fourteen_day_verdict(self):
        step = {
            "id": "journey", "name": "Journey film (58 minutes)", "what": "A calm film.",
            "when": "2026-12-08T18:00Z", "film": "J01", "jobs": ["J2857"],
            "test": {"days": 14, "keep": 500, "drop": 230},
        }
        plan = {"id": "t", "title": "Getting our long videos seen", "agreed": "2026-11-14",
                "goal": "Long videos to thousands of views each.", "why": ["Because."],
                "baseline": {"bestLongViews": 230, "longShowingsTotal": 4050, "longs": 16, "readAt": "2026-11-12"},
                "steps": [step], "decisions": []}
        jobs = [job("J2857", "done", "studio")]

        def row(state, privacy, views, extra=None, day_shift=5):
            now = dt.datetime(2026, 12, 8, 18, 0, tzinfo=dt.timezone.utc) + dt.timedelta(days=day_shift)
            analytics = {"channels": [{"videos": [{"id": "aaaaaaaaaaa", "views": views, **(extra or {})}]}]}
            videos = [video("OWB:J01", state=state, privacy=privacy, publishAt=PUBLISHED, videoId="aaaaaaaaaaa")]
            block = plan_board.section([plan], jobs, videos, analytics, "2026-12-14T18:00:00Z", now=now)
            return block["plans"][0]

        early = row("live", "public", 120, {}, day_shift=5)
        self.assertEqual(early["steps"][0]["stand"], "Live, day 6 of 14")
        result = early["results"][0]
        self.assertEqual(result["verdict"], "reading on")
        self.assertEqual(result["until"], "Mon 21 Dec")
        self.assertEqual(result["showings"], "no figure yet")
        self.assertEqual(result["clickRate"], "no figure yet")
        self.assertEqual(result["share"], "no figure yet")
        self.assertNotIn("0", result["showings"])

        later = row("live", "public", 500, {"impressions": 900, "impressionsCtr": 1.96, "studioAvgViewPct": 25.2}, day_shift=13)
        self.assertEqual(later["results"][0]["verdict"], "Keep")
        self.assertEqual(later["results"][0]["showings"], "900")
        self.assertEqual(later["results"][0]["clickRate"], "1.96%")
        self.assertEqual(later["results"][0]["share"], "25.2%")
        self.assertEqual(row("live", "public", 230, {}, day_shift=13)["results"][0]["verdict"], "One more")
        self.assertEqual(row("live", "public", 499, {}, day_shift=13)["results"][0]["verdict"], "One more")
        self.assertEqual(row("live", "public", 229, {}, day_shift=13)["results"][0]["verdict"], "Drop or change")
        self.assertIn("500 views", row("live", "public", 500, {}, day_shift=13)["card"]["score"])

        scheduled = plan_board.section(
            [plan], jobs, [video("OWB:J01", state="scheduled", privacy="private", publishAt="2026-12-08T18:00Z", videoId="aaaaaaaaaaa")],
            None, "t", now=NOW)["plans"][0]
        self.assertEqual(scheduled["steps"][0]["stand"], "Scheduled")
        self.assertEqual(scheduled["results"], [])
        private = plan_board.section(
            [plan], jobs, [video("OWB:J01", state="uploaded", privacy="private", videoId="aaaaaaaaaaa")],
            None, "t", now=NOW)["plans"][0]
        self.assertEqual(private["steps"][0]["stand"], "Uploaded, private")

    def test_a_quiet_publish_keeps_the_same_block(self):
        plans = real_plans()
        jobs = every_job(plans)
        first = plan_board.section(plans, jobs, [], None, "2026-11-14T23:00:00Z", now=NOW)
        second = plan_board.section(plans, jobs, [], None, "2026-11-14T23:05:00Z", previous=first, now=NOW)
        self.assertEqual(first, second)
        self.assertEqual(second["updatedAt"], "2026-11-14T23:00:00Z")
        moved = plan_board.section(plans, [dict(job, status="claimed", progress={"step": 2, "of": 4}) for job in jobs],
                                   [], None, "2026-11-14T23:05:00Z", previous=first, now=NOW)
        self.assertNotEqual(moved["updatedAt"], first["updatedAt"])

    def test_a_second_plan_needs_no_new_code(self):
        plans = real_plans()
        other = json.loads(json.dumps(plans[0]))
        other["id"] = "later"
        other["title"] = "A second plan"
        jobs = every_job([plans[0], other])
        block = plan_board.section([plans[0], other], jobs, [], None, "2026-11-14T23:00:00Z", now=NOW)
        self.assertEqual([plan["card"]["title"] for plan in block["plans"]],
                         ["Plan: getting our long videos seen", "Plan: a second plan"])

    def test_a_missing_job_or_a_bad_date_is_an_error(self):
        plans = real_plans()
        with self.assertRaises(plan_board.PlanError):
            plan_board.validate(plans, set())
        broken = json.loads(json.dumps(plans))
        broken[0]["steps"][0]["when"] = "next tuesday"
        with self.assertRaises(plan_board.PlanError):
            plan_board.validate(broken, {item["id"] for item in every_job(plans)})


if __name__ == "__main__":
    unittest.main()
