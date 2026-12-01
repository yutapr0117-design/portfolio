#!/usr/bin/env python3
"""Run the quotation CLI with the same saved source under accepted cache names."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

SOURCE = "LICENSES/rounds/2024-09-license-review-ai-process-maffulli-no-practice-observed.txt"
SOURCE_SHA = "c66215fc06947e8a1c85b13e67a5ccf2c5a077455c7e2c3f1c4f7009e5e90e1f"
MONTHS = "January February March April May June July August September October November December".split()
QUOTE = "there isn't a body of widely-agreed-upon"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main(repo, *, json_output=False, require_pass=False):
    repo = Path(repo).resolve()
    original = (repo / SOURCE).read_bytes()
    assert sha(original) == SOURCE_SHA
    now = datetime.datetime.now(datetime.timezone.utc)
    previous = now.date().replace(day=1) - datetime.timedelta(days=1)
    suffix = f"{previous.year}-{MONTHS[previous.month - 1]}"
    numeric_suffix = f"{previous.year}-{previous.month:02}"
    early = datetime.datetime(2024, 9, 15, tzinfo=datetime.timezone.utc).timestamp()
    completed = datetime.datetime(2024, 10, 1, tzinfo=datetime.timezone.utc).timestamp()
    cases = [
        ("named month remains visibly partial", [("license-review-2024-September.txt", early)], "partial"),
        ("numeric month has the same partial warning", [("review-2024-09.txt", early)], "partial"),
        ("numeric completed but old corpus remains behind", [("review-2024-09.txt", completed)], "behind"),
        ("current completed named month remains quiet", [(f"license-review-{suffix}.txt", now.timestamp())], None),
        ("current completed numeric month remains quiet", [(f"review-{numeric_suffix}.txt", now.timestamp())], None),
        ("aliases share the same latest month", [("review-2024-September.txt", completed), (f"license-review-{suffix}.txt", now.timestamp())], None),
        ("arbitrary accepted name has unevaluated freshness", [("saved-source.txt", completed)], "unknown"),
        ("invalid numeric month has unevaluated freshness", [("review-2024-13.txt", completed)], "unknown"),
    ]
    results = []
    for label, files, kind in cases:
        with tempfile.TemporaryDirectory(prefix="acd-cache-name-") as directory:
            root = Path(directory)
            (root / "LICENSES").mkdir()
            material = root / "LICENSES/material.md"
            material.write_text(f'Maffulli 氏: *"{QUOTE}"*\n', encoding="utf-8")
            cache = root / "cache"
            cache.mkdir()
            for name, timestamp in files:
                path = cache / name
                path.write_bytes(original)
                os.utime(path, (timestamp, timestamp))
            paths = [material, *sorted(cache.glob("*.txt"))]
            before = {str(p.relative_to(root)): (sha(p.read_bytes()), p.stat().st_mtime_ns) for p in paths}
            run = subprocess.run([sys.executable, str(repo / ".github/scripts/verify_dossier_quotations.py"), "--root", str(root)],
                                 env={**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache), "DOSSIER_EXTRA_SOURCES": "", "PYTHONDONTWRITEBYTECODE": "1"},
                                 capture_output=True, text=True, timeout=15)
            lines = run.stdout.splitlines()
            warnings = [line for line in lines if line.startswith("⚠") and "cache" in line]
            warning_text = "\n".join(warnings)
            if kind is None:
                warning_ok = not warnings
            elif kind == "partial":
                warning_ok = files[0][0] in warning_text and "鮮度未評価" not in warning_text
            elif kind == "behind":
                warning_ok = "license-review は 2024-09 まで" in warning_text
            else:
                warning_ok = files[0][0] in warning_text and "鮮度未評価" in warning_text and "欠けがある" not in warning_text
            verified = bool(re.search(r"確認できた: 1\s+確認できない: 0", run.stdout))
            unchanged = before == {str(p.relative_to(root)): (sha(p.read_bytes()), p.stat().st_mtime_ns) for p in paths}
            results.append({"case": label, "correct": run.returncode == 0 and warning_ok and verified and unchanged,
                            "expected_warning": kind, "warnings": warnings, "quotation_confirmed": verified,
                            "inputs_and_mtimes_unchanged": unchanged, "exit_code": run.returncode, "stderr": run.stderr[-1000:]})
    assert (repo / SOURCE).read_bytes() == original
    report = {"correct": sum(r["correct"] for r in results), "total": len(results), "cases": results,
              "saved_source_sha256": sha(original), "saved_source_unchanged": True,
              "scope": "Saved source is reused; cache names and mtimes are synthetic, not new retrieval records."}
    if json_output:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"cache-name self-test: {report['correct']} / {report['total']} passed")
        for result in results:
            if not result["correct"]:
                print(json.dumps(result, ensure_ascii=False))
    if require_pass or not json_output:
        assert all(r["correct"] for r in results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("repo", nargs="?", default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--require-pass", action="store_true")
    args = parser.parse_args()
    main(args.repo, json_output=args.json, require_pass=args.require_pass)
