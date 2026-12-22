r"""errata.md の冒頭の自己申告 (件数と、閉じた番号の一覧) を、その下の表と照らす (Check 460 の face (l) と (v) の本体)。

2026-12-22 に checks_license_self_reporting.py (予算 875/875) から無改変で移した (名の置き換えだけ: `_et_l` → `et`、
`_NUM_WORDS` → 引数 `num_words`、`closure_matches` → 引数 `matches`、`_bad460.append` → face ごとの返り値)。
誤りは呼び手が face のコメントの下で `_bad460.append` する —— Check 469 (a) は face の区間の append を数え、
`_FaceTagged460` は append を呼んだ行で face を決めるので、append は呼び手に残す。
`matches` を引数にするのは、`_lib_errata_closure.py --self-test` が呼び手の module の `closure_matches` を
旧い意味へ差し替えて (v) を回すため (lib が自分で import すると差し替えが効かず、対照が黙る)。

>>> rows = "| E1 | a | b | c | 1.5 草案で閉じた |\n| E2 | a | b | c | open |\n"
>>> head = "**Two items are recorded.**\n**One of them (E1) are closed in 1.5.** E2 remains open.\n"
>>> from _lib_errata_closure import closure_matches
>>> errata_head_failures(head + rows, {"one": 1, "two": 2}, closure_matches)
([], [])
>>> errata_head_failures(head.replace("Two", "Three") + rows, {"one": 1, "two": 2, "three": 3}, closure_matches)[0]
['errata.md の冒頭 件数申告: 申告 Three (3) / 実測 2']
>>> print(errata_head_failures(head.replace("(E1)", "(E2)") + rows, {"one": 1, "two": 2}, closure_matches)[1][0])
(v) errata.md 冒頭の閉じた番号一覧が表と食い違う: 一覧にだけ在る ['E2'] / 表で閉じているのに一覧に無い ['E1']
"""
from __future__ import annotations

import re


def errata_head_failures(et: str, num_words: dict, matches) -> tuple[list[str], list[str]]:
    """errata の本文 et の冒頭を表と照らし、(face (l) の誤り, face (v) の誤り) を返す。"""
    bad_l: list[str] = []
    bad_v: list[str] = []
    _rows_l = len(re.findall(r"^\| (E\d+) \|", et, re.M))
    _WORDS_L = num_words

    def _word2int_l(_w):
        """**綴りの上限は、Check 自身が持っていた scale 天井だった。**
        2026-09-17 に "Twenty-one" で発火した ——正規表現 `[A-Za-z]+` が
        **ハイフンの後ろの "one" だけを掴み、21 を 1 と読んだ。**
        **誤りの向きが最悪** (申告が実測より小さいと「網羅していない」と自白する形になる)
        なので、**十の位 + 一の位の合成**を扱えるようにした。"""
        _w = _w.lower()
        if _w.isdigit():
            return int(_w)
        if "-" in _w:
            _a, _b = _w.split("-", 1)
            if _a in _WORDS_L and _b in _WORDS_L:
                return _WORDS_L[_a] + _WORDS_L[_b]
            return None
        return _WORDS_L.get(_w)

    _m_l = re.search(r"\*?\*?([A-Za-z]+(?:-[A-Za-z]+)?|\d+)\*?\*? items are recorded", et)
    if not _m_l:
        bad_l.append("errata.md: 冒頭の件数申告 (\"N items are recorded\") が見つからない")
    else:
        _raw_l = _m_l.group(1)
        _decl_l = _word2int_l(_raw_l)
        if _decl_l is None:
            bad_l.append(f"errata.md: 件数の語 {_raw_l!r} を解釈できない")
        elif _decl_l != _rows_l:
            bad_l.append(f"errata.md の冒頭 件数申告: 申告 {_raw_l} ({_decl_l}) / 実測 {_rows_l}")
    # (v) 冒頭の「N of them (E1, …) are closed in …」の一覧 ↔ 各行が「閉じた」と述べるか
    _mv460 = re.search(r"\*\*([A-Za-z]+(?:-[A-Za-z]+)?|\d+) of them \(([^)]*)\) are closed in([^\n]*)", et)
    if not _mv460:
        bad_v.append("(v) errata.md 冒頭に「N of them (E…) are closed in」の一覧が無い")
    else:
        _lst460v = [x.strip() for x in _mv460.group(2).split(",") if x.strip()]
        _cls460v = set()
        for _ln460v in et.split("\n"):
            _mr460v = re.match(r"^\| (E\d+) \|", _ln460v)
            if _mr460v:
                # 状態は第 4 列 (後継版が何をしたか) と第 5 列 (重大度) に書かれる
                _st460v = " ".join(c for c in _ln460v.strip().strip("|").split("|")[3:])
                if matches(r"で閉じた|[Cc]losed in (?:the )?(?:frozen )?1\.\d", _st460v):
                    _cls460v.add(_mr460v.group(1))
        if len(_lst460v) != len(set(_lst460v)):
            bad_v.append("(v) errata.md 冒頭の閉じた番号一覧に重複がある")
        if set(_lst460v) != _cls460v:
            bad_v.append(
                f"(v) errata.md 冒頭の閉じた番号一覧が表と食い違う: 一覧にだけ在る {sorted(set(_lst460v) - _cls460v)} / "
                f"表で閉じているのに一覧に無い {sorted(_cls460v - set(_lst460v))}")
        if _word2int_l(_mv460.group(1)) != len(_lst460v):
            bad_v.append(f"(v) errata.md 冒頭の「{_mv460.group(1)} of them」が一覧の {len(_lst460v)} 件と食い違う")
        _open460v = {m for m in re.findall(r"^\| (E\d+) \|", et, re.M)} - _cls460v
        _miss460v = sorted(e for e in _open460v if not re.search(r"\b" + e + r"\b", _mv460.group(3)))
        if _miss460v:
            bad_v.append(f"(v) errata.md 冒頭が、閉じていない行 {_miss460v} を一覧の後で名指ししていない")
    return bad_l, bad_v
