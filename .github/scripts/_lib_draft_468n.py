#!/usr/bin/env python3
"""_lib_draft_468n.py — Check 468 の 468n / 468s / 468 (定義語) / 468 (§0d) の本体 (草案の冒頭の変更一覧が直前の凍結版との差分の
すべてを述べること・CHANGELIST の変更表の語数・定義語の使い先・提出の材料 §0d)。

checks_license_draft.py から無改変で移した (2026-12-04・機械層・この module が advisory の予算 900 にちょうど達し、次に 468 を触る
PR が ADVISORY を足す形だった)。字下げを 1 段浅くしたほかは文を変えていない。呼び手は 468 の本体で、返り値の 2 つ (箇条のまとまり・
定義語の使用回数) は 468 の OK の行が数を出すのに使う。
"""
from __future__ import annotations

import re

from _lib_draft_counts import (bullet_components, changelist_table_total, clause_map, clause_map_bad, defined_term_uses,
                               materials_0d_mismatches)


def changes_faces(ROOT, _dr468, _t468, _sep468):
    """(問題の文, 468n の箇条のまとまり, 定義語の使用回数)。"""
    _bad468, _comps468nb, _uses468d = [], [], {}
    # ── 468n: 冒頭の変更一覧が、直前の凍結版との差分のすべてを述べていること ──────────────
    #   portfolio-25 が 2026-11-01 に手で回した「自己記述」レンズの機械化。草案の冒頭は「一覧が差分の
    #   すべて」と宣言するが、468 は合計語数しか見ておらず、**確定日に箇条を 1 つ書き落とすと静かに
    #   消える**。(a) 直前の凍結版から本文の語の列が変わった条は、どれかの箇条に "Section X.Y" として
    #   現れる (版番号だけの置換は免除) / (b) 箇条が申告する "(+N words" / "(-N word" の合計 =
    #   草案の申告語数 − 前版の本文語数。前版は「草案より小さい版のうち、冒頭で FROZEN TEXT を名乗る最新」
    #   から導出する (版移行で自動追従・Check 468 の草案 path と同じ規律)。
    _mv468n = re.match(r"ACD-(\d+)\.(\d+)-DRAFT\.txt$", _dr468.name)
    if _mv468n:
        _dv468n = (int(_mv468n.group(1)), int(_mv468n.group(2)))
        _prev468n = None
        for _p468n in sorted((ROOT / "LICENSES").glob("ACD-*.txt")):
            _mp = re.match(r"ACD-(\d+)\.(\d+)\.txt$", _p468n.name)
            if not _mp or (int(_mp.group(1)), int(_mp.group(2))) >= _dv468n:
                continue
            if "FROZEN TEXT" not in _p468n.read_text(encoding="utf-8").split("\n", 1)[0]:
                continue
            if _prev468n is None or (int(_mp.group(1)), int(_mp.group(2))) > _prev468n[0]:
                _prev468n = ((int(_mp.group(1)), int(_mp.group(2))), _p468n)
        if _prev468n:
            _pv468n = f"{_prev468n[0][0]}.{_prev468n[0][1]}"
            _dvs468n = f"{_dv468n[0]}.{_dv468n[1]}"
            _ptxt468n = _prev468n[1].read_text(encoding="utf-8")
            _pbody468n = _ptxt468n.split(_sep468, 1)[1] if _sep468 in _ptxt468n else _ptxt468n
            _dbody468n = _t468.split(_sep468, 1)[1] if _sep468 in _t468 else _t468
            _rx468n = r"^  (\d+\.\d+)\s+(.*?)(?=^  \d+\.\d+\s|^\d+\.\s|\Z)"
            _pc468n = {k: " ".join(v.split()) for k, v in re.findall(_rx468n, _pbody468n, re.M | re.S)}
            _dc468n = {k: " ".join(v.split()) for k, v in re.findall(_rx468n, _dbody468n, re.M | re.S)}
            _changed468n = [k for k in sorted(set(_pc468n) | set(_dc468n), key=lambda x: tuple(map(int, x.split("."))))
                            if _pc468n.get(k, "") != _dc468n.get(k, "")
                            and _pc468n.get(k, "").replace(_pv468n, _dvs468n) != _dc468n.get(k, "")]
            _hdr468n = _t468.split(_sep468, 1)[0]
            _bul468n = "\n".join(re.split(r"\n    \* ", _hdr468n)[1:])
            # **空白を正規化してから読む (2026-11-01・portfolio-25 の指摘)**: 468l が 80 桁での折り返しを
            #   求めるので、"(+5 words.)" が "(+5" / "words.)" の 2 行に割れ、"Section" と "6.5" も行を
            #   またぐ。行のまま読むと申告も名指しも取りこぼす (bb が E44 の箇条を折り返して実際に RED)。
            #   申告の正規表現は "(+" / "(-" で始まるものだけを拾うので、本文の "(Section 6.5)" のような
            #   括弧は正規化しても拾わない。
            _bul468n = " ".join(_bul468n.split())
            _hdrn468n = " ".join(_hdr468n.split())
            _named468n = set(re.findall(r"Section (\d+\.\d+)", _bul468n))
            # 「Sections 1.1 to 1.12」は端と間の条を全部名指す (2026-11-24: 全条を書き直す版では 1 箇条が範囲で名指す)
            for _a468n, _f468n, _l468n in re.findall(r"\b(\d+)\.(\d+) (?:to|through) \1\.(\d+)\b", _bul468n):
                _named468n |= {f"{_a468n}.{_i}" for _i in range(int(_f468n), int(_l468n) + 1)}
            # 番号を総替えした版 (CLAUSE-MAP が在る版) では、次版に無い前版の条は対応表が行き先を述べる (2026-11-24・議題 15)
            try:
                _map468n = clause_map(ROOT / "LICENSES", _pv468n, _dvs468n)
            except (OSError, ValueError) as _e468n:
                _map468n = {}
                _bad468.append(f"468n: {_e468n}")
            _bad468 += clause_map_bad(_map468n, _pc468n, _dc468n) if _map468n else []
            _moved468n = {k for k in _pc468n if k not in _dc468n and k in _map468n}
            _unlisted468n = [k for k in _changed468n if k not in _named468n and k not in _moved468n]
            if _unlisted468n:
                _bad468.append(f"468n: ACD-{_pv468n} から本文が変わったのに冒頭の変更一覧が名指さない条: "
                               f"{['§' + k for k in _unlisted468n]} (一覧は差分のすべてだと宣言している)")
            _sum468n = sum(int(_s + _n) for _s, _n in re.findall(r"\(([+-])(\d+) words?\b", _hdrn468n))
            _mw468n = re.search(r"This draft: ([\d,]+) words", _t468)
            if _mw468n:
                _diff468n = int(_mw468n.group(1).replace(",", "")) - len(_pbody468n.split())
                if _sum468n != _diff468n:
                    _bad468.append(f"468n: 変更一覧の語数申告の合計 {_sum468n:+d} が、申告語数 − ACD-{_pv468n} の本文語数 "
                                   f"({_diff468n:+d}) と一致しない (箇条の書き落とし・申告の誤り)")
                # ── 468n (箇条ごと): 申告は箇条のまとまりごとにも本文の差に一致する (2026-11-15・9b) ──
                #   合計の 1 本の等式は、§1.2 と §4.2 の申告を入れ替えても緑だった。数え方と理由は
                #   _lib_draft_counts.bullet_components (この module が予算 900 を越えたので本体を移した)
                _comps468nb, _b468nb = bullet_components(_hdr468n, _pc468n, _dc468n, set(_changed468n),
                                                         _pbody468n, _dbody468n, _pv468n, frozenset(_moved468n))
                _bad468.extend(_b468nb)
                # ── 468s: CHANGELIST の変更表の「費用（語）」列の合計も同じ差に一致する ─────────
                #   portfolio-25 の提案 (2026-11-03)。468n は草案冒頭の申告しか見ず、変更表は
                #   手で足し引きされる (同日だけで行 6 つ追加・既存行 1 つの値変更) ので、書き忘れると
                #   黙ってずれる。対象は「## 表」から「## errata 由来」まで。読めないセルは error にする
                _cl468s = ROOT / "LICENSES" / f"ACD-{_dvs468n}-CHANGELIST.md"
                _t468s = changelist_table_total(_cl468s)
                if _t468s is None:
                    _bad468.append(f"468s: {_cl468s.name} に「## 表」〜「## errata 由来」の区間が無い (変更表を照合できない)")
                elif _t468s[2] or _t468s[1] != _diff468n:
                    _bad468.append(f"468s: {_cl468s.name} の変更表 {_t468s[0]} 行の語数合計 {_t468s[1]:+d} が "
                                   f"申告語数 − ACD-{_pv468n} の本文語数 ({_diff468n:+d}) と一致しない、または"
                                   f"語数を読めない行がある {_t468s[2]} (行の書き忘れ・値の更新漏れ)")
                # ── 468 (定義語): 定義した語が、定義した条の外で使われている (2026-11-15・9b) ──────
                #   語を外す試作が続くので、使い先の無い定義が残りうる。本体は _lib_draft_counts.defined_term_uses
                _uses468d, _b468d = defined_term_uses(_dc468n)
                _bad468.extend(_b468d)
                # ── 468 (§0d): 提出の材料 §0d の「狭めたと読まれうる箇所」の表が前提にする草案の状態 (2026-11-15・50 の提案) ──
                #   本体は _lib_draft_counts.materials_0d_mismatches
                _sm468d = ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md"
                #   §0d は提出対象の材料なので、提出対象 (凍結した版) の条に当てる (2026-11-24: 作業中の草案に当てると、草案の
                #   番号を総替えした日に、動いていない 1.4 の材料が鳴る)
                from _lib_dossier import submission_target_version
                _tgt468d = ROOT / "LICENSES" / f"ACD-{submission_target_version(ROOT / 'LICENSES')}.txt"
                _tc468d = {k: " ".join(v.split()) for k, v in re.findall(_rx468n, _tgt468d.read_text(encoding="utf-8"), re.M | re.S)}
                _n4680d, _b4680d = materials_0d_mismatches(_sm468d.read_text(encoding="utf-8") if _sm468d.exists() else "", _tc468d)
                _bad468.extend(_b4680d)
    return _bad468, _comps468nb, _uses468d
