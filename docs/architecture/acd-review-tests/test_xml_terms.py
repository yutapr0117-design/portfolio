"""申請対象の XML を再生成器から独立して英語の全条と突き合わせる

Offline review aid. No legal conclusion or publication action.
作成者 OpenAI Codex（ChatGPT） · AI-generated
"""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[3] / "LICENSES"
NS = "{http://www.spdx.org/license}"


def operative(value):
    start = "1. DEFINITIONS"
    words = " ".join(value.split())
    if words.count(start) != 1 or not words.endswith("END OF TERMS"):
        raise ValueError("check the terms boundaries")
    return words[words.index(start):].split()


class XmlTerms(unittest.TestCase):
    def test_all_words_and_order(self):
        for version in ("1.0", "1.4", "1.5", "1.6"):
            with self.subTest(version=version):
                stem = "ACD-" + version
                doc = ET.parse(BASE / (stem + ".spdx.xml"))
                body, = doc.findall(f"{NS}license/{NS}text")
                original = (BASE / (stem + ".txt")).read_text(encoding="utf-8")
                self.assertEqual(operative(original), operative(" ".join(body.itertext())))

    def test_controls(self):
        original = "1. DEFINITIONS\n2. You need not sign.\nEND OF TERMS"
        self.assertEqual(operative(original), operative(original.replace(" ", "\n  ")))
        for change in ("", "not not "):
            self.assertNotEqual(operative(original), operative(original.replace("not ", change)))


if __name__ == "__main__":
    unittest.main()
