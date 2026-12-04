#!/usr/bin/env python3
"""retire_freeze_orphans.py — 版を確定した後、次版の空の文書を打って行き先を失った mutation を mutation_samples*.py から消す。

確定の道具 (prepare_version_freeze.py) は退役の候補を一覧で出すだけで、消すのは人の手だった (1.4 の確定 11-23 も 1.5 の確定
12-04 も 8 件ずつ・機械層が使い捨ての script で消した)。退役か修復かの分け方は rehearse_version_freeze.freeze_orphan_groups が
持つ (次版の空の CHANGELIST・CHANGES・試作・門・逐条の下書きを打つ Check の組だけが退役)。この道具はその「退役」の群だけを消し、
修復と一覧の外 (unexpected) は消さない —— unexpected が 1 件でも在れば何も消さずに止まる。

消すのは entry の dict を包む文 (`_MUTATIONS_TAIL.append({...})`) か、list の要素の行 (後ろの "," まで) だけ。entry の上の
コメント行は残す (次の entry の説明であることが多い)。名が同じ entry が退役の数より多く在れば、どれを消すか決められないので止まる。

使い方:
  python3 .github/scripts/retire_freeze_orphans.py --dry-run   # 消す entry の file:行 を出すだけ
  python3 .github/scripts/retire_freeze_orphans.py             # 消し、新しい process で読み直して、件数と退役の群が 0 になったことを確かめる
  python3 .github/scripts/retire_freeze_orphans.py --self-test # 合成の file で 7 対照 (Check 489 の表)
"""
from __future__ import annotations

import ast
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _name_of(d: ast.Dict) -> str | None:
    for k, v in zip(d.keys, d.values):
        if isinstance(k, ast.Constant) and k.value == "name":
            try:
                value = ast.literal_eval(v)
            except ValueError:
                return None
            return value if isinstance(value, str) else None
    return None


def entry_spans(text: str, names: set[str]) -> tuple[list[tuple[int, int, str]], list[str]]:
    """名が names に入る entry の行の範囲 (0 始まり・端を含む) と、行を占めない entry の問題を返す。"""
    tree = ast.parse(text)
    lines = text.split("\n")
    spans, problems = [], []
    for node in ast.walk(tree):
        call = node.value if isinstance(node, ast.Expr) else None
        if (isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute) and call.func.attr == "append"
                and len(call.args) == 1 and isinstance(call.args[0], ast.Dict)):
            name = _name_of(call.args[0])
            if name in names:
                spans.append((node.lineno - 1, node.end_lineno - 1, name))
        elif isinstance(node, ast.List):
            for elt in node.elts:
                name = _name_of(elt) if isinstance(elt, ast.Dict) else None
                if name not in names:
                    continue
                start, end = elt.lineno - 1, elt.end_lineno - 1
                if lines[start][:elt.col_offset].strip() or lines[end][elt.end_col_offset:].strip() not in ("", ","):
                    problems.append(f"行を占めない entry (同じ行に別の要素が在る): {name[:80]}")
                    continue
                spans.append((start, end, name))
    return spans, problems


def plan(files: dict[str, str], retire: list[str]) -> tuple[dict[str, str], list[str], list[str]]:
    """退役の名の一覧 (重複は件数として数える) から、書き換えた file の本文・消す位置・問題を返す。問題が在れば何も書き換えない。"""
    want = Counter(retire)
    found: dict[str, list[str]] = {}
    spans_by_file, problems = {}, []
    for fname, text in sorted(files.items()):
        spans, bad = entry_spans(text, set(want))
        problems += [f"{fname}: {b}" for b in bad]
        if spans:
            spans_by_file[fname] = spans
        for start, end, name in spans:
            found.setdefault(name, []).append(f"{fname}:{start + 1}-{end + 1}")
    for name, count in want.items():
        where = found.get(name, [])
        if len(where) != count:
            problems.append(f"退役 {count} 件に対し同じ名の entry が {len(where)} 件 ({', '.join(where) or '無い'}): {name[:80]}")
    if problems:
        return {}, [], problems
    new_files, report = {}, []
    for fname, spans in spans_by_file.items():
        lines = files[fname].split("\n")
        for start, end, name in sorted(spans, reverse=True):
            del lines[start:end + 1]
        new_files[fname] = "\n".join(lines)
        ast.parse(new_files[fname])
        report += [f"退役 {fname}:{s + 1}-{e + 1} | {n[:90]}" for s, e, n in sorted(spans)]
    return new_files, report, []


