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
    ("2.3", "otherwise practise or transfer Covered Material"),  # 議題 117 の材料 (2026-12-14・Claude Duet の構造の書き直し: 1.13 の Covered Material に寄せた —— 中身は前の並びと同じ)
    ("2.3", "caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"),  # 議題 101 の T274 (2026-12-08・組み合わせて使うことが予定された素材)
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
    ("2.6", "anyone who receives Covered Material"),  # 議題 86 の A (2026-12-05・2.4 と同じ並び)・議題 117 の材料で 1.13 の定義語へ (2.4・7.4 と同じ語)
    ("6.4", "Section 2.5(d) is a promise not to assert; it grants no such permission"),
    ("6.5", "takes away nothing that another Section gives by its words"),  # 議題 86 の C (2026-12-05・6.1 と同じ尺度)
    # 1.4 §10.1 (T120)・§2.6 (T116)・§14.2
    ("4.1", "other than in Your capacity as a Dedicator"),
    ("10.4", "That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else"),  # 議題 112 の T333 (2026-12-12・7.6 型の身元の限り)  # 議題 100 の T266 (2026-12-08・特定の履行の命令を 8.2 が制限しない)  # 議題 90 の G (2026-12-06・You が全員なので献呈者を外す)
    ("8.2", "TO THE FULLEST EXTENT THE LAW PERMITS"),
    ("8.2", "Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication"),  # 議題 117 の材料 (2026-12-14・2.5(a)・7.6・10.4 の 3 つの従属の文を寄せた 1 文 —— 履行の命令を免責の外に置く効果は同じ)
    ("1.12", "An act done with a person's authority is also that person's act"),  # 議題 117 の材料 (2026-12-14・1.3・1.11・10.2・10.4 の授権の句を寄せた 1 文)
    ("1.13", "\"Covered Material\" means the Work, anything derived from it, and any Result"),  # 議題 117 の材料 (2026-12-14・8 か所の並びを寄せた定義)
    ("8.2", "that the law does not permit to be limited"),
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


def gap_losses(draft_body):
    """草案の本文 (区切り線の後) から、gap を担う節の目印か gap の核の語が消えていれば、その一覧を返す。"""
    draft_body = _operative_body(draft_body)
    def sec(txt, n):
        m = re.search(r"^%d\. [A-Z].*?(?=^\d+\. [A-Z]|\Z)" % n, txt, re.M | re.S)
        return re.sub(r"\s+", " ", m.group(0)).strip() if m else ""
    lost = [f"§{n} から gap の中身が消えている: {mk!r}"
            for n, ms in GAP_MARKERS_468D.items() for mk in ms if mk not in sec(draft_body, n)]
    lost += [f"gap の核の語 {kw!r} が草案から消えている" for kw in GAP_WORDS_468D if kw not in draft_body.lower()]
    return lost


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
