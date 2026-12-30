"""_lib_draft_markers.py — 次版の草案の条に当てる一覧と、その当て方 (Check 468u / 468r と measure_clause_overlap.py --guard が共有)。

一覧は 1 か所に置く: Check と試作の道具が別々に持つと食い違う (468u の初版の取り決め)。2026-11-12 に
checks_license_draft.py から移した (468r を足すと Check の module が行の予算 900 を越えるため。読み手は 2 つ)。
"""
import re

# 適用の通知を定める条・本文の再頒布を定める条は、番号でなく書き出しの文で探す (2026-11-24: 1.5 の書き直しで §16.1 → §10.1、
#   §16.4 → §10.5 へ動き、番号を直書きした 7 か所が一度に外れた)。凍結版 (1.0〜1.4) と作業中の版が同じ関数で読める。
NOTICE_LEAD = "To apply this Dedication"
TEXT_RULE_LEADS = ("The text of this Dedication may be copied", "Anyone may copy and distribute this text")


def _operative_body(text):
    """区切り線より前の変更メモと END OF TERMS より後の付記を条の根拠にしない。"""
    body = re.split(r"(?m)^-{80}\r?$", text, maxsplit=1)[-1]
    return re.split(r"(?m)^END OF TERMS[ \t]*\r?$", body, maxsplit=1)[0]


def clause_by_lead(text, leads):
    """本文で書き出しが一致する唯一の条。無ければ (None, "")、複数なら曖昧なまま選ばず拒否する。"""
    matches = []
    for m in re.finditer(r"(?ms)^  (\d+\.\d+) (.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|\Z)", _operative_body(text)):
        if " ".join(m.group(2).split()).startswith((leads,) if isinstance(leads, str) else leads):
            matches.append((m.group(1), m.group(0)))
    if len(matches) > 1:
        raise ValueError(f"書き出しに一致する条が一つに定まらない: {[number for number, _ in matches]}")
    return matches[0] if matches else (None, "")


# 468g の義務語の型 (2026-12-28 に checks_license_draft.py から移した・機械層): 1.8 の草案は LICENSES/ の外の trials で
#   書くので 468g を受けない。measure_clause_overlap.py --guard が同じ一覧を当てる (2 か所に持つと食い違う)。
#   本文側 (区切り線より下) だけに当てる。ヘッダの「must」は草案についての注記で条文ではない (468g の WHY)。
DEONTIC_468G = (r"\b(shall|must)\b", r"You are required\b", r"provided that\b",
                r"on condition\b", r"You agree\b", r"You may not\b",
                r"\bYou (?:will|should|undertake|are to|have to|need to|are obliged|are bound)\b",
                r"\b(?:unless|only if|provided) You\b", r"\b(?:so|as) long as\b", r"\bin (?:consideration|return) for\b")

