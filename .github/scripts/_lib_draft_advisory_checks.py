"""Check 468af・468ag・468ah (どれも ADVISORY) の本体 (checks_license_draft.py から分けた・2026-12-10・機械層)。

**なぜ分けたか**: 3 つを足して checks_license_draft.py が 924 行になり、Check 52 の advisory (900) を越えた。予算を上げて黙らせず
(CLAUDE.md §7 の教訓 (8))、byte のまま関数へ移した。判定と文は変えない。呼ぶ側は 468ab の平らにした条 (_flat468ab) と作業中の
草案の path (_dr468) と check を渡す。
"""
from __future__ import annotations


def run(check, _flat468ab: dict, _dr468) -> None:
    # ── 468af: 互いを例外として名指す 2 つの条が無い (2026-12-10・ADVISORY・議題 108 の T192 (a′) の反例) ──
    #   型の定義は scan_draft_ambiguity.exception_cycles (道具と Check が同じ関数)。他人の PR を止めうる BLOCKING は合議にかける決まりなので ADVISORY
    from scan_draft_ambiguity import exception_cycles as _ec468af
    _cyc468af = _ec468af(_flat468ab)
    # 自己対照 (無いと黙る gate にしない): 議題 108 の T192 (a′) の形を拾い、(a) の形を拾わないこと
    _ctl468af = (_ec468af({"10.2": "Except as to a statement that Section 10.4 describes, a notice adds nothing.",
                           "10.4": "Each person applies it, other than as Section 10.2 states."}) == [("10.2", "10.4")]
                 and not _ec468af({"10.2": "Except as to a statement that Section 10.4 describes, a notice adds nothing.",
                                   "10.4": "Each person applies it, other than to material passed on; see Section 10.2."})
                 # 列の後ろの番号 (2026-12-10 の #8408 の直し): *Sections 2.3, 2.5(d), and 7.2* の 7.2 との輪も拾う
                 and _ec468af({"6.1": "Nothing is implied, except as Sections 2.3, 2.5(d), and 7.2 state.",
                               "7.2": "It binds successors, other than as Section 6.1 states."}) == [("6.1", "7.2")])
    check(
        not _cyc468af and _ctl468af,
        "Check 468af: 草案に、互いを例外として名指す 2 つの条 (例外の輪) が無い (自己対照: T192 (a′) の形を拾い (a) の形を拾わない)",
        (f"Check 468af (ADVISORY): 互いを例外として名指す条の組: {_cyc468af} —— どちらの例外が先に効くかを本文が決めない。片方の例外を、"
         "相手の条を名指さない語 (例外にする場面そのもの) で書け (scan_draft_ambiguity.py の (s))" if _ctl468af else
         "Check 468af (ADVISORY): 自己対照が通らない —— exception_cycles が T192 (a′) の輪か列の後ろの番号との輪を拾わないか、(a) の形を輪と数える。"
         "scan_draft_ambiguity.EXCEPTION を直せ"),
        blocking=False,
    )

    # ── 468ag: 主表で草案へ入れた試作が、作業中の版の逐条リファレンスに出る (2026-12-10・ADVISORY・統合の依頼) ──
    #   本体は _lib_clause_reference (doctest を自己対照に回す —— 無いと黙る gate にしない)
    import doctest as _dt468ag
    import _lib_clause_reference as _cr468ag
    _ref468ag = _dr468.with_name(_dr468.name.replace("-DRAFT.txt", "-CLAUSE-REFERENCE-DRAFT.md"))
    _cl468ag = "".join(_p.read_text(encoding="utf-8") for _p in sorted(_dr468.parent.glob(_dr468.name.replace("-DRAFT.txt", "-CHANGELIST*.md"))))
    _miss468ag = _cr468ag.missing_trials(_cl468ag, _ref468ag.read_text(encoding="utf-8")) if _ref468ag.exists() else None
    _self468ag = _dt468ag.testmod(_cr468ag, verbose=False).failed == 0
    _n468ag = sum(len(_v) for _v in _cr468ag.adopted_trials(_cl468ag).values())
    check(
        _self468ag and _miss468ag == {},
        f"Check 468ag: 主表で草案へ入れた試作 {_n468ag} 件 (T 番号) がすべて {_ref468ag.name} に出る",
        ("Check 468ag (ADVISORY): _lib_clause_reference の doctest が失敗 (主表の行か逐条の冊の読み方が壊れた)" if not _self468ag else
         f"Check 468ag (ADVISORY): {_ref468ag.name} が無い (作業中の版の逐条の下書き)" if _miss468ag is None else
         f"Check 468ag (ADVISORY): 主表で草案へ入れたのに逐条の冊に無い試作 (議題: T): "
         + "; ".join(f"議題 {_a}: " + "・".join("T" + _t for _t in _ts) for _a, _ts in _miss468ag.items())
         + "。逐条の冊の頭は「草案の条文を変える commit は、この表の行も直す」と言う —— 採用の PR で行を足す"),
        blocking=False,
    )

    # ── 468ah: 免責の例外の行為の型に当たらない Dedicator の肯定の約束が無い (2026-12-10・ADVISORY・5 回目の読みの 4 席) ──
    #   型の定義は scan_draft_ambiguity.affirmative_gaps。自己対照 (無いと黙る gate にしない) を同じ枝で回す
    from scan_draft_ambiguity import affirmative_gaps as _ag468ah
    _lim468ah = "THE DEDICATOR IS NOT LIABLE UNDER THIS DEDICATION, except liability for asserting a claim in breach of Section 2.5."
    _ctl468ah = (bool(_ag468ah({"2.5": "The Dedicator will identify the rights it assigned.", "8.2": _lim468ah}))
                 and not _ag468ah({"10.4": "That Dedicator will identify it. That undertaking binds that Dedicator, is subject to Section 8.",
                                   "8.2": _lim468ah}))
    _hit468ah = _ag468ah(_flat468ab)
    from scan_draft_ambiguity import affirmative_promises as _ap468ah
    _all468ah = _ap468ah(_flat468ab)
    _ord468ah = sorted({_k for _k, _v, _c, _s in _all468ah if _c == "order"})
    check(
        _ctl468ah and not _hit468ah,
        f"Check 468ah: 草案の Dedicator の肯定の約束 {len(_all468ah)} 件は、免責の例外の行為の型に当たるか、Section 8 に服すると言う "
        f"(うち履行の命令の文 —— 8.2 does not limit an order to perform —— で受けた約束の条: {_ord468ah})",
        (f"Check 468ah (ADVISORY): 免責の例外の行為の型 (主張・行使・授権・助力・義務・留保・譲渡・許諾) に当たらない肯定の約束: "
         f"{[(_k, 'will ' + _v) for _k, _v, _s in _hit468ah]} —— 例外の列が条を名指していても、例外は行為の責任だけを外すので、"
         "この約束の違反 (不作為) は免責の内に残る。免責の例外にその約束の肢を足すか、約束の条が Section 8 に服すると語で言う"
         if _ctl468ah else "Check 468ah (ADVISORY): 自己対照が通らない —— scan_draft_ambiguity.affirmative_gaps の読み方が壊れた"),
        blocking=False,
    )
