#!/usr/bin/env python3
"""_lib_submission_materials.py — Check 463 の読み口: 提出の材料 (ACD-1.0.submission.md の §B.0) と申請日の 1 枚
(SUBMISSION-MATERIALS.md の要件表) が、OSI の要求項目の行をすべて持つこと。

checks_license_submission.py から分けた (2026-12-03・機械層・統合の (b)): 同じ file が advisory 900 行を越えていて、#6019 の
直し (同じ必須項目の複数の行を数える) を足す余地が無かった。関数と表の中身は分ける前と同じ (Check 463 の出力が byte で同じことを
確かめた)。要求の表 REQUIREMENTS_463 は Check 460 (s) が長さを数える (散文が述べる「Check 463 は N 項目」と照らす)。
"""
from __future__ import annotations

import re
from pathlib import Path

from _lib_submission_source import requirement_source, requirement_source_failures


# Check 463 の OSI の要求項目 (1 項目 1 行)。Check 460 (s) がこの長さを数え、散文の「Check 463 は N 項目」と照らす
REQUIREMENTS_463 = [
    ("subject", r"^Subject line$", r"For Approval"),
    ("attachment", r"attached as plain text", r"\S"),
    ("name and version", r"^License name and version$", r"\d+\.\d+"),
    ("legacy or new", r"^Legacy or new$", r"\S"),
    # 要件は「OSD 3, 5, 6, 9 を満たすと specifically 明言する」(原文 "including specifically affirming it meets OSD 3, 5, 6
    #   and 9")。欠落は議論の不成立を招く (`against.md` #97)。明言はオーナーの言葉で書く (§A.1)
    ("OSD affirmation (3/5/6/9)", r"affirmation.*Open Source Definition.*OSD 3, 5, 6 and 9", r"\S"),
    # 委員長は BOS Public License の提出に対し、欠けている項目のうちこの 1 件だけを名指しした (2026-07-23・§1.75)
    ("legal review", r"legal review", r"[0-9A-Za-z\u3040-\u30ff\u4e00-\u9fff]"),
    ("projects using it", r"^Projects that use it$", r"https://"),
    ("steward contact", r"^Steward and contact$", r"\S"),
    # 答えが「無い」項目ほど書き落としても自然に読めるので機械で縛る (`review-precedents.md` §1.76)
    ("third-party endorsement", r"Debian, the FSF or Fedora", r"\S"),
    ("SPDX / ScanCode", r"SPDX or ScanCode", r"\S"),
    ("proposed tags", r"^Proposed tags$", r"\S"),
    ("gap statement", r"gap it fills", r"\S"),
    ("nearest approved licences", r"nearest approved licence", r"\S"),
    ("entry page URL", r"Where a reviewer can check", r"https://github\.com/\S+/blob/main/LICENSES/REVIEWERS\.md"),
]


def submission_fact_matches(value: str, pattern: str) -> bool:
    """A punctuation placeholder is not an answer; an explicit None/N/A is.

    This checks presence, not whether the factual claim is correct. Unicode
    letters/numbers keep Japanese and other natural-language answers eligible.
    """
    return any(char.isalnum() for char in value) and re.search(pattern, value) is not None


