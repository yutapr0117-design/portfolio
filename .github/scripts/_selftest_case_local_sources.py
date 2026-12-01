#!/usr/bin/env python3
"""Exercise Check 506 local source locations with temporary files and the public dossier."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch
from types import SimpleNamespace

import build_private_phrase_hashes as private_hashes
import checks_license_references as reference_checks

import _lib_quotation_faces as subject
from checks_license_quotation import _FACES506

ROOT = Path(__file__).resolve().parents[2]
PREFIX = "\n\n".join(
    f"[2020] FCA {n} — synthetic fixture. https://example.invalid/{n} full text"
    for n in range(1, 9)) + "\n\n"


def fingerprint(root):
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            result[str(path.relative_to(root))] = ("link", os.readlink(path))
        elif path.is_file():
            result[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def main():
    argparse.ArgumentParser(description=__doc__, allow_abbrev=False).parse_args()
    records = []
    with tempfile.TemporaryDirectory(prefix="acd-case-local-source-") as temporary:
        workspace = Path(temporary)
        root = workspace / "repo"
        rounds = root / "LICENSES/rounds"
        rounds.mkdir(parents=True)
        for name in ("source.txt", "2026-01-01-source.txt", "原文.txt"):
            (rounds / name).write_text("Synthetic source fixture.\n", encoding="utf-8")
        (rounds / "directory.txt").mkdir()
        (root / "LICENSES/outside.txt").write_text("Not in rounds.\n", encoding="utf-8")
        (workspace / "outside.txt").write_text("Outside the repository.\n", encoding="utf-8")
        (rounds / "inside-link.txt").symlink_to("source.txt")
        (rounds / "outside-link.txt").symlink_to(root / "LICENSES/outside.txt")
        (rounds / "broken-link.txt").symlink_to("missing.txt")
        (rounds / "loop.txt").symlink_to("loop.txt")
        cases = (
            ("plain local", "rounds/source.txt", True),
            ("dated local", "rounds/2026-01-01-source.txt", True),
            ("full local prefix", "LICENSES/rounds/source.txt", True),
            ("inline code", chr(96) + "rounds/source.txt" + chr(96), True),
            ("Markdown link", "[source](rounds/source.txt)", True),
            ("line fragment", "rounds/source.txt#L1", True),
            ("sentence period", "rounds/source.txt.", True),
            ("Unicode filename", "rounds/原文.txt", True),
            ("inside symlink", "rounds/inside-link.txt", True),
            ("missing before local", "rounds/missing.txt rounds/source.txt", True),
            ("local before missing", "rounds/source.txt rounds/missing.txt", True),
            ("missing beside URL", "rounds/missing.txt https://example.invalid/case", True),
            ("missing beside CELEX", "rounds/missing.txt CELEX: 62013CJ0030", True),
            ("missing explicitly unread", "rounds/missing.txt not read", True),
            ("remote path is opaque", "https://example.invalid/rounds/missing.txt", True),
            ("HTTP unchanged", "http://example.invalid/case", True),
            ("CELEX unchanged", "CELEX: 62013CJ0030", True),
            ("unread unchanged", "not read", True),
            ("missing simple file", "rounds/missing-source.txt", False),
            ("missing dated file", "rounds/2026-01-01-missing.txt", False),
            ("directory is not file", "rounds/directory.txt", False),
            ("rounds directory", "rounds/", False),
            ("parent escape", "rounds/../outside.txt", False),
            ("repository escape", "rounds/../../../outside.txt", False),
            ("outside symlink", "rounds/outside-link.txt", False),
            ("broken symlink", "rounds/broken-link.txt", False),
            ("symlink loop", "rounds/loop.txt", False),
            ("existing prefix only", "rounds/source.txt.missing", False),
            ("missing Unicode file", "rounds/未保存.txt", False),
            ("two missing files", "rounds/missing.txt rounds/absent.txt", False),
            ("no source", "no source supplied", False),
        )
        face = root / "LICENSES/fixture.md"
        for name, location, expected in cases:
            face.write_text(PREFIX + "Alpha v. Beta (2024): " + location + "\n", encoding="utf-8")
            before = fingerprint(workspace)
            result = subject.case_sources_506(root, ("fixture.md",))[0]
            passed = bool(result[0]) == expected and "引用 9 件" in result[1]
            if not expected:
                passed = passed and "fixture.md:17 " in result[2]
            records.append({"case": name, "passed": passed and before == fingerprint(workspace),
                            "accepted": bool(result[0])})

        # Statute references remain advisory; a missing local path changes
        # that advisory's missing-source count without turning it blocking.
        for name, location, expected_count in (
                ("statute valid source", "rounds/source.txt", 0),
                ("statute missing source", "rounds/missing-source.txt", 1),
                ("statute URL source", "rounds/missing.txt https://example.invalid/law", 0)):
            face.write_text(PREFIX + "Copyright Act 1968: " + location + "\n", encoding="utf-8")
            before = fingerprint(workspace)
            result = subject.case_sources_506(root, ("fixture.md",))
            wanted = f"条文を引くのに写しも URL も無い段落 {expected_count} 件"
            records.append({"case": name,
                            "passed": bool(result[0][0]) and wanted in result[1][1]
                            and result[1][3] is False and before == fingerprint(workspace)})

        # Run the existing reference consumer too. Only Check 471 is assessed
        # in this small fixture; unrelated corpus-size checks are not claimed.
        # Private-phrase access is stubbed because it is outside this boundary.
        for name in ("README.md", "CLAUDE.md", "AI2AI.md"):
            (root / name).write_text("Synthetic fixture.\n", encoding="utf-8")
        # Check 471 は register の索引 (一意の「## 索引」と所定の ID 列の表) から B 番号を読む (main の _lib_bottleneck_targets)。
        #   索引が無いと 471 自体が赤くなり、ここで測る rounds/ の判定と区別できない。最小の索引を置く (2026-12-03)
        (root / "LICENSES" / "ACD-OSI-BOTTLENECKS.md").write_text(
            "## 索引\n\n| ID | 問題 | 重大度 | 分類 | status | 人間 | 弁護士 | OSI |\n"
            "|---|---|---|---|---|---|---|---|\n| B1 | Synthetic | low | fixture | open | - | - | - |\n", encoding="utf-8")
        for name, location, expected in (
                ("471 missing undated is not covered", "rounds/missing-source.txt", True),
                ("471 missing dated is covered", "rounds/2026-01-01-missing.txt", False),
                ("471 existing dated remains valid", "rounds/2026-01-01-source.txt", True)):
            face.write_text(PREFIX + "Alpha v. Beta (2024): " + location + "\n", encoding="utf-8")
            checks = []
            before = fingerprint(workspace)
            context = SimpleNamespace(ROOT=root, check=lambda ok, good, bad, **kw:
                                      checks.append((bool(ok), good, bad)))
            with patch.object(private_hashes, "read_hashes", return_value=set()), \
                    patch.object(private_hashes, "tree_hits", return_value={}):
                reference_checks.run(context)
            result = [row for row in checks if row[1].startswith("Check 471:")]
            records.append({"case": name, "passed": len(result) == 1
                            and result[0][0] == expected and before == fingerprint(workspace)})

    # Real public files are only read; ordinary case/URL/unread counts remain
    # the same. Identity masking reproduces the original source predicate.
    faces = sorted({p for g in _FACES506 for p in (ROOT / "LICENSES").glob(g)})
    original = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in faces}
    with patch.object(subject, "existing_local_sources_506", lambda root, text: text, create=True):
        legacy = subject.case_sources_506(ROOT, _FACES506)
    current = subject.case_sources_506(ROOT, _FACES506)
    records.append({"case": "public dossier unchanged",
                    "passed": legacy == current and bool(current[0][0])
                    and original == {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in faces}})
    failures = [row for row in records if not row["passed"]]
    for row in failures:
        print("FAIL:", json.dumps(row, ensure_ascii=False, sort_keys=True))
    print(f"local source evidence: normal={sum(r['passed'] for r in records[:18])}/18 "
          f"missing={sum(r['passed'] for r in records[18:31])}/13 "
          f"other={sum(r['passed'] for r in records[31:])}/7")
    print(f"local source self-test: {len(records) - len(failures)}/{len(records)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
