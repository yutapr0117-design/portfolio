#!/usr/bin/env python3
"""一時mboxを実 rules CLIへ渡し、長さだけで規則候補を捨てないことを照らす。"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


_REAL = "2018-06-license-review-board-change-requests-and-unique-value-observed.txt"
_REAL_PASSAGE = (
    "There are two general situations where the board requests or suggests changes to a license: "
    "- The text submitted does not comply with the OSD, so we can't approve it "
    "- The text submitted is ambiguous, and while it might comply with the OSD, it also might not, and so we can't approve it "
    "The submitter is free to ignore the request or suggestion from the board, but the license won't be approved at that point without some change."
)


def _sentence(length: int) -> str:
    head = "The license must permit every use under these detailed terms"
    count, rest = divmod(length - len(head) - 1, 6)
    return head + " lorem" * count + "x" * rest + "."


def _mail(body: str, sender: str = "Allison Randal") -> str:
    return ("From person at example.test  Mon Jan  5 00:00:00 2026\n"
            f"From: person at example.test ({sender})\n"
            "Date: Mon, 05 Jan 2026 00:00:00 +0000\n"
            "Subject: Rule length fixture\nMessage-ID: <rule-length@example.test>\n\n"
            + body)


def run_controls(root: Path) -> dict:
    """HTTP・正式記録には触れず、JSON本文と実CLIの成功を確かめる。"""
    source = root / "LICENSES/rounds" / _REAL
    before = hashlib.sha256(source.read_bytes()).hexdigest()
    verbatim = source.read_text(encoding="utf-8").split("----- begin verbatim -----\n", 1)[1]
    second = re.search(r"(?m)^From ", verbatim[5:])
    if second is None:
        raise AssertionError("real fixture must contain the next envelope")
    message = verbatim[:second.start() + 5]
    assert len(_REAL_PASSAGE) == 429
    assert _REAL_PASSAGE in " ".join(message.split())
    short = "The license must permit unrestricted redistribution."
    long = _sentence(421)
    cases = [
        ("419 characters", _mail(_sentence(419)), [_sentence(419)]),
        ("420 characters", _mail(_sentence(420)), [_sentence(420)]),
        ("421 characters", _mail(long), [long]),
        ("1600 characters", _mail(_sentence(1600)), [_sentence(1600)]),
        ("ordinary rule", _mail(short), [short]),
        ("long unrelated prose", _mail("Ordinary words " * 100 + "."), []),
        ("other sender", _mail(long, "Example Person"), []),
        ("quoted rule", _mail("> " + long), []),
        ("normal and long rules", _mail(short + "\n\n" + long), [short, long]),
        ("empty body", _mail(""), []),
        ("same long rule repeated", _mail(long + "\n\n" + long), [long]),
        ("saved Randal rule", message, [_REAL_PASSAGE]),
    ]
    results = []
    for name, raw, expected in cases:
        with tempfile.TemporaryDirectory(prefix="rule-length-") as td:
            base = Path(td)
            cache = base / "cache"
            cache.mkdir()
            cache_name = "license-review-2018-June.txt" if name == "saved Randal rule" else "license-review-2026-January.txt"
            (cache / cache_name).write_text(raw, encoding="utf-8")
            out = base / "rules.json"
            env = {**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache), "PYTHONDONTWRITEBYTECODE": "1"}
            run = subprocess.run(
                [sys.executable, str(root / ".github/scripts/census_decision_statements.py"), "rules", str(out)],
                cwd=base, env=env, text=True, capture_output=True, timeout=30)
            rows = json.loads(out.read_text(encoding="utf-8")) if out.exists() else []
            actual = [row["sentence"] for row in rows]
            good = run.returncode == 0 and all(sentence in actual for sentence in expected)
            if name != "saved Randal rule":
                good = good and actual == expected
            else:
                matching = [row for row in rows if row["sentence"] == _REAL_PASSAGE]
                good = good and len(matching) == 1 and matching[0]["date"] == "2018-06-19"
                good = good and "Allison Randal" in matching[0]["from"]
                good = good and matching[0]["file"] == cache_name
            results.append({"name": name, "passed": good, "returncode": run.returncode,
                            "expected_lengths": list(map(len, expected)),
                            "actual_lengths": list(map(len, actual)), "output": run.stdout.strip(),
                            "error": run.stderr.strip()})
    unchanged = hashlib.sha256(source.read_bytes()).hexdigest() == before
    assert unchanged
    return {"passed": sum(case["passed"] for case in results), "total": len(results),
            "source": str(source.relative_to(root)), "source_sha256": before,
            "source_unchanged": unchanged, "cases": results}


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--help"], ["-h"]):
        raise SystemExit("usage: _selftest_rule_length.py")
    if sys.argv[1:]:
        print(__doc__)
        raise SystemExit(0)
    report = run_controls(Path(__file__).resolve().parents[2])
    for case in report["cases"]:
        if not case["passed"]:
            print(json.dumps(case, ensure_ascii=False))
    print(f"rule length self-test: {report['passed']} / {report['total']} passed")
    raise SystemExit(report["passed"] != report["total"])
