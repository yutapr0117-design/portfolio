"""Check 468af・468ag・468ah (どれも ADVISORY) の本体 (checks_license_draft.py から分けた・2026-12-10・機械層)。

**なぜ分けたか**: 3 つを足して checks_license_draft.py が 924 行になり、Check 52 の advisory (900) を越えた。予算を上げて黙らせず
(CLAUDE.md §7 の教訓 (8))、byte のまま関数へ移した。判定と文は変えない。呼ぶ側は 468ab の平らにした条 (_flat468ab) と作業中の
草案の path (_dr468) と check を渡す。
"""
from __future__ import annotations

import re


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
                                   "8.2": _lim468ah})
                 # 否定の約束 (*covenants to make none*) は肯定の約束でない (2026-12-14・議題 117 の T371)
                 and not _ag468ah({"3.1": "The Dedicator makes no Reservation, and covenants to make none.", "8.2": _lim468ah}))
    _hit468ah = _ag468ah(_flat468ab)
    from scan_draft_ambiguity import affirmative_promises as _ap468ah
    _all468ah = _ap468ah(_flat468ab)
    _ord468ah = sorted({_k for _k, _v, _c, _s in _all468ah if _c == "order"})
    _gen468ah = sorted({_k for _k, _v, _c, _s in _all468ah if _c == "general"})  # 一般の文だけが受ける約束 (後で足した約束も黙ってここへ入る)
    check(
        _ctl468ah and not _hit468ah,
        f"Check 468ah: 草案の Dedicator の肯定の約束 {len(_all468ah)} 件は、免責の例外の行為の型に当たるか、Section 8 に服すると言う "
        f"(うち履行の命令の文 —— 8.2 does not limit an order to perform —— で受けた約束の条: {_ord468ah}"
        + (f"・免責の条の一般の文だけが受ける約束の条: {_gen468ah} —— 新しく足した約束もここへ黙って入るので、増えたら読む" if _gen468ah else "") + ")",
        (f"Check 468ah (ADVISORY): 免責の例外の行為の型 (主張・行使・授権・助力・義務・留保・譲渡・許諾) に当たらない肯定の約束: "
         f"{[(_k, 'will ' + _v) for _k, _v, _s in _hit468ah]} —— 例外の列が条を名指していても、例外は行為の責任だけを外すので、"
         "この約束の違反 (不作為) は免責の内に残る。免責の例外にその約束の肢を足すか、約束の条が Section 8 に服すると語で言う"
         if _ctl468ah else "Check 468ah (ADVISORY): 自己対照が通らない —— scan_draft_ambiguity.affirmative_gaps の読み方が壊れた"),
        blocking=False,
    )


def stray_bullets(text: str) -> list[tuple[int, str]]:
    r"""§19 (一意に定める記録) の区域 (`## 19.` から次の `## ` まで) で、`- §` で始まらない箇条 (`-`・`*`・`+`・番号・字下げした
    子項目) の (行番号, 頭)。冊の行の形 (`- §x.y | 別の読み: … | 一意/試作/法の側 | 根拠: …`) でない箇条は、reading_rows が `^- §` の
    行しか見ないので数えられず「形に合わない」とも出ない (2026-12-11・統合の指摘: 外の AI の 25 本が既存の行の下に字下げした子項目
    `  - **題。** 本文 [法源](…)` を足していた —— 無いと黙る型)。

    >>> stray_bullets("## 19. x\n### 19.1 y\n- §2.3 | 別の読み: a | 一意 | 根拠: b\n  - **題。** 本文\n* 外\n## 20. z\n- 外の区域\n")
    [(4, '- **題。** 本文'), (5, '* 外')]
    """
    out, inside = [], False
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            inside = line.startswith("## 19.")
            continue
        if inside and re.match(r"\s*(?:[-*+]|\d+[.)])\s", line) and not line.startswith("- §"):
            out.append((i, line.strip()[:80]))
    return out


