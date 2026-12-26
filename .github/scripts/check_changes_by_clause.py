#!/usr/bin/env python3
r"""check_changes_by_clause.py — 条ごとに 1 項で書いた変更の一覧 (CHANGES-ACD-1.7.txt から) の形と漏れを照らす (議題 173 の甲・2026-12-25)。

**なぜ在るか**: 1.6 の門は、字ではなく一覧の食い違いで落ちた (席 A: 1.6-60 が「同じ効果」・1.5-3 が「狭い」と、同じ承継人の変更を
書いた)。項の向きの語を突き合わせる照らしでは、この組は拾えない (どちらの項にも narrower が在る・Claude Duet の PR 19512)。だから
食い違いを探すのでなく、食い違う 2 項を作れない形にする: 比べる相手は出す版だけ・条ごとに 1 項・ほかの条は指すだけ。

項の形 (字下げ 3・続きの行は 7):

       1.7-12. Section 7.2(a) [ACD-1.4 Section 2.8]. Narrower for recipients. <1.4 と最終の本文の差を、条の字から書く。>
           See Section 1.3 (1.7-3).

  - 「Section N.M」= 主の条 (最終の版の条・小項目まで書いてよい)。「[ACD-1.4 Section …]」= 出す版の対応する条 (複数は「, 」・無ければ
    「[new]」)。その次の 1 文が向き: 「Wider / Narrower / Heavier / Lighter for <誰>」か「The same in effect」。向きの語は項の中で 1 度だけ。
  - 「See Section …」の文はほかの条を指すだけで、向きの語を書かない。
  - 一覧の末に 2 つの表: 「No change in effect: 1.1 [1.1]; 4.5; …」(最終の版の条・[ ] の中は出す版の対応する条) と「Removed from ACD-1.4: preamble (<何が変わるか>); 5.4 (…); …」。出す版に前文が在り最終の版に無ければ、
    preamble も要る (条でないので、条の被覆には出ない・本文の注文)。

照らすもの: 項の形・向きが 1 つ・同じ主の条と同じ向きの項が 2 つ無い・指すだけの文に向きの語が無い・指した項の番号と主の条が合う・
比べる相手がほかの版 (1.5・1.6・earlier draft) でない (file の名の中の版は数えない)・最終の版の条と出す版の条が、どれも項か末の表に在る (漏れ)・在る条だけを名指す。

**拾わないもの (逆側)**: 向きが正しいか・2 つの条を合わせた効果を誰も書いていない形は、見えない (人が条の字に当てる・議題 173 の条件 9 と 10)。
席の外で挙がった 16 点 (PR 19512) のうち、この形が作れなくするのは「束ね」「比べる版」「古い項」の型で、「書き落とし」は作れてしまう。

  python3 .github/scripts/check_changes_by_clause.py LIST.txt FINAL.txt BASE.txt        # 外れを並べる (在れば rc=1)
  python3 .github/scripts/check_changes_by_clause.py --carried MAP.tsv LIST.txt OLD…    # 前の一覧の項が、どれも行き先を持つか
  python3 .github/scripts/check_changes_by_clause.py --items FINAL.txt BASE.txt 1.0 PART…  # 番号を振る前の下書き (1 行 1 項・# は注) を合わせて照らす
  python3 .github/scripts/check_changes_by_clause.py --refs LIST.txt OTHER.txt…       # ほかの冊の項を番号で指す所が、別の条の項を指していないか
  python3 .github/scripts/check_changes_by_clause.py --self-test
比べる相手の版は、一覧の題の行 (「CHANGES FROM ACD-1.4」「DIFFERENCES FROM ACD-1.0」) から取る。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RULE = "-" * 80
ITEM = re.compile(r"(?m)^ {2,3}(\d+\.\d+-\d+|\d+(?=\. (?:Section \d+\.\d+(?:\([a-z]\))? \[)))\. ")  # 「1.7-12. 」か、頭の形を持つ「12. 」(1.0 からの差の冊)
N = r"\d+\.\d+(?:\([a-z]\))?"
HEAD = re.compile(rf"Section ({N}) \[(new|ACD-(\d+\.\d+) Sections? ({N}(?:, {N})*))\]\. "
                  r"((?:Wider|Narrower|Heavier|Lighter) for [A-Za-z ,']+|The same in effect)\. (.+)")
TURN = re.compile(r"\b(?:wider|narrower|heavier|lighter) for\b|\bthe same in effect\b", re.I)  # 「a narrower notice」は向きの語でない
SEE = re.compile(rf"See Section ({N}) \((\d+\.\d+-\d+)\)\.")
OTHER = re.compile(r"\bACD-(\d+\.\d+)\b(?!\.[a-z]|-[A-Z])|\b(?:earlier|previous|prior) (?:draft|version)s?\b", re.I)


def flat(s: str) -> str:
    return " ".join(s.split())


def clauses(text: str) -> set[str]:
    """本文 (区切り線より下・END OF TERMS まで) の条番号。"""
    body = text.split(RULE, 1)[-1].split("\nEND OF TERMS", 1)[0]
    return set(re.findall(r"(?m)^  (\d+\.\d+)\s", body))


def items(text: str) -> list[tuple[str, str]]:
    ms = list(ITEM.finditer(text))
    out = []
    for i, m in enumerate(ms):
        chunk = text[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        out.append((m[1], flat(re.split(r"\n(?=\S)", chunk)[0])))
    return out


def base_id_of(text: str) -> str:
    """一覧の題の行が名指す、比べる相手の版。無ければ 1.4 (出す版)。

    >>> base_id_of("ACD-1.7 -- DIFFERENCES FROM ACD-1.0 (DRAFT). Not part.\\n"), base_id_of("ACD-1.7 -- CHANGES FROM ACD-1.4 (DRAFT).\\n"), base_id_of("x\\n")
    ('1.0', '1.4', '1.4')
    """
    m = re.search(r"(?:CHANGES|DIFFERENCES) FROM ACD-(\d+\.\d+)", text.split("\n", 1)[0])
    return m[1] if m else "1.4"


def assemble(parts: list[str], final_id: str, base_id: str) -> str:
    """番号を振る前の下書き (1 行 1 項) を、主の条の順に番号を振って 1 本の一覧にする。「# 変わらない: 1.1 [1.1]; …」の注は末の表へ集める。

    >>> print(assemble(["# x\\nSection 7.2 [ACD-1.0 Section 2.8]. Narrower for recipients. B.\\n# 変わらない: 4.5 [1.4]\\n", "Section 1.3 [new]. Wider for recipients. A.\\n"], "1.7", "1.0"))
    ACD-1.7 -- DIFFERENCES FROM ACD-1.0
    <BLANKLINE>
       1. Section 1.3 [new]. Wider for recipients. A.
       2. Section 7.2 [ACD-1.0 Section 2.8]. Narrower for recipients. B.
    <BLANKLINE>
    No change in effect:
      4.5 [1.4].
    <BLANKLINE>
    """
    lines = [ln.strip() for t in parts for ln in t.splitlines()]
    rows = [ln for ln in lines if ln.startswith("Section ")]
    rows.sort(key=lambda ln: [int(x) for x in re.findall(r"\d+", ln.split("[")[0])[:2]])
    same = "; ".join(m for ln in lines if (g := re.match(r"(?:# 変わらない: )?(\d+\.\d+ \[.*)", ln)) for m in re.findall(r"\d+\.\d+ \[[\d., ]+\]", g[1]))
    return (f"ACD-{final_id} -- DIFFERENCES FROM ACD-{base_id}\n\n" + "\n".join(f"   {i}. {ln}" for i, ln in enumerate(rows, 1))
            + f"\n\nNo change in effect:\n  {same or 'none'}.\n")


def table(text: str, head: str) -> list[str] | None:
    """末の表の条番号 (字下げの無い「<head>:」の段落から)。括弧の中の説明は読まない。無ければ None。"""
    m = re.search(rf"(?m)^{re.escape(head)}:((?:.|\n)*?)(?=\n\n|\Z)", text)
    if not m:
        return None
    body = re.sub(r"(?<=\d)\([a-z]\)", "", flat(m[1]))  # 「2.5(d)」の小項目の印を先に外す (説明の括弧の入れ子を無くす)
    return re.findall(r"\d+\.\d+", re.sub(r"\([^()]*\)|\[[^\[\]]*\]", "", body))


def table_base(text: str, head: str) -> set[str]:
    """末の表の [ ] の中の、出す版の条番号。

    >>> sorted(table_base("No change in effect:\\n  1.1 [1.1]; 2.7 [2.4,\\n  4.4].\\n", "No change in effect")), table("No change in effect:\\n  1.1 [1.2]; 2.7.\\n", "No change in effect")
    (['1.1', '2.4', '4.4'], ['1.1', '2.7'])
    """
    m = re.search(rf"(?m)^{re.escape(head)}:((?:.|\n)*?)(?=\n\n|\Z)", text)
    return {c for g in re.findall(r"\[([^\[\]]*)\]", m[1]) for c in re.findall(r"\d+\.\d+", g)} if m else set()


SAMPLE = """   1.7-1. Section 1.3 [ACD-1.4 Section 1.4, 2.8]. Narrower for recipients. A successor licenses only what it acquires
       from the Dedicator. See Section 7.2(a) (1.7-2).
   1.7-2. Section 7.2(a) [ACD-1.4 Section 2.8]. Heavier for the Dedicator. Binds heirs.

