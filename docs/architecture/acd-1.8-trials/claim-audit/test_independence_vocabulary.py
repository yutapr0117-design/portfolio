"""独立性の測定で「併存する」と「相手が無効でも成立する」を別々に試す。

1.4 §2.4と1.8 §2.7で併存と他の行為の効力への非依存を独立に確認。見出し Independence だけで合格しない。効果の同一性は人の再読に残す。

Internal, offline review of the cited repository snapshot. No legal determination.
"""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[4]
L = ROOT / "LICENSES"


def clause(path, number):
    text = (ROOT / path).read_text(encoding="utf-8")
    body = text.split("\n" + "-" * 80 + "\n")[1]
    pattern = r"^  " + re.escape(number) + r" +(.+?)(?=\n  \d+\.\d+ |\n\d+\. |\nEND OF TERMS)"
    raw, = re.findall(pattern, body, re.M | re.S)
    return " ".join(raw.split())


BASE = "LICENSES/ACD-1.4.txt"
TRIAL = "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"


sys.path.insert(0, str(ROOT / ".github/scripts"))
try:
    import measure_gap_claim as gap
finally:
    sys.path.pop(0)


class IndependenceVocabulary(unittest.TestCase):
    def clues(self, text):
        cumulative = "cumulatively" in text
        independent = ("none is conditioned on another being effective or on another's failure" in text
                       or "whether or not another is effective" in text)
        return cumulative, independent

    def test_two_properties(self):
        old, new = clause(BASE, "2.4"), clause(TRIAL, "2.7")
        self.assertEqual(self.clues(old), (True, True))
        self.assertEqual(self.clues(new), (True, True))
        self.assertEqual(self.clues(new.replace("cumulatively", "separately")), (False, True))
        self.assertEqual(self.clues(new.replace("whether or not", "only if")), (True, False))
        self.assertEqual(self.clues("Independence."), (False, False))
        self.assertNotIn("independent(ly) of", gap.directions(new))
        self.assertIn("independent(ly) of", gap.directions(old))


if __name__ == "__main__":
    unittest.main()