def run_stray(check, _dr468) -> None:
    """Check 468ai (ADVISORY): 作業中の版の UNIQUE-READING の §19 の区域に、行の形でない箇条が無い。自己対照を同じ枝で回す。"""
    ur = _dr468.with_name(_dr468.name.replace("-DRAFT.txt", "-UNIQUE-READING.md"))
    ctl = stray_bullets("## 19. x\n- §1.1 | 別の読み: a | 一意 | 根拠: b\n  - 子\n") == [(3, "- 子")]
    hits = stray_bullets(ur.read_text(encoding="utf-8")) if ur.exists() else None
    check(
        ctl and hits == [],
        f"Check 468ai: {ur.name} の §19 の区域の箇条は、どれも冊の行の形 (- §x.y | 別の読み: … | 根拠: …) で始まる",
        ("Check 468ai (ADVISORY): 自己対照が通らない —— stray_bullets の読み方が壊れた" if not ctl else
         f"Check 468ai (ADVISORY): {ur.name} が無い" if hits is None else
         f"Check 468ai (ADVISORY): {ur.name} の §19 の区域に、冊の行の形でない箇条が {len(hits)} 行: {hits[:4]} —— "
         "measure_legal_uncertainty.reading_rows は `- §` の行しか数えないので、ここに書いた読みは数えられない。行の形に書き直す"),
        blocking=False,
    )


def run_antecedent(check, _flat468ab) -> None:
    """Check 468aj (ADVISORY): 先行詞の名詞 *person* の無い文で *that person* を使わない (scan_draft_ambiguity の (w))。自己対照つき。"""
    from scan_draft_ambiguity import orphan_that_person
    ctl = (orphan_that_person({"2.4": "Everyone holds it, whether or not that person has received it."}) != []
           and orphan_that_person({"2.4": "Each person holds it, whether or not that person has received it."}) == [])
    hits = orphan_that_person(_flat468ab)
    check(
        ctl and not hits,
        "Check 468aj: 草案の *that person* は、どれも同じ文に先行詞の名詞 *person* を持つ",
        ("Check 468aj (ADVISORY): 自己対照が通らない —— orphan_that_person の読み方が壊れた" if not ctl else
         f"Check 468aj (ADVISORY): 先行詞の名詞 *person* の無い文で *that person* を使う: {[(k, h[:70]) for k, h in hits]} —— "
         "*everyone* / *anyone* を *that person* で受けると、1.12 の *\"person\" includes an entity* が及ぶかで読みが割れる (issue 8640)"),
        blocking=False,
    )


def run_mixed_coordination(check, _flat468ab) -> None:
    """Check 468an (ADVISORY): 草案の 1 つの句の中に *X and Y or Z* が無い (scan_draft_ambiguity の (u)・議題 125)。自己対照つき。"""
    from scan_draft_ambiguity import mixed_coordination_hits
    ctl = (mixed_coordination_hits({"10.1": "a notice giving its name and version or the identifier"}) != []
           and mixed_coordination_hits({"10.1": "a notice that names it by name and version, or that bears the identifier"}) == [])
    hits = mixed_coordination_hits(_flat468ab)
    check(
        ctl and not hits,
        "Check 468an: 草案の 1 つの句の中に *X and Y or Z*（and と or の混在）は無い",
        ("Check 468an (ADVISORY): 自己対照が通らない —— mixed_coordination_hits の読み方が壊れた" if not ctl else
         f"Check 468an (ADVISORY): 1 つの句の中の *X and Y or Z* が {len(hits)} 件: {[(k, h[-70:]) for k, h in hits[:4]]} —— "
         "(X and Y) or Z か X and (Y or Z) かで割れる。カンマ・2 つ目の関係詞・限定詞でまとまりを閉じるか、どちらに読んでも効果が同じことを"
         "確かめて issue 9004 に「割れた / 効果は同じ / 誤検出」で記録する (議題 125)"),
        blocking=False,
    )