No change in effect: 4.5.

Removed from ACD-1.4: preamble (its aims are not restated); 5.4 (its promise is now in 2.5(d)).
"""
FINAL = f"x\n{RULE}\n  1.3  a\n  4.5  b\n  7.2  c\nEND OF TERMS\n"
BASE = f"x\n{RULE}\nPREAMBLE (informative)\n  1.4  a\n  2.8  b\n  5.4  c\nEND OF TERMS\n"


def problems(text: str, final: str, base: str, base_id: str = "1.4") -> list[str]:
    r"""一覧の外れ。

    >>> problems(SAMPLE, FINAL, BASE)
    []
    >>> problems(SAMPLE.replace("Binds heirs.", "Binds heirs; narrower for heirs."), FINAL, BASE)
    ['1.7-2: 向きの語が 2 度在る (1 項に向きは 1 つ —— 項を割る)']
    >>> problems(SAMPLE.replace("Binds heirs.", "A narrower notice counts. See LICENSES/ACD-1.7.known-limits.md."), FINAL, BASE)
    []
    >>> problems(SAMPLE.replace("Section 7.2(a) [ACD-1.4 Section 2.8]. Heavier for the Dedicator", "Section 1.3 [ACD-1.4 Section 2.8]. Narrower for recipients"), FINAL, BASE)
    ['1.7-2: 主の条 1.3 と向き「Narrower」が 1.7-1 と同じ (1 つの項にまとめる)', '1.7-1: 指した 1.7-2 の主の条は 1.3 で、7.2(a) でない', '最終の版の条で、どの項にも「No change in effect」にも無い: 7.2']
    >>> problems(SAMPLE.replace("Binds heirs.", "See LICENSES/ACD-1.6.known-limits.md.").replace("effect: 4.5.", "effect: 4.5; 4.5."), FINAL, BASE)
    ['1.7-2: ほかの版の file を指す (ACD-1.6)。指すのは ACD-1.4 か、この版の冊だけ', '「No change in effect」に 4.5 が 2 度在る']
    >>> problems(SAMPLE.replace("Binds heirs.", "Compared with ACD-1.6, binds heirs."), FINAL, BASE)
    ['1.7-2: 比べる相手がほかの版 (ACD-1.6)。比べるのは ACD-1.4 だけ']
    >>> problems(SAMPLE.replace("No change in effect: 4.5.", "No change in effect: 4.6."), FINAL, BASE)
    ['最終の版に無い条を名指す: 4.6', '最終の版の条で、どの項にも「No change in effect」にも無い: 4.5']
    >>> problems(SAMPLE.replace("5.4 (its", "2.8 (its"), FINAL, BASE)
    ['ACD-1.4 の条で、どの項の [ ] にも「Removed」にも無い: 5.4', 'ACD-1.4 の 2.8 が、項の [ ] と「Removed」の両方に在る']
    >>> problems(SAMPLE.replace("preamble (its aims are not restated); ", ""), FINAL, BASE)
    ['ACD-1.4 の前文 (PREAMBLE) は最終の版に無いが、「Removed」に preamble が無い']
    >>> problems("   1.7-1. Successors. Narrower for recipients.\n", FINAL, BASE)[0]
    '1.7-1: 頭が「Section N.M [ACD-1.4 Section …]. <向き>. 」の形でない'
    """
    rows, out = items(text), []
    if not rows:
        return ["読める項が無い (「   1.7-1. Section …」の形)"]
    ids = [k for k, _ in rows]
    out += [f"番号の重複: {k}" for k in sorted({k for k in ids if ids.count(k) > 1})]
    main_of: dict[str, str] = {}
    seen: dict[tuple[str, str], str] = {}
    named_final, named_base, sees = set(), set(), []
    for k, body in rows:
        m = HEAD.match(body)
        if not m:
            out.append(f"{k}: 頭が「Section N.M [ACD-{base_id} Section …]. <向き>. 」の形でない")
            continue
        clause, _src, ver, old, turn, rest = m.groups()
        main_of[k] = clause
        named_final.add(clause.split("(")[0])
        if ver and ver != base_id:
            out.append(f"{k}: [ ] が ACD-{ver} を名指す。比べるのは ACD-{base_id} だけ")
        named_base |= {c.split("(")[0] for c in (old or "").split(", ") if c}
        if TURN.search(rest):
            out.append(f"{k}: 向きの語が 2 度在る (1 項に向きは 1 つ —— 項を割る)")
        for v in re.findall(r"LICENSES/(?:CHANGES-)?ACD-(\d+\.\d+)[.-][A-Za-z]", rest):
            if v not in (base_id, k.split("-")[0]):
                out.append(f"{k}: ほかの版の file を指す (ACD-{v})。指すのは ACD-{base_id} か、この版の冊だけ")
        for o in OTHER.finditer(rest):
            if o[1] != base_id:
                out.append(f"{k}: 比べる相手がほかの版 ({o[0]})。比べるのは ACD-{base_id} だけ")
        key = (clause, turn.split()[0])
        if key in seen:
            out.append(f"{k}: 主の条 {clause} と向き「{key[1]}」が {seen[key]} と同じ (1 つの項にまとめる)")
        seen.setdefault(key, k)
        sees += [(k, s[1], s[2]) for s in SEE.finditer(rest)]
    for k, clause, to in sees:
        if main_of.get(to) != clause:
            out.append(f"{k}: 指した {to} の主の条は {main_of.get(to, '読めない')} で、{clause} でない")
    same, gone = table(text, "No change in effect"), table(text, f"Removed from ACD-{base_id}")
    if same is None or gone is None:
        out.append(f"末の表「No change in effect:」と「Removed from ACD-{base_id}:」が要る (無ければ「none」と書く)")
    same, gone = set(same or []), set(gone or [])
    named_base |= table_base(text, "No change in effect")
    row = table(text, "No change in effect") or []
    out += [f"「No change in effect」に {c} が 2 度在る" for c in sorted({c for c in row if row.count(c) > 1})]
    f, b = clauses(final), clauses(base)
    order = lambda s: ", ".join(sorted(s, key=lambda c: [int(x) for x in c.split(".")]))
    for label, extra in (("最終の版に無い条を名指す", (named_final | same) - f), (f"ACD-{base_id} に無い条を名指す", (named_base | gone) - b),
                         ("最終の版の条で、どの項にも「No change in effect」にも無い", f - named_final - same),
                         (f"ACD-{base_id} の条で、どの項の [ ] にも「Removed」にも無い", b - named_base - gone),
                         ("「No change in effect」に在るのに項を持つ", named_final & same)):
        if extra:
            out.append(f"{label}: {order(extra)}")
    if "\nPREAMBLE" in base and "\nPREAMBLE" not in final and not re.search(rf"(?m)^Removed from ACD-{base_id}:(?:.|\n)*?\bpreamble \(", text):
        out.append(f"ACD-{base_id} の前文 (PREAMBLE) は最終の版に無いが、「Removed」に preamble が無い")
    if both := named_base & gone:
        out.append(f"ACD-{base_id} の {order(both)} が、項の [ ] と「Removed」の両方に在る")
    return out


def clause_texts(text: str) -> dict[str, str]:
    """条番号 → 条の字 (空白を畳んだ・区切り線より下・END OF TERMS まで)。"""
    out, cur = {}, None
    for ln in text.split(RULE, 1)[-1].split("\nEND OF TERMS", 1)[0].splitlines():
        m = re.match(r"^  (\d+\.\d+)\s", ln)
        cur = m[1] if m else None if re.match(r"^\S", ln) else cur
        if cur:
            out[cur] = out.get(cur, "") + " " + ln
    return {k: flat(v) for k, v in out.items()}


def named_missing(text: str, base: str, base_id: str = "1.4") -> list[str]:
    r"""項の文が名指すか引く旧版の条が、角括弧に無い所 (採掘の提案・2026-12-25)。読み手は角括弧の番号で旧版へ戻る。

    番号は旧版に結び付いた形だけを拾う (「ACD-1.4 Section N」「its Section N」「Section N of ACD-1.4」)。同じ文の 1.7 の条番号は数えない。
    引用は、旧版を名指す文の中の 3 語以上の句で、旧版の 1〜3 の条だけに在る物を見る。節だけの名指し (Section 14) は数えない
    (節の全部を指す文が在り、角括弧に全部の条を並べると読めなくなる)。

    >>> B = f"x\n{RULE}\n  1.4  a\n  2.8  it reaches nothing else here\n  14.1  c\nEND OF TERMS\n"
    >>> I = "   1.7-1. Section 1.3 [ACD-1.4 Section 1.4]. Narrower for recipients. "
    >>> named_missing(I + 'ACD-1.4 Section 2.8 and its Section 14 said so; see Section 9.9.\n', B)
    ['1.7-1: 文が名指す ACD-1.4 の 2.8 が [ ] に無い']
    >>> named_missing(I + 'The words of ACD-1.4 "reaches nothing else" are gone.\n', B)
    ['1.7-1: 引用「reaches nothing else」は ACD-1.4 の 2.8 の字だが [ ] に無い']
    >>> named_missing(I + 'ACD-1.4 said "now or in future".\n', B.replace("  c", "  now or in future\n  15.1  now or in future"))
    ['1.7-1: 引用「now or in future」は ACD-1.4 の 14.1・15.1 の字だが [ ] に無い']
    >>> named_missing(I.replace("1.4]", "1.4, 2.8, 14.1]") + 'ACD-1.4 Section 2.8 "reaches nothing else"; Section 14 of ACD-1.4.\n', B)
    []
    """
    vid, num, out = re.escape(f"ACD-{base_id}"), r"\d+(?:\.\d+)?(?:\([a-z]\))?", []
    lst = rf"({num}(?:(?:, and |, | and ){num})*)"
    old = clause_texts(base)
    for k, body in items(text):
        m = HEAD.match(body)
        if not m:
            continue
        have, rest = {c.split("(")[0] for c in (m[4] or "").split(", ") if c}, m[6]
        named = [c.split("(")[0] for pat in (rf"{vid}(?:'s)? Sections? {lst}", rf"\bits Sections? {lst}", rf"Sections? {lst} of {vid}")
                 for g in re.findall(pat, rest) for c in re.findall(num, g)]
        for c in dict.fromkeys(named):
            if "." in c and c not in have:
                out.append(f"{k}: 文が名指す ACD-{base_id} の {c} が [ ] に無い")
        for sent in re.split(r"(?<=[.;]) (?=[A-Z\"]|[a-z])", rest):
            if f"ACD-{base_id}" not in sent:
                continue
            for q in re.findall(r'"([^"]+)"', sent):
                at = [c for c, t in old.items() if q.strip(" .,;").lower() in t.lower()] if len(q.split()) > 2 else []
                if 0 < len(at) < 4 and not have & set(at):  # 2〜3 の条に在る句は、その 1 つも [ ] に無いときだけ (OpenAI Codex の LINK17-0003)
                    out.append(f"{k}: 引用「{q}」は ACD-{base_id} の {'・'.join(at)} の字だが [ ] に無い")
    return list(dict.fromkeys(out))


REF = re.compile(r"\bitems? ((?:\d+\.\d+-)?\d+(?:(?:, and |, | and )(?:\d+\.\d+-)?\d+)*) of (?:LICENSES/)?(CHANGES-ACD-[\w.-]+?\.txt)")


def number_refs(texts: dict[str, str]) -> list[str]:
    r"""一覧の項が、ほかの冊の項を番号で指す所のうち、指した先の主の条が、指す側の頭の条に合わない所 (2026-12-26)。

    項の番号はその冊の中だけの通し番号で、冊を書き直すと別の条の項を指す。2026-12-25 に 1.0 からの差の冊を書き直した後、1.6 からの差の冊の
    「item 29」「item 33」の 5 か所がこの形で残った (issue 21603 —— 人が読んで見つけた)。頭の条が、指した項の主の条に全部入っていれば黙る。
    頭の形を読めない段は、指した番号が在るかだけを見る。条ごとの形でない冊 (1.6 まで) を指す所は見ない。

    >>> T = {"CHANGES-ACD-1.7.txt": SAMPLE, "CHANGES-ACD-1.7-FROM-1.6.txt": "    * Section 7.2: x (item 1.7-2 of\n      LICENSES/CHANGES-ACD-1.7.txt).\n"}
    >>> number_refs(T)
    []
    >>> F = "CHANGES-ACD-1.7-FROM-1.6.txt"
    >>> number_refs({**T, F: T[F].replace("Section 7.2:", "Section 4.5:")})
    ['CHANGES-ACD-1.7-FROM-1.6.txt の 4.5 の項: CHANGES-ACD-1.7.txt の item 1.7-2 を指すが、主の条は 7.2']
    >>> number_refs({**T, F: T[F].replace("Section 7.2:", "Section 1.3; Section 4.5; Section 7.2:").replace("item 1.7-2", "items 1.7-1 and 1.7-2")})  # 束ねた項は、頭の条の全部が要る
    ['CHANGES-ACD-1.7-FROM-1.6.txt の 1.3, 4.5, 7.2 の項: CHANGES-ACD-1.7.txt の item 1.7-1, 1.7-2 を指すが、主の条は 1.3, 7.2']
    >>> number_refs({**T, F: T[F].replace("1.7-2", "1.7-9")})
    ['CHANGES-ACD-1.7-FROM-1.6.txt の 7.2 の項: CHANGES-ACD-1.7.txt に item 1.7-9 が無い']
    >>> number_refs({**T, F: T[F].replace("item 1.7-2 of", "the item for Section 9.9 of")}), number_refs({F: T[F]})  # 条で指す形・手元に無い冊
    ([], [])

    同じ冊の中を指す形（「the notice of item 1.7-2」）は、その番号の項が在るかだけを見る（末の段は多くの条を並べるので、どの条の話かは決めない・機械層）:
    >>> number_refs({"CHANGES-ACD-1.7.txt": SAMPLE + "\n  Words: see item 1.7-2; the limit of item 1.7-9.\n"})
    ['CHANGES-ACD-1.7.txt の中の指し先: item 1.7-9 が無い']
    """
    main = {name: {k: m[1].split("(")[0] for k, body in items(t) if (m := HEAD.match(body))} for name, t in texts.items()}
    order, out = lambda s: ", ".join(sorted(s, key=lambda c: [int(x) for x in c.split(".")])), []
    for name, text in texts.items():
        rows = [body for _, body in items(text)] or [flat(re.split(r"\n(?=\S)", c)[0]) for c in re.split(r"(?m)^ {4}\* ", text)[1:]]
        for body in rows:
            m = re.match(rf"Sections? {N}(?:(?:; |, | and )(?:Sections? )?{N})*(?=:| \[)", body)
            head = {c.split("(")[0] for c in re.findall(N, m[0])} if m else set()
            for nums, target in REF.findall(body):
                if not main.get(target):
                    continue
                ks = re.findall(r"(?:\d+\.\d+-)?\d+", nums)
                where = f"{name} の {order(head) or '頭を読めない段'} の項: {target}"
                if gone := [k for k in ks if k not in main[target]]:
                    out.append(f"{where} に item {', '.join(gone)} が無い")
                elif head - {main[target][k] for k in ks}:
                    out.append(f"{where} の item {', '.join(ks)} を指すが、主の条は {order({main[target][k] for k in ks})}")
        inner = [k for g in re.findall(r"\bitems? ((?:\d+\.\d+-)?\d+(?:(?:, and |, | and )(?:\d+\.\d+-)?\d+)*)(?! of | and \d|, \d|\d)", flat(text)) for k in re.findall(r"(?:\d+\.\d+-)?\d+", g)]
        if main[name] and (gone := [k for k in dict.fromkeys(inner) if k not in main[name]]):
            out.append(f"{name} の中の指し先: item {', '.join(gone)} が無い")
    return out


def carried(rows: str, text: str, old: list[str]) -> list[str]:
    r"""前の一覧の項 → 新しい項の対応表 (「1.6-60<TAB>1.7-1, 1.7-2」か「1.6-85<TAB>dropped: <理由>」) に、落ちた項が無いか。

    >>> carried("1.6-60\t1.7-1, 1.7-2\n1.6-85\tdropped: superseded by 1.6-90\n", SAMPLE, ["   1.6-60. a\n   1.6-85. b\n   1.6-90. c\n"])
    ['対応表に無い前の項: 1.6-90']
    >>> carried("1.6-60\t1.7-9\n1.6-61\tdropped\n", SAMPLE, ["   1.6-60. a\n"])
    ['1.6-60: 行き先 1.7-9 が新しい一覧に無い', '1.6-61: 行き先も「dropped: 理由」も無い', '前の一覧に無い項を名指す: 1.6-61']

    「=N.M」は「No change in effect」の条、「#removed」「#words」は末の「Removed」の表とその次の段 (字の消えた句) を指す:
    >>> carried("1.6-60\t=4.5,1.7-1\n1.6-61\t#words\n1.6-62\t=7.2\n", SAMPLE, ["   1.6-60. a\n   1.6-61. b\n   1.6-62. c\n"])
    ['1.6-61: 行き先 #words の段が一覧に無い', '1.6-62: 行き先 =7.2 が「No change in effect」に無い']
    >>> carried("1.6-60\t1.7-1,\nother\t1.7-1\n", SAMPLE, ["   1.6-60. a\n"])  # 末のコンマ・番号でない行 (OpenAI Codex の TRACE17-0001 の誤りの例)
    ['1.6-60: 行き先の書式が外れる (空)', '前の項の番号の形でない行: other']

    1 つの旧項は 1 行。2 行に分けた旧項・同じ行き先の繰り返し・空の理由・書式の外の字も挙げる (OpenAI Codex の CL17-0031 の案・2026-12-25 に採った):
    >>> carried("1.6-60\t1.7-1\n1.6-60\t1.7-2, 1.7-2\n1.6-61\tdropped:  \n1.6-62\t1.7-1, x\n", SAMPLE, ["   1.6-60. a\n   1.6-61. b\n   1.6-62. c\n"])
    ['1.6-60: 対応表に 2 行在る', '1.6-60: 同じ行き先が 2 度在る', '1.6-61: 行き先も「dropped: 理由」も無い', '1.6-62: 行き先の書式が外れる (x)']
    """
    new, same = {k for k, _ in items(text)}, set(table(text, "No change in effect") or [])
    want = {k for t in old for k, _ in items(t)}
    have, out = set(), []
    notes = {"#removed": r"(?m)^Removed from ACD-\d+\.\d+:", "#words": r"(?m)^ +Words of ACD-\d+\.\d+ that are gone\b"}
    for ln in rows.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        k, to = (x.strip() for x in ln.partition("\t")[::2])
        if not re.fullmatch(r"\d+\.\d+-\d+", k):
            out.append(f"前の項の番号の形でない行: {k}")
            continue
        if k in have:
            out.append(f"{k}: 対応表に 2 行在る")
        have.add(k)
        if re.match(r"dropped:\s*\S", to):
            continue
        dest = [x.strip() for x in to.split(",")]
        if not any(dest) or to.startswith("dropped"):
            out.append(f"{k}: 行き先も「dropped: 理由」も無い")
            continue
        if len(dest) != len(set(dest)):
            out.append(f"{k}: 同じ行き先が 2 度在る")
        for d in dict.fromkeys(dest):
            if re.fullmatch(r"\d+\.\d+-\d+", d):
                if d not in new:
                    out.append(f"{k}: 行き先 {d} が新しい一覧に無い")
            elif re.fullmatch(r"=\d+\.\d+", d):
                if d[1:] not in same:
                    out.append(f"{k}: 行き先 {d} が「No change in effect」に無い")
            elif d not in notes:
                out.append(f"{k}: 行き先の書式が外れる ({d or '空'})")
            elif not re.search(notes[d], text):
                out.append(f"{k}: 行き先 {d} の段が一覧に無い")
    order = lambda s: ", ".join(sorted(s, key=lambda c: [int(x) for x in re.split(r"[.-]", c)]))
    if want - have:
        out.append(f"対応表に無い前の項: {order(want - have)}")
    if have - want:
        out.append(f"前の一覧に無い項を名指す: {order(have - want)}")
    return out


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"changes-by-clause self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    read = lambda p: Path(p).read_text(encoding="utf-8")
    if argv[:1] == ["--carried"] and len(argv) >= 4:
        bad = carried(read(argv[1]), read(argv[2]), [read(p) for p in argv[3:]])
        print("\n".join(bad) or "前の一覧の項は、どれも行き先を持つ")
    elif argv[:1] == ["--refs"] and len(argv) >= 2:
        bad = number_refs({Path(p).name: read(p) for p in argv[1:]})
        print("\n".join(bad) or "番号で指す項は、どれも指す側の条の項を指す")
    elif argv[:1] == ["--items"] and len(argv) >= 5:
        text = assemble([read(p) for p in argv[4:]], "1.7", argv[3])
        bad = problems(text, read(argv[1]), read(argv[2]), argv[3])
        print("\n".join(bad) or f"{len(items(text))} 項: 形・向き・漏れの外れは 0")
    elif len(argv) == 3 and not argv[0].startswith("-"):
        text = read(argv[0])
        bad = problems(text, read(argv[1]), read(argv[2]), base_id_of(text)) + named_missing(text, read(argv[2]), base_id_of(text))
        print("\n".join(bad) or f"{len(items(text))} 項: 形・向き・漏れの外れは 0 (向きが正しいかは見ていない)")
    else:
        print(__doc__)
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
