"""renumber_refs の全入力読取りを、一時文書で実 main に当てる。"""
from __future__ import annotations

import contextlib
import io
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch


def main() -> int:
    import renumber_refs as consumer

    cases = (
        "single", "pair", "dry", "empty", "unchanged", "many", "gone",
        "bad-first", "bad-second", "bad-third", "missing-second", "directory-second", "dry-bad-second",
    )
    failures = []
    for case in cases:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "LICENSES").mkdir()
            (root / "LICENSES/CLAUSE-MAP-9.8-9.9.tsv").write_text(
                "1.3\t1.2\n1.2\t1.5\n2.3\t4.1 4.2\n3.3\t—\n", encoding="utf-8")
            first, second = root / "first.md", root / "second.md"
            first.write_text("Section 1.3 defines the Work.\n", encoding="utf-8")
            second.write_text("Section 1.2 defines rights.\n", encoding="utf-8")
            names = [first] if case == "single" else [first, second]
            invalid = case.startswith("bad-") or case in ("missing-second", "directory-second", "dry-bad-second")
            if case == "bad-first":
                first.write_bytes(b"Section 1.3.\xff\n")
            elif case in ("bad-second", "dry-bad-second"):
                second.write_bytes(b"Section 1.2.\xff\n")
            elif case == "bad-third":
                third = root / "third.md"
                third.write_bytes(b"Section 1.2.\xff\n")
                names.append(third)
            elif case == "missing-second":
                second.unlink()
            elif case == "directory-second":
                second.unlink()
                second.mkdir()
            elif case == "empty":
                second.write_text("", encoding="utf-8")
            elif case == "unchanged":
                second.write_text("A document without a clause reference.\n", encoding="utf-8")
            elif case == "many":
                second.write_text("Section 2.3 needs review.\n", encoding="utf-8")
            elif case == "gone":
                second.write_text("Section 3.3 needs review.\n", encoding="utf-8")
            before = {p: p.read_bytes() for p in names if p.is_file()}
            output, error = io.StringIO(), io.StringIO()
            apply = case not in ("dry", "dry-bad-second")
            with patch.object(consumer, "ROOT", root), contextlib.redirect_stdout(output), contextlib.redirect_stderr(error):
                code = consumer.main(["9.8", "9.9", *(["--apply"] if apply else []), *(str(p) for p in names)])
            expected_code = 2 if invalid else int(case in ("many", "gone"))
            if invalid or not apply:
                expected = before
            else:
                expected = {p: data.replace(b"Section 1.3", b"Section 1.2") if p == first else
                            data.replace(b"Section 1.2", b"Section 1.5") for p, data in before.items()}
            correct = code == expected_code and all(p.read_bytes() == data for p, data in expected.items())
            if invalid:
                correct = correct and not output.getvalue() and "STOP:" in error.getvalue()
            if not correct:
                failures.append(case)
    print(f"read-inputs self-test: {len(cases) - len(failures)} passed / {len(cases)}")
    for case in failures:
        print(case)
    return int(bool(failures))


if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        raise SystemExit(0)
    raise SystemExit(main())