# 型 (v) の当たりのうち、いまの作業中の版では直さないと決めたもの (節, 当たりの句) → 理由。直したら行を消す (消し忘れは鳴る)。
#   鍵は条の字 (節と当たりの句) で、版の名を持たない —— 次版の草案は前の版の byte の写しで開くので、開く PR でも同じ鍵で合い、
#   行を写す手順は要らない (議題 151 の統合の条件 (a))。行には出口を 2 つ書く: 次版の草案で直す / 直さないなら、どちらに読んでも
#   効果が同じことを issue 9004 の形で記録して閉じる (同 (b))。1.6 草案は門の pin の下 (ACD-1.6-GATE.md・2026-12-18 から 7 日) で、
#   本文を直すと 7 日が初めからになるので直さない (同 (c))
#   なぜ ADVISORY に値するか (議題 151 の採掘の条件 (d)): 審査の場で、列の区切りの読みの割れが論点になった記録が 2 つある。
#   - rounds/2019-04-license-review-cal-approval-observed-7of61.txt L110〜L126: Fontana 氏が CAL の Modified Work の列を 2 通りに
#     読んだ (前置詞句がどの項に掛かるか)。L187: McCoy Smith 氏が Oxford comma を使う機会だと返した。
#   - rounds/2026-08-license-review-openmdw-fontana-exhaustion-implied-license-vary-observed.txt L62: McCoy Smith 氏 (2026-08-13・
#     委員長の在任の範囲は _lib_chair_terms) が、", and" の後ろが前の句に掛かるかを "the Oxford comma debate" として問うた
#     (Fontana 氏の返信が引く)。
#   逆側: どちらも問いか勧めで、審査の結論 (承認・却下の理由) にはなっていない。割れが効果を変えるかは場面ごとに読む
LIST_TAIL_REASONS: dict[tuple[str, str], str] = {}


def run_list_tail(check, _flat468ab) -> None:
    """Check 468ao (ADVISORY): 草案の列の最後の項に、列の項とも前置詞の目的語とも読める *with X and Y* が無い (型 (v)・議題 125)。"""
    from scan_draft_ambiguity import list_tail_absorption_hits
    ctl = (list_tail_absorption_hits({"2.6": "omitting the name, modification, translation, combination with other material and model training"}) != []
           and list_tail_absorption_hits({"2.6": "omitting the name, modification, translation, combination with other material, and model training"}) == [])
    hits = list_tail_absorption_hits(_flat468ab)
    open_ = [h for h in hits if h not in LIST_TAIL_REASONS]
    stale = [r for r in LIST_TAIL_REASONS if r not in hits]
    check(
        ctl and not open_ and not stale,
        f"Check 468ao: 草案の列の最後の項に、列の項とも前置詞の目的語とも読める *with X and Y* は無い"
        + (f" (理由の表に {len(hits)} 件: {[k for k, _h in hits]})" if hits else ""),
        ("Check 468ao (ADVISORY): 自己対照が通らない —— list_tail_absorption_hits の読み方が壊れた" if not ctl else
         f"Check 468ao (ADVISORY): 理由の無い当たり {[(k, h[-70:]) for k, h in open_[:4]]} / 当たらなくなった理由の行 "
         f"{[k for k, _h in stale]} —— 直列のカンマを戻すか、どちらに読んでも効果が同じことを確かめて issue 9004 に記録し、"
         "直さないなら _lib_draft_advisory_checks.LIST_TAIL_REASONS に理由を書く。直したら理由の行を消す (議題 125)"),
        blocking=False,
    )

NAMED_SECTION = re.compile(r"((?:\d+\.\d+ の|\d+ 冊目の?|試作の)冊?)\s*((?:§\d+(?:〜§?\d+)?)(?:\s*[・、]\s*§\d+(?:〜§?\d+)?)*)")
MAIN_TABLE_HEAD = "| 対象 | 何を変えるか | なぜ | 費用（語） | 状態 |"


