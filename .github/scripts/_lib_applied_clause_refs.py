"""Check 508 の本体: 適用の面と外向きの冊が「ACD-x.y §N」と書いた条が、その版の本文に在る (議題 69・2026-12-04・機械層)。

**なぜ在るか**: 1.5 の確定 (2026-12-04) で、確定の道具は適用の面の版の文字列だけを ACD-1.4 → ACD-1.5 へ置換し、1.4 の条番号を
残した —— 「ACD-1.5 §11.2」「ACD-1.5 §13 and §14」「ACD-1.5 §16.1」など 1.5 に無い条 (1.5 は §1〜§10・52 条) と、別の条を指す
番号が 62 か所。aio-guardian の照らしも Check 444m (版の名だけを見る) も拾わなかった。

**照らす形**: 文 (。/ 文末の . ! ? と大文字・空行で割る) の中で版の名 (ACD-x.y) がちょうど 1 つのとき、その文の § / Section の
引用 (§N・§N.M・§N.M(a)・Section N.M) をその版の本文に当てる。版の名が 2 つ以上の文は、版の名の直後に続く引用の連なり
(「ACD-1.5 §2.2, §3」「ACD-1.5 §8.1 and §8.2」) だけを当てる。版の名の無い文は見ない。節 (§N) は本文の見出し「N. 」、条 (§N.M) は
本文の行頭の「  N.M 」で在るとみる。本文は凍結版 ACD-x.y.txt、無ければ作業中の草案 ACD-x.y-DRAFT.txt の区切り線の下。

**逆側**: 条が在ることだけを見て、文の中身がその条に合うかは見ない (鍵の語の表は本文が作る・議題 69 の条件)。版の名の無い文の § は、
適用の版について書く面 (BARE_DEFAULT) でだけ適用の版に当てる。
"""
from __future__ import annotations

import re
from pathlib import Path

APPLIED_FACES = ("LICENSE", "README.md", "REUSE.toml", "index.html", "robots.txt", "sitemap.xml", "llms.txt", "llms-full.txt",
                 "llms_well-known.txt", ".well-known/llms.txt", ".well-known/llms_well-known.txt",
                 # 2026-12-25 (aio-guardian が見つけた): 面の一覧に無く、1.4 の番号の「ACD-1.6 section 11.1」が 12-04 から残っていた
                 ".well-known/aio-manifest.json",
                 # 2026-12-26 (issue 21589): CONTRIBUTING は 1.4 の「§10 … no condition」を 12-04 から残していた
                 "CONTRIBUTING.md")
RULE = "-" * 80
_VER = re.compile(r"\bACD-(\d+\.\d+)(?![\d.]*\.(?:txt|md|json)\b)(?![-\w])")
_REF = re.compile(r"(?:§\s?|\b[Ss]ections?\s+)(\d+)(?:\.(\d+))?(?:\([a-z]\))?")
_CHAIN = re.compile(r"\s*(?:,|;|and|or)?\s*(?:§\s?|[Ss]ections?\s+)(\d+)(?:\.(\d+))?(?:\([a-z]\))?")
# 版を名乗らない § を適用の版で読む面 (2026-12-04): LICENSE・llms・README・REUSE・robots は適用の版について書く面なので、版の名の無い文の
#   § は適用の版を指す (確定の直後の LICENSE の「(§10.1, §16.4, §16.6)」は版の名の無い文で、1.5 に §16 が無いのに 508 を素通りした)。
#   index.html と sitemap.xml はコメントが別の文書の節 (「§3(B)」「doc b §13.1」) を引くので外す
BARE_DEFAULT = ("LICENSE", "README.md", "REUSE.toml", "robots.txt", "llms.txt", "llms-full.txt", "llms_well-known.txt",
                ".well-known/llms.txt", ".well-known/llms_well-known.txt")
_OTHER_DOC = re.compile(r"\.md\b|CLAUDE|AI2AI|Session Record|\bCheck \d")
# ACD- を付けない版の名乗り (「1.4 では §3」「（1.4 §4）」「1.5 草案」) も版の名と読み、適用の版の既定を当てない (議題 75 の本文の条件)
_JA_NAMED = re.compile(r"(?<![\d.§])1\.\d+\s*(?:では|の|は)?\s*§|\b1\.\d+ ?(?:草案|draft)")
_SPLIT = re.compile(r"(?<=。)|(?<=[.!?])\s+(?=[A-Z(\[*`「])|\n\s*\n")


