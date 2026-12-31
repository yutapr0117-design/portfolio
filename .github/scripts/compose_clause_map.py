#!/usr/bin/env python3
"""compose_clause_map.py — 2 つの条の対応表 (CLAUSE-MAP) を合成し、A → C の下書きを作る (議題 146・2026-12-23・機械層)。

**なぜ在るか**: 外向きの冊のうち 13 冊は `clause-numbers: ACD-1.4` を宣言し、1.4 の番号で書いてある。出す版を 1.7 / 1.8 へ
替える日に `renumber_refs.py 1.4 <版>` で付け替えるには CLAUSE-MAP-1.4-<版>.tsv が要るが、在るのは 1.4-1.5 だけだった。
議題 146 (4 / 0 / 3) で、表は版ごとの 1 段 (1.5-1.6・1.6-1.7) を本文が書き、機械層がそれを合成すると決めた。

**何をするか**: A → B の表と B → C の表を `_lib_clause_map.read_clause_map` で全行検証してから読み (読めない行が 1 つでも
在れば止まる)、A の各行の右欄の条を B → C の表で引き直す。
  - 多対は多対のまま (行き先を 1 つに選ばない)。「—」(引き継がない) は「—」のまま。
  - A → B の右欄が小項 (`2.5(c)`) で、B → C の表がその小項の行を持たず親の条 (`2.5`) の行だけを持つときは、親の行き先へ畳み、
    注に印を付ける。小項の並びは版の間で変わりうるので、記号を推して持ち越さない (renumber_refs も、小項の鍵が表に無い参照を
    many に落とす)。
  - B の条が B → C の表の左に無いときは止まる (表の被覆の穴を黙って埋めない)。
  - 注は「A → B の注 ／ B → C: 引いた行の注」の形で連ねる。効果が同じことの言明は足さない。
  - 合成の後に `_lib_draft_counts.clause_map_bad` で、A の本文の全条が左に、C の本文の全条がどこかの右に在ることを照らす。

**しないこと**: 条の中身の比べ (似かたで移動を推して埋めない)、LICENSES/ への書き込み (`--out` で名指したときだけ書く)。
合成した表は下書きで、本文が A → C を直に当てて確かめてから LICENSES/ に置く (議題 146)。

    python3 .github/scripts/compose_clause_map.py 1.4 1.5 1.6                     # 下書きを stdout へ
    python3 .github/scripts/compose_clause_map.py 1.4 1.5 1.6 --second <path>     # B → C の表を名指す (下書きの表など)
    python3 .github/scripts/compose_clause_map.py 1.4 1.5 1.6 --out <path>        # file へ書く
    python3 .github/scripts/compose_clause_map.py --self-test                     # 架空の表で合成・畳み・止まり方の対照

終了コード: 0 = 合成して被覆も通った、1 = 被覆の誤りがある (表は出す・誤りは stderr)、2 = 入力を読めない・表の穴。
本文の file 名は LICENSES/ACD-<版>.txt (無ければ ACD-<版>-DRAFT.txt) を読む。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from _lib_clause_map import CLAUSE, read_clause_map

ROOT = Path(__file__).resolve().parents[2]


def check_editions(path: Path, left: str, right: str) -> None:
    r"""明記された版と引数を照合する。見出しのない試作は未照合のまま扱う。

    >>> from tempfile import TemporaryDirectory
    >>> with TemporaryDirectory() as tmp:
    ...     f = Path(tmp) / "map.tsv"
    ...     _ = f.write_text("1.1\t1.1\n", encoding="utf-8")
    ...     check_editions(f, "1.4", "1.5")
    ...     _ = f.write_text("# ACD-1.4 の条\tACD-1.5 草案の条\t注\n1.1\t1.1\n", encoding="utf-8")
    ...     check_editions(f, "1.4", "1.5")
    ...     check_editions(f, "1.5", "1.4")
    Traceback (most recent call last):
    ...
    ValueError: map.tsv: 表は 1.4 → 1.5、指定は 1.5 → 1.4
    """
    header = re.compile(r"^#\s*ACD-(\d+\.\d+)[^\t]*\t\s*ACD-(\d+\.\d+)\b")
    for line in path.read_text(encoding="utf-8").splitlines():
        match = header.match(line.strip())
        if match and match.groups() != (left, right):
            raise ValueError(f"{path.name}: 表は {match[1]} → {match[2]}、指定は {left} → {right}")


def _rows(path: Path) -> list[tuple[str, list[str], str]]:
    """表の行を (左欄, 右欄の条の列, 注) で返す。検証は read_clause_map が先に済ませる (ここでは形を読むだけ)。"""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cells = line.split("\t")
        right = cells[1].strip()
        out.append((" ".join(cells[0].split()), [] if right == "—" else right.split(), " ".join(c.strip() for c in cells[2:]).strip()))
    return out


def compose(first: Path, second: Path) -> tuple[list[tuple[str, list[str], str]], list[str]]:
    r"""A → B と B → C を合成した行 (左欄, 右欄, 注) と、止まる理由 (空なら合成できた) を返す。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "ab.tsv").write_text("1.1\t2.1 2.2(a)\tAB\n1.2\t—\tgone\n1.3\t2.3\n", encoding="utf-8")
    >>> _ = (d / "bc.tsv").write_text("2.1\t3.1\tsame\n2.2\t3.2 3.3\tsplit\n2.3\t3.4\n", encoding="utf-8")
    >>> rows, stop = compose(d / "ab.tsv", d / "bc.tsv")
    >>> stop
    []
    >>> rows[0]
    ('1.1', ['3.1', '3.2', '3.3'], 'AB ／ B → C: 2.1: same・2.2(a) は親の 2.2 へ畳んだ（B → C の表は小項の行を持たない）: split')
    >>> rows[1]
    ('1.2', [], 'gone')
    >>> rows[2]
    ('1.3', ['3.4'], '')
    >>> _ = (d / "bc3.tsv").write_text("2.1\t3.1\n2.1(a)\t3.1(a) 3.9\n2.2\t3.2\n2.3\t3.4\n", encoding="utf-8")
    >>> compose(d / "ab.tsv", d / "bc3.tsv")[0][0][1]
    ['3.1', '3.9', '3.2']
    >>> _ = (d / "bc2.tsv").write_text("2.1\t3.1\n", encoding="utf-8")
    >>> compose(d / "ab.tsv", d / "bc2.tsv")[1]
    ['B の §2.2(a) が B → C の表の左に無い', 'B の §2.3 が B → C の表の左に無い']
    """
    read_clause_map(first)                       # 全行の検証 (読めない行・重複・空の表は ValueError)
    bc = read_clause_map(second)
    bc_notes = {label.split(" ", 1)[0]: note for label, _, note in _rows(second)}
    rows, stop = [], []
    for label, targets, note in _rows(first):
        out, parts = [], []
        for t in targets:
            base = t.split("(", 1)[0]
            if t in bc:
                to, how = bc[t], f"{t}: {bc_notes.get(t, '')}".rstrip(": ")
            elif base in bc:
                to = bc[base]
                how = f"{t} は親の {base} へ畳んだ（B → C の表は小項の行を持たない）: {bc_notes.get(base, '')}".rstrip(": ")
            else:
                stop.append(f"B の §{t} が B → C の表の左に無い")
                continue
            out += [x for x in to if x not in out]
            if how != t and how not in parts:
                parts.append(how)
        # 親の条が在れば同じ条の小項を落とす: read_clause_map は小項の行の行き先を親の鍵にも足すので、親を引くと
        #   「7.2 7.2(a) 7.2(b) 7.5」のように親と小項が並ぶ (小項は親に含まれるので、親と別の行き先だけを残す)
        out = [x for x in out if "(" not in x or x.split("(", 1)[0] not in out]
        joined = note + ("" if not parts else (" ／ " if note else "") + "B → C: " + "・".join(parts))
        rows.append((label, out, joined))
    return rows, stop


def render(rows, a: str, b: str, c: str, first: Path, second: Path) -> str:
    head = [f"# ACD-{a} の条\tACD-{c} の条\t注（— は引き継がない）",
            f"# 【合成の下書き・compose_clause_map.py】{first.name} ∘ {second.name}。本文が {a} → {c} を直に当てて確かめてから",
            "#  LICENSES/ に置く（議題 146）。対応先は条の所在を示す。効果が同じことの保証ではない。"]
    body = [f"{label}\t{' '.join(targets) if targets else '—'}" + (f"\t{note}" if note else "") for label, targets, note in rows]
    return "\n".join(head + body) + "\n"


def text_of(version: str) -> Path:
    for name in (f"ACD-{version}.txt", f"ACD-{version}-DRAFT.txt"):
        p = ROOT / "LICENSES" / name
        if p.exists():
            return p
    raise FileNotFoundError(f"LICENSES/ACD-{version}.txt も ACD-{version}-DRAFT.txt も無い")


def coverage(text: str, a: str, c: str) -> list[str]:
    """合成した表の被覆: A の本文の全条が左に、C の本文の全条がどこかの右に在る (clause_map_bad と同じ照らし)。"""
    import tempfile
    from moved_clauses import clauses
    from _lib_draft_counts import clause_map_bad
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "composed.tsv"
        p.write_text(text, encoding="utf-8")
        m = read_clause_map(p, collapse_subclauses=True)
    return clause_map_bad(m, clauses(text_of(a).read_text(encoding="utf-8")), clauses(text_of(c).read_text(encoding="utf-8")))


def self_test() -> int:
    """架空の表で、合成・小項の畳み・多対・「—」・表の穴で止まること・読めない行で止まることを確かめる。"""
    import doctest
    import tempfile
    result = doctest.testmod(sys.modules[__name__])
    failures, count = result.failed, result.attempted + 2
    d = Path(tempfile.mkdtemp())
    (d / "bad.tsv").write_text("1.1\t2.1\nnot a row\n", encoding="utf-8")
    (d / "ok.tsv").write_text("2.1\t3.1\n", encoding="utf-8")
    try:
        compose(d / "bad.tsv", d / "ok.tsv")
        failures += 1
        print("self-test: 読めない行を通した", file=sys.stderr)
    except ValueError:
        pass
    try:
        compose(d / "ok.tsv", d / "bad.tsv")
        failures += 1
        print("self-test: B → C の読めない行を通した", file=sys.stderr)
    except ValueError:
        pass
    if failures:
        print(f"compose self-test: {failures} failed", file=sys.stderr)
        return 1
    print(f"compose self-test: {count} passed (doctest {result.attempted}・読めない行 2 —— 合成・小項の畳み・多対・— の持ち越し・表の穴)")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="2 つの CLAUSE-MAP を合成して A → C の下書きを作る (議題 146)")
    ap.add_argument("versions", nargs="*", help="A B C (例: 1.4 1.5 1.6)")
    ap.add_argument("--second", type=Path, help="B → C の表 (既定は LICENSES/CLAUSE-MAP-B-C.tsv)")
    ap.add_argument("--out", type=Path, help="書く先 (既定は stdout)")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()
    if len(args.versions) != 3:
        ap.error("版を 3 つ (A B C) 名指す")
    a, b, c = args.versions
    first = ROOT / "LICENSES" / f"CLAUSE-MAP-{a}-{b}.tsv"
    second = args.second or ROOT / "LICENSES" / f"CLAUSE-MAP-{b}-{c}.tsv"
    try:
        check_editions(first, a, b)
        check_editions(second, b, c)
        rows, stop = compose(first, second)
    except (OSError, ValueError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    if stop:
        print("ERROR: 表の穴で止まった: " + "; ".join(stop), file=sys.stderr)
        return 2
    text = render(rows, a, b, c, first, second)
    try:
        bad = coverage(text, a, c)
    except (OSError, ValueError) as e:
        print(f"ERROR: 被覆を照らせない: {e}", file=sys.stderr)
        return 2
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    folded = sum("親の" in note for _, _, note in rows)
    print(f"compose: {len(rows)} 行・多対 {sum(len(t) > 1 for _, t, _ in rows)}・— {sum(not t for _, t, _ in rows)}・"
          f"小項を親へ畳んだ行 {folded}・被覆の誤り {len(bad)}", file=sys.stderr)
    for x in bad:
        print(f"  {x}", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