# 468u の目印 (条, 句)。checks_license_draft.py (Check 468u) と measure_clause_overlap.py --guard が同じ一覧を import して
# 試作ファイルに当てる (2 か所に持つと食い違う)。2026-11-24 に 1.5 の書き直し (議題 15) の番号と文へ付け替えた ——
# 左が旧い目印 (1.4 の条)、右が同じ働きを運ぶ 1.5 の文。付け替え先の無い目印は無い。
EFFECT_MARKERS_468U = (
    # 1.4 §5.3・§12.4・§2.8 (承継と限度が 1 つ) / §2.9 の "under its terms" (T89)
    ("7.2", "to the fullest extent the law permits"),
    ("7.2", "after the Dedicator's death"),
    ("7.3", "Under its terms, nothing this Dedication gives"),
    # 1.4 §15.5
    ("1.12", '"person" includes an entity'),
    # 1.4 §8.4 (§6.4 の成果物の定義を含む): 因果で限り、量で限らない
    ("1.8", "in each case resulting, directly or indirectly, from automated processing of the Work"),
    ("1.8", "A copy of the Work in any form, including object code compiled from it and a copy contained in a Result, is not itself a Result"),
    ("2.3", "one that the Work teaches or embodies, that is extracted from its content, or that is learned from its content by processing it"),
    ("2.3", "alone or with other material, however much or little of the Work was used"),  # 議題 116 の T369 (2026-12-14・*together* を落とした)
    ("2.3", "not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made"),  # 議題 108 の T193 (2026-12-10)
    # 1.4 §8.1 (T16〜T20)・§8.3・§8.5
    ("2.3", "otherwise practise or transfer Covered Material"),
    ("2.3", "caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used"),  # 議題 119 の T384 (2026-12-14・一般の肢・LH-44)
    ("2.3", "Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in"),  # 議題 124 (2026-12-16・外の素材だけを寄与ごとに対に・議題 121/122 の経路と時点)
    ("1.7", "if, and only if"),
    # 1.4 §8.2・§10.4: 特許訴訟でも終わらない
    ("4.1", "for any reason, including litigation by You against anyone"),
    # 1.4 §4.6・§5.3: 受け手は Dedicator から直接
    ("2.4", "holds these licences directly from the Dedicator, whoever supplied"),  # 議題 87 の T195 (2026-12-05・1 文の 2.4)
    # 1.4 §5.1・§5.2(d)・§8.6・§12.2: 第三者を通じた主張と、行使 (T115)
    ("2.5", "not to authorise or assist any other person to assert or exercise"),
    ("2.5", "any Patent Claim that an act Section 2.3 describes would infringe"),  # 議題 89 の A (2026-12-05・2.5(b) を 2.3 の (a)(b) と control から切った)
    ("2.5", "as wrongful, or as without legal basis, by reason of its being such a use or of what the Work contains"),
    ("2.5", "that another person holds through the Dedicator"),
    ("5.4", "Sections 2.5(d) and 5.1 do not reach"),
    ("5.5", "Sections 2.5(d), 5.1, and 5.2 do not reach"),
    ("5.4", "claim for patent infringement outside what Sections 2.3 and 2.5(b) reach"),  # 議題 113 の T345 (2026-12-13・2.5(b) の第 2 の肢も外の側へ)
    # 1.4 §5.2 末段 (E67)
    ("5.5", "rights in material, other than the Work, that the Dedicator makes or makes available, including a Result"),
    ("5.5", "to a service through which the Dedicator runs the Work for others"),
    ("5.6", "nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy"),  # 議題 86 の D (2026-12-05)
    ("6.2", "does not restrict nominative reference, including stating truthfully"),
    ("6.3", "accompanied or was contained in the Work"),
    ("9.2", "invalid or unenforceable"),
    # 1.4 §2.4・§8.6・§12.2 の独立 (E18 / E26 / E42)
    ("2.7", "cumulatively, for every jurisdiction, and to the fullest extent the law permits, whether or not another is effective"),
    ("2.7", "need not determine which of them is effective"),
    # 1.4 §12.2・§11.4: 下流の受け手まで / 約束と与えないものの境
    ("2.6", "anyone who receives Covered Material"),  # 議題 86 の A (2026-12-05・2.4 と同じ並び)
    ("6.4", "Section 2.5(d) is a promise not to assert; it grants no such permission"),
    ("6.5", "takes away nothing that another Section gives by its words"),  # 議題 86 の C (2026-12-05・6.1 と同じ尺度)
    # 1.4 §10.1 (T120)・§2.6 (T116)・§14.2
    ("4.1", "other than in Your capacity as a Dedicator"),
    ("10.4", "That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else"),  # 議題 112 の T333 (2026-12-12・7.6 型の身元の限り)  # 議題 100 の T266 (2026-12-08・特定の履行の命令を 8.2 が制限しない)  # 議題 90 の G (2026-12-06・You が全員なので献呈者を外す)
    ("8.2", "TO THE FULLEST EXTENT THE LAW PERMITS"),
    ("8.2", "the law does not permit to be limited"),  # 議題 205 (2026-12-28): 1.8 の 8.2(b) が関係代名詞の that を落とした。限りは残る・1.7 にも当たる
    # 1.4 §15.2 (T129)・§16.3 (E2)
    ("9.2", "treated as severed there only"),
    ("10.3", "rights of their own"),
    ("10.3", "the authors of this Dedication"),
    # 1.4 §16.2 (T109・H-02・REUSE の粒度)
    ("10.2", "sufficient notice of this Dedication"),
    ("10.2", "applies this Dedication to the material it identifies"),
    ("10.2", "in a comment within a file"),
    # errata E90: 他人の notice を渡す・記録する・名を挙げるだけでは適用でない
    ("10.2", "unless done in a way that a reasonable recipient would understand as applying it"),  # 議題 89 の E (2026-12-05・10.2 の外形)
    # 回帰で閉じた句 (5.4 の列)
    ("5.4", "a term, asked of the person submitting a Contribution, about that Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result"),  # 議題 94 の T231 (2026-12-07・語順)
)