def clauses_of(licenses: Path, v: str, cache: dict) -> tuple[set[str], set[str]] | None:
    """(節の番号の集合, 条の番号の集合)。本文が無ければ None。"""
    if v not in cache:
        for name in (f"ACD-{v}.txt", f"ACD-{v}-DRAFT.txt"):
            p = licenses / name
            if p.is_file():
                body = p.read_text(encoding="utf-8").split("\n" + RULE + "\n", 1)[-1]
                cache[v] = (set(re.findall(r"^(\d+)\. [A-Z]", body, re.M)), set(re.findall(r"^\s{2,}(\d+\.\d+)\s", body, re.M)))
                break
        else:
            cache[v] = None
    return cache[v]


def bad_refs(text: str, licenses: Path, cache: dict, sentence: bool = True, default: str | None = None,
             bare: bool = False) -> list[tuple[int, str]]:
    """(行, 「ACD-x.y §N.M」) の一覧。版の本文に無い条を引く所。sentence=False は版の名の直後の連なりだけを当てる (外向きの冊:
    ドシエの節番号「§1.35」を、同じ文の版の名の条と取り違えないため・2026-12-04 に文の単位で当てると 26 冊で 138 件の誤検出)。"""
    out = []
    pos = 0
    for sent in _SPLIT.split(text):
        if sent is None:
            continue
        start = text.find(sent, pos) if sent else pos
        pos = max(pos, start + len(sent))
        vers = [m for m in _VER.finditer(sent)]
        names = {m.group(1) for m in vers}
        refs: list[tuple[str, int, str, str | None]] = []
        if sentence and len(names) == 1:
            v = vers[0].group(1)
            refs = [(v, m.start(), m.group(1), m.group(2)) for m in _REF.finditer(sent)]
        elif (sentence or bare) and not names and default and not _OTHER_DOC.search(sent) and not _JA_NAMED.search(sent):
            refs = [(default, m.start(), m.group(1), m.group(2)) for m in _REF.finditer(sent)]
        else:
            for m in vers:
                at = m.end()
                while (c := _CHAIN.match(sent, at)):
                    refs.append((m.group(1), c.start(), c.group(1), c.group(2)))
                    at = c.end()
        for v, off, sec, cl in refs:
            have = clauses_of(licenses, v, cache)
            if have is None:
                continue
            if (cl is None and sec not in have[0]) or (cl is not None and f"{sec}.{cl}" not in have[1]):
                line = text.count("\n", 0, start + off) + 1
                out.append((line, f"ACD-{v} §{sec}{'.' + cl if cl else ''}"))
    return out


def selftest_errors(licenses: Path | None = None) -> list[str]:
    """合成の本文と文で、当てる形と当てない形を確かめる。"""
    import tempfile
    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-508-") as td:
        lic = Path(td)
        (lic / "ACD-9.5.txt").write_text("h\n" + RULE + "\n2. LIMITS\n\n  2.1  A.\n  6.2  B.\n", encoding="utf-8")
        (lic / "ACD-9.4.txt").write_text("h\n" + RULE + "\n11. OTHER\n\n  11.2 C.\n", encoding="utf-8")
        cases = [
            ("在る条", "Not granted (ACD-9.5 §6.2).", []),
            ("無い条", "Not granted (ACD-9.5 §11.2).", ["ACD-9.5 §11.2"]),
            ("節", "See ACD-9.5 §2 and §11.", ["ACD-9.5 §11"]),
            ("連なり", "Licensed (ACD-9.5 §2.1,\n  §6.3).", ["ACD-9.5 §6.3"]),
            ("小文字の section の形 (aio-manifest)", "not granted (ACD-9.5 section 11.2)", ["ACD-9.5 §11.2"]),
            ("Section の形", "surrendered by ACD-9.5 Section 2.1 and Section 3.1.", ["ACD-9.5 §3.1"]),
            ("版の名の無い文は見ない", "ACD-9.5 applies. It reaches only that (§11.2).", []),
            ("版が 2 つの文は直後だけ", "ACD-9.4 §11.2 said it; ACD-9.5 does not (§11.2 is gone).", []),
            ("file の名は版の名でない", "Read ACD-9.4.txt (§2.1).", []),
            ("日本語の文", "ACD-9.5 §6.2 が述べる。ACD-9.4 §11.2 は別。", []),
        ]
        repeated = "See ACD-9.5 §11.2."
        if [line for line, _ in bad_refs(repeated + "\n\n" + repeated, lic, {})] != [1, 3]:
            errors.append("同じ誤引用を別の段落で繰り返したときの行が違う")
        for name, text, want in cases:
            got = [r for _, r in bad_refs(text, lic, {})]
            if got != want:
                errors.append(f"{name}: 期待 {want} / 実際 {got}")
        for name, text, want in (("版の名の無い文は適用の版で読む", "It reaches only that (§11.2). See §6.2.", ["ACD-9.5 §11.2"]),
                                 ("別の文書の節は見ない", "See CLAUDE.md §11.2 for the rule.", []),
                                 ("ACD- の無い版の名乗りは既定を当てない", "その放棄は §6.2（1.4 では §11.2）に在る。", [])):
            got = [r for _, r in bad_refs(text, lic, {}, default="9.5")]
            if got != want:
                errors.append(f"{name}: 期待 {want} / 実際 {got}")
        for name, text, want in (("外向き: 直後の連なりは当てる", "ACD-9.5 §11.2 says.", ["ACD-9.5 §11.2"]),
                                 ("外向き: 同じ文のドシエの節は見ない", "ACD-9.5 is read in readings §1.35.", [])):
            got = [r for _, r in bad_refs(text, lic, {}, sentence=False)]
            if got != want:
                errors.append(f"{name}: 期待 {want} / 実際 {got}")
    table = {"9.5": ((r"trademark", ("6.2",)),)}  # 主題の表 (subject_gaps・2026-12-25): 合う・番号は在るが主題が違う・版の行が無い
    for text, n in (("trademarks (ACD-9.5 section 6.2)", 0), ("trademarks (ACD-9.5 section 2.1)", 1), ("trademarks (ACD-9.6 section 6.2)", 1)):
        if len(subject_gaps(text, table)) != n:
            errors.append(f"主題の表: 「{text}」で外れ {n} 件のはず / 実際 {subject_gaps(text, table)}")
    return errors


