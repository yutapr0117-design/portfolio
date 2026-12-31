#!/usr/bin/env python3
"""paraphrase_sheet.py — 外向きの文書が ACD の条を名指して中身を述べる文を、その条の本文と並べた読み合わせの表を出す (2026-11-29・d7)。

**判定はしない。** 読むのは人か、文脈の無い読み手 (agent)。引用 (*"…"*) は 470b / 470c / 472b が本文と照らすが、引用の外の言い換え
(「§8.2 makes both unconditional」「§5.3 lets You … rely on them」) は誰も照らさない。2026-11-29 に 72 が QUESTIONS-FOR-COUNSEL の言い換えを
1.4 の本文に当てて 15 か所を直した (#4413: 消えた草案の文・但し書きの落ち・強め)。言い換えを RED にする検査は精度が出ない
(「だけ / 禁じ」の全数で 61 文中 35 件・欠け 0) ので、代わりに漏れなく当てるための表を出す。表があれば「全文に当てた」と言え、
提出対象を替える日に全部を新しい版で当て直すのにも使える。

拾う文: §X / §X.Y か Section(s) X.Y を含む文 (英語は文の終わり、日本語は「。」で切る・表の行は 1 行を 1 文)。外す参照: md の file 名の直後の節番号
(`` `review-readings.md` §1.23 ``)・他のライセンスと法令の条 (Apache-2.0 §3・CC0・Lei 9.609 Art. 2 §1・UrhG ほか)・文書の中の節 (§1 above)・本文に無い番号。
章 (§8) はその章の条をすべて当てる。**当てる版と違う版を名乗る文には印を付ける**
(「ACD-1.0 …」「1.0 to 1.3 …」・試作の番号 T○○・「1.5 draft」など・72 の条件 —— その文は、名乗る版の本文で読む。当てる版だけを名乗る文には付けない)。
条の本文は、その条の全文 (項・後の文を含む・`moved_clauses.clauses` の切り出し)。

使い方 (本文の読み合わせは手で回す。自己対照だけ Check 489 で実行する):
    python3 .github/scripts/paraphrase_sheet.py [--version 1.4|1.5] [--out <dir>] [LICENSES/<file>.md …]
  既定の版は提出対象 (SUBMISSION-TARGET)。1.5 は作業中の草案の区切り線より下。**--version は文書の条番号をその版の番号として読む**
  —— 1.5 は条を付け替えたので、1.4 の番号のままの文書に --version 1.5 を当てると別の条が並ぶ (文書を renumber_refs.py で 1.5 の番号へ直してから当てる)。
  **--map 1.4-1.5** は、1.4 の番号のままの文書の条を CLAUSE-MAP-1.4-1.5.tsv で 1.5 の条へ写し、写した先の 1.5 の本文を並べる
  (提出対象を 1.5 へ替える日の前に、外向きの文書が 1.5 でも言えるかを読むため・行き先の無い条はそう書く)。file を挙げなければ外向きの文書 (Check 470b の面・ADOPTING・
  register・FAQ) と公開面 (LICENSE・llms*.txt・README・index.html) を全部。--out を付けると file ごとに <dir>/<file>.sheet.md を書き、付けなければ件数だけを出す。
"""
from __future__ import annotations

import argparse

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import submission_target_version  # noqa: E402
from checks_license_quotation import _OUTWARD470B  # noqa: E402
from moved_clauses import ROOT, clauses  # noqa: E402
from renumber_refs import document_reference, load_map, other_instrument_reference  # noqa: E402

