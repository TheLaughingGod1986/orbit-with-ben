#!/usr/bin/env python3
"""film_score.py: a finished film's marks come from what was measured on the cut, and a missing one never passes."""
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import film_score  # noqa: E402

GOOD = {"id": "WW2:001", "seconds": 1200, "measured": {
    "storyStarts": 20, "answerGivenAway": False, "questionAsked": True, "answeredAt": 960, "followed": "all through",
    "payoffs": ["a", "b"], "longestPicture": 12}}


def film(**measured):
    return {**GOOD, "measured": {**GOOD["measured"], **measured}}


class FilmScore(unittest.TestCase):
    def test_a_film_that_meets_every_mark_is_ready(self):
        g = film_score.grade(GOOD)
        self.assertEqual((g["total"], g["outOf"], g["ready"]), (10, 10, True))

    def test_each_check_steps_down(self):
        cases = [("opening", {"storyStarts": 41}, 1), ("opening", {"storyStarts": 71}, 0),
                 ("opening", {"answerGivenAway": True}, 0), ("question", {"answeredAt": 700}, 1),
                 ("question", {"answeredAt": 500}, 0), ("question", {"questionAsked": False}, 0),
                 ("people", {"followed": "partly"}, 1), ("people", {"followed": "no"}, 0),
                 ("payoff", {"payoffs": ["a"]}, 1), ("payoff", {"payoffs": []}, 0),
                 ("pictures", {"longestPicture": 19}, 1), ("pictures", {"longestPicture": 19.5}, 0)]
        for key, measured, want in cases:
            with self.subTest(key=key, measured=measured):
                self.assertEqual(film_score.grade(film(**measured))["points"][key], want)

    def test_one_zero_stops_a_film_even_at_eight(self):
        g = film_score.grade(film(payoffs=[]))
        self.assertEqual(g["total"], 8)
        self.assertFalse(g["ready"])

    def test_a_missing_measurement_is_unknown_never_a_pass(self):
        for key in ("storyStarts", "answeredAt", "followed", "payoffs", "longestPicture"):
            with self.subTest(key=key):
                g = film_score.grade(film(**{key: None}))
                self.assertIsNone(g["total"])
                self.assertIsNone(g["ready"])

    def test_title_and_thumbnail_are_two_points_each(self):
        full = {"titlePlain": True, "titleHook": True, "thumbReads": True, "thumbSameStory": True}
        self.assertEqual(film_score.packaging({"packaging": full})["total"], 4)
        one_off = film_score.packaging({"packaging": {**full, "thumbSameStory": False}})
        self.assertEqual((one_off["title"], one_off["thumbnail"], one_off["total"]), (2, 1, 3))
        self.assertIsNone(film_score.packaging({"packaging": {**full, "thumbReads": None}})["total"])
        self.assertIsNone(film_score.packaging({}))

    def test_first_score_needs_8_and_5_topic_points(self):
        """Ben, 23 Dec 2026: "Ok go with 8 out of 10 for both"."""
        ready = lambda topic, pack: film_score.first_score(topic, {"total": pack})["ready"]  # noqa: E731
        self.assertTrue(ready(5, 3))
        self.assertFalse(ready(5, 2))    # 7 of 10
        self.assertFalse(ready(4, 4))    # 8 of 10, but the topic is weak
        self.assertIsNone(ready(None, 4))
        self.assertIsNone(ready(6, None))

    def test_first_score_adds_the_topic_and_is_unknown_while_either_half_is(self):
        pack = {"total": 3}
        first = film_score.first_score(6, pack)
        self.assertEqual((first["total"], first["outOf"], first["ready"]), (9, 10, True))
        self.assertIsNone(film_score.first_score(None, pack)["total"])
        self.assertIsNone(film_score.first_score(6, {"total": None})["total"])
        self.assertIsNone(film_score.first_score(6, None))

    def test_no_ledger_gives_an_empty_score(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(film_score.build(pathlib.Path(d))["films"], {})

    def test_the_real_ledger_is_complete(self):
        ledger = json.loads((film_score.ROOT / film_score.LEDGER).read_text())
        ids = [f["id"] for f in ledger["films"]]
        self.assertEqual(len(ids), len(set(ids)))
        for f in ledger["films"]:
            g = film_score.grade(f)
            with self.subTest(film=f["id"]):
                self.assertIsNotNone(g["total"], "every row needs all five measurements")
                self.assertTrue(f["markedAt"] and f["markedBy"])
                self.assertIsInstance(f["knewResult"], bool)
                self.assertTrue(all(c["why"] for c in g["checks"]))
                if g["packaging"] is None:  # a cut sent back may wait for its re-mark; a film that passes may not
                    self.assertTrue(f.get("fixes"), "no title and thumbnail mark, and nothing sent back")
                else:
                    self.assertTrue(all(c["why"] for c in g["packaging"]["checks"]))


class FirstLook(unittest.TestCase):
    """The title's subject is seen by 0:03 and named by 0:10 (Ben, 27 Dec 2026)."""

    def mark(self, at="2026-12-28", **measured):
        return film_score.grade({**film(**measured), "markedAt": at})

    def test_a_film_that_shows_and_names_its_subject_at_once_is_ready(self):
        g = self.mark(subjectSeen=3, subjectNamed=10)
        self.assertEqual((g["firstLook"]["ok"], g["ready"], g["fixes"]), (True, True, []))

    def test_a_late_subject_holds_a_ten_out_of_ten_and_names_the_fix(self):
        g = self.mark(at="2026-12-22", subjectSeen=19.3, subjectNamed=19.3)
        self.assertEqual((g["total"], g["ready"]), (10, False))
        self.assertIn("0:19", g["fixes"][0])
        self.assertEqual(len(g["fixes"]), 2)
        self.assertFalse(self.mark(subjectSeen=0, subjectNamed=11)["ready"])
        self.assertFalse(self.mark(subjectSeen=4)["ready"], "late on either is a miss, even with the other unread")

    def test_not_checked_is_unknown_from_the_day_it_began_and_leaves_older_marks_alone(self):
        self.assertIsNone(self.mark()["ready"])
        self.assertIsNone(self.mark(subjectSeen=0)["ready"])
        old = self.mark(at="2026-12-27")
        self.assertEqual((old["ready"], old["firstLook"]["ok"]), (True, None))

    def test_it_adds_no_points_and_never_lifts_a_weak_film(self):
        self.assertFalse(self.mark(subjectSeen=0, subjectNamed=0, payoffs=[])["ready"])
        self.assertEqual(self.mark(subjectSeen=0, subjectNamed=0)["outOf"], 10)


class LoudEnough(unittest.TestCase):
    """The finished mix is about -14 LUFS (31 Dec 2026: three films passed everything else 5 dB too quiet)."""

    def mark(self, at="2027-01-01", **measured):
        return film_score.grade({**film(subjectSeen=0, subjectNamed=1, **measured), "markedAt": at})

    def test_a_film_at_the_right_volume_is_ready(self):
        for lufs in (-16, -14.4, -13):
            g = self.mark(loudness=lufs)
            self.assertEqual((g["loud"]["ok"], g["ready"], g["fixes"], g["total"]), (True, True, [], 10))

    def test_a_quiet_or_loud_film_goes_back_whatever_its_marks_or_date(self):
        g = self.mark(at="2026-12-31", loudness=-19.3)
        self.assertEqual((g["total"], g["ready"]), (10, False))
        self.assertIn("too quiet (-19.3 LUFS", g["fixes"][0])
        self.assertIn("too loud", self.mark(loudness=-11)["fixes"][0])

    def test_not_read_is_unknown_from_new_year_and_leaves_older_marks_alone(self):
        self.assertIsNone(self.mark()["ready"])
        old = self.mark(at="2026-12-31")
        self.assertEqual((old["ready"], old["loud"]["ok"]), (True, None))

    def test_a_miss_counts_even_while_the_opening_is_unread(self):
        self.assertIs(film_score.grade({**film(loudness=-20), "markedAt": "2027-01-01"})["ready"], False)


class Viewers(unittest.TestCase):
    """What viewers did sits beside the marks and never changes them."""

    def test_it_never_changes_a_mark(self):
        g = film_score.grade({**GOOD, "viewers": {"clicked": 0.2, "shown": 5000, "homeStayed": 5, "homeViews": 900}})
        self.assertEqual((g["total"], g["ready"]), (10, True))
        self.assertEqual(g["viewers"]["small"], [])

    def test_thin_readings_say_so_and_an_empty_one_is_nothing(self):
        v = film_score.viewers({"viewers": {"clicked": 2.3, "shown": 700, "at1": 91, "at10": 68, "watchers": 129}})
        self.assertEqual((v["small"], v["at1"], v["homeStayed"]), (["clicked"], 91, None))
        self.assertEqual(film_score.viewers({"viewers": {"clicked": 2.0}})["small"], ["clicked"], "no size is a thin reading")
        for none in ({}, {"viewers": None}, {"viewers": {}}, {"viewers": {"shown": 400}}):
            self.assertIsNone(film_score.viewers(none))


class SecondOpinion(unittest.TestCase):
    def test_it_sits_beside_the_score_and_never_changes_it(self):
        film = {"id": "X", "seconds": 1000, "measured": {"storyStarts": 5, "questionAsked": True, "answeredAt": 900,
                                                         "followed": "all through", "payoffs": ["a", "b"], "longestPicture": 8}}
        with_mark = film_score.grade({**film, "second": {"mark": 5, "by": "gemini", "at": "2026-12-22"}})
        self.assertEqual(with_mark["total"], film_score.grade(film)["total"])
        self.assertEqual(with_mark["second"]["mark"], 5)

    def test_missing_or_impossible_marks_are_left_out(self):
        for bad in (None, {}, {"mark": None}, {"mark": 11}, {"mark": "9"}, {"mark": True}, 9):
            self.assertIsNone(film_score.grade({"id": "X", "second": bad})["second"], bad)


if __name__ == "__main__":
    unittest.main()
