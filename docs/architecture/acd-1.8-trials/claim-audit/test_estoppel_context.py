"""禁反言の doing so が指す行為を句点の手前まで戻って比較する。

1.4 §2.5の一文と1.8試案 §5.3の二文にある指示関係を実測する。検出器の other は否定を意味しない。出力には隣接する二文を残す。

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


class EstoppelContext(unittest.TestCase):
    def pair(self, paragraph):
        sentences = gap.sentences(paragraph)
        for before, after in zip(sentences, sentences[1:]):
            if (before.startswith("The Dedicator covenants not to assert that,")
                    and "for want of consideration or formality" in before
                    and before.endswith("this Dedication is revocable or ineffective.")
                    and after == "To the fullest extent the law permits, the Dedicator is estopped from doing so."):
                return before, after

    def test_local_antecedent(self):
        old = clause(BASE, "2.5")
        current = clause(TRIAL, "5.3")
        self.assertIn("ineffective, and is estopped from doing so", old)
        before, after = self.pair(current)
        print(before, after)
        self.assertIsNone(self.pair(after))
        self.assertIsNone(self.pair(after + " " + before))
        self.assertIsNone(self.pair(current.replace("Dedicator", "recipient", 1)))


if __name__ == "__main__":
    unittest.main()
