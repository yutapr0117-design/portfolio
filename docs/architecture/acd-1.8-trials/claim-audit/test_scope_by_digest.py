"""特許の四群を全文単位で再集計し、同じ本文の水増しが射程比較に効くか調べる。

全文単位では P0〜P3 は71・53・3・4。重複は前二群に各5件あり、広い射程を検討する7件は互いに異なる。許諾の選択肢そのものは統合しない。

Internal, offline review of the cited repository snapshot. No legal determination.
"""
from collections import Counter
from pathlib import Path
import ast
import unittest

ROOT = Path(__file__).resolve().parents[4]
L = ROOT / "LICENSES"


def census():
    rows = {}
    for line in (L / "ACD-1.0.gap-census.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| `"):
            name, *fields = [x.strip(" `") for x in line.split("|")[1:-1]]
            if name in rows or len(fields) != 10:
                raise ValueError(line)
            rows[name] = fields
    if len(rows) != 141:
        raise ValueError("Re-evaluate this dated population")
    return rows


def reviewed():
    source = ROOT / ".github/scripts/generate_gap_census.py"
    assignments = [node for node in ast.parse(source.read_text(encoding="utf-8")).body
                   if isinstance(node, ast.Assign)
                   and getattr(node.targets[0], "id", "") == "REVIEWED_TEXT_SHA256"]
    node, = assignments
    data = ast.literal_eval(node.value)
    if len(data) != len(node.value.keys) or len(data) != 141:
        raise ValueError("Expected one full digest per reviewed identifier")
    return data


class ScopeByDigest(unittest.TestCase):
    def grouped(self, rows):
        keys = reviewed()
        self.assertEqual(rows.keys(), keys.keys())
        by_digest = {}
        for name, fields in rows.items():
            digest = keys[name]
            self.assertEqual(digest[:12], fields[0], name)
            group = fields[3]
            self.assertEqual(by_digest.setdefault(digest, group), group, name)
        return Counter(by_digest.values())

    def test_population(self):
        rows = census()
        self.assertEqual(Counter(r[3] for r in rows.values()),
                         {"—": 76, "S1": 58, "S2": 3, "S3": 4})
        self.assertEqual(self.grouped(rows), {"—": 71, "S1": 53, "S2": 3, "S3": 4})

    def test_inconsistent_twins(self):
        rows = census()
        rows["CAL-1.0-Combined-Work-Exception"][3] = "S2"
        with self.assertRaisesRegex(AssertionError, "CAL"):
            self.grouped(rows)


if __name__ == "__main__":
    unittest.main()
