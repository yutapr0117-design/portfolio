#!/usr/bin/env python3
"""_selftest_round_boundary.py — 複数月の受領文を連ねても通の境界と原本 bytes を保つ実 CLI 対照。

一時 Git と合成月次入力だけを使う。add_round 本体・読取り部品・在庫操作・git add は実物で、
対象外のドシエ件数同期だけは一時 repo 内の成功 stub に替える。正式な受領文は作らない。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mailbox
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from _lib_load_imports import load_time_closure

# add_round と census と、関数の中で import する module。読み込みの時に import する lib (封筒の型・census の取得入力の記録・行・
# メールの切り出し …) は files() が `load_time_closure` で足す —— 2026-12-22 に手で持った一覧へ新しい `_lib_census_mail.py` を
# 足し忘れ、CI の Check 489 で赤になった (PR 11226)
BASE = ("add_round.py", "_lib_git_guard.py", "_lib_rounds_inventory.py", "census_decision_statements.py")


def files(repo: Path) -> tuple[str, ...]:
    return tuple(sorted(set(BASE) | load_time_closure(BASE, repo / ".github" / "scripts")))
MARKER = b"----- begin verbatim -----\n"
HEADER = "| 日付 | venue | 相手 / 向き | 中身 |\n|---|---|---|---|\n"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def message(number: int, ending: bytes = b"\n", newline: bytes = b"\n",
            sender: str = "Alpha", extra: bytes = b"", month_number: int | None = None) -> bytes:
    calendar = number if month_number is None else month_number
    month = ("March", "April", "May")[calendar - 1]
    short = month[:3]
    day = ("Fri", "Mon", "Wed")[calendar - 1]
    lines = [
        f"From person{number} at example.test  {day} {short}  1 09:00:00 2024",
        f"From: person{number} at example.test ({sender})",
        f"Date: {day}, 1 {short} 2024 09:00:00 +0000",
        "Subject: Boundary evidence",
        f"Message-ID: <boundary-{number}@example.test>",
        "",
        f"Synthetic evidence message {number}.",
    ]
    return newline.join(s.encode() for s in lines) + extra + ending


def snapshot(root: Path) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): digest(p.read_bytes())
            for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts}


def cases():
    lf1, lf2, lf3 = (message(n) for n in (1, 2, 3))
    no1, no2 = message(1, b""), message(2, b"")
    crlf1, crlf2 = message(1, b"\r\n", b"\r\n"), message(2, b"\r\n", b"\r\n")
    beta2 = message(2, sender="Beta")
    return [
        ("two-lf", [lf1, lf2], [lf1, lf2], [], False, False),
        ("two-crlf", [crlf1, crlf2], [crlf1, crlf2], [], False, False),
        ("mixed-newlines", [lf1, crlf2], [lf1, crlf2], [], False, False),
        ("last-no-lf", [lf1, no2], [lf1, no2], [], False, False),
        ("single-no-lf", [no1], [no1], [], False, False),
        ("single-final-cr", [message(1, b"\r")], [message(1, b"\r")], [], False, False),
        ("unselected-tail-no-lf", [lf1 + message(2, b"", sender="Beta", month_number=1), message(3, month_number=2)],
         [lf1, message(3, month_number=2)], ["--sender", "Alpha"], False, False),
        ("unselected-first-no-lf", [no1, beta2], [beta2], ["--sender", "Beta"], False, False),
        ("middle-no-lf", [lf1, no2, lf3], [lf1, no2, lf3], [], True, False),
        ("first-no-lf", [no1, lf2], [no1, lf2], [], True, False),
        ("first-final-cr", [message(1, b"\r"), lf2], [message(1, b"\r"), lf2], [], True, False),
        ("dry-run-no-lf", [no1, lf2], [no1, lf2], [], True, True),
        ("dry-run-lf", [lf1, lf2], [lf1, lf2], [], False, True),
        ("same-month-final-no-lf", [lf1 + message(2, b"", month_number=1)], [lf1, message(2, b"", month_number=1)], [], False, False),
        ("non-utf8-preserved", [message(1, extra=b"\xff"), lf2],
         [message(1, extra=b"\xff"), lf2], [], False, False),
    ]


def run_case(repo: Path, case) -> dict:
    name, archives, selected, selection, reject, dry = case
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    with tempfile.TemporaryDirectory(prefix="acd-round-boundary-") as td:
        base = Path(td)
        root, cache = base / "repo", base / "cache"
        scripts = root / ".github" / "scripts"
        rounds = root / "LICENSES" / "rounds"
        scripts.mkdir(parents=True)
        rounds.mkdir(parents=True)
        (root / "docs" / "files" / "LICENSES" / "rounds").mkdir(parents=True)
        cache.mkdir()
        for item in files(repo):
            shutil.copyfile(repo / ".github" / "scripts" / item, scripts / item)
        (scripts / "sync_stated_counts.py").write_text(
            "from pathlib import Path\nPath('sync-called.txt').write_text('synthetic sync completed\\n')\n",
            encoding="utf-8")
        (rounds / "INVENTORY-2020-onward.md").write_text(HEADER, encoding="utf-8")

        def git(*args):
            return subprocess.run(["git", *args], cwd=root, env=env, check=True,
                                  capture_output=True).stdout

        git("init", "-q", "-b", "main")
        git("add", "--", ".github/scripts", "LICENSES/rounds/INVENTORY-2020-onward.md")
        git("-c", "user.name=Boundary test", "-c", "user.email=boundary@example.test",
            "-c", "commit.gpgsign=false", "commit", "-qm", "synthetic input")
        months = ["2024-" + m for m in ("March", "April", "May")[:len(archives)]]
        for month, data in zip(months, archives):
            (cache / f"license-discuss-{month}.txt").write_bytes(data)
        env["DOSSIER_ARCHIVE_CACHE"] = str(cache)
        before, inputs = snapshot(root), snapshot(cache)
        index = (root / ".git" / "index").read_bytes()
        head = git("rev-parse", "HEAD")
        argv = [sys.executable, str(scripts / "add_round.py"), "--list", "license-discuss",
                "--subject", "Boundary evidence", "--count", str(len(selected)),
                "--slug", "boundary", "--position", "Synthetic observation.",
                "--what", "Synthetic inputs only.", "--why", "Check message boundaries.",
                "--row", "Synthetic observation."]
        for month in months:
            argv.extend(("--month", month))
        argv.extend(selection)
        if dry:
            argv.append("--dry-run")
        result = subprocess.run(argv, cwd=root, env=env, capture_output=True, timeout=20)
        stdout, stderr = result.stdout.decode("utf-8"), result.stderr.decode("utf-8")
        target = rounds / "2024-03-license-discuss-boundary-observed.txt"
        unchanged = (snapshot(root) == before and (root / ".git" / "index").read_bytes() == index
                     and git("rev-parse", "HEAD") == head)
        inputs_same = snapshot(cache) == inputs
        declared, parsed, byte_equal, ids_equal = None, None, None, None
        if target.exists():
            saved = target.read_bytes()
            for line in saved.split(b"\n"):
                if line.startswith(b"Messages: "):
                    declared = int(line.split()[1])
            body = saved.split(MARKER, 1)[1]
            byte_equal = body == b"".join(selected)
            mbox_path = base / "independent.mbox"
            mbox_path.write_bytes(body)
            box = mailbox.mbox(mbox_path, create=False)
            try:
                parsed = len(box)
                wanted = [x.split(b"Message-ID: ", 1)[1].splitlines()[0].decode() for x in selected]
                ids_equal = [m.get("Message-ID") for m in box] == wanted
            finally:
                box.close()
        if reject:
            passed = (result.returncode == 1 and "終端の LF" in stdout and unchanged and inputs_same)
        elif dry:
            passed = result.returncode == 0 and "dry-run:" in stdout and unchanged and inputs_same
        else:
            passed = (result.returncode == 0 and declared == parsed == len(selected)
                      and byte_equal and ids_equal and inputs_same and not stderr
                      and (root / "sync-called.txt").exists())
        return dict(name=name,passed=passed,returncode=result.returncode,declared=declared,
                    parsed=parsed,body_bytes_equal=byte_equal,message_ids_equal=ids_equal,
                    input_bytes_unchanged=inputs_same,all_output_and_index_unchanged=unchanged,
                    stdout=stdout,stderr=stderr)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    ap.add_argument("repo", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    paths = [args.repo / ".github" / "scripts" / f for f in files(args.repo)]
    before = {str(p): digest(p.read_bytes()) for p in paths}
    results = [run_case(args.repo, case) for case in cases()]
    original_unchanged = before == {str(p): digest(p.read_bytes()) for p in paths}
    passed = sum(r["passed"] for r in results)
    report = dict(passed=passed,total=len(results),original_unchanged=original_unchanged,results=results)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if not r["passed"]:
                print(f"{r['name']}: rc={r['returncode']} said={r['declared']} parsed={r['parsed']}"
                      f" input_same={r['input_bytes_unchanged']} output_index_same={r['all_output_and_index_unchanged']}")
        sample = next((r for r in results if r["name"] == "first-no-lf" and not r["passed"]), None)
        if sample is not None:
            print(f"boundary evidence: first-no-lf rc={sample['returncode']}"
                  f" declared={sample['declared']} parsed={sample['parsed']}")
        print(f"round-boundary self-test: {passed} passed / {len(results)}; original unchanged={original_unchanged}")
    return 0 if passed == len(results) and original_unchanged else 1


if __name__ == "__main__":
    raise SystemExit(main())
