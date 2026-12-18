import itertools
import random
import unittest
from fractions import Fraction

from patterns import (expected_flips, expected_flips_by_chain, odds_second_beats_first,
                      probability_second_first, simulate, overlaps)


def play(a, b, rng):
    recent = ""
    while True:
        recent = (recent + rng.choice("HT"))[-max(len(a), len(b)):]
        if recent.endswith(a):
            return "a"
        if recent.endswith(b):
            return "b"


class Patterns(unittest.TestCase):
    def test_known_waits(self):
        self.assertEqual([expected_flips(p) for p in ("H", "HT", "HH", "HHT", "HTH", "HHH")], [2, 4, 6, 8, 10, 14])
        self.assertEqual(expected_flips("H" * 8), 510)
        self.assertEqual(overlaps("HTH", "HTH"), [1, 3])

    def test_overlap_sum_equals_the_chain_for_every_pattern_up_to_nine(self):
        count = 0
        for n in range(1, 10):
            for flips in itertools.product("HT", repeat=n):
                p = "".join(flips)
                self.assertEqual(expected_flips_by_chain(p), expected_flips(p), p)
                count += 1
        self.assertEqual(count, 1022)

    def test_heads_and_tails_swapped_gives_the_same_wait(self):
        swap = str.maketrans("HT", "TH")
        for flips in itertools.product("HT", repeat=7):
            p = "".join(flips)
            self.assertEqual(expected_flips(p), expected_flips(p.translate(swap)))
            self.assertEqual(expected_flips(p), expected_flips(p[::-1]))      # and reversed

    def test_simulation_is_close(self):
        for p, tolerance in (("HT", 0.1), ("HH", 0.15), ("HTH", 0.3), ("HHH", 0.4)):
            self.assertAlmostEqual(simulate(p, 40_000, seed=3), expected_flips(p), delta=tolerance)

    def test_penneys_game(self):
        self.assertEqual(odds_second_beats_first("HHH", "THH"), (7, 1))
        self.assertEqual(probability_second_first("HHH", "THH"), Fraction(7, 8))
        self.assertEqual(probability_second_first("HTH", "HHT"), Fraction(2, 3))
        self.assertEqual(probability_second_first("HH", "TH"), Fraction(3, 4))
        self.assertEqual(probability_second_first("HT", "TH"), Fraction(1, 2))
        # THTH takes longer to appear on its own (20 flips against 18) and still comes first 9 times in 14
        self.assertEqual(expected_flips("HTHH"), 18)
        self.assertEqual(expected_flips("THTH"), 20)
        self.assertEqual(probability_second_first("HTHH", "THTH"), Fraction(9, 14))

    def test_penney_odds_against_play(self):
        rng = random.Random(8)
        for a, b in (("HHH", "THH"), ("HTH", "HHT"), ("HTHH", "THTH"), ("TTH", "HTT")):
            wins = sum(play(a, b, rng) == "b" for _ in range(40_000)) / 40_000
            self.assertAlmostEqual(wins, float(probability_second_first(a, b)), delta=0.012)

    def test_bad_input(self):
        for bad in ("", "HX", "ht"):
            with self.assertRaises(ValueError):
                expected_flips(bad)
        with self.assertRaises(ValueError):
            odds_second_beats_first("HHT", "HT")


if __name__ == "__main__":
    unittest.main()