# 版ごとの置き換え (2026-12-28・機械層 d39bc1・議題 202 の準備)。採用で目印の句を書き換えた版だけ、(条, 旧い句) を新しい句へ
#   置き換える。共通の短い部分文字列へ縮めると限り (誰の・どの道で) が目印から落ち、それを消す改稿を見逃すので、版ごとに持つ。
#   その版を確定した日に、置き換えを EFFECT_MARKERS_468U へ畳み、ここを空に戻す (1 か所に積み重ねない)。
EFFECT_MARKERS_468U_BY_VERSION: dict[str, dict[tuple[str, str], str]] = {
    "1.8": {
        # 議題 202 (2026-12-28・本文 94fccd): 2.3 末段の主語を Work から寄与へ。限り (10.4 の道・その寄与) は新しい句も持つ
        ("2.3", "Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in"):
            "Where the Dedicator applies this Dedication to a Contribution only as Section 10.4 states, the only material in paragraph (a) with which subject matter in that Contribution is combined is the material that Contribution was submitted for inclusion in",
        # 議題 209 (短縮の束 2 本目)・212 (2026-12-29・本文 94fccd): 同じ限りを短い字で。旧い字は 1.7 が持つので版ごとに置き換える
        ("5.6", "nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy"):
            "Section 5.5 lets no term or measure restrict, or condition obtaining a copy on, what may be done with any copy of the Work",  # 議題 212 の 4 版目
        ("2.7", "need not determine which of them is effective"): "You need not determine which is effective anywhere",
        ("6.5", "takes away nothing that another Section gives by its words"): "takes away nothing another Section gives by its words",
        ("9.2", "treated as severed there only"): "is severed there only",
        ("5.5", "Sections 2.5(d), 5.1, and 5.2 do not reach"): "Sections 2.5(d), 4.3, 5.1, and 5.2 do not reach",  # 議題 217 (4.3 を列に足した)
        # 議題 221 (Muse の短縮の束・材料の作成: Muse・2026-12-30): 同じ限りを短い字で
        ("10.4", "That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else"):
            "Only that Dedicator is bound by this undertaking. It does not require the Dedicator to make public an identity those persons have not made public",  # F M-054
        ("10.2", "unless done in a way that a reasonable recipient would understand as applying it"):
            "only if done in a way that a reasonable recipient would understand as applying it",  # D M-047
    },
}


def markers_for(text: str, by_version=None) -> list[tuple[str, str]]:
    r"""草案の 1 行目の版 (「N.M -- 」) に合わせた 468u の目印。置き換えの無い版は EFFECT_MARKERS_468U のまま。

    >>> base = markers_for("ACD-1.7 -- DRAFT\n")
    >>> base == list(EFFECT_MARKERS_468U)
    True
    >>> got = markers_for("Autonomous-Commons-Dedication-1.8 -- TRIAL DRAFT\n", {"1.8": {EFFECT_MARKERS_468U[0]: "NEW"}})
    >>> got[0], got[1:] == list(EFFECT_MARKERS_468U[1:])
    (('7.2', 'NEW'), True)
    >>> markers_for("no header\n", {"1.8": {EFFECT_MARKERS_468U[0]: "NEW"}}) == list(EFFECT_MARKERS_468U)
    True
    """
    m = re.search(r"(\d+\.\d+) -- ", text.split("\n", 1)[0])
    table = (EFFECT_MARKERS_468U_BY_VERSION if by_version is None else by_version).get(m.group(1) if m else "", {})
    return [(sec, table.get((sec, mk), mk)) for sec, mk in EFFECT_MARKERS_468U]

# 468r の語と除外 (条, 句)。除外は語ではなく句で持つ: 同じ語を別の構文で使えば鳴り、句を書き換えたら読み直しの合図になる。
#   語の一覧に無い言い方 (remains to be seen など) は漏れる。前文は作用の条ではないので対象外 (確定の日に読み直す)
STATE_WORDS_468R = (r"unresolved|unsettled|uncertain|currently|presently|at present|today|in practice|has proved|is unclear"
                    r"|not yet|so far|now fails|increasingly|in most jurisdictions|common use|remains? open|open question"
                    r"|undecided|not (?:been )?(?:settled|decided)|to date|at the time of writing|for now|recent(?:ly)?|nowadays|still")