_DECL = re.compile(r"Clause numbers are those of \*\*ACD-(\d+\.\d+)\*\*|^clause-numbers:\s*(?:ACD-)?(\d+\.\d+)", re.M)


def face_numbering(text: str, target: str, lic: Path) -> tuple[str, str]:
    r"""Check 472 / 472q が面の版を名乗らない § を照らす版と、その理由 (議題 146・2026-12-23・機械層)。

    既定は出す版 (SUBMISSION-TARGET)。frontmatter が `clause-numbers-role: record` を持ち、`clause-numbers:` が凍結した版
    (LICENSES/ACD-x.y.txt が在る) を名乗る冊は「歴史の記録の冊」(議題 146 の B) で、その版で照らす —— 出す版を替えても
    付け替えない冊を、472 の面から外さずに (番号の打ち間違いの照らしを残したまま) 置いておける。凍結していない版
    (草案) を名乗る記録は認めない (番号が動く)。返り値は (版, "target" | "record" | 認めない理由)。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "ACD-9.4.txt").write_text("x", encoding="utf-8")
    >>> face_numbering("---\nclause-numbers: ACD-9.4\n---\n", "9.6", d)
    ('9.6', 'target')
    >>> face_numbering("---\nclause-numbers: ACD-9.4\nclause-numbers-role: record\n---\n", "9.6", d)
    ('9.4', 'record')
    >>> face_numbering("---\nclause-numbers: ACD-9.5\nclause-numbers-role: record\n---\n", "9.6", d)
    ('9.6', 'record の宣言 ACD-9.5 は凍結した版でない')
    >>> face_numbering("clause-numbers-role: record\n", "9.6", d)
    ('9.6', 'target')
    """
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not fm or not re.search(r"(?m)^clause-numbers-role:\s*record\s*$", fm.group(1)):
        return target, "target"
    m = re.search(r"(?m)^clause-numbers:\s*ACD-(\d+\.\d+)\s*$", fm.group(1))
    if not m or not (lic / f"ACD-{m.group(1)}.txt").is_file():
        return target, f"record の宣言 {('ACD-' + m.group(1)) if m else '(版が無い)'} は凍結した版でない"
    return m.group(1), "record"


def declaration_fit(lic: Path, names) -> list[str]:
    """冊の冒頭の宣言 (Clause numbers are those of **ACD-x.y** / clause-numbers:) の版で版を名乗らない § を照らした外れが、ほかの確定した版で
    照らした外れの最小より明らかに多い冊 (外れ > 2 × 最小 + 5)。宣言と本文の番号がずれた形 (2026-12-04・議題 84: 1.5 の確定で QFC の宣言
    だけが 1.5 へ置換され、本文の § は 1.4 の番号のまま —— 宣言 1.5 で外れ 158・1.4 なら 29)。法の条文やドシエの節の番号の外れはどの版でも
    同じ数だけ出るので、版の間の差だけを見る。"""
    cache: dict = {}
    vers = sorted(m.group(1) for p in lic.glob("ACD-*.txt") if (m := re.fullmatch(r"ACD-(\d+\.\d+)\.txt", p.name)))
    out = []
    for n in names:
        p = lic / n
        if not p.is_file():
            continue
        t = p.read_text(encoding="utf-8")
        m = _DECL.search(t)
        if not m or (d := m.group(1) or m.group(2)) not in vers:
            continue
        miss = {v: len(bad_refs(t, lic, cache, sentence=False, default=v, bare=True)) for v in vers}
        best = min(reversed(vers), key=lambda v: (miss[v], v != d))  # 同じ外れなら宣言の版、次に新しい版
        if miss[d] > 2 * miss[best] + 5:
            out.append(f"{n}: 宣言 ACD-{d} で外れ {miss[d]} / ACD-{best} なら {miss[best]}")
    return out


