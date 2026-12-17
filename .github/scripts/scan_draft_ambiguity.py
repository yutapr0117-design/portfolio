#!/usr/bin/env python3
"""scan_draft_ambiguity.py — 草案の文のうち、法的な読みが割れうる型を洗い出す (読む候補を出す道具・2026-11-16)。

**なぜ在るか**: オーナーの依頼 (2026-11-16)「ACD-1.4-DRAFT.txt の法的解釈の不確実性を『５人』で減らし続けてください」。
`scan_draft_terms.py` は条どうしの語の揺れを、`measure_clause_overlap.py --compare` は試作の差分を見る。どちらも、変えていない
文に元から在る「読みが割れる型」を全体で数えてはいなかった。候補を型ごとに出し、1c が試作に、30 が反例に、50 が法律家への問いに、
2f が先例の読みに回す。

**型** (どれも読む候補で、欠陥の証拠ではない):
  (a) 定義語の小文字の使用 —— "the work" のように、定義した語 (Work) を冠詞の後で小文字にした所。定義の内か外かが割れる。
  (b) 定義の無い大文字の語 —— 文中で大文字なのに §1 などで定義していない語。定義語に見えて定義が無い。
  (c) 使われない定義 —— 定義したのに本文の他の条で使っていない語。
  (d) §15.5 が既に覆う語の重ね書き —— §15.5 は "person" が entity を含むと言うので、"person or entity" は「person だけの所は
      entity を含まない」と反対解釈される余地を作る (expressio unius)。同じく単数・複数の重ね書き。
  (e) 基準の語 —— reasonable / substantial / material / appropriate / significant など、事実の評価に委ねる語。
  (f) 義務の助動詞 —— shall / must / will。ACD は受け手に条件を課さないので、これらが受け手を主語にしていないかを読む。
  (g) 古い指示語 —— herein / hereunder / hereby / thereof / therein / aforesaid / said。指し先が条か文書全体かで割れる。
  (h) "this Section" —— 小項 (N.M) の中の "this Section" は、節 (N) と小項 (N.M) のどちらを指すかで割れる (草案は Section の
      粒度を定義していない)。
  (i) "and/or"。
  (j) 優先の連鎖 —— "subject to Section X" / "notwithstanding Section X" / "Section X prevails" の向きを並べ、循環を出す。
  (k) 免責・制限の条が同じ文書の約束を呑むか —— 射程を "this Dedication" で言う免責・制限の条 (§13・§14 など) と、Dedicator が
      約束する条 (covenants / will not) の組で、免責の条がその約束を名指して外していないもの (1c の依頼・問い 9 (a) の型)。
  (l) 同じ条の中の "X or Y" と "X and Y" —— 同じ 2 語を一方で or、他方で and で並べると、and が「両方が揃ったときだけ」と
      読まれる余地が出る (2026-11-18・T98 の §5.2 の "terms or measures" と "those terms and measures")。
  (m) "may not" —— 禁止 (許されない) か、可能性 (しないかもしれない) かで割れる (2026-11-18・2f の §1.266・Cowan 氏「may not は
      読み違えられやすい」)。文の中に禁止を示す語 (restricted / prohibited / no … may) が在れば読みは閉じやすいが、候補として出す。
  (n) 指示の限定詞 (these / those / such + 名詞) の名詞が、同じ条のその前に無い所 —— 先行詞が条の外にあるか、別の語で呼ばれていて、
      指し先が割れる (2026-11-19・1c の掃引: §16.2 の "these terms" と §8.5 の "these licences")。"those invited" のような分詞と
      "these or any other …" は数えない。
  (o) 同じ働きの除外が片方にだけ在る所 —— 同じ節の Dedicator の約束の項どうしで、除外の句 ("other than for / under …") の集合を比べ、
      他の項が持つ除外を持たない項を出す (2026-11-19・30 の 2 巡目の型: §5.1 と §5.2(d) は §11.3 を外し §5.2(b) は外さなかった)。
      除外が無いのが正しい項 (技術的手段・§15.1 の読み) も出るので、候補として読む。
  (q) 一般の条を特定の条だけに言い直す所 —— §2.8 は Dedication の全体で承継人を縛るのに、§5.3・§12.4 が一部の約束だけを
      「the persons Section 2.8 names」を縛ると言い直すと、言い直しの無い約束は承継人を縛らない、の反対解釈が立つ
      (2026-11-19・9b の 2 巡目 §1〜§4)。Dedicator の約束の条のうち、その言い直しの文に名指されないものを出す。
  (r) 否定の条件が "X or Y" に掛かる所 —— "Where … does not permit the exclusion or limitation …" は「どちらも許さない場合」と
      「片方を許さない場合」に割れ、条件の真偽が場面で変わる (2026-11-20・1c の 4 巡目・T126 の §14.2)。条件の句 (Where / If /
      Unless / To the extent / So far as) の中に否定と or / nor が在るものを出す。"whether or not" は数えない。
  (u) 1 つの句の中の "X and Y or Z" —— 区切りの無い句で and と or が混ざると、(X and Y) or Z と X and (Y or Z) に割れる
      (2026-12-17・Hermes の issue 8995: PR 8969 の 10.1 *name and version or the identifier* で、識別子だけの通知が適用の道から
      外れる読みが立った)。限定詞・否定・動詞・助動詞を含む中の項、whether / either / both の後、Z が前置詞のものは数えない。

**--law** (2026-11-16・50 の方法の (a)): 条ごとに「法に頼る句」(to the extent / applicable law / where … permits /
in a jurisdiction / held invalid / takes effect / is not / does not …) を抜き、5 人の帯 (1c §1〜4・30 §5〜7・50 §8〜10・
2f §11〜13・9b §14〜16) に分けて出す。各人が THIRD の第 18 節に「命題」を書き出すときの入力。

**--split** (2026-11-18・オーナーの依頼「法的解釈が一意に定まるように」・THIRD §19 の入力): 本文の語が 2 通りに読める候補を、
5 人の帯に分けて出す。(p) 代名詞 (it / its / they / them / their) の文の中に、その前に先行詞の候補が 2 つ以上ある所。(m) 3 項
以上の列挙の後ろの修飾 (resulting from / derived from / in respect of / that / which / held by / made by …) —— 最後の項だけに掛かるか、
列挙の全体に掛かるかで割れる。どちらも候補で、各帯の人が §19 に「別の読み」として書くか、立たないと判断する。

使い方:
    python3 .github/scripts/scan_draft_ambiguity.py                    # いまの草案
    python3 .github/scripts/scan_draft_ambiguity.py --law              # 法に頼る句を帯ごとに
    python3 .github/scripts/scan_draft_ambiguity.py LICENSES/ACD-1.3.txt
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from moved_clauses import clauses, working_draft  # noqa: E402
from scan_draft_terms import GROUP, reference_targets  # noqa: E402

RULE = "-" * 80
# 定義語ではないが大文字で書く語 (固有名・見出しの語・文書の語)
PROPER = {"Section", "Sections", "Article", "Directive", "EU", "English", "SPDX", "ACD", "AS", "IS", "Autonomous",
          "Commons", "Dedication", "License", "Identifier", "List", "LicenseRef", "Steward", "I", "The", "This",
          "Where", "If", "No", "Nothing", "A", "An", "In", "Any", "Each", "For", "To", "Neither", "Except", "Subject",
          "Without", "Paragraph", "Annex", "Union", "European", "Regulation", "Council", "Parliament", "Act",
          "Convention", "Berne", "Treaty", "WIPO", "United", "States", "Code", "Copyright", "Office"}
STANDARD = re.compile(r"\b(reasonabl[ey]|substantial(?:ly)?|material(?:ly)?(?= (?:part|change|breach|respect))|appropriate(?:ly)?|"
                      r"significant(?:ly)?|promptly|unreasonabl[ey]|adequate(?:ly)?|sufficient(?:ly)?|similar effect|"
                      r"of a personal character|in good faith)\b", re.I)
MODAL = re.compile(r"\b(shall|must|will)\b", re.I)
ARCHAIC = re.compile(r"\b(herein|hereunder|hereby|hereto|thereof|therein|thereunder|aforesaid|aforementioned|said(?= [a-z]+\b(?! that)))\b", re.I)
PRIORITY = re.compile(r"\b(subject to|notwithstanding|despite|prevails? over|takes? precedence over|does not (?:narrow|limit|affect|reduce))"
                      r" (?:anything in |any provision of |the |)Sections? (" + GROUP + r")", re.I)
PRIORITY_SOURCE = re.compile(r"\bSections? (" + GROUP + r")\s+(?:(?:is|are|shall be|will be)\s+)?$", re.I)
BARE_PRIORITY = re.compile(r"\bSections? (" + GROUP + r") (?:prevails?|takes? precedence)\b(?! over\b)", re.I)
NEGATED_PRIORITY = re.compile(r"\b(?:not|never|neither|without(?: being)?)(?: (?:necessarily|ever))?\s+$", re.I)


def priority_graph(flat: dict[str, str]):
    """明示された主語と向きを保つ。辺は下位の条から優先する条へ向ける。

    >>> _, edges = priority_graph({'1.1': 'This rule prevails over Section 2.1.', '2.1': 'Subject to Section 1.1.'})
    >>> dict(edges)
    {'2.1': {'1.1'}}
    >>> _, edges = priority_graph({'1.1': 'This rule does not affect Section 2.1.', '2.1': 'This rule does not narrow Section 1.1.'})
    >>> dict(edges)
    {}
    >>> _, edges = priority_graph({'1.1': 'Section 2.1 is subject to Section 3.1.', '2.1': '', '3.1': ''})
    >>> dict(edges)
    {'2.1': {'3.1'}}
    >>> _, edges = priority_graph({'1.1': 'Subject to Section 2.1(a).', '2.1': ''})
    >>> dict(edges)
    {'1.1': {'2.1(a)'}}
    >>> _, edges = priority_graph({'1.1': 'This rule is not subject to Section 2.1.'})
    >>> dict(edges)
    {}
    >>> _, edges = priority_graph({'1.1': 'This rule is not only subject to Section 2.1.'})
    >>> dict(edges)
    {'1.1': {'2.1'}}
    """
    def nodes(group):
        out = set()
        for target in reference_targets(group, set(flat)):
            if target.isdigit():
                out.update({k for k in flat if k.split('.')[0] == target} or {target})
            else:
                out.add(target)
        return out

    mentions, edges = [], defaultdict(set)
    for k, v in flat.items():
        for match in PRIORITY.finditer(v):
            if NEGATED_PRIORITY.search(v[:match.start()]):
                continue
            named = PRIORITY_SOURCE.search(v[:match.start()])
            sources = nodes(named[1]) if named else {k}
            targets = nodes(match[2])
            mentions.append((k, v[named.start() if named else match.start():match.end()]))
            relation = match[1].lower()
            if relation.startswith('does not '):
                continue  # 非干渉を優先の辺へ変えない。読む句の一覧には残す。
            for source in sources:
                for target in targets:
                    if relation == 'subject to':
                        edges[source].add(target)
                    else:
                        edges[target].add(source)
        for match in BARE_PRIORITY.finditer(v):
            if NEGATED_PRIORITY.search(v[:match.start()]):
                continue
            mentions.append((k, match.group()))
            for target in nodes(match[1]):
                if target != k:  # 自身が prevails と言うだけでは、何に優先するかは指定していない。
                    edges[k].add(target)
    return mentions, edges


def defined_terms(text: str) -> dict[str, str]:
    """{語: 定義した条}。'"X" means' / '"X" includes' / '(the "X")' の形。"""
    out = {}
    for k, v in clauses(text).items():
        for m in re.finditer(r'(?:^|\(|[\s;])(?:the )?"([A-Z][A-Za-z\- ]+)" (?:means|includes|is|refers to)|\((?:the |each, a |a |an )?"([A-Z][A-Za-z\- ]+)"\)', v):
            out.setdefault(m.group(1) or m.group(2), k)
    return out


LAW = re.compile(r"\b(to the (?:fullest |greatest |maximum )?extent(?: (?:that |permitted by |the law |a jurisdiction |applicable law )[^,.;]{0,40})?|"
                 r"applicable law|under (?:the )?(?:applicable )?law|the law of [a-z ]+?(?=[,.;])|where (?:the |applicable )?law [^,.;]{0,40}|"
                 r"in (?:a|any|each) jurisdiction[^,.;]{0,30}|held (?:invalid|unenforceable|ineffective)|"
                 r"takes? effect[^,.;]{0,30}|is (?:effective|ineffective|valid|void|enforceable)[^,.;]{0,30}|"
                 r"as a matter of (?:law|fact)|by operation of law|whether or not [^,.;]{0,40}(?:subsist|recogni|known)[^,.;]{0,20}|"
                 r"irrevocabl[ey]|perpetual|worldwide|cannot be (?:waived|excluded|limited)[^,.;]{0,20}|"
                 r"(?:intended|third-party) beneficiar(?:y|ies)|consideration|estoppel|covenants?(?= not)|waives?|"
                 # 取りこぼしを減らす受け皿: 法・法域・裁判所・権利の存否を名指す句 (前後 30 字)
                 r"[^,.;]{0,30}\b(?:laws?|jurisdictions?|courts?|statutes?|subsists?|enforce(?:able|d)?|revocab\w+|terminat\w+)\b[^,.;]{0,30})", re.I)
BANDS = (("1c", 1, 4), ("30", 5, 7), ("50", 8, 10), ("2f", 11, 13), ("9b", 14, 16))


ANTE_SG = ("the Work", "this Dedication", "the Dedicator", "the licence", "a licence", "the permission", "a permission",
           "the covenant", "a covenant", "the right", "a right", "the claim", "a claim", "the notice", "a notice", "the text",
           "the model", "the material", "the Reservation", "a Reservation", "the identifier", "the name")
LIST_MOD = re.compile(r"((?:[\w\-]+(?: [\w\-]+){0,3}, ){2,}(?:and |or )[\w\-]+(?: [\w\-]+){0,3}) "
                      r"(resulting from|derived from|in respect of|arising from|arising out of|held by|made by|owned or controlled by|"
                      r"that|which|of the Work|in the Work)\b", re.I)  # 全大文字の条 (§13・§14) も読む (初版は §14.1 を取りこぼした)


def split_candidates(cl: dict[str, str]) -> None:
    """--split: 本文の語が 2 通りに読める候補 (代名詞の先行詞・列挙の後の修飾の掛かり先) を帯ごとに出す。"""
    for who, lo, hi in BANDS:
        rows = []
        for k, v in cl.items():
            if "." not in k or not (lo <= int(k.split(".")[0]) <= hi):
                continue
            flat = " ".join(v.split())
            for sent in re.split(r"(?<=[.;:])\s+", flat):
                for m in re.finditer(r"\b(it|its)\b", sent):
                    before = sent[:m.start()]
                    cands = sorted({a for a in ANTE_SG if a.lower() in before.lower()})
                    if len(cands) >= 2:
                        rows.append(f"§{k} (p) '{m.group(1)}' の先行詞の候補 {cands}: …{sent[max(0, m.start() - 70):m.end() + 30]}…")
                for m in LIST_MOD.finditer(sent):
                    rows.append(f"§{k} (m) 列挙「{m.group(1)[-60:]}」の後の '{m.group(2)}' —— 最後の項だけか、全体か")
        print(f"\n## {who}（§{lo}〜§{hi}）: {len(rows)} 件")
        for r in rows:
            print(f"- {r[:260]}")


def law_phrases(cl: dict[str, str]) -> None:
    """--law: 条ごとに法に頼る句を抜き、5 人の帯に分けて出す。"""
    for who, lo, hi in BANDS:
        rows = [(k, sorted({" ".join(m.group(0).split()).lower() for m in LAW.finditer(" ".join(v.split()))}))
                for k, v in cl.items() if "." in k and lo <= int(k.split(".")[0]) <= hi]
        rows = [(k, ps) for k, ps in rows if ps]
        print(f"\n## {who}（§{lo}〜§{hi}）: {len(rows)} 条・{sum(len(p) for _k, p in rows)} 句")
        for k, ps in rows:
            print(f"- §{k}: " + " / ".join(f"「{p}」" for p in ps))


def this_section_hits(flat: dict[str, str]) -> list[tuple[str, str]]:
    """(h) 小項 (N.M) の中の "this Section" —— 節か小項かが割れる。Check 468ab が 0 を保つ (T84〜T88 で 0 にした)。"""
    out = []
    for k, v in flat.items():
        if "." in k:
            for m in re.finditer(r"\b[Tt]his Section\b", v):  # 文頭の "This Section" も同じく割れる
                out.append((k, v[max(0, m.start() - 40):m.end() + 40]))
    return out


def negated_condition_hits(flat: dict[str, str]) -> list[tuple[str, str]]:
    """(r) 条件の句 (Where / If / Unless / To the extent / So far as) の中に否定と or / nor が在るもの。Check 468ab が 0 を保つ
    (T126 で §14.2 を 0 にした・2026-11-20)。"whether or not" は条件の句に数えない。
    cannot も否定として読む。登録済みの §9.2 mutation がこの形を戻す (2026-12-01)。

    >>> negated_condition_hits({'9.2': 'If it cannot be reformed or enforced, it is severed.'})
    [('9.2', 'If it cannot be reformed or enforced')]
    >>> negated_condition_hits({'9.2': 'If it cannot be reformed, it is severed.'})
    []
    >>> negated_condition_hits({'9.2': 'If it can be reformed or enforced, it is retained.'})
    []
    

    >>> condition = 'Where Section 14.1 does not permit the exclusion or limitation of a liability'
    >>> negated_condition_hits({'14.2': condition + ', it is limited.'})
    [('14.2', 'Where Section 14.1 does not permit the exclusion or limitation of a liability')]
    >>> negated_condition_hits({'14.2': condition.upper() + ', IT IS LIMITED.'})[0][1] == condition.upper()
    True
    >>> long_condition = 'If ' + 'an applicable provision ' * 9 + 'does not permit exclusion or limitation'
    >>> negated_condition_hits({'8.2': long_condition + ', the rest applies.'})[0][1] == long_condition
    True
    >>> negated_condition_hits({'14.2': 'Where Section 14.1 permits exclusion or limitation, it is not effective.'})
    []
    >>> negated_condition_hits({'14.2': 'Whether or not Section 14.1 applies, the right survives.'})
    []
    >>> negated_condition_hits({'8.2': 'IF neither exclusion nor limitation is permitted; the rest applies.'})
    [('8.2', 'IF neither exclusion nor limitation is permitted')]
    """
    out = []
    for k, v in flat.items():
        # 条番号・数値の点は条件の終端ではない。160 字で黙って落とさず、大小文字を含めて条件全体を読む。
        for m in re.finditer(r"(?:^|[.;:]\s+|,\s+|\(\w\)\s+)"
                             r"((?:Where|If|Unless|To the extent(?: that)?|So far as)\b"
                             r"(?:[^,.;]|(?<=\d)\.(?=\d))*)(?=,|[.;](?!\d)|$)", v, re.I):
            c = m.group(1)
            if re.search(r"\b(?:not|no|neither|never|without|cannot)\b", c, re.I) and re.search(r"\b(?:or|nor)\b", c, re.I):
                out.append((k, c))
    return out


# (u) の中の項に在ると、or (and) がその名詞句・動詞句の内側で結ぶと示す語 (限定詞・否定・前置詞の to/by・動詞)。項の頭だけでなく
# 途中も見る: *extract and re-utilise the whole or any substantial part* (1.0〜1.4 の 7.2) は or が *the whole* の内側で結ぶ。
_GROUPING_WORD = re.compile(r"\b(?:any|the|a|an|each|every|not|to|by|otherwise|its|their|his|her|all|no|such|that|this|those|"
                            r"these|is|are|was|does|do|has|have|may|must|shall|will|can)\b", re.I)
# Z が前置詞なら、2 つ目の接続詞は新しい前置詞句をつなぐ (*in any current or future medium and for any number* —— CC0 の対照・2026-12-17)
_PREP = re.compile(r"(?:for|to|by|of|under|in|on|with|from|at|as|through|without)$", re.I)
_WORD = r"[\w'’-]+"


def mixed_coordination_hits(flat: dict[str, str]) -> list[tuple[str, str]]:
    """(u) 区切り (カンマ・セミコロン・括弧・引用符) の無い 1 つの句の中の *X and Y or Z* / *X or Y and Z* —— (X and Y) or Z か
    X and (Y or Z) かで掛かりが割れる (2026-12-17・Hermes の issue 8995: PR 8969 が 10.1 を *name and version or the identifier*
    へ詰め、識別子だけの通知 (SPDX の 1 行) が適用の道から外れる読みが立った。main の形はカンマと 2 つ目の *that bears* で道を
    分けていた)。読む候補であって欠陥の証拠ではない。Check 468an (ADVISORY・議題 125) が草案で 0 を保つ。次の形は、語がまとまりを閉じるので数えない: 中の項 Y が限定詞・否定・動詞を
    含む (*and any adaptation or collection* —— or は any の内側)、句の前に whether / either / both / neither / between が在る、
    Z が前置詞 (*for X and Y or for Z*・*in X or Y medium and for Z*)。助動詞 (may / must …) も項の中で
    まとまりを閉じる語に数える。

    >>> mixed_coordination_hits({'10.1': "a notice giving this Dedication's name and version or the identifier ACD-1.6, for example"})
    [('10.1', "a notice giving this Dedication's name and version or the identifier ACD-1.6")]
    >>> mixed_coordination_hits({'10.1': 'a notice that names this Dedication by name and version, or that bears the identifier'})
    []
    >>> mixed_coordination_hits({'10.1': "a notice giving this Dedication's name and version, or the identifier ACD-1.6"})  # カンマを戻した形 (議題 125 の条件 (d))
    []
    >>> mixed_coordination_hits({'4.3': 'the Work and any adaptation or collection containing it'})
    []
    >>> mixed_coordination_hits({'7.2': 'You may extract and re-utilise the whole or any substantial part'})
    []
    >>> mixed_coordination_hits({'5.2': 'authorises circumventing such measures and removing or altering information'})
    [('5.2', 'authorises circumventing such measures and removing or altering information')]
    >>> mixed_coordination_hits({'5.2': 'authorises circumventing such measures and the removal or alteration of information'})
    []
    >>> mixed_coordination_hits({'1.10': 'permission for text and data mining or for the development of a model'})
    []
    >>> mixed_coordination_hits({'2.2': 'whether copies and adaptations or neither are made'})
    []
    >>> mixed_coordination_hits({'4': 'add Your own copyright statement to Your modifications and may provide additional or different terms'})
    []
    >>> mixed_coordination_hits({'2': 'in any current or future medium and for any number of copies'})
    []
    >>> mixed_coordination_hits({'2.2': 'COPIES AND ADAPTATIONS OR TRANSLATIONS'})
    [('2.2', 'COPIES AND ADAPTATIONS OR TRANSLATIONS')]
    """
    out = []
    pat = re.compile(rf"({_WORD})\s+(and|or)\s+((?:{_WORD}\s+){{0,3}}?{_WORD})\s+(and|or)\s+({_WORD})", re.I)
    for k, v in flat.items():
        for seg in re.split(r'[,;:()"“”]\s*|\.(?!\d)\s*', " ".join(v.split())):  # 数の点 (ACD-1.6・10.1) は区切らない
            for m in pat.finditer(seg):
                x, a, mid, b, z = m.groups()
                if a.lower() == b.lower() or _GROUPING_WORD.search(mid) or re.search(r"\b(?:and|or|nor)\b", mid, re.I):
                    continue
                pre = seg[:m.start()]
                if re.search(r"\b(?:whether|either|both|neither|between)\b", pre + " " + x, re.I):
                    continue
                if _PREP.match(z):
                    continue
                # 文脈: X の前の 40 字から、Z の後の 2 語まで
                tail = re.match(r"(?:\s+\S+){0,2}", seg[m.end():]).group(0)
                out.append((k, (seg[max(0, m.start() - 40):m.end()] + tail).strip()))
    return out


EXCEPTION = re.compile(r"\b(?:except(?: as (?:to|in))?|other than(?: as)?|save as|unless|but not)\b[^.;]{0,200}?\bSections? (\d+\.\d+(?:\([a-z]\))?(?:(?:,? (?:and|or) |, )\d+\.\d+(?:\([a-z]\))?)*)", re.I)  # 窓 200 字 (2026-12-10: 2.1 の *except a share … under Section 7.2* は約 180 字)


def exception_cycles(flat: dict[str, str]) -> list[tuple[str, str]]:
    """(s) 2 つの条が互いを例外として名指す組 (A は「B が述べる場合を除き」・B は「A が述べる場合を除き」) —— どちらの例外が先に
    効くかを本文が決めず、読みが循環する (2026-12-10・議題 108 の T192 (a′) にドシエが当てた反例: 10.4 の *other than as Section
    10.2 states* と 10.2 の T289 *Except as to a statement that Section 10.4 describes*)。Check 468af (ADVISORY) が 0 を保つ。
    優先の語 (subject to / notwithstanding) の循環は (j) が見る。例外の語から *Section N.M* までの窓は 200 字 (2026-12-10 に 80 字から
    広げた: 議題 108 の後の A6 の試作で、2.1 の *except a share in a co-owned right … under Section 7.2* が約 180 字あり、80 字の窓は
    2.1 → 7.2 を例外の辺として数えていなかった。広げても main と A6 の輪は 0 のまま)。

    >>> exception_cycles({'10.2': 'Except as to a statement that Section 10.4 describes, a notice adds nothing.',
    ...                   '10.4': 'Each person applies it, other than as Section 10.2 states.'})
    [('10.2', '10.4')]
    >>> exception_cycles({'10.2': 'Except as to a statement that Section 10.4 describes, a notice adds nothing.',
    ...                   '10.4': 'Each person applies it, other than to material passed on; see Section 10.2.'})
    []
    >>> exception_cycles({'6.1': 'Nothing is implied, except as Sections 2.3, 2.5(d), and 7.2 state.',
    ...                   '7.2': 'It binds successors, other than as Section 6.1 states.'})
    [('6.1', '7.2')]
    """
    edges: dict[str, set[str]] = {}
    for k, v in flat.items():
        for m in EXCEPTION.finditer(v):
            # 列 (*Sections 2.3, 2.5(d), and 7.2*) の全部の番号を辺にする (2026-12-10: 初版は最初の番号だけで、6.1 → 2.5・7.2 を見落とした)
            #   限界: 窓の中の *in breach of Section 2.5, 5.1, …* (8.2(c)) のような、例外でない名指しも辺になる (main で 8.2 → 2.5・5.1・5.2・
            #   5.3・5.6)。相手が 8.2 を例外の語で名指さない限り輪にならないので、誤った輪は出ない (main・111 の束・A6 で輪 0 を確かめた)
            for n in re.findall(r"\d+\.\d+", m.group(1)):
                if n != k.split("(")[0]:
                    edges.setdefault(k, set()).add(n)
    return sorted({tuple(sorted((a, b))) for a, rs in edges.items() for b in rs if a in edges.get(b, set())})


LIMITED_ACTS = re.compile(r"\b(?:assert|exercis|authoris|authoriz|assist|impos|reserv|transfer|licen[cs]|grant)", re.I)


# 否定の約束 (*will not*・*will make none*・*covenants to make none*) は肯定の約束でない (2026-12-14・議題 117 の T371:
#   3.1 の *will make none* を *covenants to make none* にすると、*covenants to* の側だけ除外が無く 468ah が 3.1 を gap と読んだ)
AFFIRMATIVE = re.compile(r"\b(?:will |covenants? to |undertakes? to )(?!not\b|be\b|make none\b)(\w+)")


GENERAL_ORDER = re.compile(r"\bSection \d+(?:\.\d+)? does not limit an order to perform (?:a|any|every) covenant or undertaking\b")


def affirmative_promises(flat: dict[str, str]) -> list[tuple[str, str, str, str]]:
    r"""Dedicator の肯定の約束 (*will* + 動詞・*covenants to* + 動詞・*undertakes to* + 動詞) を [(条, 動詞, 区分, 断片)] で返す。区分:
    "order" = 条が「8.2 は履行の命令を制限しない」(*does not limit an order to perform*) と言う (T266 の型 —— 7.6・10.4)、
    "general" = 条の側には何も無く、免責の条の一般の文 (*Section 8.2 does not limit an order to perform a covenant or undertaking*) だけが受ける、
    "subject" = 条が Section 8 に服すると言う、"act" = 動詞が免責の例外の行為の型 (LIMITED_ACTS) に当たる、"gap" = どれでもない
    (例外の列が条を名指していても、例外は行為の責任だけを外すので、不作為の違反は免責の内に残る)。

    >>> sorted(c for _k, _v, c, _s in affirmative_promises({
    ...     '7.6': 'The Dedicator covenants to sign it. That covenant is subject to Section 8.2, which does not limit an order to perform it.',
    ...     '2.5': 'The Dedicator covenants not to assert it, and will identify the rights.',
    ...     '5.6': 'The Dedicator will not assert a right.'}))
    ['gap', 'order']
    >>> sorted((k, c) for k, _v, c, _s in affirmative_promises({'2.5': 'The Dedicator covenants: (a) it will identify X. That undertaking '
    ...     'is subject to Section 8.2, which does not limit an order to perform it; (b) it will notify Y; (c) nothing.'}))
    [('2.5', 'gap'), ('2.5', 'order')]
    >>> affirmative_promises({'3.1': 'The Dedicator makes no Reservation, and covenants to make none that identifies the Work.'})
    []

    免責の条の一般の文 (*Section 8.2 does not limit an order to perform a covenant or undertaking*) は全ての約束に掛かる:

    >>> sorted(c for _k, _v, c, _s in affirmative_promises({'2.5': 'The Dedicator will identify the rights.', '7.6': 'The Dedicator '
    ...     'covenants to sign it.', '8.2': 'Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication.'}))
    ['general', 'general']
    """
    out = []
    # 免責の条が全ての約束について履行の命令を制限しないと言う一般の文 (議題 117 の材料・Claude Duet の構造の書き直し: 2.5(a)・7.6・10.4
    #   の 3 か所の *is subject to Section 8.2, which does not limit an order to perform it* を 8.2 の 1 文に寄せた) は、全ての約束を order にする
    general = any(GENERAL_ORDER.search(v) for v in flat.values())
    for k, v in flat.items():
        if not re.search(r"\bDedicator\b", v):
            continue
        for m in AFFIRMATIVE.finditer(v):
            # 区分は約束の後から、その肢の終わり (「; (b) 」の型) か条の終わりまでで読む (2026-12-10・本文の A1: 2.5(a) の中の
            #   *That undertaking is subject to Section 8.2, which does not limit an order to perform it;* —— 条の頭でなく肢の中の次の文)。
            #   条の全体で読むと、同じ条の別の肢の文で別の約束まで order に数える
            end = re.compile(r";\s*(?:and |or )?\([a-z]\)\s").search(v, m.end())
            span = v[m.start():end.start() if end else len(v)]
            kind = ("order" if re.search(r"\bdoes not limit an order to perform\b", span)
                    else "subject" if re.search(r"\bsubject to Section 8\b", span) else None)
            # 条の側に何も無く (行為の型でもなく)、免責の条の一般の文だけが受ける約束は "general" と分けて数える (2026-12-14・機械層の
            #   逆側: 一般の文が在る限り、後で足した約束も黙って閉じたと数えられる —— Check 468ah の OK の文が別に名指す)
            out.append((k, m.group(1), kind or ("act" if LIMITED_ACTS.match(m.group(1)) else "general" if general else "gap"),
                        v[max(0, m.start() - 4):m.end() + 40].strip()))
    return out


def affirmative_gaps(flat: dict[str, str]) -> list[tuple[str, str, str]]:
    r"""(t) 肯定の約束のうち、免責の例外の行為の型に当たらず、条が履行の命令の文も Section 8 に服するとも言わないもの (affirmative_promises
    の "gap")。2026-12-10・5 回目の読みで 4 席が 2.5(a) の *will identify* に当てた・統合の依頼。Check 468ah (ADVISORY) が 0 を保つ。

    >>> limit = 'THE DEDICATOR IS NOT LIABLE UNDER THIS DEDICATION, except liability for asserting a claim in breach of Section 2.5.'
    >>> affirmative_gaps({'2.5': 'The Dedicator covenants not to assert it, and will identify the rights it assigned.', '8.2': limit})
    [('2.5', 'identify', 'and will identify the rights it assigned.')]
    >>> affirmative_gaps({'10.4': 'That Dedicator will identify it. That undertaking binds that Dedicator, is subject to Section 8.', '8.2': limit})
    []
    >>> affirmative_gaps({'5.6': 'The Dedicator will not assert a right.', '3.1': 'The Dedicator will make none.', '8.2': limit})
    []
    """
    if not any(re.search(r"NOT LIABLE|is not liable", v) for v in flat.values()):
        return []
    return [(k, verb, snip) for k, verb, kind, snip in affirmative_promises(flat) if kind == "gap"]


def orphan_that_person(flat: dict[str, str]) -> list[tuple[str, str]]:
    r"""(w) 文の中に先行詞の名詞 *person* が無いまま *that person* を使う文 [(条, 文の頭)] (2026-12-12・issue 8640 (Claude Duet)): 2.4 の
    *"Everyone holds these licences directly …, whether or not that person has yet received …"* は *Everyone* を *that person* で受け、
    1.12 の *"person" includes an entity* の規則が *everyone* に掛かるかで読みが割れる。Check 468aj (ADVISORY) が 0 を保つ。

    >>> orphan_that_person({'2.4': 'Everyone holds it, whether or not that person has received it. Each person may use it, and that person may sue.'})
    [('2.4', 'Everyone holds it, whether or not that person has received it.')]
    """
    out = []
    for k, v in flat.items():
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z(])", v):
            m = re.search(r"\bthat person\b", s)
            if m and not re.search(r"\bpersons?\b", s[:m.start()]):
                out.append((k, s.strip()[:120]))
    return out
PURPOSE_DECL = re.compile(r"\bThe (purpose|intent|intention|aim|object|goal) of this Dedication is\b"
                          r"|\bis (?:its|the) (purpose|intent|intention|aim|object|goal)(?: of this Dedication)?\b", re.I)


def purpose_declarations(flat: dict[str, str]) -> list[tuple[str, str]]:
    r"""(x) 献呈の目的 (purpose / intent / aim …) を言い切る句 [(条, 句)] —— 2 つ以上の条に在れば、中身の違う 2 つの *the purpose* が残る
    (2026-12-13・issue 8789 (Claude Duet): 2.2 末文の *The purpose of this Dedication is that every type of use … be permitted* と
    7.1 の *that reliance is its purpose*。Chestek 氏の「全ての語に意味がある」読みでは両方に意味を与えねばならない)。
    「preserving its purpose」のような目的を指すだけの句は数えない。Check 468ak (ADVISORY) が 1 条以下を保つ。

    >>> purpose_declarations({'2.2': 'The purpose of this Dedication is that use be permitted.', '7.1': 'and that reliance is its purpose.',
    ...                       '9.2': 'reformed while preserving its purpose.'})
    [('2.2', 'The purpose of this Dedication is'), ('7.1', 'is its purpose')]
    """
    return [(k, m.group(0)) for k, v in flat.items() for m in PURPOSE_DECL.finditer(v)]


def limiter_general_only(flat: dict[str, str]) -> list[str]:
    r"""免責の条の一般の文 (*Section N does not limit an order to perform a covenant or undertaking*) だけが閉じている約束の条 (2026-12-14・
    議題 118 の T378・機械層の逆側): 一般の文を外すと limiter_gaps が名指す約束。一般の文が在る限り、後で足した約束もここへ黙って入る
    ので、Check 468ab の OK の文が別に名指す (BLOCKING の判定には入れない)。

    >>> limit = 'THE DEDICATOR IS NOT LIABLE FOR DAMAGE ARISING OUT OF THIS DEDICATION.'
    >>> limiter_general_only({'5.1': 'The Dedicator covenants to sign it.',
    ...                       '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})
    ['5.1']
    >>> limiter_general_only({'3.1': 'The Dedicator makes no Reservation, and covenants to make none.',
    ...                       '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})
    []
    >>> limiter_general_only({'5.1': 'The Dedicator covenants not to sue You.', '14.1': limit})
    []
    """
    without = {k: re.sub(r"[^.]*\bdoes not limit an order to perform (?:a|any|every) covenant or undertaking\b[^.]*\.", "", v)
               for k, v in flat.items()}
    closed = {pk for _lk, _p, op in limiter_gaps(flat) for pk in op}
    return sorted({pk for _lk, _p, op in limiter_gaps(without) for pk in op} - closed, key=lambda s: tuple(map(int, s.split("."))))


def limiter_gaps(flat: dict[str, str]) -> list[tuple[str, str, list[str]]]:
    """(k) 責任を外す条が、同じ節のどの条も例外として名指していない Dedicator の約束の条 (問い 9 (a) の型)。
    Check 468ab が 0 を保つ (T83・T88 で 0 にした)。参照だけでは例外・優先関係を証明しない。

    >>> promise = {'5.1': 'The Dedicator covenants not to sue You.'}
    >>> limit = 'THE DEDICATOR IS NOT LIABLE FOR DAMAGE ARISING OUT OF THIS DEDICATION.'
    >>> def gaps(extra='', covenant=promise['5.1']):
    ...     return [row[2] for row in limiter_gaps({'5.1': covenant, '14.1': limit + extra})]
    >>> gaps(' See Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 14 excludes liability for a breach of Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 14 does not limit liability for breach of Section 5.1.')
    []
    >>> gaps(' Section 14 does limit liability for breach of Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 13 does not limit liability for breach of Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 14 does not limit liability for misconduct. See Section 5.1.')
    [['5.1']]
    >>> gaps(covenant=promise['5.1'] + ' See Section 14.')
    [['5.1']]
    >>> gaps(covenant=promise['5.1'] + ' This covenant is subject to Section 14.')
    []
    >>> gaps(covenant=promise['5.1'] + ' This covenant is not subject to Section 14.')
    [['5.1']]
    >>> gaps(covenant='The Dedicator covenants, subject to Section 14, to sign it.')
    []
    >>> gaps(covenant='The Dedicator covenants, subject to Section 15, to sign it.')
    [['5.1']]
    >>> cases = {**promise, '2.5': promise['5.1'], '8.6': promise['5.1'], '14.1': limit,
    ...          '14.2': "Section 14 does not limit the Dedicator's liability for asserting a claim, "
    ...                  'or exercising a right, in breach of a covenant in Section 2.5, 5, or 8.6.'}
    >>> limiter_gaps(cases)
    []
    >>> cases['14.2'] = ('Section 14.1 does not limit: (a) liability for misconduct; or '
    ...                 '(b) liability for asserting a claim, or exercising a right, '
    ...                 'in breach of Section 2.5, 5.1, or 8.6.')
    >>> limiter_gaps(cases)
    []
    >>> cases['14.2'] = cases['14.2'].replace('does not limit:', 'does limit:')
    >>> limiter_gaps(cases)[0][2]
    ['5.1', '2.5', '8.6']

    本文が約束と名指す条 (7.4 の "the covenants in Sections …") は、主語の型に当たらなくても約束に数える (2026-12-05):

    >>> declared = {'3.1': 'The Dedicator has made no reservation and will make none.',
    ...             '5.1': promise['5.1'], '7.4': 'Anyone may rely on the covenants in Sections 3.1 and 5.1.',
    ...             '8.2': 'THE DEDICATOR IS NOT LIABLE ARISING OUT OF THIS DEDICATION. Section 8.2 does not limit: '
    ...                    '(c) liability for asserting a claim in breach of Section 5.1.'}
    >>> limiter_gaps(declared)[0][2]
    ['3.1']
    >>> declared['8.2'] = declared['8.2'].replace('of Section 5.1.', 'of Section 3.1 or 5.1.')
    >>> limiter_gaps(declared)
    []

    行為の列と約束の違反の列を並べる形 (議題 116 の T368 (c)・*or for a breach of a covenant in Section 3.1*) も例外として読む:

    >>> declared['8.2'] = declared['8.2'].replace('in breach of Section 3.1 or 5.1.', 'in breach of Section 5.1, or for a breach of a covenant in Section 3.1.')
    >>> limiter_gaps(declared)
    []

    T368 (c) の二つの列。2.5(a) の undertaking の従属は 2.5 の不主張を覆わない。
    5.1 は行為 (条件の執行) と約束の違反 (課すこと) の双方に要る。

    >>> mixed = {'2.5': 'The Dedicator covenants not to assert or exercise a right. The Dedicator will identify it. '
    ...                 'That undertaking is subject to Section 8.2.',
    ...          '5.1': 'The Dedicator covenants that it will not, by contract, impose a condition.',
    ...          '5.2': promise['5.1'], '3.1': promise['5.1'], '7.5': promise['5.1']}
    >>> def omissions(acts='2.5, 5.1, or 5.2', covenants='3.1, 5.1, or 7.5'):
    ...     clause = (limit + ' Section 8.2 does not limit: (c) liability for asserting a claim or exercising a right, '
    ...               f'in breach of Section {acts}, or for a breach of a covenant in Section {covenants}.')
    ...     return [row[2] for row in limiter_gaps({**mixed, '8.2': clause})]
    >>> omissions()
    []
    >>> omissions(acts='5.1 or 5.2')
    [['2.5']]
    >>> omissions(acts='2.5 or 5.2')
    [['5.1']]
    >>> omissions(covenants='3.1 or 7.5')
    [['5.1']]
    >>> omissions(acts='2.5 or 5.2', covenants='3.1 or 7.5')
    [['5.1']]
    >>> omissions(acts='5.2, 2.5, or 5.1', covenants='7.5, 3.1, or 5.1')
    []
    >>> mixed['7.6'] = 'The Dedicator covenants to sign it. That covenant is subject to Section 8.2.'
    >>> omissions()
    []

    同じ節の一般の文 (*Section 14 does not limit an order to perform a covenant or undertaking*) は約束の側の従属の文の代わりになる:

    >>> limiter_gaps({'5.1': 'The Dedicator covenants to sign it.', '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})
    []

    一般の文は履行の命令だけを言うので、否定の約束 (主張しない) は閉じない —— 列に無ければ違反の責任が免責の内に残る:

    >>> limiter_gaps({'5.1': promise['5.1'], '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})[0][2]
    ['5.1']
    >>> limiter_gaps({'5.1': promise['5.1'], '14.1': limit + ' Section 14 does not limit an order to perform a covenant.'})[0][2]
    ['5.1']
    """
    out = []
    # 責任を外す条だけ (保証の否認と依拠の否認は約束の違反の責任を外さないので数えない・初版は §6.3 と §13.2 で 26 件の雑音)
    limiters = [k for k, v in flat.items() if re.search(r"NOT LIABLE|is not liable", v) and re.search(r"this dedication", v, re.I)]
    # 約束の主語が Dedicator の文だけ (他の条の約束を名指すだけの条 —— §4.6・§11.4 —— は約束ではない・2026-11-16 に 2 件の雑音)
    promises = [k for k, v in flat.items()
                if re.search(r"\bDedicator(?:'s)?(?: further| also| irrevocably)? (?:covenants?|will not|undertakes?|agrees? not)\b", v)
                # 名詞の「undertaking」で Dedicator を縛る条も約束 (2026-11-19・2f: §2.6 "This undertaking binds that Dedicator" を見落とした)
                or re.search(r"\b(?:undertaking|covenant|promise) binds (?:only )?(?:that|the) Dedicator\b", v)
                # 主語の後に別の動詞を挟んで並ぶ約束 (2026-12-15: 3.1 *The Dedicator makes no Reservation …, and covenants to make none*。
                #   7.4 の約束の列 (T379 で消えた) が名指している間は declared で拾えた —— 週次 probe の MISATTRIBUTED)
                or re.search(r"\bThe Dedicator\b[^.;]{0,120}?,? and covenants?\b", v)]
    # 本文が自分で約束と呼ぶ条も数える (2026-12-05・統合の依頼・議題 90 の T209): 7.4 の "the covenants in Sections 2.5, 5.1, … and 7.5"
    #   が名指す条。主語の型 (Dedicator covenants / will not …) に当たらない約束 (T209 の 3.1 *and will make none*) は、8.2(c) の例外の
    #   列から落としても黙っていた。名指しは約束の集合を広げるだけで、例外を閉じる側 (does not limit … in breach of …) の読みは変えない
    declared = {n for v in flat.values()
                for grp in re.findall(r"\bcovenants? in Sections? (\d+\.\d+(?:(?:, | or | and |, or |, and )\d+\.\d+)*)", v)
                for n in re.findall(r"\d+\.\d+", grp)}
    promises += [k for k in sorted(declared, key=lambda s: tuple(map(int, s.split(".")))) if k in flat and k not in promises]
    for lk in limiters:
        # 同じ節の他の条が置く例外も数える (T83 は §14.1 の免責の例外を §14.2 に置いた)。
        sib = " ".join(v for c, v in flat.items() if c.split(".")[0] == lk.split(".")[0])
        top = lk.split(".")[0]
        target = r"(?:" + re.escape(lk) + "|" + re.escape(top) + r")(?=\s|[,.;]|$)(?!\.\d)"
        named = set()
        split_gaps = set()
        # 条番号の点では文を切らない。明示の「does not limit」の文の、違反の責任の対象だけを読む。
        # 単なる See / excludes / 別の節の免責 / 次の文の参照は、例外として扱わない。
        for sentence in re.split(r"\.(?!\d)(?:\s+|$)", sib):
            carveout = re.search(r"\bSection " + target + r" does not limit\s*", sentence, re.I)
            if not carveout:
                continue
            tail = sentence[carveout.end():]
            for part in re.split(r";\s*(?:or\s+)?", tail.lstrip(": "), flags=re.I):
                liability = re.match(r"(?:\([a-z]\)\s*)?(?:the Dedicator's )?liability\b(.*)", part, re.I)
                if not liability:
                    continue
                # *for a breach of a covenant in Section 3.1, 5.1, or 7.5* (2026-12-14・議題 116 の T368 (c)) の冠詞も読む
                acts, covenants = set(), set()
                for kind, grp in re.findall(
                        r"\b(?:in|for) (?:a )?breach of( a covenant in)? Sections? "
                        r"(\d+(?:\.\d+)?(?:(?:, | or | and |, or |, and )\d+(?:\.\d+)?)*)",
                        liability.group(1), re.I):
                    (covenants if kind else acts).update(re.findall(r"\d+(?:\.\d+)?", grp))
                named.update(acts, covenants)
                # 議題 116・T368 (c) の同じ肢に二つの列がある場合だけ。和集合では 5.1 の片落ちが見えず、
                # 2.5 の消失も (a) の That undertaking is subject to ... で隠れる。旧版の単独の列には求めない。
                if acts and covenants and re.search(r"\basserting a claim or exercising a right\b", part, re.I):
                    for pk in promises:
                        wording = flat[pk]
                        if (pk not in acts and re.search(r"\bDedicator covenants not to assert or exercise\b", wording, re.I)
                                and re.search(r"\bThat undertaking\b", wording, re.I)):
                            split_gaps.add(pk)
                        if ((pk not in acts or pk not in covenants)
                                and re.search(r"\bcovenants that it will not\b[^.;]*\bimpose\b[^.;]*\ba condition\b", wording, re.I)):
                            split_gaps.add(pk)
        # 約束の側は、その約束を主語に免責への従属を明示した場合だけ閉じる。名指しだけでは足りない。
        # 約束の動詞に直に従属を付けた形 (*The Dedicator covenants, subject to Section 8.2, …, to sign*) も同じ効果で閉じる
        #   (2026-12-13・T357・Claude Duet: 7.6 の 2 文を 1 文にした。前の形の 2 文目は約束を主語に従属を言い直すだけだった)
        treatment = (r"\b(?:(?:This|That|The) (?:undertaking|covenant|promise) "
                     r"(?:binds (?:only )?(?:that|the) Dedicator, )?is subject to Section "
                     r"|Dedicator (?:covenants?|undertakes?), subject to Section )" + target)
        # 同じ節が全ての約束について履行の命令を制限しないと言う一般の文を置けば、約束の側の従属の文と同じ効果で閉じる
        #   (議題 117・118 の T378・Claude Duet: 2.5(a)・7.6・10.4 の従属の文を 8.2 の 1 文に寄せた)。ただし 8.2(c) の二つの列の片落ち
        #   (split_gaps・Codex の #8902) は一般の文では閉じない —— 列は行為の責任の例外で、一般の文は履行の命令だけを言う
        general_here = re.search(r"\bSection " + target + r" does not limit an order to perform (?:a|any|every) covenant or undertaking\b", sib)
        # 一般の文が守るのは履行の命令だけで、損害の責任ではない (2026-12-15・週次 probe の MISATTRIBUTED 2 件): 否定の約束 (主張しない・
        #   留保をしない・課さない) を持つ条は、8.2(c) の列に無ければ違反の責任が免責の内に残る —— 一般の文では閉じない
        negative = re.compile(r"\b(?:covenants? not to|will not|covenants? that it will not|agrees? not to|(?:covenants? to|will) make none)\b", re.I)
        open_ = [pk for pk in promises if pk != lk and
                 (pk in split_gaps or ((not general_here or negative.search(flat[pk])) and pk not in named
                                       and pk.split(".")[0] not in named and not re.search(treatment, flat[pk], re.I)))]
        if open_:
            m = re.search(r"arising out of this dedication[^,.]*|this dedication", flat[lk], re.I)
            out.append((lk, m.group(0)[:60], open_))
    return out


def main(argv: list[str]) -> int:
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    law = "--law" in argv
    split = "--split" in argv
    argv = [a for a in argv if a not in ("--law", "--split")]
    if len(argv) > 1:
        print("ERROR: 本文は 1 つだけ指定する", file=sys.stderr)
        return 2
    try:
        path = Path(argv[0]) if argv else working_draft()
        text = path.read_text(encoding="utf-8")
        cl = clauses(text)
    except (OSError, ValueError) as exc:
        print(f"ERROR: 草案の掃引を開始できない: {exc}", file=sys.stderr)
        return 2
    flat = {k: " ".join(v.split()) for k, v in cl.items()}
    terms = defined_terms(text)
    if law:
        print(f"# {path.name}: 法に頼る句 (条ごと・5 人の帯)")
        law_phrases(cl)
        return 0
    if split:
        print(f"# {path.name}: 本文の語が 2 通りに読める候補 (代名詞の先行詞・列挙の後の修飾・5 人の帯・THIRD §19 の入力)")
        split_candidates(cl)
        return 0
    try:
        priority_mentions, edges = priority_graph(flat)
    except ValueError as exc:
        print(f'STOP: {exc}', file=sys.stderr)
        return 2
    print(f"# {path.name}: 条 {len(cl)}・定義語 {len(terms)} ({', '.join(sorted(terms))})")
    found: dict[str, list[str]] = defaultdict(list)

    for k, v in flat.items():
        # (a) 定義語の小文字 —— 冠詞・限定詞の後だけ (一般の "a work" は数えない)
        for t in terms:
            if " " in t or t in ("You", "Your"):
                continue
            for m in re.finditer(r"\b(the|this|that|such|each|any|every)( " + re.escape(t.lower()) + r"s?)\b", v):
                found["a"].append(f"§{k} 「{m.group(0)}」 —— 定義語 {t} (§{terms[t]}) を小文字で")
        # (b) 定義の無い大文字の語 (文頭と引用符の中と全大文字の文を除く)
        if not re.search(r"[A-Z]{6,}", v[:40]):
            body = re.sub(r'"[^"]*"', '""', v)
            for tm in sorted(terms, key=len, reverse=True):  # 定義語 (複数語を含む) を先に消す
                body = re.sub(r"\b" + re.escape(tm) + r"s?\b", "x", body)
            for m in re.finditer(r"(?<=[a-z,;] )([A-Z][a-z]+(?: [A-Z][a-z]+)*)", body):
                w = m.group(1)
                if not any(w == t or w.startswith(t) or t.startswith(w) for t in terms) and w.split()[0] not in PROPER:
                    found["b"].append(f"§{k} 「{w}」")
        # (d) §15.5 が覆う重ね書き
        for m in re.finditer(r"\bperson or entity\b|\bpersons or entities\b|\bperson\(s\)|\bentity or person\b", v):
            found["d"].append(f"§{k} 「{m.group(0)}」 —— §15.5 は person が entity を含むと言う")
        for rx, typ in ((STANDARD, "e"), (MODAL, "f"), (ARCHAIC, "g")):
            for m in rx.finditer(v):
                s = max(0, m.start() - 45)
                found[typ].append(f"§{k} 「{m.group(0)}」: …{v[s:m.end() + 45]}…")
        # (h) 小項の中の "this Section"
        for _k, ctx in this_section_hits({k: v}):
            found["h"].append(f"§{k}: …{ctx}… —— §{k.split('.')[0]} か §{k} か")
        for m in re.finditer(r"\band/or\b", v):
            found["i"].append(f"§{k}")
    for lk, phrase, open_ in limiter_gaps(flat):
        found["k"].append(f"§{lk} の射程「{phrase}」で、Dedicator の約束の条 {len(open_)} の名指しが足りない (行為と約束の両列を確認): "
                          + ", ".join("§" + x for x in open_))
    # (l) 同じ条の中の "X or Y" と "X and Y"
    for k, v in flat.items():
        def _pairs(conj):
            return {tuple(sorted(w.lower().rstrip("s") for w in m)) for m in re.findall(r"\b([a-z]{4,}s?) " + conj + r" ([a-z]{4,}s?)\b", v)}
        for a, b in sorted(_pairs("or") & _pairs("and")):
            found["l"].append(f"§{k}: \"{a} or {b}\" と \"{a} and {b}\" が同じ条に在る")
    # (m) "may not"
    for k, v in flat.items():
        for m in re.finditer(r"\bmay not\b", v):
            found["m"].append(f"§{k}: …{v[max(0, m.start() - 50):m.end() + 40]}…")
    # (n) 指示の限定詞の名詞が同じ条のその前に無い
    for k, v in flat.items():
        for m in re.finditer(r"\b(these|those|such)\s+([a-z]+)", v):
            noun = m.group(2)
            if noun in ("as", "a", "an", "the", "that", "who", "whom", "which", "of", "to", "in", "or", "and") or noun.endswith("ed"):
                continue
            stem = noun[:-1] if noun.endswith("s") else noun
            if not re.search(r"\b" + re.escape(stem) + r"s?\b", v[:m.start()].lower()):
                found["n"].append(f"§{k}: '{m.group(0)}' —— 同じ条のその前に '{stem}' が無い: …{v[max(0, m.start() - 50):m.end() + 30]}…")
    # (o) 同じ節の約束の項どうしの除外の食い違い
    PROM_O = re.compile(r"\bcovenants? (?:not|that)\b|\bwill not\b|\bnot to assert\b")
    def _excl_o(u):
        out = []
        for m in re.finditer(r"\bother than ((?:for|under) .+?)(?:\.\s|;|, (?:impose|assert)\b|$)", u):
            # 並びはカンマか、括弧の後の "or" で区切る (T112 の §5.2(b) "(Section 11.1) or for a payment …" はカンマが無い)
            for part in re.split(r"(?:,\s*(?:or\s+)?|(?<=\))\s+or\s+)(?=(?:for|under)\b)", m.group(1)):
                r = re.search(r"\(Sections? ([\d.]+)\)", part)
                out.append("§" + r.group(1) if r else " ".join(part.split()[:4]))
        return out
    groups_o = {}
    for k, v in flat.items():
        units = re.split(r"\s(?=\([a-z]\)\s)", v)
        lead_prom = bool(PROM_O.search(units[0]))
        for i, u in enumerate(units):
            if i == 0 and len(units) > 1 and u.rstrip().endswith(":"):
                continue  # 列挙の導入の句は項に約束を渡すだけ
            if (i and lead_prom) or (i == 0 and PROM_O.search(u)):
                lab = f"§{k}" + (re.match(r"\(([a-z])\)", u).group(0) if i else "")
                groups_o.setdefault(k.split(".")[0], []).append((lab, _excl_o(u)))
    for sec, items in groups_o.items():
        union = sorted({x for _, e in items for x in e})
        for lab, e in items:
            miss = [x for x in union if x not in e]
            if union and miss:
                found["o"].append(f"{lab}: 除外 {e or '無し'} —— 同じ節の他の約束が持つのに無い除外 {miss}")
    # (q) 承継人を縛る言い直しに名指されない約束
    restated, prom_q = set(), []
    for k, v in flat.items():
        if (re.search(r"\bDedicator(?:'s)?(?: further| also| irrevocably)? (?:covenants?|will not|undertakes?|agrees? not|consents?)\b", v)
                or re.search(r"\b(?:undertaking|covenant|promise) binds (?:that|the) Dedicator\b", v)):
            prom_q.append(k)
        for s in re.split(r"(?<=[.;])\s+", v):
            if re.search(r"\bthe persons Section 2\.8 names\b", s):
                restated |= set(re.findall(r"\d+\.\d+", s.split(" bind")[0]))
    if restated:
        for k in prom_q:
            if k not in restated:
                found["q"].append(f"§{k}: Dedicator の約束の条なのに、承継人を縛ると言い直す文（{', '.join('§' + x for x in sorted(restated))} を名指す）に無い")
    # (s) 互いを例外として名指す組 (Check 468af が 0 を保つ・ADVISORY)
    for a, b in exception_cycles(flat):
        found["s"].append(f"⚠ §{a} ⇄ §{b}: 互いを例外として名指す —— どちらの例外が先に効くかを本文が決めない")
    # (t) 免責の例外の行為の型に当たらない肯定の約束 (Check 468ah が 0 を保つ・ADVISORY)
    for k, verb, snip in affirmative_gaps(flat):
        found["t"].append(f"§{k}: *will {verb}* —— 免責の条の例外は行為 (主張・行使・授権・助力ほか) の責任だけを外す: 「{snip[:90]}」")
    # (r) 否定の条件が or の並びに掛かる (Check 468ab が 0 を保つ)
    for k, c in negated_condition_hits(flat):
        found["r"].append(f"§{k}: 「{c[:120]}」 —— 否定が or の並びの両方に掛かるか片方か")
    # (u) 1 つの句の中の X and Y or Z (読む候補・2026-12-17 Hermes #8995)
    for k, c in mixed_coordination_hits(flat):
        found["u"].append(f"§{k}: 「{c[:140]}」 —— (X and Y) or Z か X and (Y or Z) か")
    # (c) 使われない定義
    for t, k in terms.items():
        uses = [c for c, v in flat.items() if c != k and re.search(r"\b" + re.escape(t) + r"s?\b", v)]
        if not uses:
            found["c"].append(f"「{t}」 (§{k} で定義・他の条で使われない)")
    # (j) 優先の連鎖
    for k, phrase in priority_mentions:
        found['j'].append(f'§{k} 「{phrase}」')

    def reach(a, b, seen=()):
        return any(n == b or (n not in seen and reach(n, b, seen + (n,))) for n in edges.get(a, ()))
    cyc = sorted({tuple(sorted((a, b))) for a in edges for b in edges[a] if reach(b, a)})
    for a, b in cyc:
        found["j"].append(f"⚠ 循環: §{a} ⇄ §{b}")

    names = {"a": "定義語の小文字の使用", "b": "定義の無い大文字の語", "c": "使われない定義",
             "d": "§15.5 が覆う語の重ね書き (person or entity)", "e": "事実の評価に委ねる基準の語",
             "f": "義務の助動詞 (shall / must / will) —— 受け手を主語にしていないか", "g": "古い指示語",
             "h": "小項の中の \"this Section\" —— 節か小項か", "i": "and/or", "j": "優先の連鎖 (subject to / notwithstanding …)",
             "k": "免責・制限の条が同じ文書の約束を呑むか (問い 9 (a) の型)",
             "l": "同じ条の中の \"X or Y\" と \"X and Y\"",
             "m": "\"may not\" —— 禁止か可能性か",
             "n": "指示の限定詞 (these / those / such) の名詞が同じ条のその前に無い",
             "o": "同じ働きの除外が片方にだけ (同じ節の約束の項どうしの除外の食い違い)",
             "q": "承継人を縛ると言い直す文 (the persons Section 2.8 names) に名指されない約束",
             "s": "互いを例外として名指す 2 つの条 (except / other than as / unless … Section N.M の輪)",
             "t": "免責の例外の行為の型に当たらない肯定の約束 (will identify ほか —— 不作為の違反は免責の内に残る)",
             "r": "否定の条件が \"X or Y\" に掛かる (両方か片方か)",
             "u": "1 つの句の中の \"X and Y or Z\" —— (X and Y) or Z か X and (Y or Z) か"}
    for typ, name in names.items():
        xs = found.get(typ, [])
        print(f"\n## ({typ}) {name}: {len(xs)}")
        for x in xs:
            print(f"- {x}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
