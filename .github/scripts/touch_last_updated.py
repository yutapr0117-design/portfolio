#!/usr/bin/env python3
r"""touch_last_updated.py — branch が書き換えた `LICENSES/*.md` の frontmatter の `last-updated:` を、今日の日付へ上げる (2026-12-18・機械層)。

**なぜ在るか**: Check 461b (ADVISORY) は、申告の `last-updated` と git の最終更新日が 14 日以上離れた冊を鳴らす。2026-12-18 には
`LICENSES/*.md` の 70 冊ほどが 2026-12-04 以前の日付を申告していて、それらを書き換える PR は、ほぼ必ず 461b を鳴らす。同じ日に
議題 130 の採用 (#9147) で 2 回、手で日付を上げた —— against-2 の 1 冊 (ドシエ) と、GATE・UNIQUE-READING・OSI-BOTTLENECKS・
README・SUBMISSION-MATERIALS-OBJECTIONS の 5 冊 (機械層)。冊を書き換えた人は、その冊の内容を見たので、日付を上げるのは
461b の意味 (「内容を最後に見直した日」) と合う。

**当てる冊**: base (既定は origin/main) との merge-base から HEAD までの差と、まだ commit していない差 (staged を含む) に出る
`LICENSES/*.md` (直下だけ —— 461b の範囲と同じ)。既定は、日付が今日より 14 日以上古い冊 (461b が鳴らす冊) だけを書き換える。
`--all` は今日より古い全部を書き換える。新しい日付 (未来の日付も) は触らない。既定を 14 日にしたのは、日付の行の差を増やさないため
(議題 130 の採用の途中の木で、書き換えた 16 冊のうち 15 冊が今日より古く、461b が鳴らしたのは 5 冊 —— 15 冊を上げると、並行の
PR どうしが日付の行で衝突しやすくなる)。
**触らない冊**: 書き換えていない冊は、古くても上げない (見ていない冊の日付を上げると、461b の意味を壊す)。

使い方:
    python3 .github/scripts/touch_last_updated.py            # 何を上げるかを出すだけ
    python3 .github/scripts/touch_last_updated.py --apply    # 書き換える (commit は自分で)
    python3 .github/scripts/touch_last_updated.py --all --apply   # 今日より古い全部
    python3 .github/scripts/touch_last_updated.py --base origin/main --date 2026-12-18 --apply
    python3 .github/scripts/touch_last_updated.py --self-test
日付の既定は UTC の今日 (2026-12-19 から —— 日付を書く規律 `date -u` と、461b が git の日付を UTC の日で取るのに揃えた。
それまでは手元の今日で、JST の 0〜9 時には UTC の明日を書いていた)。
"""
from __future__ import annotations

import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINE = re.compile(r"^(last-updated:[ \t]*)(\d{4}-\d{2}-\d{2})([ \t]*)$", re.M)


def bump(text: str, date: str, min_days: int = 1) -> tuple[str, str | None]:
    r"""最初の `last-updated: YYYY-MM-DD` の行を、date より min_days 日以上古ければ date へ上げる。(新しい本文, 元の日付 —— 上げなかったら None)。

    >>> bump("last-updated: 2026-12-05\n", "2026-12-18", 14)
    ('last-updated: 2026-12-05\n', None)
    >>> bump("last-updated: 2026-12-04\n", "2026-12-18", 14)[1]
    '2026-12-04'

    >>> bump("---\nfile: x\nlast-updated: 2026-12-04\n---\nbody last-updated: 2026-01-01\n", "2026-12-18")
    ('---\nfile: x\nlast-updated: 2026-12-18\n---\nbody last-updated: 2026-01-01\n', '2026-12-04')
    >>> bump("last-updated: 2026-12-19\n", "2026-12-18")
    ('last-updated: 2026-12-19\n', None)
    >>> bump("last-updated: 2026-12-18\n", "2026-12-18")[1] is None
    True
    >>> bump("no frontmatter\n", "2026-12-18")
    ('no frontmatter\n', None)
    """
    m = LINE.search(text)
    if not m or (dt.date.fromisoformat(date) - dt.date.fromisoformat(m.group(2))).days < min_days:
        return text, None
    return text[:m.start(2)] + date + text[m.end(2):], m.group(2)


def in_scope(path: str) -> bool:
    """461b と同じ範囲: LICENSES の直下の .md。

    >>> [p for p in ["LICENSES/A.md", "LICENSES/rounds/b.md", "docs/c.md", "LICENSES/ACD-1.6-DRAFT.txt"] if in_scope(p)]
    ['LICENSES/A.md']
    """
    parts = path.split("/")
    return len(parts) == 2 and parts[0] == "LICENSES" and parts[1].endswith(".md")


def touched(base: str) -> list[str]:
    def names(*args: str) -> list[str]:
        r = subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True, check=True)
        return r.stdout.split()
    mb = names("merge-base", base, "HEAD")[0]
    paths = set(names("diff", "--name-only", "--diff-filter=AM", f"{mb}..HEAD"))
    paths |= set(names("diff", "--name-only", "--diff-filter=AM", "HEAD"))
    return sorted(p for p in paths if in_scope(p) and (ROOT / p).exists())


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"touch-last-updated self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--date", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--all", action="store_true", help="今日より古い全部 (既定は 461b が鳴らす 14 日以上だけ)")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date):
        print(f"--date は YYYY-MM-DD: {a.date}", file=sys.stderr)
        return 2
    files = touched(a.base)
    done = 0
    for p in files:
        f = ROOT / p
        new, old = bump(f.read_text(encoding="utf-8"), a.date, 1 if a.all else 14)
        if old is None:
            continue
        done += 1
        print(f"{p}: {old} → {a.date}" + ("" if a.apply else " (--apply で書き換える)"))
        if a.apply:
            f.write_text(new, encoding="utf-8")
    print(f"# 書き換えた LICENSES/*.md {len(files)} 冊のうち、日付を上げる冊 {done}"
          + ("（今日より古い全部）" if a.all else "（14 日以上古い —— 461b が鳴らす冊）") + ("" if a.apply else "（未適用）"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
