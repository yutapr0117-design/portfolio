r"""_lib_draft_pointers.py — Check 468 の面のうち、版の pointer と作業場を照らす 4 面 (468k・468p・468t・468v) の本体。

**なぜ在るか (2026-12-23・機械層)**: `checks_license_draft.py` が 863 / 900 行 (advisory) で、12 月に 24 commit が入っていた。
Check 468 は 1 つの `# ── 468.` 区間なので面を module 間で分けられず、面の本体を helper へ移す (468n・468s → `_lib_draft_counts.py`・
468y・468z → `_lib_draft_faces.py`・468af〜ah → `_lib_draft_advisory_checks.py` と同じ手)。見出し・呼ぶ順・ラベルは
`checks_license_draft.py` に残る。4 面は `ROOT`・作業中の草案の path (`_dr468`)・その本文 (`_t468`)・本文の区切り (`_sep468`)
だけを読み、外へ名を残さない (AST で数えた)。本体は無改変で移した (字下げを 4 つ浅くしただけ・変数名も元のまま)。

**4 面が共通に守るもの**: 版を確定する日にだけ動く記述 (いまの作業場・凍結した草案の pointer・frontmatter の読み先・草案の冒頭の
凍結版の一覧) が、確定の後も実物を指していること。確定の日に古くなる所なので、`safe_merge.py` の REHEARSE_TRIGGER
(`_lib_draft_\w+`) がこの file を変える PR に確定の予行を回させる。
"""
from __future__ import annotations

import re

from _lib_applied_license import applied_acd_match


def face_468k(ROOT, _dr468) -> list[str]:
    """Check 468 の 468k: 「いまの作業場」を名乗る記述が、いまの草案を指していること。誤りの文の一覧を返す (空なら通る)。"""
    _bad468: list[str] = []
    #   **2026-10-29 の内部矛盾の掃引で実測**: 1.3 を 10-25 に確定して作業場を 1.4 へ移したのに、
    #   「いまの作業場は `ACD-1.3-DRAFT.txt`」が 7 箇所に残っていた（英語の入口 `REVIEWERS.md` を
    #   含む）。**版を確定するたびに同じ所が古くなり、追記で直すのは 3 度目だった**（1.1→1.2→1.3）。
    #   現在形の言い回しだけを拾う（「作業場は … へ移した」のような経緯の記述は対象外）。
    #   **行の最後に現れる名前で判定する** —— 歴史を書き換えずに日付つきの追記で直した行
    #   （「いまの作業場は 1.3。2026-10-29 追記: … いまの作業場は 1.4」）を通すため。
    #   **2026-11-01 拡張**: 「いまは `ACD-1.3-DRAFT.txt`」という言い回し (「作業場は」を伴わない) が
    #   CHANGELIST と mirror 2 件に残っていた。語を「いまは」まで広げ、射程を docs/files/LICENSES/ と
    #   check module の mirror にも広げる (mirror は「この file は何か」を答える面で、古い版を指すと
    #   読み手を凍結済みの草案 pointer へ送る)。
    _pat468k = re.compile(
        r"(?:いまの作業場は|次版の草案（いまは|いまは|next version (?:happens|is drafted) in \[?)\s*\[?`(?:LICENSES/)?(ACD-[\d.]+-DRAFT\.txt)`")
    # **2026-11-01 拡張 2 (portfolio-bb の発見)**: 表の形 —— 第 1 セル (ラベル) に「作業場」、
    #   次のセルに草案名 —— を拾っていなかった。faq.md の C 表の「| 次版の草案（作業場） |
    #   `LICENSES/ACD-1.3-DRAFT.txt`」が 1.3 確定から 7 日間古いままで、本 face の docstring が
    #   「権威」と呼ぶ README.md の「| **次版の草案（作業場）** |」行そのものが射程外だった。
    #   ラベルが第 1 セルにある行だけを見る (説明のセルに「作業場」が出る行は対象外)。
    _pat468k_tbl = re.compile(
        r"^\|\s*[^|\n]*作業場[^|\n]*\|\s*\[?`(?:LICENSES/)?(ACD-[\d.]+-DRAFT\.txt)`")
    _stale468k = []
    for _p468k in (sorted((ROOT / "LICENSES").glob("*.md"))
                   + sorted((ROOT / "docs" / "files" / "LICENSES").glob("*.md"))
                   + sorted((ROOT / "docs" / "files" / ".github" / "scripts").glob("checks_license_*.md"))):
        for _n468k, _ln468k in enumerate(_p468k.read_text(encoding="utf-8").splitlines(), 1):
            _hits468k = _pat468k.findall(_ln468k) + _pat468k_tbl.findall(_ln468k)
            if _hits468k and _hits468k[-1] != _dr468.name:
                _stale468k.append(f"{_p468k.relative_to(ROOT).as_posix()}:{_n468k} → {_hits468k[-1]}")
    if _stale468k:
        _bad468.append(
            f"468k: 「いまの作業場」が現在の草案 {_dr468.name} を指していない: {_stale468k}。"
            "**版を確定したら、現在形で作業場を名指す記述をすべて追従させる**"
            "（歴史の文は書き換えず、日付つきの追記で最後に現在の名前を置く）")
    return _bad468


