#!/usr/bin/env python3
"""SPDX XML の構文・属性値と失敗時の出力保全を一時入力で照合する。"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

if sys.version_info < (3, 10):
    print("ERROR: _selftest_spdx_xml_syntax.py requires Python 3.10+")
    sys.exit(1)

NS = "{http://www.spdx.org/license}"
RUNNER = r'''
import importlib.util, sys
from pathlib import Path
script, root, mode = sys.argv[1:]
sys.path.insert(0, str(Path(script).parent))
sys.argv = [script, '--version', '9.9'] + (['--check'] if mode == 'check' else [])
spec = importlib.util.spec_from_file_location('spdx_xml_under_test', script)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.ROOT = Path(root)
m.SRC = m.ROOT / 'LICENSES/ACD-9.9.txt'
m.OUT = m.ROOT / 'LICENSES/ACD-9.9.spdx.xml'
raise SystemExit(m.main())
'''


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("checkout", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    repo = args.checkout.resolve()
    script = repo / ".github/scripts/generate_spdx_license_xml.py"
    sample = (repo / "LICENSES/ACD-1.4.txt").read_text(encoding="utf-8").replace("1.4", "9.9")
    title = "Autonomous Commons Dedication"
    assert title in sample
    results = []

    def record(name, okay, **detail):
        results.append(dict(case=name, passed=bool(okay), **detail))

    def run(root, mode="write"):
        return subprocess.run([sys.executable, "-c", RUNNER, str(script), str(root), mode],
                              capture_output=True, text=True, timeout=15)

    with tempfile.TemporaryDirectory(prefix="acd-spdx-syntax-") as td:
        root = Path(td)
        (root / "LICENSES").mkdir()
        src = root / "LICENSES/ACD-9.9.txt"
        out = root / "LICENSES/ACD-9.9.spdx.xml"
        names = [title, 'Autonomous "Commons" Dedication', "Autonomous 'Commons' Dedication",
                 'Autonomous "Commons\'" Dedication', 'Autonomous & <Commons> Dedication',
                 'Autonomous &quot; Commons Dedication', '共有 "Commons" Dedication',
                 'Autonomous\tCommons Dedication']
        for name in names:
            source = sample.replace(title, name, 1)
            src.write_text(source, encoding="utf-8")
            out.unlink(missing_ok=True)
            completed = run(root)
            okay = False
            try:
                tree = ET.fromstring(out.read_bytes())
                license_node = tree.find(NS + "license")
                okay = (license_node.get("name") == name + " 9.9"
                        and license_node.get("licenseId") == "ACD-9.9"
                        and license_node.find(NS + "text/" + NS + "titleText/" + NS + "p").text == name)
            except (ET.ParseError, OSError, AttributeError):
                pass
            record("attribute roundtrip: " + repr(name), completed.returncode == 0 and okay
                   and src.read_text(encoding="utf-8") == source, rc=completed.returncode)

        bad_sources = [
            ("NUL title", sample.replace(title, "Autonomous\x00Commons Dedication", 1)),
            ("forbidden Unicode title", sample.replace(title, "Autonomous\ufffeCommons Dedication", 1)),
            ("NUL body", sample.replace("PREAMBLE", "PREAMBLE\n\nA\x00B", 1)),
            ("forbidden Unicode body", sample.replace("PREAMBLE", "PREAMBLE\n\nA\uffffB", 1)),
        ]
        for label, source in bad_sources:
            for existing in (False, True):
                for mode in ("write", "check"):
                    src.write_text(source, encoding="utf-8")
                    out.unlink(missing_ok=True)
                    sentinel = b"KEEP prior independently reviewed XML\n"
                    if existing:
                        out.write_bytes(sentinel)
                    completed = run(root, mode)
                    preserved = out.read_bytes() == sentinel if existing else not out.exists()
                    record(f"{label}: {mode}, existing={existing}",
                           completed.returncode == 2 and "ERROR:" in completed.stderr
                           and not completed.stdout and preserved
                           and src.read_text(encoding="utf-8") == source, rc=completed.returncode)

        # A matching but ill-formed artifact must never become a successful --check.
        src.write_text(sample.replace("PREAMBLE", "PREAMBLE\n\nPAYLOAD", 1), encoding="utf-8")
        out.unlink(missing_ok=True)
        assert run(root).returncode == 0
        old_xml = out.read_bytes().replace(b"PAYLOAD", b"PAY\x00LOAD")
        src.write_text(sample.replace("PREAMBLE", "PREAMBLE\n\nPAY\x00LOAD", 1), encoding="utf-8")
        out.write_bytes(old_xml)
        completed = run(root, "check")
        record("byte-matching invalid XML is not synchronized success",
               completed.returncode == 2 and not completed.stdout
               and out.read_bytes() == old_xml, rc=completed.returncode)

        # Ordinary write, repeat write, synchronized check and stale check remain distinct.
        src.write_text(sample, encoding="utf-8")
        out.unlink(missing_ok=True)
        first = run(root)
        produced = out.read_bytes()
        again = run(root)
        check = run(root, "check")
        record("normal regenerate/repeat/check", first.returncode == again.returncode == check.returncode == 0
               and "regenerated:" in first.stdout and "unchanged:" in again.stdout
               and "OK:" in check.stdout and out.read_bytes() == produced)
        out.write_bytes(b"STALE\n")
        stale = run(root, "check")
        record("stale valid source remains a read-only mismatch", stale.returncode == 1
               and out.read_bytes() == b"STALE\n")

    # Build only: no writes to the five actual frozen versions or their descriptors.
    sys.path.insert(0, str(script.parent))
    original_argv = sys.argv[:]
    sys.argv = [str(script)]
    try:
        spec = importlib.util.spec_from_file_location("spdx_frozen_under_test", script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for version in ("1.0", "1.1", "1.2", "1.3", "1.4"):
            module.VERSION = version
            module.SRC = repo / "LICENSES" / f"ACD-{version}.txt"
            artifact = repo / "LICENSES" / f"ACD-{version}.spdx.xml"
            source_before = module.SRC.read_bytes()
            generated = module.build().encode("utf-8")
            parsed = ET.fromstring(generated).find(NS + "license")
            valid = parsed is not None and parsed.get("licenseId") == f"ACD-{version}"
            unchanged_source = module.SRC.read_bytes() == source_before
            if version in ("1.0", "1.4"):
                before = artifact.read_bytes()
                record("existing frozen XML byte identity " + version,
                       valid and unchanged_source and generated == before and artifact.read_bytes() == before)
            else:
                record("frozen source build without creating an XML artifact " + version,
                       valid and unchanged_source and not artifact.exists())
    finally:
        sys.argv = original_argv
    passed = sum(x["passed"] for x in results)
    if args.json:
        print(json.dumps(dict(passed=passed, total=len(results), results=results), ensure_ascii=False, indent=2))
    else:
        print(f"SPDX XML syntax self-test: {passed} / {len(results)} passed")
        for result in results:
            if not result["passed"]:
                print("FAIL:", result["case"])
    return int(passed != len(results))


if __name__ == "__main__":
    raise SystemExit(main())
