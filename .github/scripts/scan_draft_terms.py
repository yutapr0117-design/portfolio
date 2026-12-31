#!/usr/bin/env python3
"""scan_draft_terms.py — 草案の条どうしの語の揺れを掃引する (読む候補を出す道具・2026-11-16・1c の依頼)。

**なぜ在るか**: §15.11・§15.12 (THIRD) は、同じものを 2 つの語で呼ぶ揺れと、ほぼ同じ列挙の 1 項だけの違いを人の目で見つけた。
T74〜T76 は、ある条が他の条の定義を借りる語 (names / reaches / binds / to the extent Section N) が、人・範囲・限度のどれを借りる
かの食い違いだった。どれも 1 か所ずつ直したが、草案全体を同じ型で掃引する道具が無かった。

**出すもの** (どれも読む候補で、欠陥の証拠ではない):
  (a) 3 項以上の列挙 ("x, y, and z" / "x, y, or z") のうち、別の条の列挙と項の 6 割以上が重なるのに一致しないもの。
  (b) 他の条を指す句 ("… Section 8 reaches" / "… that Sections 8.1 and 8.4 reach" / "the persons Section 2.8 names") を、
      指し先の条ごとにまとめ、言い方が 2 通り以上あるもの。
  (c) 定義を借りる語の一覧: 指し先の条ごとに、借りる動詞 (names = 人 / reaches・describes = 範囲 / to the extent = 限度 /
      binds = 拘束の相手) と、使っている条。同じ指し先から違う種類を借りていれば、人が読む。
  (d) 綴りの対の併用 (2026-11-16・T82 の "WILFUL" を読んで足した): wilful / willful・authorise / authorize など、
      登録した語形が両側に現れる候補。接頭辞だけが同じ別語や、両側に共通する語形は数えない。
      地域や正誤は判定しない。例えば program は英国の computing 文脈でも使われ、二つの形があっても誤りとは限らない。

**測っていないもの**: 揺れが効果の違いを生むか。語が違っても同じ働きのこともあり、同じ語でも働きが違うこともある。

使い方:
    python3 .github/scripts/scan_draft_terms.py                     # いまの草案
    python3 .github/scripts/scan_draft_terms.py LICENSES/ACD-1.3.txt   # ほかの本文
"""
from __future__ import annotations

import itertools
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from moved_clauses import clauses, working_draft  # noqa: E402
from moved_clauses import referenced_clauses  # noqa: E402

LIST = re.compile(r"(?<![\w'’])((?:[A-Za-z][\w\- ]{1,40}?, ){2,}(?:and|or) [A-Za-z][\w\- ]{1,40}?)(?=[,.;:)]| (?:of|in|to|for|by|that|which|are|is|and|or)\b)")
NUMBER = r"\d+(?:\.\d+)?(?:\([a-z]\))?(?![\w(]|\.\d)"
JOIN = r"(?:,\s*(?:and|or)?|and|or|to|through|[–—〜～・、/-])"
REFERENCE_PREFIX = r"(?:Sections?\s+|§{1,2}\s*)"
GROUP = NUMBER + r"(?:\s*" + JOIN + r"\s*(?:" + REFERENCE_PREFIX + r")?" + NUMBER + r")*"
REF = re.compile(r"\b((?:[A-Za-z][\w\-]* ){0,3}?(?:that |which |whom |those )?Sections? (" + GROUP + r") "
                 r"(names?|reach(?:es)?|describes?|binds?|covers?|governs?))\b")
EXTENT = re.compile(r"\b[Tt]o the (?:fullest )?extent (?:that )?(?:Sections? (" + GROUP + r")|the law permits|a jurisdiction)")
# 語形を列挙する。裸の語幹 + \w* では programme を両側に、analysis / laboratory / organism を片側に数えていた。
# 完全な辞書ではない。共通の programming / programmed、名詞にもなる practice / practices / analyses は候補から外す。
SPELL = (
    ("wilful", "willful", "wilful wilfully wilfulness", "willful willfully willfulness"),
    ("authoris", "authoriz", "authorise authorises authorised authorising authorisation authorisations",
     "authorize authorizes authorized authorizing authorization authorizations"),
    ("organis", "organiz", "organise organises organised organising organisation organisations organiser organisers",
     "organize organizes organized organizing organization organizations organizer organizers"),
    ("recognis", "recogniz", "recognise recognises recognised recognising recognisable recognisably",
     "recognize recognizes recognized recognizing recognizable recognizably"),
    ("characteris", "characteriz", "characterise characterises characterised characterising characterisation characterisations",
     "characterize characterizes characterized characterizing characterization characterizations"),
    ("minimis", "minimiz", "minimise minimises minimised minimising minimisation minimisations",
     "minimize minimizes minimized minimizing minimization minimizations"),
    ("endeavour", "endeavor", "endeavour endeavours endeavoured endeavouring", "endeavor endeavors endeavored endeavoring"),
    ("favour", "favor", "favour favours favoured favouring favourable favourably favourite favourites favouritism",
     "favor favors favored favoring favorable favorably favorite favorites favoritism"),
    ("behaviour", "behavior", "behaviour behaviours behavioural behaviourally", "behavior behaviors behavioral behaviorally"),
    ("labour", "labor", "labour labours laboured labouring labourer labourers", "labor labors labored laboring laborer laborers"),
    ("judgement", "judgment", "judgement judgements", "judgment judgments"),
    ("defence", "defense", "defence defences defenceless defencelessness", "defense defenses defenseless defenselessness"),
    ("offence", "offense", "offence offences", "offense offenses"),
    ("practis", "practic", "practise practises practised practising", "practiced practicing"),
    ("programme", "program", "programme programmes", "program programs"),
    ("analys", "analyz", "analyse analysed analysing", "analyze analyzes analyzed analyzing"),
)
KIND = {"name": "人", "names": "人", "reach": "範囲", "reaches": "範囲", "describe": "範囲", "describes": "範囲",
        "bind": "拘束の相手", "binds": "拘束の相手", "cover": "範囲", "covers": "範囲", "govern": "範囲", "governs": "範囲"}