L = ROOT / "LICENSES"
# 公開面 (2026-11-30): リポジトリの外の読み手 (採用者・AI のクローラ) が最初に読む file。PR 4497 で LICENSE と llms-full.txt の §3・§6.4・
#   §8.4・§11.2 の言い換えが 1.4 の本文から外れていたのが見つかった (LICENSES/ の外なので、この表にも入っていなかった)。読むだけで、
#   AIO 層 (C6) の file を書き換えない
PUBLIC = ("LICENSE", "llms-full.txt", "llms.txt", "llms_well-known.txt", ".well-known/llms.txt", "README.md", "index.html",
          # 設計根拠 (2026-11-30・72 の報告): 英語の段が小文字の "section 6.4 states that …" で条を名指し、§6.4 の限りの落ちを読み手が
          #   別に見つけた (PR 4498)。表は LICENSES/ と公開面しか読まず、小文字の section も拾わなかった
          "docs/architecture/acd-license-rationale.md", "LICENSES/OSI-APPROVAL-PLAN.md", "LICENSES/README.md")
# 冊が自分の版の番号で書かれているもの (2026-11-30・72): 設計根拠は ACD-1.0 の起草の記録で 1.0 の番号 (You は §1.4・Work は §1.2)。提出対象の
#   1.4 で当てると、1.0 の正しい文が全部食い違って見える。--map を付けないときは、この版の本文で当てる
#   72 の仕分け (2026-11-30): 1.0 の番号で一貫する冊は "1.0"、1.0 と 1.4 が混ざる冊は "both" (同じ番号の両方の版の本文を並べ、片方の版で
#   だけ食い違う文を「版を名乗っていない」候補として読む —— 72 が手でした形)。表に無い冊は提出対象 (既定) で当てる
OWN_VERSION = {"docs/architecture/acd-license-rationale.md": "1.0",
               "LICENSES/ACD-1.0.clause-reference.md": "1.0", "LICENSES/ACD-1.0.review-responses.md": "1.0",
               "LICENSES/ACD-1.0.review-responses-clauses.md": "1.0", "LICENSES/ACD-1.0.review-responses-meta.md": "1.0",
               "LICENSES/ACD-1.0.comparison.md": "both", "LICENSES/ACD-1.0.comparison-families.md": "both", "LICENSES/ACD-1.0.jurisdictions.md": "both",
               "LICENSES/ACD-1.0.against.md": "both", "LICENSES/ACD-1.0.against-2.md": "both",
               "LICENSES/ACD-1.0.against-3.md": "both"}


def own_version(shown: str) -> str | None:
    """冊の版。表に無い分冊 (`<冊>-N.md`) は、表に在る親の冊の版を継ぐ (2026-12-03・本文の観測: 2026-12-02 に -clauses.md から
    無改変で分けた -clauses-2.md が表に無く、1.0 の語の答えを 1.4 で当てて偽の WRONG が 11 件出た。分冊は冒頭で親の版の注に従うと
    書く —— 分冊の後に面の一覧が追随しない型)。

    >>> own_version("LICENSES/ACD-1.0.review-responses-clauses-2.md"), own_version("LICENSES/ACD-1.0.jurisdictions-2.md")
    ('1.0', 'both')
    >>> own_version("LICENSES/ACD-1.0.review-responses-boilerplate.md") is None, own_version("LICENSES/FAQ-2.md") is None
    (True, True)
    """
    if shown in OWN_VERSION:
        return OWN_VERSION[shown]
    m = re.fullmatch(r"(.+)-\d+\.md", shown)
    return OWN_VERSION.get(m.group(1) + ".md") if m else None