def groups_now() -> dict:
    """確定後の CURRENT_DRAFT / APPLIED_ID と find_spans を、新しい process で読む (import 済みの古い版を見ない)。"""
    code = ("import json\nimport mutation_samples as m\nfrom rehearse_version_freeze import freeze_orphan_groups\n"
            "g = freeze_orphan_groups(m.MUTATIONS + m.E2E_MUTATIONS, m.ROOT, m.CURRENT_DRAFT, m.APPLIED_ID)\n"
            "print(json.dumps({**g, 'total': len(m.MUTATIONS) + len(m.E2E_MUTATIONS)}, ensure_ascii=False))\n")
    r = subprocess.run([sys.executable, "-B", "-c", code], cwd=HERE, text=True, capture_output=True)
    if r.returncode:
        raise SystemExit(f"mutation_samples を読めない:\n{r.stderr}")
    return json.loads(r.stdout.strip().splitlines()[-1])


def retire(dry_run: bool) -> int:
    before = groups_now()
    if before["unexpected"]:
        print("STOP: 既知の版切替の外で行き先を失った mutation が在る。何も消さずに止まる (原因を直す):")
        for name in before["unexpected"]:
            print(f"  ! {name[:100]}")
        return 1
    if not before["retire"]:
        print("退役の候補は 0 件 (何も消さない)")
        return 0
    paths = sorted(HERE.glob("mutation_samples*.py"))
    files = {p.name: p.read_text(encoding="utf-8") for p in paths}
    new_files, report, problems = plan(files, before["retire"])
    if problems:
        print("STOP: 消す entry を一意に決められない。何も消さない:")
        for p in problems:
            print(f"  ! {p}")
        return 1
    print("\n".join(report))
    if dry_run:
        print(f"(--dry-run) 退役 {len(before['retire'])} 件を消す予定。修復の候補 (消さない) {len(before['repair'])} 件")
        return 0
    for fname, text in new_files.items():
        (HERE / fname).write_text(text, encoding="utf-8")
    after = groups_now()
    bad = []
    if after["total"] != before["total"] - len(before["retire"]):
        bad.append(f"件数 {before['total']} → {after['total']} (退役 {len(before['retire'])} 件と合わない)")
    if after["retire"] or after["unexpected"]:
        bad.append(f"消した後も退役 {len(after['retire'])} 件・一覧の外 {len(after['unexpected'])} 件が残る")
    if sorted(after["repair"]) != sorted(before["repair"]):
        bad.append("修復の候補が変わった (消してはいけない entry に触れた)")
    for b in bad:
        print(f"RED: {b}")
    print(f"退役 {len(before['retire'])} 件を消した ({before['total']} → {after['total']})。修復の候補 (手で直す) {len(after['repair'])} 件:")
    for name in after["repair"]:
        print(f"  - {name[:100]}")
    print("次: npm run sync-sizes (Check 424) → consistency の 362 が修復の候補だけになることを見る → mutation_probe.py --license")
    return 1 if bad else 0


def selftest_errors() -> list[str]:
    tail = ('_T = []\n_T.append({\n    "name": "Check 1: a",\n    "find": "x",\n})\n# 次の entry の説明\n'
            '_T.append({\n    "name": ("Check 2: "\n             "b"),\n    "find": "y",\n})\n')
    listed = 'L = [\n    {\n    "name": "Check 3: c",\n    "find": "z",\n},\n    {\n    "name": "Check 4: d",\n},\n]\n'
    cases = []
    out, _, bad = plan({"t.py": tail}, ["Check 1: a"])
    cases.append(("append", not bad and "Check 1: a" not in out["t.py"] and "Check 2: " in out["t.py"] and "# 次の entry の説明" in out["t.py"]))
    out, _, bad = plan({"t.py": tail}, ["Check 2: b"])
    cases.append(("implicit-concat", not bad and "Check 2: " not in out["t.py"] and "Check 1: a" in out["t.py"]))
    out, _, bad = plan({"l.py": listed}, ["Check 3: c"])
    cases.append(("list-element", not bad and out["l.py"] == 'L = [\n    {\n    "name": "Check 4: d",\n},\n]\n'))
    out, _, bad = plan({"t.py": tail}, ["Check 9: none"])
    cases.append(("missing-stops", bool(bad) and not out))
    out, _, bad = plan({"t.py": tail, "u.py": tail}, ["Check 1: a"])
    cases.append(("duplicate-stops", bool(bad) and not out))
    out, _, bad = plan({"o.py": 'L = [{"name": "Check 5: e"}, {"name": "Check 6: f"}]\n'}, ["Check 5: e"])
    cases.append(("same-line-stops", bool(bad) and not out))
    out, _, bad = plan({"t.py": tail, "u.py": tail}, ["Check 1: a", "Check 1: a"])
    cases.append(("counted-duplicates", not bad and all("Check 1: a" not in t for t in out.values())))
    return [label for label, ok in cases if not ok] + ([] if len(cases) == 7 else [f"対照の数 {len(cases)}"])


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if "--self-test" in argv:
        errors = selftest_errors()
        print(f"retire self-test: {7 - len(errors)} passed / 7" + (f" — 失敗: {errors}" if errors else ""))
        return 1 if errors else 0
    return retire("--dry-run" in argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
