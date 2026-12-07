"""Tests for guess.py (Number Guessing Game). Put this file next to guess.py and run:
    python -m unittest -v test_guess
The tests type answers for you and read what the game prints."""
import builtins
import contextlib
import io
import unittest
from unittest import mock

import guess


def run_game(level, secret, answers):
    """Plays guess.play(level, secret) with the given typed answers. Returns (result, printed text, unused answers)."""
    answers = list(answers)

    def fake_input(prompt=""):
        print(prompt, end="")
        if not answers:
            raise AssertionError("the game asked for more input than expected")
        return answers.pop(0)

    out = io.StringIO()
    with mock.patch.object(builtins, "input", fake_input), contextlib.redirect_stdout(out):
        result = guess.play(level, secret=secret)
    return result, out.getvalue(), answers


class TestHints(unittest.TestCase):
    def test_every_hint(self):
        for secret, g, want in [(50, 70, "Too High"), (50, 30, "Too Low"), (50, 50, "Correct"), (1, 1, "Correct"), (1, 2, "Too High"),
                                (100, 99, "Too Low"), (100, 100, "Correct"), (37, 38, "Too High"), (37, 36, "Too Low")]:
            with self.subTest(secret=secret, guess=g):
                self.assertEqual(guess.get_hint(secret, g), want)


class TestParsing(unittest.TestCase):
    def test_whole_numbers_in_range(self):
        for text, want in [("42", 42), (" 42 ", 42), ("1", 1), ("100", 100), ("007", 7)]:
            with self.subTest(text=text):
                self.assertEqual(guess.parse_guess(text, 1, 100), want)

    def test_everything_else_is_refused(self):
        for text in ["", "   ", "abc", "forty", "4 2", "12.5", "1e3", "0x10", "42abc", "0", "101", "-5"]:
            with self.subTest(text=text):
                self.assertIsNone(guess.parse_guess(text, 1, 100))


class TestLevels(unittest.TestCase):
    def test_levels(self):
        self.assertGreaterEqual(len(guess.LEVELS), 2, "add at least two levels, for example easy and hard")
        for name, lv in guess.LEVELS.items():
            with self.subTest(level=name):
                self.assertGreaterEqual(lv["high"] - lv["low"], 3, "the range should hold more than a few numbers")
                self.assertGreater(lv["attempts"], 2, "give the player at least 3 attempts")
        ranges = {(lv["low"], lv["high"]) for lv in guess.LEVELS.values()}
        self.assertEqual(len(ranges), len(guess.LEVELS), "each level needs its own range")


class TestGame(unittest.TestCase):
    def test_win_counts_only_valid_guesses(self):
        name, lv = max(guess.LEVELS.items(), key=lambda kv: kv[1]["attempts"])
        secret = lv["low"] + 1
        result, text, left = run_game(name, secret, ["abc", "", str(lv["high"]), str(lv["low"]), str(secret)])
        self.assertEqual(result, 3, "3 valid guesses were made; letters and empty input must not count")
        self.assertIn("Too High", text)
        self.assertIn("Too Low", text)
        self.assertEqual(left, [], "the game should stop asking after the correct guess")

    def test_running_out_of_attempts(self):
        for name, lv in guess.LEVELS.items():
            with self.subTest(level=name):
                secret = lv["high"] - 1
                result, text, left = run_game(name, secret, [str(lv["low"])] * lv["attempts"])
                self.assertIsNone(result, "play() returns None when the attempts run out")
                self.assertEqual(left, [], "the game should stop after the last attempt")
                self.assertIn(str(secret), text, "tell the player the number at the end")


if __name__ == "__main__":
    unittest.main(verbosity=2)
