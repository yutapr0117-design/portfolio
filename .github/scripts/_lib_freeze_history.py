#!/usr/bin/env python3
"""LICENSE の適用の履歴の段が引く「撤回できない」の条を、版ごとに凍結した本文から導く (2026-12-25・統合の注文・確定の道具が使う)。

履歴の段は「前の版が与えた物は与えたまま」と言い、その根拠の条を括弧で引く。確定の道具は、これを `(§2.2 of each)` に均していた。
1.4 までは §2.2 だが、1.5 からは §7.1 で、1.5 の §2.2 は許諾の条である。1.5 が履歴に入った 1.6 の確定の日 (2026-12-25) に偽になり、
統合が手で直した。手の字は道具の次の回で直らない (型に合わず、新しく履歴へ入る版が落ちる) ので、条は本文から読む。

  python3 .github/scripts/_lib_freeze_history.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LICENSES = Path(__file__).resolve().parents[2] / "LICENSES"
# 条の頭の文。1.0〜1.3「is irrevocable」・1.4〜1.6「is made irrevocably」・1.7 の試案の「irrevocably makes this Dedication」
HEAD = re.compile(r"(?m)^  (\d+\.\d+)\s+(?:This Dedication is (?:irrevocable|made irrevocably)\b|The\s+Dedicator\s+irrevocably\s+makes\s+this\s+Dedication\b)")
CITE = re.compile(r"(stays given away )\([^)]*\)")


def irrevocable_clause(text: str) -> str:
    """本文の「撤回できない」の条の番号。ちょうど 1 か所でなければ止まる (黙って前の番号を使わない)。

    >>> irrevocable_clause("  2.2  This Dedication is irrevocable. x\\n"), irrevocable_clause("  7.1  The Dedicator irrevocably makes this Dedication\\n")
    ('2.2', '7.1')
    >>> irrevocable_clause("  3.1  The Dedicator irrevocably surrenders all\\n")
    Traceback (most recent call last):
    ...
    SystemExit: ERROR: 「撤回できない」の条が 0 か所 (ちょうど 1 か所のはず)。文を読んで _lib_freeze_history.HEAD を直す
    """
    found = HEAD.findall(text)
    if len(found) != 1:
        raise SystemExit(f"ERROR: 「撤回できない」の条が {len(found)} か所 (ちょうど 1 か所のはず)。文を読んで _lib_freeze_history.HEAD を直す")
    return found[0]


def cite_each(clause_of: dict[str, str]) -> str:
    """版 → 条 を、条ごとにまとめた句にする (版の古い順)。

    >>> cite_each({"1.5": "7.1", "1.0": "2.2", "1.4": "2.2", "1.3": "2.2"})
    '(§2.2 of ACD-1.0, ACD-1.3 and ACD-1.4; §7.1 of ACD-1.5)'
    """
    groups: dict[str, list[str]] = {}
    for v in sorted(clause_of, key=lambda x: [int(p) for p in x.split(".")]):
        groups.setdefault(clause_of[v], []).append(f"ACD-{v}")
    join = lambda ids: ids[0] if len(ids) == 1 else f"{', '.join(ids[:-1])} and {ids[-1]}"
    return "(" + "; ".join(f"§{c} of {join(ids)}" for c, ids in groups.items()) + ")"


def recite(history: str, licenses: Path = LICENSES) -> str:
    """履歴の段 (1 行に均した字) の括弧を、段が名指す版の本文から組み直す。段の字のほかの所は変えない。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> for v, c in (("1.4", "2.2"), ("1.5", "7.1"), ("1.6", "7.1")): _ = (d / f"ACD-{v}.txt").write_text(f"  {c}  This Dedication is made irrevocably. x\\n")
    >>> recite("Until D this repository applied ACD-1.6, and until C ACD-1.5, and until B ACD-1.4 (LICENSES/ACD-1.4.txt). Everything those versions gave away "
    ...        "stays given away (§2.2 of ACD-1.4; §7.1 of ACD-1.5), and that stays true. ACD-1.7 corrects defects.", d)[-121:]
    'gave away stays given away (§2.2 of ACD-1.4; §7.1 of ACD-1.5 and ACD-1.6), and that stays true. ACD-1.7 corrects defects.'
    >>> recite("Everything stays given away.", d)
    Traceback (most recent call last):
    ...
    SystemExit: ERROR: 履歴の段に「stays given away (…)」が 0 か所 (ちょうど 1 か所のはず)。文を読んで手で直す
    """
    if len(CITE.findall(history)) != 1:
        raise SystemExit(f"ERROR: 履歴の段に「stays given away (…)」が {len(CITE.findall(history))} か所 (ちょうど 1 か所のはず)。文を読んで手で直す")
    past = history.split("Everything", 1)[0]
    versions = sorted(set(re.findall(r"\bACD-(\d+\.\d+)(?!\.\d|\.txt)\b", past)))
    clause_of = {v: irrevocable_clause((licenses / f"ACD-{v}.txt").read_text(encoding="utf-8")) for v in versions}
    return CITE.sub(lambda m: m[1] + cite_each(clause_of), history)


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"freeze-history self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    sys.exit(__doc__)
