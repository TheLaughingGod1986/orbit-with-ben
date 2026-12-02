#!/usr/bin/env python3
"""Listing package readiness + Passed upload/social handoff (Ben, 7 Nov 2026).

Safety: empty UPLOADS stubs must not allow a second Studio upload or a double-booked cadence day.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import approved_deliver as ad  # noqa: E402
import listing_package as lp  # noqa: E402

NOW = dt.datetime(2026, 11, 7, 12, 0, tzinfo=dt.timezone.utc)  # Sat 12:00 UTC → Sat midday London


def ready_listing(**over):
    base = {"missing": [], "complete": True, "destination": "youtube", "status": "Ready to upload", "title": "Titan"}
    base.update(over)
    return base


class ListingPackage(unittest.TestCase):
    def test_missing_fields_and_ready_status(self):
        self.assertEqual(lp.missing_fields(None), ["title", "thumbnail", "description", "tags"])
        incomplete = {"title": "Titan", "tags": ["space"]}
        self.assertEqual(lp.missing_fields(incomplete), ["thumbnail", "description"])
        self.assertEqual(
            lp.status_line(missing=["thumbnail", "description"]),
            "Needs thumbnail, description",
        )
        self.assertEqual(lp.status_line(missing=[], destination="youtube"), "Ready to upload")
        self.assertEqual(lp.status_line(missing=[], destination="social"), "Ready to post")

    def test_schedule_status_never_invents(self):
        self.assertEqual(lp.schedule_status({}), "")
        self.assertEqual(lp.schedule_status({"state": "scheduled"}), "")
        self.assertEqual(
            lp.schedule_status({"state": "scheduled", "publishAtLondon": "Wed 12 Nov 18:00"}),
            "Scheduled for Wed 12 Nov 18:00 London",
        )

    def test_for_video_uses_inline_listing_when_no_manifest(self):
        v = {
            "key": "OWB:032",
            "number": "032",
            "type": "long",
            "lane": "approved",
            "listing": {"missing": ["tags"], "complete": False},
        }
        out = lp.for_video(v, root=Path("/tmp/no-such-owb-root"))
        self.assertEqual(out["status"], "Needs tags")
        self.assertFalse(out["complete"])

    def test_short_with_two_packages_does_not_use_long_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            film = root / "02_Video-Projects" / "032_Titan"
            long_pkg = film / "11_Upload-Package"
            long_pkg.mkdir(parents=True)
            (long_pkg / "PACKAGE_MANIFEST.json").write_text(json.dumps({
                "title": "Long title", "thumbnail": "t.jpg", "description": "d", "tags": ["a"],
            }))
            for name in ("A", "B"):
                sp = film / "10_Shorts" / name / "11_Upload-Package"
                sp.mkdir(parents=True)
                (sp / "PACKAGE_MANIFEST.json").write_text(json.dumps({
                    "title": f"Short {name}", "thumbnail": "t.jpg", "description": "d", "tags": ["a"],
                }))
            self.assertIsNone(lp.find_manifest(root, number="032", vtype="short"))
            # Without packageDir, for_video must not become complete via the long manifest.
            out = lp.for_video({"number": "032", "type": "short", "youtube": {}}, root=root)
            self.assertFalse(out["complete"])
            self.assertIn("title", out["missing"])

    def test_short_with_one_package_uses_that_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            film = root / "02_Video-Projects" / "032_Titan"
            sp = film / "10_Shorts" / "Only" / "11_Upload-Package"
            sp.mkdir(parents=True)
            (sp / "PACKAGE_MANIFEST.json").write_text(json.dumps({
                "title": "Only Short", "thumbnail": "t.jpg", "description": "d", "tags": ["a"],
            }))
            # thumbnail path missing on disk → still incomplete on file check; title present proves right file.
            hit = lp.find_manifest(root, number="032", vtype="short")
            self.assertEqual(hit, sp / "PACKAGE_MANIFEST.json")


class ApprovedDeliver(unittest.TestCase):
    def test_passed_candidates_exclude_scheduled_and_public(self):
        vids = [
            {"key": "a", "lane": "approved", "youtube": None},
            {"key": "b", "lane": "approved", "youtube": {"state": "scheduled", "publishAt": "2026-11-12T18:00:00Z"}},
            {"key": "c", "lane": "approved", "youtube": {"state": "live", "privacy": "public"}},
            {"key": "d", "lane": "ready", "readyFor": "Ben"},
        ]
        self.assertEqual([v["key"] for v in ad.passed_candidates(vids)], ["a"])

    def test_plan_waits_on_incomplete_listing_and_skips_banned_ids(self):
        incomplete = {
            "key": "OWB:032", "lane": "approved", "channel": "OWB", "number": "032", "type": "long",
            "title": "Titan", "version": "v03",
            "listing": {"missing": ["thumbnail"], "complete": False, "status": "Needs thumbnail"},
            "approved": {"job": "J1", "version": "v03"},
        }
        banned = {
            "key": "OWB:033", "lane": "approved", "channel": "OWB", "number": "033", "type": "long",
            "title": "X", "youtube": {"videoId": "TtgHNLXfDSs", "state": "uploaded"},
            "listing": ready_listing(),
            "approved": {},
        }
        # The package is on its way in a live delivery job, so the card waits for it (26 Nov 2026: with no delivery work
        # at all, the relay queues a package-and-upload job instead; test_board_ok_handoff covers that).
        packaging = {"id": "J2", "status": "open", "kind": "listing", "repo": "owb", "stage": "upload",
                     "title": "Upload package for OWB 032 v03", "approved_from": {"card": "OWB:032"}}
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", side_effect=lambda v, root=None: v.get("listing") or {}):
            actions = ad.plan_actions([incomplete, banned], [packaging], now=NOW, root=empty)
        by_key = {a["key"]: a for a in actions}
        self.assertEqual(by_key["OWB:032"]["op"], "wait")
        self.assertIn("thumbnail", by_key["OWB:032"]["reason"])
        self.assertEqual(by_key["OWB:033"]["op"], "skip")
        self.assertIn("Banned reuse", by_key["OWB:033"]["reason"])

    def test_plan_creates_private_upload_with_cadence_slot(self):
        v = {
            "key": "OWB:032", "lane": "approved", "channel": "OWB", "number": "032", "type": "long",
            "title": "Could a Robot Survive on Titan?", "version": "v03",
            "listing": ready_listing(),
            "approved": {"job": "", "version": "v03"},
        }
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=v["listing"]):
            actions = ad.plan_actions([v], [], now=NOW, root=empty)
        self.assertEqual(len(actions), 1)
        a = actions[0]
        self.assertEqual(a["op"], "create")
        self.assertEqual(a["destination"], "youtube")
        self.assertIn("Private", a["title"])
        self.assertTrue(a["airs"].endswith("Z"))
        self.assertIn("Do not reuse TtgHNLXfDSs or k9pXeeJvLpc", a["body"])
        self.assertNotIn("videoId", a)

    def test_social_hos_mentions_buffer_only_tiktok(self):
        v = {
            "key": "HOS:010:S", "lane": "approved", "channel": "HOS", "number": "010", "type": "short",
            "title": "Herschel Short", "parent": "HOS:010",
            "listing": ready_listing(destination="social", status="Ready to post"),
            "approved": {"version": "v01"},
        }
        parent = {"key": "HOS:010", "youtube": {"state": "live", "privacy": "public"}}
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=v["listing"]):
            actions = ad.plan_actions([v, parent], [], now=NOW, root=empty)
        self.assertEqual(actions[0]["op"], "create")
        self.assertEqual(actions[0]["destination"], "social")
        self.assertIn("HOS TikTok stays Buffer-only", actions[0]["body"])

    def test_next_cadence_never_two_shorts_same_day(self):
        taken = {"2026-11-07"}  # Sat
        slot = ad.next_cadence_slot("OWB", "short", now=NOW, taken_days=taken)
        when = dt.datetime.fromisoformat(slot.replace("Z", "+00:00")).astimezone(ad.LONDON)
        self.assertNotEqual(when.date().isoformat(), "2026-11-07")
        self.assertEqual((when.hour, when.minute), (11, 30))

    def test_already_scheduled_sibling_skips_second_upload(self):
        """OK card with no youtube must not create an upload when the film card is already scheduled."""
        ok = {
            "key": "OWB:OK:J9", "lane": "approved", "channel": "OWB", "number": "032", "type": "long",
            "title": "Titan", "version": "v03", "youtube": None,
            "listing": ready_listing(), "approved": {"job": "", "version": "v03"},
        }
        scheduled = {
            "key": "OWB:032", "lane": "done", "channel": "OWB", "number": "032", "type": "long",
            "youtube": {"videoId": "abcdefghijk", "state": "scheduled",
                        "publishAt": "2026-11-08T18:00:00Z", "privacy": "private"},
        }
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=ok["listing"]):
            actions = ad.plan_actions([ok, scheduled], [], now=NOW, root=empty)
        self.assertEqual(actions, [{"op": "skip", "key": "OWB:OK:J9",
                                    "reason": "Already on YouTube as OWB:032"}])

    def test_second_short_of_same_film_still_gets_upload(self):
        """Film 032 already has one scheduled Short; a different Passed Short of 032 must still upload.

        Must not collapse Shorts to film number when shortId is empty on the OK card
        (Orbit: two Shorts per new long). The new Short takes the next free cadence day.
        """
        existing = {
            "key": "OWB:032:S:firstshort1", "channel": "OWB", "number": "032", "type": "short",
            "shortId": "firstshort1", "lane": "done",
            "youtube": {"videoId": "firstshort1", "state": "scheduled",
                        "publishAt": "2026-11-09T11:30:00Z", "privacy": "private"},  # Mon
        }
        second = {
            "key": "OWB:OK:Jshort2", "lane": "approved", "channel": "OWB", "number": "032",
            "type": "short", "shortId": "", "title": "032 Short B", "youtube": None,
            "listing": ready_listing(), "approved": {"version": "v01"},
        }
        # Would fail on the old same_cut_identity (film number alone → skip as Already on YouTube).
        self.assertFalse(ad.same_cut_identity(second, existing))
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=second["listing"]):
            actions = ad.plan_actions([existing, second], [], now=NOW, root=empty)
        self.assertEqual(len(actions), 1)
        self.assertEqual(actions[0]["op"], "create")
        self.assertEqual(actions[0]["key"], "OWB:OK:Jshort2")
        when = dt.datetime.fromisoformat(actions[0]["airs"].replace("Z", "+00:00")).astimezone(ad.LONDON)
        self.assertNotEqual(when.date().isoformat(), "2026-11-09")
        self.assertEqual((when.hour, when.minute), (11, 30))

    def test_duplicate_short_same_identity_still_skipped(self):
        """Same Short (shared shortId / :S: key) already scheduled → no second upload."""
        existing = {
            "key": "OWB:032:S:sameshort01", "channel": "OWB", "number": "032", "type": "short",
            "shortId": "sameshort01", "lane": "done",
            "youtube": {"videoId": "sameshort01", "state": "scheduled",
                        "publishAt": "2026-11-09T11:30:00Z", "privacy": "private"},
        }
        dup = {
            "key": "OWB:OK:Jdup", "lane": "approved", "channel": "OWB", "number": "032",
            "type": "short", "shortId": "sameshort01", "title": "dup", "youtube": None,
            "listing": ready_listing(), "approved": {},
        }
        self.assertTrue(ad.same_cut_identity(dup, existing))
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=dup["listing"]):
            actions = ad.plan_actions([existing, dup], [], now=NOW, root=empty)
        self.assertEqual(actions[0]["op"], "skip")
        self.assertIn("Already on YouTube", actions[0]["reason"])

    def test_already_public_sibling_skips_second_upload(self):
        ok = {
            "key": "OWB:OK:J9", "lane": "approved", "channel": "OWB", "number": "031", "type": "long",
            "title": "Mag", "version": "v02", "youtube": None,
            "listing": ready_listing(), "approved": {},
        }
        live = {
            "key": "OWB:031", "lane": "done", "channel": "OWB", "number": "031", "type": "long",
            "youtube": {"videoId": "bcdefghijkl", "state": "live", "privacy": "public",
                        "publishAt": "2026-11-01T18:00:00Z"},
        }
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=ok["listing"]):
            actions = ad.plan_actions([ok, live], [], now=NOW, root=empty)
        self.assertEqual(actions[0]["op"], "skip")
        self.assertIn("Already on YouTube", actions[0]["reason"])

    def test_two_shorts_do_not_land_on_same_channel_day(self):
        """Once an existing Short occupies Mon 11:30, a new Passed Short takes the next free day."""
        existing = {
            "key": "OWB:030:S:oldshort01", "channel": "OWB", "number": "030", "type": "short",
            "lane": "done",
            "youtube": {"videoId": "oldshort01x", "state": "scheduled",
                        "publishAt": "2026-11-09T11:30:00Z", "privacy": "private"},  # Mon
        }
        a = {
            "key": "OWB:OK:JA", "lane": "approved", "channel": "OWB", "number": "032", "type": "short",
            "title": "A", "listing": ready_listing(), "approved": {"version": "v01"},
        }
        b = {
            "key": "OWB:OK:JB", "lane": "approved", "channel": "OWB", "number": "033", "type": "short",
            "title": "B", "listing": ready_listing(), "approved": {"version": "v01"},
        }
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", side_effect=lambda v, root=None: v.get("listing") or ready_listing()):
            actions = ad.plan_actions([existing, a, b], [], now=NOW, root=empty)
        creates = [x for x in actions if x["op"] == "create"]
        self.assertEqual(len(creates), 2)
        days = []
        for c in creates:
            when = dt.datetime.fromisoformat(c["airs"].replace("Z", "+00:00")).astimezone(ad.LONDON)
            days.append(when.date().isoformat())
            self.assertEqual((when.hour, when.minute), (11, 30))
        self.assertNotIn("2026-11-09", days)
        self.assertEqual(len(set(days)), 2, "the two new Shorts must not share a London day")

    def test_long_skips_day_that_already_has_a_long(self):
        """Sunday 18:00 already booked → next free long slot (Wed), never invent an id."""
        existing = {
            "key": "OWB:030", "channel": "OWB", "number": "030", "type": "long", "lane": "done",
            "youtube": {"videoId": "longbooked1", "state": "scheduled",
                        "publishAt": "2026-11-08T18:00:00Z", "privacy": "private"},  # Sun
        }
        passed = {
            "key": "OWB:OK:J9", "lane": "approved", "channel": "OWB", "number": "032", "type": "long",
            "title": "Titan", "listing": ready_listing(), "approved": {"version": "v03"},
        }
        empty = Path(tempfile.mkdtemp())
        with mock.patch.object(ad.lp, "for_video", return_value=passed["listing"]):
            actions = ad.plan_actions([existing, passed], [], now=NOW, root=empty)
        self.assertEqual(actions[0]["op"], "create")
        when = dt.datetime.fromisoformat(actions[0]["airs"].replace("Z", "+00:00")).astimezone(ad.LONDON)
        self.assertNotEqual(when.date().isoformat(), "2026-11-08")
        self.assertEqual((when.weekday(), when.hour, when.minute), (2, 18, 0))  # Wed

    def test_uploads_json_blocks_short_day_even_without_tracker_card(self):
        """Cadence must read UPLOADS.json so empty video stubs cannot hide a booked Short day."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            up = root / "00_Brand" / "Channel-Setup" / "social"
            up.mkdir(parents=True)
            (up / "UPLOADS.json").write_text(json.dumps({"videos": {
                "alreadyshort1": {
                    "kind": "short", "film": "028", "channel": "OWB",
                    "packageDir": "02_Video-Projects/028_X/10_Shorts/A",
                    "publishAt": "2026-11-09T11:30:00Z", "privacyStatus": "private",
                },
            }}))
            taken = ad.taken_cadence_days([], "OWB", "short", NOW.astimezone(ad.LONDON).date(), root=root)
            self.assertIn("2026-11-09", taken)
            slot = ad.next_cadence_slot("OWB", "short", now=NOW, taken_days=taken)
            when = dt.datetime.fromisoformat(slot.replace("Z", "+00:00")).astimezone(ad.LONDON)
            self.assertNotEqual(when.date().isoformat(), "2026-11-09")

    def test_load_delivery_videos_uses_uploads_not_empty_stub(self):
        """run()/load_delivery_videos must not pass uploads={} — scheduled films stay visible."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "jobs").mkdir()
            (root / "jobs" / "queue.json").write_text(json.dumps({"next_id": 1, "jobs": []}))
            (root / "02_Video-Projects" / "032_Titan").mkdir(parents=True)
            (root / "02_Video-Projects" / "032_Titan" / "status.json").write_text(json.dumps({
                "film": "032", "title": "Titan", "air": "2026-11-08",
            }))
            up = root / "00_Brand" / "Channel-Setup" / "social"
            up.mkdir(parents=True)
            (up / "UPLOADS.json").write_text(json.dumps({"videos": {
                "schedlong001": {
                    "kind": "long", "film": "032",
                    "packageDir": "02_Video-Projects/032_Titan/11_Upload-Package",
                    "file": "02_Video-Projects/032_Titan/11_Upload-Package/cut.mp4",
                    "publishAt": "2026-11-08T18:00:00Z", "privacyStatus": "private",
                },
            }}))
            (root / "05_Analytics" / "kanban").mkdir(parents=True)
            (root / "05_Analytics" / "kanban" / "film_briefs.json").write_text(json.dumps({"films": {}}))
            # No public dashboard file → public_index empty; UPLOADS still attaches scheduled state.
            videos = ad.load_delivery_videos(root, [], now=NOW)
            by_key = {v["key"]: v for v in videos}
            self.assertIn("OWB:032", by_key)
            yt = by_key["OWB:032"].get("youtube") or {}
            self.assertEqual(yt.get("videoId"), "schedlong001")
            self.assertEqual(yt.get("state"), "scheduled")
            # An approved OK twin must not create another upload once UPLOADS is loaded into the plan.
            ok = {
                "key": "OWB:OK:J9", "lane": "approved", "channel": "OWB", "number": "032", "type": "long",
                "title": "Titan", "listing": ready_listing(), "approved": {},
            }
            with mock.patch.object(ad.lp, "for_video", return_value=ok["listing"]):
                actions = ad.plan_actions([ok] + videos, [], now=NOW, root=root)
            self.assertTrue(actions and actions[0]["op"] == "skip")
            self.assertIn("Already on YouTube", actions[0]["reason"])

    def test_airs_on_taken_day_falls_through_to_next_free_slot(self):
        taken = {"2026-11-08"}  # preferred airs day (Sun) already has a long
        slot = ad.next_cadence_slot(
            "OWB", "long", now=NOW, taken_days=taken, airs="2026-11-08T18:00Z",
        )
        when = dt.datetime.fromisoformat(slot.replace("Z", "+00:00")).astimezone(ad.LONDON)
        self.assertNotEqual(when.date().isoformat(), "2026-11-08")


class AnyChannel(unittest.TestCase):
    """J2616 (11 Nov 2026): approved_deliver.py names no channel. Slots, the TikTok note, the job's repo and the film
    documents come from the registry. Today's two channels get exactly what they got; a channel in no registry gets
    its own."""

    def sky(self, **extra):
        import channels
        base = channels._load()
        sky = {k: v for k, v in channels.get(channels.default()).items() if k not in ("cadence", "social", "shorts", "_source")}
        sky.update(slug="sky", label="SKY", name="Night Sky", short="Sky", home=False, order=3, title_match=r"\bSKY\b",
                   repo={"env": "SKY_REPO", "checkouts": ["night-sky"]},
                   pipeline={"kind": "pipeline_json", "path": "PIPELINE.json"})
        sky.update(extra)
        return mock.patch.object(channels, "_load", lambda directory=None: base + (sky,))

    def plan(self, **card):
        v = {"key": "SKY:007", "lane": "approved", "channel": "SKY", "number": "007", "type": "long", "title": "Orion",
             "listing": ready_listing(), "approved": {"version": "v02"}}
        v.update(card)
        with mock.patch.object(ad.lp, "for_video", return_value=v["listing"]), \
             mock.patch.object(ad, "parent_long_public", lambda v, videos: True):
            return ad.plan_actions([v], [], now=NOW, root=Path(tempfile.mkdtemp()))

    def test_todays_slots_are_the_table_the_script_held(self):
        # The old lookup, number for number: CADENCE.get(label, CADENCE[first]).get(kind) or CADENCE[first]["long"].
        owb = {"long": [(6, 18, 0), (2, 18, 0)], "short": [(0, 11, 30), (2, 11, 30), (4, 11, 30), (5, 11, 30)]}
        hos = {"long": [(3, 18, 0)], "short": [(5, 11, 30), (4, 11, 30), (6, 11, 30), (1, 11, 30)]}
        for label, table in (("OWB", owb), ("HOS", hos), ("NOPE", owb), ("", owb)):
            for kind in ("long", "short"):
                self.assertEqual(ad.cadence_slots(label, kind), table[kind], (label, kind))
            self.assertEqual(ad.cadence_slots(label, "live"), owb["long"], label)   # a kind with no slots
        # and the days they give from Sat 7 Nov 2026 midday, as they were
        self.assertEqual(ad.next_cadence_slot("OWB", "long", now=NOW, taken_days=set()), "2026-11-08T18:00Z")   # Sun
        self.assertEqual(ad.next_cadence_slot("HOS", "long", now=NOW, taken_days=set()), "2026-11-12T18:00Z")   # Thu
        self.assertEqual(ad.next_cadence_slot("OWB", "short", now=NOW, taken_days=set()), "2026-11-09T11:30Z")  # Mon
        self.assertEqual(ad.next_cadence_slot("HOS", "short", now=NOW, taken_days=set()), "2026-11-08T11:30Z")  # Sun
        self.assertEqual(ad.next_cadence_slot(None, "short", now=NOW, taken_days=set()),
                         ad.next_cadence_slot("OWB", "short", now=NOW, taken_days=set()))

    def test_a_third_channel_gets_its_own_day_and_its_own_job(self):
        with self.sky(cadence={"long": ["Fri 17:00"], "short": ["Tue 09:00"]}):
            self.assertEqual(ad.next_cadence_slot("SKY", "long", now=NOW, taken_days=set()), "2026-11-13T17:00Z")   # Fri
            self.assertEqual(ad.next_cadence_slot("sky", "short", now=NOW, taken_days=set()), "2026-11-10T09:00Z")  # Tue
            a = self.plan()[0]
        self.assertEqual((a["op"], a["repo"], a["film"], a["stage"], a["airs"]), ("create", "sky", "", "", "2026-11-13T17:00Z"))
        self.assertEqual(a["title"], "Upload SKY 007 long v02 (Orion) Private, 2026-11-13T17:00Z")

    def test_a_channel_with_no_days_of_its_own_is_given_the_default_channels(self):
        with self.sky():
            self.assertEqual(ad.next_cadence_slot("SKY", "long", now=NOW, taken_days=set()),
                             ad.next_cadence_slot(ad.default_label(), "long", now=NOW, taken_days=set()))

    def test_the_tiktok_note_follows_the_channels_own_setting(self):
        social = {"type": "short", "parent": "SKY:007", "listing": ready_listing(destination="social", status="Ready to post")}
        with self.sky(social={"tiktok": "buffer"}):
            self.assertIn("; SKY TikTok stays Buffer-only)", self.plan(**social)[0]["body"])
        with self.sky():
            self.assertNotIn("TikTok stays", self.plan(**social)[0]["body"])

    def test_only_the_default_channels_films_carry_a_stage_for_the_queue(self):
        own = self.plan(key=f"{ad.default_label()}:041", channel=ad.default_label(), number="041")[0]
        self.assertEqual((own["film"], own["stage"], own["repo"]), ("041", "upload", ad.channels.default()))
        short = self.plan(key=f"{ad.default_label()}:S9", channel=ad.default_label(), number="S9", type="short")[0]
        self.assertEqual((short["film"], short["stage"]), ("", ""))
        unknown = self.plan(key="NOPE:041", channel="NOPE", number="041")[0]
        self.assertEqual((unknown["film"], unknown["stage"], unknown["repo"]), ("", "", ad.channels.default()))

    def test_film_documents_are_read_the_way_each_channel_keeps_them(self):
        import channels, channel_pins
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            sky_root = root / "night-sky"
            sky_root.mkdir()
            (sky_root / "PIPELINE.json").write_text(json.dumps({"films": [{"id": "007", "title": "Orion"}]}))
            kept = channels.pipeline(channels.default())
            film = root / kept["path"].replace("*", "041_Made-Up")
            film.parent.mkdir(parents=True)
            film.write_text(json.dumps({"film": "041", "title": "Made up", "stages": {}}))
            # J2622: this part is about the one-file shape, so History of Science is pinned to it; its real shape (one
            # file per film, read from its own checkout) has no document on a machine without that checkout, as in CI.
            with channel_pins.one_file("hos"), channel_pins.one_file("ww2"), self.sky(), mock.patch.dict("os.environ", {"SKY_REPO": str(sky_root)}):
                docs = ad.load_documents(root)
                self.assertEqual(docs["sky"]["films"][0]["id"], "007")
                self.assertEqual([f["film"] for f in docs[channels.default()]], ["041"])
                self.assertEqual(set(docs), set(channels.slugs()))
            with self.sky(pipeline={"kind": "film_status", "path": "films/*/status.json"}):
                self.assertNotIn("sky", ad.load_documents(root))   # its checkout is not on this machine: nothing to read
            # J2622: a channel with a status file per film is read from its own checkout, as the board's snapshot does
            (sky_root / "studio").mkdir()
            (sky_root / "studio" / "channel.json").write_text("{}")
            (sky_root / "films" / "007_Orion").mkdir(parents=True)
            (sky_root / "films" / "007_Orion" / "status.json").write_text(json.dumps({"film": "007", "title": "Orion", "stages": {}}))
            with self.sky(pipeline={"kind": "film_status", "path": "films/*/status.json"}), \
                    mock.patch.dict("os.environ", {"SKY_REPO": str(sky_root)}):
                docs = ad.load_documents(root)
                self.assertEqual([f["film"] for f in docs["sky"]], ["007"])
                self.assertEqual([f["film"] for f in docs[channels.default()]], ["041"])   # the default channel's, from `root`

    def test_letter_prefixed_film_id_finds_its_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            pkg = root / "02_Video-Projects" / "J01_Journey-To-Every-World" / "11_Upload-Package"
            pkg.mkdir(parents=True)
            manifest = pkg / "PACKAGE_MANIFEST.json"
            manifest.write_text(json.dumps({
                "title": "A Calm Journey", "description": "desc", "tags": ["space"],
                "thumbnail": "/Volumes/data/thumb_A.jpg",
            }))
            self.assertEqual(ad.lp.find_manifest(root, number="J01", vtype="long"), manifest)
            self.assertTrue(ad.lp.for_video({"number": "J01", "type": "long"}, root)["complete"])
            v = {"key": "OWB:OK:J2222", "lane": "approved", "channel": "OWB", "number": "J01", "type": "long",
                 "title": "A Calm Journey", "youtube": None, "approved": {"job": "J2222", "version": "v03"}}
            actions = ad.plan_actions([v], [], now=NOW, root=root)
            self.assertEqual((actions[0]["op"], actions[0]["film"], actions[0]["stage"]), ("create", "J01", "upload"))



class SocialApprovalRegression(unittest.TestCase):
    def test_watch_approval_queue_roundtrip(self):
        import video_tracker as vt
        import jobs as J
        import copy
        source = {"id": "J4417", "status": "done", "repo": "ww2",
                  "body": "Social only, NOT a YouTube Short (FOH Shorts stay paused)",
                  "awaits_ben": {"what": "OK to post via Buffer", "type": "short", "number": "Social 1",
                                 "title": "St Nazaire (FB/IG clip)", "version": "v01", "file": "clip.mp4"}}
        with tempfile.TemporaryDirectory() as d:
            for flags in ({}, {"destination": "buffer"}, {"deliverTo": "social"}, {"socialOnly": True}):
                with self.subTest(flags=flags):
                    src = copy.deepcopy(source)
                    src["awaits_ben"].update(flags)
                    if flags:
                        src["body"] = "A watch card"
                        src["awaits_ben"].update(what="Watch this cut", title="Clip")
                    e = vt.ask_entries([src])[0]
                    self.assertEqual(e["destination"], "social")
                    card = vt.apply_ask(vt.ask_card(e), e, {vt.ask_check_id(e): {"verdict": "ok", "version": "v01", "at": NOW.isoformat()}}, NOW)
                    self.assertEqual(lp.for_video(card, Path(d))["missing"], ["social caption", "social disclosure"])
                    card["social"] = {"caption": "Watch the full film", "isAiGenerated": True}
                    with mock.patch.object(ad, "next_cadence_slot", side_effect=AssertionError("social must not allocate YouTube slot")):
                        actions = ad.plan_actions([card], [], now=NOW, root=Path(d))
                    action = actions[0]
                    self.assertEqual(action["op"], "create")
                    self.assertEqual(action["destination"], "social")
                    self.assertEqual(action["airs"], "")
                    follow = {"id": "J4462", "status": "open"}
                    ad.link_approval(follow, action, {"J4417": src}, agent="macbook", at=NOW)
                    self.assertEqual(follow["approved_from"]["job"], "J4417")
                    self.assertEqual(follow["approved_from"]["destination"], "social")
                    self.assertEqual(vt.approved_entries([follow])[0]["destination"], "social")

    def test_mirrored_youtube_is_not_social_only(self):
        for doc in ({"body": "Upload to YouTube and mirror through Buffer"},
                    {"social": {"hook": "hello", "question": "why?", "alt": "space"}},
                    {"what": "YouTube Short with Facebook/Instagram Buffer mirroring"}):
            self.assertEqual(lp.destination_of(doc), "youtube")

    def test_social_readiness_ignores_youtube_fields(self):
        with tempfile.TemporaryDirectory() as d:
            ready = lp.inspect({"destination": "buffer", "social": {"caption": "hello", "isAiGenerated": False}}, root=Path(d))
            self.assertTrue(ready["complete"])
            self.assertEqual(ready["status"], "Ready to post")
            missing = lp.inspect({"destination": "social", "title": "x", "thumbnail": "/x", "description": "x", "tags": ["x"]}, root=Path(d))
            self.assertFalse(missing["complete"])

    def mixed(self, order):
        cuts = {"yt": {"what": "Watch this Short", "title": "YouTube short", "destination": "youtube", "type": "short",
                       "file": "yt.mp4", "version": "v01"},
                "fb": {"what": "Watch this clip", "title": "Facebook clip", "destination": "social", "type": "short",
                       "file": "fb.mp4", "version": "v01"}}
        return {"id": "J9", "status": "done", "repo": "ww2", "awaits_ben": [dict(cuts[k]) for k in order]}

    def test_mixed_watch_list_keeps_each_cut_on_its_own_destination(self):
        import video_tracker as vt
        import jobs as J
        want = {"yt": "youtube", "fb": "social"}
        for order in (("yt", "fb"), ("fb", "yt")):
            src = self.mixed(order)
            self.assertEqual([e["destination"] for e in vt.ask_entries([src])], [want[k] for k in order])
            for n, k in enumerate(order, 1):
                for start in ("awaits_ben", "awaits_was"):
                    with self.subTest(order=order, entry=n, start=start):
                        src = self.mixed(order)
                        src[start] = src.pop("awaits_ben")
                        job = {"id": "J10", "status": "open"}
                        J.do_approved(job, src, "relay", NOW, entry=n)
                        self.assertEqual(job["approved_from"]["destination"], want[k])
                        self.assertEqual(vt.approved_entries([job, src])[0]["destination"], want[k])

    def test_mixed_watch_list_through_plan_and_link(self):
        import video_tracker as vt
        want = {"yt": "youtube", "fb": "social"}
        with tempfile.TemporaryDirectory() as d:
            for order in (("yt", "fb"), ("fb", "yt")):
                src = self.mixed(order)
                for e, k in zip(vt.ask_entries([src]), order):
                    card = vt.apply_ask(vt.ask_card(e), e, {vt.ask_check_id(e): {"verdict": "ok", "version": "v01", "at": NOW.isoformat()}}, NOW)
                    card["social"] = {"caption": "x", "isAiGenerated": True}
                    action = ad.plan_actions([card], [], now=NOW, root=Path(d))[0]
                    self.assertEqual((action["op"], action["destination"]), ("create", want[k]))
                    self.assertEqual("publishAt in the locked" in action["body"], k == "yt")
                    job = {"id": "J10", "status": "open"}
                    ad.link_approval(job, action, {"J9": self.mixed(order)}, agent="relay", at=NOW)
                    self.assertEqual((job["approved_from"]["destination"], job["approved_from"]["file"]), (want[k], k + ".mp4"))

    def test_silent_entry_does_not_inherit_a_sibling_or_a_brief_about_it(self):
        import video_tracker as vt
        src = {"id": "J9", "status": "done", "body": "Cut A is the Short. Cut B is social only.", "awaits_ben": [
            {"what": "Watch the Short", "file": "a.mp4"}, {"what": "Watch the clip (FB/IG clip)", "file": "b.mp4"}]}
        self.assertEqual([e["destination"] for e in vt.ask_entries([src])], ["", "social"])
        both = {"id": "J9", "status": "done", "body": "Social only.", "awaits_ben": [{"what": "one"}, {"what": "two"}]}
        self.assertEqual([e["destination"] for e in vt.ask_entries([both])], ["social", "social"])

    def test_explicit_youtube_beats_legacy_wording(self):
        e = {"what": "OK to post via Buffer", "title": "x (FB/IG clip)", "destination": "youtube"}
        self.assertEqual(lp.destination_of(e), "youtube")
        self.assertEqual(lp.entry_destination({"body": "Social only", "awaits_ben": e}, e), "youtube")
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(lp.for_video({"destination": "youtube", "type": "short", "listing": {
                "missing": [], "destination": "social"}}, Path(d))["destination"], "youtube")

    def test_negated_and_mirrored_wording_stays_youtube(self):
        for what in ("This Short is not social-only", "Not a social only clip", "YouTube Short, then OK to post via Buffer",
                     "Upload to YouTube; mirror to Facebook and Instagram through Buffer"):
            self.assertEqual(lp.destination_of({"what": what}), "youtube", what)

    def test_shared_card_drops_another_cuts_destination(self):
        import video_tracker as vt
        card = {"destination": "social", "social": {"caption": "x"}}
        vt.carry_destination(card, {"waiting": True})
        self.assertEqual(card["destination"], "social")
        vt.carry_destination(card, {"destination": "", "social": {}})
        self.assertEqual(card, {})

    def test_j4462_relink_keeps_chief_correction(self):
        import copy
        import video_tracker as vt
        rec = {"what": "Ben-approved Facebook/Instagram-only clip: schedule through Buffer", "version": "v01",
               "number": "Social 1", "type": "short", "airs": "2026-12-03T18:00:00Z", "channel": "WW2",
               "card": "WW2:ASK:J4417", "job": "J4417", "okAt": "2026-12-02T18:10:11.588Z", "destination": "social",
               "socialOnly": True}
        job = {"id": "J4462", "status": "open", "after": "J4455", "approved_from": copy.deepcopy(rec)}
        self.assertEqual(vt.approved_entries([job])[0]["destination"], "social")
        ad.link_approval(job, {"key": "WW2:ASK:J4417", "version": "v01", "destination": "youtube"}, {}, agent="relay", at=NOW)
        self.assertEqual(job["approved_from"]["destination"], "social")
        self.assertEqual(job["after"], "J4455")

    def test_legacy_approval_resolves_from_its_own_cut(self):
        src = {"id": "J4417", "body": "Social only, NOT a YouTube Short", "awaits_was": {"what": "Watch", "file": "c.mp4", "version": "v01"}}
        self.assertEqual(lp.approved_destination({"file": "c.mp4", "version": "v01"}, {}, src), "social")
        self.assertEqual(lp.approved_destination({"file": "other.mp4"}, {}, src), "")

    def test_social_files_from_awaits_flags_make_it_ready(self):
        import jobs as J
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "cap.txt").write_text("caption")
            (root / "dis.json").write_text(json.dumps({"isAiGenerated": True, "decision": "this cut"}))
            job = {"id": "J1", "status": "open"}
            J.do_awaits(job, "x", NOW, what="Watch", file="c.mp4", destination="social",
                        caption_file="cap.txt", disclosure_file="dis.json")
            e = job["awaits_ben"]
            self.assertTrue(lp.for_video({"type": "short", **e}, root)["complete"])
            (root / "dis.json").write_text(json.dumps({"isAiGenerated": True, "decision": " "}))
            self.assertEqual(lp.for_video({"type": "short", **e}, root)["missing"], ["social disclosure"])

    def test_social_clip_never_borrows_the_films_youtube_short_package(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            sp = root / "02_Video-Projects" / "005_X" / "10_Shorts" / "A" / "11_Upload-Package"
            sp.mkdir(parents=True)
            (sp / "PACKAGE_MANIFEST.json").write_text(json.dumps({"title": "S", "social": {"caption": "other cut", "disclosure": "x"}}))
            out = lp.for_video({"number": "005", "type": "short", "destination": "social"}, root)
            self.assertEqual(out["missing"], ["social caption", "social disclosure"])


if __name__ == "__main__":
    unittest.main()