def attachment_source_matches(value: str, target: str) -> bool:
    """§B.0 の添付元と直後の切り出し指定を一緒に読む。

    >>> attachment_source_matches("Part of `LICENSES/ACD-2.10.txt` below the line of 80 hyphens, ...", "ACD-2.10")
    True
    >>> attachment_source_matches("`LICENSES/ACD-2.1.txt` and `LICENSES/ACD-2.10.txt` below the line of 80 hyphens", "ACD-2.10")
    False
    >>> attachment_source_matches("`LICENSES/ACD-2.10.txt.invalid` below the line of 80 hyphens", "ACD-2.10")
    False
    >>> attachment_source_matches("`https://example.org/LICENSES/ACD-2.10.txt` below the line of 80 hyphens", "ACD-2.10")
    False
    >>> attachment_source_matches("`LICENSES/ACD-2.10.txt` above the line of 80 hyphens", "ACD-2.10")
    False
    >>> attachment_source_matches("`LICENSES/ACD-2.10.txt` below the line of 8 hyphens", "ACD-2.10")
    False
    >>> attachment_source_matches("`LICENSES/ACD-2.10.txt` (see `old.md`) below the line of 80 hyphens", "ACD-2.10")
    True
    >>> attachment_source_matches("`LICENSES/ACD-2.10.txt` above the line of 80 hyphens, then below the line of 80 hyphens", "ACD-2.10")
    False
    """
    first = re.search(r"`([^`]+)`", value)
    if not first or first[1] != f"LICENSES/{target}.txt":
        return False
    tail = " ".join(value[first.end():].split()).lower()
    # 最初の区切り線の説明を読む。後出の正しい説明で誤りを隠さない。
    cut = re.search(r"\b\w+ the line of \d+ hyphens?\b", tail)
    return cut is not None and cut[0] == "below the line of 80 hyphens"


def submission_fact_failures() -> list[str]:
    cases = [
        ("empty", "", r"\S", False),
        ("whitespace", " \t\u3000", r"\S", False),
        ("dash", "—", r"\S", False),
        ("ellipsis", "…", r"\S", False),
        ("hyphen", "-", r"\S", False),
        ("formatting", "**—**", r"\S", False),
        ("code placeholder", "`—`", r"\S", False),
        ("explicit absence", "None", r"None", True),
        ("not applicable", "N/A", r"\S", True),
        ("Japanese", "新規", r"\S", True),
        ("other language", "Νέα", r"\S", True),
        ("zero", "0", r"\S", True),
        ("URL", "https://example.test/", r"https://", True),
        ("required pattern absent", "New", r"None", False),
    ]
    return [name for name, value, pattern, expected in cases
            if submission_fact_matches(value, pattern) != expected]


def duplicate_requirement_rows(rows, requirements, *, flags=0):
    """Count matching rows before any answer or dictionary can hide a duplicate."""
    counts = [(name, sum(len(row) >= 2 and re.search(pattern, row[0], flags) is not None
                         for row in rows)) for name, pattern in requirements]
    return [(name, count) for name, count in counts if count > 1]


def requirement_row_failures():
    cases = [
        ("single", [["Review", "None"]], [("review", r"^Review$")], 0, []),
        ("same answer twice", [["Review", "None"], ["Review", "None"]],
         [("review", r"^Review$")], 0, [("review", 2)]),
        ("empty answer still duplicates", [["Review", "None"], ["Review", ""]],
         [("review", r"^Review$")], 0, [("review", 2)]),
        ("case-insensitive English", [["Review", "None"], ["REVIEW", "Counsel"]],
         [("review", r"^Review$")], re.I, [("review", 2)]),
        ("same Japanese requirement", [["法的レビュー", "無し"], ["法的レビュー（追加）", "有り"]],
         [("法的レビュー", r"^法的レビュー")], 0, [("法的レビュー", 2)]),
        ("different supporting rows", [["gap（既存）", "Fact"], ["gap (a)", "Detail"],
                                      ["gap (b)", "Detail"]], [("gap（", r"^gap（")], 0, []),
        ("unrelated rows", [["Review", "None"], ["Source", "URL"]],
         [("review", r"^Review$")], 0, []),
        ("missing stays with the presence check", [], [("review", r"^Review$")], 0, []),
    ]
    return [name for name, rows, requirements, flags, expected in cases
            if duplicate_requirement_rows(rows, requirements, flags=flags) != expected]


