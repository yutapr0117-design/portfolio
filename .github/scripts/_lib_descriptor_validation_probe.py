"""記述子の不正な入力が、二つの測定入口で参照 0 件の成功にならない対照。"""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch


def descriptor_validation_selftest() -> tuple[int, list[str]]:
    """架空 9.8 / 9.9 の本文と記述子を使い、実資料や正式な読みを変更しない。"""
    import measure_descriptor_carryover as carryover
    import measure_section4c as section4c

    def descriptor(value):
        return {"version": "9.8", "facts": [{"clause": value}]}

    valid = {"version": "9.8", "facts": [{"clause": "2.1"}, {"nested": [{"clause": "1.1"}, {"clause": "2.1"}]}]}
    cases = [("nested-and-duplicates", valid, True), ("one-reference", descriptor("2.1"), True)]
    cases += [(label, descriptor(value), False) for label, value in (
        ("null", None), ("integer", 21), ("float", 2.1), ("boolean", True),
        ("list", ["2.1"]), ("object", {"clause": "2.1"}), ("empty-string", ""),
        ("padded", " 2.1"), ("malformed-number", "2.1a"))]
    cases += [
        ("mixed-valid-and-invalid", {"version": "9.8", "facts": [{"clause": "2.1"}, {"clause": None}]}, False),
        ("wrong-version", {"version": "9.9", "clause": "2.1"}, False),
        ("missing-version", {"clause": "2.1"}, False),
        ("numeric-version", {"version": 9.8, "clause": "2.1"}, False),
        ("non-object", [{"clause": "2.1"}], False),
        ("no-references", {"version": "9.8", "facts": []}, False),
    ]
    cases = [(label, json.dumps(data), good) for label, data, good in cases]
    cases.append(("broken-json", "{", False))
    body = ('Synthetic source\n' + '-' * 80 + '\n1. DEFINITIONS\n\n'
            '  1.1 "Thing" means a synthetic object.\n\n2. GRANT\n\n'
            '  2.1 Thing is used here. English is the authoritative language.\n\nEND OF TERMS\n')

    def run(tool, *args):
        out, err = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", [tool.__file__, *args]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = tool.main()
        return rc, out.getvalue(), err.getvalue()

    problems = []
    with tempfile.TemporaryDirectory(prefix="acd-descriptor-input-") as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        lic.mkdir()
        for version in ("9.8", "9.9"):
            (lic / f"ACD-{version}.txt").write_text(body, encoding="utf-8")
        md = lic / "ACD-9.8.machine.json"
        with patch.object(carryover, "ROOT", root), patch.object(carryover, "LIC", lic), patch.object(section4c, "ROOT", root), patch.object(section4c, "LIC", lic):
            for label, text, good in cases:
                md.write_text(text, encoding="utf-8")
                first, second = run(carryover, "9.8", "9.9"), run(section4c, "9.8")
                expected = 0 if good else 2
                ok = first[0] == second[0] == expected
                if good:
                    count = 3 if label == "nested-and-duplicates" else 1
                    distinct = 2 if count == 3 else 1
                    ok &= f"が引く条 {distinct} 件" in first[1]
                    ok &= f"descriptor clause references: {count}, not in the text: 0" in second[1]
                else:
                    ok &= not first[1] and not second[1] and bool(first[2]) and bool(second[2])
                if not ok:
                    problems.append(label)
            md.unlink()
            absent = run(section4c, "9.8")
            if absent[0] != 0 or "does not exist yet" not in absent[1] or run(carryover, "9.8", "9.9")[0] != 2:
                problems.append("not-yet-created-descriptor")
            md.write_text(json.dumps(descriptor("99.9")), encoding="utf-8")
            unresolved = run(section4c, "9.8")
            if unresolved[0] != 0 or "not in the text: 1" not in unresolved[1] or run(carryover, "9.8", "9.9")[0] != 2:
                problems.append("missing-reference-target")
    return len(cases) + 2, problems