def face_468p(ROOT, _dr468) -> list[str]:
    """Check 468 の 468p: 凍結した草案の pointer が「次版の作業場は X」と断定するなら、X がいまの草案であること。誤りの文の一覧を返す (空なら通る)。"""
    _bad468: list[str] = []
    #   portfolio-25 が 2026-11-02 に手で見つけた形の機械化。1.2 の pointer は「Work on the next version
    #   happens in LICENSES/ACD-1.3-DRAFT.txt」と述べたまま、10-25 の 1.3 確定でその指し先自体が pointer
    #   になり **8 日間偽だった**。468k は LICENSES/*.md のバッククォート付きの名前しか見ないので、
    #   `.txt` の pointer stub は射程外だった。pointer は鎖の環（「次版は X で起草された。X が確定済み
    #   なら X がいまの作業場を述べる」）で書けば版を確定しても偽にならないので、断定形を禁じるのでは
    #   なく、断定形が残っているならその指し先が作業中の草案であることを求める（1.4 確定の日に新しく
    #   できる pointer が断定形で書かれた場合もここで止まる）。空白を正規化してから読む（80 桁の
    #   折り返しで "happens in" と名前が行をまたぐ）。
    _stale468p = []
    for _p468p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")):
        _tp = _p468p.read_text(encoding="utf-8")
        if "HAS BEEN FROZEN" not in _tp.split("\n", 1)[0]:
            continue
        for _x468p in re.findall(r"Work on the next version happens in (?:LICENSES/)?(ACD-[\d.]+-DRAFT\.txt)",
                                 " ".join(_tp.split())):
            if _x468p != _dr468.name:
                _stale468p.append(f"{_p468p.name} → {_x468p}")
    if _stale468p:
        _bad468.append(
            f"468p: 凍結した草案の pointer が、作業中の草案 {_dr468.name} ではないものを次版の作業場と断定している: "
            f"{_stale468p}。**pointer は鎖の環で書く**（「次版は X で起草された。X が確定済みなら X がいまの"
            "作業場を述べる」）—— 断定形は次の確定の日に必ず偽になる")
    return _bad468


