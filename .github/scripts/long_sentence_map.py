#!/usr/bin/env python3
r"""long_sentence_map.py — 草案の 45 語を超える文の地図 (条・語数・文の頭) に、閉じた隙の根拠の引用を含む文の印を付ける
(議題 116 の材料の地図・2026-12-14・統合の頼み)。

**なぜ在るか**: オーナーの依頼 (2026-12-13)「同じ内容を指すなら、短い文字数の方がライセンスを選ぶ人は理解しやすいです。ライセンスを
審査する人や、承認後に私たちのライセンスを使う人の事を考えてください。」—— 議題 116 の物差しは「効果が同じなら短い方」。詰める候補を
本文が選ぶとき、閉じた隙 (台帳の「閉じた（効果が 1 つに決まる…）」の行) の根拠の語を含む文を詰めると、その行が根拠を失い Check 504 が
名指す (Claude Duet の #8858 で 5 行)。詰めるのを止める印ではなく、**詰めた後に台帳の行の根拠を新しい語へ当て直す仕事が付く**印。
文の切り方は measure_clause_clarity.sentences (入口の文の長さと同じ数え)。

使い方:
    python3 .github/scripts/long_sentence_map.py [DRAFT]             # 45 語超の文の表 (既定は作業中の草案)
    python3 .github/scripts/long_sentence_map.py --all [DRAFT]       # 根拠の印の付く文は 45 語以下も出す
    python3 .github/scripts/long_sentence_map.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[2]
LONG = 45


def basis_frags(ledger: str) -> dict[str, list[str]]:
    r"""閉じた行の根拠の引用の断片 {LH: [断片]} (_lib_legal_holes.closed_basis_missing と同じ取り方)。

    >>> led = ('| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n'
    ...        '| LH-1 | L1 | 1.1 | x | y | 全般 | — | **根拠**: *"alpha bravo charlie … delta echo foxtrot"* | 閉じた（効果が 1 つに決まる） |\n'
    ...        '| LH-2 | L1 | 1.1 | x | y | 全般 | — | *"golf hotel india"* | 開いている |\n')
    >>> basis_frags(led)
    {'LH-1': ['alpha bravo charlie', 'delta echo foxtrot']}
    """
    from _lib_legal_holes import rows
    out: dict[str, list[str]] = {}
    for r in rows(ledger):
        if "_bad" in r or not r["状態"].startswith("閉じた（効果が 1 つに決まる"):
            continue
        cell = r["案"]
        mark = re.search(r"\*\*根拠\*\*\s*[:：]|根拠\s*[:：]", cell)
        cell = cell[mark.end():] if mark else cell
        for q in (x.replace('\\"', '"') for x in re.findall(r'\*"((?:[^"\\]|\\.){12,}?)"\*', cell)):
            out.setdefault(r["LH"], []).extend(" ".join(f.split()) for f in re.split(r"\s*(?:…|\.\.\.)\s*", q) if len(f.split()) >= 3)
    return out


def sentence_map(draft: str, frags: dict[str, list[str]], show_all: bool = False) -> list[tuple[str, int, str, list[str]]]:
    r"""[(条, 語数, 文の頭, [LH])]。根拠の断片が文を跨ぐときは、断片の頭 3 語を含む文に印を付ける。

    >>> d = ("x\n" + "-" * 80 + "\n1. DEFINITIONS\n\n  1.1  " + " ".join(["w"] * 50) + " alpha bravo charlie. Short one here now.\n"
    ...      "  1.2  Delta echo foxtrot golf.\n\nEND OF TERMS\n")
    >>> sentence_map(d, {"LH-1": ["alpha bravo charlie"], "LH-2": ["delta echo foxtrot"]})
    [('1.1', 54, '1.1 w w w w w w w', ['LH-1'])]
    >>> [x[0] for x in sentence_map(d, {"LH-2": ["Delta echo foxtrot"]}, show_all=True)]
    ['1.1', '1.2']
    """
    from measure_clause_clarity import body, sentences
    from moved_clauses import clauses
    cl = {k: " ".join(v.split()) for k, v in clauses(draft).items()}
    out = []
    for s in sentences(body(draft)):
        num = re.match(r"(\d+\.\d+)\s+", s)
        if num:  # 条の頭の文は番号を持つ (番号は語に数えない —— measure_clause_clarity の数えに合わせて数には入れたまま)
            s_body = s[num.end():]
        else:
            s_body = s
        n = len(s.split())
        key = num.group(1) if num else next((k for k, v in cl.items() if s_body[:60] in v), "?")
        # 断片の全体が文に在るか、6 語を超える断片は頭の 6 語が在れば (文を跨ぐ根拠)。頭の 3 語は *the Dedicator controls* のような
        #   ありふれた並びで余計な印を付けた (2026-12-14 の初版)
        hit = sorted({lh for lh, fs in frags.items() for f in fs
                      if f in s_body or (len(f.split()) > 6 and " ".join(f.split()[:6]) in s_body)}, key=lambda x: int(x[3:]))
        if n > LONG or (show_all and hit):
            out.append((key, n, " ".join(s.split()[:8]), hit))
    return out


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod(sys.modules[__name__])
        print(f"long-sentence-map self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    show_all = "--all" in argv
    rest = [a for a in argv if a != "--all"]
    from moved_clauses import working_draft
    from _lib_legal_holes import ledger_text
    path = Path(rest[0]) if rest else working_draft()
    ver = re.search(r"ACD-(\d+\.\d+)", working_draft().name).group(1)
    rows = sentence_map(path.read_text(encoding="utf-8"), basis_frags(ledger_text(ROOT / "LICENSES", ver)), show_all)
    longs = [r for r in rows if r[1] > LONG]
    print(f"# {path.name}: 45 語を超える文 {len(longs)}（うち閉じた根拠の語を含む {sum(1 for r in longs if r[3])}）"
          + (f"・45 語以下で根拠を含む文 {len(rows) - len(longs)}" if show_all else ""))
    print("| 条 | 語数 | 文の頭 | 閉じた根拠（詰めたら当て直す行） |\n|---|---|---|---|")
    for k, n, head, hit in sorted(rows, key=lambda r: -r[1]):
        print(f"| {k} | {n} | {head} … | {'・'.join(hit) or '—'} |")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
