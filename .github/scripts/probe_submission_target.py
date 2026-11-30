#!/usr/bin/env python3
"""提出対象の宣言と実際の読み合わせ表の版選択を、合成した一時資料だけで対照する。"""
from __future__ import annotations

import contextlib
import io
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import _lib_dossier
import paraphrase_sheet
import renumber_refs


def self_test(checker=None) -> tuple[list[str], int]:
    checker = checker or _lib_dossier.submission_target_version
    valid = "<!-- SUBMISSION-TARGET: ACD-1.4 -->"
    older = "<!-- SUBMISSION-TARGET: ACD-1.0 -->"
    malformed = "<!-- SUBMISSION-TARGET: ACD-unknown -->"
    cases = [
        ("current", valid, "1.4"), ("older explicit declaration", older, "1.0"),
        ("multi-digit version", "<!-- SUBMISSION-TARGET: ACD-1.10 -->", "1.10"),
        ("whitespace", "<!--\n SUBMISSION-TARGET:\tACD-1.4\n-->", "1.4"),
        ("distinct marker name", valid + "\n<!-- SUBMISSION-TARGET-NOTE: example -->", "1.4"),
        ("missing file", None, None), ("empty", "", None), ("malformed", malformed, None),
        ("unclosed", "<!-- SUBMISSION-TARGET: ACD-1.4", None),
        ("conflicting duplicates", valid + "\n" + older, None),
        ("identical duplicates", valid + "\n" + valid, None),
        ("valid then malformed", valid + "\n" + malformed, None),
        ("malformed then valid", malformed + "\n" + valid, None),
        ("missing colon", "<!-- SUBMISSION-TARGET ACD-1.4 -->", None),
        ("prose only", "SUBMISSION-TARGET: ACD-1.4", None),
        ("invalid UTF-8", b"\xff", None),
    ]
    errors = []
    for name, text, expected in cases:
        with TemporaryDirectory(prefix="acd-target-marker-") as directory:
            lic = Path(directory)
            source = lic / "ACD-1.0.submission.md"
            if text is not None:
                source.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
            try:
                got = checker(lic)
                ok = expected is not None and got == expected
            except SystemExit as exc:
                got = str(exc)
                ok = expected is None and "ACD-1.0.submission.md" in got and "ERROR" in got
            except Exception as exc:
                got, ok = repr(exc), False
            if not ok:
                errors.append(f"target marker {name}: {got!r}; expected {expected!r}")
    with TemporaryDirectory(prefix="acd-target-directory-") as directory:
        lic = Path(directory)
        (lic / "ACD-1.0.submission.md").mkdir()
        try:
            checker(lic)
            errors.append("target marker directory: accepted a directory")
        except SystemExit as exc:
            if "ACD-1.0.submission.md" not in str(exc) or "ERROR" not in str(exc):
                errors.append(f"target marker directory: no source diagnostic: {exc}")
        except Exception as exc:
            errors.append(f"target marker directory: {exc!r}")

    modes = [
        ("valid default", valid, [], "1.4"),
        ("missing default", None, [], None),
        ("malformed default", malformed, [], None),
        ("ambiguous default", valid + "\n" + older, [], None),
        ("explicit version", None, ["--version", "1.4"], "1.4"),
        ("explicit older version", valid + "\n" + older, ["--version", "1.0"], "1.0"),
        ("explicit mapping", None, ["--map", "1.4-1.5"], "1.5"),
    ]
    for name, marker, args, expected in modes:
        with TemporaryDirectory(prefix="acd-target-sheet-") as directory:
            root = Path(directory)
            lic = root / "LICENSES"
            lic.mkdir()
            for version in ("1.0", "1.4", "1.5"):
                (lic / f"ACD-{version}.txt").write_text(
                    f"1. DEFINITIONS\n  1.1  Synthetic fixture {version} grants permissions for the Work.\nEND OF TERMS\n",
                    encoding="utf-8")
            (lic / "CLAUSE-MAP-1.4-1.5.tsv").write_text("1.1\t1.1\n", encoding="utf-8")
            if marker is not None:
                (lic / "ACD-1.0.submission.md").write_text(marker, encoding="utf-8")
            source, out = root / "review.md", root / "output"
            source.write_text("Section 1.1 grants permissions.\n", encoding="utf-8")
            stdout, stderr = io.StringIO(), io.StringIO()
            with (patch.object(paraphrase_sheet, "ROOT", root), patch.object(paraphrase_sheet, "L", lic),
                  patch.object(paraphrase_sheet, "submission_target_version", checker),
                  patch.object(renumber_refs, "ROOT", root),
                  contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
                try:
                    rc = paraphrase_sheet.main([str(source), "--out", str(out), *args])
                except SystemExit as exc:
                    rc = exc.code if isinstance(exc.code, int) else 1
                    stderr.write(str(exc))
            rendered = (out / "review.md.sheet.md").read_text(encoding="utf-8") if out.exists() else ""
            ok = (rc == 0 and f"Synthetic fixture {expected}" in rendered) if expected else (
                rc != 0 and not out.exists() and not stdout.getvalue() and "SUBMISSION-TARGET" in stderr.getvalue())
            if not ok:
                errors.append(f"target consumer {name}: rc={rc}, output={out.exists()}, stderr={stderr.getvalue()!r}")
    return errors, len(cases) + 1 + len(modes)


if __name__ == "__main__":
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print(__doc__)
        raise SystemExit(0)
    errors, count = self_test()
    for error in errors:
        print(error)
    print(f"submission target self-test: {count - len(errors)} passed / {count}")
    raise SystemExit(bool(errors))
