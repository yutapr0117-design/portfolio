"""凍結した版の CHANGELIST の付録 (確定時点の草案ヘッダ・一覧の逐語のコードの塊) を読む (2026-12-04・機械層)。

確定の道具は、確定時点の草案の冒頭 (変更の一覧を含む) と 2 つ目以降の差の一覧を、ACD-<版>-CHANGELIST.md の「## 付録: 確定時点の …」の
節の ``` の塊へ逐語で写し、CHANGES-ACD-<版>.txt を pointer にする。凍結した一覧の逐語を引く文を照らす Check (470b) は、その塊を源に入れる。
"""
from __future__ import annotations

import re
from pathlib import Path


def appendix_blocks(licenses: Path) -> list[str]:
    """ACD-*-CHANGELIST*.md の「## 付録: 確定時点の …」の節の ``` の塊の中身。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "ACD-9.5-CHANGELIST.md").write_text("# x\\n\\n## 表\\n\\n```\\nnot this\\n```\\n\\n## 付録: 確定時点の草案ヘッダ（逐語）\\n\\nnote\\n\\n```\\nfrozen list item\\n```\\n", encoding="utf-8")
    >>> appendix_blocks(d)
    ['frozen list item']
    """
    out = []
    for p in sorted(licenses.glob("ACD-*-CHANGELIST*.md")):
        text = p.read_text(encoding="utf-8")
        for sec in re.split(r"^## ", text, flags=re.M)[1:]:
            if sec.startswith("付録: 確定時点の"):
                out += re.findall(r"^```\n(.*?)\n```", sec, re.M | re.S)
    return out


if __name__ == "__main__":
    import doctest
    import sys
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    _r = doctest.testmod()
    print(f"appendix doctest: {_r.attempted - _r.failed} passed / {_r.attempted}")
    sys.exit(1 if _r.failed or not _r.attempted else 0)
