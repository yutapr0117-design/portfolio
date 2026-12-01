#!/usr/bin/env python3
"""measure_quote_drift.py — 提出側の文書が逐語で引くライセンス本文が、出す版にもまだ在るかを測る。

**なぜ在るか。** 提出パケットと入口ページは 1.0 の文面を逐語で引く。新しい版を出すなら、その引用は
**出す版の文面と一致しなければならない** ——引用が現物と違う提出は、審査者が最初に気づく種類の誤り
である。`measure_citation_drift.py` は「引いた**条番号**の意味が変わったか」を測るが、**逐語の文**が
まだ在るかは見ない。確定手順 (`ACD-1.1-CHANGELIST.md` §0.13) はこれを手で回していた
(2026-11-01 に 1.4 草案で回し、既知の §6.4 の 1 件だけだった)。portfolio-25 の依頼で道具にした。

**やること**: 外向きの文書 (`measure_clause_overlap.py` の `_OUTWARD`・審査者が本文と並べて読むもの) から
40 字以上の引用 (`*"…"*` と `"…"`) を取り、省略記号 (`…` / `...`) で
断片に分け、空白を正規化して、**旧版の本文に在り、新版の本文に無い断片**を列挙する。
どちらの版にも無い断片 (ライセンス本文以外の引用) は対象外。

**Check にしない理由**: 引用を新版に合わせるか、旧版の引用だと明示して残すかは判断であり、
正当な旧版引用 (「1.0 はこう書いていた」) まで RED にする。手で回し、出た一覧を人が当たる。

使い方:
    python3 .github/scripts/measure_quote_drift.py            # 1.0 → 現行草案
    python3 .github/scripts/measure_quote_drift.py 1.0 1.4    # 版を指定
"""
from __future__ import annotations

import pathlib
import re
import sys

from measure_clause_overlap import _OUTWARD, _XDOC_SKIP, clauses as input_clauses

ROOT = pathlib.Path(__file__).resolve().parents[2]
# 走査先は外向きの定義から導出する。5 面の決め打ちだった間は、申請日の 1 枚 SUBMISSION-MATERIALS.md も
# 想定問答も見ておらず、1.3 → 1.4 の 12 件中 11 件が報告に出なかった (2026-11-04 実測)。
FACES = sorted(p.name for p in (ROOT / "LICENSES").glob("*.md")
               if _OUTWARD.search(p.name) and not _XDOC_SKIP.search(p.name))
MIN_LEN = 40


def _path(ver: str) -> pathlib.Path:
    p = ROOT / "LICENSES" / f"ACD-{ver}.txt"
    return p if p.exists() else ROOT / "LICENSES" / f"ACD-{ver}-DRAFT.txt"


def _current_draft_version() -> str:
    for p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")):
        if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]:
            m = re.match(r"ACD-(\d+\.\d+)-DRAFT\.txt$", p.name)
            if m:
                return m.group(1)
    raise SystemExit("ERROR: 作業中の草案 (pointer でない ACD-*-DRAFT.txt) が見つからない")


def norm(s: str) -> str:
    return " ".join(s.replace("’", "'").replace("“", '"').replace("”", '"').split())


def measured_body(text: str, label: str = "input") -> str:
    r"""読める条本文が無ければ、旧版の引用0件や新版からの全引用消失を計測結果にしない。

    >>> measured_body('  1.1 You may copy.\n')
    '1.1 You may copy.'
    >>> measured_body('Status\n' + '-' * 80 + '\n  1.1 You may copy.\n')
    '1.1 You may copy.'
    >>> measured_body('  1.1 You may copy.\nEND OF TERMS\n')
    '1.1 You may copy. END OF TERMS'
    >>> for text in ('', ' \n\t', 'THIS FILE HAS BEEN FROZEN; use the text file.',
    ...              'Status\n' + '-' * 80 + '\n', '  1.1 \nEND OF TERMS\n',
    ...              'END OF TERMS\n  1.1 An example outside the terms.\n'):
    ...     try:
    ...         measured_body(text)
    ...     except ValueError:
    ...         pass
    ...     else:
    ...         raise AssertionError(text)
    """
    sep = "\n" + "-" * 80 + "\n"
    text_body = text.split(sep, 1)[1] if sep in text else text
    # これは入力有無の検査だけ。引用照合に返す本文とその正規化は従来のままにする。
    terms = re.split(r"(?m)^END OF TERMS[ \t]*$", text_body, maxsplit=1)[0]
    if not any(part.strip() for part in input_clauses(terms).values()):
        raise ValueError(f"{label}: 本文を測定できない (読める条本文が無い)。空の入力や本文への案内を引用0件として扱わない")
    return norm(text_body)