STATE_EXEMPT_468R = (
    ("4.1", "so far as Section 7.2 binds You"),  # 範囲の語 (5.3・7.4 の so far as the law … は議題 108 の T170 (ii) で to the fullest extent へ・2026-12-10 に外した)
    ("1.6", "whether or not presently known or subsisting"),   # 範囲の語
    ("4.2", "So far as the law requires acceptance"),  # 範囲の語 (議題 97 の T258・2026-12-07・決定の条件 —— 4.1・5.3・7.4 と同じ扱い)
    ("2.5", "so far as it can"),  # 範囲の語 (議題 105 の T293・2026-12-09・決定の条件 —— 徴収の放棄の限度で、いまの状態の語でない)
)


def state_hits(clauses):
    """468r: {条: 本文} から (「いまの状態」の語の出現 [(条, 語)], 条に無い除外の句 [(条, 句)])。空白は畳んで読む。"""
    miss = [(c, x) for c, x in STATE_EXEMPT_468R if x.lower() not in " ".join(clauses.get(c, "").split()).lower()]
    hits = []
    for c, body in clauses.items():
        f = " ".join(body.split())
        for cx, x in STATE_EXEMPT_468R:
            f = re.sub(re.escape(x), " ", f, flags=re.I) if cx == c else f
        hits += [(c, m.group(0)) for m in re.finditer(r"\b(?:" + STATE_WORDS_468R + r")\b", f, re.I)]
    return hits, miss


# 468d の目印: gap を担う中身 (機械学習・特許・機械生成の 3 つ) を「その節が何をするか」の句で見る。言い回しを変えても残る句を
# 選ぶ。1.4 までは §6 / §8.4 / §9 が担い、2026-11-24 の書き直し (議題 15) から §1.8〜§1.10 / §2.2〜§2.3 / §3 が担う。
# measure_clause_overlap.py --guard も同じ一覧を試作に当てる
GAP_MARKERS_468D = {
    1: ("train, fine-tune, evaluate, align, distil",
        "the making, distribution, and use of a Result",
        "permission for text and data mining or for the development of a machine learning model"),
    2: ("The licence includes any Computational Use of the Work",
        "licence under the Patent Claims to make any Computational Use of the Work",
        "however much or little of the Work was used"),
    3: ("makes no Reservation",
        "is to be read as a Reservation",
        "withdraws any Reservation",
        "disclaims reliance",
        "makes no representation that any right subsists",
        "asserts none in it",
        "need not determine which parts of the Work",
        "depends on the answer"),
    4: ("imposes no condition, obligation, or restriction upon You in respect of Covered Material",),  # 議題 113 の T346 (2026-12-13・gap を広げた —— register B10 の主張は変わらない)
}
GAP_WORDS_468D = ("model", "parameter set", "weight", "embedding", "output")


# 468d の版ごとの置き換え (2026-12-29・機械層 d39bc1・議題 209): 468u の EFFECT_MARKERS_468U_BY_VERSION と同じ規律
#   (版を確定した日に基本へ畳む)。{版: {(節, 旧い句): 新しい句}}
GAP_MARKERS_468D_BY_VERSION: dict[str, dict[tuple[int, str], str]] = {
    "1.8": {(3, "need not determine which parts of the Work"): "need not determine which parts are so generated",  # 議題 209 (3.2 の of the Work を落とした)
            (1, "permission for text and data mining or for the development of a machine learning model"):
                "permission for text and data mining or for machine learning model development"},  # 議題 221 の C (M-011)
}


def gap_losses(draft_body, version=None, by_version=None):
    r"""草案の本文 (区切り線の後) から、gap を担う節の目印か gap の核の語が消えていれば、その一覧を返す。

    version を渡すと GAP_MARKERS_468D_BY_VERSION の置き換えを当てる (渡さなければ基本の一覧)。
    >>> body = "3. X\n  3.1 You need not determine which parts are so generated.\n"
    >>> any("which parts of the Work" in x for x in gap_losses(body, "1.8", {"1.8": {(3, "need not determine which parts of the Work"): "need not determine which parts are so generated"}}))
    False
    >>> any("which parts of the Work" in x for x in gap_losses(body))
    True
    """
    draft_body = _operative_body(draft_body)
    _table = (GAP_MARKERS_468D_BY_VERSION if by_version is None else by_version).get(version or "", {})
    def sec(txt, n):
        m = re.search(r"^%d\. [A-Z].*?(?=^\d+\. [A-Z]|\Z)" % n, txt, re.M | re.S)
        return re.sub(r"\s+", " ", m.group(0)).strip() if m else ""
    lost = [f"§{n} から gap の中身が消えている: {mk!r}"
            for n, ms in GAP_MARKERS_468D.items() for mk in (_table.get((n, m0), m0) for m0 in ms) if mk not in sec(draft_body, n)]
    lost += [f"gap の核の語 {kw!r} が草案から消えている" for kw in GAP_WORDS_468D if kw not in draft_body.lower()]
    return lost


