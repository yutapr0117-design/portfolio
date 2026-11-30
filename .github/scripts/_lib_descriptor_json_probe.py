"""重複メンバーを持つ raw JSON が、記述子の測定・CI・次版生成で成功しない対照。"""
import contextlib
import io
import json
from pathlib import Path
import re
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch


def descriptor_json_selftest() -> tuple[int, list[str]]:
    import measure_descriptor_carryover as carryover
    import measure_section4c as section4c
    import checks_license_self_reporting as reporting
    import prepare_version_freeze as freeze

    # json.dumps(dict(...)) では重複を作れないため、入力の綴りをそのまま保存する。
    cases = [
        ("single", '{"version":"9.8","facts":[{"clause":"1.1"}]}', 1, 1),
        ("sibling-objects", '{"version":"9.8","facts":[{"clause":"1.1"},{"clause":"1.1"},{"nested":{"clause":"2.1"}}]}', 3, 2),
        ("nested-same-name", '{"version":"9.8","facts":{"outer":{"clause":"1.1"},"inner":{"clause":"2.1"}}}', 2, 2),
        ("string-literal", r'{"version":"9.8","clause":"1.1","note":"\"clause\":\"99.9\", \"clause\":\"1.1\""}', 1, 1),
        ("bad-then-good", '{"version":"9.8","facts":[{"clause":"99.9","clause":"1.1"}]}', None, None),
        ("good-then-bad", '{"version":"9.8","facts":[{"clause":"1.1","clause":"99.9"}]}', None, None),
        ("same-value", '{"version":"9.8","clause":"1.1","clause":"1.1"}', None, None),
        ("escaped-name", r'{"version":"9.8","clause":"99.9","cl\u0061use":"1.1"}', None, None),
        ("version", '{"version":"0.0","version":"9.8","clause":"1.1"}', None, None),
        ("container", '{"version":"9.8","facts":[{"clause":"99.9"}],"facts":[{"clause":"1.1"}]}', None, None),
        ("fact-value", '{"version":"9.8","facts":[{"clause":"1.1","value":false,"value":true}]}', None, None),
        ("empty-name", '{"version":"9.8","clause":"1.1","":"first","":"second"}', None, None),
    ]
    body = ('Synthetic source\n' + '-' * 80 + '\n1. DEFINITIONS\n\n'
            '  1.1 "Thing" means a synthetic object.\n\n2. GRANT\n\n'
            '  2.1 Thing is used here. English is the authoritative language.\n\nEND OF TERMS\n')
    failed, count = [], 0

    def expect(label, condition):
        nonlocal count
        count += 1
        if not condition:
            failed.append(label)

    def run(tool, *args):
        out, err = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", [tool.__file__, *args]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = tool.main()
        return rc, out.getvalue(), err.getvalue()

    with tempfile.TemporaryDirectory(prefix="acd-descriptor-json-") as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        lic.mkdir()
        for version in ("9.8", "9.9"):
            (lic / f"ACD-{version}.txt").write_text(body, encoding="utf-8")
        md = lic / "ACD-9.8.machine.json"
        with patch.object(carryover, "ROOT", root), patch.object(carryover, "LIC", lic), patch.object(section4c, "ROOT", root), patch.object(section4c, "LIC", lic):
            for label, raw, occurrences, distinct in cases:
                md.write_text(raw, encoding="utf-8")
                first, second = run(carryover, "9.8", "9.9"), run(section4c, "9.8")
                found = reporting._json_clauses(md)
                if occurrences is not None:
                    expect(f"carryover {label}", first[0] == 0 and f"が引く条 {distinct} 件" in first[1] and not first[2])
                    expect(f"section4c {label}", second[0] == 0 and f"descriptor clause references: {occurrences}, not in the text: 0" in second[1] and not second[2])
                    expect(f"reporting {label}", found is not None and len(found) == occurrences)
                else:
                    for name, result in (("carryover", first), ("section4c", second)):
                        expect(f"{name} {label}", result[0] == 2 and not result[1] and "重複" in result[2])
                    expect(f"reporting {label}", found is None)
            md.unlink()
            absent = run(section4c, "9.8")
            expect("not-yet-created", absent[0] == 0 and "does not exist yet" in absent[1])

        # 次版への変換も、同じ入力の上書きを継承しない。出力はメモリに返すだけ。
        source = '{"version":"9.8","clause":"1.1","statusAtFixing":{"osiApproved":false,"spdxListed":false,"legalReview":false}}'
        notice = '  2.1 To apply this Dedication, use this synthetic notice.\n           Synthetic notice.\n'
        with patch.object(freeze, "L", lic):
            md.write_text(source, encoding="utf-8")
            converted = json.loads(freeze.descriptor("9.9", "9.8", notice, "2099-01-01"))
            expect("next-version-control", converted["version"] == "9.9" and converted["clause"] == "1.1")
            md.write_text(source.replace('"clause":"1.1"', '"clause":"99.9","clause":"1.1"'), encoding="utf-8")
            try:
                freeze.descriptor("9.9", "9.8", notice, "2099-01-01")
            except ValueError as exc:
                expect("next-version-duplicate", "重複" in str(exc))
            else:
                expect("next-version-duplicate", False)

    # 実際の CI 入口へも読取り時だけ合成の衝突を注入する。凍結物の byte は書き換えない。
    import checks_license_surfaces as surfaces
    import checks_license_draft as draft
    repo = Path(__file__).resolve().parents[2]
    read_text = Path.read_text
    checks = []

    def inject(path, *args, **kwargs):
        text = read_text(path, *args, **kwargs)
        if path.parent == repo / "LICENSES" and path.name.endswith(".machine.json"):
            return re.sub(r'"clause"\s*:', '"clause": "99.9", "clause":', text, count=1)
        return text

    ctx = SimpleNamespace(ROOT=repo, check=lambda ok, good, bad, **kw: checks.append((ok, good, bad)),
                          read=lambda path: (repo / path).read_text(encoding="utf-8"), extract=None, warnings=[])
    with patch.object(Path, "read_text", inject):
        surfaces.run(ctx)
        draft.run(ctx)
    for prefix in ("Check 451:", "Check 451d:", "Check 468:"):
        expect(f"CI {prefix}", any(not ok and bad.startswith(prefix) and "重複" in bad for ok, _, bad in checks))
    return count, failed


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        total, failed = descriptor_json_selftest()
        print(f"self-test: {total - len(failed)}/{total} descriptor JSON checks passed" + (f" {failed}" if failed else ""))
        raise SystemExit(1 if failed else 0)
    print(__doc__)
