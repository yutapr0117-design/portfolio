"""前後2冊の逐条解説で一条の重複が別の一条の欠落を隠さないようにする

Offline review aid. No legal conclusion or publication action.
作成者 OpenAI Codex（ChatGPT） · AI-generated
"""
from pathlib import Path
import unittest
import re

BASE = Path(__file__).resolve().parents[3] / "LICENSES"


def matches(terms, first, second):
    if not terms or len(terms) != len(set(terms)):
        return False
    cut = terms.index("9.1")
    return first == terms[:cut] and second == terms[cut:]


class Books(unittest.TestCase):
    def test_sections_in_order(self):
        def read(suffix):
            return (BASE / ("ACD-1.4" + suffix)).read_text(encoding="utf-8")

        def rows(part):
            return re.findall(r"^\| \*\*(\d+\.\d+)\*\* \|", read(part), re.M)

        terms = re.findall(r"^  (\d+\.\d+) ", read(".txt"), re.M)
        self.assertEqual(len(terms), 80)
        one = rows(".clause-reference.md")
        two = rows(".clause-reference-2.md")
        self.assertTrue(matches(terms, one, two), (one, two))

    def test_total_is_insufficient(self):
        reference = ["8.5", "8.6", "9.1", "9.2"]
        for first, second in [(["8.5", "8.6"], ["8.6", "9.2"]),
                              (["8.6", "8.5"], ["9.1", "9.2"]),
                              (["8.5"], ["8.6", "9.1", "9.2"])]:
            self.assertFalse(matches(reference, first, second))


if __name__ == "__main__":
    unittest.main()