# 番号の直後に数字か英字が続くもの (§1.134 の 1.13・`§1.x` の 1) は条でない
NUM = r"\d{1,2}(?:\.\d{1,2})?(?:\([a-z]\))?(?!\.?[0-9A-Za-z]|\([A-Za-z0-9])"
LABEL = r"(?:§{1,2}\s*|\bSections?\s+|\bsections?\s+(?=\d{1,2}\.\d))"
ATOM = r"(?:" + NUM + r"|\([a-z]\)(?![0-9A-Za-z(]))"
REF = re.compile(LABEL + r"(" + NUM + r")((?:\s*(?:,\s*(?:and|or)?|、|・|及び|および|and\b|or\b|/|to\b|through\b|〜|～|–|—|−|-)\s*(?:" + LABEL + r")?" + ATOM + r")*)")
STRIP = re.compile(r"\[[^\]]*\]\([^)]*\.md(?:#[^)]*)?\)|`[^`]*\.md(?:#[^`]*)?`|ACD-1\.\d[.-][\w.-]+\.(?:md|tsv)")
FILE_BEFORE = re.compile(r"\.md`?\]?\)?\s*$")
FOREIGN = re.compile(r"(?:\bArt(?:icle)?\.?\s?\d+[a-z]?|\bLei\s[\d.]+[^§]{0,12}|\bs\.\s?\d+\w*(?:\(\d+\))?|\d+\s*条(?:\s*\d+\s*項)?)\s*$")
SELF = re.compile(r"^[^.。]{0,6}(?:above|below|of this (?:file|document|page)|上記|前述|後述|以下|この文書|本書)")
VER = re.compile(
    r"(?:(?:ACD-1\.(?P<named>\d+)(?![\d.]\d))|"
    r"(?<![\d.§\w-])1\.(?P<bare>\d+)(?=\s*(?:の|は|で|から|まで|では|draft|草案|'s|\)|,|、|・|to|[〜～–—-])))"
    r"(?:\s*(?:to|[〜～–—-]|から)\s*(?:ACD-)?1\.(?P<end>\d+)(?![\d.]\d))?"
)
TRIAL = re.compile(r"\bT\d{1,3}\b|earlier version|as adopted on|草案では|the draft|1\.5 draft")


def named_versions(s: str) -> set[str]:
    """文が名乗る版 (1.N)。範囲 (1.0 to 1.3) は間を埋める。md の file 名は先に外してある。

    >>> sorted(named_versions("ACD-1.0 to ACD-1.3"))
    ['1.0', '1.1', '1.2', '1.3']
    >>> named_versions("§1.2 の見出し")
    set()
    """
    out = set()
    for m in VER.finditer(s):
        a = m["named"] or m["bare"]
        b = m["end"] or a
        out |= {f"1.{k}" for k in range(int(a), int(b) + 1)}
    return out


