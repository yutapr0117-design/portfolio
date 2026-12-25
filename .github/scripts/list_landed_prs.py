#!/usr/bin/env python3
"""list_landed_prs.py — 開いている PR のうち、中身が既に main に在るもの (= 閉じるだけ) を、file の blob で照らして出す (2026-12-25・機械層)。

なぜ在るか: 外の AI の個別の PR は、束の PR に commit を取り込んで main へ入れる。束が入っても元の PR は自動で閉じず、2026-12-25 には
開いている 1,092 本のうち約 940 本がそうだった。題や記号で「入った」と数えると、後から直した PR や、束が落とした PR (#17233・head の
branch が消えていて外れた) を閉じてしまう。だから、PR の差の file を 1 つずつ、いまの main の blob と比べる。

    python3 .github/scripts/list_landed_prs.py --heads codex/ acd17/             # 頭が一致する branch の PR を仕分けて数を出す
    python3 .github/scripts/list_landed_prs.py --heads codex/ --out close.txt     # 「閉じるだけ」の番号を 1 行 1 つで書く
    python3 .github/scripts/list_landed_prs.py --self-test

区分: 閉じるだけ (差の file が全部、main に同じ blob で在る)／字が違う (main に在るが blob が違う。直した後の PR か、main が動いた)／
まだ (main に無い file が在る)／head が無い (GitHub から head の ref が消えた。API で file を取って手で比べる)。
閉じない・コメントしない (番号を出すだけ)。閉じるのは 1 つの session が 15 秒の間隔で行う (GitHub の二次制限はアカウント単位)。
限り: 「閉じるだけ」は中身が在ることで、PR の本文の Closes が指す issue が閉じたことではない。
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = "yutapr0117-design/portfolio"
NONE = "0" * 40


def changed(raw: str) -> list[tuple[str, str]]:
    r"""`git diff --raw --no-abbrev -z --no-renames` の出力 → [(path, 差の後の blob)]。

    >>> changed(f":000000 100644 {NONE} {'a' * 40} A\0docs/日本.md\0:100644 000000 {'b' * 40} {NONE} D\0old.md\0") == [("docs/日本.md", "a" * 40), ("old.md", NONE)]
    True
    >>> changed("")
    []
    """
    f = raw.split("\0")
    return [(f[i + 1], f[i].split()[3]) for i in range(0, len(f) - 1, 2)]


def state(files: list[tuple[str, str]], main: dict[str, str]) -> str:
    """1 本の PR の区分。消す差は、main にその path が無ければ入っている。

    >>> M = {"a.md": "1", "b.md": "2"}
    >>> [state(f, M) for f in ([("a.md", "1"), ("b.md", "2")], [("a.md", "9")], [("a.md", "1"), ("c.md", "3")], [("gone.md", NONE)], [("a.md", NONE)], [])]
    ['閉じるだけ', '字が違う', 'まだ', '閉じるだけ', '字が違う', '差が無い']
    """
    if not files:
        return "差が無い"
    if all(main.get(p, NONE) == b for p, b in files):
        return "閉じるだけ"
    return "まだ" if any(p not in main and b != NONE for p, b in files) else "字が違う"


def git(*a: str) -> str:
    return subprocess.run(["git", "-c", "maintenance.auto=false", "-c", "gc.auto=0", *a], cwd=ROOT, capture_output=True, check=True).stdout.decode()


def open_heads(heads: list[str]) -> list[tuple[int, str]]:
    """開いている PR の (番号, branch)。REST で全頁を取る (gh pr list は既定の件数で切れる)。"""
    out = subprocess.run(["gh", "api", "--paginate", f"repos/{REPO}/pulls?state=open&per_page=100", "--jq", '.[]|"\\(.number)\\t\\(.head.ref)"'],
                         capture_output=True, text=True, check=True).stdout
    rows = [(int(n), h) for n, _, h in (ln.partition("\t") for ln in out.splitlines())]
    return [(n, h) for n, h in rows if h.startswith(tuple(heads))]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--heads", nargs="+", metavar="PREFIX", help="branch の名の頭 (例 codex/ acd17/)")
    ap.add_argument("--out", type=Path, help="「閉じるだけ」の番号を書く file")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        import doctest
        r = doctest.testmod()
        print(f"list-landed-prs self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if not a.heads:
        ap.error("--heads か --self-test が要る")
    from bundle_trial_prs import fetch_heads  # 200 本ずつ・消えた ref を外して続ける
    rows = open_heads(a.heads)
    gone = set(fetch_heads([n for n, _ in rows])) if rows else set()  # 返るのは head の ref が消えた番号
    git("fetch", "-q", "origin", "main")
    main_tree = {p: m.split()[2] for m, _, p in (e.partition("\t") for e in git("ls-tree", "-r", "-z", "origin/main").split("\0") if e)}
    groups: dict[str, list[int]] = {}
    for n, _ in rows:
        kind = "head が無い" if n in gone else state(
            changed(git("diff", "--raw", "--no-abbrev", "--no-renames", "-z", f"origin/main...refs/remotes/pr/{n}")), main_tree)
        groups.setdefault(kind, []).append(n)
    print(f"開いている {len(rows)} 本 (main {git('rev-parse', '--short=10', 'origin/main').strip()}): " + "・".join(f"{k} {len(v)}" for k, v in sorted(groups.items())))
    for k, v in sorted(groups.items()):
        if k != "閉じるだけ":
            print(f"  {k}: {' '.join(map(str, v[:40]))}{' …' if len(v) > 40 else ''}")
    if a.out:
        a.out.write_text("".join(f"{n}\n" for n in groups.get("閉じるだけ", [])), encoding="utf-8")
        print(f"書いた: {a.out} ({len(groups.get('閉じるだけ', []))} 本)")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main(sys.argv[1:]))