def steward_rule_468m(_t468):
    """Check 468 の 468m の本体 (問題の文の一覧)。checks_license_draft.py から無改変で移した (2026-12-22・機械層・呼び手が advisory の
    予算 900 にちょうど達し、次に 468 を触る PR が ADVISORY を足す形だった)。字下げを 1 段浅くしたほかは文を変えていない。"""
    _bad468 = []
    # ── 468m: §16.4 が「1 識別子 = 1 固定本文」を Steward 例外の中でも保つこと ─────────────
    #   2026-11-01、外部 AI の敵対的レビュー (against.md #279) が、§16.4 の Steward 例外は版番号の
    #   変更を求めておらず、Steward なら同じ識別子で別本文を出せる —— 同じ文が述べる目的
    #   (each name and identifier ... one fixed text) と矛盾する、と指摘し、25 が
    #   "only as a new version under a version number and identifier that no earlier text has borne"
    #   を足して直した。凍結 (Check 453) と SPDX の stable text はこの保証に依拠するので、
    #   短くする圧力で**黙って落ちる**のを止める (468d と同じく文言は縛らず、marker の存在だけを見る)。
    #   2026-11-24 (1.5 の書き直し・議題 15): 目的の句 "so that each name … one fixed text" は外れ、文が
    #   "under a version number that no earlier text published by a Steward, other than a draft identified as such, has borne." で
    #   終わる。終わりの "." まで固定し、後ろに例外を足せないようにする。
    _n468m, _b468m = clause_by_lead(_t468, TEXT_RULE_LEADS)
    _s468m = " ".join(_b468m.split())
    _lack468m = [_k for _k in ("a new version that the Steward publishes under a version number and identifier that no earlier text", "has borne.")
                 if _k not in _s468m]
    if _lack468m:
        _bad468.append(f"468m: §{_n468m} から「1 識別子 = 1 固定本文」の保証が欠けている: {_lack468m} "
                       "(Steward 例外が同じ識別子で別本文を出せる形に戻っていないか)")
    #   **例外句の形も固定する (2026-11-02)。** 1.4 草案は 25 が自分の後継を作る手順に当てて
    #   草案の例外を足した (PR #2205・後継の公開草案が同じ識別子を名乗るため)。2026-11-06 に
    #   修飾語の付き先を直し、"no earlier text" と "has borne" の間へ移した。目印の存在だけを見る形では、
    #   この例外が後から広げられても (「a draft or a corrected text」等) 黙って通る。目印の間に
    #   置けるのは、この 1 句か何も無いかのどちらかに限る (例外を消して厳しくするのは通す)。
    #   "has borne" の後ろも見る (5a の相互検証・2026-11-06): 間の区間だけでは、例外を後ろへ戻して広げても
    #   正しい句の後ろに足しても通った。文の形が読めないときも黙って通さない。
    _mx468m = re.search(r"no earlier text(.*?)has borne(.*?)\.", _s468m)
    if not _mx468m:
        _bad468.append(f"468m: §{_n468m} の 'no earlier text … has borne.' の形が読めない")
    #   2026-11-09 (T47): 数える「先の本文」を Steward が公表したものに限った。違反者が先に
    #   同じ識別子で配った改変版が Steward の番号を塞がないようにするためで、Steward 自身が同じ
    #   識別子で別本文を出せないことは変わらない (1 識別子 = 1 固定本文は Steward の本文の間で保つ)。
    #   2026-11-09 (T49): 譲渡のあと (§16.5・T45) の Steward が前の Steward の公表した番号を使えないよう、
    #   "the Steward or a former Steward has published" の形も許す。
    #   "published by a Steward" は冠詞が不定なので、前の Steward の本文も数える (2026-11-24・T49 と同じ射程)。
    elif (_mx468m.group(1).strip(" ,") not in ("published by the Steward or a former Steward",
                                                "published by the Steward or a former Steward, other than a draft identified as such")
          or _mx468m.group(2).strip(" ,")):
        _bad468.append(f"468m: 例外句が変わった: {(_mx468m.group(1) + '|' + _mx468m.group(2)).strip(' ,|')!r} "
                       "(許すのは 'published by the Steward or a former Steward' と、その後の 'other than a draft identified as such' だけ。広げると 1 識別子 = 1 固定本文が崩れる)")

    return _bad468

