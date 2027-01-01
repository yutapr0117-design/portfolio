"""patentの出現回数を左右する重複本文と回数の差を測る。

IDを重みとする868回と全文を重みとする745回を区別。差123回を本文ごとの重複から復元し、出現回数を特許許諾の強弱に使わないための対照を置く。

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


class MentionWeight(unittest.TestCase):
    def counts(self, rows):
        values, duplicates = {}, Counter()
        for key, digest in reviewed().items():
            n = int(rows[key][1] or 0)
            self.assertEqual(values.setdefault(digest, n), n, key)
            duplicates[digest] += 1
        weighted = sum(n * duplicates[d] for d, n in values.items())
        surplus = sum(n * (duplicates[d] - 1) for d, n in values.items())
        return weighted, sum(values.values()), surplus

    def test_adjustment(self):
        self.assertEqual(self.counts(census()), (868, 745, 123))

    def test_one_changed_count(self):
        rows = census()
        rows["OFL-1.1-RFN"][1] = "2"
        with self.assertRaisesRegex(AssertionError, "OFL"):
            self.counts(rows)


if __name__ == "__main__":
    unittest.main()
