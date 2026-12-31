#!/usr/bin/env python3
r"""measure_trial_book.py — 試作の冊の各節の「前 *"…"* → 後 *"…"*」を、節ごとに **単独で** いまの草案へ当て、閉じた根拠の外れ (504) と
1 つの句の中の X and Y or Z (scan_draft_ambiguity の (u)・Check 468an) と、錨を失う consistency の mutation (Check 362) と、
語数の差 (size()・草案の冒頭の This draft: と同じ数え方) を節ごとに 1 行で出す (2026-12-17・機械層)。
効果の目印を消す節 (Check 468u の EFFECT_MARKERS_468U と 468d の gap_losses) も同じ行に出す (2026-12-21・機械層: Codex の二の組 8 本は
「錨 []」と出たが、草案に当てると 8 本とも 468u か 468d の目印を消していた —— ドシエが見つけ、本文が確かめた。錨だけを見ると採用の PR で
468u / 468d が赤になる節を篩えない)。最後に、範囲の全部の節を
**まとめて** 当てた語数を 1 行で出す (2026-12-18・機械層: 議題 129 の条件 (e) で Codex の一括 #9134 の「節ごと −7…・全部で −93」の
申告を照らすのに、節ごとの差と合計を scratchpad の使い捨てで数えた。申告の語数を照らす欄が立つたびに要るので、出力に入れた)。

**なぜ在るか**: 外の AI の PR (Codex の #8969・32 条) を本文が冊の節に割って載せると、各節に「**504**」「**型 (u)**」の欄が立ち、
機械層が節ごとに当てて埋める。measure_trial は置き換えの組を **まとめて** 当てるので、どの節が外れや割れを持ち込むかが分からない。
議題 123 の 37 節 (6 冊目 §222〜§258) を scratchpad の使い捨てで測ったので、同じ欄が次に立ったときに同じ手順で回せる形にした。

**当て方**: 節の題の「—— N.M を…」の条に限って当てる (前の句が 2 つの条に在ると、条を限らなければ当てる所が決まらない ——
§233 の *"by an act that Section 2.3 describes,"* は 2.5(b) と 7.4 に在った)。題に条が無い節は全文に当てる。
当たらない節は理由を書き、測らない。(u) は当てる前の草案に既に在る句を除いて数える (試作が持ち込んだ分だけ)。

**限り**: --from / --to は節を **1 つずつ** 当てるので、2 つの節を同時に採ったときにだけ出る割れや外れ (対で採る組) は節の行に出ない ——
最後の「まとめて当てる」の行と --select で見る。
**--select** は離れた節を含む一組を元の本文へ同時に当てる。「節:組+組」で節の中の組 (「前 → 後」の出現順・1 始まり) だけを選べる。重なる置換は合計を出さない。指定しない場合は従来どおり節別に測り、最後に当たった分の語数を出す。
前と後の句は冊の行の逐語に頼る (空白は apply_edits が均す)。
**504** は台帳に照合対象の行が無ければ「未照合」と出す。--draft で草案を指定した場合、--version は台帳の選択に使う。
別の版の台帳を対照にする場合はその版を明示する。台帳の継承規則は _lib_legal_holes に従う。

使い方:
    python3 .github/scripts/measure_trial_book.py LICENSES/ACD-1.6-SIXTH-CLARITY-TRIAL.md --from 222 --to 258
    python3 .github/scripts/measure_trial_book.py <冊> --draft <草案> --version 1.6
    python3 .github/scripts/measure_trial_book.py <冊> --select 262-264,267-270,272-275,281-282,285,288
    python3 .github/scripts/measure_trial_book.py <冊> --select 262-264,275:2+3+5,281   # §275 は 2・3・5 番目の組だけ
    python3 .github/scripts/measure_trial_book.py --self-test
終了コード: 当たらない節、または --select の不成立で 1。引数の併用エラーは 2。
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


def marker_losses(before: str, after: str) -> tuple[list[str], list[str]]:
    r"""before で在り after で消える効果の目印: (468u の「§条: 句」, 468d の gap_losses の行)。前から無いものは数えない。
    条の切り方と空白の均し方は Check 468u と同じ (条の頭の「  N.M 」から次の条か節の頭まで)。

    >>> from moved_clauses import RULE
    >>> d = f"ACD\n{RULE}\n1. X\n\n  1.12  A \"person\" includes an entity.\n  1.13  B.\n2. Y\n"
    >>> marker_losses(d, d)
    ([], [])
    >>> u, g = marker_losses(d, d.replace('includes an', 'includes\n        an'))
    >>> u
    []
    >>> marker_losses(d, d.replace('"person" includes an entity', 'a person may be an entity'))[0]
    ['§1.12: \'"person" includes an entity\'']
    >>> marker_losses(d.replace("includes", "covers"), d.replace("includes", "covers"))
    ([], [])
    """
    from _lib_draft_markers import _operative_body, gap_losses, markers_for

    def lacks(text):
        t = _operative_body(text)
        out = []
        for sec, mk in markers_for(text):  # 版ごとの置き換え (2026-12-28)
            m = re.search(r"^  " + re.escape(sec) + r"\s.*?(?=^  \d+\.\d+\s|^\d+\.\s|\Z)", t, re.M | re.S)
            if not m or mk not in " ".join(m.group(0).split()):
                out.append(f"§{sec}: {mk!r}")
        return out
    before_u, before_d = set(lacks(before)), set(gap_losses(before))
    return ([x for x in lacks(after) if x not in before_u], [x for x in gap_losses(after) if x not in before_d])


def basis_available(ledger: str) -> bool:
    """504 が根拠の句を照らす行が一つでもあるか。法源だけで閉じた行は数えない。

    >>> row = '| LH-1 | L1 | 1.1 | x | y | 全般 | — | 案 | 閉じた（効果が 1 つに決まる） |'
    >>> basis_available(row)
    True
    >>> basis_available(row.replace('効果が 1 つに決まる', '受け皿・法源で確かめた'))
    False
    >>> basis_available('') or basis_available('| LH-2 | 欄不足 |')
    False
    """
    from _lib_legal_holes import rows
    return any(r.get("状態", "").startswith("閉じた（効果が 1 つに決まる") for r in rows(ledger))


def measure(book: str, draft: str, ledger: str, lo: int, hi: int) -> list[tuple[int, str, object, object, list, object]]:
    """各節を単独で当てた (節番号, T, 504 の外れ or 当たらない理由, (u) の新しい句 or None, 錨を失う mutation の名, 語数の差 or None,
    消える効果の目印 (468u, 468d) or None)。"""
    import measure_trial as mt
    rows = []
    for n, title, edits in sections(book, lo, hi):
        t = (re.search(r"\bT\d+\b", title) or re.match(r"", "")).group(0)
        if not edits:
            rows.append((n, t, "前→後の行が無い", None, [], None, None))
            continue
        text, probs = mt.apply_edits(draft, edits)
        if probs:
            rows.append((n, t, "当たらない: " + "; ".join(probs), None, [], None, None))
            continue
        rows.append((n, t, mt.closed_basis_lost(draft, text, ledger), new_mixed(draft, text), mt.mutation_anchors_lost(draft, text),
                     word_delta(draft, text), marker_losses(draft, text)))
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


def selected(book: str, spec: str) -> list[tuple[int, str, list[dict]]]:
    r"""節の抜け・二重計上を許さない。入力の順によらず冊の順で返す。

    >>> b = '## 1. T1\n## 3. T3\n## 4. T4\n'
    >>> [n for n, _, _ in selected(b, "3-4,1")]
    [1, 3, 4]
    >>> selected(b, "1-3")
    Traceback (most recent call last):
    ...
    ValueError: §2 が冊に無い
    >>> selected(b, "3,3-4")
    Traceback (most recent call last):
    ...
    ValueError: §3 を二度指定
    >>> selected(b, "4-3")
    Traceback (most recent call last):
    ...
    ValueError: 範囲が逆: 4-3

    節の中の組 (「前 → 後」の出現順・1 始まり) は「節:組+組」で選ぶ (2026-12-21・本文 27cebe の依頼: 7 冊目の「部分案」は
    §275(2,5) のように組で書き、反例で割れる組を外して測る)。範囲には付けられない。

    >>> c = '## 1. T1\n前 *"a"* → 後 *"A"*\n前 *"b"* → 後 *"B"*\n前 *"c"* → 後 *"C"*\n## 2. T2\n前 *"d"* → 後 *"D"*\n'
    >>> [(n, [e["new"] for e in es]) for n, _, es in selected(c, "1:3+1,2")]
    [(1, ['A', 'C']), (2, ['D'])]
    >>> selected(c, "1:4")
    Traceback (most recent call last):
    ...
    ValueError: §1 の組 4 が無い (組は 3 つ)
    >>> selected(c, "1:2+2")
    Traceback (most recent call last):
    ...
    ValueError: §1 の組 2 を二度指定
    >>> selected(c, "1-2:1")
    Traceback (most recent call last):
    ...
    ValueError: 節番号または範囲が必要: '1-2:1'
    """
    rows = sections(book, 0, 10 ** 6)
    have = [n for n, _, _ in rows]
    wanted, picks = set(), {}
    for part in spec.split(","):
        if not re.fullmatch(r"[0-9]+(?:-[0-9]+)?|[0-9]+:[0-9]+(?:\+[0-9]+)*", part):
            raise ValueError(f"節番号または範囲が必要: {part!r}")
        part, _, grp = part.partition(":")
        if grp:
            idx = [int(x) for x in grp.split("+")]
            dup = next((i for k, i in enumerate(idx) if i in idx[:k]), None)
            if dup is not None:
                raise ValueError(f"§{part} の組 {dup} を二度指定")
            picks[int(part)] = idx
        ends = part.split("-")
        lo, hi = int(ends[0]), int(ends[-1])
        if hi < lo:
            raise ValueError(f"範囲が逆: {part}")
        for n in range(lo, hi + 1):
            if n in wanted:
                raise ValueError(f"§{n} を二度指定")
            if n not in have:
                raise ValueError(f"§{n} が冊に無い")
            if have.count(n) != 1:
                raise ValueError(f"§{n} が冊に複数在る")
            wanted.add(n)
    out = []
    for n, title, edits in (r for r in rows if r[0] in wanted):
        if n in picks:
            bad = next((i for i in picks[n] if not 1 <= i <= len(edits)), None)
            if bad is not None:
                raise ValueError(f"§{n} の組 {bad} が無い (組は {len(edits)} つ)")
            edits = [edits[i - 1] for i in sorted(picks[n])]
        out.append((n, title, edits))
    return out


def simultaneous(draft: str, rows: list) -> str:
    r"""「前」の位置を元の草案で決める。先の置換が「前」を残す場合も重なりを弾く。

    >>> from moved_clauses import RULE
    >>> d = f"ACD\n{RULE}\n1. X\n\n  1.1  A b c.\n  1.2  A b c.\n"
    >>> b = '## 1. T1 —— 1.1\n前 *"A b"* → 後 *"A b x"*\n## 2. T2 —— 1.1\n前 *"b c"* → 後 *"b"*\n'
    >>> simultaneous(d, selected(b, "1,2"))
    Traceback (most recent call last):
    ...
    ValueError: §1 と §2 の置換が重なる
    >>> simultaneous(d, selected(b.replace("T2 —— 1.1", "T2 —— 1.2"), "1-2")).splitlines()[-2:]
    ['  1.1  A b x c.', '  1.2  A b.']
    """
    import measure_trial as mt
    from moved_clauses import RULE
    head, sep, body = draft.partition("\n" + RULE + "\n")
    if not sep:
        raise ValueError("草案に本文の区切りが無い")
    spans = []
    for n, _, edits in rows:
        if not edits:
            raise ValueError(f"§{n} に前→後の行が無い")
        for e in edits:
            start, end = 0, len(body)
            if "clause" in e:
                # measure_trial.apply_edits と同じ条の境界。位置は常に本文の先頭から。
                clause = re.escape(e["clause"])
                m = re.search(rf"(?ms)^  {clause}\s.*?(?=^  \d+\.\d+\s|^\d+\. [A-Z]|^END OF TERMS|\Z)", body)
                if not m:
                    raise ValueError(f"§{n} の対象の条が無い")
                start, end = m.span()
            hits = list(re.compile(mt._pat(e["old"])).finditer(body, start, end))
            if len(hits) != 1:
                raise ValueError(f"§{n} で {len(hits)} 回当たる (期待 1): {e['old'][:50]}")
            spans.append((*hits[0].span(), n, e["new"]))
    parts, pos, prev = [head, sep], 0, None
    for start, end, n, new in sorted(spans):
        if start < pos:
            raise ValueError(f"§{prev} と §{n} の置換が重なる")
        parts.extend((body[pos:start], new))
        pos, prev = end, n
    return "".join(parts) + body[pos:]


def joint(draft: str, after: str, ledger: str) -> None:
    """選択全体で再計測する。差は読み直す箇所であり、採否を判定しない。"""
    import measure_trial as mt
    from measure_clause_clarity import body, sentences
    from moved_clauses import clauses, referenced_clauses
    from prepare_version_freeze import size

    def stats(text):
        lengths = [len(s.split()) for s in sentences(body(text))]
        return size(text)[0], sum(w > 45 for w in lengths), max(lengths, default=0)

    def refs(c, k):
        return referenced_clauses(c.get(k, ""), set(c))

    def items(c):
        # 置換が折り返しを消すので、字下げを使わず条内の参照も含めて比べる。
        return {k: re.findall(r"(?<!\S)\(([a-z])\)", v) for k, v in c.items()}

    a, b = clauses(draft), clauses(after)
    changed = [k for k in a.keys() | b.keys() if refs(a, k) != refs(b, k)]
    lost = mt.closed_basis_lost(draft, after, ledger)
    ids = sorted({s.split(":", 1)[0] for s in lost})
    print(f"語・45 語超の文・最長 {stats(draft)} → {stats(after)}")
    print(f"条数 {len(a)} → {len(b)}・条番号と順序の一致 {list(a) == list(b)}・参照先集合の変わる条 {sorted(changed)}")
    print(f"小項目記号 (参照含む) の並びの一致 {items(a) == items(b)}・§8.2 の文の一致 {'8.2' in a and a['8.2'] == b.get('8.2')}")
    print(f"504 {len(ids)} 行 / {len(lost)} 断片 {ids}" if basis_available(ledger) else "504 未照合（対象行なし）")
    print(f"(u) {new_mixed(draft, after)}・mutation の錨を失うもの {mt.mutation_anchors_lost(draft, after)}")
    u, g = marker_losses(draft, after)
    print(f"468u の目印を消すもの {u}・468d の gap の中身が消えるもの {g}")


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"measure-trial-book self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    import argparse
    from _lib_legal_holes import ledger_text, ledger_version
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--from", dest="lo", type=int)
    ap.add_argument("--to", dest="hi", type=int)
    ap.add_argument("--select", help="一緒に測る節 (例 262-264,267,275:2+5 —— 節:組で節の中の組だけ)・--from/--to との併用不可")
    ap.add_argument("--version", default=None, help="草案と台帳の版 (既定: 冊の名の ACD-N.M)")
    ap.add_argument("--draft", default=None, help="既定: LICENSES/ACD-<版>-DRAFT.txt")
    a = ap.parse_args(argv)
    if a.select is not None and (a.lo is not None or a.hi is not None):
        ap.error("--select と --from/--to は併用できません")
    named = re.search(r"ACD-(\d+\.\d+)-", Path(a.book).name)
    if a.version is None and named is None:
        # 冊の名に版が無い file (Codex の docs/architecture/acd-1.7-trials/*.md ほか) は AttributeError で落ちていた (2026-12-21・本文)
        ap.error(f"冊の名 {Path(a.book).name} に ACD-N.M- が無いので版が分からない —— --version 1.6 のように版を付ける")
    ver = a.version or named.group(1)
    draft = Path(a.draft or ROOT / f"LICENSES/ACD-{ver}-DRAFT.txt").read_text(encoding="utf-8")
    book = Path(a.book).read_text(encoding="utf-8")
    ledger = ledger_text(ROOT / "LICENSES", ver)
    checked = basis_available(ledger)
    source = ledger_version(ROOT / "LICENSES", ver)
    print(f"# 504 台帳の指定 {ver}・参照先 {source}" + ("" if checked else "・未照合（台帳または対象行なし）"))
    if a.select is not None:
        try:
            rows = selected(book, a.select)
            after = simultaneous(draft, rows)
            joint(draft, after, ledger)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        return 0
    lo, hi = a.lo or 0, a.hi if a.hi is not None else 10 ** 6
    rows = measure(book, draft, ledger, lo, hi)
    bad = 0
    for n, t, lost, mc, ml, dw, mk in rows:
        if mc is None:
            bad += 1
            print(f"§{n} {t}: {lost}")
            continue
        count = str(len(lost)) if checked else "未照合"
        s = f"§{n} {t}: 504 {count}" + (f" {[x[:70] for x in lost]}" if lost else "")
        s += f" | (u) {len(mc)}" + (f" {[(k, c[-60:]) for k, c in mc]}" if mc else "")
        s += f" | 錨 {len(ml)}" + (f" {[x[:60] for x in ml]}" if ml else "")
        s += f" | 468u {len(mk[0])}" + (f" {[x[:60] for x in mk[0]]}" if mk[0] else "")
        s += f" | 468d {len(mk[1])}" + (f" {[x[:60] for x in mk[1]]}" if mk[1] else "")
        s += f" | 語 {dw:+d}"
        print(s)
    summary = f"504 が 1 以上 {sum(1 for r in rows if r[3] is not None and r[2])}" if checked else "504 未照合"
    print(f"# {len(rows)} 節・当たらない {bad}・{summary}・(u) が 1 以上 {sum(1 for r in rows if r[3])}"
          f"・mutation の錨を消す {sum(1 for r in rows if r[4])} (採用の PR で Check 362 が赤 —— 同じ PR で錨を当て直す)"
          f"・468u / 468d の目印を消す {sum(1 for r in rows if r[6] and (r[6][0] or r[6][1]))} (採れば 468u / 468d が赤 —— 目印の付け替えは合議)")
    from prepare_version_freeze import size
    total, probs = measure_all(book, draft, lo, hi)
    w = size(draft)[0]
    print(f"# 全部の節をまとめて当てる: 語 {w} → {w + total} ({total:+d})・節ごとの差の和 {sum(r[5] for r in rows if r[5] is not None):+d}"
          + (f"・当たらない組 {len(probs)} (組どうしが重なる): {[p[:80] for p in probs]}" if probs else "・当たらない組 0"))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