def face_468t(ROOT) -> list[str]:
    """Check 468 の 468t: frontmatter の canonical-ref が、凍結済みの草案 pointer を「読み先」として指さない。誤りの文の一覧を返す (空なら通る)。"""
    _bad468: list[str] = []
    #   468p の frontmatter 版 (portfolio-25 の提案・2026-11-04)。bb の #2374 で SELF-AUDIT の mirror が
    #   pointer になった ACD-1.3-DRAFT.txt を指しており、#2377 で同形の 3 か所が直った。468k は本文の
    #   言い回ししか見ず、frontmatter は射程外だった (本文だけを読む人には見えない場所)。
    #   除外は 2 つ: mirror の `file:` 自身が pointer の草案 (鎖の次の環を指すのは正当) / rounds/ 配下
    #   (当時レビューされた草案の記録で、書き換えれば履歴を偽る)。
    _frozen468t = {_p.name for _p in (ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")
                   if "HAS BEEN FROZEN" in _p.read_text(encoding="utf-8").split("\n", 1)[0]}
    _stale468t = []
    for _f468t in sorted((ROOT / "LICENSES").glob("*.md")) + sorted(
            (ROOT / "docs" / "files" / "LICENSES").rglob("*.md")):
        _rel468t = _f468t.relative_to(ROOT).as_posix()
        if "/rounds/" in _rel468t:
            continue
        _t468t = _f468t.read_text(encoding="utf-8")
        if not _t468t.startswith("---"):
            continue
        _fm468t = _t468t.split("---", 2)[1]
        _own468t = re.search(r"^file:\s*(\S+)", _fm468t, re.M)
        if _own468t and re.search(r"ACD-\d+\.\d+-DRAFT\.txt$", _own468t.group(1)):
            continue
        _cr468t = re.search(r"^canonical-ref:(.*)$", _fm468t, re.M)
        for _d468t in sorted(set(re.findall(r"ACD-\d+\.\d+-DRAFT\.txt", _cr468t.group(1) if _cr468t else ""))):
            if _d468t in _frozen468t:
                _stale468t.append(f"{_rel468t} → {_d468t}")
    if _stale468t:
        _bad468.append(
            f"468t: frontmatter の canonical-ref が、凍結済みの草案 pointer を読み先として指している: {_stale468t}。"
            "pointer は本文を持たない —— 読み先は確定版 (ACD-X.Y.txt) か、いまの草案へ")
    return _bad468


def face_468v(ROOT, _t468, _sep468) -> list[str]:
    """Check 468 の 468v: 草案の冒頭が述べる最新の凍結版・適用中の版・pin された版の一覧が実物と合う。誤りの文の一覧を返す (空なら通る)。"""
    _bad468: list[str] = []
    #   版を確定して次の草案を作る日に、この 1 段落の書き換えを忘れても無音だった (2026-11-06 の予行で
    #   「最新の凍結版は前の版」と述べる草案を入れても全部緑)。冒頭は確定の日にしか動かない。
    _h468v = " ".join(_t468.split(_sep468, 1)[0].split())
    _fz468v = sorted(((int(_m.group(1)), int(_m.group(2))) for _m in
                      (re.match(r"ACD-(\d+)\.(\d+)\.txt$", _p.name) for _p in (ROOT / "LICENSES").glob("ACD-*.txt")) if _m))
    _fzs468v = [f"ACD-{_a}.{_b}" for _a, _b in _fz468v]
    _ml468v = applied_acd_match((ROOT / "LICENSE").read_text(encoding="utf-8"))
    _ms468v = re.search(r"The latest frozen text is (ACD-\d+\.\d+) \(LICENSES/(ACD-\d+\.\d+)\.txt\), "
                        r"and the licence that covers this repository is (ACD-\d+\.\d+)\.", _h468v)
    _mp468v = re.search(r"((?:ACD-\d+\.\d+(?:, | and ))+ACD-\d+\.\d+) are pinned", _h468v)
    if not _ms468v or not _mp468v:
        _bad468.append("468v: 冒頭に最新の凍結版・適用中の版・pin された版の文が無い (消して黙らせない)")
    else:
        if {_ms468v.group(1), _ms468v.group(2)} != {_fzs468v[-1]}:
            _bad468.append(f"468v: 冒頭の最新の凍結版 {_ms468v.group(1)} が実物 {_fzs468v[-1]} と違う")
        if not _ml468v or _ms468v.group(3) != _ml468v.group(1):
            _bad468.append(f"468v: 冒頭の適用中の版 {_ms468v.group(3)} が LICENSE と違う")
        if re.findall(r"ACD-\d+\.\d+", _mp468v.group(1)) != _fzs468v:
            _bad468.append(f"468v: 冒頭の pin された版の一覧が実物 {_fzs468v} と違う")
    return _bad468
