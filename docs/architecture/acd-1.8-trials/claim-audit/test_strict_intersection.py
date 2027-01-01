"""名簿照合の補正をすべて外しても独自性の比較対象10件が残るか試す。

文字どおり一致する111件にも条件なし3件とS2・S3の7件がすべてある。名簿差分の補正に依存せずこの10件は照合できる。残る資料の網羅性は別に確認する。

Internal, offline review of the cited repository snapshot. No legal determination.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[4]
L = ROOT / "LICENSES"


def roster():
    path = ROOT / "LICENSES/rounds/2026-12-24-osi-licenses-page-roster-126-and-five-page-only-licences-snapshot.txt"
    entries = re.findall(r"^(\d+)\. (.+?) \| (.+)$", path.read_text(encoding="utf-8"), re.M)
    if [int(i) for i, _, _ in entries] != list(range(1, 127)):
        raise ValueError("Re-check the 24 December roster")
    return [(name, key) for _, name, key in entries]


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


class StrictIntersection(unittest.TestCase):
    def require_candidates(self, keys):
        rows = census()
        extended = {k for k, v in rows.items() if v[3] in {"S2", "S3"}}
        free = {"0BSD", "MIT-0", "Unlicense"}
        self.assertEqual(len(extended | free), 10)
        self.assertFalse((extended | free) - keys)

    def test_without_aliases(self):
        keys = {k for _, k in roster()}
        self.assertEqual(len(keys & census().keys()), 111)
        self.require_candidates(keys)
        lower = {k.casefold() for k in keys}
        aliases = {"GPL-2.0", "GPL-3.0", "AGPL-3.0", "LGPL-2.0", "LGPL-2.1", "LGPL-3.0"}
        expanded = {k for k in census() if k.casefold() in lower}
        expanded.update(k + "-only" for k in aliases if k in keys)
        self.assertEqual(len(expanded), 118)
        self.require_candidates(expanded)

    def test_same_size_wrong_members(self):
        keys = {k for _, k in roster()}
        with self.assertRaisesRegex(AssertionError, "UPL-1.0"):
            self.require_candidates((keys - {"UPL-1.0"}) | {"Nokia"})


if __name__ == "__main__":
    unittest.main()
