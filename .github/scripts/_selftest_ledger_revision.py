#!/usr/bin/env python3
"""台帳の比較元を、根拠欄の言及でなく独立した本文セルから選ぶ実 CLI 対照。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def exercise(repo: Path) -> dict:
    source = repo / ".github/scripts/moved_clauses.py"
    original = hashlib.sha256(source.read_bytes()).hexdigest()
    results = []
    with tempfile.TemporaryDirectory(prefix="acd-ledger-revision-") as directory:
        root = Path(directory)
        scripts, licenses = root / ".github/scripts", root / "LICENSES"
        scripts.mkdir(parents=True)
        licenses.mkdir()
        script = scripts / source.name
        shutil.copyfile(source, script)
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env["PYTHONDONTWRITEBYTECODE"] = "1"

        def git(*args: str) -> str:
            return subprocess.run(["git", "-c", "user.name=Ledger fixture",
                                   "-c", "user.email=ledger@example.invalid", "-c", "commit.gpgsign=false",
                                   *args], cwd=root, env=env, capture_output=True, text=True, check=True).stdout.strip()

        draft = licenses / "ACD-1.5-DRAFT.txt"
        def commit(word: str) -> str:
            draft.write_text("ACD-1.5 -- DRAFT.\n" + "-" * 80 + "\n1. TERMS\n"
                             + f"  1.1 {word} permission.\n  1.2 Unchanged words.\nEND OF TERMS\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", word)
            return git("rev-parse", "HEAD")

        git("init", "-q")
        old, new = commit("Old"), commit("New")
        mark = chr(96)
        row = "- §1.1 | 別の読み: fixture | 一意 | 根拠: fixture"
        cases = [
            ("current formal", row + " | 本文 " + new, (0, 0, 0)),
            ("past formal", row + " | 本文 " + old, (0, 1, 0)),
            ("current paired ticks", row + f" | 本文 {mark}{new}{mark}", (0, 0, 0)),
            ("past paired ticks", row + f" | 本文 {mark}{old}{mark}", (0, 1, 0)),
            ("short current", row + " | 本文 " + new[:9], (0, 0, 0)),
            ("short past", row + " | 本文 " + old[:9], (0, 1, 0)),
            ("current mention cannot hide changed old judgement",
             row + " 現在の本文 " + new + " への言及 | 本文 " + old, (0, 1, 0)),
            ("old mention cannot make current judgement stale",
             row + " 以前の本文 " + old + " への言及 | 本文 " + new, (0, 0, 0)),
            ("unresolved historical mention is not the formal revision",
             row + " 以前の本文 " + "f" * 40 + " への言及 | 本文 " + new, (0, 0, 0)),
            ("current mention without formal cell", row + " 本文 " + new, (1, 0, 0)),
            ("old mention without formal cell", row + " 本文 " + old, (1, 0, 0)),
            ("quoted mention without formal cell", row + ' "本文 ' + old + '"', (1, 0, 0)),
            ("unread row preserved", row, (1, 0, 0)),
            ("body prose without formal cell", row + " | 本文はまだ判定していない", (1, 0, 0)),
            ("multiple explanation mentions",
             row + " 本文 " + old + " と本文 " + new + " | 本文 " + new, (0, 0, 0)),
            ("too short", row + " | 本文 " + new[:6], (0, 0, 1)),
            ("nonhex suffix", row + " | 本文 " + new + "g", (0, 0, 1)),
            ("overlong hex", row + " | 本文 " + new + "a", (0, 0, 1)),
            ("hash prefix is not whole cell", row + " | 本文 " + new + ".extra", (0, 0, 1)),
            ("unmatched opening tick", row + " | 本文 " + mark + new, (0, 0, 1)),
            ("unmatched closing tick", row + " | 本文 " + new + mark, (0, 0, 1)),
            ("double ticks not an accepted stamp", row + " | 本文 " + mark * 2 + new + mark * 2, (0, 0, 1)),
            ("empty field", row + " | 本文", (0, 0, 1)),
            ("blank hash", row + " | 本文 \t ", (0, 0, 1)),
            ("duplicate equal formal cells", row + " | 本文 " + new + " | 本文 " + new, (0, 0, 1)),
            ("duplicate different formal cells", row + " | 本文 " + old + " | 本文 " + new, (0, 0, 1)),
            ("malformed formal cannot borrow explanation",
             row + " 本文 " + new + " | 本文 invalid", (0, 0, 1)),
            ("tab between label and hash", row + " | \t本文\t" + new + "\t ", (0, 0, 0)),
            ("another cell after formal", row + " | 本文 " + new + " | 注記: fixture", (0, 0, 0)),
            ("escaped pipe in explanation", row + r" \| 本文 " + new + " | 本文 " + old, (0, 1, 0)),
            ("even escaped pipe remains a separator",
             row + r" \\| 本文 " + new + " | 本文 " + old, (0, 0, 1)),
        ]
        ledger = licenses / "reading.md"
        for name, text, expected in cases:
            ledger.write_text(text + "\n", encoding="utf-8")
            protected = [script, draft, ledger, root / ".git/index"]
            hashes = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in protected}
            head = git("rev-parse", "HEAD")
            result = subprocess.run([sys.executable, str(script), "--ledger", str(ledger)], cwd=root,
                                    env=env, capture_output=True, text=True)
            stable = all(Path(p).is_file() and hashlib.sha256(Path(p).read_bytes()).hexdigest() == h
                         for p, h in hashes.items()) and git("rev-parse", "HEAD") == head
            match = re.search(r"行 1・判定した本文を名乗らない行 (\d+)・当て直しの要る \(行, 条\) (\d+)・照合不能 (\d+)",
                              result.stdout)
            counts = tuple(map(int, match.groups())) if match else None
            expected_rc = 2 if expected[2] else 1 if expected[1] else 0
            correct = result.returncode == expected_rc and counts == expected and not result.stderr and stable
            results.append(dict(name=name, correct=correct, rc=result.returncode, counts=counts,
                                expected_counts=expected, stdout=result.stdout, stderr=result.stderr,
                                inputs_index_head_unchanged=stable))
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original
    return dict(total=len(results), passed=sum(r["correct"] for r in results), results=results,
                consumer_sha256=original, original_consumer_unchanged=True,
                scope="Temporary Git and ledger copies; no formal reading or repository input writes.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("repo", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    report = exercise(args.repo.resolve())
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"ledger revision self-test: {report['passed']} / {report['total']} passed")
        for row in report["results"]:
            if not row["correct"]:
                print(json.dumps(row, ensure_ascii=False))
    return int(report["passed"] != report["total"])


if __name__ == "__main__":
    raise SystemExit(main())
