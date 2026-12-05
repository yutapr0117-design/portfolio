#!/usr/bin/env python3
r"""measure_trial.py — 試作の置き換えを草案に当て、測りを 1 つの報告にまとめる (2026-12-05・機械層)。

**なぜ在るか**: 本文の試作の測り (議題 85〜91 の T174〜T221) を、機械層は毎回手で組んでいた —— 置き換えを空白を均して当て、1 回だけ
当たるかを確かめ、`measure_clause_overlap --compare` と `--guard`、468u の目印の消え、`scan_draft_integrity --compare` を回す。手で組むと
大文字の条 (8.2 の *OF THE WORK OR OF ANY RESULT*) や読点つきの形の取りこぼし、macOS の大文字小文字を区別しない file 名での上書き
(B.txt が b.txt を消した) を踏んだ。同じ手順を道具にして、本文も自分で回せるようにする。

**入力** (JSON): `[{"old": "…", "new": "…", "clause": "7.2" (任意), "nocase": true (任意), "count": 1 (任意・既定 1)}, …]`
  - old は空白を均して当てる (草案の 80 桁の折り返しを跨ぐ)。clause を書くとその条の中だけで当てる。count は当たる回数 (違えば止める)。

**出すもの**: 語数の差 (条の本文の split)・重複・そろえ残し・全称の句・許可の声・guard の消え・468u の目印の消え・scan_draft_integrity の
候補の欄の判定。AFTER の草案は --out に書く (省けば scratch の一時の file)。

使い方:
    python3 .github/scripts/measure_trial.py --edits trial.json                    # いまの草案に当てる
    python3 .github/scripts/measure_trial.py --edits trial.json --draft OTHER.txt --out AFTER.txt
    python3 .github/scripts/measure_trial.py --self-test
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / ".github" / "scripts"
sys.path.insert(0, str(SCRIPTS))


def _pat(old: str) -> str:
    return r"\s+".join(map(re.escape, old.split()))


def apply_edits(text: str, edits: list[dict]) -> tuple[str, list[str]]:
    """置き換えを順に当てる。問題 (当たる回数の違い・条が無い) は止めずに並べて返し、その置き換えは当てない。"""
    from moved_clauses import RULE
    problems = []
    head, sep, body = text.partition("\n" + RULE + "\n")
    for i, e in enumerate(edits, 1):
        flags = re.I if e.get("nocase") else 0
        want = int(e.get("count", 1))
        pat = re.compile(_pat(e["old"]), flags)
        if e.get("clause"):
            m = re.search(rf"(?ms)^  {re.escape(e['clause'])}\s.*?(?=^  \d+\.\d+\s|^\d+\. [A-Z]|^END OF TERMS|\Z)", body)
            if not m:
                problems.append(f"#{i}: 条 {e['clause']} が草案に無い")
                continue
            seg = m.group(0)
            n = len(pat.findall(seg))
            if n != want:
                problems.append(f"#{i}: §{e['clause']} の中で {n} 回当たる (期待 {want}): {e['old'][:50]}")
                continue
            body = body[:m.start()] + pat.sub(lambda _m: e["new"], seg) + body[m.end():]
        else:
            n = len(pat.findall(body))
            if n != want:
                problems.append(f"#{i}: 本文で {n} 回当たる (期待 {want}): {e['old'][:50]}")
                continue
            body = pat.sub(lambda _m: e["new"], body)
    return (head + sep + body if sep else body), problems


def _run(args: list[str]) -> str:
    r = subprocess.run([sys.executable, "-B", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout + r.stderr


def report(before: Path, after: Path) -> str:
    out = []
    cmp_ = _run([str(SCRIPTS / "measure_clause_overlap.py"), "--compare", str(before), str(after)])
    for key in ("# 差", "そろえ残し (", "新しく入った句と", "新しく入った全称", "許可の声"):
        line = next((ln for ln in cmp_.splitlines() if key in ln), "")
        if line:
            out.append(re.sub(r" —— .*", "", line))
    guard = _run([str(SCRIPTS / "measure_clause_overlap.py"), "--guard", str(after)])
    lost = [ln.strip() for ln in guard.splitlines() if "⚠" in ln]
    out.append(f"# guard の消え: {len(lost)}" + ("" if not lost else " —— " + " / ".join(l[:120] for l in lost)))
    from _lib_draft_markers import EFFECT_MARKERS_468U
    from moved_clauses import clauses
    a = clauses(after.read_text(encoding="utf-8"))
    gone = [(k, p) for k, p in EFFECT_MARKERS_468U if " ".join(p.split()) not in a.get(k, "")]
    b = clauses(before.read_text(encoding="utf-8"))
    gone = [(k, p) for k, p in gone if " ".join(p.split()) in b.get(k, "")]  # 前から無い句は数えない
    out.append(f"# 468u の目印の消え: {len(gone)}" + ("" if not gone else " —— " + " / ".join(f"§{k} *{p[:60]}*" for k, p in gone)))
    integ = _run([str(SCRIPTS / "scan_draft_integrity.py"), "--compare", str(before), str(after)])
    out += [ln for ln in integ.splitlines() if ln.startswith(("# 候補", "# 判定", "# 増えた", "  - "))]
    return "\n".join(out)


def selftest_errors() -> list[str]:
    from moved_clauses import RULE
    draft = ("H\n" + RULE + "\n1. A\n\n  1.1  The Work or of any Result is free and\n       open to all.\n\n"
             "  1.2  THE WORK OR OF ANY RESULT IS PROVIDED.\n")
    errs = []
    out, probs = apply_edits(draft, [{"old": "The Work or of any Result is free and open", "new": "The Material is free and open"}])
    if probs or "The Material is free and open to all." not in " ".join(out.split()):
        errs.append(f"折り返しを跨ぐ置き換え: {probs}")
    out, probs = apply_edits(draft, [{"old": "the work or of any result", "new": "THE MATERIAL", "clause": "1.2", "nocase": True}])
    if probs or "THE MATERIAL IS PROVIDED" not in out or "The Work or of any Result is free" not in " ".join(out.split()):
        errs.append(f"条を名指した大文字小文字を問わない置き換え: {probs}")
    _out, probs = apply_edits(draft, [{"old": "of any Result", "new": "x", "nocase": True}])
    if not probs:
        errs.append("2 回当たる置き換えを止めない")
    _out, probs = apply_edits(draft, [{"old": "is free", "new": "x", "clause": "9.9"}])
    if not probs:
        errs.append("無い条を名指した置き換えを止めない")
    return errs


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"measure-trial self-test: {4 - len(e)} passed / 4")
        return 1 if e else 0
    def opt(name, default=None):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default
    if not opt("--edits"):
        print(__doc__)
        return 2
    from moved_clauses import working_draft
    draft = Path(opt("--draft") or working_draft())
    edits = json.loads(Path(opt("--edits")).read_text(encoding="utf-8"))
    text, probs = apply_edits(draft.read_text(encoding="utf-8"), edits)
    for p in probs:
        print(f"STOP: {p}")
    if probs:
        return 2
    tmp = Path(tempfile.mkdtemp(prefix="measure-trial-"))
    before = tmp / "before-draft.txt"   # 名は大文字小文字で区別しない file system でも衝突しない形 (B.txt / b.txt の上書きを避ける)
    before.write_text(draft.read_text(encoding="utf-8"), encoding="utf-8")
    after = Path(opt("--out") or tmp / "after-draft.txt")
    after.write_text(text, encoding="utf-8")
    print(f"# 置き換え {len(edits)} 件を {draft.name} に当てた → {after}")
    print(report(before, after))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
