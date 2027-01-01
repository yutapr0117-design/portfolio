"""特許の明示許諾を65件のまま入れ替えても結論が同じかを検証する。

64・65・65・66件の四つの読みを比較。基準の65件を別の65件に替えると二つの識別子が入れ替わる。いずれも既存の条件なし3件との共通部分は空。未分類の特許範囲は補わない。

Internal, offline review of the cited repository snapshot. No legal determination.
"""
from pathlib import Path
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


class OptionalPatents(unittest.TestCase):
    def test_four_conventions(self):
        rows = census()
        grants = {k for k, r in rows.items() if r[2] == "明示"}
        pledge = {k for k, r in rows.items() if r[2] == "明示（不行使）"}
        election = {k for k, r in rows.items() if r[2] == "選択式"}
        self.assertEqual(pledge, {"CECILL-2.1"})
        self.assertEqual(election, {"APL-1.0"})
        variants = [grants, grants | pledge, grants | election, grants | pledge | election]
        self.assertEqual(list(map(len, variants)), [64, 65, 65, 66])
        self.assertEqual(variants[1] ^ variants[2], pledge | election)
        zero = {"0BSD", "Unlicense", "MIT-0"}
        self.assertLessEqual(zero, rows.keys())
        for ids in variants:
            self.assertFalse(ids & zero)
        self.assertEqual(rows["APL-1.0"][3], "—")


if __name__ == "__main__":
    unittest.main()
