#!/usr/bin/env python3
"""file-size-budget.md §2 の「実測行数」列のうち、Check 424 が赤くする行だけを実測へ直す。

    npm run sync-sizes

この列は行が隣り合うので、別の file を直した PR どうしが git の上で衝突する (2026-11-06 に 1 日 3 回)。
`LICENSES/` の文書は 3 セッションが毎日書くので ±50 行の幅を許し、幅の中ではこの列に触らない。
上限の判定は Check 52 / 365 が実物の行数で行うので、この幅は上限を緩めない。
衝突したら main の表を取り直してから回す: `git checkout origin/main -- docs/architecture/file-size-budget.md`

2026-12-23: §2 の「予算（上限）」と「予算種別」の列も、§4 の BUDGET-DATA（Check 52 が読む唯一の値）から写す。表の予算の列は
誰も同期しておらず、`js/apps.js` は表が 650（2026-07-04 に表だけ締めた）・BUDGET-DATA が 1000 → 950（2026-08-23）で、表を読む人には
予算を超えて見え、Check 52 は黙っていた。照合は Check 424d が同じ `budget_data` で行う。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

if sys.version_info < (3, 10):
    sys.exit("sync_size_table.py requires Python 3.10+ (Check 104)")

ROOT = Path(__file__).resolve().parents[2]
TABLE = ROOT / "docs" / "architecture" / "file-size-budget.md"
ROW = re.compile(r"^(\|\s*`([^`]+)`\s*\|\s*)([\d,]+)(\s*\|)", re.M)


def allowed_drift(path: str) -> int:
    """表の値と実測の差として許す行数。Check 424 と共有する単一の定義。"""
    return 50 if path.startswith("LICENSES/") else 0


BUDGET_ROW = re.compile(r"^(\|\s*`([^`]+)`\s*\|\s*[\d,]+\s*\|\s*)([\d,]+|—|-)(\s*\|\s*`)([^`]+)(`)", re.M)


def budget_data(text: str) -> dict[str, tuple[str, str]]:
    r"""§4 の BUDGET-DATA の各行の (予算, 種別)。予算の無い行（`-`・`none`・`n/a`）は `—` にそろえる（表の書き方）。

    >>> budget_data("x\n<!-- BUDGET-DATA\n# 注\na.js | 650 | advisory\nb.md | - | protected\n\n-->\n")
    {'a.js': ('650', 'advisory'), 'b.md': ('—', 'protected')}
    """
    m = re.search(r"<!--\s*BUDGET-DATA(.*?)-->", text, re.DOTALL)
    out: dict[str, tuple[str, str]] = {}
    for raw in (m.group(1).strip().split("\n") if m else []):
        line = raw.strip()
        parts = [x.strip() for x in line.split("|")]
        if not line or line.startswith("#") or len(parts) < 3:
            continue
        out[parts[0]] = ("—" if parts[1] in ("-", "—", "none", "n/a", "") else parts[1].replace(",", ""), parts[2])
    return out


def table_budget_drift(text: str) -> list[tuple[str, tuple[str, str], tuple[str, str]]]:
    r"""§2 の表の (予算, 種別) が BUDGET-DATA と食い違う行: (path, 表, BUDGET-DATA)。表の `-` は `—` と同じに読む。

    >>> t = "| `a.js` | 600 | 650 | `advisory` | x |\n| `b.md` | 9 | - | `protected` | y |\n<!-- BUDGET-DATA\na.js | 950 | advisory\nb.md | - | protected\n-->"
    >>> table_budget_drift(t)
    [('a.js', ('650', 'advisory'), ('950', 'advisory'))]
    """
    data = budget_data(text)
    out = []
    for m in BUDGET_ROW.finditer(text.split("<!--")[0] if "<!-- BUDGET-DATA" in text else text):
        path, rec = m.group(2), ("—" if m.group(3) in ("—", "-") else m.group(3).replace(",", ""), m.group(5))
        if path in data and rec != data[path]:
            out.append((path, rec, data[path]))
    return out


def measured(path: Path) -> int:
    return len(path.read_text(encoding="utf-8", errors="replace").split("\n")) - 1


def main() -> int:
    def fix(m: re.Match) -> str:
        p = ROOT / m.group(2)
        if not p.exists():
            return m.group(0)
        rec, real = int(m.group(3).replace(",", "")), measured(p)
        if abs(rec - real) <= allowed_drift(m.group(2)):
            return m.group(0)
        print(f"{m.group(2)}: {rec} -> {real}")
        return f"{m.group(1)}{real}{m.group(4)}"

    src = ROW.sub(fix, TABLE.read_text(encoding="utf-8"))
    data = budget_data(src)

    def fix_budget(m: re.Match) -> str:
        if m.group(2) not in data:
            return m.group(0)
        limit, kind = data[m.group(2)]
        rec = ("—" if m.group(3) in ("—", "-") else m.group(3).replace(",", ""), m.group(5))
        if rec == (limit, kind):
            return m.group(0)
        print(f"{m.group(2)}: 予算 {m.group(3)} `{m.group(5)}` -> {limit} `{kind}` (BUDGET-DATA)")
        return f"{m.group(1)}{limit}{m.group(4)}{kind}{m.group(6)}"

    head, sep, tail = src.partition("<!-- BUDGET-DATA")
    TABLE.write_text(BUDGET_ROW.sub(fix_budget, head) + sep + tail, encoding="utf-8")
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'sync_size_table.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
