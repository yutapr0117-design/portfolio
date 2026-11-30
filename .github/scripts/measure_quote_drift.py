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

from measure_clause_overlap import _OUTWARD, _XDOC_SKIP

ROOT = pathlib.Path(__file__).resolve().parents[2]
# 走査先は外向きの定義から導出する。5 面の決め打ちだった間は、申請日の 1 枚 SUBMISSION-MATERIALS.md も
# 想定問答も見ておらず、1.3 → 1.4 の 12 件中 11 件が報告に出なかった (2026-11-04 実測)。
FACES = sorted(p.name for p in (ROOT / "LICENSES").glob("*.md")
               if _OUTWARD.search(p.name) and not _XDOC_SKIP.search(p.name))
MIN_LEN = 40


def _path(ver: str) -> pathlib.Path:
    p = ROOT / "LICENSES" / f"ACD-{ver}.txt"
    return p if p.exists() else ROOT / "LICENSES" / f"ACD-{ver}-DRAFT.txt"


def _current_draft_version(licenses: pathlib.Path | None = None) -> str:
    r"""現行草案を一意に定める。複数の草案から辞書順で比較先を選ばない。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as directory:
    ...     lic = pathlib.Path(directory)
    ...     pointer = lic / 'ACD-1.4-DRAFT.txt'
    ...     first = lic / 'ACD-1.9-DRAFT.txt'
    ...     second = lic / 'ACD-1.10-DRAFT.txt'
    ...     _ = pointer.write_text('HAS BEEN FROZEN\n', encoding='utf-8')
    ...     try:
    ...         _current_draft_version(lic)
    ...     except SystemExit:
    ...         print('missing rejected')
    ...     _ = first.write_text('Active draft', encoding='utf-8')
    ...     print(_current_draft_version(lic))
    ...     _ = second.write_text('Another active draft', encoding='utf-8')
    ...     try:
    ...         _current_draft_version(lic)
    ...     except SystemExit:
    ...         print('ambiguous rejected')
    ...     _ = first.write_text('HAS BEEN FROZEN\n', encoding='utf-8')
    ...     print(_current_draft_version(lic))
    missing rejected
    1.9
    ambiguous rejected
    1.10
    """
    active = []
    for p in sorted((licenses if licenses is not None else ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")):
        m = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", p.name)
        if m and "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]:
            active.append(m.group(1))
    if len(active) != 1:
        raise SystemExit(f"ERROR: 作業中の草案が1つに定まらない: {active}")
    return active[0]


def norm(s: str) -> str:
    return " ".join(s.replace("’", "'").replace("“", '"').replace("”", '"').split())


def body(ver: str) -> str:
    """区切り線 (`-` × 80) の後の本文。区切り線が無い版 (1.0) は全文。"""
    t = _path(ver).read_text(encoding="utf-8")
    sep = "\n" + "-" * 80 + "\n"
    return norm(t.split(sep, 1)[1] if sep in t else t)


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
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"self-test: {result.attempted - result.failed}/{result.attempted} passed")
        return 1 if result.failed else 0
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        return 0
    old = sys.argv[1] if len(sys.argv) > 1 else "1.0"
    new = sys.argv[2] if len(sys.argv) > 2 else _current_draft_version()
    b_old, b_new = body(old), body(new)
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
    raise SystemExit(main())
