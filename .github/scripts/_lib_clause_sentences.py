"""_lib_clause_sentences.py — 草案と試作の差分を文の単位で読む分析 (measure_clause_overlap.py の --compare が使う)。

**なぜ切り出したか (2026-12-23・機械層)**: measure_clause_overlap.py が 935 / 950 行 (advisory・12 月に 17 commit) で、BLOCKING
(1,000・Check 365) まで 65 行だった。ここの 16 個 (関数 6・正規表現の定数 10) は `re` だけに依り、互いの外では measure_clause_overlap の
compare / sentences / it_subject と _lib_sentence_occurrences からしか使われない。本文は無改変で移した (各文と、その直前の注の行を
byte で同じに)。measure_clause_overlap は同じ名前で import し直すので、呼ぶ側の名前は変わらない。

- changed_sentences (と文の区切り _SENT): 変わった文の対
- pronoun_shift (_PRONOUN): 代名詞の先が変わりうる文
- dangling (_ANAPHORA・_SECREF): 先行詞を失った指示語
- coordination_gaps (_PAIR・_STOP): 並列の片側だけが変わった対
- universal_scope (_UNIVERSAL・_SECTIONS・_EXCEPT)・universal_mark (_ALL_PROVISIONS): 全条を指す語の範囲
"""
import re


# 先行詞を要する指示語。同じ条の中で、それより前に条番号 ("Section 5.3" / "Sections 5.3 and 12.4") が
# 無ければ宙に浮いている。2026-11-04、§2.8 の理由の文を外す私の試算版で末文の "those Sections" が
# 先行詞を失ったのを、25 が読んで見つけた (道具は見ていなかった)。
# 番号が続く形 ("claims that Sections 8.1 and 8.4 reach") は関係節であって指示語ではない (2026-11-06 に誤検出した)。
_ANAPHORA = re.compile(r"\b(those|these|that|such|the said) (Sections?|provisions?|clauses?|paragraphs?)\b(?! \d)", re.I)


_SECREF = re.compile(r"\bSections? \d+\.\d+")


def dangling(cl: dict[str, str]) -> list[tuple[str, str]]:
    out = []
    for k, v in cl.items():
        for m in _ANAPHORA.finditer(v):
            if not _SECREF.search(v[:m.start()]):
                out.append((k, v[max(0, m.start() - 40):m.end() + 20]))
    return out


# 先行詞が動きうる代名詞 (2026-11-12・portfolio-aa の依頼): T56 は E71 で直前の文を複数形にした結果、§8.6 の "them" の
#   先行詞が「許諾」と読める側へ動いた型だった。文そのものが変わったか、直前の文が変わった文の代名詞を挙げる。
#   先行詞を決めるのは読む人で、道具は読む場所を絞るだけ (It の形式主語なども出る)
# 時の指示語も同じ扱い (2026-12-05・議題 90 の T213 の *no later than that time*): 先行詞は前の文の時の句で、文をまたいで割れうる
#   (統合は明示の形 *the time Section 10.2 states* を勧めた)。1.6 草案には 0 回で、いまは何も増やさない
_PRONOUN = re.compile(r"\b(they|them|their|theirs|it|its|those|these|such|then|thereafter|thereupon|"
                      r"that (?:time|date|day|moment|period|point))\b", re.I)


_SENT = re.compile(r"(?<=[.;:])\s+(?=[A-Z(])")


def changed_sentences(cb: dict[str, str], ca: dict[str, str]) -> list[tuple[str, str]]:
    """(条, 文)。順序つき照合で旧版に対応しない出現 (新設・変更・移動の候補)。"""
    from _lib_sentence_occurrences import sentence_alignment
    out = []
    for c in ca:
        if cb.get(c) == ca[c]:
            continue
        _, sa, paired = sentence_alignment(cb.get(c, ""), ca[c], _SENT)
        out += [(c, sent) for j, sent in enumerate(sa) if j not in paired]
    return out