def items(lst: str) -> list[str]:
    parts = re.split(r", (?:and |or )?| (?:and|or) ", lst)
    return [re.sub(r"^(?:the|a|an|any|its|their|his|her) ", "", p.strip().lower()) for p in parts if p.strip()]


def spelling_pairs(text: str) -> list[tuple[str, str, int, int]]:
    """同じ語を両側に数えず、登録した二つの語形集合がともに現れる候補だけを返す。

    >>> spelling_pairs('The programme and programmes remain available.')
    []
    >>> spelling_pairs('The program and programs remain available.')
    []
    >>> spelling_pairs('The programme and program remain available.')
    [('programme', 'program', 1, 1)]
    >>> spelling_pairs('PROGRAMME programmes program PROGRAMS programming programmed programmer')
    [('programme', 'program', 2, 2)]
    >>> spelling_pairs('You may analyze this analysis and these analyses.')
    []
    >>> spelling_pairs('You may analyse or analyze the work.')
    [('analys', 'analyz', 1, 1)]
    >>> spelling_pairs('The organization studies organisms in the laboratory through labour.')
    []
    >>> spelling_pairs('We characterise these characteristics.')
    []
    >>> spelling_pairs('You may authorise authorised use.')
    []
    >>> spelling_pairs('You may authorise and authorize use.')
    [('authoris', 'authoriz', 1, 1)]
    >>> spelling_pairs('You may practise in this practice; the practices are documented.')
    []
    >>> spelling_pairs('They practised and practiced; practising and practicing continued.')
    [('practis', 'practic', 2, 2)]
    >>> spelling_pairs("'favour' is not 'favor'; labour's value is labor's value.")
    [('favour', 'favor', 1, 1), ('labour', 'labor', 1, 1)]
    >>> spelling_pairs('pre-programme program; authorise authorize_suffix authorize2')
    [('programme', 'program', 1, 1)]
    >>> spelling_pairs('')
    []
    >>> all(not set(left.split()) & set(right.split()) for _, _, left, right in SPELL)
    True
    """
    words = Counter(re.findall(r"\b[a-z]+\b", text.lower()))
    out = []
    for first, second, left, right in SPELL:
        a = sum(words[word] for word in left.split())
        b = sum(words[word] for word in right.split())
        if a and b:
            out.append((first, second, a, b))
    return out


def reference_targets(group: str, known: set[str], *, complete: bool = False) -> list[str]:
    """列を個々の指し先に戻す。complete は同一節内の範囲の欠番も照合対象にする。

    >>> reference_targets('8.1, 8.2, and 8.4', set())
    ['8.1', '8.2', '8.4']
    >>> reference_targets('8.1 to 8.4', {'8.1', '8.2', '8.3', '8.4'})
    ['8.1', '8.2', '8.3', '8.4']
    >>> reference_targets('8 to 10', set())
    ['10', '8', '9']
    >>> reference_targets('2.5(a) through 2.5(c)', set())
    ['2.5(a)', '2.5(b)', '2.5(c)']
    >>> reference_targets('5.2 to 5.4', {'5.2', '5.4'}, complete=True)
    ['5.2', '5.3', '5.4']
    >>> reference_targets('5.2・§5.3、5.4', set())
    ['5.2', '5.3', '5.4']
    >>> reference_targets('5.2〜5.4', {'5.2', '5.3', '5.4'})
    ['5.2', '5.3', '5.4']
    >>> reference_targets('8.4 to 8.1', set())
    Traceback (most recent call last):
        ...
    ValueError: 範囲を一意に展開できない: 8.4 to 8.1
    """
    if not re.fullmatch(GROUP, group, re.I):
        raise ValueError(f'条の参照を一意に読めない: {group}')
    tokens = list(re.finditer(NUMBER, group, re.I))
    out = {m.group().lower() for m in tokens}
    for first, last in zip(tokens, tokens[1:]):
        gap = group[first.end():last.start()]
        if not re.search(r'\b(?:to|through)\b|[–—〜～-]', gap, re.I):
            continue
        a = re.fullmatch(r'(\d+(?:\.\d+)?)(?:\(([a-z])\))?', first.group().lower())
        b = re.fullmatch(r'(\d+(?:\.\d+)?)(?:\(([a-z])\))?', last.group().lower())
        lo, hi = tuple(map(int, a[1].split('.'))), tuple(map(int, b[1].split('.')))
        if lo == hi and a[2] and b[2] and a[2] <= b[2]:
            out.update(f'{a[1]}({chr(c)})' for c in range(ord(a[2]), ord(b[2]) + 1))
        elif not a[2] and not b[2] and len(lo) == len(hi) and lo <= hi:
            if len(lo) == 1:
                out.update(str(n) for n in range(lo[0], hi[0] + 1))
            elif complete and lo[0] == hi[0]:
                out.update(f'{lo[0]}.{n}' for n in range(lo[1], hi[1] + 1))
            else:
                out.update(referenced_clauses(f'Sections {a[1]} to {b[1]}', known))
        else:
            raise ValueError(f'範囲を一意に展開できない: {first.group()} to {last.group()}')
    return sorted(out)


