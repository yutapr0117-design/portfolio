#!/usr/bin/env python3
"""record_read の実 CLI が、一セル/一項目を壊す entry を書込み前に止める対照。

AI-generated implementation. 全入力は一時 Git / mbox / 文書。正式な読了を記録しない。
"""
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

if sys.version_info < (3, 10):
    print("ERROR: _selftest_record_read_entry.py requires Python 3.10+")
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[2]
DAY = "2026-11-01"
SUBJECT = "Synthetic reading entry boundary"
OLD_ENTRY = "2026-10-31 に前の合成記録"


def _tree_digest(folder: Path) -> str:
    """dir の下の全 file の (相対 path, sha256) から作る 1 つの指紋。"""
    digest = hashlib.sha256()
    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        digest.update(path.relative_to(folder).as_posix().encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("checkout", nargs="?", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    repo = args.checkout.resolve()
    cases = [
        ("ordinary-read", "合成資料の対象節を確認した", "read", True),
        ("no-thread", "合成の一通に関する記録", "note", True),
        ("log-only-pipe", "合成の a | b を記録", "log", True),
        ("valid-dry-run", "合成の一行記録", "dry", True),
        ("markdown", '合成の *"quoted phrase"* を `note.md` §1.2 に記録', "note", True),
        ("escaped-pipe", r"合成の `a\|b` を記録", "note", True),
        ("odd-backslash-pipe", "合成 " + "\\" * 3 + "| を記録", "note", True),
        ("empty", "", "note", False),
        ("blank", "   ", "note", False),
        ("newline", "一つ目\n- 二つ目", "note", False),
        ("crlf-read", "一つ目\r\n二つ目", "read", False),
        ("cr-log-only", "一つ目\r二つ目", "log", False),
        ("tab", "一つ目\t二つ目", "note", False),
        ("vertical-tab", "一つ目\v二つ目", "note", False),
        ("delete-control", "一つ目\x7f二つ目", "note", False),
        ("table-pipe", "合成の a | b を記録", "note", False),
        ("code-pipe", "合成の `a|b` を記録", "note", False),
        ("even-backslash-pipe", "合成 " + "\\" * 2 + "| を記録", "note", False),
        ("invalid-dry-run", "一つ目\n二つ目", "dry", False),
        ("leading-date", "2026-12-22 に 合成の一行記録", "note", False),
    ]
    results = []
    # scripts は 1 回だけ写し、全ケースが同じ木を使う (2026-12-23・機械層): ケースごとに 300 file の hard link を張って消すと、
    #   7.4 秒のうち 2.3 秒 (sys) がそれだった (その前の 12-21 は毎回の写しを link に替えた)。ケースの前に .github の外を全部消すので、
    #   各ケースの LICENSES・docs・cache・.git は新しい木と同じ形から始まる。道具は PYTHONDONTWRITEBYTECODE=1 で回り scripts を書かない
    #   —— それを前提にせず、全ケースの後に scripts の指紋が写した時と同じことを確かめる (違えば失敗)。record_read の
    #   `Path(__file__).resolve()` は、この木の dir を指す
    tree_dir = tempfile.TemporaryDirectory(prefix="acd-entry-control-")
    shared = Path(tree_dir.name)
    shutil.copytree(repo / ".github/scripts", shared / ".github/scripts", ignore=shutil.ignore_patterns("__pycache__"))
    scripts_digest = _tree_digest(shared / ".github")
    for name, entry, mode, accepted in cases:
        for child in shared.iterdir():
            if child.name != ".github":
                if child.is_dir() and not child.is_symlink():
                    shutil.rmtree(child)
                else:
                    child.unlink()
        root = shared
        scripts = root / ".github/scripts"
        licenses = root / "LICENSES"
        licenses.mkdir()
        (root / "docs/architecture").mkdir(parents=True)
        shutil.copyfile(repo / "docs/architecture/file-size-budget.md",
                        root / "docs/architecture/file-size-budget.md")
        for stem in ("READ-THREADS", "THREAD-CANDIDATES"):
            for suffix in ("", "-2010"):
                (licenses / f"{stem}{suffix}.txt").write_text("# synthetic fixture\n", encoding="utf-8")
        (licenses / "THREAD-CANDIDATES-2010.txt").write_text(
            f"# synthetic fixture\n{DAY}\t{SUBJECT}\n", encoding="utf-8")
        initial_asof = ("| 項目 | 時点 | 記録 |\n| :-- | :-- | :-- |\n"
                        "| **未読スレッドの残り** | **2026-10-31 · fixture** | "
                        "**候補 1 本のうち 0 本を読んだ。1 本は読んでいない**"
                        f"（直近の 1 件: {OLD_ENTRY}）。 **それより前の記録** |\n")
        (licenses / "AS-OF.md").write_text(initial_asof, encoding="utf-8")
        (licenses / "READ-THREADS-LOG.md").write_text("# LOG\n\n", encoding="utf-8")
        cache = root / "cache"
        cache.mkdir()
        messages = ""
        for day in (1, 2, 3):
            messages += (f"From bruce at perens.com  Sun Nov  {day} 00:00:00 2026\n"
                         "From: bruce at perens.com (Bruce Perens)\n"
                         f"Date: Sun, {day:02d} Nov 2026 00:00:00 +0000\n"
                         f"Subject: {SUBJECT}\nMessage-ID: <fixture-{day}@example.invalid>\n\n"
                         + "Synthetic legal review grant patent words " * 30 + "\n\n")
        (cache / "license-review-2026-November.txt").write_text(messages, encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
        subprocess.run(["git", "add", "LICENSES"], cwd=root, check=True, capture_output=True)

        def hashes():
            return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for folder in ("LICENSES", "docs", "cache") for p in (root / folder).rglob("*")
                    if p.is_file()}

        before = hashes()
        index_before = (root / ".git/index").read_bytes()
        command = [sys.executable, str(scripts / "record_read.py"), "--entry", entry,
                   "--date", "2026-11-30"]
        command += ["--start", DAY, "--subject", SUBJECT] if mode == "read" else ["--no-thread"]
        if mode == "log":
            command.append("--log-only")
        if mode == "dry":
            command.append("--dry-run")
        completed = subprocess.run(command, cwd=root, text=True, capture_output=True, timeout=30,
                                   env={**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache),
                                        "PYTHONDONTWRITEBYTECODE": "1"})
        after = hashes()
        asof = (licenses / "AS-OF.md").read_text(encoding="utf-8")
        log = (licenses / "READ-THREADS-LOG.md").read_text(encoding="utf-8")
        unchanged = before == after
        index_unchanged = (root / ".git/index").read_bytes() == index_before
        cache_unchanged = all(after.get(p) == digest for p, digest in before.items() if p.startswith("cache/"))
        if accepted:
            valid = completed.returncode == 0 and index_unchanged and cache_unchanged
            if mode == "dry":
                valid = valid and unchanged and "dry-run:" in completed.stdout
            else:
                read = int(mode == "read")
                valid = valid and f"AS-OF: 候補 1 本のうち {read} 本を読んだ。{1-read} 本は読んでいない" in completed.stdout
                valid = valid and len(asof.splitlines()) == 3
                if mode == "log":
                    valid = valid and entry in log and OLD_ENTRY in asof and entry not in asof
                else:
                    valid = valid and entry in asof and OLD_ENTRY in log
                readfile = (licenses / "READ-THREADS-2010.txt").read_text(encoding="utf-8")
                valid = valid and ((f"{DAY}\t{SUBJECT}" in readfile) == (mode == "read"))
        else:
            valid = completed.returncode == 2 and "STOP:" in completed.stdout and unchanged and index_unchanged
        results.append(dict(case=name, passed=bool(valid), expected_accept=accepted,
                            returncode=completed.returncode, unchanged=unchanged,
                            index_unchanged=index_unchanged, cache_unchanged=cache_unchanged,
                            asof_lines=len(asof.splitlines()), log_lines=len(log.splitlines()),
                            changed_paths=sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p)),
                            stdout=completed.stdout, stderr=completed.stderr))
    if _tree_digest(shared / ".github") != scripts_digest:
        results.append(dict(case="scripts-unchanged", passed=False, expected_accept=True, returncode=None, unchanged=False,
                            index_unchanged=None, cache_unchanged=None, asof_lines=None, log_lines=None,
                            changed_paths=[".github/"], stdout="", stderr="道具が使い回しの木の .github を書き換えた"))
    tree_dir.cleanup()
    passed = sum(row["passed"] for row in results)
    if args.json:
        print(json.dumps(dict(passed=passed, total=len(results), results=results), ensure_ascii=False, indent=2))
    else:
        for row in results:
            if not row["passed"]:
                print(f"FAIL: {row['case']} rc={row['returncode']} unchanged={row['unchanged']} "
                      f"AS-OF lines={row['asof_lines']} changes={','.join(row['changed_paths'])}")
    for accept, label in ((True, "accepted"), (False, "rejected")):
        group = [row for row in results if row["expected_accept"] == accept]
        print(f"entry {label}: {sum(row['passed'] for row in group)} / {len(group)} passed")
    print(f"record entry self-test: {passed} / {len(results)} passed")
    return int(passed != len(results))


if __name__ == "__main__":
    raise SystemExit(main())
