"""OSIの名簿にない23識別子を、別名で既に読める本文と追加で読む本文に分ける。

23件のうち10件は名簿内の別IDと本文が一致。残る13件の全文を優先確認対象として列挙する。名簿は取得ツールの出力であり現在の公式一覧を表さない。

Internal, offline review of the cited repository snapshot. No legal determination.
"""
from pathlib import Path
import ast
import re
import unittest

ROOT = Path(__file__).resolve().parents[4]
L = ROOT / "LICENSES"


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


def roster():
    path = ROOT / "LICENSES/rounds/2026-12-24-osi-licenses-page-roster-126-and-five-page-only-licences-snapshot.txt"
    entries = re.findall(r"^(\d+)\. (.+?) \| (.+)$", path.read_text(encoding="utf-8"), re.M)
    if [int(i) for i, _, _ in entries] != list(range(1, 127)):
        raise ValueError("Re-check the 24 December roster")
    return [(name, key) for _, name, key in entries]


class AbsentIds(unittest.TestCase):
    def test_reading_queue(self):
        hashes = reviewed()
        names = {key.casefold(): key for key in hashes}
        page = {key.casefold() for _, key in roster() if key != "-"}
        bare = {"gpl-1.0", "gpl-2.0", "gpl-3.0", "agpl-3.0",
                "lgpl-2.0", "lgpl-2.1", "lgpl-3.0"}
        matched = {names[k] for k in (page - bare) | {k + "-only" for k in page & bare}
                   if k in names}
        present = {hashes[k] for k in matched}
        absent = set(hashes) - matched
        unseen = {k for k in absent if hashes[k] not in present}
        self.assertEqual((len(matched), len(absent), len(absent - unseen)), (118, 23, 10))
        self.assertEqual(unseen, {
            "AFL-1.1", "AFL-1.2", "AFL-2.0", "AFL-2.1", "ALGLIB-Documentation",
            "APSL-1.0", "APSL-1.1", "APSL-1.2", "Artistic-1.0-cl8",
            "BSD-ask-to-endorse", "MIT-Modern-Variant", "OSL-2.0", "W3C"})
        self.assertEqual(len({hashes[k] for k in unseen}), len(unseen))
        self.assertIn("OFL-1.1-no-RFN", absent - unseen)
        self.assertIn("OFL-1.1", matched)


if __name__ == "__main__":
    unittest.main()
