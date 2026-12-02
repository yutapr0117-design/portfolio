#!/usr/bin/env python3
"""moved_clauses の裸の revision を、一時 Git の実 CLI で確かめる。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def exercise(repo: Path) -> dict:
    source = repo / ".github/scripts/moved_clauses.py"
    original = hashlib.sha256(source.read_bytes()).hexdigest()
    results = []
    with tempfile.TemporaryDirectory(prefix="acd-revision-draft-") as directory:
        root = Path(directory)
        scripts, lic = root / ".github/scripts", root / "LICENSES"
        scripts.mkdir(parents=True)
        lic.mkdir()
        script = scripts / source.name
        shutil.copyfile(source, script)
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}

        def git(*args: str) -> str:
            return subprocess.run(["git", "-c", "user.name=Revision fixture", "-c", "user.email=revision@example.invalid",
                                   "-c", "commit.gpgsign=false", *args], cwd=root, env=env,
                                  capture_output=True, text=True, check=True).stdout.strip()

        def commit(label: str) -> str:
            git("add", ".")
            git("commit", "-qm", label)
            return git("rev-parse", "HEAD")

        def draft(version: str, word: str) -> str:
            return (f"ACD-{version} -- DRAFT.\n" + "-" * 80 + "\n1. TERMS\n"
                    f"  1.1 {word} permission.\n  1.2 See Section 1.1 for permission.\nEND OF TERMS\n")

        p4, p5, p6 = (lic / f"ACD-1.{n}-DRAFT.txt" for n in (4, 5, 6))
        before, after = draft("1.4", "Old"), draft("1.5", "New")
        pointer = "THIS DRAFT HAS BEEN FROZEN. THIS FILE IS A POINTER.\n"
        git("init", "-q")
        p4.write_text(before, encoding="utf-8")
        old = commit("one active 1.4 draft")
        git("tag", "old-tag", old)
        git("branch", "old-branch", old)
        p4.write_text(pointer, encoding="utf-8")
        p5.write_text(after, encoding="utf-8")
        new = commit("freeze 1.4 and begin 1.5")
        p4.write_text(before, encoding="utf-8")
        ambiguous = commit("two active drafts")
        p4.write_text(pointer, encoding="utf-8")
        p5.write_text(pointer, encoding="utf-8")
        pointers = commit("only pointers")
        p4.unlink()
        p5.unlink()
        empty = commit("no draft paths")
        git("checkout", "-q", "--detach", new)
        unchanged = "動いた条 0: なし\n新しい条 0: なし\n消えた条 0: なし\n"
        changed = "動いた条 1: §1.1\n新しい条 0: なし\n消えた条 0: なし\n"

        def checked(name: str, args: list[str], expected: str | None, code: int = 0) -> None:
            protected = [p for p in lic.glob("*") if p.is_file()] + [root / ".git/index"]
            hashes = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in protected}
            head = git("rev-parse", "HEAD")
            result = subprocess.run([sys.executable, str(script), *args], cwd=root, env=env,
                                    capture_output=True, text=True)
            stable = all(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == h for p, h in hashes.items())
            stable = stable and git("rev-parse", "HEAD") == head
            ok = result.returncode == code and stable
            ok = ok and (result.stdout == expected if expected is not None else not result.stdout and bool(result.stderr.strip()))
            results.append(dict(name=name, correct=ok, rc=result.returncode, stdout=result.stdout,
                                stderr=result.stderr, inputs_unchanged=stable))

        checked("past commit self-comparison", [old, old], unchanged)
        checked("past tag", ["old-tag", "old-tag"], unchanged)
        checked("past branch", ["old-branch", "old-branch"], unchanged)
        checked("abbreviated past commit", [old[:12], old[:12]], unchanged)
        checked("parent expression", [new + "^", new + "^"], unchanged)
        checked("current commit", [new, new], unchanged)
        checked("cross-version comparison", [old, new], changed, 1)
        checked("omitted after uses worktree", [old], changed, 1)
        checked("explicit past path", [f"{old}:LICENSES/{p4.name}", f"{old}:LICENSES/{p4.name}"], unchanged)
        checked("explicit and bare past", [f"{old}:LICENSES/{p4.name}", old], unchanged)
        checked("local paths", [str(p5), str(p5)], unchanged)
        checked("refs retain unchanged dependent clause", [old, new, "--refs"],
                changed + "  §1.1 を参照する条 (本文は動いていない): §1.2\n", 1)
        checked("absent revision", ["revision-not-present", new], None, 2)
        checked("two historical active drafts", [ambiguous, ambiguous], None, 2)
        checked("historical pointers only", [pointers, pointers], None, 2)
        checked("historical draft paths absent", [empty, empty], None, 2)
        reading = lic / "reading.md"
        reading.write_text(f"- §1.1 | 根拠: fixture | 本文 {old}\n", encoding="utf-8")
        checked("ledger resolves its historical revision", ["--ledger", str(reading)],
                "reading.md: 行 1・判定した本文を名乗らない行 0・当て直しの要る (行, 条) 1・照合不能 0\n"
                + f"  reading.md:1 §1.1 —— 本文 {old} の後に動いた\n", 1)
        reading.write_text(f"- §1.1 | 根拠: fixture | 本文 {new}\n", encoding="utf-8")
        checked("ledger current revision remains unchanged", ["--ledger", str(reading)],
                "reading.md: 行 1・判定した本文を名乗らない行 0・当て直しの要る (行, 条) 0・照合不能 0\n")
        reading.write_text(f"- §1.1 | 根拠: fixture | 本文 {ambiguous}\n", encoding="utf-8")
        checked("ledger rejects ambiguous historical revision", ["--ledger", str(reading)], None, 2)
        p6.write_text(draft("1.6", "Other"), encoding="utf-8")
        checked("worktree ambiguity cannot change past selection", [old, old], unchanged)
        p6.unlink()
        p5.write_text(pointer, encoding="utf-8")
        checked("worktree pointers cannot change past selection", [old, old], unchanged)
        p5.write_text(draft("1.5", "Uncommitted"), encoding="utf-8")
        checked("uncommitted body cannot change commit input", [new, new], unchanged)
        checked("omitted after still sees uncommitted body", [new], changed, 1)
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original
    return dict(total=len(results), passed=sum(row["correct"] for row in results), results=results,
                consumer_sha256=original, original_consumer_unchanged=True,
                scope="Temporary Git commits and actual moved_clauses CLI; no formal reading or repository input writes.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("repo", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--require-pass", action="store_true")
    args = parser.parse_args()
    report = exercise(args.repo)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"revision draft self-test: {report['passed']} / {report['total']} passed")
        for row in report["results"]:
            if not row["correct"]:
                print(json.dumps(row, ensure_ascii=False))
    return int(report["passed"] != report["total"]) if args.require_pass or not args.json else 0


if __name__ == "__main__":
    raise SystemExit(main())
