"""1.0 の短い記述子通知を後続版の通知欠落の許容根拠にしない

Offline review aid. No legal conclusion or publication action.
作成者 OpenAI Codex（ChatGPT） · AI-generated
"""
from pathlib import Path
import unittest
import json
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[3] / "LICENSES"


def expanded(version, sample):
    if version == "1.0":
        return sample + " Full text: <location of this file> SPDX-License-Identifier: ACD-1.0"
    return sample


class Sample(unittest.TestCase):
    def test_full_template(self):
        for version in ("1.0", "1.4", "1.5", "1.6"):
            with self.subTest(version=version):
                stem = "ACD-" + version
                sample = json.loads((BASE / (stem + ".machine.json")).read_bytes())["notice"]
                xml = ET.parse(BASE / (stem + ".spdx.xml"))
                header, = xml.findall(".//{*}standardLicenseHeader")
                expected = " ".join(" ".join(header.itertext()).split())
                self.assertEqual(expanded(version, sample), expected)
                text = (BASE / (stem + ".txt")).read_text(encoding="utf-8")
                self.assertEqual(" ".join(text.split()).count(expected), 1)
                self.assertNotEqual(expanded(version, sample.rsplit(" ", 1)[0]), expected)

    def test_legacy_suffix_is_version_bound(self):
        self.assertNotEqual(expanded("1.0", "copy"), expanded("1.4", "copy"))


if __name__ == "__main__":
    unittest.main()