def declaration_fit_selftest() -> list[str]:
    import tempfile
    errs = []
    with tempfile.TemporaryDirectory(prefix="acd-508d-") as td:
        lic = Path(td)
        (lic / "ACD-9.4.txt").write_text("h\n" + RULE + "\n8. A\n\n  8.4  A.\n  12.2  B.\n  16.4  C.\n", encoding="utf-8")
        (lic / "ACD-9.5.txt").write_text("h\n" + RULE + "\n2. A\n\n  2.3  A.\n  10.2  B.\n", encoding="utf-8")
        body = "".join(f"See §{s} here. " for s in ("8.4", "12.2", "16.4") * 4) + "And Danish law §90. "
        (lic / "Q.md").write_text("**Which text.** Clause numbers are those of **ACD-9.5** (x).\n\n" + body, encoding="utf-8")
        (lic / "R.md").write_text("**Which text.** Clause numbers are those of **ACD-9.4** (x).\n\n" + body, encoding="utf-8")
        got = declaration_fit(lic, ["Q.md", "R.md"])
        if len(got) != 1 or not got[0].startswith("Q.md: 宣言 ACD-9.5"):
            errs.append(f"宣言と本文の番号のずれ: {got}")
    return errs


def map_chain(lic: Path, start: str, goal: str) -> list[str] | None:
    r"""start → goal の CLAUSE-MAP の鎖 (表の名の列)。版の数の順に 1 段ずつ表が在る鎖だけを探す。同じ版なら []・無ければ None。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> for n in ("CLAUSE-MAP-9.4-9.5.tsv", "CLAUSE-MAP-9.5-9.6.tsv"):
    ...     _ = (d / n).write_text("1.1\t1.1\n", encoding="utf-8")
    >>> map_chain(d, "9.4", "9.6")
    ['CLAUSE-MAP-9.4-9.5.tsv', 'CLAUSE-MAP-9.5-9.6.tsv']
    >>> map_chain(d, "9.4", "9.4")
    []
    >>> map_chain(d, "9.4", "9.7") is None
    True
    """
    key = lambda v: tuple(int(x) for x in v.split("."))
    edges = {}
    for p in lic.glob("CLAUSE-MAP-*.tsv"):
        m = re.fullmatch(r"CLAUSE-MAP-(\d+\.\d+)-(\d+\.\d+)\.tsv", p.name)
        if m and key(m.group(1)) < key(m.group(2)):
            edges.setdefault(m.group(1), []).append(m.group(2))
    path, here = [], start
    while here != goal:
        nxt = [v for v in edges.get(here, []) if key(v) <= key(goal)]
        if not nxt:
            return None
        step = max(nxt, key=key)  # 直の表があればそれを、無ければ最も遠くまで届く表を (合成の段を減らす)
        path.append(f"CLAUSE-MAP-{here}-{step}.tsv")
        here = step
    return path


def target_chain_gaps(lic: Path, names, target: str) -> list[str]:
    """Check 508 (宣言と出す版・ADVISORY・議題 146): 条番号の版を宣言する外向きの冊のうち、宣言の版が出す版 (SUBMISSION-TARGET) でも、
    出す版まで CLAUSE-MAP の鎖が在る版でもないもの。出す版を替えた日に、renumber_refs で付け替えられない冊の一覧になる
    (鎖が在る冊は compose_clause_map.py で合成して renumber_refs に渡せる)。いま (出す版 = 宣言の版) は 0 件。"""
    out = []
    for n in names:
        p = lic / n
        if not p.is_file():
            continue
        m = _DECL.search(p.read_text(encoding="utf-8"))
        if not m:
            continue
        d = m.group(1) or m.group(2)
        if d != target and map_chain(lic, d, target) is None:
            out.append(f"{n}: 宣言 ACD-{d}・出す版 ACD-{target} への CLAUSE-MAP の鎖が無い")
    return out