def named_sections_missing(licenses, version: str) -> tuple[int, list[str]]:
    r"""作業版の CHANGELIST の主表が「…の冊 §N」と名指す節のうち、試作の冊に見出し (`## N. `) の無いもの: (名指した節の数, 無い節)。

    本文の予行 (2026-12-24) で、主表が「1.7 の冊 §412」と名指すのに、冊に `## 412.` が無かった (下書きを冊へ移す段を回していなかった)。
    草案・ドシエ・参照の Check はどれも緑のままだった。向きは片方向 (主表 → 冊): 冊に在って主表に無い節は、採らなかった試作で正しい。
    版を名指す形 (「N.M の冊」) はその版の冊の家族 (`ACD-N.M-*CLARITY-TRIAL*.md`) に当て、版を名指さない形 (「7 冊目の」「試作の冊」) は、
    作業版と直前の版の家族に当てる (節の番号は版をまたいで続く)。範囲 (`§262〜§276`) と「・」の列も 1 つずつ開く。

    >>> import tempfile
    >>> from pathlib import Path
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.7-CHANGELIST.md").write_text(MAIN_TABLE_HEAD + "\n|---|---|---|---|---|\n| 2.1 | x | 9.7 の冊 §412（発議 5） | 0 | 入った |\n"
    ...                                                 "| 7.2 | y | 7 冊目の §262〜§264・§281 | −3 | 入った |\n| 9.9 | z | 理由だけ | 0 | 入った |\n\n表の外の 9.7 の冊 §999\n")
    ...     _ = (L / "ACD-9.6-SEVENTH-CLARITY-TRIAL.md").write_text("## 262. a\n\n## 263. b\n\n## 281. c\n")
    ...     _ = (L / "ACD-9.7-FIRST-CLARITY-TRIAL.md").write_text("## 292. d\n")
    ...     a = named_sections_missing(L, "9.7")
    ...     _ = (L / "ACD-9.7-FIRST-CLARITY-TRIAL.md").write_text("## 292. d\n\n## 412. e\n\n## 264. f\n")
    ...     b = named_sections_missing(L, "9.7")
    >>> a
    (5, ['9.7 の冊 §412', '7 冊目の §264'])
    >>> b
    (5, [])
    """
    path = licenses / f"ACD-{version}-CHANGELIST.md"
    if not path.exists():
        return 0, []
    text = path.read_text(encoding="utf-8")
    at = text.find(MAIN_TABLE_HEAD)
    if at < 0:
        return 0, []
    rows = [ln for ln in text[at:].split("\n\n", 1)[0].splitlines()[2:] if ln.startswith("|")]

    def heads(ver: str) -> set[int]:
        return {int(n) for f in licenses.glob(f"ACD-{ver}-*CLARITY-TRIAL*.md") for n in re.findall(r"(?m)^## (\d+)\. ", f.read_text(encoding="utf-8"))}

    major, minor = version.split(".")
    own = heads(version) | (heads(f"{major}.{int(minor) - 1}") if int(minor) > 0 else set())
    named, miss = 0, []
    for row in rows:
        for m in NAMED_SECTION.finditer(row):
            ver = re.match(r"(\d+\.\d+) の", m.group(1))
            have = heads(ver.group(1)) if ver else own
            for lo, hi in re.findall(r"§(\d+)(?:〜§?(\d+))?", m.group(2)):
                for n in range(int(lo), int(hi or lo) + 1):
                    named += 1
                    if n not in have:
                        miss.append(f"{m.group(1)} §{n}")
    return named, miss


def run_named_sections(check, draft) -> None:
    """Check 468ap (ADVISORY): 作業版の CHANGELIST の主表が名指す試作の冊の節が、冊に見出しで在る (本文の依頼・2026-12-24)。"""
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as td:  # 自己対照: 冊に無い節を名指した主表で鳴り、在れば鳴らない (読み方が壊れて黙る形を止める)
        tmp = Path(td)
        (tmp / "ACD-9.7-CHANGELIST.md").write_text(MAIN_TABLE_HEAD + "\n|---|---|---|---|---|\n| 2.1 | x | 9.7 の冊 §412 | 0 | 入った |\n"
                                                   "| 7.2 | y | 7 冊目の §262〜§263 | 0 | 入った |\n", encoding="utf-8")
        (tmp / "ACD-9.6-SEVENTH-CLARITY-TRIAL.md").write_text("## 262. a\n\n## 263. b\n", encoding="utf-8")
        (tmp / "ACD-9.7-FIRST-CLARITY-TRIAL.md").write_text("## 292. d\n", encoding="utf-8")
        ctl = named_sections_missing(tmp, "9.7") == (3, ["9.7 の冊 §412"])
        (tmp / "ACD-9.7-FIRST-CLARITY-TRIAL.md").write_text("## 412. e\n", encoding="utf-8")
        ctl = ctl and named_sections_missing(tmp, "9.7") == (3, [])
    version = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", draft.name).group(1)
    named, miss = named_sections_missing(draft.parent, version)
    check(
        ctl and not miss,
        f"Check 468ap: ACD-{version}-CHANGELIST.md の主表が名指す試作の冊の節 {named} 個は、どれも冊に見出しで在る",
        ("Check 468ap (ADVISORY): 自己対照が通らない —— named_sections_missing の読み方が壊れた" if not ctl else
         f"Check 468ap (ADVISORY): 主表が名指すのに、試作の冊に見出し (`## N. `) の無い節 {len(miss)} 個: {miss[:8]}。"
         "下書きの節を冊へ移す段を回したか、番号を打ち間違えていないかを見る (冊に在って主表に無い節は、採らなかった試作なので鳴らさない)"),
        blocking=False,
    )


