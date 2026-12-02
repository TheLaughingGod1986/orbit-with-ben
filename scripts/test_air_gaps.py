"""J4241: a film airing within 14 days whose next stage has no live job is flagged, once, and counted in the idle note."""
import datetime as dt
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import workflow_handoffs as h  # noqa: E402

AT = dt.datetime(2026, 11, 30, 22, tzinfo=dt.timezone.utc)


def film(air="2026-12-08", **stages):
    base = {"topic": {"state": "done"}, "script": {"state": "done"}, "sources": {"state": "done"},
            "vo": {"state": "done"}, "shots": {"state": "skip"}, "picture": {"state": "todo"}}
    base.update(stages)
    return {"film": "015", "title": "Fixture Boat", "air": air, "stages": base, "claims": []}


def recs(record):
    return [("ww2", "015", record)]


class AirGaps(unittest.TestCase):
    def gaps(self, record, jobs=(), up=()):
        return h.air_gaps({"jobs": list(jobs)}, recs(record), AT, up)

    def test_next_stage_without_a_job_is_flagged(self):
        [g] = self.gaps(film())
        self.assertEqual((g["channel"], g["film"], g["stage"], g["air"]), ("ww2", "015", "picture", "2026-12-08"))
        self.assertIn("WW2:015 Fixture Boat airs 2026-12-08: picture has no live job", h.describe_gap(g))

    def test_open_claimed_or_blocked_job_naming_film_and_stage_covers_it(self):
        for status in ("open", "claimed", "blocked"):
            for name in ("015", "WW2:015"):
                job = {"id": "J1", "repo": "ww2", "film": name, "stage": "picture", "status": status}
                self.assertEqual(self.gaps(film(), [job]), [], (status, name))

    def test_done_job_other_stage_or_other_channel_does_not_cover_it(self):
        for job in ({"id": "J1", "repo": "ww2", "film": "015", "stage": "picture", "status": "done"},
                    {"id": "J2", "repo": "ww2", "film": "015", "stage": "edit", "status": "open"},
                    {"id": "J3", "repo": "hos", "film": "015", "stage": "picture", "status": "open"}):
            self.assertEqual(len(self.gaps(film(), [job])), 1, job)

    def test_doing_by_a_down_agent_is_no_live_job(self):
        record = film(picture={"state": "doing", "owner": "cursor"})
        [g] = self.gaps(record, up={"codex"})
        self.assertEqual(g["state"], "doing")
        self.assertIn("cursor, who is down", h.describe_gap(g))
        self.assertEqual(self.gaps(record, up={"cursor"}), [])

    def test_live_stage_claim_by_an_up_agent_covers_it(self):
        record = film()
        record["claims"] = [{"stage": "picture", "by": "codex", "eta": "2026-11-30T23:00:00Z"}]
        self.assertEqual(self.gaps(record, up={"codex"}), [])
        self.assertEqual(len(self.gaps(record, up=set())), 1)

    def test_only_films_airing_within_fourteen_days(self):
        self.assertEqual(self.gaps(film(air="2026-12-15")), [])
        self.assertEqual(self.gaps(film(air="2026-11-29")), [])
        self.assertEqual(self.gaps(film(air="")), [])
        self.assertEqual(len(self.gaps(film(air="2026-12-14"))), 1)

    def test_fully_finished_film_is_not_flagged(self):
        record = film(picture={"state": "done"})
        record["stages"] = {k: {"state": "done"} for k in record["stages"]}
        self.assertEqual(self.gaps(record), [])

    def test_reads_fixture_film_folder_on_disk(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp) / "015_Fixture-Boat"
            folder.mkdir()
            (folder / "status.json").write_text(json.dumps(film()))
            with patch.object(h.channels, "slugs", return_value=["ww2"]), \
                    patch.object(h.channels, "films_dir", return_value=pathlib.Path(tmp)), \
                    patch.object(h.channels, "repo_path", return_value=pathlib.Path(tmp)):
                rows = list(h.channel_records())
        self.assertEqual([(c, f) for c, f, _ in rows], [("ww2", "015")])
        self.assertEqual(len(h.air_gaps({"jobs": []}, rows, AT)), 1)


class RelayTick(unittest.TestCase):
    def test_posts_one_line_per_new_gap_and_counts_in_idle_note(self):
        import chief_relay as cr
        with tempfile.TemporaryDirectory() as tmp:
            state = pathlib.Path(tmp)
            posts = []
            with patch.object(cr, "d", lambda *p: state.joinpath(*p)), \
                    patch.object(cr, "workers_up", return_value=set()), \
                    patch.object(cr, "STUDIO", state / "no-studio"), \
                    patch.object(h, "channel_records", return_value=recs(film())), \
                    patch.object(cr, "log", lambda *_: None):
                gaps = cr.check_air_gaps(AT, post=lambda m: posts.append(m) or True)
                self.assertEqual(len(gaps), 1)
                cr.check_air_gaps(AT, post=lambda m: posts.append(m) or True)
                self.assertEqual(len(posts), 1)
                self.assertIn("WW2:015", posts[0])
                self.assertIn("1 film with no next job", cr.idle_reason([], AT))
                with patch.object(h, "channel_records", return_value=recs(film(picture={"state": "done"}))):
                    cr.check_air_gaps(AT, post=lambda m: posts.append(m) or True)
                self.assertNotIn("no next job", cr.idle_reason([], AT))
        self.assertIn("2 films with no next job", cr.idle_reason([], AT, air_gaps=[{}, {}]))

    def test_failed_post_is_retried_next_tick(self):
        import chief_relay as cr
        with tempfile.TemporaryDirectory() as tmp:
            state = pathlib.Path(tmp)
            posts = []
            with patch.object(cr, "d", lambda *p: state.joinpath(*p)), \
                    patch.object(cr, "workers_up", return_value=set()), \
                    patch.object(cr, "STUDIO", state / "no-studio"), \
                    patch.object(h, "channel_records", return_value=recs(film())), \
                    patch.object(cr, "log", lambda *_: None):
                cr.check_air_gaps(AT, post=lambda m: False)
                cr.check_air_gaps(AT, post=lambda m: posts.append(m) or True)
        self.assertEqual(len(posts), 1)


if __name__ == "__main__":
    unittest.main()
