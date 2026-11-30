"""_lib_draft_faces.py — Check 468 の面のうち、本体の長いもの (468y・468z) を置く。

**なぜ在るか (2026-11-23・fc)**: `checks_license_draft.py` が 933 行で Check 52 の advisory (900) を越え、BLOCKING の 1,000 行
(Check 365) に近づいた。Check 468 は 1 つの `# ── 468.` 区間なので面を module 間で分けられず、面の本体を helper へ移す
(2026-11-15 に 468n・468s を `_lib_draft_counts.py` へ移したのと同じ手)。区間・ラベル・OK 行は `checks_license_draft.py` に残る。
移動時は本体を変えなかった。2026-11-30: 468y の逐条を対象版で選び、重複行を根拠にしない。
"""
from __future__ import annotations

import re
from pathlib import Path
from scan_draft_terms import GROUP, JOIN, REFERENCE_PREFIX, reference_targets

from verify_dossier_quotations import norm as quote_norm, present


def _draft_quote_body(text: str) -> str | None:
    r"""一意な本文の境界の内側だけを引用へ照らす。冒頭の変更一覧や末尾の注は証拠にしない。

    >>> source = 'Header words\n' + '-' * 80 + '\nThe clause says "END OF TERMS" here.\nEND OF TERMS\nPostscript words\n'
    >>> _draft_quote_body(source)
    'the clause says end of terms here'
    >>> _draft_quote_body('Header words without a body separator') is None
    True
    >>> _draft_quote_body(source.replace('\nEND OF TERMS\n', '\n')) is None
    True
    >>> _draft_quote_body(source + '\nEND OF TERMS\n') is None
    True
    """
    parts = re.split(r"(?m)^[ \t]*-{80}[ \t]*\r?$", text)
    if len(parts) != 2:
        return None
    terms = re.split(r"(?m)^[ \t]*END OF TERMS[ \t]*\r?$", parts[1])
    return quote_norm(terms[0]) if len(terms) == 2 and terms[0].strip() else None


def _reference_books(licenses: Path, version: str) -> list[Path]:
    """作業版の下書き / 確定名、次に直前の凍結版。凍結本文は読まず名前だけを見る。"""
    draft = licenses / f"ACD-{version}-CLAUSE-REFERENCE-DRAFT.md"
    if draft.is_file():
        return [draft]

    def published(v: str) -> list[Path]:
        pattern = re.compile(r"ACD-" + re.escape(v) + r"\.clause-reference(?:-\d+)?\.md")
        return sorted(p for p in licenses.glob(f"ACD-{v}.clause-reference*.md")
                      if p.is_file() and pattern.fullmatch(p.name))

    current = published(version)
    if current:
        return current
    target = tuple(int(n) for n in version.split("."))
    frozen = [tuple(map(int, m.groups())) for p in licenses.glob("ACD-*.txt")
              if (m := re.fullmatch(r"ACD-(\d+)\.(\d+)\.txt", p.name)) and p.is_file()]
    previous = max((v for v in frozen if v < target), default=None)
    if previous is None:
        return [draft]  # 未作成でも照合対象が 0 組ならエラーにしない
    v = ".".join(map(str, previous))
    books = published(v)
    if books:
        return books
    old_draft = licenses / f"ACD-{v}-CLAUSE-REFERENCE-DRAFT.md"
    # 直前版の逐条が無いことを、もっと古い / 将来の版の同番号で埋めない。
    return [old_draft if old_draft.is_file() else licenses / f"ACD-{v}.clause-reference.md"]


def _reference_rows(books: list[Path]) -> tuple[dict[str, str], list[str]]:
    rows, locations, bad = {}, {}, []
    for book in books:
        if not book.is_file():
            bad.append(f"468y: 対象版の逐条が無い: {book.name}")
            continue
        for number, line in enumerate(book.read_text(encoding="utf-8").splitlines(), 1):
            match = re.match(r"^\|\s*\*\*(\d+\.\d+)\*\*\s*\|", line)
            if match:
                clause = match.group(1)
                locations.setdefault(clause, []).append(f"{book.name}:{number}")
                rows[clause] = line
    for clause, places in locations.items():
        if len(places) > 1:
            del rows[clause]  # 両方に同じ T があっても、一意な逐条の行としては扱わない
            bad.append(f"468y: §{clause} の逐条が複数行にある: {places}")
    return rows, bad