def run_purpose(check, _flat468ab) -> None:
    """Check 468ak (ADVISORY): 献呈の目的を言い切る句が 1 つの条だけに在る (scan_draft_ambiguity の (x))。自己対照つき。"""
    from scan_draft_ambiguity import purpose_declarations
    ctl = (len(purpose_declarations({"2.2": "The purpose of this Dedication is x.", "7.1": "that reliance is its purpose."})) == 2
           and purpose_declarations({"9.2": "while preserving its purpose."}) == [])
    hits = purpose_declarations(_flat468ab)
    clauses_ = sorted({k for k, _p in hits})
    check(
        ctl and len(clauses_) <= 1,
        f"Check 468ak: 献呈の目的を言い切る句は {len(clauses_)} つの条だけに在る {clauses_}",
        ("Check 468ak (ADVISORY): 自己対照が通らない —— purpose_declarations の読み方が壊れた" if not ctl else
         f"Check 468ak (ADVISORY): 献呈の目的を言い切る句が {len(clauses_)} つの条に在る: {hits} —— 中身の違う 2 つの *the purpose* が残り、"
         "全ての語に意味を与える読み (against #337) では両方を活かさねばならない。1 つの目的の文へ寄せる (issue 8789)"),
        blocking=False,
    )


def run_ur_trials(check, _dr468) -> None:
    """Check 468al (ADVISORY): CHANGELIST の主表で草案へ入れた試作 (T 番号) が、作業中の版の UNIQUE-READING (§19 の一意に定める記録)
    に出る (468ag と同じ照らし方・本体は _lib_clause_reference)。冊の頭の「条を動かす PR は同じ commit で行を足す」が、議題 94〜102 の
    6 回の採用で守られず 25 件の行が落ちていたのを、ドシエが #8803 で見つけて足した (2026-12-13) —— 落ちたことに誰も気づかなかった型。"""
    import _lib_clause_reference as cr
    ur = _dr468.with_name(_dr468.name.replace("-DRAFT.txt", "-UNIQUE-READING.md"))
    cl = "".join(p.read_text(encoding="utf-8") for p in sorted(_dr468.parent.glob(_dr468.name.replace("-DRAFT.txt", "-CHANGELIST*.md"))))
    miss = cr.missing_trials(cl, ur.read_text(encoding="utf-8")) if ur.exists() else None
    n = sum(len(v) for v in cr.adopted_trials(cl).values())
    check(
        miss == {},
        f"Check 468al: 主表で草案へ入れた試作 {n} 件 (T 番号) がすべて {ur.name} に出る",
        (f"Check 468al (ADVISORY): {ur.name} が無い" if miss is None else
         f"Check 468al (ADVISORY): 主表で草案へ入れたのに UNIQUE-READING に無い試作 (議題: T): "
         + "; ".join(f"議題 {a}: " + "・".join("T" + t for t in ts) for a, ts in miss.items())
         + "。冊の頭は「条を動かす PR は同じ commit で行を足す」と言う —— 採用の PR で §19 の行を足す"),
        blocking=False,
    )


