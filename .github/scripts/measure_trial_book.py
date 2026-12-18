#!/usr/bin/env python3
r"""measure_trial_book.py — 試作の冊の各節の「前 *"…"* → 後 *"…"*」を、節ごとに **単独で** いまの草案へ当て、閉じた根拠の外れ (504) と
1 つの句の中の X and Y or Z (scan_draft_ambiguity の (u)・Check 468an) と、錨を失う consistency の mutation (Check 362) と、
語数の差 (size()・草案の冒頭の This draft: と同じ数え方) を節ごとに 1 行で出す (2026-12-17・機械層)。最後に、範囲の全部の節を
**まとめて** 当てた語数を 1 行で出す (2026-12-18・機械層: 議題 129 の条件 (e) で Codex の一括 #9134 の「節ごと −7…・全部で −93」の
申告を照らすのに、節ごとの差と合計を scratchpad の使い捨てで数えた。申告の語数を照らす欄が立つたびに要るので、出力に入れた)。

**なぜ在るか**: 外の AI の PR (Codex の #8969・32 条) を本文が冊の節に割って載せると、各節に「**504**」「**型 (u)**」の欄が立ち、
機械層が節ごとに当てて埋める。measure_trial は置き換えの組を **まとめて** 当てるので、どの節が外れや割れを持ち込むかが分からない。
議題 123 の 37 節 (6 冊目 §222〜§258) を scratchpad の使い捨てで測ったので、同じ欄が次に立ったときに同じ手順で回せる形にした。

**当て方**: 節の題の「—— N.M を…」の条に限って当てる (前の句が 2 つの条に在ると、条を限らなければ当てる所が決まらない ——
§233 の *"by an act that Section 2.3 describes,"* は 2.5(b) と 7.4 に在った)。題に条が無い節は全文に当てる。
当たらない節は理由を書き、測らない。(u) は当てる前の草案に既に在る句を除いて数える (試作が持ち込んだ分だけ)。

**限り**: 節を **1 つずつ** 当てるので、2 つの節を同時に採ったときにだけ出る割れや外れ (対で採る組) は出ない —— 対は本文が欄に書く。
前と後の句は冊の行の逐語に頼る (空白は apply_edits が均す)。

使い方:
    python3 .github/scripts/measure_trial_book.py LICENSES/ACD-1.6-SIXTH-CLARITY-TRIAL.md --from 222 --to 258
    python3 .github/scripts/measure_trial_book.py <冊> --draft <草案> --version 1.6
    python3 .github/scripts/measure_trial_book.py --self-test
終了コード: 当たらない節が在れば 1、それ以外は 0。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[2]

PAIR = re.compile(r'前 \*"(.+?)"\* → 後 \*"(.+?)"\*')
HEAD = re.compile(r"## (\d+)\. ")
CLAUSE = re.compile(r"—— (\d+\.\d+)")


def sections(book: str, lo: int, hi: int) -> list[tuple[int, str, list[dict]]]:
    r"""冊から [lo, hi] の節を取り、(節番号, 題, 置き換えの組) を返す。組は題の条に限る。

    >>> b = '## 1. T1 —— 2.5(b) を詰める\n- 前 *"a b"* → 後 *"a"*\n\n## 2. T2 —— 束\n- 前 *"c"* → 後 *"d"*\n## 3. x\n'
    >>> [(n, e) for n, _, e in sections(b, 1, 2)]
    [(1, [{'old': 'a b', 'new': 'a', 'clause': '2.5'}]), (2, [{'old': 'c', 'new': 'd'}])]
    >>> sections(b, 3, 3)[0][2]
    []
    """
    out = []
    for sec in re.split(r"(?m)^(?=## \d+\. )", book):
        m = HEAD.match(sec)
        if not m or not lo <= int(m.group(1)) <= hi:
            continue
        title = sec.split("\n", 1)[0]
        cm = CLAUSE.search(title)
        extra = {"clause": cm.group(1)} if cm else {}
        out.append((int(m.group(1)), title, [dict({"old": a, "new": b}, **extra) for a, b in PAIR.findall(sec)]))
    return out


def new_mixed(before: str, after: str) -> list[tuple[str, str]]:
    r"""after に在って before に無い (u) の句。

    >>> new_mixed("1. X\n\n  1.1  A b.\n", "1. X\n\n  1.1  The name and version or the identifier.\n")
    [('1.1', 'The name and version or the identifier')]
    >>> new_mixed("1. X\n\n  1.1  The name and version or the identifier.\n", "1. X\n\n  1.1  The name and version or the identifier.\n")
    []
    """
    from moved_clauses import clauses
    from scan_draft_ambiguity import mixed_coordination_hits
    seen = {" ".join(c.split()) for _, c in mixed_coordination_hits(clauses(before))}
    return [(k, c) for k, c in mixed_coordination_hits(clauses(after)) if " ".join(c.split()) not in seen]


def word_delta(before: str, after: str) -> int:
    r"""語数の差 (prepare_version_freeze の size() —— 草案の冒頭の This draft: と Check 498 (m) の上限が使う数え方)。

    >>> d = "ACD\n\n1. X\n\n  1.1  A b c.\n"
    >>> word_delta(d, d.replace("A b c.", "A c."))
    -1
    """
    from prepare_version_freeze import size
    return size(after)[0] - size(before)[0]


def measure(book: str, draft: str, ledger: str, lo: int, hi: int) -> list[tuple[int, str, object, object, list, object]]:
    """各節を単独で当てた (節番号, T, 504 の外れ or 当たらない理由, (u) の新しい句 or None, 錨を失う mutation の名, 語数の差 or None)。"""
    import measure_trial as mt
    rows = []
    for n, title, edits in sections(book, lo, hi):
        t = (re.search(r"\bT\d+\b", title) or re.match(r"", "")).group(0)
        if not edits:
            rows.append((n, t, "前→後の行が無い", None, [], None))
            continue
        text, probs = mt.apply_edits(draft, edits)
        if probs:
            rows.append((n, t, "当たらない: " + "; ".join(probs), None, [], None))
            continue
        rows.append((n, t, mt.closed_basis_lost(draft, text, ledger), new_mixed(draft, text), mt.mutation_anchors_lost(draft, text),
                     word_delta(draft, text)))
    return rows


def measure_all(book: str, draft: str, lo: int, hi: int) -> tuple[int, list[str]]:
    r"""範囲の全部の節の組を **まとめて** 当てた語数の差と、当たらない組の理由。節ごとの差の和と違えば、組どうしが重なる
    (後の組の「前」が先の組で消える・同じ句を 2 つの節が書き換える) —— 和でなくこの数を申告と比べる。

    >>> b = '## 1. T1 —— 1.1 を詰める\n- 前 *"A b c"* → 後 *"A c"*\n## 2. T2 —— 1.1 も\n- 前 *"A b"* → 後 *"A"*\n'
    >>> from moved_clauses import RULE
    >>> d = f"ACD\n{RULE}\n1. X\n\n  1.1  A b c.\n"
    >>> measure_all(b, d, 1, 2)
    (-1, ['#2: §1.1 の中で 0 回当たる (期待 1): A b'])
    >>> measure_all(b, d, 1, 1)
    (-1, [])
    """
    import measure_trial as mt
    edits = [e for _, _, es in sections(book, lo, hi) for e in es]
    text, probs = mt.apply_edits(draft, edits)  # 当たらない組は当てずに飛ばす —— 差は当たった組だけの差
    return word_delta(draft, text), probs


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"measure-trial-book self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    import argparse
    from _lib_legal_holes import ledger_text
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--from", dest="lo", type=int, default=0)
    ap.add_argument("--to", dest="hi", type=int, default=10 ** 6)
    ap.add_argument("--version", default=None, help="草案と台帳の版 (既定: 冊の名の ACD-N.M)")
    ap.add_argument("--draft", default=None, help="既定: LICENSES/ACD-<版>-DRAFT.txt")
    a = ap.parse_args(argv)
    ver = a.version or re.search(r"ACD-(\d+\.\d+)-", a.book).group(1)
    draft = Path(a.draft or ROOT / f"LICENSES/ACD-{ver}-DRAFT.txt").read_text(encoding="utf-8")
    rows = measure(Path(a.book).read_text(encoding="utf-8"), draft, ledger_text(ROOT / "LICENSES", ver), a.lo, a.hi)
    bad = 0
    for n, t, lost, mc, ml, dw in rows:
        if mc is None:
            bad += 1
            print(f"§{n} {t}: {lost}")
            continue
        s = f"§{n} {t}: 504 {len(lost)}" + (f" {[x[:70] for x in lost]}" if lost else "")
        s += f" | (u) {len(mc)}" + (f" {[(k, c[-60:]) for k, c in mc]}" if mc else "")
        s += f" | 錨 {len(ml)}" + (f" {[x[:60] for x in ml]}" if ml else "")
        s += f" | 語 {dw:+d}"
        print(s)
    print(f"# {len(rows)} 節・当たらない {bad}・504 が 1 以上 {sum(1 for r in rows if r[3] is not None and r[2])}・(u) が 1 以上 {sum(1 for r in rows if r[3])}"
          f"・mutation の錨を消す {sum(1 for r in rows if r[4])} (採用の PR で Check 362 が赤 —— 同じ PR で錨を当て直す)")
    from prepare_version_freeze import size
    total, probs = measure_all(Path(a.book).read_text(encoding="utf-8"), draft, a.lo, a.hi)
    w = size(draft)[0]
    print(f"# 全部の節をまとめて当てる: 語 {w} → {w + total} ({total:+d})・節ごとの差の和 {sum(r[5] for r in rows if r[5] is not None):+d}"
          + (f"・当たらない組 {len(probs)} (組どうしが重なる): {[p[:80] for p in probs]}" if probs else "・当たらない組 0"))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
