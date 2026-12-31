"""Check 471l の行への link の照らしの部品 (checks_license_references.py から分けた・2026-12-09・機械層)。

**なぜ分けたか**: 471l の直し (#8305) で checks_license_references.py が 654 行になり Check 52 の advisory (650) を越えた。
予算を上げて黙らせず (CLAUDE.md §7 の教訓 (8))、純粋な部品 (行の範囲・引用の鍵・直前の引用の取り出しと、その正負対照) をここへ移した。
byte で同じ関数を移しただけで、Check の判定は変わらない。
"""
from __future__ import annotations

import re


def _line_span471l(text, first, last):
    """実在する 1-based の行範囲と前後 1 行。終端改行は余分な行を作らない。"""
    lines = [line.removesuffix("\r") for line in text.split("\n")]
    if lines[-1] == "":
        lines.pop()
    if not 1 <= first <= last <= len(lines):
        return len(lines), None
    return len(lines), lines[max(0, first - 2):last + 1]


def _line_span_regressions471l():
    """最初・最後・空行・末尾改行・CRLF の正負対照を実際の範囲読取へ渡す。"""
    cases = [("one\ntwo\n", 0, 1, 2, None), ("one\ntwo\n", 1, 3, 2, None),
             ("one\ntwo\n", 3, 3, 2, None), ("one\ntwo\n", 2, 1, 2, None),
             ("", 1, 1, 0, None), ("one\ntwo\n", 1, 1, 2, ["one", "two"]),
             ("one\ntwo", 2, 2, 2, ["one", "two"]),
             ("one\n\n", 2, 2, 2, ["one", ""]),
             ("one\r\ntwo\r\n", 2, 2, 2, ["one", "two"]),
             ("one\ftwo\n", 2, 2, 1, None),
             ("one\u2028two\n", 2, 2, 1, None),
             ("one\ntwo\nthree\nfour\nfive\n", 3, 3, 5, ["two", "three", "four"])]
    return [f"行範囲対照 {i}" for i, (text, first, last, count, span) in enumerate(cases, 1)
            if _line_span471l(text, first, last) != (count, span)]


def _norm471l(text):
    """NFKC・空白の畳み込み・小文字。引用と写しの行の両側に同じ形で当てる。

    曲がった引用符 (’ ‘ “ ”) も素の形へ揃える (2026-12-27・採掘: OSI の FAQ の写しは *don’t*、我々の引用は *don't* で、
    行の正しい link が外れと出た)。

    >>> _norm471l("we don\u2019t  know") == _norm471l("we don't know")
    True
    """
    import unicodedata
    text = text.translate({0x2018: "'", 0x2019: "'", 0x201C: '"', 0x201D: '"'})
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text)).strip().lower()


def _join_span471l(span):
    """写しの行を繋いで 1 つの文にする。各行の頭の返信の引用の印 (`> `・`>> `) は外す (2026-12-21・採掘: rounds/ の返信が
    引いた足元の文は行ごとに `> ` を持ち、L60 *"…statements by the"* と L61 *"> Open Source Initiative"* を繋ぐと
    *"by the > open source"* になって、行の正しい link が外れと出た —— against.md:452 と review-readings-10.md:422)。"""
    return " ".join(re.sub(r"^\s*(?:>\s?)+", "", line) for line in span)


def _quote_key471l(quote):
    """引用の頭 40 字の鍵。引用の中の強調 (`**…**`) は我々が足した印で写しに無いので、比べる前に外す
    (2026-12-03: objection-map の Fontana 氏・Mulan の勧告の 2 件が、写しの行は正しいのに外れと出た)。"""
    return _norm471l(quote.replace("**", ""))[:40].rstrip(".…")


def _last_quote471l(line, link_start):
    """link の直前の引用 (*"…"*)。直前の引用が 12 字未満なら None (照らさない)。

    2026-12-09 (採掘): 初版は 12 字以上の引用だけを拾い、直前の短い引用 (against-2.md:135 の *"up front"*・8 字) を飛ばして、同じ行の
    前の別の人の長い引用をその link の写しに当て、偽の warning を出した。短い引用は鍵が弱いので照らさないが、前の引用へも戻らない。"""
    quotes = [q for q in re.finditer(r'\*"([^"]+)"\*', line) if q.end() <= link_start]
    if not quotes or len(quotes[-1].group(1)) < 12:
        return None
    # 引用の終わりからリンクのラベルの頭までが 300 字を越えれば、その引用はこのリンクのものでない (2026-12-10・統合の指摘):
    #   against-2.md:136 の [MPL-1.1 §3.4(a)](…#L20) はラベルが条の名で、約 700 字前の *"any right to compensation…"* を当てていた。
    #   main の 503 組で測ると 300 字を越える組は 2 件で、どちらもこの誤検出 (160〜300 字に正しい組が 1 件在るので 300 にした)
    # 引用と link の間に別の行 link が在れば、引用は先の link のもの (2026-12-25・review-readings-14.md:615 の *"the union of…"*([L33])・
    #   続く [定義](…#L37) に同じ引用を当てて外れと出た)。main の 2,101 組でこの形は 5 組・外れはその偽の 1 件だけだった
    if re.search(r"\]\([^)\s]+#L\d", line[quotes[-1].end():link_start]):
        return None
    label = line.rfind("[", 0, link_start)
    if (label if label >= 0 else link_start) - quotes[-1].end() > 300:
        return None
    return quotes[-1].group(1)