def review_line_shifts(text: str) -> list[str]:
    r"""試作の冊の「**見直し…」の行が、隣の節の試作の語を引いている所 (Check 468am・2026-12-13・本文の頼み)。

    本文の #8826 (議題 113 の見直し) で §178・179・180 の見直しの行が T347・T348・T349 の語になっていた (1 つずれ・ドシエが見つけた)。
    見直しの行の斜体の引用の語 (4 字以上・ありふれた語を除く) と、各節の見直しの行の外の斜体の引用の語の重なりを、自分の節と前後 2 節で数え、
    隣の重なりが 3 語以上で自分の 2 倍を超えるときに名指す (承認済みライセンスの語や別の条の語を引く正当な見直しを拾わない閾値 ——
    2026-12-13 に全 10 冊で当て、ずれの 3 件だけが出た)。

    >>> sec = lambda n, t, body, rev: f"## {n}. {t} —— x\n\n{body}\n\n**見直し**: {rev}\n\n"
    >>> doc = (sec(1, "T1", "*alpha bravo charlie delta*", "*alpha bravo charlie*")
    ...        + sec(2, "T2", "*echo foxtrot golf hotel*", "*india juliet kilo*")
    ...        + sec(3, "T3", "*india juliet kilo lima*", "*mike november oscar*"))
    >>> review_line_shifts(doc)
    ['§2 (T2) の見直しの行の引用が §3 の試作の語と 3 語重なり、自分の節とは 0 語']
    """
    import re
    secs = [(m.group(1), m.group(2), m.start()) for m in re.finditer(r"^## (\d+)\. (T\d+)[^\n]*", text, re.M)]
    ital = re.compile(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)")
    stop = {"that", "this", "with", "which", "from", "have", "does", "their", "there", "other", "only", "section", "shall",
            "under", "these", "those", "such", "when", "what", "were", "been", "being", "into", "upon", "them", "they",
            "work", "result", "dedication", "dedicator"}

    def words(s: str) -> set[str]:
        return {w.lower() for w in re.findall(r"[A-Za-z]{4,}", s)} - stop

    bodies = [(n, t, text[s:(secs[i + 1][2] if i + 1 < len(secs) else len(text))]) for i, (n, t, s) in enumerate(secs)]
    own = [words(" ".join(ital.findall("\n".join(x for x in b.split("\n") if not x.startswith("**見直し"))))) for _, _, b in bodies]
    out = []
    for i, (n, t, b) in enumerate(bodies):
        revs = [x for x in b.split("\n") if x.startswith("**見直し")]
        q = words(" ".join(ital.findall(" ".join(revs))))
        if not q:
            continue
        mine = len(q & own[i])
        near = [(len(q & own[j]), bodies[j][0]) for j in range(max(0, i - 2), min(len(bodies), i + 3)) if j != i]
        best, k = max(near, default=(0, ""))
        if best >= 3 and best > 2 * mine:
            out.append(f"§{n} ({t}) の見直しの行の引用が §{k} の試作の語と {best} 語重なり、自分の節とは {mine} 語")
    return out


def run_review_shift(check, _dr468) -> None:
    """Check 468am (ADVISORY): 作業中の版の試作の冊の見直しの行が、隣の節の試作の語を引いていない (review_line_shifts)。"""
    import doctest
    runner = doctest.DocTestRunner(verbose=False)
    for t in doctest.DocTestFinder().find(review_line_shifts, "review_line_shifts", globs={"review_line_shifts": review_line_shifts}):
        runner.run(t, out=lambda _s: None)
    ver = _dr468.name.replace("-DRAFT.txt", "")
    hits = (["review_line_shifts の自己対照 (doctest) が外れた"] if runner.failures else []) + [f"{p.name}: {h}" for p in sorted(_dr468.parent.glob(f"{ver}-*TRIAL*.md")) for h in review_line_shifts(p.read_text(encoding="utf-8"))]
    check(
        not hits,
        f"Check 468am: {ver} の試作の冊の見直しの行は、どれも隣の節の試作の語を引いていない",
        f"Check 468am (ADVISORY): 見直しの行が隣の節の試作の語を引く (節の番号が 1 つずれた形): {hits[:4]}"
        " —— 採用の script は T ごとに語を持つので草案には写らないが、読み手は節の見直しを取り違える",
        blocking=False,
    )


