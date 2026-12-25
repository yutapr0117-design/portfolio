#!/usr/bin/env python3
"""理事会の議事録の頁の固定の一覧 (`LICENSES/MINUTES-PAGES.txt`) と、頁ごとの読みの種類 (議題 155・採掘の注文 2026-12-25)。

`census_board_minutes.py scan` の「冊と一致 0 の行」は「読んでいない」を意味しない (採掘が 93 行を全部読み、新しい節にする行は無かった)。
だから読みの記録を、字の一致ではなく頁ごとの種類で持つ:

  S  頁の写しが rounds/ に在り、冊がその写しを名指す (この lib が rounds/ と冊から導く・写しは頁の一部のこともある)
  W  その年の帯を、節が語で当てて読んだ (写しは置いていない・当てた語と行の長さの下限は節の方法の段)
  L  冊と一致 0 の決定の行だけを読んだ (採掘の 2026-12-25 の仕分け・新しい節にする行は無かった)
  -  読んだ記録が無い

**言わないこと**: W は頁の全体を読んだことを意味しない (各節が「頁の全体は読んでいない」と書く)。提出のゲート 6c は数えない (議題 155 の B)。

  python3 .github/scripts/_lib_minutes_pages.py             数の文と、読んだ記録の無い頁
  python3 .github/scripts/_lib_minutes_pages.py --apply     AS-OF.md の行の数を書き直す
  python3 .github/scripts/_lib_minutes_pages.py --self-test doctest
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LICENSES = Path(__file__).resolve().parents[2] / "LICENSES"
LIST = "MINUTES-PAGES.txt"
# 年の帯を語で当てた節 (§1.610 の方法の段「2005〜2023 年の帯は、どの年も、語で当てた行を 1 度は読んだ」)
BANDS = {**dict.fromkeys((2005, 2006), "1.607"), **dict.fromkeys((2007, 2008, 2009), "1.606・1.608"),
         **dict.fromkeys((2010, 2011, 2012, 2013, 2015), "1.610"), **dict.fromkeys((2014, 2016), "1.609"),
         **dict.fromkeys(range(2017, 2024), "1.601・1.603")}
# 2024-01〜2025-05 の帯 (18 頁): 採掘が 2026-12-25 に語で当てた。この一覧を作って、どの節の帯にも入っていないと分かった帯
LATE = "採掘 2026-12-25"
PAGE = re.compile(r"minutes/minutes_([\w-]+)\.html|opensource\.org/meeting-minutes/([\w-]+)")
AS_OF = re.compile(r"議事録の頁 [\d,]+ のうち、写しを置いた頁 [\d,]+・語で当てた頁 [\d,]+・一致 0 の行だけを読んだ頁 [\d,]+・"
                   r"読んだ記録の無い頁 [\d,]+（うちライセンスの行を持つ頁 [\d,]+）")


def pages_of(snapshot: str) -> set[str]:
    """写しが写した頁の名 (掘削の file 名か頁の URL の末)。

    >>> sorted(pages_of("Source: https://opensource.org/meeting-minutes/minutes20130717\\n x fetch/2026-10-17/minutes/minutes_minutes20130717.html on"))
    ['minutes20130717']
    >>> sorted(pages_of("MEETING 2025-06-20  --  https://opensource.org/meeting-minutes/2025-06-20\\n"))
    ['2025-06-20']
    """
    return {a or b for a, b in PAGE.findall(snapshot)}


def snapshots(licenses: Path = LICENSES) -> dict[str, str]:
    """頁の名 → 冊が名指す写しの file 名 (写しが在っても、どの冊も名指さなければ入れない)。"""
    books = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted(licenses.glob("*.md")))
    out: dict[str, str] = {}
    for p in sorted((licenses / "rounds").glob("*osi-board-m*")):
        if p.name in books:
            for page in pages_of(p.read_text(encoding="utf-8", errors="replace")):
                out.setdefault(page, p.name)
    return out


def kind_of(names: list[str], unmatched: int, have: dict[str, str]) -> tuple[str, str]:
    """頁の読みの種類と出どころ。写し > 語の帯 > 一致 0 の行、の順に取る。

    >>> kind_of(["minutes20130717"], 1, {"minutes20130717": "s.txt"}), kind_of(["minutes20131002"], 0, {})
    (('S', 's.txt'), ('W', '§1.610'))
    >>> kind_of(["2025-01-17"], 0, {}), kind_of(["2025-06-20"], 1, {}), kind_of(["2026-01-16"], 0, {})
    (('W', '採掘 2026-12-25'), ('L', '採掘 2026-12-25'), ('-', '-'))
    """
    for n in names:
        if n in have:
            return "S", have[n]
    band = BANDS.get(int(re.search(r"20\d\d", names[0]).group(0)))
    if band:
        return "W", f"§{band}"
    if "2024-01" <= names[0] < "2025-06":
        return "W", LATE
    return ("L", "採掘 2026-12-25") if unmatched else ("-", "-")


def rows(licenses: Path = LICENSES) -> list[list[str]]:
    text = (licenses / LIST).read_text(encoding="utf-8")
    return [ln.split("\t") for ln in text.splitlines() if ln and not ln.startswith("#")]


def sentence(rs: list[list[str]]) -> str:
    """AS-OF に書く数の文。

    >>> sentence([["a", "3", "1", "S", "x"], ["b", "0", "0", "-", "-"], ["c", "2", "0", "-", "-"]])
    '議事録の頁 3 のうち、写しを置いた頁 1・語で当てた頁 0・一致 0 の行だけを読んだ頁 0・読んだ記録の無い頁 2（うちライセンスの行を持つ頁 1）'
    """
    n = {k: sum(r[3] == k for r in rs) for k in "SWL-"}
    lic = sum(r[3] == "-" and int(r[1]) > 0 for r in rs)
    return (f"議事録の頁 {len(rs)} のうち、写しを置いた頁 {n['S']}・語で当てた頁 {n['W']}・一致 0 の行だけを読んだ頁 {n['L']}・"
            f"読んだ記録の無い頁 {n['-']}（うちライセンスの行を持つ頁 {lic}）")


def problems(licenses: Path = LICENSES) -> list[str]:
    """一覧の形・写しの在りか・AS-OF の数の外れ。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp()); (d / "rounds").mkdir()
    >>> s = "2026-12-24-osi-board-minutes-2013-07-17-snapshot.txt"
    >>> _ = (d / "rounds" / s).write_text("https://opensource.org/meeting-minutes/minutes20130717 ")
    >>> _ = (d / LIST).write_text(f"# x\\nminutes20130717\\t1\\t1\\tS\\t{s}\\n2024-09-20\\t5\\t4\\tL\\t採掘 2026-12-25\\n")
    >>> _ = (d / "AS-OF.md").write_text(s + sentence(rows(d))); problems(d)
    []
    >>> _ = (d / "AS-OF.md").write_text(sentence(rows(d))); problems(d)
    ['MINUTES-PAGES.txt: minutes20130717 は S だが、冊が名指す写しが rounds/ に無い']
    >>> _ = (d / "AS-OF.md").write_text(s + sentence(rows(d)).replace("頁 2 の", "頁 3 の")); len(problems(d))
    1
    """
    rs, have, bad = rows(licenses), snapshots(licenses), []
    for r in rs:
        if len(r) != 5 or r[3] not in "SWL-" or not (r[1].isdigit() and r[2].isdigit()):
            return [f"{LIST}: 5 欄（頁・ライセンスの行・決定の行・種類・出どころ）でない行: {r[:2]}"]
        if r[3] == "S" and not any(n in have for n in r[0].split(",")):
            bad.append(f"{LIST}: {r[0]} は S だが、冊が名指す写しが rounds/ に無い")
        if r[3] != "S" and any(n in have for n in r[0].split(",")):
            bad.append(f"{LIST}: {r[0]} は {r[3]} だが、写しが rounds/ に在り冊が名指す (census_board_minutes.py pin で S へ)")
    m = AS_OF.search((licenses / "AS-OF.md").read_text(encoding="utf-8"))
    if not m:
        bad.append("AS-OF.md: 「議事録の頁 N のうち、…」の文が読めない")
    elif m.group(0) != sentence(rs):
        bad.append(f"AS-OF.md の議事録の頁の数が一覧と違う: 「{m.group(0)}」→「{sentence(rs)}」(_lib_minutes_pages.py --apply)")
    return bad


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"minutes-pages self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    if argv == ["--apply"]:
        path = LICENSES / "AS-OF.md"
        text = path.read_text(encoding="utf-8")
        if not AS_OF.search(text):
            print("STOP: AS-OF.md に「議事録の頁 …」の文が無い")
            return 1
        path.write_text(AS_OF.sub(lambda _m: sentence(rows()), text, count=1), encoding="utf-8")
        argv = []
    if argv:
        print(__doc__)
        return 2
    print(sentence(rows()))
    for r in rows():
        if r[3] == "-" and int(r[1]):
            print(f"  {r[0]}: ライセンスの行 {r[1]}・決定の行 {r[2]}")
    for b in problems():
        print("外れ:", b)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