def faces_468yz(ROOT: Path, dr: Path, cl: set, t468: str) -> tuple[list[str], int, "int | None", set]:
    r"""468y と 468z。返り値: (誤りの文, 468y の組の数, 468z の参照の数 (節が無ければ None), 468z の異なる条)。

    表や条のセルが読めない場合を「0組の確認済み」にしない。結論のない試作には表を強制しない。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as td:
    ...     root = Path(td)
    ...     lic = root / 'LICENSES'
    ...     lic.mkdir()
    ...     draft = lic / 'ACD-1.5-DRAFT.txt'
    ...     trial = lic / 'ACD-1.5-CLARITY-TRIAL.md'
    ...     _ = (lic / 'ACD-1.5-CLAUSE-REFERENCE-DRAFT.md').write_text('| **5.4** | T148 |\n', encoding='utf-8')
    ...     head = '## 1. T148 —— 採らない\n'
    ...     table = '\n## 2. 逐条が触れる試作の結論\n| T148 | {} | 採らない |\n'
    ...     results = []
    ...     for cell in ('5.4', 'unreadable', '5.4x', '5.4.1'):
    ...         _ = trial.write_text(head + table.format(cell), encoding='utf-8')
    ...         results.append(bool(faces_468yz(root, draft, {'5.4'}, '')[0]))
    ...     print(results)
    ...     _ = trial.write_text(head, encoding='utf-8')
    ...     print(bool(faces_468yz(root, draft, {'5.4'}, '')[0]))
    ...     _ = trial.write_text('## 1. T173 —— 未決の種\n', encoding='utf-8')
    ...     print(bool(faces_468yz(root, draft, {'5.4'}, '')[0]))
    [False, True, True, True]
    True
    False
    """
    bad: list[str] = []
    # ── 468y: 試作で「変えない」「退けた」とした条の、逐条の下書きの行がその試作に触れていること ─────────
    #   portfolio-aa の依頼 (2026-11-11)。見出しが「変えない」「退けた」を述べる試作の節について、見出しの §N.M と、
    #   節の中の「変えない理由」の列を持つ表の 1 列目の §N.M を扱った条とし、逐条の下書きのその条の行が、見出しの
    #   T 番号か節の番号 (§14.N) を含むこと。審査者は逐条の行で条を読むので、試作の結論 (変えない理由) が
    #   そこから辿れないと、同じ問いを同じ答えのまま繰り返させる。いままで手で揃えていた (6 組)
    _v468y = dr.name.split("-")[1]
    # 試作は 2 冊目から 3 冊目へ続く (2026-11-15: 2 冊目が 1,000 行に当たり §15 から THIRD へ分けた)。作業中の版の試作の
    #   冊をすべて読む (2026-11-23・fc: 1.4 の確定の後、名で決め打ちした SECOND / THIRD は 1.5 に無く、1.5 の試作
    #   ACD-1.5-CLARITY-TRIAL.md を 1 つも読まずに黙っていた)
    _trs468y = sorted((ROOT / "LICENSES").glob(f"ACD-{_v468y}-*CLARITY-TRIAL.md"))
    _tr468y = _trs468y[0] if _trs468y else ROOT / "LICENSES" / f"ACD-{_v468y}-CLARITY-TRIAL.md"
    # 逐条の下書きは作業中の版のものが無ければ、直前の版のもの (次版の逐条は確定まで書き直さない・1.4 の逐条が 1.5 の条を述べる)
    # 逐条は確定の後に ACD-N.M.clause-reference.md へ改名しうる (2026-11-23 の合議の小議題)。新旧どちらの名も読む
    # 確定した逐条は冊を分けうる (2026-11-30・72: 1.4 の §9〜§16 を ACD-1.4.clause-reference-2.md へ)。同じ版の冊を全部連結して読む
    _crall468y = _reference_books(ROOT / "LICENSES", _v468y)
    _pairs468y, _miss468y = 0, []
    _sourcebad468y = []
    if _tr468y.exists():
        _trt = "\n".join(_p.read_text(encoding="utf-8") for _p in _trs468y if _p.exists())
        _rows468y, _sourcebad468y = _reference_rows(_crall468y)
        # 見出しは 1.4 の冊が「### 14.25 …」、1.5 の冊が「## 1. T135 —— …」の形 (2026-11-23)。両方を節として読む
        _secs = list(re.finditer(r"^#{2,3} (\d+(?:\.\d+)?)\.? (.*)$", _trt, re.M))
        for _k, _ms in enumerate(_secs):
            if not re.search(r"変えない|退けた", _ms.group(2)):
                continue
            _body = _trt[_ms.end():_secs[_k + 1].start() if _k + 1 < len(_secs) else len(_trt)]
            _cls = set(re.findall(r"§(\d+\.\d+)", _ms.group(2)))
            for _tm in re.finditer(r"^\|[^\n]*変えない理由[^\n]*\|\n\|[-: |]+\|\n((?:\|[^\n]*\n)+)", _body, re.M):
                for _r in _tm.group(1).splitlines():
                    _cls |= set(re.findall(r"§(\d+\.\d+)", _r.split("|")[1]))
            _refs = sorted(set(re.findall(r"\bT\d+\b", _ms.group(2)))) + ["§" + _ms.group(1)]
            for _c in sorted(_cls):
                _pairs468y += 1
                if not any(re.search(re.escape(_x) + r"(?!\d)", _rows468y.get(_c, "")) for _x in _refs):
                    _miss468y.append(f"§{_c} ← {'/'.join(_refs)}")
        if _miss468y:
            bad.append(f"468y: 試作で変えない / 退けたとした条の逐条の行が、その試作に触れていない: {_miss468y}。"
                           "行に T 番号か節の番号 (§N.M) を書き、結論 (変えない理由) を辿れるようにする")

    # ── 468y (1.5〜): 試作の冊の「逐条が触れる試作の結論（Check 468y が読む）」の表 ──────────────────────────
    #   1.5 の試作は見出しの結論が「採らない / 起こさない / 残す」で、条は § の無い 1.5 の番号。結論の段も条も本文に散り、文から
    #   取ると担当の挙げた組と合わない (2026-11-29 に測った: T155 の見出しに条が無く本文に 11 条・T156 は拾えない) ので、本文の役が
    #   表で宣言し (TRIAL §20)、ここはそれを読む (72 と d7・2026-11-29)。それまでの 1.5 は 0 組のまま緑だった (語が 変えない|退けた だけ)。
    #   見ること: (a) 表の条ごとに、逐条のその条の行が行の T 番号のどれかを含む (b) 表の条が草案に在る (c) 漏れの止め —— 見出しの
    #   T 番号の部分 (—— より前) が T147 以上で、見出しに 採らない|起こさない|残す を持つ節の T 番号が表に在る
    if _tr468y.exists():
        _mts468y = list(re.finditer(r"^#{2,3} [\d.]+\.? 逐条が触れる試作の結論[^\n]*\n((?:(?!#{1,3} )[^\n]*\n?)*)", _trt, re.M))
        _decl468y, _tmiss468y = set(), []
        for _mt468y in _mts468y:
            _rd468y = []
            for _line in re.findall(r"^\|[^\n]*", _mt468y.group(1), re.M):
                _cells = [re.sub(r"[*\x60]", "", x).strip() for x in re.split(r"(?<!\\)\|", _line.strip().strip("|"))]
                if _cells[0] in ("試作", "Trial") or all(re.fullmatch(r":?-+:?", x) for x in _cells):
                    continue
                if (len(_cells) != 3 or not re.search(r"(?<!\\)\|\s*$", _line)
                        or not re.fullmatch(r"T\d+(?:\s*・\s*T\d+)*", _cells[0]) or not all(_cells)):
                    bad.append(f"468y: 試作の結論の表に読めない行がある: {_line[:80]} (試作・条・結論の3列を読む)")
                    continue
                _rd468y.append(_cells)
            if not _rd468y:
                bad.append("468y: 「逐条が触れる試作の結論」の表が在るのに、行を 1 つも読めない (| T148 | 5.4 | 採らない | の形)")
            for _ts, _cs, _cc in _rd468y:
                _tl = re.findall(r"T\d+", _ts)
                _decl468y |= set(_tl)
                _num = r"§?\s*\d+\.\d+(?:\([a-z]\))?"
                if not re.fullmatch(_num + r"(?:\s*(?:[・、,/]|\band\b)\s*" + _num + r")*", _cs):
                    _tmiss468y.append(f"{'/'.join(_tl)} の条の列を読めない: {_cs!r} (1.7・7.2 のように列挙する)")
                    continue
                for _c in re.findall(r"\d+\.\d+", _cs):
                    _pairs468y += 1
                    if _c not in cl:
                        _tmiss468y.append(f"§{_c} は草案に無い ← {'/'.join(_tl)}")
                    elif not any(re.search(re.escape(_x) + r"(?!\d)", _rows468y.get(_c, "")) for _x in _tl):
                        _tmiss468y.append(f"§{_c} ← {'/'.join(_tl)}")
        # 表ごと消した場合にも、結論を持つ見出しから必要な宣言を照らす。
        for _mh in re.finditer(r"^#{2,3} [\d.]+\.? (T\d+(?:\s*・\s*T\d+)*)\s*——([^\n]*)$", _trt, re.M):
            _th = re.findall(r"T(\d+)", _mh.group(1))
            if re.search(r"採らない|起こさない|残す", _mh.group(2)) and min(int(_x) for _x in _th) >= 147:
                _tmiss468y += [f"T{_x} は見出しに結論を持つのに表に無い" for _x in _th if f"T{_x}" not in _decl468y]
        if _tmiss468y:
            bad.append(f"468y: 試作の結論の表の組が逐条に辿れない: {_tmiss468y}。逐条のその条の行に T 番号を書くか、表を直す")

    if _pairs468y:
        bad.extend(_sourcebad468y)

    # ── 468z: CHANGELIST の「記述子の下書き」の表が引く §N.M と note の "Section N.M" が、草案に実在すること ─────
    #   aa の問い (2026-11-11): 凍結版の記述子の note は 451f が照合するが、確定の日まで記述子は CHANGELIST の表の中の下書きで
    #   照合の外だった。条の番号は試作で動くので、下書きの番号が草案に無くなったら確定の日を待たずに RED にする
    _cltxt468z = dr.with_name(dr.name.replace("-DRAFT.txt", "-CHANGELIST.md"))
    # 1.5 からは「## 記述子の候補」の節に箇条で書く (2026-11-23・確定の道具の雛形)。旧い「### N.M の記述子の下書き」の表も読む。
    #   節の名が変わっただけで 468z は OK 行に「—」を出して黙っていた (1.5 の候補 §5.2 を照らしていなかった)
    _ms468z = re.search(r"^(?:### " + re.escape(_v468y) + r" の記述子の下書き|## 記述子の候補).*?(?=^#{1,3} |\Z)",
                        _cltxt468z.read_text(encoding="utf-8") if _cltxt468z.exists() else "", re.S | re.M)
    _n468z, _u468z = None, set()   # 下書きの節が無い版では OK 行に「—」と出す (黙って 0 と書かない)
    # 確定の道具の雛形は次版の CHANGELIST に空の「## 記述子の候補」の節を置く (2026-11-23・#3922)。箇条も表の行も無い節は
    #   「下書きが無い」と同じに扱う (確定の予行で、空の節を「条の参照を 1 件も読めない」と RED にした・2026-11-24)
    if _ms468z and not any(_x.startswith(("|", "- ")) for _x in _ms468z.group(0).split("\n")):
        _ms468z = None
    if _ms468z:
        _secs468z = {_n.split(".", 1)[0] for _n in cl}
        _miss468z, _n468z = [], 0
        for _l in (_x for _x in _ms468z.group(0).split("\n") if _x.startswith(("|", "- "))):
            try:
                _cs = _descriptor_references(_l, cl)
            except ValueError as exc:
                _miss468z.append(str(exc))
                continue
            for _c in _cs:
                _n468z += 1
                _u468z.add(_c)
                if _c not in (cl if "." in _c else _secs468z):
                    _miss468z.append(_c)
        # 表の逐語 (*"…"*) も草案に在る (11-12・aa: T22 より前の語が残っていた)。記述子自身の文 (note / $comment) と旧い文は除く
        # 本文 (区切り線の後、END OF TERMS の前) だけで照らす: t468 は冒頭の変更の一覧と末尾の注も含む。
        #   (468x で実測した形・#3970)
        _d468z = _draft_quote_body(t468)
        for _mq in re.finditer(r'\*"(.+?)"\*', "\n".join(_x for _x in _ms468z.group(0).split("\n") if _x.startswith(("|", "- ")))):
            _q = re.sub(r"[*`]", "", " ".join(_mq.group(1).replace('\\"', '"').split()))
            if not re.search(r"note|\$comment|より前の|旧|訂正前", _mq.string[max(0, _mq.start() - 40):_mq.start()]) and (
                    _d468z is None or not present(_q, _d468z)):
                _miss468z.append(f"逐語 {_q[:50]!r}")
        if _miss468z:
            bad.append(f"468z: {_cltxt468z.name} の記述子の下書きが、草案に無い条か語を引く: {sorted(set(_miss468z))}")
        elif not _n468z:
            bad.append(f"468z: {_cltxt468z.name} の記述子の下書きから条の参照を 1 件も読めない (読めないまま黙らせない)")

    return bad, _pairs468y, _n468z, _u468z