def self_test():
    """合成本文だけで、外側の引用・曖昧な条・最後の節の境界を対照する。"""
    rule = "-" * 80
    real = ("1. TERMS\n  1.1  To apply this Dedication, use this notice:\n"
            "           REAL NOTICE\n  1.2  Other term.\nEND OF TERMS\n")
    sample = "  9.9  To apply this Dedication, old sample:\n           OLD SAMPLE\n"
    absent = "1. TERMS\n  1.2  Other term.\nEND OF TERMS\n"
    cases = [
        ("legacy without separator", real, NOTICE_LEAD, "1.1"),
        ("folded lead", real.replace("apply this", "apply\n       this"), NOTICE_LEAD, "1.1"),
        ("pre-body sample", sample + rule + "\n" + real, NOTICE_LEAD, "1.1"),
        ("pre-body sample only", sample + rule + "\n" + absent, NOTICE_LEAD, None),
        ("appendix sample only", absent + sample, NOTICE_LEAD, None),
        ("appendix sample after real clause", real + sample, NOTICE_LEAD, "1.1"),
        ("two operative notices", real.replace("  1.2  Other term.", sample), NOTICE_LEAD, "ambiguous"),
        ("duplicate clause number", real.replace("  1.2  Other term.", sample.replace("9.9", "1.1")), NOTICE_LEAD, "ambiguous"),
        ("old text rule", "  16.4  " + TEXT_RULE_LEADS[0] + ".\n", TEXT_RULE_LEADS, "16.4"),
        ("new text rule", "  10.5  " + TEXT_RULE_LEADS[1] + ".\n", TEXT_RULE_LEADS, "10.5"),
        ("two text rules", "  16.4  " + TEXT_RULE_LEADS[0] + ".\n  10.5  " + TEXT_RULE_LEADS[1] + ".\n", TEXT_RULE_LEADS, "ambiguous"),
        ("missing lead", absent, NOTICE_LEAD, None),
        ("empty input", "", NOTICE_LEAD, None),
        ("final clause at EOF", sample, NOTICE_LEAD, "9.9"),
    ]
    failed = []
    for name, text, lead, expected in cases:
        try:
            number, block = clause_by_lead(text, lead)
            ok = number == expected
            if number == "1.1":
                ok = ok and "REAL NOTICE" in block and "OLD SAMPLE" not in block
        except ValueError:
            ok = expected == "ambiguous"
        if not ok:
            failed.append(name)
    # 目印自体の妥当性でなく、同じ目印を本文の内外へ置いたときの境界を測る。
    body = "\n".join(f"{n}. SECTION\n  {n}.1  " + "\n       ".join(markers)
                     for n, markers in GAP_MARKERS_468D.items())
    body += "\n       " + " ".join(GAP_WORDS_468D) + "\n"
    without_weight = body.replace("weight", "") + "5. LATER SECTION\n"
    boundary_cases = [
        ("last gap section at EOF", body, []),
        ("last gap section before END", body + "END OF TERMS\n", []),
        ("keyword only in header", "weight\n" + rule + "\n" + without_weight, ["gap の核の語 'weight' が草案から消えている"]),
        ("keyword only in appendix", without_weight + "END OF TERMS\nweight\n", ["gap の核の語 'weight' が草案から消えている"]),
    ]
    for name, text, expected in boundary_cases:
        if gap_losses(text) != expected:
            failed.append(name)
    return len(cases) + len(boundary_cases), failed


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test"]:
        count, failed = self_test()
        for name in failed:
            print(f"FAIL: {name}")
        print(f"self-test: {count - len(failed)} / {count} operative-boundary checks passed")
        raise SystemExit(1 if failed else 0)
    print(__doc__)
