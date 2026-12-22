#!/usr/bin/env python3
r"""stale_version_quotes.py — 外向きの冊が「<旧い版> の語」として引いた斜体の引用のうち、新しい本文で語が変わったものを並べる
(2026-12-22・機械層 b4c023。本文 27cebe の repo の外の道具 `27-check-16-quotes-in-17.py` を repo へ移し、照合を 468a と同じにした)。

**なぜ在るか**: 議題 141 の組で 1.7 の語が変わると、外向きの冊 (FAQ・REVIEWERS・register など) が「1.6 草案の語」として引いた
引用のうち、1.7 で語が変わるものが 70 (54 行・18 冊) あった (本文の数え・2026-12-22)。出す版を 1.7 へ替える日に、その一覧が要る
(1.7 の語へ当て直すか、1.6 の歴史として残すか)。一覧を人の数えでなく道具の値にする。

**常設の ADVISORY にしない理由** (統合の案への機械層の判断・2026-12-22): 1.7 を開いた後も、「1.6 草案」と名乗る引用は凍結した 1.6 の
本文に当たる正しい文である (Check 468a が凍結した本文に当て続ける)。register や errata の行のように 1.6 の歴史として残す引用も多く、
数は設計上 0 にならない —— 0 にならない ADVISORY は読まれなくなる。当て直しが要るのは、出す版を替える日に「提出する本文」を論じる文
だけで、そこで版を名乗らずに前の版の語を現在形で引く形は Check 470c が既に BLOCKING で止める。ゆえに、替える日に回す一覧の道具にする。

**読み方**: `LICENSES/*.md` (上の段だけ・`rounds/` を除く) のうち、名に版を持つ作業の冊 (`ACD-N.M-…`) を除き、行が <旧い版> を名乗る
(「1.6」「ACD-1.6」・「11.6」や「1.6.2」は名乗りでない) とき、その行の `*"…"*` (6 字以上) と引用符の無い `*…*` (20 字以上) を
取る。"…" で片に割り、3 語以上の片だけを当てる。片が全部、旧い版の本文に同じ順序・単語の境界で在り (`_lib_dossier` の
`_draft_quote_present`・468a と同じ照合)、新しい本文には無いものを数える。旧い版の本文は `ACD-<版>.txt` (確定の後) か
`ACD-<版>-DRAFT.txt`、本文は区切りの線より下・END OF TERMS より前 (`_quote_body`)。

**限り**: 逐語の外れだけを見る —— 語が同じでも効果の主張が変わる文は数えない。行の外で版を名乗る段落の引用と、3 語に満たない片だけの
引用も数えない。数えた引用が全部、当て直しの的であるわけではない (歴史として残すものを含む)。

    python3 .github/scripts/stale_version_quotes.py 1.6                       # 新しい本文は作業中の草案 (1.7 を開いた後)
    python3 .github/scripts/stale_version_quotes.py 1.6 ~/…/d17-open.txt --tsv out.tsv   # 開く前は予行の本文を渡す
    python3 .github/scripts/stale_version_quotes.py --self-test
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[2]
QUOTE = re.compile(r'\*"([^*]{6,}?)"\*|(?<![*\w])\*([^*\n"]{20,}?)\*(?![*\w])')
WORK_BOOK = re.compile(r"^ACD-\d+\.\d+-")


def names_version(line: str, version: str) -> bool:
    """行が版を名乗るか (「1.6」「ACD-1.6」。前後に数字か . が続くものは別の番号)。

    >>> [names_version(x, "1.6") for x in ("the 1.6 draft", "ACD-1.6 §2", "ACD-11.6", "§1.6.2", "version 1.60")]
    [True, True, False, False, False]
    """
    return re.search(r"(?<![\d.])" + re.escape(version) + r"(?![.\d])", line) is not None


def quote_parts(quote: str) -> list[str]:
    """引用を "…" で割った片のうち 3 語以上のもの (_lib_dossier._parts と同じ均し)。

    >>> quote_parts('the Work … any Result … so far as the law allows')
    ['so far as the law allows']
    """
    from _lib_dossier import _parts
    return [p for p in _parts(quote) if len(p.split()) >= 3]


def source_text(licenses: Path, version: str) -> str | None:
    """旧い版の本文 (確定の後は ACD-<版>.txt・前は草案)。区切りの線より下・END OF TERMS より前を均して返す。"""
    from _lib_dossier import _quote_body
    for name in (f"ACD-{version}.txt", f"ACD-{version}-DRAFT.txt"):
        if (licenses / name).exists():
            return _quote_body((licenses / name).read_text(encoding="utf-8"))
    return None


def stale_rows(licenses: Path, version: str, old: str, new: str) -> list[tuple[str, int, str]]:
    r"""(冊, 行, 引用): 行が版を名乗り、片が全部 old に在り、new には無い引用。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "FAQ.md").write_text(
    ...         'In the 9.6 draft *"the Dedicator keeps every right"* and *"so far as the law allows"*.\n'
    ...         'No version here: *"the Dedicator keeps every right"*.\n'
    ...         'ACD-9.6 says *"the Dedicator keeps … every right in the Work, if any"*.\n'
    ...         'ACD-19.6 says *"the Dedicator keeps every right"*.\n'
    ...         'The 9.6 draft: *the Dedicator keeps every right as it stood*.\n', encoding="utf-8")
    ...     _ = (L / "ACD-9.6-CHANGELIST.md").write_text('9.6: *"the Dedicator keeps every right"*\n', encoding="utf-8")
    ...     rows = stale_rows(L, "9.6", "the Dedicator keeps every right as it stood. so far as the law allows. every right in the Work, if any",
    ...                       "the Dedicator holds every right as it stood. so far as the law allows. every right in the Work, if any")
    >>> [(b, n) for b, n, _ in rows]
    [('FAQ.md', 1), ('FAQ.md', 3), ('FAQ.md', 5)]
    >>> rows[1][2]
    'the Dedicator keeps … every right in the Work, if any'
    """
    from _lib_dossier import _draft_quote_present
    out = []
    for f in sorted(licenses.glob("*.md")):
        if WORK_BOOK.match(f.name):
            continue
        for n, line in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
            if not names_version(line, version):
                continue
            for a, b in QUOTE.findall(line):
                q = " ".join((a or b).split())
                parts = quote_parts(q)
                if not parts:
                    continue
                joined = " … ".join(parts)
                if _draft_quote_present(joined, old) and not _draft_quote_present(joined, new):
                    out.append((f.name, n, q))
    return out


def working_text(licenses: Path) -> tuple[str, str] | None:
    """作業中の草案 (HAS BEEN FROZEN の無い唯一の ACD-*-DRAFT.txt) の (版, 均した本文)。定まらなければ None。"""
    from _lib_dossier import _quote_body
    d = [p for p in sorted(licenses.glob("ACD-*-DRAFT.txt"))
         if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(d) != 1:
        return None
    return d[0].name.split("-")[1], _quote_body(d[0].read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(verbose=False)
        print(f"stale-version-quotes self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed or not res.attempted else 0
    tsv = None
    if "--tsv" in argv:
        i = argv.index("--tsv")
        if i + 1 >= len(argv):
            print("--tsv の後に書く file を渡す", file=sys.stderr)
            return 2
        tsv, argv = Path(argv[i + 1]), argv[:i] + argv[i + 2:]
    if not argv or len(argv) > 2 or not re.fullmatch(r"\d+\.\d+", argv[0]):
        print("用法: stale_version_quotes.py <旧い版 (例 1.6)> [<新しい本文の file>] [--tsv <out>]  (-h で説明)", file=sys.stderr)
        return 2
    licenses = ROOT / "LICENSES"
    version = argv[0]
    old = source_text(licenses, version)
    if old is None:
        print(f"ACD-{version}.txt も ACD-{version}-DRAFT.txt も無い", file=sys.stderr)
        return 2
    if len(argv) == 2:
        from _lib_dossier import _quote_body
        new_name, new = argv[1], _quote_body(Path(argv[1]).expanduser().read_text(encoding="utf-8"))
    else:
        w = working_text(licenses)
        if w is None or w[0] == version:
            print(f"作業中の草案が {version} より新しい版でない (まだ開いていない) —— 新しい本文の file を 2 つ目に渡す", file=sys.stderr)
            return 2
        new_name, new = f"ACD-{w[0]}-DRAFT.txt", w[1]
    rows = stale_rows(licenses, version, old, new)
    print(f"# {version} の語として引いた引用のうち、{new_name} に無いもの: {len(rows)} 引用・"
          f"{len({(b, n) for b, n, _ in rows})} 行・{len({b for b, _, _ in rows})} 冊")
    for book, c in Counter(b for b, _, _ in rows).most_common():
        print(f"  {c}\t{book}")
    if tsv:
        tsv.write_text(f"file\tline\t{version} の語の引用 ({new_name} に無い)\n"
                       + "".join(f"{b}\t{n}\t{q}\n" for b, n, q in rows), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