def _quote_key_regressions471l():
    """強調つきの引用が正しい行で一致し、別の行では一致しないことの正負対照。"""
    cases = [("The OSI **does not currently have a process for de-listing** licenses",
              "OSI approval. The OSI does not currently have a process for de-listing\nlicenses, and", True),
             ("as open culture licenses, are **not appropriate for OSI approval**",
              "the licenses, as       open culture licenses, are not appropriate", True),
             ("The OSI **does not currently have a process for de-listing** licenses",
              "form of encouragement of Michael Tiemann to promote the license", False),
             ("plain quote without emphasis here", "a plain quote without emphasis here", True)]
    # 返信の引用の印で折り返した行 (2026-12-21): 印を外せば当たり、印を外しても別の行では当たらない
    cases += [("Official statements by the Open Source Initiative are made",
               "> > Official statements by the\n> > Open Source Initiative are made only", True),
              ("Official statements by the Open Source Initiative are made",
               "> Official statements by the\n> board of directors", False),
              ("a > b is the rule here in plain text", "a > b is the rule here in plain text", True)]
    out = [f"引用の鍵の対照 {i}" for i, (quote, span, want) in enumerate(cases, 1)
           if (_quote_key471l(quote) in _norm471l(_join_span471l(span.split("\n")))) != want]
    # 直前の引用が短いなら前の長い引用へ戻らない (2026-12-09・against-2.md:135 の形)
    line = ('A: *"This AI-written correspondence was not reviewed"* ([x](a.txt#L26-L28)); B wants it *"up front"* '
            '([y](b.txt#L28-L28)).')
    if _last_quote471l(line, line.index("([y]")) is not None:
        out.append("直前の短い引用を飛ばして前の長い引用を当てた")
    if _last_quote471l(line, line.index("([x]")) != "This AI-written correspondence was not reviewed":
        out.append("直前の長い引用を拾わない")
    two = '*"the union of the acting entity"*([a](a.txt#L33-L33)) と数える ([定義](a.txt#L37-L37))'
    if _last_quote471l(two, two.index("](a.txt#L33")) is None or _last_quote471l(two, two.index("](a.txt#L37")) is not None:
        out.append("1 つの引用の後の 2 本目の link に、先の link の引用を当てた")
    far = 'A: *"any right to compensation, remuneration"* ' + "x" * 320 + " [MPL-1.1 §3.4(a)](b.txt#L20-L20)"
    if _last_quote471l(far, far.index("](b.txt")) is not None:
        out.append("300 字を越えて離れた引用をラベルが条の名のリンクに当てた")
    return out


def _direct_quotes471o(text):
    r"""単一の引用が rounds/ の行リンクのラベルになっている形だけを拾う。

    >>> link = '[*"**The** "same"\n> words again"*](rounds/a.txt#L3-L4)'
    >>> list(_direct_quotes471o('title\n' + link))
    [(2, 'rounds/a.txt', 3, 4, 'the "same" words again')]
    >>> list(_direct_quotes471o(link.replace('rounds/', 'https://example.org/rounds/')))
    []
    >>> list(_direct_quotes471o(link.replace('again', 'again"*, *"another quotation')))
    []
    >>> list(_direct_quotes471o('[*"short"*](rounds/a.txt#L1) [*"an omission … here"*](rounds/b.txt#L1)'))
    []
    """
    pattern = r'\[\*"([^\[\]]+?)"\*\]\((rounds/[^/\\)\s#]+\.txt)#L(\d+)(?:-L(\d+))?\)'
    for m in re.finditer(pattern, text):
        label, path, first, last = m.groups()
        if '"*' in label or '\n\n' in label:
            continue
        quote = _norm471l(_join_span471l(label.split("\n")).replace("**", "").replace(r"\*", "*"))
        if len(quote) >= 12 and "..." not in quote:
            yield text.count("\n", 0, m.start()) + 1, path, int(first), int(last or first), quote


def _direct_match471o(source, first, last, quote):
    r"""正規化済みの引用全体を指定行で探す。±1 行はずれの診断だけに使う。

    >>> source = '\r\n> An example with the same first forty characters\r\n> is permitted.\r\n'
    >>> q = 'an example with the same first forty characters is permitted.'
    >>> _direct_match471o(source, 2, 3, q)
    '一致'
    >>> _direct_match471o(source, 2, 2, q)
    '指定行外'
    >>> _direct_match471o(source, 1, 1, q.split(' is ')[0])
    '指定行外'
    >>> changed = q.replace('is permitted', 'is prohibited')
    >>> _quote_key471l(q) == _quote_key471l(changed)
    True
    >>> _direct_match471o(source, 2, 3, changed)
    '要確認'
    >>> _direct_match471o(source, 2, 4, q) is None
    True
    """
    if source is None:
        return None
    _, span = _line_span471l(source, first, last)
    if span is None:
        return None  # 範囲の不備は 471l が報告する
    start = 1 if first > 1 else 0
    if quote in _norm471l(_join_span471l(span[start:start + last - first + 1])):
        return "一致"
    return "指定行外" if quote in _norm471l(_join_span471l(span)) else "要確認"