def references(cl: dict[str, str]):
    """限度句を前置しても、条を指す場合は借用元を記録する。

    >>> references({'3.1': 'To the extent that Section 2.5 permits, act.'})['2.5']
    [('3.1', 'To the extent that Section 2.5', '限度')]
    >>> dict(references({'3.1': 'To the extent the law permits, act.'}))
    {}
    """
    refs = defaultdict(list)
    for k, v in cl.items():
        for m in REF.finditer(v):
            for target in reference_targets(m.group(2), set(cl)):
                refs[target].append((k, m.group(1), KIND[m.group(3)]))
        for m in EXTENT.finditer(v):
            if m.group(1):
                for target in reference_targets(m.group(1), set(cl)):
                    refs[target].append((k, m.group(0), '限度'))
    return refs


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if argv == ["--self-test-spelling"]:
        import doctest
        result = doctest.testmod()
        print(f"self-test: {result.attempted - result.failed} passed; {result.failed} failed")
        return 1 if result.failed else 0
    if len(argv) > 1:
        print("ERROR: 本文は 1 つだけ指定する", file=sys.stderr)
        return 2
    try:
        path = Path(argv[0]) if argv else working_draft()
        cl = clauses(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"ERROR: 草案の掃引を開始できない: {exc}", file=sys.stderr)
        return 2
    try:
        refs = references(cl)
    except ValueError as exc:
        print(f'STOP: {exc}', file=sys.stderr)
        return 2
    lists = [(k, m.group(1), items(m.group(1))) for k, v in cl.items() for m in LIST.finditer(v)]
    lists = [x for x in lists if len(x[2]) >= 3]
    print(f"# {path.name}: 条 {len(cl)}・3 項以上の列挙 {len(lists)}")
    print("\n## (a) ほぼ同じ列挙の 1 項以上の違い（項の 6 割以上が重なり、一致しない）")
    seen = set()
    for (k1, s1, a), (k2, s2, b) in itertools.combinations(lists, 2):
        sa, sb = set(a), set(b)
        if sa == sb or k1 == k2:
            continue
        j = len(sa & sb) / len(sa | sb)
        key = (frozenset(sa), frozenset(sb))
        if j >= 0.6 and key not in seen:
            seen.add(key)
            print(f"- §{k1} 「{s1}」 / §{k2} 「{s2}」 —— 片方だけ: {sorted(sa ^ sb)}")
    print("\n## (b) 同じ指し先を指す句の言い方が 2 通り以上")
    for tgt, rs in sorted(refs.items()):
        phr = sorted({re.sub(r"^(?:(?:and|or|the|a|any|every|against|under|of|in|to|for|by|bind|You) )+", "", p, flags=re.I) for _k, p, _w in rs})
        if len(phr) >= 2:
            print(f"- Section {tgt}: " + " / ".join(f"「{p}」" for p in phr) + f"（{', '.join(sorted({'§' + k for k, _p, _w in rs}))}）")
    print("\n## (c) 定義を借りる語 —— 指し先ごとに、借りる種類（人・範囲・限度・拘束の相手）")
    for tgt, rs in sorted(refs.items()):
        kinds = sorted({w for _k, _p, w in rs})
        mark = "⚠" if len(kinds) >= 2 else "・"
        print(f"{mark} Section {tgt}: {', '.join(kinds)} —— " + "; ".join(f"§{k} 「{p}」" for k, p, _w in rs)[:300])
    print("\n## (d) 綴りの対の併用（読む候補・数は登録語形の出現数）")
    mixed = spelling_pairs(" ".join(cl.values()))
    for uk, us, a, b in mixed:
        print(f"⚠ {uk}… {a} / {us}… {b}")
    if not mixed:
        print("・ 混在なし")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
