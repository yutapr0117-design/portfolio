"""機械判定の40例を値の型と根拠条まで逆引きする

Offline review aid. No legal conclusion or publication action.
作成者 OpenAI Codex（ChatGPT） · AI-generated
"""
from pathlib import Path
import unittest
import json

BASE = Path(__file__).resolve().parents[3] / "LICENSES"


def resolve(node, field):
    parent = {}
    for key in field.split("."):
        parent = node
        if isinstance(node, list):
            if not key.isdecimal() or str(int(key)) != key:
                raise ValueError(key)
            node = node[int(key)]
        else:
            node = node[key]
    if isinstance(node, dict):
        return node["value" if "value" in node else "what"], node["clause"]
    return node, parent.get("clause")


def agrees(data, case):
    value, clause = resolve(data, case["field"])
    observed = case["observedValue"]
    return (type(value) is type(observed) and value == observed
            and clause == case.get("descriptorClause"))


class Examples(unittest.TestCase):
    def test_published_examples(self):
        cases = json.loads((BASE / "EXAMPLES-DESCRIPTOR.json").read_bytes())
        self.assertEqual(cases["descriptor"], "ACD-1.4.machine.json")
        data = json.loads((BASE / cases["descriptor"]).read_bytes())
        self.assertTrue(cases["examples"])
        for row in cases["examples"]:
            with self.subTest(key=row["field"]):
                self.assertEqual(row["version"], "ACD-1.4")
                self.assertEqual(row["descriptor"], cases["descriptor"])
                self.assertTrue(agrees(data, row))

    def test_adversarial_edit(self):
        data = {"a": {"value": False, "clause": "10.1"}, "arr": [1]}
        row = dict(field="a", observedValue=False, descriptorClause="10.1")
        self.assertFalse(agrees(data, dict(row, observedValue=0)))
        self.assertFalse(agrees(data, dict(row, descriptorClause="10.2")))
        with self.assertRaises(ValueError):
            resolve(data, "arr.-1")


if __name__ == "__main__":
    unittest.main()
