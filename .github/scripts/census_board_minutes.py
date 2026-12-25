#!/usr/bin/env python3
"""census_board_minutes.py — OSI の理事会の議事録の写し (HTML) から、ライセンスの決定の行を持ち、冊と字が合わない頁を数える (議題 155)。

議題 155 (2026-12-24・5 / 0 / 0・B): 議事録は決める側の文書の中心だが、提出のゲート 6c の BLOCKING には数えない —— 物差し (英語の
6 語連鎖) は、冊が言い換えで持つ決定を「未読」と出す (採掘の対照: 2017 年以後の 65 行のうち 50 行は読む物が無かった)。固定の一覧と
ADVISORY で扱う。この道具はその数えの側で、リストの census (census_decision_statements.py) とは入力の形が違うので別の道具にした
(HTML・差出人も会話も無い・単位は頁)。

- **写しの在りか**: `MINUTES_CACHE` (既定 `~/osi-fetch/fetch/2026-10-17/minutes`)。repo の外で、取得は 2026-10-17 の 1 回きり。
  CI は写しを持たないので、CI が回すのは `--self-test` だけ。**取得の日の後の回は、この数えの外。**
- **HTML を字にする切り方** (`h2t`) は、採掘の道具と同じ規則 (標準ライブラリだけ)。rounds/ の議事録の写し
  (`*-osi-board-minutes-*-snapshot.txt`) は全部この切り方で作ってあり、行番号の link がそれに乗っている。
- **頁の単位**: 1 file = 1 頁。同じ回が 2 つの名で在ることがある (`20140108` と `20140108-2`) ので、ライセンスの行の中身が同じ頁は
  1 つに畳む (file 名の日付は当てにしない)。
- **数える行**: *licen[cs]* を含む 40 字以上の行。写しの半分以上の頁に同じ字で出る行 (サイトの枠) は数えない。行頭が「✓」「✅」の行 (出席・議題の印) と、行末が「:」で 60 字未満の行 (題) は外す。
- **決定の語**: approv・reject・motion・resolv・defer・table・vote・unanim・pass に、moved・carri・consent・recommend・return・retire・adopt
  (2005〜2009 年の議事録の形: *moves that*・*Motion did not carry*・*Recommend: Deferral*・*returns … to the submitter*)。
- **定型は外す** (採掘の仕分け 2026-12-25): 出席の欄・「Motion to approve or reject …」の議題・「Resolution R2: Licence Approval Committee」の題。
- **冊が頁の写しを名指す頁**の一致 0 の行は、別に数える (写しの頭の file 名で対応を取る)。
- **冊との一致**: 行の 6 語連鎖が、`git ls-files LICENSES` の .md と .txt のどれかに 1 つでも在れば「一致」。

**この数が言わないこと**: 「一致 0」は「読んでいない」を意味しない (冊が言い換えで持つ決定は 0 と出る)。読む順の材料である。

使い方:
  python3 .github/scripts/census_board_minutes.py scan <out.json>   # 写しを読み、頁ごとの数と、決定の行で一致 0 の行を書く (写しが要る)
  python3 .github/scripts/census_board_minutes.py pin               # 固定の一覧 LICENSES/MINUTES-PAGES.txt を書き直す (写しが要る)
  python3 .github/scripts/census_board_minutes.py --self-test       # 切り方・外す行・決定の語・連鎖の対照 (Check 489 の表)
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_minutes_pages import LIST, kind_of, rows as pinned_rows, sentence, snapshots  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path(os.environ.get("MINUTES_CACHE", str(Path.home() / "osi-fetch" / "fetch" / "2026-10-17" / "minutes")))
LICEN = re.compile(r"licen[cs]", re.I)
DECISION = re.compile(r"approv|reject|motion|resolv|defer|table|vote|unanim|pass|moved|carri|consent|recommend|return|retire|adopt", re.I)
MIN_CHARS, CHAIN = 40, 6
# 決定の語を持つが決定ではない定型 (採掘の仕分け 2026-12-25): 出席の欄・議題の題・決議の題
FORMULA = re.compile(r"^\W*(?:(?:Mr|Ms|Mrs|Dr)\.? [^.,]{3,40}, Director\b|Motion to approve or reject\b|"
                     r"Resolution R\d+: Licen[cs]e Approval Committee)", re.I)


PIN_HEAD = """# OSI board minutes pages in the 2026-10-17 fetch, one row per page (agenda 155; census_board_minutes.py pin).
# Format: <page name(s), comma-separated when the same page exists twice><TAB><licence lines><TAB><decision lines><TAB><kind><TAB><where>
#   S = a snapshot of the page (whole or part) is in rounds/ and a book names it; W = the section named read the lines its words hit
#   for that year (no snapshot; the whole page was not read); L = only the decision lines with no six-word match in the dossier were
#   read (2026-12-25, none became a section); - = no record of a reading.
# An advisory only: the submission gate 6c does not count these pages. Meetings after 2026-10-17 are outside the list.
"""


def h2t(source: str) -> list[str]:
    r"""HTML を行に切る (採掘の h2t と同じ規則)。script と style を消し、段と項と行の終わりを改行に、`<li>` を「- 」にする。

    >>> h2t('<p>Motion  to approve the <b>Zlib</b> licence.</p><ul><li>Vote: 9 Yes</li></ul><script>x()</script><div>A &amp; B<br>C</div>')
    ['Motion to approve the Zlib licence.', '- Vote: 9 Yes', 'A & B', 'C']
    """
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", source, flags=re.S | re.I)
    t = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>|</div>|</tr>", "\n", t, flags=re.I)
    t = re.sub(r"<li[^>]*>", "\n- ", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in t.split("\n")]
    return [ln for ln in lines if ln]


def licence_lines(lines: list[str]) -> list[str]:
    """数える行: *licen[cs]* を含む 40 字以上の行から、出席・議題の印の行と題の行を外したもの。

    >>> licence_lines(["✓ License committee report was accepted by the board today", "License Review Committee Reports:",
    ...                "The board approved the Zlib license by a vote of 9 to 0.", "short licence line", "No such word here but long enough to count as a line"])
    ['The board approved the Zlib license by a vote of 9 to 0.']
    """
    out = []
    for ln in lines:
        if len(ln) < MIN_CHARS or not LICEN.search(ln):
            continue
        if ln.lstrip("- ").startswith(("✓", "✅")) or (ln.endswith(":") and len(ln) < 60):
            continue
        out.append(ln)
    return out


def frame_lines(per_file: list[list[str]]) -> set[str]:
    """頁の枠の行: 写しの半分以上の頁に同じ字で出る行 (サイトの footer とメニュー)。議事録の中身ではないので数えない。

    最初の数えは、どの頁にも出る 4 行 (*The content on this website … is licensed under a Creative Commons …* ほか) を
    ライセンスの行に数え、行が 1,144 多く出ていた。枠の行しか持たない頁どうしが「同じ中身」に畳まれてもいた (2026-12-25)。

    >>> frame_lines([["footer licence line", "a"], ["footer licence line", "b"], ["footer licence line"], ["c"]])
    {'footer licence line'}
    """
    seen: dict[str, int] = {}
    for lines in per_file:
        for ln in set(lines):
            seen[ln] = seen.get(ln, 0) + 1
    return {ln for ln, n in seen.items() if n * 2 >= len(per_file) and len(per_file) >= 4}


def chains(text: str, n: int = CHAIN) -> set[str]:
    """語の n 連鎖 (小文字・英数字だけ)。

    >>> sorted(chains("The Board approved the Zlib License today.", 6))
    ['board approved the zlib license today', 'the board approved the zlib license']
    """
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def decision_line(line: str) -> bool:
    """決定の語を持つ行か。

    >>> [decision_line(x) for x in ("Mr. Fontana moves that the license be approved.", "Motion did not carry.", "Recommend: Deferral",
    ...                             "The committee returns the licence to the submitter.", "We discussed the licence list page.")]
    [True, True, True, True, False]
    >>> [decision_line(x) for x in ("Mr. Russ Nelson, Director and Chair of License Approval Committee, Co-Chair of License Proliferation Committee",
    ...                             "- Motion to approve or reject license committee report recommendations", "Resolution R2: Licence Approval Committee.",
    ...                             "Motion made by Mr. Tiemann to adopt license committee report as submitted by Mr. Nelson.")]
    [False, False, False, True]
    """
    return bool(DECISION.search(line)) and not FORMULA.match(line)


def page_key(lic: list[str], name: str) -> str:
    """頁を畳む鍵: ライセンスの行の中身の sha256 (行が無ければ file の名)。同じ回の 2 つの頁は同じ鍵になる。

    >>> page_key(["a licence line"], "minutes_20140108.html") == page_key(["a licence line"], "minutes_20140108-2.html")
    True
    >>> page_key([], "minutes_x.html")
    'name:minutes_x.html'
    """
    return hashlib.sha256("\n".join(lic).encode("utf-8")).hexdigest()[:16] if lic else f"name:{name}"


def dossier_chains() -> set[str]:
    """冊と受領文 (追跡された LICENSES の .md と .txt) の 6 語連鎖の全部。"""
    # -z で読む (Check 434c): -z なしでは非 ASCII の path が引用符つきで返り、開けずに黙って飛ばされる
    names = subprocess.run(["git", "ls-files", "-z", "LICENSES"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0")
    out: set[str] = set()
    for name in names:
        if name.endswith((".md", ".txt")):
            out |= chains((ROOT / name).read_text(encoding="utf-8", errors="replace"))
    return out


def measure() -> tuple[list[dict], int, int]:
    """写しを読み、(頁ごとの行, file の数, 枠の行の種類の数)。写しが無ければ頁は空。"""
    files = sorted(CACHE.glob("*.html"))
    if not files:
        print(f"STOP: 議事録の写しが無い ({CACHE})。MINUTES_CACHE=<写しの dir> を付ける (CI に写しは無い)")
        return [], 0, 0
    have, snap = dossier_chains(), snapshots()
    per_file = {f.name: licence_lines(h2t(f.read_text(encoding="utf-8", errors="replace"))) for f in files}
    frame = frame_lines(list(per_file.values()))
    pages: dict[str, dict] = {}
    for f in files:
        lic = [ln for ln in per_file[f.name] if ln not in frame]
        key = page_key(lic, f.name)
        if key in pages:
            pages[key]["names"].append(f.name)
            continue
        dec = [ln for ln in lic if decision_line(ln)]
        miss = [ln for ln in dec if not (chains(ln) & have)]
        pages[key] = {"names": [f.name], "licence_lines": len(lic), "decision_lines": len(dec), "unmatched_decision_lines": miss}
    for r in pages.values():  # 頁の写しが rounds/ に在り冊が名指す頁の行は、読む順の材料から分けて数える (消さない)
        r["snapshot"] = next((snap[n] for n in map(page_name, r["names"]) if n in snap), "")
    return sorted(pages.values(), key=lambda r: r["names"][0]), len(files), len(frame)


def page_name(file_name: str) -> str:
    """掘削の file 名 → 頁の名。

    >>> page_name("minutes_minutes20130717.html"), page_name("minutes_2024-09-20.html")
    ('minutes20130717', '2024-09-20')
    """
    return re.sub(r"^minutes_|\.html$", "", file_name)


def pin() -> int:
    """固定の一覧 LICENSES/MINUTES-PAGES.txt を書き直す (頁は減らさない)。"""
    rows, _files, _frame = measure()
    if not rows:
        return 1
    have, path = snapshots(), ROOT / "LICENSES" / LIST
    out = []
    for r in rows:
        names = [page_name(n) for n in r["names"]]
        out.append([",".join(names), str(r["licence_lines"]), str(r["decision_lines"]), *kind_of(names, len(r["unmatched_decision_lines"]), have)])
    old = {n for r in pinned_rows() for n in r[0].split(",")} if path.exists() else set()
    if lost := old - {n for r in out for n in r[0].split(",")}:
        print(f"STOP: 一覧に在った頁が写しに無い: {sorted(lost)[:5]} (母数を縮めない)")
        return 1
    path.write_text(PIN_HEAD + "".join("\t".join(r) + "\n" for r in out), encoding="utf-8")
    print(sentence(pinned_rows()))
    return 0


def scan(out: Path) -> int:
    rows, n_files, n_frame = measure()
    if not rows:
        return 1
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
    hit = [r for r in rows if r["unmatched_decision_lines"] and not r["snapshot"]]
    covered = sum(len(r["unmatched_decision_lines"]) for r in rows if r["snapshot"])
    print(f"議事録の写し {n_files} file・畳んだ頁 {len(rows)}（同じ中身の頁を 1 つに・畳まれた file {n_files - len(rows)}）・"
          f"ライセンスの行 {sum(r['licence_lines'] for r in rows)}・決定の語を持つ行 {sum(r['decision_lines'] for r in rows)}・"
          f"そのうち冊と 6 語連鎖の一致が 0 の行 {sum(len(r['unmatched_decision_lines']) for r in hit)}（{len(hit)} 頁）、"
          f"ほかに、冊が頁の写しを名指す頁の一致 0 の行 {covered}: {out}"
          f"（枠の行 {n_frame} 種は数えない）")
    print("一致 0 は「読んでいない」を意味しない（冊が言い換えで持つ決定は 0 と出る）。写しの取得は 2026-10-17 の 1 回きりで、その後の回は数えの外")
    return 0


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"census-board-minutes self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    if sys.argv[1:] == ["pin"]:
        sys.exit(pin())
    if len(sys.argv) == 3 and sys.argv[1] == "scan" and not sys.argv[2].startswith("-"):
        sys.exit(scan(Path(sys.argv[2])))
    sys.exit(__doc__)
