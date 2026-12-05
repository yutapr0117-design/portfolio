"""mutation の前提 (premise) の helper (2026-12-05・機械層)。mutation_samples_common の行の予算 (110) の内に置くため分けた。

probe は entry の \"premise\" を当てる前に呼び、(False, 理由) なら当てずに STALE と名指して止める (mutation_probe.py)。
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def no_section_numbered(number: str):
    r"""mutation の前提 (premise): LICENSES/*.md のどの見出しも節 <number> を持たない (Check 471 (e) の _allnum471 と同じ見出しの形)。

    「存在しない番号を足す」型の mutation は、試作の冊や記録の冊の節が伸びると、足した番号が実在の節へ解決して SURVIVED に見える
    (2026-12-05: 試作の冊に「## 42.」が増え、471 (e) の mutation の §42 が解決した)。probe は当てる前にこの前提を確かめ、崩れていれば
    STALE と名指して止める (黙って SURVIVED と数えない・統合の提案)。

    >>> import re
    >>> bool(re.match(_HEAD_RE, "## 42. T217 —— …")) and bool(re.match(_HEAD_RE, "### §9k. …"))
    True
    """
    def premise() -> tuple[bool, str]:
        for p in sorted((ROOT / "LICENSES").glob("*.md")):
            for line in p.read_text(encoding="utf-8").split("\n"):
                m = re.match(_HEAD_RE, line)
                if m and m.group(1) == number:
                    return False, f"{p.name} の見出しが節 {number} を持つ"
        return True, ""
    return premise


_HEAD_RE = r"^#{1,6}\s+\**\s*\u00a7?\s*([0-9]+(?:\.[0-9]+)*[a-z]{0,2}|[A-Z](?:\.[0-9]+)*[a-z]{0,2})[ .\uff0e\u3000]"
