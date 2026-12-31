#!/usr/bin/env python3
r"""compare_parallel_clauses.py — 同じ語の並び (列) を持つ条の組を見つけ、その並びの中の語の違いと、並びの直後に片方だけが持つ限りの句を出す
(ADVISORY の道具・2026-12-12・統合の依頼・6 回目の法域の読み)。

**なぜ在るか**: 6 回目の読みで、(1) 7.5 に在る T325 の *"to the extent that Section 5.6 states the Dedicator will not assert it"* が、同じ
列 (*a Covered Right, a Patent Claim that Section 2.5(b) reaches, … a right in material that Section 5.6 describes*) を持つ 7.2(b) に無い
(内部 L4)、(2) 議題 112 で LH-113 を *describes* → *reaches* に替えるとき、同じ定めを指す句を両方の条で揃えないと同じ文書に 2 つの語が
並ぶ (LH-25 の型)。どちらも「同じ列を持つ 2 つの条の片落ち」で、条の組ごとに語の並びを突き合わせれば出る。
**出すもの**: 共有の区域 (10 語以上の一致の塊から、3 語以上の一致が 30 語以内で続く限り延ばす) の中の語の違い (時制だけの違いは除く) と、
区域の直後に片方だけが限りの句 (to the extent / so far as / only / except / other than / unless / provided / in each case / as to) を
続ける形。意図した違いも出るので、判定は読む人がする。`--compare BEFORE AFTER` は、試作が新しく持ち込んだ違いだけを出す
(measure_trial が使う)。

使い方:
    python3 .github/scripts/compare_parallel_clauses.py [DRAFT]              # 草案の全部の組 (既定は作業中の草案)
    python3 .github/scripts/compare_parallel_clauses.py --compare BEFORE AFTER
    python3 .github/scripts/compare_parallel_clauses.py --self-test
"""
from __future__ import annotations

import difflib
import itertools
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

INFLECT = {frozenset(p) for p in (("rest", "rests"), ("rests", "rested"), ("rest", "rested"), ("is", "was"),
                                   ("applies", "applied"), ("is", "has been"))}
# *only subject to this Dedication* は 7.5 の約束の末 (限りの句ではない —— 2026-12-12 の議題 112 の予行で誤って 1 件出た)
LIMIT = re.compile(r"^,?\s*(?:to the extent|so far as|only\b(?! subject to this Dedication)|except|other than|unless|provided|in each case|as to)", re.I)


