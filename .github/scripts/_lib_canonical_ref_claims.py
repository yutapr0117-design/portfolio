"""Check 444m の枝: 冒頭の front matter の canonical-ref が、凍結版の本文へ付けた括弧の注で「いま適用している」と述べる版が、
実際に適用している版であること (2026-12-04・ドシエの指摘・機械層)。

**なぜ在るか**: 444m は本文の段落を読み、冒頭の front matter を読まない。1.5 を適用した後も、FAQ・FAQ-2・QUESTION-INDEX の
canonical-ref が「LICENSES/ACD-1.4.txt (このリポジトリが適用する確定版 …)」「(the licence applied here …)」のまま残った
(ドシエが全冊を走査して 3 冊・#7414 で直した)。確定の道具は版の文字列を置換するが、canonical-ref の注は「出す版」と「適用の版」が
分かれた日に向きが決まらないので、確定のたびに同じ取り残しが起きうる。

**照らす形**: LICENSES/*.md と docs/files/LICENSES/*.md の冒頭 (最初の --- から次の --- まで) の canonical-ref: の行で、
「ACD-x.y.txt (注)」の注が現在形の適用を述べ (このリポジトリが適用する・適用している・適用中・applied here・applies)、
日付 (YYYY-MM-DD) を持たないか現在の適用を明示するとき、x.y が適用している版と違えば古い。

**逆側**: 日付を持つ注は、現在の適用を明示する形だけ照らす。日付だけでは継続中か判定しない。
"""
from __future__ import annotations

import re
from pathlib import Path

_ENTRY = re.compile(r"ACD-(\d+\.\d+)\.txt\s*\(([^()]*)\)")
_CLAIM = re.compile(r"(?i)このリポジトリが適用する|適用している|適用中|applied here(?! from)|\bthis repository applies|\bwe apply\b")


_ONGOING = re.compile(r"(?i)(?<!not )\bcurrently applied here\b|現在(?:も)?適用中(?!だった|であった)")


def stale_claims(texts: dict[str, str], applied: str) -> list[str]:
    """{名: 本文} → 古い主張の「名: ACD-x.y.txt (注)」の一覧。applied は「ACD-1.5」の形。"""
    out = []
    for name, text in texts.items():
        if not text.startswith("---"):
            continue
        end = text.find("\n---", 3)
        head = text[:end if end > 0 else 0]
        for line in head.splitlines():
            if not line.startswith("canonical-ref:"):
                continue
            for m in _ENTRY.finditer(line):
                note = m.group(2)
                current = _ONGOING.search(note) or (_CLAIM.search(note) and not re.search(r"\d{4}-\d\d-\d\d", note))
                if current and f"ACD-{m.group(1)}" != applied:
                    out.append(f"{name}: ACD-{m.group(1)}.txt ({note[:60]})")
    return out


def files(root: Path) -> dict[str, str]:
    paths = sorted((root / "LICENSES").glob("*.md")) + sorted((root / "docs" / "files" / "LICENSES").glob("*.md"))
    return {str(p.relative_to(root)): p.read_text(encoding="utf-8", errors="replace") for p in paths}


def selftest_errors() -> list[str]:
    fm = "---\nfile: x\ncanonical-ref: LICENSES/ACD-{v}.txt ({note}) / LICENSES/README.md (index)\n---\nbody ACD-1.4.txt (このリポジトリが適用する)\n"
    cases = [
        ("古い版の現在形の主張", fm.format(v="1.4", note="このリポジトリが適用する確定版"), ["x.md: ACD-1.4.txt"]),
        ("英語の現在形", fm.format(v="1.4", note="the licence applied here and prepared for submission"), ["x.md: ACD-1.4.txt"]),
        ("適用の版は通す", fm.format(v="1.5", note="このリポジトリが適用する確定版"), []),
        ("日付つきの経緯は通す", fm.format(v="1.4", note="applied here from 2026-11-23 to 2026-12-04"), []),
        # 日付の除外だけが外す形 (2026-12-04・確定の後の mutation の当て直しで、上の例は「applied here from」の除外で先に外れ、日付の除外を
        #   外す mutation が SURVIVED だった)
        ("日付つきの現在形の語も経緯として通す", fm.format(v="1.4", note="適用中だった版・2026-11-23〜2026-12-04"), []),
        ("現在も適用", fm.format(v="1.4", note="2026-11-23 から現在も適用中"), ["x.md: ACD-1.4.txt"]),
        ("継続の明記", fm.format(v="1.4", note="currently applied here since 2026-11-23"), ["x.md: ACD-1.4.txt"]),
        ("継続する現行版", fm.format(v="1.5", note="currently applied here since 2026-12-04"), []),
        ("現在形の否定", fm.format(v="1.4", note="not currently applied here, 2026-11-23"), []),
        ("出す版の注は通す", fm.format(v="1.4", note="出す版・答えはこの本文に当てる"), []),
        ("本文の段落は見ない", "---\nfile: x\n---\nACD-1.4.txt (このリポジトリが適用する)\n", []),
    ]
    errors = []
    for name, text, want in cases:
        got = stale_claims({"x.md": text}, "ACD-1.5")
        if [g.split(" (")[0] for g in got] != want:
            errors.append(f"{name}: 期待 {want} / 実際 {got}")
    return errors