ITEM = re.compile(r"^\s*(?:[-*+]\s|\d+[.)]\s|#{1,6}\s|>\s)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def quote_line(line: str) -> tuple[int, str]:
    """明示された Markdown 引用の深さと中身。本文のインデントは残す。"""
    depth = 0
    while match := re.match(r"^ {0,3}>[ \t]?(.*)$", line):
        depth += 1
        line = match.group(1)
    return depth, line


def sentences(text: str) -> list[tuple[int, str]]:
    r"""(行番号, 文)。引用の同じ深さの折返しもつなぎ、限定句を行の途中で落とさない。

    空の引用行・箇条・見出し・表・fence・引用の深さの変更は境界として保つ。
    引用内の fenced code は従来どおり行ごとに扱い、散文の継続へ混ぜない。
    >>> sentences('> Section 6.2 concerns only\n> the Dedicator rights.\n')
    [(1, 'Section 6.2 concerns only the Dedicator rights.')]
    >>> sentences('> Section 6.2 applies.\n> Section 6.3 differs.')
    [(1, 'Section 6.2 applies.'), (2, 'Section 6.3 differs.')]
    >>> sentences('> Section 6.2 applies\n>\n> only to this example.')
    [(1, 'Section 6.2 applies'), (3, 'only to this example.')]
    >>> sentences('> - Section 6.2 applies\n>   to the rights.\n> - Section 6.3 differs.')
    [(1, '- Section 6.2 applies to the rights.'), (3, '- Section 6.3 differs.')]
    >>> sentences('> ## Heading\n> Section 6.2 applies.')
    [(1, '## Heading'), (2, 'Section 6.2 applies.')]
    >>> sentences('> Section 6.2 applies\n>> only in another quote.\n> Section 6.3 differs.')
    [(1, 'Section 6.2 applies'), (2, 'only in another quote.'), (3, 'Section 6.3 differs.')]
    >>> sentences('> | Field | Value |\n> | Section 6.2 | One |\n> | Section 6.3 | Two |')
    [(1, '| Field | Value |'), (2, '| Section 6.2 | One |'), (3, '| Section 6.3 | Two |')]
    >>> sentences('Section 6.2 applies\nonly to the rights.\n\nSection 6.3 differs.')
    [(1, 'Section 6.2 applies only to the rights.'), (4, 'Section 6.3 differs.')]
    >>> sentences('> > Section 6.2 applies\n> > only to the rights.')
    [(1, 'Section 6.2 applies only to the rights.')]
    >>> sentences('> Section 6.2 applies\nUnquoted text is separate.')
    [(1, 'Section 6.2 applies'), (2, 'Unquoted text is separate.')]
    >>> sentences('> Section 6.2 applies\n> ```text\n> other words\n> across lines\n> ```\n> Section 6.3 differs.')
    [(1, 'Section 6.2 applies'), (2, '```text'), (3, 'other words'), (4, 'across lines'), (5, '```'), (6, 'Section 6.3 differs.')]
    >>> sentences('> ~~~\n> Section 6.2 applies\n> only to an example.\n> ~~~')
    [(1, '~~~'), (2, 'Section 6.2 applies'), (3, 'only to an example.'), (4, '~~~')]
    >>> [n for n, text in sentences("See §4.1." + chr(10) + "See §4.1.")]
    [1, 2]
    """
    out = []
    lines = [quote_line(line) for line in text.split("\n")]
    i = 0
    quote_fence = None
    while i < len(lines):
        depth, line = lines[i]
        if quote_fence and depth < quote_fence[2]:
            quote_fence = None
        marker = FENCE.match(line)
        opens_fence = marker and (marker[1][0] != "`" or "`" not in marker[2])
        single = bool(depth and (quote_fence or opens_fence))
        if single:
            if quote_fence:
                if (marker and depth == quote_fence[2] and marker[1][0] == quote_fence[0]
                        and len(marker[1]) >= quote_fence[1] and not marker[2].strip()):
                    quote_fence = None
            else:
                quote_fence = (marker[1][0], len(marker[1]), depth)
        if not line.strip():
            i += 1
            continue
        if line.lstrip().startswith("|") or (depth and re.match(r"^\s*#{1,6}\s", line)):
            out.append((i + 1, line))
            i += 1
            continue
        starts, buf = [], []
        while (i < len(lines) and lines[i][0] == depth and lines[i][1].strip()
               and not lines[i][1].lstrip().startswith("|")
               and (not buf or (not single and not ITEM.match(lines[i][1]) and not (depth and FENCE.match(lines[i][1]))))):
            starts.append((sum(len(x) + 1 for x in buf), i + 1))
            buf.append(lines[i][1].strip())
            i += 1
        para, pos = " ".join(buf), 0
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z*(\[§])|(?<=。)", para):
            if s.strip():
                at = para.find(s, pos)
                pos = at + len(s)
                out.append((max(ln for off, ln in starts if off <= max(at, 0)), s.strip()))
    return out


def subclause_labels(body: str) -> list[str]:
    """空白を畳んだ本文の列挙標識を読む。Section 2.5(c) や Paragraph (c) は定義でない。"""
    return list(dict.fromkeys(re.findall(r"(?:^|[:;]\s*(?:(?:and|or)\s+)?)\s*\(([a-z])\)(?=\s)", body, re.M)))


def has_ref(ref: str, known: dict[str, str]) -> bool:
    parent = ref.split("(")[0]
    return parent in known and ("(" not in ref or ref[-2] in subclause_labels(known[parent]))


def union_clauses(a: dict[str, str], b: dict[str, str]) -> dict[str, str]:
    """両版を読むとき、同じ条番号の片方の小項目を上書きで失わない。"""
    return {key: a.get(key, "") + "\n" + b.get(key, "") for key in dict.fromkeys([*a, *b])}


def reference_keys(match: re.Match, known: dict[str, str]) -> list[str]:
    """範囲は実在する中間条を含め、小項目は対応表に渡すまで保持する。"""
    tokens = list(re.finditer(ATOM, match.group(0)))
    refs, previous = [], None
    key = lambda s: (*map(int, s.split("(")[0].split(".")), ord(s[-2]) if "(" in s else 0)
    for i, token in enumerate(tokens):
        x = token.group(0)
        if x.startswith("(") and previous:
            x = previous.split("(")[0] + x
        between = match.group(0)[tokens[i - 1].end():token.start()] if i else ""
        if previous and re.search(r"\b(?:to|through)\b|[〜～–—−-]", between):
            if "(" in previous or "(" in x:
                units = [f"{p}({letter})" for p, body in known.items() for letter in subclause_labels(body)]
                units += [p for p, body in known.items() if not subclause_labels(body)]
                upper = key(x) if "(" in x else (*key(x)[:-1], 256)
                candidates = sorted((p for p in units if key(previous) <= key(p) <= upper), key=key)
            else:
                numeric = lambda s: tuple(map(int, s.split(".")))
                a, b = numeric(previous), numeric(x)
                candidates = [k for k in known if a <= numeric(k) <= b]
                if "." not in x:
                    candidates += [k for k in known if k.split(".")[0] == x]
            candidates += [x]
        else:
            candidates = [x] if "." in x else [k for k in known if k.split(".")[0] == x]
        for y in candidates:
            if has_ref(y, known) and y not in refs:
                refs.append(y)
        previous = x
    return refs


def reference_numbers(match: re.Match, known: dict[str, str]) -> list[str]:
    """Keep the existing API and CLI self-test while validating subclauses against their text.

    >>> known = {f"4.{i}": "clause" for i in range(1, 7)}
    >>> reference_numbers(REF.search("Sections 4.1 to 4.6"), known)
    ['4.1', '4.2', '4.3', '4.4', '4.5', '4.6']
    >>> reference_numbers(REF.search("Sections 4.1, 4.2, and 4.3"), known)
    ['4.1', '4.2', '4.3']
    >>> reference_numbers(REF.search("§4.1、4.6"), known)
    ['4.1', '4.6']
    >>> reference_numbers(REF.search("§4.1〜4.6"), known)
    ['4.1', '4.2', '4.3', '4.4', '4.5', '4.6']
    >>> reference_numbers(REF.search("§5.2(a) and 5.2(b)"), {"5.2": "(a) first; (b) second"})
    ['5.2(a)', '5.2(b)']
    >>> reference_numbers(REF.search("§5.2(a) to 5.2(d)"), {"5.2": "(a) first; (b) second; (c) third; or (d) fourth"})
    ['5.2(a)', '5.2(b)', '5.2(c)', '5.2(d)']
    """
    return reference_keys(match, known)


def mapped_refs(key: str, mapping: dict[str, list[str]], target: dict[str, str] | None = None) -> list[str]:
    """小項目の明示行を優先する。空の行き先を条全体の行き先で置き換えない。

    >>> target = {"2.5": "(a) first; (b) second"}
    >>> mapped_refs("1.1", {"1.1": ["2.5(a)", "2.5(c)"]}, target)
    ['2.5(a)']
    >>> mapped_refs("1.1(a)", {"1.1": ["2.5"], "1.1(a)": []}, target)
    []
    """
    values = mapping[key] if key in mapping else mapping.get(key.split("(")[0], [])
    return list(dict.fromkeys(v for v in values if target is None or has_ref(v, target)))


def reference_regressions() -> list[str]:
    """実際に欠落した範囲と小項目を、意味の異なる対照と共に検査する。"""
    known = {f"4.{n}": "clause" for n in range(1, 7)} | {"5.2": "(a) first; (b) second; (c) third", "5.3": "(a) first; (b) second"}
    cases = [("Sections 4.1 to 4.6", [f"4.{n}" for n in range(1, 7)]),
             ("§4.1〜4.6", [f"4.{n}" for n in range(1, 7)]),
             ("§4.1–§4.6", [f"4.{n}" for n in range(1, 7)]),
             ("Sections 4.1 and 4.6", ["4.1", "4.6"]),
             ("§5.2(a)", ["5.2(a)"]), ("§5.2(a) to 5.2(c)", ["5.2(a)", "5.2(b)", "5.2(c)"]),
             ("§5.2(a)–(c)", ["5.2(a)", "5.2(b)", "5.2(c)"]),
             ("§5.2(a), (b), and (c)", ["5.2(a)", "5.2(b)", "5.2(c)"]),
             ("§5.2(b) to 5.3(a)", ["5.2(b)", "5.2(c)", "5.3(a)"]),
             ("§4", [f"4.{n}" for n in range(1, 7)]), ("§4.134", []), ("§5.2(z)", [])]
    bad = [s for s, expected in cases if [x for m in REF.finditer(s) for x in reference_keys(m, known)] != expected]
    mapping = {"5.2": ["5.1", "5.2"], "5.2(a)": ["5.2"], "5.2(c)": []}
    for key, expected in (("5.2(a)", ["5.2"]), ("5.2(c)", []), ("5.2", ["5.1", "5.2"])):
        if mapped_refs(key, mapping) != expected:
            bad.append("mapping " + key)
    newer, older = {"5.2": "(a) only"}, {"5.2": "(a) first; (b) second"}
    if reference_keys(REF.search("§5.2(b)"), union_clauses(newer, older)) != ["5.2(b)"]:
        bad.append("both-version subclause union")
    if has_ref("5.2(b)", newer) or not has_ref("5.2(b)", older):
        bad.append("version-specific subclause existence")
    cited = {"2.5": "The covenant reaches: (a) first; (b) second; or (c) third.",
             "2.6": "The covenant in Section 2.5(c) extends to no other work. Paragraph (c) is a reference.",
             "2.7": "Independent permissions."}
    if has_ref("2.6(c)", cited) or not has_ref("2.5(c)", cited):
        bad.append("a cited subclause is not a definition")
    if reference_keys(REF.search("§2.5(c) to §2.7"), cited) != ["2.5(c)", "2.6", "2.7"]:
        bad.append("subclause range must not invent labels from citations")
    for text, expected in [("See [memo](memo.md) §1.206 and §2.7.", True),
                           ("See [memo](memo.md) §1.206. §2.7 applies.", False)]:
        text = STRIP.sub(" @FILE.md ", text)
        if document_reference(text, REF.search(text)) != expected:
            bad.append("document reference context " + text)
    for link in ("[memo](memo.md#section)", "`memo.md#section`"):
        if STRIP.sub(" @FILE.md ", link) != " @FILE.md ":
            bad.append("document section " + link)
    return bad


def sheet(path: Path, cl: dict[str, str], version: str, to: "tuple[str, dict[str, str], dict[str, list[str]]] | None" = None,
          both: "tuple[str, dict[str, str], dict] | None" = None) -> tuple[list[str], int, int]:
    """to = (写す先の版, その版の条, CLAUSE-MAP の対応)。在れば、文書の番号 (version) の条を写す先の版の条へ写して、その本文を並べる。"""
    rows, n, nv = [], 0, 0
    for ln, raw in sentences(path.read_text(encoding="utf-8")):
        # md の file 名は印の語 (@FILE.md) に置き換える —— 消すと直後の節番号 (`x.md` §1.7) が FILE_BEFORE を逃れて条として拾われる
        s = STRIP.sub(" @FILE.md ", raw)
        refs = []
        for m in REF.finditer(s):
            pre = s[max(0, m.start() - 40):m.start()]
            post = s[m.end():m.end() + 30]
            if document_reference(s, m) or FILE_BEFORE.search(pre) or other_instrument_reference(pre) or FOREIGN.search(pre) or SELF.search(post):
                continue
            _known = union_clauses(cl, both[1]) if both else cl
            refs.extend(x for x in reference_keys(m, _known) if x not in refs)
        if not refs:
            continue
        n += 1
        other = sorted(named_versions(s) - {version})
        mark = ""
        if other or TRIAL.search(s):
            mark = "［版を名乗る" + (f"（{'・'.join(other)}）" if other else "（試作・草案）") + " —— その版の本文で読む］"
            nv += 1
        if to:
            v2, cl2, mp = to
            parts, seen = [], set()
            for x in refs:
                ys = mapped_refs(x, mp, cl2)
                # 複数の条が同じ条へ写る (1.4 §9.1〜9.3 → 1.5 §3.2) ときは、本文を 1 度だけ並べる
                parts += ([f"**§{x}（{version}）→ §{y}（{v2}）** " + ("（上と同じ条）" if y.split("(")[0] in seen or seen.add(y.split("(")[0]) else cl2[y.split("(")[0]]) for y in ys]
                          or [f"**§{x}（{version}）→ {v2} に行き先が無い**（CLAUSE-MAP-{version}-{v2}.tsv の注を読む）"])
            body = "<br>".join(parts).replace("|", "\\|")
        elif both:
            v2, cl2, _ = both
            body = "<br>".join((f"**§{x}（{version}）** {cl[x.split('(')[0]]}" if has_ref(x, cl) else f"**§{x}（{version}）** —— 無い")
                               + (f"<br>**§{x}（{v2}）** {cl2[x.split('(')[0]]}" if has_ref(x, cl2) else f"<br>**§{x}（{v2}）** —— 無い")
                               for x in refs).replace("|", "\\|")
        else:
            body = "<br>".join(f"**§{x}** {cl[x.split('(')[0]]}" for x in refs).replace("|", "\\|")
        rows.append(f"| {ln} | {mark}{raw.replace('|', '¦')} | {body} |")
    return rows, n, nv


def sheet_filename(shown: str) -> str:
    """既存の出力名を保つ。衝突は呼出側が全入力について書込み前に確認する。"""
    return re.sub(r"^\.", "_", shown.replace("/", "__")) + ".sheet.md"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--version", help="照合する本文の版")
    source.add_argument("--map", help="変更前-変更後の版")
    parser.add_argument("--out", type=Path, help="読み合わせの表の保存先")
    parser.add_argument("--self-test", action="store_true", help="参照番号の自己対照だけを実行")
    parser.add_argument("files", nargs="*", help="読み合わせの対象文書")
    try:
        options = parser.parse_intermixed_args(argv)
        if options.self_test and (options.version is not None or options.map is not None or options.out is not None or options.files):
            parser.error("--self-test は単独で指定する")
    except SystemExit as exc:
        return int(exc.code)
    if options.self_test:
        # 範囲・列・小項の展開 (reference_numbers の doctest) を回す (2026-12-01・#5001 の案を d7 が取り込んだ)。Check 489 が CI で毎回回し、
        #   「両端だけに縮める」退行 (2026-11-30 まで 88 件・36 冊・中間の条 228 を落としていた・#4993 / #5005) を止める
        import doctest
        res = doctest.testmod(sys.modules[__name__], verbose=False)
        regressions = reference_regressions()
        for case in regressions:
            print(f"reference regression failed: {case}")
        if res.failed or not res.attempted or regressions:
            print(f"self-test failed: {res.failed} / {res.attempted}")
            return 1
        print(f"self-test: {res.attempted} passed")
        return 0
    unknown = [arg for arg in argv if arg.startswith('--') and arg not in {'--version', '--map', '--out'}]
    if unknown:
        print(f"Unknown option: {unknown[0]}", file=sys.stderr)
        return 2
    for i, arg in enumerate(argv):
        if arg in {"--version", "--map", "--out"} and (i + 1 == len(argv) or argv[i + 1].startswith("--")):
            print(f"Missing value for {arg}", file=sys.stderr)
            return 2
    version = options.version if options.version is not None else submission_target_version(L)
    to_v = None
    if options.map is not None:
        m = re.fullmatch(r"(1\.\d+)-(1\.\d+)", options.map)
        if not m:
            print("--map は 1.4-1.5 の形で、--version と一緒には使わない")
            return 2
        version, to_v = m.group(1), m.group(2)
    out = options.out
    named = [Path(a).resolve() for a in options.files]
    src = L / (f"ACD-{version}.txt" if (L / f"ACD-{version}.txt").exists() else f"ACD-{version}-DRAFT.txt")
    if not src.exists():
        print(f"ACD-{version} の本文が無い")
        return 2
    cl = clauses(src.read_text(encoding="utf-8"))
    to = None
    if to_v:
        src2 = L / (f"ACD-{to_v}.txt" if (L / f"ACD-{to_v}.txt").exists() else f"ACD-{to_v}-DRAFT.txt")
        if not src2.exists():
            print(f"ACD-{to_v} の本文が無い")
            return 2
        to = (to_v, clauses(src2.read_text(encoding="utf-8")), load_map(version, to_v))
    files = named or (sorted({p for g in (*_OUTWARD470B, "ADOPTING.md", "ACD-OSI-BOTTLENECKS*.md") for p in L.glob(g)})
                      + [ROOT / x for x in PUBLIC if (ROOT / x).exists()])
    for path in files:
        if not path.is_file():
            print(f"Input document is missing or not a file: {path}", file=sys.stderr)
            return 2
    if out:
        # '/' と '__'、先頭の '.' と '_' は同じ出力名になり得る。
        # 後の文書が先の表を消してから「全冊成功」と言わないよう先に全件を見る。
        planned: dict[str, Path] = {}
        for f in files:
            shown = f.relative_to(ROOT).as_posix() if f.is_relative_to(ROOT) else str(f)
            name = sheet_filename(shown)
            if name in planned:
                print(f"ERROR: sheet output collision: {planned[name]} and {f} -> {name}. "
                      "Use separate output directories or distinct source paths.", file=sys.stderr)
                return 2
            planned[name] = f
        out.mkdir(parents=True, exist_ok=True)
    total = 0
    _own_cl: dict[str, dict[str, str]] = {}
    for f in files:
        _shown = f.relative_to(ROOT).as_posix() if f.is_relative_to(ROOT) else str(f)
        _fv, _fcl, _fsrc = version, cl, src
        _both = None
        if own_version(_shown) and not to and options.version is None:
            _fv = own_version(_shown)
            if _fv == "both":
                # 番号は 1.0 で拾い (1.0 の条の集合の方が大きい)、各番号の 1.0 と提出対象の本文を並べる
                _fv, _both = "1.0", (version, cl, {})
            _fsrc = L / f"ACD-{_fv}.txt"
            _fcl = _own_cl.setdefault(_fv, clauses(_fsrc.read_text(encoding="utf-8")))
        rows, n, nv = sheet(f, _fcl, _fv, to, _both)
        total += n
        print(f"{_shown}: 条を名指す文 {n}（うち版を名乗る {nv}）" + ("（1.0 と提出対象の両方の本文を並べた）" if _both
                                                                 else f"（この冊は ACD-{_fv} の番号で当てた）" if _fv != version else ""))
        # 0 行になった file も書き直す。前回の表を残すと、今回読んだ文書に無い条を読み手へ渡してしまう。
        if out:
            head = (f"# {_shown} の読み合わせの表（ACD-{_fv}・{_fsrc.name} の区切り線より下"
                    + (f" —— 文書の {version} の番号を {to[0]} の条へ写して並べる" if to else "") + "）\n\n"
                    f"条を名指す文 **{n}**（うち版を名乗る **{nv}** —— その版の本文で読む）。判定はしない。各行を条の本文に当て、"
                    "落ちた但し書き・強めた語・消えた文を探す。\n\n| 行 | 文 | 条の本文 |\n| --: | :-- | :-- |\n")
            (out / sheet_filename(_shown)).write_text(head + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"合計 {total} 文（{len(files)} 冊・ACD-{version}" + (f" → {to[0]}" if to else "") + "）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
