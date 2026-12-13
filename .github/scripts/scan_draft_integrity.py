#!/usr/bin/env python3
r"""scan_draft_integrity.py — 草案の内部の整合を数える (法的な隙・矛盾の候補・2026-12-04・議題 81 の甲・機械層)。

**なぜ在るか**: オーナー (2026-12-04)「人間の法的レビューが不要になるように、法的な隙や矛盾を「５人」で無くしてください」。議題 81 (甲) で、
本文の内部の整合を機械が全数で数える役を機械層が持った。決める側の型は Fontana 氏 2014-04-13 (Russian Permissive の審査) の
*"different sections covering similar subject matter … there may be subtle contradictions between different parts of the license
that seem to address the same issue"* (採掘の献策)。人が 1 条ずつ読むと、定義の落ち・参照の宙づり・同じ事柄の語の揺れを数え漏らす。

**出すもの** (どれも読む候補で、欠陥の証拠ではない):
  (A) 定義した語 (第 1 節の "X" means) ごとに、定義の条の外で使う条の数。0 なら使われない定義。
  (B) 定義していない大文字の語 (文頭・見出し・条の名・固有の語を除く)。定義語の単数・複数・所有格は定義済みと数える。
  (C) 参照の宙づり: "Section N.M" の条が無い・"Section N.M(x)" の (x) がその条に無い・"Section N" の節が無い。
  (D) 参照の中身: "the <名詞> in / under / of / granted by / given by Section N.M" の名詞が、その条に無い (名指した条が中身を持たない候補)。
  (E) 優先の文: notwithstanding / subject to / except as / nothing in … reduces / prevails / does not limit を持つ文を、向き (どの条が
      どの条に勝つと言うか) で並べる。互いに相手に勝つと言う対と、全体に勝つと言う文が 2 つ以上あるとき、人が読む。
  (G) 定義した 1 語の語 (Work・Result ほか) を小文字で普通の意味に使う所 (定義の語か普通の語か読みが割れる候補)。
  (H) 保全の文 ("nothing in it / Section N reduces what any other Section gives") の範囲の中で、制限の語 (nothing / no / only /
      beyond ほか) を持つ文。保全と制限が同じ範囲に在ると、どちらが勝つかが割れる (1.5 の門の席 A が 6.1 と 6.5 で指した型)。
  (I) 3 項以上の並びの後ろに置いた修飾 (that / which / by which / 過去分詞ほか) —— 最後の項だけに掛かる (last antecedent) か
      全部に掛かる (series-qualifier) かが割れる候補。"in each case" で全部に掛けた並びは割れないので数だけ出す。
  (J) 並びの包含: ある条の並び (the Work or anything derived from it) が、別の条の並び (the Work, anything derived from it, or a Result) の
      真部分集合 —— 同じ対象を列べるつもりで 1 項が落ちた候補 (台帳 LH-5 の 2.4 ↔ 2.6 の型)。
  (K) 中身を借りる参照 (「as Section N states」「that Section N reaches」「the persons Section N names」ほか) を、名指した条の頭と並べる
      —— 名指した条が名指した文の前提どおりのことを言っているかを人が読む (台帳 L3 の全数の材料)。
  (L) 受け手に義務を課す形の文 (You / anyone … must / shall / agrees / undertakes ほか・否定の形を除く) —— 4.1 の「条件・義務・制限を
      課さない」と同じ本文で当てられない候補。0 なら 4.1 と食い違う文が無いことの機械の確かめ。
  (F) 事柄の語の束 (採掘の献策): 束ごとに、その語を持つ条と、条ごとの語形。束の中で同じ事柄を違う語形で言う所が読む候補。

**測っていないもの**: 候補が効果の違いや矛盾を生むか。それは本文・ドシエ・読み手 (法域 × 法理の席) が読む。

使い方:
    python3 .github/scripts/scan_draft_integrity.py                       # いまの草案
    python3 .github/scripts/scan_draft_integrity.py LICENSES/ACD-1.4.txt  # ほかの本文
    python3 .github/scripts/scan_draft_integrity.py --summary             # 各欄の件数だけ (1 行)
    python3 .github/scripts/scan_draft_integrity.py --compare BEFORE AFTER   # 試作の前後 (候補の欄が増えないか・合議の条件)
    python3 .github/scripts/scan_draft_integrity.py --self-test
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from moved_clauses import clauses, working_draft  # noqa: E402

DEF = re.compile(r'^"([A-Z][\w\- ]+?)" means\b')
INLINE_DEF = re.compile(r'\(\s*(?:the|each|a|an)?\s*"([A-Z][\w\- ]+?)"\s*\)')
# 文の中の定義 (「… are together the "Work-Based Material".」・「… is called the "X"」・1.6 の T217 の形): be 動詞か called の後の引用符の語
INLINE_DEF2 = re.compile(r'\b(?:are|is)\s+(?:together\s+|collectively\s+|called\s+|referred to as\s+)?the\s+"([A-Z][\w\- ]+?)"')
# 大文字で始まっても定義を要しない語 (法の語・固有の語・条の名に使う語)。足すときは理由を 1 語で書く
NOT_TERMS = {
    "Section", "Sections", "I", "AS", "IS", "OF", "THE", "ANY", "OR", "AND", "IN", "NO", "TO", "IT", "ITS",
    "European", "Union", "Directive", "EU", "United", "States", "Japan", "Act", "SPDX", "OSI", "URL", "ACD",
    "AI", "Article", "Articles", "Berne", "Convention", "Code", "Copyright", "English",  # 法・国・言語の名
    "Autonomous", "Commons", "License", "List", "Identifier",  # 固有の名 (この文書の名・SPDX License List / Identifier)
}
TOPICS = {  # 束の名 → 語形の正規表現 (採掘の献策 2026-12-04 の束 + 責任・通知)
    "人格・プライバシー・名前": r"\b(?:privacy|publicity|personality|data[- ]protection|personal name|(?:a|any|the) name\b|names?\b(?= of))",
    "撤回不能": r"\birrevocab\w*",
    "法の許す限り": r"\b(?:to the (?:fullest|maximum|greatest) extent (?:the law|permitted|that the law)\w*(?: \w+){0,2}|so far as the law \w+)",
    "責任": r"\b(?:liab\w*|LIABLE|LIABILITY|damages|DAMAGES)",
    "特許": r"\b(?:patents?|Patent Claims?|utility models?)\b",
    "人格権": r"\bMoral Rights\b",
    "寄与": r"\b(?:Contributions?|submit\w*|submission\w*)\b",
    "通知": r"\bnotices?\b",
    "保証": r"\b(?:warrant\w*|WARRANT\w*|representations?\b|REPRESENTATIONS?)",
}
REF = re.compile(r"\bSections?\s+(\d+(?:\.\d+)?(?:\([a-z]\))?(?:(?:,\s*|\s+(?:and|or|to)\s+)\d+(?:\.\d+)?(?:\([a-z]\))?)*)")
CONTENT = re.compile(r"\b(?:[Tt]he|[Aa]ny|[Aa]|[Ee]ach)\s+((?:[a-z]+\s+)?[a-z]+)\s+(?:in|under|of|granted by|given by|made by|that)\s+Sections?\s+(\d+\.\d+(?:\([a-z]\))?(?:(?:,\s*|,?\s+(?:and|or)\s+)\d+\.\d+(?:\([a-z]\))?)*)(?!\s+(?:reaches|describes|names|binds|states|gives|makes))")
# 列の全部の条を見る (2026-12-14・議題 116 の T368 (c) の測り: *a covenant in Section 3.1, 5.1, or 7.5* の頭の条だけを見て、(i) の
#   *… in Section 2.5, 3.1, …* では 3.1 を見ずに黙った)。複数形 *Sections* の列も読む
ABSTRACT = {"purposes", "purpose", "terms", "clarification", "effect", "meaning", "application", "scope", "extent", "operation",
            "words", "text", "reading", "rest", "remainder", "part", "parts", "breach", "breaches", "violation",
            "sentence", "sentences", "paragraph", "paragraphs", "clause", "clauses", "list"}  # 「the last sentence of Section 7.2」は条の部分を名指す  # 「a breach of Section 3.1」は条の違反  # 「the terms of Section N」は条の中の語を名指さない
_S = r"(?:[^.]|\.(?=\S))*"  # 文の中身 (「2.2」の点では切らない)
PRIORITY = re.compile(r"(?:(?<=\.\s)|^)" + _S + r"\b(?:notwithstanding|subject to|except as|[Nn]othing in " + _S + r"\b(?:reduces|limits|affects|restricts)|prevails?|does not limit|without limiting)\b" + _S + r"\.(?=\s|$)")
# (I) 3 項以上の並びの後ろに置いた修飾 (that / which / who / by which / 過去分詞ほか) —— 最後の項だけに掛かるか (last antecedent)、
#   全部に掛かるか (series-qualifier) が割れる候補。"in each case" で全部に掛けた並びは数だけ出す (割れない書き方)
_ITEM = r"(?:an?\s+|the\s+|any\s+)?[a-z][\w'-]*(?:\s+[a-z][\w'-]*){0,2}"
SERIES = re.compile(r"(" + _ITEM + r"(?:,\s+" + _ITEM + r"){1,},?\s+(?:or|and)\s+" + _ITEM + r")(,?)\s+"
                    r"(that|which|who|whose|by which|in which|in each case|made|held|owned|controlled|granted|resulting|arising|derived)\b")
# (J) 並びの包含: ある条の並び (the Work or anything derived from it) が、別の条の並び (the Work, anything derived from it, or a Result) の
#   真部分集合になっている所 —— 同じ対象を列べるつもりの 2 つの条で 1 項が落ちた候補 (台帳 LH-5 の 2.4 ↔ 2.6 の型・2026-12-04)
_LITEM = r"(?:(?:an?|the|any|each)\s+)?[A-Za-z][\w'-]*(?:\s+[a-z][\w'-]*){0,3}"
_LIST = re.compile(r"(" + _LITEM + r"(?:,\s+" + _LITEM + r")*,?\s+(?:or|and)\s+" + _LITEM + r")")
_LSTOP = {"now", "in future", "whether", "known", "unknown",  # 時と範囲の副詞の並びは対象の並びでない
          "directly", "indirectly", "solely", "jointly", "wholly", "partly", "in part", "in whole"}  # 様態の副詞の対 (議題 89 の採用の測りの誤検出)
# (K) 中身を借りる参照 (「as Section N states」「that Section N reaches」「the persons Section N names」ほか): 名指した条が名指した文の前提どおりの
#   ことを言っているかを人が読む (台帳 L3 の全数の材料)。名指した条の、借りる動詞の目的に当たる文を並べる
BORROW = re.compile(r"\b(?:as|what|that|which|whom|anyone|the persons?)\s+(?:Sections?\s+)(\d+\.\d+)(?:\(([a-z])\))?\s+"
                    r"(states?|provides?|describes?|reach(?:es)?|names?|binds?|gives?|requires?|permits?)\b")
# (L) 受け手に義務を課す形の文 (You / anyone / any person … must / shall / agrees / undertakes / is required ほか・否定の形を除く)。
#   「This Dedication imposes no condition, obligation, or restriction upon You」(4.1) と同じ本文で当てられない文の候補 (L1 の型)
OBLIGE = re.compile(r"\b(?:You|Your|anyone|any person|a recipient|the recipient)\b[^.]{0,60}\b(?:must|shall|will|agrees?|undertakes?|"
                    r"is required|are required|is obliged|needs? to|has to|have to|is responsible)\b")
OBLIGE_NOT = re.compile(r"\b(?:need not|is not required|are not required|no obligation|nothing)\b")
# (M) 献呈者の資格の限りの無い You の文 (2026-12-06・議題 90 の G の測りで見つけた 10.4 の型): 献呈者も You に入る (1.4 の You は
#   許しを使う者・G の後は全員) ので、(M1) 同じ条が献呈者を縛りつつ「You に何も課さない」と言う文、(M2) 「You に最も少なく課す・You に
#   多く与える読み」の解釈の規則は、4.1 の *other than in Your capacity as a Dedicator* の限りが無いと、献呈者が自分の約束を狭く読めと言える
#   足場になる。限り (capacity as a / that Dedicator・anyone else・その条を名指して献呈者に効かせない文) があれば数えない
_BINDS_DED = re.compile(r"\bbinds? (?:only )?(?:that|the|each|a) Dedicator\b|\bDedicator(?:'s)?(?: also| further)? (?:covenants?|undertakes?|agrees? to)\b")
_NOTHING_YOU = re.compile(r"\b(?:imposes?|places?) (?:nothing|no (?:condition|obligation|restriction)[^.]{0,40}?) upon You\b")
_FAVOUR_YOU = re.compile(r"\bleast obligation upon You\b|\bgives You more\b")
_CAPACITY = re.compile(r"capacity as (?:a|that) Dedicator|\bupon anyone else\b")


def capacity_gaps(cl: dict[str, str]) -> list[tuple[str, str, str]]:
    """(条, M1|M2, 文)。

    >>> capacity_gaps({"10.4": "That undertaking binds that Dedicator and imposes nothing upon You."})[0][:2]
    ('10.4', 'M1')
    >>> capacity_gaps({"10.4": "That undertaking binds that Dedicator and imposes nothing upon anyone else."})
    []
    >>> capacity_gaps({"4.1": "This imposes no condition upon You, other than in Your capacity as a Dedicator. The Dedicator covenants."})
    []
    >>> capacity_gaps({"9.1": "It imposes the least obligation upon You. The reading that gives You more prevails."})[0][:2]
    ('9.1', 'M2')
    >>> capacity_gaps({"9.1": "The reading that gives You more prevails. It does not operate in favour of a person in that person's capacity as a Dedicator."})
    []
    """
    out = []
    for k, v in cl.items():
        flat = " ".join(v.split())
        if _CAPACITY.search(flat):
            continue
        sents = re.findall(r"(?:[^.]|\.(?=\S))+\.(?=\s|$)", flat)
        if _BINDS_DED.search(flat):
            out += [(k, "M1", s.strip()[:170]) for s in sents if _NOTHING_YOU.search(s)]
        out += [(k, "M2", s.strip()[:170]) for s in sents if _FAVOUR_YOU.search(s)][:1]
    return out


# (N) 採用が持ち込む割れの 3 つの型 (2026-12-08・3 回目の読みが見つけ、measure_trial が「増えない」と出していた・統合の依頼):
#   (N1) 並びの肢の一方だけが限りを持つ —— 「any X … as paragraph (a) of Section N states …, and any Y …」の第 2 の肢に限りが掛かるか
#   (N2) in either case / in each case の後の修飾が、前の 2 つ以上の「or」の群のどれに掛かるか (8.2(a) の *in either case resulting from*)
#   (N3) 第 1 節で引用符つきで定めた 1 語の大小が、本文の用法と違う (1.12 の "Use" と本文の use)
_LIMIT = re.compile(r"\bas (?:paragraph|Section)[^,;]*? states\b")
_EACH = re.compile(r"\bin (?:either|each) case (?:resulting|arising|caused|that|which|where|so far|granted|made)\b")


def split_hazards(cl: dict[str, str]) -> list[tuple[str, str, str]]:
    """(条, N1|N2|N3, 抜粋)。

    >>> split_hazards({"2.5": "(b) any Claim that an act would infringe as paragraph (a) of Section 2.3 states, and any claim that the Dedicator is entitled to enforce;"})[0][1]
    'N1'
    >>> split_hazards({"8.2": "(a) liability for fraud, or gross negligence, or for death or personal injury, in either case resulting from negligence;"})[0][1]
    'N2'
    >>> [x[1] for x in split_hazards({"1.12": '"Use" of the Work includes every act.', "2.5": "any use of the Work"})]
    ['N3']
    >>> split_hazards({"8.2": "(a) liability for fraud or wilful misconduct;"})
    []
    >>> split_hazards({"8.2": "(c) liability for asserting a claim, or for a transfer, exclusive licence, or security interest, in each case granted in breach of Section 7.5."})
    []
    """
    out = []
    for k, v in cl.items():
        flat = " ".join(v.split())
        for seg in re.split(r"(?<=[;:])\s+|(?<=\.)\s+(?=[A-Z(])", flat):
            limbs = re.split(r",\s+(?:and|or)\s+(?=any\b)", seg)
            if len(limbs) >= 2 and sum(1 for x in limbs if re.sub(r"^\(\w\)\s*", "", x).startswith("any")) >= 2:
                lim = [bool(_LIMIT.search(x)) for x in limbs]
                if any(lim) and not all(lim):
                    out.append((k, "N1", seg[:170]))
            m = _EACH.search(seg)
            # 前の「, or」の群が 2 つ以上 (8.2(a) の「…, or gross negligence, or for death or personal injury」) —— 名詞の 1 つの並び
            #   (model, parameter set, …, or other data) は「, or」が 1 つなので数えない (1.4 の 6.4・8.4 の雑音を外した)
            # 過去分詞の修飾 (granted / made) は許諾・行為の名詞にしか付かないので、前置詞を繰り返す群 (「, or for」) が 2 つ以上のときだけ
            #   (2026-12-08: 8.2(c) の「…, or for a transfer, exclusive licence, or security interest, in each case granted …」を、内側の
            #   並びの「, or security interest」まで群に数えて当てた誤検出)
            groups = seg[:m.start()].count(", or for ") if m and re.match(r"in (?:either|each) case (?:granted|made)\b", m.group(0)) \
                else seg[:m.start()].count(", or ") if m else 0
            if m and groups >= 2:
                out.append((k, "N2", seg[max(0, m.start() - 120):m.end() + 30]))
    body = " ".join(" ".join(v.split()) for k, v in cl.items() if not k.startswith("1."))
    for k, v in cl.items():
        if not k.startswith("1."):
            continue
        for w in re.findall(r'"([A-Za-z]+)"', v):
            other = w.lower() if w[0].isupper() else w.capitalize()
            # 大文字の複語の一部 (Computational Use) は数えない —— 直前の語が大文字で始まる出現を除く
            same = [m for m in re.finditer(rf"\b{w}\b", body) if not re.search(r"\b[A-Z][a-z]+ $", body[max(0, m.start() - 30):m.start()])]
            if not same and re.search(rf"\b{other}\b", body):
                out.append((k, "N3", f'"{w}" と定め、本文は {other}'))
    return out


# 定義した 1 語の語を、小文字で普通の意味に使う所 (定義の語か普通の語か読みが割れる候補・(G))
LOWER_OK = {"you", "dedication"}  # you は定義語の小文字形が文中に出ない (文頭以外の you は無い前提で数えない)・dedication は名の一部


def _sections(text: str) -> set[str]:
    body = text.split("\n" + "-" * 80 + "\n", 1)[-1]
    return set(re.findall(r"^(\d+)\. [A-Z]", body, re.M))


def _expand(group: str) -> list[str]:
    parts = re.findall(r"\d+(?:\.\d+)?(?:\([a-z]\))?|\bto\b", group)
    out, i = [], 0
    while i < len(parts):
        if parts[i] == "to" and out and i + 1 < len(parts):
            a, b = out[-1], parts[i + 1]
            ma, mb = re.fullmatch(r"(\d+)\.(\d+)", a), re.fullmatch(r"(\d+)\.(\d+)", b)
            if ma and mb and ma.group(1) == mb.group(1):
                out += [f"{ma.group(1)}.{k}" for k in range(int(ma.group(2)) + 1, int(mb.group(2)))]
            elif a.isdigit() and b.isdigit():
                out += [str(k) for k in range(int(a) + 1, int(b))]
            i += 1
            continue
        out.append(parts[i])
        i += 1
    return out


def defined_terms(cl: dict[str, str]) -> dict[str, str]:
    terms = {}
    for key, text in cl.items():
        m = DEF.match(text)
        if m:
            terms[re.sub(r"^The ", "", m.group(1))] = key  # "The Steward" は文中で the Steward と書かれる
        for t in INLINE_DEF.findall(text) + INLINE_DEF2.findall(text):
            terms.setdefault(re.sub(r"^The ", "", t), key)
    return terms


def _forms(term: str) -> list[str]:
    base = term[:-1] if term.endswith("s") and not term.endswith("ss") else term
    extra = ["Your", "Yours"] if term == "You" else []
    return [base, base + "s", base + "'s", base + "s'", term, *extra]


def scan(text: str) -> dict[str, list]:
    cl = clauses(text)
    terms = defined_terms(cl)
    out: dict[str, list] = {k: [] for k in "ABCDEFGHIJKLMN"}
    for term, home in sorted(terms.items(), key=lambda kv: [int(x) for x in kv[1].split(".")]):
        pat = re.compile(r"\b(?:" + "|".join(re.escape(f) for f in _forms(term)) + r")\b")
        users = [k for k, t in cl.items() if k != home and pat.search(t)]
        out["A"].append((term, home, users))
    known = {f for t in terms for f in _forms(t)} | NOT_TERMS
    for key, t in cl.items():
        t2 = re.sub(r'"[^"]*"|\[[^\]]*\]', " ", t)  # 引用符の中 (定義の語・例) と雛形の穴 ([Name or pseudonym]・議題 87) は数えない
        t2 = re.sub(r"^[A-Z][\w\- ]{0,40}?\. ", "", t2)  # 条の名 ("Dedication. …")
        for m in re.finditer(r"\b[A-Z][a-z]+(?:(?:\s+|-)[A-Z][a-z]+)*\b", t2):  # 「Work-Based Material」は 1 つの語
            w = " ".join(m.group(0).split())
            if w in known or all(x in known for x in w.split()) or all(x in known for x in re.split(r"[\s-]+", w)):
                continue
            if m.start() == 0 or re.search(r"[.:;!?(]\s*$", t2[:m.start()]):  # 文頭の 1 語は大文字で当然
                w = " ".join(w.split()[1:])
                if not w or w in known or all(x in known for x in w.split()):
                    continue
            out["B"].append((key, w))
    secs, keys = _sections(text), set(cl)
    for key, t in cl.items():
        for m in REF.finditer(t):
            for ref in _expand(m.group(1)):
                n = re.fullmatch(r"(\d+\.\d+)(?:\(([a-z])\))?", ref)
                if n:
                    if n.group(1) not in keys:
                        out["C"].append((key, f"Section {ref}", "条が無い"))
                    elif n.group(2) and f"({n.group(2)})" not in cl[n.group(1)]:
                        out["C"].append((key, f"Section {ref}", f"({n.group(2)}) がその条に無い"))
                elif ref.isdigit() and ref not in secs:
                    out["C"].append((key, f"Section {ref}", "節が無い"))
        for m in CONTENT.finditer(t):
          noun = m.group(1)
          for target in re.findall(r"\d+\.\d+", m.group(2)):
            words = noun.split()
            head = words[0] if len(words) == 2 and words[1].endswith("ed") else words[-1]  # 「identifiers named in」の named は名詞でない
            stem = re.sub(r"(?:ers|er|ions|ion|ings|ing|ed|s)$", "", head) if len(head) > 5 else head  # waiver → waiv (waives に当たる)
            if head in ABSTRACT or len(stem) < 3:
                continue
            if target in cl and target != key and stem.lower() not in cl[target].lower():
                out["D"].append((key, m.group(0), target))
        for s in PRIORITY.findall(t):
            tg = sorted({r for g in REF.findall(s) for r in _expand(g)})
            scope = "全体" if re.search(r"\b(?:this Dedication|any other Section|anything in this|any provision)\b", s) and not tg else "条"
            out["E"].append((key, scope, tg, " ".join(s.split())[:160]))
    out["H"] = []
    sentences = lambda s: re.findall(r"(?:[^.]|\.(?=\S))+\.(?=\s|$)", s)
    for key, t in cl.items():
        for s in sentences(t):
            # 「nothing in it reduces what any other Section gives」と「takes away nothing that another Section gives」(1.6 の T202 (d′)) の両方
            m = (re.search(r"\bnothing in (?:it|Section (\d+(?:\.\d+)?))\b[^.]*\b(?:reduces|limits|restricts)\b[^.]*\bany other Section\b", s)
                 or re.search(r"\b(?:Section (\d+(?:\.\d+)?)\b[^.]*\b)?(?:takes away|reduces|limits) nothing\b[^.]*\b(?:another|any other) Section\b", s))
            if not m:
                continue
            # 範囲は文の中の節の名指し (「Section 6 imposes …」・条の番号 6.3 ではなく節) か、その条の節
            sec = re.search(r"\bSection (\d+)\b(?!\.\d)", s)
            scope = sec.group(1) if sec else re.match(r"(\d+)", key).group(1)
            for k2, t2 in cl.items():
                if k2 == key or not (k2 == scope or k2.startswith(scope + ".")):
                    continue
                for s2 in sentences(t2):
                    if re.search(r"\b(?:nothing|no|not|neither|nor|only|excludes?|beyond)\b", s2):
                        out["H"].append((key, scope, k2, " ".join(s2.split())[:170]))
    out["I"] = []
    for key, t in cl.items():
        for m in SERIES.finditer(t):
            # 「… or acted, and from whomever that person receives it」の that は指示の限定詞 (that person) で関係詞ではない (議題 87 の測りの誤検出)
            if m.group(3) == "that" and re.match(r"\s+(?:person|persons|Dedicator|right|claim|copy|material|notice|licence|act|Work)\b", t[m.end():]):
                continue
            items = [x for x in re.split(r",\s+(?:or\s+|and\s+)?|\s+(?:or|and)\s+", m.group(1)) if x.strip()]
            # 前置詞で始まる項と始まらない項が混ざる形は並びでない (「available, with such a notice, to the public or to someone who」
            #   は読点で挟んだ前置詞句・議題 89 の採用の測りの誤検出)。全部が前置詞で始まる並び (by X, by Y, or by Z) は数える
            _P = r"(?:to|with|by|for|from|in|on|under|of|at|through|without)\b"
            items[0] = re.sub(r"^\s*" + _P + r"\s*", "", items[0])  # 最初の項の頭の前置詞は並びの前の語 (of any model, …)
            prep = [bool(re.match(_P, x.strip())) for x in items]
            if (not prep[0] and any(prep[1:-1])) or {x.strip() for x in items} & {"now", "in future"}:
                continue  # 真ん中だけの前置詞句 (読点で挟んだ挿入) と、時の副詞の対 (now or in future) は並びでない
            # 動詞の並び (place, or ask another person to place,) の後の目的語は並びの項でない (2026-12-06・統合の下書き 8 の測りの誤検出):
            #   前の項に不定詞 (… to <動詞>) が在り、限定詞で始まる最初の項から後だけを名詞の並びとして数える
            _DET = r"(?:a|an|the|any|every|each|such|no)\b"
            j = next((i for i, x in enumerate(items) if i and re.match(_DET, x.strip())), None)
            if (j and not re.match(_DET, items[0].strip()) and not any(re.match(_DET, x.strip()) for x in items[1:j])
                    and any(re.search(r"\bto \w+\s*$", x) for x in items[:j])):
                items = items[j:]
            # 最後の項が前置詞 1 語 (「…, or in whose favour …」「…, or to whom …」) は関係節の肢の始まりで、名詞の並びの最後の項でない
            #   (2026-12-08・議題 102 の T284 の 7.2(b) の誤検出)
            if items and items[-1].strip().lower() in {"in", "to", "for", "with", "by", "from", "of", "on", "under", "through", "at"}:
                continue
            if len(items) >= 3:
                out["I"].append((key, m.group(3), " ".join(m.group(0).split())[-140:]))
    out["L"] = [(key, " ".join(s.split())[:170]) for key, t in cl.items()
                for s in re.findall(r"(?:[^.]|\.(?=\S))+\.(?=\s|$)", t) if OBLIGE.search(s) and not OBLIGE_NOT.search(s)]
    out["M"] = capacity_gaps(cl)
    out["N"] = split_hazards(cl)
    out["K"] = []
    for key, t in cl.items():
        for m in BORROW.finditer(t):
            tgt = m.group(1)
            if tgt in cl and tgt != key:
                snip = t[max(0, m.start() - 80):m.end() + 30]
                out["K"].append((key, " ".join(snip.split()), tgt, m.group(3), cl[tgt][:110]))
    out["J"] = []
    lists = []
    for key, t in cl.items():
        for m in _LIST.finditer(t):
            items = tuple(re.sub(r"^(?:an?|the|any|each)\s+", "", x.strip().lower())
                          for x in re.split(r",\s+(?:or\s+|and\s+)?|\s+(?:or|and)\s+", m.group(1)) if x.strip())
            if len(items) >= 2 and not set(items) & _LSTOP:
                lists.append((key, items))
    seen = set()
    for (k1, a), (k2, b) in ((x, y) for i, x in enumerate(lists) for y in lists[i + 1:]):
        small, big = (set(a), set(b)) if len(a) < len(b) else (set(b), set(a))
        if k1 != k2 and len(small) >= 2 and small < big and (frozenset(small), frozenset(big)) not in seen:
            seen.add((frozenset(small), frozenset(big)))
            out["J"].append((k1, list(a), k2, list(b)))
    out["G"] = []
    for term, home in terms.items():
        if " " in term or term.lower() in LOWER_OK:
            continue
        low = re.compile(r"(?<![\w-])" + re.escape(term.lower()) + r"s?\b")
        for key, t in cl.items():
            for m in low.finditer(re.sub(r'"[^"]*"', " ", t)):
                out["G"].append((key, term, m.group(0)))
    for name, rx in TOPICS.items():
        hits = defaultdict(set)
        for key, t in cl.items():
            for m in re.finditer(rx, t):
                hits[key].add(" ".join(m.group(0).split()).lower())
        if hits:
            forms = sorted({f for v in hits.values() for f in v})
            out["F"].append((name, dict(sorted(hits.items(), key=lambda kv: [int(x) for x in kv[0].split(".")])), forms))
    return out


def render(path: Path, res: dict[str, list]) -> str:
    lines = [f"# {path.name}: 内部の整合の候補（読む候補・欠陥の証拠ではない）"]
    unused = [(t, h) for t, h, u in res["A"] if not u]
    lines.append(f"\n## (A) 定義した語 {len(res['A'])}（定義の条の外で使わない語 {len(unused)}）")
    for t, h, u in res["A"]:
        lines.append(f"- \"{t}\"（§{h}）: {len(u)} 条" + ("  ← 使われない" if not u else ""))
    lines.append(f"\n## (B) 定義していない大文字の語 {len(res['B'])}")
    agg = defaultdict(list)
    for k, w in res["B"]:
        agg[w].append(k)
    for w, ks in sorted(agg.items()):
        lines.append(f"- {w}: §" + ", §".join(dict.fromkeys(ks)))
    lines.append(f"\n## (C) 参照の宙づり {len(res['C'])}")
    lines += [f"- §{k}: {r} —— {why}" for k, r, why in res["C"]]
    lines.append(f"\n## (D) 名指した条にその名詞が無い {len(res['D'])}")
    lines += [f"- §{k}: 「{s}」→ §{t}" for k, s, t in res["D"]]
    glob = [e for e in res["E"] if e[1] == "全体"]
    lines.append(f"\n## (E) 優先の文 {len(res['E'])}（全体に掛かる {len(glob)}）")
    mutual = {(a, b) for a, _s, tg, _x in res["E"] for b in tg}
    pairs = sorted({tuple(sorted((a, b))) for a, b in mutual if (b, a) in mutual and a != b})
    for k, scope, tg, s in res["E"]:
        lines.append(f"- §{k}（{scope}{'→ §' + ', §'.join(tg) if tg else ''}）: {s}")
    lines.append(f"- 互いに相手の条を名指す優先の対: {pairs or 'なし'}")
    lines.append(f"\n## (H) 保全の文（nothing in … reduces what any other Section gives）の範囲の中の制限の文 {len(res['H'])}")
    lines += [f"- §{k}（範囲 Section {sc}）↔ §{k2}: {s}" for k, sc, k2, s in res["H"]]
    amb = [x for x in res["I"] if x[1] != "in each case"]
    lines.append(f"\n## (I) 並びの後ろの修飾 {len(amb)}（最後の項だけか全部かが割れる候補・in each case で全部に掛けた並び {len(res['I']) - len(amb)} は除く）")
    lines += [f"- §{k}（{w}）: …{s}" for k, w, s in amb]
    lines.append(f"\n## (L) 受け手に義務を課す形の文 {len(res['L'])}（4.1 の「条件・義務・制限を課さない」と同じ本文で当てられない候補）")
    lines += [f"- §{k}: {s}" for k, s in res["L"]]
    lines.append(f"\n## (M) 献呈者の資格の限りの無い You の文 {len(res['M'])}（M1: 献呈者を縛る条の「You に何も課さない」・M2: You に有利に読む規則 —— 献呈者も You に入る）")
    lines += [f"- §{k}（{kind}）: {s}" for k, kind, s in res["M"]]
    lines.append(f"\n## (N) 採用が持ち込む割れ {len(res['N'])}（N1: 並びの一方だけの限り・N2: in either / each case の掛かり・N3: 定義語の大小）")
    lines += [f"- §{k}（{kind}）: {s}" for k, kind, s in res["N"]]
    lines.append(f"\n## (K) 中身を借りる参照 {len(res['K'])}（名指した条が名指した文の前提どおりのことを言っているか —— 台帳 L3 の材料）")
    lines += [f"- §{k} 「…{s}」 → §{tg}（{verb}）: {head}…" for k, s, tg, verb, head in res["K"]]
    lines.append(f"\n## (J) 並びの包含 {len(res['J'])}（ある条の並びが別の条の並びの真部分集合 —— 1 項が落ちた候補）")
    lines += [f"- §{k1} {a} ⊂⊃ §{k2} {b}" for k1, a, k2, b in res["J"]]
    gl = defaultdict(list)
    for k, term, w in res["G"]:
        gl[term].append(k)
    lines.append(f"\n## (G) 定義した語の小文字の普通の用法 {len(res['G'])}（定義の語か普通の語か読みが割れる候補）")
    lines += [f"- {term}（小文字）: §" + ", §".join(dict.fromkeys(ks)) + f"（{len(ks)} 回）" for term, ks in sorted(gl.items())]
    lines.append(f"\n## (F) 事柄の語の束 {len(res['F'])}")
    for name, hits, forms in res["F"]:
        lines.append(f"- {name}（{len(hits)} 条・語形 {len(forms)}）: " + "; ".join(f"§{k} {sorted(v)}" for k, v in hits.items()))
    return "\n".join(lines)


def summary(res: dict[str, list]) -> str:
    unused = sum(1 for _t, _h, u in res["A"] if not u)
    glob = sum(1 for e in res["E"] if e[1] == "全体")
    return (f"定義語 {len(res['A'])}（使われない {unused}）/ 未定義の大文字の語 {len({w for _k, w in res['B']})} / 参照の宙づり {len(res['C'])} / "
            f"名指した条に名詞が無い {len(res['D'])} / 優先の文 {len(res['E'])}（全体に掛かる {glob}）/ 事柄の束 {len(res['F'])} / "
            f"定義語の小文字の用法 {len(res['G'])} / 保全の範囲の中の制限の文 {len(res['H'])} / "
            f"並びの後ろの修飾 {sum(1 for x in res['I'] if x[1] != 'in each case')} / 並びの包含 {len(res['J'])} / 中身を借りる参照 {len(res['K'])} / 受け手に義務を課す形 {len(res['L'])} / 献呈者の資格の限りの無い You {len(res['M'])} / 採用が持ち込む割れ {len(res['N'])}")


# 欄の 2 つの種類 (2026-12-05): 合議の条件「採用の前後で欄が増えない」は、欠陥の候補の欄にだけ掛かる。一覧の欄 (優先の文・事柄の束・
#   中身を借りる参照・定義語の数) は条を足せば正しく増える —— 議題 86・87・88 の測りで、一覧の増えを欠陥と読み違えかけた
DEFECT_FIELDS = ("使われない定義", "未定義の大文字の語", "参照の宙づり", "名指した条に名詞が無い", "定義語の小文字の用法",
                 "保全の範囲の中の制限の文", "並びの後ろの修飾", "並びの包含", "受け手に義務を課す形", "献呈者の資格の限りの無い You", "採用が持ち込む割れ")
INVENTORY_FIELDS = ("定義語", "優先の文", "事柄の束", "中身を借りる参照")


def counts(res: dict[str, list]) -> dict[str, int]:
    return {"定義語": len(res["A"]), "使われない定義": sum(1 for _t, _h, u in res["A"] if not u),
            "未定義の大文字の語": len({w for _k, w in res["B"]}), "参照の宙づり": len(res["C"]), "名指した条に名詞が無い": len(res["D"]),
            "優先の文": len(res["E"]), "事柄の束": len(res["F"]), "定義語の小文字の用法": len(res["G"]), "保全の範囲の中の制限の文": len(res["H"]),
            "並びの後ろの修飾": sum(1 for x in res["I"] if x[1] != "in each case"), "並びの包含": len(res["J"]),
            "中身を借りる参照": len(res["K"]), "受け手に義務を課す形": len(res["L"]), "献呈者の資格の限りの無い You": len(res["M"]), "採用が持ち込む割れ": len(res["N"])}


def compare(before: str, after: str) -> tuple[bool, str]:
    """試作を採る前と後を比べ、欠陥の候補の欄が増えないかを判定し、増えた欄の新しい行を並べる (一覧の欄は数だけ)。"""
    rb, ra = scan(before), scan(after)
    cb, ca = counts(rb), counts(ra)
    up = [f for f in DEFECT_FIELDS if ca[f] > cb[f]]
    lines = ["# 候補の欄（増えないこと）: " + " / ".join(f"{f} {cb[f]}→{ca[f]}" for f in DEFECT_FIELDS),
             "# 一覧の欄（条を足せば増える・欠陥ではない）: " + " / ".join(f"{f} {cb[f]}→{ca[f]}" for f in INVENTORY_FIELDS)]
    def defect_lines(res):  # 候補の欄の節 ((A) の使われない行・(B)(C)(D)(G)(H)(I)(J)(L)) の行だけ
        out, keep = [], False
        for ln in render(Path("x"), res).split("\n"):
            if ln.startswith("## ("):
                keep = ln[4] in "BCDGHIJL" or ln[4] == "A"
            elif keep and ln.startswith("- ") and (not ln.startswith('- "') or "使われない" in ln):
                out.append(ln)
        return out
    old_lines = set(defect_lines(rb))
    new = [ln for ln in defect_lines(ra) if ln not in old_lines]
    if up:
        lines.append("# 増えた候補の欄: " + ", ".join(up) + " —— 新しい行（読む・道具の誤検出なら道具を直す）:")
        lines += ["  " + ln[:200] for ln in new]
    lines.append("# 判定: " + ("候補の欄は増えない" if not up else f"候補の欄が {len(up)} つ増えた"))
    return not up, "\n".join(lines)


def selftest_errors() -> list[str]:
    rule = "-" * 80
    text = ("H\n" + rule + "\n1. DEFINITIONS\n\n"
            '  1.1  "Work" means the material.\n\n'
            '  1.2  "Unused Thing" means nothing.\n\n'
            "2. GRANT\n\n"
            "  2.1  Licence. The Dedicator grants You a licence to the Work, subject to Section 2.2.\n\n"
            "  2.2  Covenant. The covenant in Section 2.1 applies under Section 9.9 and Section 2.1(c), and Section 7.\n"
            "       Nothing in this Dedication reduces any Widget given by any other Section. The Work is irrevocably given,\n"
            "       to the fullest extent the law permits, subject to Section 2.1. Any work of art is a work.\n\n"
            "3. LIMITS\n\n  3.1  This Dedication gives nothing by implication.\n\n"
            "  3.2  Section 3 adds no condition, and nothing in it reduces what any other Section gives. Any request,\n"
            "       preference, or expectation that binds You is void. Any model, weight, or output, in each case made here, is free.\n\n"
            "  3.3  Anyone who receives the Work, anything derived from it, or a Result may act.\n\n"
            "  3.4  Anyone who receives the Work or anything derived from it may speak, except as Section 2.1 states.\n\n"
            "4. DUTIES\n\n  4.1  You must keep this notice. You need not accept anything.\n")
    res = scan(text)
    errs = []
    if [(t, bool(u)) for t, _h, u in res["A"]] != [("Work", True), ("Unused Thing", False)]:
        errs.append(f"(A) 定義語の使用: {res['A']}")
    if ("2.2", "Widget") not in res["B"] or any(w == "Work" for _k, w in res["B"]):
        errs.append(f"(B) 未定義の大文字の語: {res['B']}")
    whys = sorted((r, why) for _k, r, why in res["C"])
    if whys != [("Section 2.1(c)", "(c) がその条に無い"), ("Section 7", "節が無い"), ("Section 9.9", "条が無い")]:
        errs.append(f"(C) 宙づり: {whys}")
    if not any(t == "2.1" and "covenant" in s for _k, s, t in res["D"]):
        errs.append(f"(D) 名指した条の名詞: {res['D']}")
    # 列の 2 番目以降の条も見る (2026-12-14): 「the licence in Sections 2.1 and 3.1」は 2.1 に licence が在り 3.1 に無い
    lst = scan(text.replace("This Dedication gives nothing by implication.", "This Dedication gives nothing by implication; the licence in Sections 2.1 and 3.4 stands."))
    if [(k, tg) for k, _s, tg in lst["D"] if "Sections 2.1 and 3.4" in _s] != [("3.1", "3.4")]:
        errs.append(f"(D) 列の 2 番目以降の条: {lst['D']}")
    if not any(scope == "全体" for _k, scope, _t, _s in res["E"]) or "互いに相手の条を名指す優先の対: [('2.1', '2.2')]" not in render(Path("x"), res):
        errs.append(f"(E) 優先の文: {res['E']}")
    if sorted({w for _k, term, w in res["G"] if term == "Work"}) != ["work"]:
        errs.append(f"(G) 小文字の用法: {res['G']}")
    alt = scan(text.replace("and nothing in it reduces what any other Section gives", "and takes away nothing that another Section gives by its words"))
    if [(k, k2) for k, _sc, k2, _s in alt["H"]] != [("3.2", "3.1")]:
        errs.append(f"(H) takes away nothing の形を拾わない: {alt['H']}")
    if [(k, k2) for k, _sc, k2, _s in res["H"]] != [("3.2", "3.1")]:
        errs.append(f"(H) 保全の範囲の中の制限の文: {res['H']}")
    det = scan(text.replace("Any request,\n       preference, or expectation that binds You is void.", "Any request,\n       preference, or expectation that person holds is void."))
    if [w for _k, w, _s in det["I"] if w == "that"]:
        errs.append("(I) 指示の限定詞の that (that person) を関係詞と数えた")
    if any("Based" in w for _k, w in scan(text.replace('"Unused Thing" means nothing.', '"Unused Thing" means nothing. The Work and any copy are together the "Work-Based Material". The Work-Based Material is free.'))["B"]):
        errs.append("(B) 文の中の定義 (are together the \"X\") を読まない")
    if any("Name" in w for _k, w in scan(text.replace("Any work of art is a work.", "Any work of art is a work by [Name or Pseudonym].") )["B"]):
        errs.append("(B) 雛形の穴 [Name or Pseudonym] を未定義の語と数えた")
    if sorted(w for _k, w, _s in res["I"]) != ["in each case", "that"]:
        errs.append(f"(I) 並びの後ろの修飾: {res['I']}")
    adv = scan(text.replace("may act.", "may act, directly or indirectly.").replace("may speak, except", "obtains it, directly or indirectly, and may speak, except"))
    if any("directly" in a or "directly" in b for _k1, a, _k2, b in adv["J"]):
        errs.append("(J) 様態の副詞の対 (directly or indirectly) を並びと読む")
    if not any({k1, k2} == {"3.3", "3.4"} for k1, _a, k2, _b in res["J"]):
        errs.append(f"(J) 並びの包含: {res['J']}")
    if not any(k == "2.2" and tg == "2.1" for k, _s, tg, _v, _h in res["K"]) and not any(tg == "2.1" for _k, _s, tg, _v, _h in res["K"]):
        errs.append(f"(K) 中身を借りる参照: {res['K']}")
    mix = scan(text.replace("Any request,\n       preference, or expectation that binds You is void.",
                            "Any request is void. It makes the work available, with a notice, to the public or to someone who asks."))
    if any(w == "who" for _k, w, _s in mix["I"]):
        errs.append("(I) 読点で挟んだ前置詞句を並びの項と読む")
    if [k for k, _s in res["L"]] != ["4.1"]:
        errs.append(f"(L) 受け手に義務を課す形: {res['L']}")
    ok_c, msg_c = compare(text, text.replace("Any work of art is a work.", "Any work of art is a work. A request, preference, or expectation that binds is void."))
    if ok_c or "並びの後ろの修飾" not in msg_c.split("増えた候補の欄: ")[-1]:
        errs.append(f"--compare が増えた候補の欄を名指さない: {msg_c[-200:]}")
    ok_i, _m = compare(text, text.replace("may speak, except as Section 2.1 states.", "may speak, except as Section 2.1 states. Nothing here prevails."))
    if not ok_i:
        errs.append("--compare が一覧の欄の増えを欠陥と数えた")
    rel = scan(text.replace("Any work of art is a work.", "Any work of art is a work. It binds a person to whom it is sold, a licensee, or in whose favour a charge is granted."))
    if any(w == "whose" for _k, w, _s in rel["I"]):
        errs.append("(I) 関係節の肢の並び (or in whose) を並びの後ろの修飾と読む")
    verbs = scan(text.replace("Any work of art is a work.", "Any work of art is a work. The Dedicator will not place, or ask another person to place, a notice or signal that binds."))
    if any(k == "3.2" or "ask another person" in s for k, _w, s in verbs["I"] if "place" in s):
        errs.append("(I) 動詞の並びの後の目的語を並びの項と読む")
    if [x[1] for x in split_hazards({"2.5": "(b) any Claim that it would infringe as paragraph (a) of Section 2.3 states, and any claim that it enforces;",
                                      "8.2": "(a) liability for fraud, or gross negligence, or for death or injury, in either case resulting from negligence;",
                                      "1.12": '"Use" of the Work includes every act.', "2.2": "any use of the Work"})] != ["N1", "N2", "N3"]:
        errs.append("(N) 採用が持ち込む割れの 3 つの型")
    if [x[:2] for x in capacity_gaps({"10.4": "That undertaking binds that Dedicator and imposes nothing upon You.",
                                      "9.1": "It imposes the least obligation upon You.",
                                      "4.1": "No condition upon You, other than in Your capacity as a Dedicator."})] != [("10.4", "M1"), ("9.1", "M2")]:
        errs.append("(M) 献呈者の資格の限りの無い You の文")
    names = {n for n, _h, _f in res["F"]}
    if not {"撤回不能", "法の許す限り"} <= names:
        errs.append(f"(F) 事柄の束: {names}")
    return errs


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--compare" in argv:
        a = [x for x in argv if not x.startswith("--")]
        if len(a) != 2:
            print("使い方: scan_draft_integrity.py --compare BEFORE AFTER", file=sys.stderr)
            return 2
        ok, msg = compare(Path(a[0]).read_text(encoding="utf-8"), Path(a[1]).read_text(encoding="utf-8"))
        print(msg)
        return 0 if ok else 1
    if "--self-test" in argv:
        errs = selftest_errors()
        for e in errs:
            print(e, file=sys.stderr)
        print(f"draft integrity self-test: {25 - len(errs)} passed / 25")
        return 1 if errs else 0
    args = [a for a in argv if not a.startswith("--")]
    path = Path(args[0]) if args else working_draft()
    res = scan(path.read_text(encoding="utf-8"))
    print(f"{path.name}: {summary(res)}" if "--summary" in argv else render(path, res))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