def pronoun_shift(cb: dict[str, str], ca: dict[str, str]) -> list[tuple[str, str, str, str]]:
    """(条, 代名詞, 文の抜粋, 理由)。同文の出現増・移動も再読の候補に含める。"""
    from _lib_sentence_occurrences import sentence_alignment
    out = []
    for c in ca:
        if cb.get(c) == ca[c]:
            continue
        sb, sa, paired = sentence_alignment(cb.get(c, ""), ca[c], _SENT)
        for j, sent in enumerate(sa):
            if j not in paired:
                why = "文が変わった" if sent not in sb else "文の出現が増えた・移動した"
            else:
                i = paired[j]
                prev_b, prev_a = (sb[i - 1] if i else None), (sa[j - 1] if j else None)
                if prev_b == prev_a:
                    continue
                why = "直前の文が変わった"
            for m in _PRONOUN.finditer(sent):
                out.append((c, m.group(0), sent[max(0, m.start() - 50):m.end() + 30], why))
    return out


# 冠詞を両方に持つ対だけを見る ("the covenant and the consent" / "neither the covenant nor the consent")。冠詞の無い
#   並び ("the scale of use, and the number of users") は偶然の隣り合わせで、1.3 → 1.4 草案で 23 件の誤検知を出した
_PAIR = re.compile(r"\bthe ([a-z]+) (?:and|or|nor) the ([a-z]+)\b")


_STOP = {"the", "a", "an", "any", "this", "that", "of", "to", "in", "or", "and", "nor", "by", "for", "is", "it", "its"}


def coordination_gaps(cb: dict, ca: dict) -> list[tuple[str, str, str, str]]:
    """試作が「A」を「A and B」/「neither A nor B」へ増やしたとき、本文の他の場所に A だけが残る文 (そろえ残し)。

    2026-11-15、T67 は §12.2 に consent を足し §12.4 / §12.5 を "the covenant and the consent" に揃えたが、§12.3 の
    "The covenant in Section 12.2 is limited to the Work" と §2.4 の列挙 "grant, permission, and covenant" が残った
    (9b と 30 が人の目で見つけた)。語を 1 か所だけ揃えると、揃えていない場所との対比が「B は含まれない」と読ませる。
    候補は 2 種: (i) A と、B を足した条への参照 ("Section 12.2") を同じ文に持ち B を持たない文、(ii) A を含む 3 つ以上の
    列挙 ("x, y, and A") で B を持たない文。どちらも読む候補であって欠陥の証拠ではない。
    返り値: [(条, A, B, 文の抜粋)]
    """
    new_pairs = set()
    for k in ca:
        if ca[k] == cb.get(k):
            continue
        for m in _PAIR.finditer(ca[k].lower()):
            a, b = m.group(1), m.group(2)
            if a in _STOP or b in _STOP or a == b:
                continue
            before = cb.get(k, "").lower()
            if re.search(rf"\b{a}\b", before) and not re.search(rf"\b{a}\b (?:and|or|nor) (?:the |any )?{b}\b", before):
                new_pairs.add((a, b, k))
    out = []
    changed = [k for k in ca if ca[k] != cb.get(k)]
    for a, b in sorted({(a, b) for a, b, _k in new_pairs}):
        # 試作で変わった条のどれかを参照する文 (B は §12.2 に動詞で入り、対の形は §12.4 / §12.5 に在った)
        ref = re.compile(r"\bsections? (?:[\d.]+(?:, | and | or ))*(?:" + "|".join(re.escape(c) for c in changed) + r")\b")
        for k, text in ca.items():
            for s in re.split(r"(?<=[.;:])\s+(?=[A-Z(])", text):
                sl = s.lower()
                if not re.search(rf"\b{a}s?\b", sl) or re.search(rf"\b{b[:-1] if b.endswith('s') else b}", sl):
                    continue
                listed = re.search(rf"(?:\b[a-z]+, ){{2,}}(?:and |or )?{a}s?\b|\b{a}s?, (?:[a-z]+, )+(?:and |or )?[a-z]+\b", sl)
                if (ref.search(sl) and not re.search(rf"\b{a}\b (?:and|or|nor) (?:the |any )?{b}", sl)) or listed:
                    item = (k, a, b, " ".join(s.split())[:140])
                    if item not in out:
                        out.append(item)
    return out


_UNIVERSAL = re.compile(r"\b(?:every|each|any|all|no)(?: other)? (?:provision|section)s?\b(?: of this dedication)?|\bnothing in this dedication\b", re.I)


_SECTIONS = re.compile(r"\bSections? (\d+(?:\.\d+)?(?:(?:, (?:and |or )?| and | or | to )\d+(?:\.\d+)?)*)")