def _tok(s: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9()'.-]+|[,;:]", s)


def _regions(blocks, gap: int = 30, big: int = 10, small: int = 3):
    bl = [m for m in blocks if m.size >= small]
    i, out = 0, []
    while i < len(bl):
        if bl[i].size < big:
            i += 1
            continue
        a0, b0, a1, b1 = bl[i].a, bl[i].b, bl[i].a + bl[i].size, bl[i].b + bl[i].size
        j = i + 1
        while j < len(bl) and 0 <= bl[j].a - a1 <= gap and 0 <= bl[j].b - b1 <= gap:
            a1, b1 = bl[j].a + bl[j].size, bl[j].b + bl[j].size
            j += 1
        out.append((a0, a1, b0, b1))
        i = j
    return out


def asymmetries(flat: dict[str, str]) -> list[tuple[str, str, str, str]]:
    """[(条 A, 条 B, A の側, B の側)] —— 共有の区域の中の語の違いと、区域の直後の片方だけの限りの句。

    >>> tail = "assert any claim against a person who receives a copy of the Work."
    >>> asymmetries({"1.1": "shall " + tail, "1.2": "shall not " + tail})
    [('1.1', '1.2', '〔直前に否定なし〕', 'not')]
    >>> asymmetries({"1.1": "shall not " + tail, "1.2": "will not " + tail})
    []
    >>> f = {'7.2': 'binds any person to whom a Covered Right, a Patent Claim that Section 2.5(b) reaches, or a right in material that '
    ...             'Section 5.6 describes, is transferred.',
    ...      '7.5': 'covenants to transfer a Covered Right, a Patent Claim that Section 2.5(b) reaches, or a right in material that '
    ...             'Section 5.6 describes, to the extent that Section 5.6 states it, only subject to this Dedication.'}
    >>> [(a, b, x, y[:18]) for a, b, x, y in asymmetries(f)]
    [('7.2', '7.5', '〔区域の直後の限り〕', 'to the extent that')]
    >>> g = dict(f); g['7.5'] = g['7.5'].replace('Section 5.6 describes, to the extent that Section 5.6 states it, only', 'Section 5.6 reaches, only')
    >>> ('describes', 'reaches') in [(x, y) for a, b, x, y in asymmetries(g)]
    True
    """
    out = []
    for a, b in itertools.combinations(sorted(flat, key=lambda k: [int(x) for x in re.findall(r"\d+", k)]), 2):
        ta, tb = _tok(flat[a]), _tok(flat[b])
        sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
        for a0, a1, b0, b1 in _regions(sm.get_matching_blocks()):
            # A one-sided negation before a shared grant can reverse its scope.
            # Do not cross punctuation, infer synonyms or compare whole prefixes.
            left = ta[a0 - 1] if a0 else ""
            right = tb[b0 - 1] if b0 else ""
            neg = {"not", "never", "no"}
            if (left.lower() in neg) != (right.lower() in neg):
                out.append((a, b, left if left.lower() in neg else "〔直前に否定なし〕",
                             right if right.lower() in neg else "〔直前に否定なし〕"))
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta[a0:a1], tb[b0:b1], autojunk=False).get_opcodes():
                if op == "equal":
                    continue
                x, y = " ".join(ta[a0 + i1:a0 + i2]), " ".join(tb[b0 + j1:b0 + j2])
                if frozenset((x.lower(), y.lower())) in INFLECT:
                    continue
                out.append((a, b, x, y))
            # 区域の直後の 1 語だけが替わり、次の語 (読点ほか) でまた揃う形 (「… Section 5.6 describes,」/「… reaches,」) —— 同じ定めを
            #   指す句の語の揃い (議題 112 の LH-113)。区域は一致の塊で終わるので、替わった語は区域の外に在る
            if (a1 + 1 < len(ta) and b1 + 1 < len(tb) and ta[a1] != tb[b1] and ta[a1].isalpha() and tb[b1].isalpha()
                    and ta[a1 + 1] == tb[b1 + 1] and frozenset((ta[a1].lower(), tb[b1].lower())) not in INFLECT):
                out.append((a, b, ta[a1], tb[b1]))
            ca, cb = " ".join(ta[a1:a1 + 14]), " ".join(tb[b1:b1 + 14])
            if bool(LIMIT.match(ca)) != bool(LIMIT.match(cb)):
                out.append((a, b, ca if LIMIT.match(ca) else "〔区域の直後の限り〕", cb if LIMIT.match(cb) else "〔区域の直後の限り〕"))
    return out


def new_asymmetries(before: str, after: str) -> list[tuple[str, str, str, str]]:
    """試作の後の草案にだけ在る違い (前から在る意図した違いは除く)。"""
    from moved_clauses import clauses
    flat = lambda t: {k: " ".join(v.split()) for k, v in clauses(t).items()}
    old = set(asymmetries(flat(before)))
    return [x for x in asymmetries(flat(after)) if x not in old]


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod(sys.modules[__name__])
        print(f"compare-parallel-clauses self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    from moved_clauses import clauses, working_draft
    if argv[:1] == ["--compare"] and len(argv) == 3:
        rows = new_asymmetries(Path(argv[1]).read_text(encoding="utf-8"), Path(argv[2]).read_text(encoding="utf-8"))
        head = "# 試作が持ち込んだ、同じ列を持つ条の組の片落ち"
    else:
        path = Path(argv[0]) if argv else working_draft()
        rows = asymmetries({k: " ".join(v.split()) for k, v in clauses(path.read_text(encoding="utf-8")).items()})
        head = "# 同じ列を持つ条の組の片落ち (意図した違いも出る —— 読む人が判定)"
    print(f"{head}: {len(rows)}")
    for a, b, x, y in rows:
        print(f"- §{a} ⇄ §{b}: 「{x[:80]}」 / 「{y[:80]}」")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
