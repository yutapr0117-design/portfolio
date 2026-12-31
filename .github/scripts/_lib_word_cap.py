r"""語数の上限 (Check 498 (m)・議題 114・2026-12-13): 作業中の草案の語数が、その版の CHANGELIST の冊が持つ印
`<!-- WORD-CAP: ACD-<版> <語数> -->` の値を超えないこと。

**なぜ在るか**: オーナーの依頼 (2026-12-13・issue 8820)「語数に上限を決め、超える穴は errata で開示して、門を 1 回で確定させ 6b を回します」。
法域の読みのたびに語で閉じて、本文は 3,551 → 5,511 語に伸びた。上限を超える採用を RED にし、超える隙は errata の側へ回す。
材料は Claude Duet の #8821 (word_cap_problems)。機械層の条件 (議題 114 の票): 印の無い作業中の版は黙らず ADVISORY で名指す
(安全網の規律 (3)・BLOCKING にしないのは、次版を開いた日に全員の PR を止めないため)・数えは prepare_version_freeze.size() の 1 つ
(草案の冒頭の *This draft* と同じ)・試作の時点で余白が見える (measure_trial の行)。

    python3 .github/scripts/_lib_word_cap.py --self-test
"""
from __future__ import annotations

import re
import sys

WORD_CAP = re.compile(r"<!--\s*WORD-CAP:\s*(ACD-\d+\.\d+)\s+(\d+)\s*-->")


def cap(version: str, texts: list[str]) -> tuple[int | None, list[str]]:
    """(上限, 印の問題)。印が無ければ (None, [])。

    >>> cap("1.6", ["<!-- WORD-CAP: ACD-1.6 5644 -->"])
    (5644, [])
    >>> cap("1.6", ["x"])
    (None, [])
    >>> cap("1.6", ["<!-- WORD-CAP: ACD-1.5 5644 -->"])
    (None, ['WORD-CAP の印の版 ACD-1.5 が草案の版 ACD-1.6 と違う'])
    >>> cap("1.6", ["<!-- WORD-CAP: ACD-1.6 5644 -->", "<!-- WORD-CAP: ACD-1.6 5600 -->"])
    (None, ['WORD-CAP の値が 2 つ以上: [5600, 5644]'])
    """
    marks = [(v, int(n)) for body in texts for v, n in WORD_CAP.findall(body)]
    out = [f"WORD-CAP の印の版 {v} が草案の版 ACD-{version} と違う" for v, _ in marks if v != f"ACD-{version}"]
    caps = sorted({n for v, n in marks if v == f"ACD-{version}"})
    if len(caps) > 1:
        out.append(f"WORD-CAP の値が 2 つ以上: {caps}")
        return None, out
    return (caps[0] if caps else None), out


def problems(version: str, texts: list[str], words: int) -> tuple[list[str], int | None]:
    """(BLOCKING の問題, 上限)。上限を超えたら名指す。

    >>> problems("1.6", ["<!-- WORD-CAP: ACD-1.6 5644 -->"], 5644)
    ([], 5644)
    >>> problems("1.6", ["<!-- WORD-CAP: ACD-1.6 5644 -->"], 5645)[0][0][:41]
    '草案 ACD-1.6 は 5645 語で、語数の上限 5644 語を 1 語超える'
    """
    c, out = cap(version, texts)
    if c is not None and words > c:
        out.append(f"草案 ACD-{version} は {words} 語で、語数の上限 {c} 語を {words - c} 語超える"
                   "（上限に入らない隙は本文に足さず errata で開示する・議題 114）")
    return out, c


def margin_line(version: str, texts: list[str], before: int, after: int) -> str:
    """measure_trial の 1 行: 試作の後の語数と上限までの余白。

    >>> margin_line("1.6", ["<!-- WORD-CAP: ACD-1.6 5644 -->"], 5511, 5608)
    '# 語数の上限 (498 (m)・議題 114): 5511 → 5608 語 / 上限 5644 —— 余白 36 語'
    >>> margin_line("1.6", ["<!-- WORD-CAP: ACD-1.6 5644 -->"], 5511, 5700)
    '# 語数の上限 (498 (m)・議題 114): 5511 → 5700 語 / 上限 5644 —— **56 語超える（採用すると 498 (m) が RED）**'
    >>> "確定できない" in margin_line("1.8", ["<!-- WORD-CAP: ACD-1.8 5644 -->", "<!-- WORD-CAP: ACD-1.7 5500 -->"], 5000, 5400)
    True
    >>> "2 つ以上" in margin_line("1.8", ["<!-- WORD-CAP: ACD-1.8 5644 -->", "<!-- WORD-CAP: ACD-1.8 5500 -->"], 5000, 5400)
    True
    >>> margin_line("1.6", [], 1, 2)
    '# 語数の上限 (498 (m)・議題 114): ACD-1.6 の CHANGELIST に WORD-CAP の印が無い'
    """
    c, errors = cap(version, texts)
    if errors:
        return f"# 語数の上限 (498 (m)・議題 114): ACD-{version} の上限を確定できない —— " + " / ".join(errors)
    if c is None:
        return f"# 語数の上限 (498 (m)・議題 114): ACD-{version} の CHANGELIST に WORD-CAP の印が無い"
    tail = f"余白 {c - after} 語" if after <= c else f"**{after - c} 語超える（採用すると 498 (m) が RED）**"
    return f"# 語数の上限 (498 (m)・議題 114): {before} → {after} 語 / 上限 {c} —— {tail}"


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        r = doctest.testmod(sys.modules[__name__])
        print(f"word-cap self-test: {r.attempted - r.failed} passed / {r.attempted}")
        sys.exit(1 if r.failed else 0)
    print(__doc__)