def run_changes_by_clause(check, _dr468) -> None:
    """Check 468aq (ADVISORY): 条ごとに書いた変更の一覧の形・漏れと、前の版の一覧の項の行き先 (議題 173 の甲・2026-12-25)。

    一覧の題の行が名指す版が直前の版なら (1.6 までの形) 何も見ない。道具の自己検査は Check 489 が回す。
    """
    from check_changes_by_clause import carried, items, named_missing, problems, wrong_refs
    from _lib_draft_quotes import base_version
    lic, ver = _dr468.parent, _dr468.name.removeprefix("ACD-").removesuffix("-DRAFT.txt")
    lst, prev = lic / f"CHANGES-ACD-{ver}.txt", "1." + str(int(ver.split(".")[1]) - 1)
    text = lst.read_text(encoding="utf-8") if lst.exists() else ""
    base = base_version(text)
    if not base or base == prev or not items(text):
        return
    bad = problems(text, _dr468.read_text(encoding="utf-8"), (lic / f"ACD-{base}.txt").read_text(encoding="utf-8"), base)
    bad += named_missing(text, (lic / f"ACD-{base}.txt").read_text(encoding="utf-8"), base)  # 文が名指す旧版の条が [ ] に在るか (採掘の提案)
    maps = sorted((lic.parent / "docs" / "architecture" / f"acd-{ver}-trials").glob(f"CHANGES-CARRIED-*-{ver}.tsv"))
    old = lic / f"ACD-{prev}-CHANGELIST-APPENDIX.md"
    bad += carried(maps[-1].read_text(encoding="utf-8"), text, [old.read_text(encoding="utf-8")]) if maps and old.exists() else [
        f"前の版の一覧の項の行き先の表 (CHANGES-CARRIED-*-{ver}.tsv) か {old.name} が無い"]
    check(
        not bad,
        f"Check 468aq: {lst.name} の {len(items(text))} 項は条ごとに向き 1 つの形で、ACD-{base} と {ver} の条がどれも項か末の表に在り、"
        f"{prev} の一覧の項はどれも行き先を持つ (向きが正しいかは見ていない)",
        f"Check 468aq (ADVISORY): {lst.name} の形か漏れの外れ {len(bad)}: " + " ／ ".join(bad[:5]) + " —— check_changes_by_clause.py が全部を並べる",
        blocking=False,
    )
    # 1.0 からの差の冊も、同じ形 (「Section N.M [ACD-1.0 Section …]」) へ書き直した版から照らす (2026-12-25・本文の頼み。前の形の冊は見ない)
    first = lst.with_name(lst.name.replace(".txt", "-FROM-1.0.txt"))
    text10 = first.read_text(encoding="utf-8") if first.exists() else ""
    if "[ACD-1.0 Section" in text10:
        bad10 = problems(text10, _dr468.read_text(encoding="utf-8"), (lic / "ACD-1.0.txt").read_text(encoding="utf-8"), "1.0")
        bad10 += named_missing(text10, (lic / "ACD-1.0.txt").read_text(encoding="utf-8"), "1.0")
        check(
            not bad10,
            f"Check 468aq: {first.name} の {len(items(text10))} 項は条ごとに向き 1 つの形で、ACD-1.0 と {ver} の条がどれも項か末の表に在る",
            f"Check 468aq (ADVISORY): {first.name} の形か漏れの外れ {len(bad10)}: " + " ／ ".join(bad10[:5]),
            blocking=False,
        )
    # 一覧どうしの「item N」の参照 (2026-12-26): 1.0 からの冊の番号を振り直した日に、1.6 からの一覧の 5 か所が別の条の項を指したまま残った
    books = {p.name: p.read_text(encoding="utf-8") for p in sorted(lic.glob(f"CHANGES-ACD-{ver}*.txt"))}
    refs = [x for name, t in books.items() for x in wrong_refs(name, t, books)]
    check(
        not refs,
        f"Check 468aq: ACD-{ver} の変更の一覧 {len(books)} 冊が「item N」で指す項は、在って、その箇条の話である",
        f"Check 468aq (ADVISORY): 変更の一覧の「item N」の参照の外れ {len(refs)}: " + " ／ ".join(refs[:6]) + " —— 項の番号を振り直したら、指す側も直す",
        blocking=False,
    )