def _descriptor_references(line: str, known: set[str]) -> list[str]:
    """記述子の候補が名指す条を全部読む。不正な末尾を切り捨てて既知の条にしない。

    >>> _descriptor_references('Sections 5.2, 5.3, and 5.4; §6.1(a).', {'5.2', '5.3', '5.4', '6.1'})
    ['5.2', '5.3', '5.4', '6.1']
    >>> _descriptor_references('§5.2〜5.4', {'5.2', '5.4'})
    ['5.2', '5.3', '5.4']
    >>> _descriptor_references('§5.2.1', {'5.2'})
    Traceback (most recent call last):
        ...
    ValueError: 条の参照を一意に読めない: §5.2.1
    >>> _descriptor_references('Sections 5.2, 5.3x', {'5.2', '5.3'})
    Traceback (most recent call last):
        ...
    ValueError: 条の参照を一意に読めない: Sections 5.2, 5.3x
    """
    line = re.sub(r"[*`]", "", line)
    prefix = re.compile(r"\bSections?\s+|§{1,2}\s*", re.I)
    refs, pos = [], 0
    while match := prefix.search(line, pos):
        group = re.match(GROUP, line[match.end():], re.I)
        end = match.end() + group.end() if group else match.end()
        if not group or re.match(r"\s*" + JOIN + r"\s*(?:" + REFERENCE_PREFIX + r")?\d", line[end:], re.I):
            raise ValueError(f"条の参照を一意に読めない: {line[match.start():end + 30].strip()}")
        refs.extend(dict.fromkeys(n.split("(", 1)[0] for n in reference_targets(group[0], known, complete=True)))
        pos = end
    return refs


