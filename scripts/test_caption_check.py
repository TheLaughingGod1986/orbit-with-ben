#!/usr/bin/env python3
import unittest

import caption_check as c


def srt(*lines):
    return "\n\n".join(f"{i}\n00:00:{i:02d},000 --> 00:00:{i + 1:02d},000\n{x}" for i, x in enumerate(lines, 1))


class CaptionCheck(unittest.TestCase):
    def test_a_name_spelled_another_way_fails_with_its_time(self):
        fails, looks = c.compare("That morning Ensign Bert Earnest flies an Avenger.",
                                 srt("That morning Ensign", "Burt Ernest flies an Avenger."))
        self.assertEqual(looks, [])
        self.assertEqual(len(fails), 1)
        self.assertTrue(fails[0].startswith("00:02"), fails)

    def test_figures_and_number_words_are_the_same(self):
        for said, shown in (("on June fourth, 1942", "on June 4th, nineteen forty-two"), ("at 2300", "at twenty-three hundred"),
                            ("at 0102", "at oh one oh two"), ("at one oh four", "at 1:04"), ("about 105 mph", "about a hundred and five miles per hour"),
                            ("thirty-six planeloads", "36 plane loads"), ("ten percent of them", "10% of them"),
                            ("at one o'clock", "at 1:00"), ("two thousand feet", "2,000 feet"), ("the 704th", "the seven hundred and fourth"),
                            ("on the twenty-second", "on the 22nd"), ("a P-51B over Kent", "a P fifty one B over Kent"), ("the BMW D2 engine", "the BMW D two engine"), ("June 4, he", "June the 4th of, he")):
            self.assertEqual(c.compare(f"It was {said} then.", srt(f"It was {shown} then.")), ([], []), (said, shown))

    def test_a_different_number_fails(self):
        fails, _ = c.compare("They lost fifteen aircraft there.", srt("They lost fifty aircraft there."))
        self.assertEqual(len(fails), 1)

    def test_spelling_and_hyphens_and_accents_pass(self):
        self.assertEqual(c.compare("Near Sainte-M\u00e8re-\u00c9glise the armoured gun-sight was grey, in the centre. Paul Smith, Jr. criticised it.",
                                   srt("Near Sainte-Mere-Eglise the armored gunsight was gray, in the center. Paul Smith Junior criticized it.")), ([], []))

    def test_another_word_is_a_look_not_a_fail(self):
        fails, looks = c.compare("Ships came. The pilot saw the ships slow.", srt("Ships came. The pilots saw the ship slow."))
        self.assertEqual((len(fails), len(looks)), (0, 2))

    def test_a_missing_sentence_is_shown(self):
        _, looks = c.compare("The crew waited. Nobody on the bridge said a word. Then it moved.", srt("The crew waited. Then it moved."))
        self.assertEqual(len(looks), 1)
        self.assertIn("not in the captions", looks[0])


if __name__ == "__main__":
    unittest.main()
