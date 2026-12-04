#!/usr/bin/env python3
"""quote_clause_binding.py — 外向きの冊が「§N.M は *"…"* と言う」と引くとき、引用がその名指した条に在るかを照らす (2026-12-04・機械層の献策・統合が採った)。

**なぜ在るか**: 審査者が入口と提出の材料で最初に確かめるのは「この条はこう書いてある」の主張で、1 件でも外れると材料全体の信用が落ちる。
いまの網は、引用がどの版のどこかに在るか (470b・468a) と、条が在るか (508) までで、引用がその名指した条に在るかを見る網が無かった。
試作で、ACD-1.0.submission.md が ACD-1.4 §8.5 として引く文が 1.4 の §8.1 に在る (結び違い) のを見つけた。

**照らす形**: 冊を文に割り、文の版を決める —— 文に版の名 (ACD-x.y) がちょうど 1 つならその版、無ければ冊の冒頭の clause-numbers: の宣言。
決まらない文は見ない。文の中の「§N.M (項の印は可) の後 25 字以内の *"…"* (15 字以上)」を組とし、引用を「…」で割った 3 語以上の断片が
全部その版の条 N.M に在るかを見る。発言者・草案・試作・旧版の文脈 (氏・wrote・草案・T\\d+・旧・前の版 …) の文は見ない。

**仕分け** (人が読む順):
  結び違い      —— 同じ版の別の条に在る (名指しの条を直す)
  版違い        —— 別の版の同じ番号の条に在る (版の名か番号を直す)
  別の版の別の条 —— 別の版の別の条に在る
  他の文書      —— 文が他のライセンスや法令を名指す (GPL・MPL・Apache・CERN・CC0・BSD・UPL・Blue Oak・著作権法 …) —— 道具の外のことが多い
  どこにも無い  —— どの版の本文にも無い (言い換えを逐語の形で書いたか、他の文書の引用)

使い方:
  python3 .github/scripts/quote_clause_binding.py           # 審査者が最初に読む冊 (REVIEWERS・submission 系・FAQ・QUESTION-INDEX・SUBMISSION-MATERIALS・ADOPTING)
  python3 .github/scripts/quote_clause_binding.py --all     # 外向きの冊の全部 (470b の面)
  python3 .github/scripts/quote_clause_binding.py --all --by-file   # 冊ごと (持ち主ごと) に並べる (振り分け用)
  python3 .github/scripts/quote_clause_binding.py --file REVIEWERS.md   # 1 冊だけ (RED を当て直す・議題 83)
  python3 .github/scripts/quote_clause_binding.py --self-test
**逆側**: 文の版の決め方が粗い (段落の前の文の版は引き継がない)。引用の語が条に在っても、主張の向きが合うかは見ない。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[2]

FIRST_READ = ("REVIEWERS*.md", "ACD-1.0.submission*.md", "FAQ*.md", "QUESTION-INDEX.md", "SUBMISSION-MATERIALS*.md", "ADOPTING.md")
_SKIP = re.compile(r"氏|wrote|said|proposed|\bdraft\b|草案|\bT\d+\b|試作|旧|前の版|earlier|as adopted")
# 他のライセンスの SPDX 風の識別子 (CAL-1.0・MPL-2.0・OSL-3.0 など・ACD- を除く) も他の文書の名と読む (採掘: submission-reference:437・:445)
_OTHER = re.compile(r"\b(?!ACD-)[A-Z][A-Za-z0-9+]*(?:-[A-Za-z]+)*-\d+(?:\.\d+)?\b|\b(?:GPL|LGPL|AGPL|MPL|Apache|CERN|CC0|CC BY|BSD|UPL|Blue Oak|OSL|AFL|EPL|EUPL|MIT|Unlicense|WTFPL|BOLA|OpenMDW|"
                    r"Llama|U\.S\.C|UrhG|CDPA|Ley|著作権法|法\s*\d+\s*条)\b")
# § の直前の版の名乗り (2026-12-04・採掘の B10 の 3 か所): 「1.1〜1.3 の §8.4」「1.0〜1.3 では §」「1.3 の §」「ACD-1.4 §」の形は、文の
#   版より優先してその組の版 (範囲なら範囲の全部) を決める
_NEAR = re.compile(r"(?:ACD-)?(\d+\.\d+)(?:\s*(?:〜|~|–|-|to|through)\s*(?:ACD-)?(\d+\.\d+))?\s*(?:の|では|は)?\s*$")
# 「§1.2 in 1.0」「(§1.2 in 1.0)」の形: § の直後の in 1.M がその § の版 (採掘: submission-osd:241 の「ACD-1.4 §1.3 (§1.2 in 1.0): …」を、
#   括弧の中の §1.2 を 1.4 で読んで結び違いと出した —— 正しく結んでいた)
_IN = re.compile(r"^\s*in\s+(?:ACD-)?(\d+\.\d+)\b")
_GAP = re.compile(r"(\d+\.\d+)\s*(?:〜|~|–|to|through)\s*(\d+\.\d+)\s*(?:で|では|に)")
# 仮定の版 (ドシエ (d)・2026-12-04 E77): 「once the Steward publishes ACD-1.5, whose §16.2 …」の版は名乗りに数えない。確定した版で
#   その § を照らす別の旗 (「仮定の版の条番号」) にする
_HYPO = re.compile(r"\b(?:once|when|if|after|until|before)\b[^.;:]{0,40}?\b(?:publish\w*|is published|is frozen|freez\w*|adopt\w*)\b[^.;:]{0,12}?\bACD-(\d+\.\d+)")
# 引用の直後の「（1.3 の語）」「(the 1.3 wording)」は、その引用の版の名乗り (ドシエ (b))
_POSTV = re.compile(r"\s*[(（]\s*(?:the\s+)?(?:ACD-)?(\d+\.\d+)\s*(?:の語|の文|の文言|wording|text|draft)")
# 行の頭・節の頭の版の名乗り (ドシエ (a)): 「the 1.4 draft (commit …)」「§16.4 (1.0 to 1.3)」「ACD-1.4」
_LINEV = re.compile(r"\bthe\s+(\d+\.\d+)\s+draft\b|\(\s*(\d+\.\d+)\s*(?:to|〜|–)\s*(\d+\.\d+)\s*\)|\bACD-(\d+\.\d+)\b(?![.\w-]*\.(?:txt|md))")
_PAIR = re.compile(r"§\s?(\d+\.\d+)(?:\([a-z]\))?[^*§]{0,25}?\*\"([^\"]{15,})\"\*")


def _norm(s: str) -> str:
    # 引用の中の引用符は外して比べる (引用の外側が二重引用符なので、本文の "Work" を 'Work' と書く慣わし)
    s = s.lower().replace("**", "")
    s = re.sub(r"[\u2018\u2019\u201c\u201d'\"]", "", s)
    return " ".join(s.split())


def version_clauses(licenses: Path) -> dict[str, dict[str, str]]:
    from moved_clauses import clauses
    out = {}
    for p in sorted(licenses.glob("ACD-1.*.txt")):
        m = re.fullmatch(r"ACD-(\d+\.\d+)\.txt", p.name)
        if m:
            out[m.group(1)] = {k: _norm(v) for k, v in clauses(p.read_text(encoding="utf-8")).items()}
    return out


_DRAFT_AT = re.compile(r"\bthe\s+(\d+\.\d+)\s+draft\s*\(commit\s*`([0-9a-f]{7,40})`\)")
_draft_cache: dict[tuple[str, str], dict[str, str] | None] = {}


def draft_at(version: str, commit: str) -> dict[str, str] | None:
    """「the 1.4 draft (commit `2b65877`)」の草案を git から読む (ドシエ (a)・against-2:74)。浅い clone で commit が無ければ None (照らさない)。"""
    key = (version, commit)
    if key not in _draft_cache:
        import subprocess
        from moved_clauses import clauses
        r = subprocess.run(["git", "show", f"{commit}:LICENSES/ACD-{version}-DRAFT.txt"], cwd=ROOT, capture_output=True, text=True)
        try:
            _draft_cache[key] = {k: _norm(v) for k, v in clauses(r.stdout).items()} if r.returncode == 0 else None
        except SystemExit:
            _draft_cache[key] = None
    return _draft_cache[key]


def classify(text: str, name: str, vc: dict[str, dict[str, str]]) -> list[tuple[str, str, str, str, str]]:
    """[(仕分け, 冊:行, 版, §, 引用の頭)]。結んでいる組は「結んでいる」。"""
    decl = re.search(r"^clause-numbers:\s*(?:ACD-)?(\d+\.\d+)", text[:2000], re.M)
    # 引用ブロックの行頭の「> 」を外す (行は保つ)。行をまたぐ引用の 2 行目の「>」が引用の語の間に入り、照合を外した
    #   (2026-12-04・採掘: comparison.md:559-561 の 1.4 §8.4 の引用)
    text = re.sub(r"(?m)^[ \t]*>[ \t]?", "", text)
    out = []
    pos = 0
    for sent in re.split(r"(?<=。)|(?<=[.!?])\s+(?=[A-Z*(\[])|\n\s*\n|\s\|\s", text):
        start = text.find(sent, pos)
        pos = max(pos, start)
        hypo = set(_HYPO.findall(sent))
        vs = set(re.findall(r"\bACD-(\d+\.\d+)\b(?![.\w-]*\.(?:txt|md))", sent)) - hypo
        v = next(iter(vs)) if len(vs) == 1 else (decl.group(1) if decl and not vs else None)
        if _SKIP.search(sent):
            continue
        for hv in hypo:
            hm = re.search(r"ACD-" + re.escape(hv) + r"\b[^.;]{0,30}?§\s?(\d+\.\d+)", sent)
            # 同じ文がその版を仮定の外でもう一度名指していれば (「in the frozen ACD-1.5 the rule is in Section 10.2」の注)、注が付いた旗として出さない
            if hm and hv in vc and len(re.findall(r"\bACD-" + re.escape(hv) + r"\b", sent)) <= 1:
                line = text.count("\n", 0, start + hm.start()) + 1
                body = vc[hv].get(hm.group(1))
                out.append(("仮定の版の条番号", f"{name}:{line}", hv, hm.group(1), (body or "（その版にこの条が無い）")[:70]))
        for m in _PAIR.finditer(sent):
            frags = [x.strip(" ,;.") for x in re.split(r"\s*(?:…|\.\.\.)\s*", _norm(m.group(2)).rstrip(".,;:")) if len(x.split()) >= 3]
            if not frags:
                continue
            sec = m.group(1)
            # 組の版: § の直前の名乗り → § と引用の間の範囲 (「§8.4 は 1.1〜1.3 で」) → 組より前の文の中の最後の版の名 → 冊の宣言
            inv = _IN.search(sent[m.start(1) + len(sec):m.start(1) + len(sec) + 15])
            near = _NEAR.search(sent[max(0, m.start() - 20):m.start()]) or _GAP.search(sent[m.start():m.start() + 40])
            if inv:
                v_in = inv.group(1)
                # 「ACD-1.4 §1.3 (§1.2 in 1.0): *"…"*」—— 括弧の中は別の版の番号の添え書き。引用は括弧の前の § (版は文の版) か、in の版の § に在れば結んでいる
                alt = re.search(r"§\s?(\d+\.\d+)(?:\([a-z]\))?\s*\($", sent[max(0, m.start() - 25):m.start()])
                before_v = re.findall(r"\bACD-(\d+\.\d+)\b(?![.\w-]*\.(?:txt|md))", sent[:m.start()])
                ok_in = v_in in vc and all(f in (vc[v_in].get(sec) or "") for f in frags)
                ok_alt = bool(alt and before_v and before_v[-1] in vc and all(f in (vc[before_v[-1]].get(alt.group(1)) or "") for f in frags))
                if ok_in or ok_alt:
                    out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", v_in if ok_in else before_v[-1],
                                sec if ok_in else alt.group(1), m.group(2)[:70]))
                    continue
            before = [b for b in re.findall(r"\bACD-(\d+\.\d+)\b(?![.\w-]*\.(?:txt|md))", sent[:m.start()]) if b not in hypo]
            # 行の頭から文の頭までの名乗り (表の行は「 | 」で文に割れるので、前のセルの「the 1.4 draft (commit …)」を引き継ぐ)
            line_start = text.rfind("\n", 0, start + m.start()) + 1
            lv = [g for g in _LINEV.findall(text[line_start:start]) if not hypo & set(g)]
            postv = _POSTV.match(sent[m.end():m.end() + 30])
            # 行の中で同じ § に版の範囲を添えた名乗り (「§16.4 (1.0 to 1.3)」・errata の見出し) は、その § の版を決める
            same = re.findall(r"§\s?" + re.escape(sec) + r"\s*\(\s*(\d+\.\d+)\s*(?:to|〜|–)\s*(\d+\.\d+)\s*\)", text[line_start:start + m.start()])
            if same and not near:
                near = re.match(r"(\d+\.\d+)-(\d+\.\d+)", "-".join(same[-1]))
                before = []
            if postv:
                near = re.match(r"(\d+\.\d+)(?:-(\d+\.\d+))?", postv.group(1))
            elif not before and not near and lv:
                g = lv[-1]
                near = re.match(r"(\d+\.\d+)(?:\s*-\s*(\d+\.\d+))?", g[0] or g[3] or f"{g[1]}-{g[2]}")
            v = before[-1] if before else (decl.group(1) if decl else v)
            if near:
                key = lambda s: tuple(int(x) for x in s.split("."))
                lo, hi = near.group(1), near.group(2) or near.group(1)
                span = [o for o in vc if key(lo) <= key(o) <= key(hi)]
                if span and any(all(f in (vc[o].get(sec) or "") for f in frags) for o in span):
                    out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", span[0], sec, m.group(2)[:70]))
                    continue
            # 組より前に ACD- の無い版の名 (「それは 1.0 と 1.1 の答えである —— その §2.6 は」) が在り、そのどれかの条に在れば結んでいる
            bare = [b for b in re.findall(r"(?<![§\d.\w])(1\.\d+)(?![\d.])", re.sub(r"(?:§|Sections?)\s?[\d.]+(?:\s*(?:,|and|or|to)\s*[\d.]+)*", " ", sent[:m.start()])) if b in vc]
            if bare and any(all(f in (vc[o].get(sec) or "") for f in frags) for o in bare):
                out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", bare[-1], sec, m.group(2)[:70]))
                continue
            # 引用のすぐ後の「(§N.M)」「（§N.M）」は出所の添え書きで、近い § より優先する (2026-12-04・採掘の #7469: 「… (§8.5) that are
            #   infringed by *"…"* (§8.1)」)。同じ文の別の § にも在れば、文が正しい条を名指しているので結んでいると読む (「§12.2 の約束と同意は、
            #   §12.1 が効くかどうかに関わらず … (*"…"*)」)
            post = re.match(r"\s*[(（]\s*§\s?(\d+\.\d+)", sent[m.end():m.end() + 12])
            if post and v and v in vc and all(f in (vc[v].get(post.group(1)) or "") for f in frags):
                out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", v, post.group(1), m.group(2)[:70]))
                continue
            others = [s for s in re.findall(r"§\s?(\d+\.\d+)", sent) if s != sec]
            if v and v in vc and any(all(f in (vc[v].get(s) or "") for f in frags) for s in others):
                out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", v, sec, m.group(2)[:70]))
                continue
            # 行の中で「the 1.4 draft (commit `…`)」と名乗った草案に在れば結んでいる (その時点の草案の語を引いた行)
            da = [g for g in _DRAFT_AT.findall(text[line_start:start + m.start()])]
            if da and (d := draft_at(*da[-1])) and all(f in (d.get(sec) or "") for f in frags):
                out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", f"{da[-1][0]} draft@{da[-1][1]}", sec, m.group(2)[:70]))
                continue
            # 組より前に版の名が無く、文の版が組の後ろ (「… (ACD-1.4 の文に当て直した)」の添え書き) だけなら、冊の名の版 (ACD-1.0.*.md → 1.0) でも照らす
            fv = re.match(r"ACD-(\d+\.\d+)\.", name)
            if not before and not near and fv and fv.group(1) in vc and fv.group(1) != v and all(f in (vc[fv.group(1)].get(sec) or "") for f in frags):
                out.append(("結んでいる", f"{name}:{text.count(chr(10), 0, start + m.start()) + 1}", fv.group(1), sec, m.group(2)[:70]))
                continue
            if not v or v not in vc or not any(sec in vc[o] for o in vc):
                continue  # どの版にも無い番号はドシエの節 (§1.133 など)・条ではない
            has = lambda body: body is not None and all(f in body for f in frags)
            line = text.count("\n", 0, start + m.start()) + 1
            where = f"{name}:{line}"
            if has(vc[v].get(sec)):
                kind = "結んでいる"
            elif any(has(b) for k, b in vc[v].items() if k != sec):
                kind = "結び違い (" + ",".join(k for k, b in vc[v].items() if k != sec and has(b))[:30] + ")"
            elif any(has(vc[o].get(sec)) for o in vc if o != v):
                kind = "版違い (" + ",".join(o for o in vc if o != v and has(vc[o].get(sec))) + ")"
            elif any(has(b) for o in vc if o != v for b in vc[o].values()):
                kind = "別の版の別の条"
            elif _OTHER.search(sent):
                kind = "他の文書"
            else:
                kind = "どこにも無い"
            out.append((kind, where, v, sec, m.group(2)[:70]))
    return out


def run(globs, root: Path = ROOT) -> list[tuple[str, str, str, str, str]]:
    lic = root / "LICENSES"
    vc = version_clauses(lic)
    files = sorted({p for g in globs for p in lic.glob(g)})
    return [row for f in files for row in classify(f.read_text(encoding="utf-8"), f.name, vc)]


# 逃げ口 (議題 83 の条件 2): 正しい新しい書き方で道具が外れたとき、その行か直前の行に理由つきの印を置くと BLOCKING から外れ、数えて出す
#   (504 の台帳と同じく、黙らせ放題にしない)。理由の無い印は効かない
MARK = re.compile(r"<!--\s*binding-ok:\s*(\S[^>]*?)\s*-->")


def marked(root: Path, where: str) -> bool:
    name, line = where.rsplit(":", 1)
    lines = (root / "LICENSES" / name).read_text(encoding="utf-8").split("\n")
    i = int(line) - 1
    return any(MARK.search(lines[j]) for j in (i - 1, i) if 0 <= j < len(lines))


def advisory(root: Path = ROOT, scope: str = "first") -> tuple[bool, str]:
    """Check 470 の「引用と条の結び」の枝: 結び違い・版違い・別の版の別の条を数える。scope="first" は審査者が最初に読む冊 (BLOCKING・議題 83)、
    "all" は外向きの冊の全部 (ADVISORY)。他の文書とどこにも無いものは数えない (道具の外のことが多い)。"""
    if scope == "all":
        from checks_license_quotation import _OUTWARD470B
    rows = run(FIRST_READ if scope == "first" else _OUTWARD470B, root)
    hits = [(k, w, v, s, q) for k, w, v, s, q in rows if k.split(" ")[0] in ("結び違い", "版違い", "別の版の別の条")]
    marks = [h for h in hits if marked(root, h[1])]
    # RED の文に、名指した条・見つけた条・当て直すコマンドを書く (議題 83 の条件 3)
    bad = [f"{w}: *\"{q[:40]}\"* は ACD-{v} §{s} と名指したが {k}（当て直す: python3 .github/scripts/quote_clause_binding.py --file "
           f"{w.rsplit(':', 1)[0]}）" for k, w, v, s, q in hits if (k, w, v, s, q) not in marks]
    note = f"・理由つきの印で外した {len(marks)} 組" if marks else ""
    if not bad:
        return True, f"{'審査者が最初に読む冊' if scope == 'first' else '外向きの冊の全部'}の「§N.M は *\"…\"*」の引用 {len(rows)} 組が、名指した条に在る (他の文書を除く{note})"
    return False, (f"引用が名指した条に無い {len(bad)} 組{note}: {bad[:4]}。条番号か版の名を直す。道具の外れなら、その行に "
                   "<!-- binding-ok: <理由> --> を置く (数えて出す)")


def selftest_errors() -> list[str]:
    rule = "\n" + "-" * 80 + "\n"
    vc = {"1.4": {"8.1": _norm("caused by subject matter contained in the Work as made available by the Dedicator."),
                  "8.5": _norm("Something else entirely in this clause."),
                  "12.1": _norm("The waiver of moral rights."),
                  "12.2": _norm("whether or not Section 12.1 has effect there")},
          "1.0": {"8.5": _norm("the old wording of eight point five lives here")}}
    cases = [
        ("結んでいる", 'ACD-1.4 §8.1 は *"subject matter contained in the Work"* と書く。', "結んでいる"),
        ("結び違い", 'ACD-1.4 §8.5 は *"subject matter contained in the Work"* と書く。', "結び違い"),
        ("版違い", 'ACD-1.4 §8.5 は *"the old wording of eight point five"* と書く。', "版違い"),
        ("他の文書", 'ACD-1.4 と比べ、GPL §3 ではなく §8.1 は *"conveying a covered work under this"* と書く。', "他の文書"),
        ("発言者の文は見ない", 'Fontana 氏は ACD-1.4 §8.5 を *"subject matter contained in the Work"* と読んだ。', None),
        ("版の決まらない文は見ない", '§8.5 は *"subject matter contained in the Work"* と書く。', None),
    ]
    errors = []
    for name, text, want in cases:
        got = classify(text, "x.md", vc)
        kinds = [k.split(" ")[0] for k, *_ in got]
        if (want is None and kinds) or (want is not None and kinds != [want]):
            errors.append(f"{name}: 期待 {want} / 実際 {kinds}")
    declared = "---\nclause-numbers: ACD-1.4\n---\n" + '§12.1 は *"whether or not Section 12.1 has effect there"* と書く。'
    if [k.split(" ")[0] for k, *_ in classify(declared, "x.md", vc)] != ["結び違い"]:
        errors.append("冊の宣言で版を決める")
    if [k for k, *_ in classify('ACD-1.4 と比べ、1.0〜1.0 の §8.5 は *"the old wording of eight point five"* と書く。', "x.md", vc)] != ["結んでいる"]:
        errors.append("範囲の名乗り (1.x〜1.y の §) を組の版にしない")
    if [k for k, *_ in classify('ACD §8.5 は 1.0〜1.0 で *"the old wording of eight point five"* と書く。ACD-1.4 は別。', "x.md", vc)] != ["結んでいる"]:
        errors.append("§ と引用の間の範囲 (§N は 1.x〜1.y で) を組の版にしない")
    if [k for k, *_ in classify('ACD-1.4 の前は違った。それは 1.0 の答えで —— その §8.5 は *"the old wording of eight point five"* と書く。ACD-1.4 は別。', "x.md", vc)] != ["結んでいる"]:
        errors.append("ACD- の無い版の名 (1.0 の答え —— その §N) を組の版にしない")
    if [k for k, *_ in classify('ACD-1.4 §8.1 (§8.5 in 1.0): *"subject matter contained in the Work"* says so.', "x.md", vc)] != ["結んでいる"]:
        errors.append("「§X (§N in 1.M): 引用」の形で、引用が括弧の前の § に在るのに結び違いと読んだ")
    if [k for k, *_ in classify('ACD-1.4 §8.1 (§8.5 in 1.0): *"the old wording of eight point five"* says so.', "x.md", vc)] != ["結んでいる"]:
        errors.append("「§N in 1.M」の形の § を組の文の版で読んだ")
    if [k.split(" ")[0] for k, *_ in classify('ACD-1.4 と比べ、CAL-1.0 §8.1 opens *"conditioned on compliance with section four"* here.', "x.md", vc)] != ["他の文書"]:
        errors.append("他のライセンスの SPDX 風の識別子 (CAL-1.0) を他の文書と読まない")
    if [k for k, *_ in classify('ACD-1.4 §8.5 covers *"subject matter contained in the Work"* (§8.1) here.', "x.md", vc)] != ["結んでいる"]:
        errors.append("引用の後の (§N.M) の出所を読まない")
    if [k for k, *_ in classify('ACD-1.4 の §12.2 は、§12.1 が効くかに関わらず（*"whether or not Section 12.1 has effect there"*）。', "x.md", vc)] != ["結んでいる"]:
        errors.append("同じ文の別の § に在る引用を結び違いと読む")
    if [k for k, *_ in classify('> ACD-1.4 §8.1 reaches *"subject matter contained\n> in the Work"* here.', "x.md", vc)] != ["結んでいる"]:
        errors.append("引用ブロックの中で行をまたぐ引用を外す")
    if classify('ACD-1.4 §1.133 は *"subject matter contained in the Work"* と書く。', "x.md", vc):
        errors.append("どの版にも無い番号 (ドシエの節) を条と読んだ")
    if [k for k, *_ in classify('ACD-1.4 §8.1 は *"\'Work\' as made available"* と書く。', "x.md", {"1.4": {"8.1": _norm('the "Work" as made available')}})] != ["結んでいる"]:
        errors.append("引用の中の引用符の違いで結びを外した")
    # ドシエの型 (a)(b)(d)・冊の名の版 (2026-12-04)
    if [k for k, *_ in classify('the 1.0 text | §8.5 は *"the old wording of eight point five"* と書く。ACD-1.4 は別。', "x.md", {**vc, "1.0": {**vc["1.0"]}})] != ["結んでいる"] \
            and [k for k, *_ in classify('In ACD-1.0 | §8.5 は *"the old wording of eight point five"* と書く。', "x.md", vc)] != ["結んでいる"]:
        errors.append("(a) 行の前のセルの版の名乗りを引き継がない")
    if [k for k, *_ in classify('ACD-1.4 の §8.5 は *"the old wording of eight point five"*（1.0 の語）だった。', "x.md", vc)] != ["結んでいる"]:
        errors.append("(b) 引用の直後の「（1.0 の語）」を名乗りに読まない")
    if [k for k, *_ in classify('ACD-1.4 §8.1 は *"caused by **subject matter** contained in the Work"* と書く。', "x.md", vc)] != ["結んでいる"]:
        errors.append("(c) 引用の中の ** を外さない")
    hyp = classify('ACD-1.0 §8.5 は *"the old wording of eight point five"* で、once the Steward publishes ACD-1.4, whose §8.5 matches.', "x.md", vc)
    if sorted(k for k, *_ in hyp) != ["仮定の版の条番号", "結んでいる"]:
        errors.append(f"(d) 仮定の版を名乗りに数える / 旗を立てない: {hyp}")
    noted = classify('once the Steward publishes ACD-1.4, whose §8.5 matches (in the frozen ACD-1.4 it is §8.1).', "x.md", vc)
    if noted:
        errors.append(f"(d) 注の付いた仮定の版の条番号に旗を立てる: {noted}")
    if [k for k, *_ in classify('§8.5 says *"the old wording of eight point five"* (2026-11-24・ACD-1.4 の文に当て直した).', "ACD-1.0.against.md", vc)] != ["結んでいる"]:
        errors.append("組の後ろの添え書きの版だけで照らし、冊の名の版 (ACD-1.0.*.md) で照らさない")
    if [k for k, *_ in classify('**§8.5 (1.0 to 1.0)** ACD-1.4 では別の条。§8.5 は *"the old wording of eight point five"* を持つ。', "x.md", vc)] != ["結んでいる"]:
        errors.append("行の中の「§N (1.x to 1.y)」の名乗りを、同じ § の版に使わない")
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        root = Path(td); (root / "LICENSES").mkdir()
        (root / "LICENSES" / "M.md").write_text("a\n<!-- binding-ok: 新しい書き方 -->\nb\n<!-- binding-ok: -->\nc\n", encoding="utf-8")
        if not marked(root, "M.md:3") or marked(root, "M.md:5") or marked(root, "M.md:1"):
            errors.append("理由つきの印の読み (直前の行と同じ行・理由の無い印は効かない)")
    return errors


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        errors = selftest_errors()
        print(f"quote-clause binding self-test: {26 - len(errors)} passed / 26" + (f" — {errors}" if errors else ""))
        return 1 if errors else 0
    by_file = "--by-file" in argv  # 冊ごと (持ち主ごと) に並べる (統合の依頼・2026-12-04: 振り分けに使う)
    only = argv[argv.index("--file") + 1] if "--file" in argv and argv.index("--file") + 1 < len(argv) else None  # 1 冊だけ (議題 83)
    argv = [a for a in argv if a not in ("--by-file", "--file", only)]
    if argv not in ([], ["--all"]):
        print(__doc__)
        return 2
    if only:
        globs = (only,)
    elif argv == ["--all"]:
        from checks_license_quotation import _OUTWARD470B
        globs = _OUTWARD470B
    else:
        globs = FIRST_READ
    rows = run(globs)
    from collections import Counter
    c = Counter(k.split(" ")[0] for k, *_ in rows)
    print(f"# 引用と条の結び: {len(rows)} 組 —— " + " / ".join(f"{k} {n}" for k, n in c.most_common()))
    order = (lambda r: (r[1].split(":")[0], r[0], r[1])) if by_file else (lambda r: (r[0] == "結んでいる", r[0], r[1]))
    last = None
    for kind, where, v, sec, q in sorted(rows, key=order):
        if kind == "結んでいる":
            continue
        if by_file and where.split(":")[0] != last:
            last = where.split(":")[0]
            print(f"## {last}")
        print(f"  {kind} | {where} | ACD-{v} §{sec} | *\"{q}\"*")
    return 0


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    sys.exit(main(sys.argv[1:]))