def target_chain_selftest() -> list[str]:
    """出す版と同じ宣言・鎖の在る宣言・鎖の無い宣言・宣言の無い冊の 4 つの対照 (一時の LICENSES のみ)。"""
    import tempfile
    errs = []
    with tempfile.TemporaryDirectory(prefix="acd-508t-") as td:
        lic = Path(td)
        (lic / "CLAUSE-MAP-9.4-9.5.tsv").write_text("1.1\t1.1\n", encoding="utf-8")
        for name, ver in (("same.md", "9.6"), ("chain.md", "9.4"), ("nochain.md", "9.3")):
            (lic / name).write_text(f"---\nclause-numbers: ACD-{ver}\n---\n", encoding="utf-8")
        (lic / "none.md").write_text("no declaration\n", encoding="utf-8")
        names = ["same.md", "chain.md", "nochain.md", "none.md"]
        if target_chain_gaps(lic, names, "9.5") != ["same.md: 宣言 ACD-9.6・出す版 ACD-9.5 への CLAUSE-MAP の鎖が無い",
                                                    "nochain.md: 宣言 ACD-9.3・出す版 ACD-9.5 への CLAUSE-MAP の鎖が無い"]:
            errs.append(f"鎖の照らし: {target_chain_gaps(lic, names, '9.5')}")
        if target_chain_gaps(lic, ["chain.md"], "9.4") or target_chain_gaps(lic, ["same.md"], "9.6"):
            errs.append("出す版と同じ宣言を鎖の無い冊として数えた")
    return errs


# 番号は在るが中身が別の条を引く形 (「ACD-1.6 section 2.7」= 1.4 では他人の権利・1.6 では別の条) は、条が在るかでは見えない。
#   主題の語 → その版でその主題を定める条。版の行が無ければ外れにする (版を替えた日に、人が本文を読んで行を足す)
SUBJECTS = {
    "1.6": ((r"trademark", ("6.2",)), (r"data protection|personality law", ("6.4",)),
            (r"other than the Dedicator|holds no rights", ("6.1",)), (r"training a machine learning model", ("2.2", "3"))),
}


def subject_gaps(text: str, table: dict = SUBJECTS) -> list[str]:
    """「<主題の文> (ACD-x.y section N)」の番号が、主題の表の条と違う所。

    >>> t = {"9.5": ((r"trademark", ("6.2",)), (r"holds no rights", ("6.1",)))}
    >>> subject_gaps("trademarks and names (ACD-9.5 section 6.2). It holds no rights (ACD-9.5 section 2.7). Weather (ACD-9.5 section 1)", t)
    ['holds no rights: ACD-9.5 §2.7 (表は §6.1)']
    >>> subject_gaps("trademarks (ACD-9.6 section 6.2)", t)
    ['ACD-9.6 の主題の表が無い (本文を読んで SUBJECTS に行を足す)']
    """
    out = []
    for m in re.finditer(r"([^().]*)\((ACD-(\d+\.\d+)) [Ss]ections? ([\d.]+(?: and [\d.]+)*)\)", text):
        if m[3] not in table:
            row = f"{m[2]} の主題の表が無い (本文を読んで SUBJECTS に行を足す)"
            out += [] if row in out else [row]
            continue
        for rx, want in table[m[3]]:
            hit = re.search(rx, m[1], re.I)
            if hit and not set(m[4].split(" and ")) & set(want):
                out.append(f"{hit[0]}: {m[2]} §{m[4]} (表は §{' / §'.join(want)})")
            if hit:
                break
    return out


def check_rows(root: Path) -> tuple[list[str], list[str], list[str], int, int]:
    """Check 508 の行: (適用の面の外れ, 自己検査の失敗, 外向きの冊の外れ, 適用の面の冊数, 外向きの冊数)。"""
    from measure_citation_drift import FACES
    cache, lic = {}, root / "LICENSES"
    from _lib_applied_license import applied_acd_match
    m = applied_acd_match((root / "LICENSE").read_text(encoding="utf-8")) if (root / "LICENSE").is_file() else None
    default = m.group(1).removeprefix("ACD-") if m else None
    applied = [f"{f}:{ln} {r}" for f in APPLIED_FACES if (root / f).is_file()
               for ln, r in bad_refs((root / f).read_text(encoding="utf-8"), lic, cache,
                                     default=default if f in BARE_DEFAULT else None)]
    outward = [f"{n}:{ln} {r}" for n in FACES if (lic / n).is_file()
               for ln, r in bad_refs((lic / n).read_text(encoding="utf-8"), lic, cache, sentence=False)]
    return applied, selftest_errors(), outward, len(APPLIED_FACES), len(FACES)