def body(ver: str) -> str:
    """区切り線 (`-` × 80) の後の本文。区切り線が無い版 (1.0) は全文。"""
    path = _path(ver)
    return measured_body(path.read_text(encoding="utf-8"), str(path))


def fragments(text: str):
    """(行番号, 断片) を返す。段落の中で**隣り合う引用符の組をすべて**取り、中身を省略記号で割る。

    開閉を判定しない理由 (2026-11-04): 40 字以上の引用だけを正規表現で探すと、同じ段落の短い引用
    (`"10.5 and 16.5"`) の閉じ引用符を開始と取り違え、以降の対応が 1 つずれて次の引用を飲み込む。
    `submission-osd.md` の §4.3 の逐語はこれで落ち、本文の語が変わっているのに 1.3 → 1.4 が 0 件だった。
    隣り合う組をすべて取れば開閉の奇偶に依らない。引用の外側の文も断片になるが、どの断片も「旧版の本文に
    逐語で在る」ことを要求するので、取り過ぎても誤検出にはなりにくい。
    """
    seen = set()
    for para in re.finditer(r"(?:[^\n]+\n?)+", text):
        marks = [m.start() for m in re.finditer('"', para.group(0))]
        for a, b in zip(marks, marks[1:]):
            n = text.count("\n", 0, para.start() + a) + 1
            for frag in re.split(r"\s*(?:…|\.\.\.)\s*", para.group(0)[a + 1:b]):
                frag = norm(re.sub(r"\n\s*>?\s*", " ", frag)).strip(" .,;:")
                if len(frag) >= MIN_LEN and frag not in seen:
                    seen.add(frag)
                    yield n, frag


def main() -> int:
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        return 0
    old = sys.argv[1] if len(sys.argv) > 1 else "1.0"
    new = sys.argv[2] if len(sys.argv) > 2 else _current_draft_version()
    try:
        b_old, b_new = body(old), body(new)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    lost, total = [], 0
    if "SUBMISSION-MATERIALS.md" not in FACES:
        raise SystemExit("ERROR: 走査先に SUBMISSION-MATERIALS.md が無い (導出が壊れている)")
    for face in FACES:
        p = ROOT / "LICENSES" / face
        for n, frag in fragments(p.read_text(encoding="utf-8")):
            if frag in b_old:
                total += 1
                if frag not in b_new:
                    lost.append((face, n, frag))
    print(f"外向きの {len(FACES)} 文書の逐語引用のうち ACD-{old} の本文に在る断片: {total}")
    print(f"  そのうち ACD-{new} の本文に無いもの: {len(lost)}")
    # 行が旧版を名乗っているか (2026-11-16): 「1.0 はこう書いていた」は正当で残す。名乗りの無い行は、出す版を切り替える
    #   日に書き換えるか、旧版の引用だと明示するかを決める。名乗りで 2 つに分けて、決める行を先に出す
    named = re.compile(rf"(?<![\d.§])(?:ACD-)?{re.escape(old)}(?![\d])|\b(?:earlier|previous|former) (?:version|text)|旧版")
    lines = {face: (ROOT / "LICENSES" / face).read_text(encoding="utf-8").split("\n") for face in {f for f, _n, _q in lost}}
    unnamed = [(f, n, q) for f, n, q in lost if not named.search(lines[f][n - 1])]
    print(f"  うち、行が ACD-{old} を名乗らない (確定の日に書き換えるか旧版の引用と明示するかを決める): {len(unnamed)}")
    for face, n, frag in unnamed:
        print(f"  [{face}:{n}] {frag[:160]}")
    print(f"  行が ACD-{old} を名乗る (旧版の引用として残せる): {len(lost) - len(unnamed)}")
    for face, n, frag in lost:
        if (face, n, frag) not in unnamed:
            print(f"  [{face}:{n}] {frag[:160]}")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--input-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"input self-test: {result.attempted - result.failed} passed / {result.attempted}")
        raise SystemExit(bool(result.failed))
    raise SystemExit(main())