def selftest_468y(checker=None) -> tuple[list[str], int]:
    """一時 LICENSES の対照。実際の草案・凍結本文・逐条は読み書きしない。"""
    from tempfile import TemporaryDirectory

    checker = checker or faces_468yz
    good = "| **2.3** | T150 |\n"
    missing = "| **2.3** | marker absent |\n"
    trial = "## 1. T150 —— §2.3 変えない\n"
    declared = ("## 1. T150 —— 採らない\n"
                "## 2. 逐条が触れる試作の結論\n| T150 | 2.3 | 採らない |\n")
    frozen = {"ACD-1.4.txt": b"\xff"}  # UTF-8 ですらない本文。版選択が名前だけを読む対照
    old_good = frozen | {"ACD-1.4.clause-reference.md": good}
    old_missing = frozen | {"ACD-1.4.clause-reference.md": missing}
    # name, files, trial text (None = 未作成), working version, expected error fragment (None = OK), pairs
    cases = [
        ("previous marker missing", old_missing, trial, "1.5", "§2.3", 1),
        ("future cannot fill missing marker", old_missing | {"ACD-1.6.clause-reference.md": good}, trial, "1.5", "§2.3", 1),
        ("older cannot fill missing previous book", frozen | {"ACD-1.0.txt": b"\xff", "ACD-1.0.clause-reference.md": good},
         trial, "1.5", "ACD-1.4.clause-reference.md", 1),
        ("previous reference", old_good, trial, "1.5", None, 1),
        ("future cannot replace valid previous", old_good | {"ACD-1.6.txt": b"\xff", "ACD-1.6.clause-reference.md": missing},
         trial, "1.5", None, 1),
        ("current draft wins", old_missing | {"ACD-1.5-CLAUSE-REFERENCE-DRAFT.md": good, "ACD-1.6.clause-reference.md": missing},
         trial, "1.5", None, 1),
        ("current draft cannot fall back", old_good | {"ACD-1.5-CLAUSE-REFERENCE-DRAFT.md": missing, "ACD-1.5.clause-reference.md": good},
         trial, "1.5", "§2.3", 1),
        ("current published name", old_missing | {"ACD-1.5.clause-reference.md": good}, trial, "1.5", None, 1),
        ("previous split books", frozen | {"ACD-1.4.clause-reference.md": "| **2.2** | other |\n", "ACD-1.4.clause-reference-2.md": good},
         trial, "1.5", None, 1),
        ("duplicate missing then marker", frozen | {"ACD-1.4.clause-reference.md": missing + good}, trial, "1.5", "複数行", 1),
        ("duplicate marker then missing", frozen | {"ACD-1.4.clause-reference.md": good + missing}, trial, "1.5", "複数行", 1),
        ("duplicate identical rows", frozen | {"ACD-1.4.clause-reference.md": good + good}, trial, "1.5", "複数行", 1),
        ("duplicate across books", old_good | {"ACD-1.4.clause-reference-2.md": good}, trial, "1.5", "複数行", 1),
        ("previous draft name", frozen | {"ACD-1.4-CLAUSE-REFERENCE-DRAFT.md": good}, trial, "1.5", None, 1),
        ("numeric version order", {"ACD-1.9.txt": b"\xff", "ACD-1.10.txt": b"\xff", "ACD-1.9.clause-reference.md": missing,
                                   "ACD-1.10.clause-reference.md": good}, trial, "1.11", None, 1),
        ("unrelated suffix is not a book", old_missing | {"ACD-1.4.clause-reference-backup.md": good}, trial, "1.5", "§2.3", 1),
        ("empty trial needs no reference", frozen, "# New trial\n", "1.5", None, 0),
        ("absent trial needs no reference", frozen, None, "1.5", None, 0),
        ("empty trial does not validate unused rows", frozen | {"ACD-1.4.clause-reference.md": good + good}, "# New trial\n", "1.5", None, 0),
        ("declared pair", old_good, declared, "1.5", None, 1),
        ("declared pair cannot use future", old_missing | {"ACD-1.6.clause-reference.md": good}, declared, "1.5", "§2.3", 1),
        ("declared pair needs previous book", frozen | {"ACD-1.0.txt": b"\xff", "ACD-1.0.clause-reference.md": good},
         declared, "1.5", "ACD-1.4.clause-reference.md", 1),
    ]
    errors = []
    for name, files, trial_text, version, expected, pairs in cases:
        with TemporaryDirectory(prefix="acd-468y-") as directory:
            root = Path(directory)
            licenses = root / "LICENSES"
            licenses.mkdir()
            for filename, content in files.items():
                (licenses / filename).write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
            draft = licenses / f"ACD-{version}-DRAFT.txt"
            draft.write_text("synthetic draft\n", encoding="utf-8")
            if trial_text is not None:
                (licenses / f"ACD-{version}-CLARITY-TRIAL.md").write_text(trial_text, encoding="utf-8")
            try:
                bad, actual_pairs, n468z, u468z = checker(root, draft, {"2.3"}, "")
                valid = not bad if expected is None else any(expected in message for message in bad)
                if not valid or actual_pairs != pairs or n468z is not None or u468z:
                    errors.append(f"468y: 対照 {name} が不一致: {bad}, pairs={actual_pairs}")
            except Exception as error:
                errors.append(f"468y: 対照 {name} が例外: {error}")
    return errors, len(cases)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.parse_args()
    errors, count = selftest_468y()
    for error in errors:
        print(error)
    print(f"468y reference self-test: {count - len(errors)}/{count} passed")
    raise SystemExit(bool(errors))