_EXCEPT = re.compile(r"\b(?:other than|save that|except|excluding|apart from)\b", re.I)


def universal_scope(cb: dict[str, str], ca: dict[str, str]) -> list[tuple[str, str, list[str], bool, str]]:
    """変わった文に新しく入った全称の句 ("every other provision" / "nothing in this Dedication" …) と、同じ条が名指す条。

    2026-11-15、T70 は §5.3 末文の列挙 "Sections 3, 4, 8.1, and 8.4 operate in their favour independently of this
    Section" を "Every other provision of this Dedication operates …" へ一般化した。"other" が外すのは §5.3 自身だけで、
    §5.3 が縛る約束 (§5.1・§5.2・§8.6) も「他の条」に入り、「この条と独立に働く」と読めた (50 の反例・ab54c5a5 で
    "other than those covenants" へ直した)。全称は同じ条が限定している条も呑むので、同じ条が名指す条を並べて人が読む。
    返り値: [(条, 全称の句, 同じ条が名指す条, 除外の句が同じ文に在るか, 文の抜粋)]

    >>> once = {"5.3": "Every provision applies."}
    >>> twice = {"5.3": "Every provision applies. Every provision binds the recipient."}
    >>> [v[1] for v in universal_scope(once, twice)]
    ['Every provision']
    >>> universal_scope(once, {"5.3": "Every provision still applies."})
    []
    >>> universal_scope(twice, once)
    []
    """
    from collections import Counter
    from _lib_sentence_occurrences import sentence_alignment
    out = []
    for k, text in ca.items():
        if cb.get(k) == text:
            continue
        old, new, pairs = sentence_alignment(cb.get(k, ""), text, _SENT)
        paired_old = set(pairs.values())
        # 対応する不変文が既に使った全称を、別の新設文の相殺に回さない。
        unused = Counter(m.group(0).lower() for i, sent in enumerate(old) if i not in paired_old
                         for m in _UNIVERSAL.finditer(sent))
        for j, s in enumerate(new):
            if j in pairs:
                continue
            for m in _UNIVERSAL.finditer(s):
                key = m.group(0).lower()
                if unused[key]:
                    unused[key] -= 1
                    continue
                # 追加出現の位置を残す。
                named = sorted({x for g in _SECTIONS.findall(" ".join(ca[k].split()))
                                for x in re.findall(r"\d+(?:\.\d+)?", g)} - {k},
                               key=lambda c: tuple(int(x) for x in c.split(".")))
                out.append((k, m.group(0), named, bool(_EXCEPT.search(s)), s[max(0, m.start() - 40):m.end() + 60]))
    return out


_ALL_PROVISIONS = re.compile(r"\b(?:every|each|all)(?: other)? (?:provision|section)s?\b", re.I)


def universal_mark(w: str, named: list[str], exc: bool) -> tuple[str, str]:
    """全称の句の印。⚠ は肯定の全称 (every / each / all) が
    "provision" / "Section" という**型を問わない名詞**を量化する —— 除外の句があっても、免責 (§13)・責任の制限 (§14)・
    文書の規律 (§16.4) まで入る (1c の提案・2026-11-15。T70 の 3 つ目の形 "Every provision … other than those
    covenants operates in their favour" は除外の句を持ったまま §13・§14・§16.4 を「受領者のために働く」と述べ、30 の反例で
    退けた・#3196)。除外の句が無く同じ条が名指す条があれば、それも入ることを添える (T70 の 2 つ目の形)。否定の全称
    ("Nothing in this Dedication …"・"any other Section" が "Nothing" の下にある形) は「減らさない」「求めない」を
    述べるので「・」。1.0〜1.3 と 2026-11-15 の草案に ⚠ の形は 0 件。"""
    if _ALL_PROVISIONS.fullmatch(w.split(" of this")[0].strip()):
        return "⚠", "全条を量化 —— 免責・責任の制限・文書の規律も含む" + ("" if exc else "・同じ条が名指す条も入る" if named else "")
    # (a) は肯定の全称だけに当てる: 草案の 121 commit を照らすと、否定の下の any (§11.1 "Nothing in this Section reduces
    #   what any other Section … gives"・b9966b06) が (a) の唯一の ⚠ で、1c の見立てどおり無害だった
    return "・", ""