def materials_problems(ROOT: Path) -> tuple[list[str], int, int]:
    """(不一致の一覧, 要求項目の数, 申請日の 1 枚の行見出しの数)。ACD-1.0.submission.md が在るときに呼ぶ。"""
    _sb463 = ROOT / "LICENSES" / "ACD-1.0.submission.md"
    from _lib_submission_source import requirement_source, requirement_source_failures
    _raw463 = _sb463.read_text(encoding="utf-8")
    _t463 = requirement_source(_raw463)
    # 2026-11-23 (議題 3b の C′・5/0/0): §B.0 は AI が書いた「そのまま送る手紙」から、オーナーが自分の言葉で書くための
    #   事実の材料 (OSI の要求 1 項目 1 行の表) に替わった (B14 のゲート 0)。463 は表の左の列に各要求の行が在り、右の列が
    #   空でないことを見る。旧版は手紙の **Subject:** から後を正規表現で探していた。
    #   [FIX 2026-11-23] 旧版は見出しが見つからないと _req463 を作らずに進み、成功文の f-string (失敗の道でも評価される) で
    #   UnboundLocalError になって後ろの Check を全部覆い隠した (5e が #3969 で見つけた)。表を先に定義する
    _req463 = REQUIREMENTS_463
    _i463 = _t463.find("### B.0 Facts for the owner's message")
    _j463 = _t463.find("### B.1 ", _i463 + 1) if _i463 >= 0 else -1
    _bad463 = [f"事実欄の空欄対照: {_case}" for _case in submission_fact_failures()]
    # レビューの有無を開示する項目であって、答えを None に固定する項目ではない。
    # 実際に表へ適用する条件を対照し、現在の不在も、将来の具体的な開示も通す。
    _legal463 = next(_fact for _name, _left, _fact in _req463 if _name == "legal review")
    for _value, _want in (("None. No lawyer has drafted or reviewed any version", True),
                          ("Independent counsel reviewed this version; report gives the scope and findings", True),
                          ("弁護士のレビューを受けた。対象版と報告書の所在を記す", True),
                          ("", False), (" \t ", False), ("—", False)):
        if bool(re.search(_legal463, _value)) != _want:
            _bad463.append("legal-review 開示の正負対照が失敗 (不在を必須にせず、空欄は認めない)")
    _bad463.extend(f"要件表の出所対照: {_case}" for _case in requirement_source_failures())
    # #6019 (2026-12-01・書き直し 2026-12-03): 同じ必須項目に複数の行が在ると、旧版は 1 行が満たせば緑 (§B.0) か、辞書の先勝ちで
    #   後の行を消していた (463b)。矛盾する 2 つの答え (「レビューなし」と「独立弁護士がレビュー済み」) を 1 つの回答済みに畳まない
    _bad463.extend(f"材料行の一意性の対照が失敗: {_case}" for _case in requirement_row_failures())
    if _i463 < 0 or _j463 < 0:
        _bad463.append("§B.0 (Facts for the owner's message) / §B.1 の見出しが見つからない (材料と参考資料の境界が失われている)")
    else:
        _b0 = _t463[_i463:_j463]
        _rows463 = [[_c.strip() for _c in re.split(r"(?<!\\)\|", _l.strip())[1:-1]] for _l in _b0.splitlines()
                    if _l.startswith("| ") and not _l.startswith(("| OSI asks for", "| :--"))]
        _miss463 = []
        for _n, _left, _fact in _req463:
            _hit = [_r for _r in _rows463 if len(_r) >= 2 and re.search(_left, _r[0], re.I)]
            if not _hit or not any(submission_fact_matches(_r[1], _fact) for _r in _hit):
                _miss463.append(_n)
        if _miss463:
            _bad463.append(f"§B.0 の材料の表に OSI 要求項目の行が無いか、事実の列が空: {_miss463}")
        # 版の宣言はコメントを除く前の原文から、添付元は表示される回答から読む。
        _targets = re.findall(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", _raw463)
        _label = next(left for name, left, _ in _req463 if name == "attachment")
        if len(_targets) != 1:
            _bad463.append("§B.0 の添付元を照合する SUBMISSION-TARGET が一意でない")
        elif any(not attachment_source_matches(row[1], _targets[0]) for row in _rows463
                 if len(row) >= 2 and re.search(_label, row[0], re.I)):
            _bad463.append(f"§B.0 の添付元は最初のコード片に `LICENSES/{_targets[0]}.txt` を置き、続けて below the line of 80 hyphens と指定する")
        _dup463 = duplicate_requirement_rows(_rows463, [(_n, _left) for _n, _left, _fact in _req463], flags=re.I)
        if _dup463:
            _bad463.append(f"§B.0 の材料の表で同じ必須項目に複数の行がある (答えを一つに整理する): {_dup463}")
    # ── 463b: 申請日の 1 枚 (SUBMISSION-MATERIALS.md) の要件表が、各要件の行を持つこと ──
    #   §B.0 は 1.0 向けの文面で、申請の日に実際に使うと宣言されているのは
    #   `SUBMISSION-MATERIALS.md` の要件表 (「申請の日に使うのはこの 1 枚」)。そちらはどれかの行が
    #   消えても何も鳴らなかった —— #77 と同じ「答えが無い項目ほど静かに落ちる」class
    #   (2026-11-01・portfolio-25 の提案)。行見出しの語は 25 と合わせて決めた (変えるならここも)。
    #   事実の列が空の行も欠落として数える (見出しだけ残して中身が消える形を止める)。
    #   「提出する人」は 2026-12-28 に足した: process ページの must (自然人) が箇条の外に在り、表から落ちていた (§1.76 の訂正)。
    _sm463 = ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md"
    _rows463b = ("件名", "名前と版", "本文", "新規か legacy か", "OSD 準拠の明言", "OSD 3",
                 "OSD 5・6", "OSD 9", "使っているプロジェクト", "提出する人", "steward と連絡先",
                 "SPDX / ScanCode 識別子", "第三者の承認", "提案する tag", "gap（",
                 "最も近い承認済みライセンス", "法的レビュー", "来歴", "利益相反")
    if not _sm463.exists():
        _bad463.append("463b: LICENSES/SUBMISSION-MATERIALS.md が無い (申請日の 1 枚)")
    else:
        # 要件表 (`| 項目 | 事実…` の見出しの表) の中だけを読む (2026-11-12・監査 #37 の隣): 旧版は file の全表の
        #   行を読み、要件表の行を消しても別の表の同じ語で始まる行が代わりを務めうる形だった。見出しが
        #   読めなければ RED。事実の列は、字 (英数字・かな・漢字) を 1 つも持たなければ空と数える ——
        #   旧版は空文字列だけを空とし、事実を「—」にした行を事実ありと数えた (監査 #37)
        _ls463b = requirement_source(_sm463.read_text(encoding="utf-8")).splitlines()
        _h463b = next((_k for _k, _ln in enumerate(_ls463b) if re.match(r"^\|\s*項目\s*\|\s*事実", _ln)), None)
        _tbl463b = []  # 辞書の先勝ちで同じ見出しの後の行を消さない (#6019)
        for _ln in (_ls463b[_h463b + 2:] if _h463b is not None else []):
            if not _ln.lstrip().startswith("|"):
                break
            _cells = [_c.strip().strip("\u3000").strip() for _c in _ln.strip().strip("|").split("|")]
            if len(_cells) >= 2:
                _tbl463b.append(_cells[:2])
        _lack463b = [_r for _r in _rows463b
                     if not any(_k.startswith(_r) and re.search(r"[0-9A-Za-z\u3040-\u30ff\u4e00-\u9fff]", _v)
                                for _k, _v in _tbl463b)]
        if _h463b is None:
            _bad463.append("463b: SUBMISSION-MATERIALS.md に要件表の見出し (| 項目 | 事実…) が無い (読めないまま黙らせない)")
        elif _lack463b:
            _bad463.append(f"463b: SUBMISSION-MATERIALS.md の要件表に行が無い (または事実が空): {_lack463b}")
        _dup463b = duplicate_requirement_rows(_tbl463b, [(_r, '^' + re.escape(_r)) for _r in _rows463b])
        if _dup463b:
            _bad463.append(f"463b: SUBMISSION-MATERIALS.md の要件表で同じ必須項目に複数の行がある: {_dup463b}")
    return _bad463, len(_req463), len(_rows463b)

