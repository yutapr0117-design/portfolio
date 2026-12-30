"""作業中の版の逐条リファレンス (ACD-<版>-CLAUSE-REFERENCE-DRAFT.md) が、CHANGELIST の主表で草案へ入れた試作に追い付いているか
(Check 468ag・ADVISORY・2026-12-10・統合の依頼)。

**なぜ在るか**: 1.6 の逐条の冊は「草案の条文を変える commit は、この表の行も直す」と言うのに、議題 97 で止まり、議題 100・101・102・
104・105・108 の変更が 1 行も入らないまま 6 議題のあいだ黙っていた (本文が見つけた)。主表の行 (「| §」で始まる) のうち
「草案へ入れた（…議題 N）」の行の第 1 列の T 番号が、逐条の冊のどこにも無いものを、議題ごとに名指す。
議題の番号だけで照らすと、逐条の冊が別の文脈で「議題 94」と書くだけで素通りした (議題 94・95 の T227〜T238 は 1 つも無かった)。
BLOCKING に上げるなら合議。
"""
from __future__ import annotations

import re

ADOPTED = re.compile(r"草案へ入れた（(?:[^）]*?・)?議題 (\d+(?:・\d+)*)）")


def adopted_trials(changelist: str) -> dict[str, list[str]]:
    r"""{議題: [T 番号]}: 主表の行のうち「草案へ入れた（[日付・]議題 N[・M]）」の行の第 1 列の T 番号 (議題 N・M は N へ寄せる)。

    >>> adopted_trials('| §2.3 末（T175） | a | b | +3 | 草案へ入れた（2026-12-04・議題 74）\n'
    ...                '| §10.4（T229・T234） | a | b | +2 | 草案へ入れた（議題 94・95） |\n'
    ...                '| 束 1（T9） | +55 | 草案へ入れた（議題 99） |')
    {'74': ['175'], '94': ['229', '234']}
    """
    out: dict[str, list[str]] = {}
    for line in changelist.splitlines():
        if not line.startswith("| §"):
            continue
        m = ADOPTED.search(line)
        if m:
            first = line.split(" | ")[0]
            out.setdefault(m.group(1).split("・")[0], []).extend(re.findall(r"\bT([0-9]+)\b", first))
    return out


def missing_trials(changelist: str, clause_reference: str) -> dict[str, list[str]]:
    r"""{議題: [逐条の冊のどこにも無い T 番号]} (無い T の在る議題だけ・番号の順)。

    >>> missing_trials('| §1.1（T301） | a | +1 | 草案へ入れた（議題 108）\n| §1.2（T2） | a | +1 | 草案へ入れた（議題 97）',
    ...                '| **1.2** | §1.2 | x | 1.6 で足した（T2・議題 97）。議題 108 の注 |')
    {'108': ['301']}
    >>> row = '| §1.2（T2・T1000） | a | +1 | 草案へ入れた（議題 97） |'
    >>> missing_trials(row, '（T2）')
    {'97': ['1000']}
    >>> missing_trials(row, '')
    {'97': ['2', '1000']}
    """
    named = set(re.findall(r"\bT([0-9]+)\b", clause_reference))
    out = {}
    for a, ts in adopted_trials(changelist).items():
        miss = sorted({t for t in ts if t not in named}, key=int)
        if miss:
            out[a] = miss
    return dict(sorted(out.items(), key=lambda x: int(x[0])))
