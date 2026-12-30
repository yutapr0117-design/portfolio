"""承認状態の場所が変わった記述子で欠損を未承認に変換しない

Offline review aid. No legal conclusion or publication action.
作成者 OpenAI Codex（ChatGPT） · AI-generated
"""
from pathlib import Path
import unittest
import json
from datetime import date

BASE = Path(__file__).resolve().parents[3] / "LICENSES"


def snapshot(data):
    schema = data["schemaVersion"]
    keys = ("osiApproved", "spdxListed")
    if type(schema) is not int or schema not in (1, 2):
        raise ValueError("unsupported schema")
    if schema == 1:
        if "statusAtFixing" in data:
            raise ValueError("mixed shapes")
        at, source = None, data
    else:
        if any(k in data for k in keys):
            raise ValueError("mixed shapes")
        source = data["statusAtFixing"]
        at = date.fromisoformat(source["date"])
        keys += ("legalReview",)
    if any(type(source.get(k)) is not bool for k in keys):
        raise ValueError("unknown or non-boolean status")
    return at, {k: source[k] for k in keys}


class Status(unittest.TestCase):
    def test_records_not_live_status(self):
        for i in range(7):
            data = json.loads((BASE / f"ACD-1.{i}.machine.json").read_bytes())
            at, facts = snapshot(data)
            self.assertEqual(at is None, i < 4)
            self.assertEqual("legalReview" in facts, i >= 4)
            self.assertFalse(any(facts.values()))

    def test_unknown_is_not_false(self):
        old = dict(schemaVersion=1, spdxListed=False, osiApproved=False)
        for row in (dict(old, schemaVersion=3), dict(old, statusAtFixing={}),
                    dict(old, osiApproved=0), dict(old, schemaVersion=2),
                    dict(schemaVersion=1, spdxListed=False),
                    dict(schemaVersion=2, statusAtFixing={})):
            with self.assertRaises((KeyError, ValueError)):
                snapshot(row)


if __name__ == "__main__":
    unittest.main()
