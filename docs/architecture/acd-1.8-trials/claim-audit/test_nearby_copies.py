"""審査資料に保存した比較本文を特許の7候補へバイト単位で対応させる。

3資料の全7ブロックを照合。S2・S3で直接一致するのはBlueOak、UPL、CERN-OHL-P。EUPLの2版とCERNのS・Wはこの資料群での全文照合の対象外。BSD+PatentはS1に帰属する。

Internal, offline review of the cited repository snapshot. No legal determination.
"""
from pathlib import Path
import ast
import hashlib
import re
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


def verbatim():
    seen = {}
    for filename in (
        "LICENSES/rounds/2026-12-24-osi-page-only-licences-mit-cmu-nist-software-gpl-1-0-full-text-spdx-snapshot.txt",
        "LICENSES/rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt",
        "LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt",
    ):
        raw = (ROOT / filename).read_bytes()
        pattern = (rb"----- begin verbatim: (\S+) \(whole file, ([\d,]+) bytes, sha256 "
                   rb"([a-f0-9]{64});\n[^\n]+\n(.*?)^----- end verbatim -----")
        for key, size, digest, payload in re.findall(pattern, raw, re.S | re.M):
            if (key in seen or len(payload) != int(size.replace(b",", b""))
                    or hashlib.sha256(payload).hexdigest().encode() != digest):
                raise ValueError(key)
            seen[key] = payload
    if len(seen) != 7:
        raise ValueError("Expected seven delimited files")
    return {k.decode(): v for k, v in seen.items()}


class NearbyCopies(unittest.TestCase):
    def test_coverage(self):
        rows, hashes, copies = census(), reviewed(), verbatim()
        matched = {k for k, v in copies.items() if hashlib.sha256(v).hexdigest() == hashes.get(k)}
        self.assertEqual(matched, set(copies) & set(rows))
        self.assertEqual(matched, {"UPL-1.0", "BlueOak-1.0.0", "CERN-OHL-P-2.0", "BSD-2-Clause-Patent"})
        broader = {k for k, v in rows.items() if v[3] in {"S2", "S3"}}
        self.assertEqual(matched - broader, {"BSD-2-Clause-Patent"})
        self.assertEqual(broader - matched, {
            "EUPL-1.1", "EUPL-1.2", "CERN-OHL-S-2.0", "CERN-OHL-W-2.0"})
        self.assertEqual(rows["BSD-2-Clause-Patent"][3], "S1")


if __name__ == "__main__":
    unittest.main()
