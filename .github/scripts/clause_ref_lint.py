#!/usr/bin/env python3
"""clause_ref_lint.py — 新しく書いた行の「版を名乗らない曖昧な条番号」を出す (ADVISORY・手で回す)。

**なぜ在るか (2026-11-15・30 の依頼)**: 1.0 と 1.1 以降は §1 と §15 / §16 の条番号の中身が違う (1.0 の §15.7 は準拠法なし、
1.4 の §15.7 は無い / 1.0 の §15.3 と 1.4 の §15.3 は別の条)。2f の §1.210 は §15.7 と §15.3 を取り違えかけた
(against #221 の型)。ドシエ全体を照らすと 856 か所が出て、大半は文書全体が 1 つの版を前提にしているので Check に
できない (30 と合意して見送った)。そこで、その PR で足した行だけを見る。

**曖昧な番号**: `ACD-1.1-CHANGELIST.md` §0.5 の対応表 (make_redline.py と同じ読み方) と、いまの草案への CLAUSE-MAP で、
番号が別の番号へ動いたか消えたもの、と、その番号に別の条が入ったもの。**版の名乗り**: 同じ段落か同じ表の行に「1.0」「ACD-1.4」
「1.4 草案」「1.4 draft」などの ACD の版の語があれば名乗ったとみなす。他のライセンスが明示的に所有する版は借りない。
他版へ直接続く条番号列はそのライセンスの参照として除くが、比較の後で ACD へ主語が移った参照は読む。

出すもの: file:行・番号・その番号の 1.0 の条の頭と、いまの草案の条の頭 (取り違えかを、その場で決められるように)。
通常の走査で検出した候補は exit 0 (ADVISORY)。対象の草案が一意に定まらない場合は非0で停止する。--self-test-version-owner は回帰があれば 1。版を名に持つ文書 (`ACD-1.4-CHANGELIST.md`・`ACD-1.4-…-TRIAL.md` など、`ACD-N.M-` で始まる file) は
文書全体がその版の番号なので読まない。冒頭 40 行で "Clause numbers are those of …" / 「条番号は ACD-N.M」と文書全体の版を
宣言している文書 (QUESTIONS-FOR-COUNSEL・objection-map など) も読まない。読むのは 1.0 のドシエ (`ACD-1.0.*.md`) と入口の文書 (REVIEWERS など)。

使い方:
    python3 .github/scripts/clause_ref_lint.py                     # origin/main からの差分で足した行
    python3 .github/scripts/clause_ref_lint.py --since HEAD~3      # 比べる元を変える
    python3 .github/scripts/clause_ref_lint.py --self-test-version-owner  # 版の所有者を実 main で対照
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_redline import map_from_10, parts  # noqa: E402
from renumber_refs import FILE_BEFORE, OTHER  # noqa: E402 — 別文書名の既存の語彙を共有する
from measure_quote_drift import _current_draft_version  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
VER = re.compile(r"(?<![\w.§-])(?:(?:ACD-|version\s+)\d+\.\d+|1\.\d+)(?![\dA-Za-z]|\.\d)", re.I)
NUMBER = r"\d+\.\d+(?:\([a-z]\))?(?![\dA-Za-z]|\.\d)"
REFERENCES = re.compile(rf"(?:§{{1,2}}|\bSections?)\s*{NUMBER}"
                        rf"(?:\s*(?:[,、/・&–—~〜-]\s*(?:(?:and|or)\s+)?|\b(?:and|or|to|through)\b)\s*(?:§{{1,2}}\s*)?"
                        rf"{NUMBER}(?!\s*(?:草案|draft\b)))*", re.I)


def without_clause_numbers(text: str) -> str:
    """版と同じ形の条番号列を空白で置き換える（checks_license_submission が版の名乗りを探す前に使う・#5252）。

    >>> without_clause_numbers('Sections 1.2 and 1.3 of ACD-1.4').split()
    ['of', 'ACD-1.4']
    """
    return REFERENCES.sub(" ", text)


def ambiguous(draft_version: str | None) -> set[str]:
    m = map_from_10()
    amb = {k for k, v in m.items() if v != k}
    amb |= {v for k, v in m.items() if v and v != k}
    if draft_version:
        for path in (ROOT / "LICENSES").glob(f"CLAUSE-MAP-*-{draft_version}.tsv"):
            for line in path.read_text(encoding="utf-8").splitlines():
                cells = line.split("\t")
                if len(cells) < 2 or cells[0].startswith("#"):
                    continue
                old = re.fullmatch(r"\d+\.\d+", cells[0])
                targets = set(re.findall(r"\d+\.\d+", cells[1]))
                if old and targets != {old.group(0)}:
                    amb.add(old.group(0))
                    amb.update(targets)
                elif cells[0] in ("—", "-"):
                    amb.update(targets)
    return amb


def other_name(name: str, acronym: bool = True) -> bool:
    """既存の名前パターンに付いた任意の文脈を、名前の一部にはしない。"""
    for end in range(1, len(name) + 1):
        if OTHER.fullmatch(name[:end]):
            return bool(re.fullmatch(r"(?:[-+][A-Za-z0-9.]+)*", name[end:]))
    return acronym and bool(re.fullmatch(r"[A-Z]{2,}[A-Z0-9.+/-]*", name))


def foreign_version_spans(text: str) -> list[tuple[int, int]]:
    """版 token の直前の所有者を読む。他の文書名を段落全体へ持ち越さない。"""
    spans, previous = [], None
    for match in VER.finditer(text):
        if match[0].lower().startswith("acd-"):
            previous = None
            continue
        before = text[:match.start()].replace("**", "").replace(chr(96), "")
        before = re.sub(r"\b(?:version|v\.?)\s*$", "", before, flags=re.I).rstrip()
        owner_text = re.sub(r"\s+licen[cs]e\s*$", "", before, flags=re.I)
        owner = re.search(r"([A-Za-z][A-Za-z0-9.+/-]*)\s*$", owner_text)
        name = owner[1] if owner else ""
        if name.upper() == "ACD":
            previous = None
            continue
        # OTHER は § の直前の短い文脈も許す。その検索範囲を借りず、直前の名前一語だけを照合する。
        # 正式名は License/Licence で終わる名前として読み、UCL 一件だけの文字列例外にしない。
        named = bool(name and other_name(name))
        named |= bool(re.search(r"\b(?:[A-Z][A-Za-z0-9-]*\s+)+Licen[cs]e\s*$", before))
        linked = previous is not None and re.fullmatch(r"\s*(?:[,/&]|and|or|to|〜|–|-)\s*", text[previous:match.start()], re.I)
        if named or linked:
            spans.append(match.span())
            previous = match.end()
        else:
            previous = None
    return spans


def foreign_reference(text: str, position: int) -> bool:
    """他版による免除を外しても、直接に他文書を指す参照を ACD の候補へ混ぜない。"""
    spans = foreign_version_spans(text)
    if not spans:
        return False
    before = text[:position]
    if FILE_BEFORE.search(before):
        return True
    before = re.sub(r"(?:\([^()\n]*\)|（[^（）\n]*）)\s*$", "", before).rstrip()
    owner = re.search(r"([A-Za-z][A-Za-z0-9.+/-]*)\s*$", before)
    if owner and owner[1] != "ACD" and other_name(owner[1], acronym=False):
        return True
    for _, end in spans:
        attached = re.match(r"\s*(?:\|\s*|['’]s\s*|の\s*)?(" + REFERENCES.pattern + ")", text[end:], re.I)
        if attached and end + attached.start(1) <= position < end + attached.end(1):
            return True
    return False


def declares_version(text: str) -> bool:
    """条番号を版名と取り違えない。番号の列・範囲はまとめて照合から外す。

    >>> declares_version('Sections 1.2 through 1.6')
    False
    >>> declares_version('Sections 1.2 through 1.6 of ACD-1.4')
    True
    >>> declares_version('See §1.3 and §15.3.')
    False
    >>> declares_version('Sections 2.5(d), 1.2, and 1.3')
    False
    >>> declares_version('See § 1.3, 1.4 and 1.6.')
    False
    >>> declares_version('See Section 1.3 and §15.3.')
    False
    >>> declares_version('ACD-1.4.txt: see §1.3.')
    True
    >>> declares_version('1.4 草案の §1.3')
    True
    >>> declares_version('See §1.3, 1.4 draft uses another number.')
    True
    >>> declares_version('See §1.3.1 and document 11.4.')
    False
    """
    text = REFERENCES.sub(" ", text)
    foreign = foreign_version_spans(text)
    return any(match.span() not in foreign for match in VER.finditer(text))


def references(text: str, amb: set[str]) -> list[str]:
    """§ と Section の列・範囲から、曖昧な番号を1行につき各1件読む。

    >>> references('§1.3. §15.3. §1.30 §15.3.1 §1.3a', {'1.3', '15.3'})
    ['1.3', '15.3']
    >>> references('Section 1.3 applies.', {'1.3'})
    ['1.3']
    >>> references('Sections 1.2 and 1.3 apply.', {'1.3'})
    ['1.3']
    >>> references('Sections 1.2 to 1.6 apply.', {'1.3', '1.4'})
    ['1.3', '1.4']
    >>> references('§§1.2・1.3・1.6 apply.', {'1.3', '1.6'})
    ['1.3', '1.6']
    >>> references('§1.2〜1.6 apply.', {'1.3', '1.4'})
    ['1.3', '1.4']
    >>> references('section 1.3(a) and section 15.3 apply.', {'1.3', '15.3'})
    ['1.3', '15.3']
    >>> references('Section 1.30 / Section 1.3.1 / Section 1.3a', {'1.3'})
    []
    >>> references('Version 1.3. The ratio is 15.3.', {'1.3', '15.3'})
    []
    """
    from moved_clauses import referenced_clauses
    normalized = re.sub(r"\bsections?\b", "Sections", text, flags=re.I)
    normalized = re.sub(r"§+", "Sections ", normalized)
    normalized = re.sub(r"[、・/]", ", ", normalized).replace("&", " and ")
    normalized = re.sub(r"[~〜～]", " to ", normalized)
    return sorted(referenced_clauses(normalized, amb), key=lambda x: tuple(map(int, x.split('.'))))


def heads(ver_text: str) -> dict[str, str]:
    return {k: " ".join(v.split()[:12]) for k, v in parts(ver_text).items() if re.fullmatch(r"\d+\.\d+", k)}


def added_lines(since: str) -> list[tuple[str, int]]:
    out = subprocess.run(["git", "-c", "core.quotepath=off", "diff", "-U0", "--no-color", since, "--", "LICENSES/*.md"],
                         cwd=ROOT, text=True, capture_output=True, check=True).stdout
    res, f, ln = [], None, 0
    for line in out.split("\n"):
        if line.startswith("+++ "):
            f = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            ln = int(re.search(r"\+(\d+)", line).group(1))
        elif line.startswith("+") and f and "/rounds/" not in f and not re.search(r"/ACD-\d+\.\d+-", f):
            res.append((f, ln))
            ln += 1
        elif not line.startswith("-"):
            ln += 1
    return res


def block_context(lines: list[str], i: int) -> tuple[str, int]:
    """表の行か段落と、その中の対象行の開始位置。"""
    if lines[i].startswith("|"):
        return lines[i], 0
    a = i
    while a > 0 and lines[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(lines) and lines[b + 1].strip():
        b += 1
    return "\n".join(lines[a:b + 1]), sum(len(line) + 1 for line in lines[a:i])


def block(lines: list[str], i: int) -> str:
    return block_context(lines, i)[0]


def version_owner_selftest() -> int:
    """同じ main に追加行を渡し、所有者と版の組を入れ替えて比較する。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    cases = (
        ("unversioned", "ACD の §15.6 を読む。", 1),
        ("foreign after reference", "ACD の §15.6 は MPL 1.1 と比較する。", 1),
        ("formal foreign name", "Upstream Compatibility License 1.0 と ACD の §15.6 を比較する。", 1),
        ("foreign version marker", "MPL version 1.1 と ACD の §15.6 を比較する。", 1),
        ("foreign short marker", "MPL v. 1.1 と ACD の §15.6 を比較する。", 1),
        ("foreign named licence", "MPL licence version 1.1 と ACD の §15.6 を比較する。", 1),
        ("two foreign versions", "MPL 1.1 / 1.0 と ACD の §15.6 を比較する。", 1),
        ("draft in foreign list", "MPL 1.1 / 1.4 草案と ACD の §15.6 を比較する。", 1),
        ("explicit ACD after foreign", "MPL 1.1 と ACD-1.4 §15.6 を比較する。", 0),
        ("explicit ACD before foreign", "ACD 1.4 §15.6 を MPL 1.1 と比較する。", 0),
        ("explicit ACD named licence", "ACD License version 1.4 §15.6 を MPL 1.1 と比較する。", 0),
        ("standalone draft", "1.4 草案の §15.6 を読む。", 0),
        ("standalone version", "version 1.4 の §15.6 を読む。", 0),
        ("standalone bare", "1.4 の §15.6 を読む。", 0),
        ("new sentence", "MPL 1.1 との比較。1.4 草案の §15.6 を読む。", 0),
        ("ACD acronym boundary", "MPL 1.1 と ACD の §15.6 を比較する。", 1),
        ("foreign only", "MPL 1.1 §15.6 を読む。", 0),
        ("foreign list", "MPL 1.1 §15.6 / §15.7 を読む。", 0),
        ("foreign table", "| 否決 | Accountable Resolver License 1.0 | §15.6 の制限 |", 0),
        ("foreign then ACD", "MPL 1.1 §15.6 と ACD の §15.6 を比較する。", 1),
        ("annotated foreign identifier", "NOSA 1.3 と CERN-OHL-2（2021 承認）§15.6 を読む。", 0),
        ("other document", "MGB 1.0 の記録は " + chr(96) + "board-decisions.md" + chr(96) + " §15.6 を読む。", 0),
        ("contrast is not ownership", "MPL と違い ACD の §15.6 を読む。", 1),
        ("wrapped foreign", "MPL 1.1\n§15.6 を読む。", 0),
        ("clause number", "§1.3 and §15.6 を読む。", 2),
        ("date", "2026-01-01 に ACD の §15.6 を読む。", 1),
    )
    source, bad = ROOT, []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        for original in (source / "LICENSES").glob("ACD-*.txt"):
            if original.name == "ACD-1.0.txt" or ("-DRAFT.txt" in original.name and
                    "HAS BEEN FROZEN" not in original.read_text(encoding="utf-8").split("\n", 1)[0]):
                (root / "LICENSES" / original.name).write_bytes(original.read_bytes())
        for label, sentence, wanted in cases:
            path = root / "LICENSES/probe.md"
            path.write_text(sentence + "\n", encoding="utf-8")
            points = [("LICENSES/probe.md", i + 1) for i, line in enumerate(sentence.splitlines()) if "§" in line]
            output = io.StringIO()
            with (patch.dict(globals(), ROOT=root, added_lines=lambda _since: points),
                  contextlib.redirect_stdout(output)):
                code = main(["--since", "HEAD"])
            if code != 0 or f"曖昧な条番号 {wanted} 件" not in output.getvalue():
                bad.append((label, output.getvalue()))
    print(f"version-owner self-test: {len(cases) - len(bad)} passed" + (f"; failures: {bad}" if bad else ""))
    return 1 if bad else 0


def declares_document_version(lines: list[str]) -> bool:
    """冒頭の完全な肯定の宣言だけを読む。空欄・否定・コード例は文書全体の版にならない。"""
    text = re.sub(r"<!--.*?-->", "", "\n".join(lines[:40]), flags=re.S)
    kept, fence = [], None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(fence[1]) + r",}\s*", line):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = (opening[1][0], len(opening[1]))
            kept.append("")
            continue
        kept.append("" if line.startswith(("    ", "\t")) else line)
    text = "\n".join(kept)
    # 文の見本を引用符や inline code に置いても、その文書の宣言へ昇格させない。
    quoted = r"`[^`\n]*`|\"[^\"]*\"|“[^”]*”|「[^」]*」|'[^'\n]*'"
    text = re.sub(quoted, lambda m: "" if re.search(r"Clause numbers|条番号", m[0], re.I) else m[0], text)
    text = re.sub(r"(?m)^[ \t]*(?:>[ \t]*)+", "", text).replace("**", "").replace("`", "")
    version = r"(?:ACD-|version\s+)?\d+\.\d+(?:-DRAFT)?(?:\.txt)?(?:\s*(?:draft|草案))?(?![\dA-Za-z]|\.\d)"
    english = re.compile(r"(?:^|[.!?]\s+)Clause numbers are those of\s+" + version + r"(?=\s*(?:$|[,.(;]))", re.I)
    japanese = re.compile(r"条番号は\s*" + version + r"\s*(?:のもの(?:です|である)?|による|に従う|の番号として読む)(?=$|[。．,、（(;；])")
    return any(english.search(p) or japanese.search(p) for p in
               (" ".join(part.split()) for part in re.split(r"\n\s*\n", text)))


def declaration_selftest() -> int:
    """実 main の文書全体の免除を、一時 corpus の追加行に対して確かめる。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    cases = (("complete English", "Clause numbers are those of ACD-1.4.", 0),
             ("existing style", "**Which text.** Clause numbers are those of **ACD-1.4** (`ACD-1.4.txt`, fixed on 2026-11-23).", 0),
             ("wrapped English", "Clause numbers are those of\nACD-1.4.", 0),
             ("Japanese", "条番号は ACD-1.4 のもの。", 0),
             ("Japanese current note", "版を名乗らない条番号は 1.4 の番号として読む。", 0),
             ("missing version", "Clause numbers are those of the version to be chosen.", 1),
             ("unfinished", "Clause numbers are those of", 1),
             ("negated", "It is not true that Clause numbers are those of ACD-1.4.", 1),
             ("quoted example", 'The example says "Clause numbers are those of ACD-1.4."', 1),
             ("code", "```text\nClause numbers are those of ACD-1.4.\n```", 1),
             ("comment", "<!-- Clause numbers are those of ACD-1.4. -->", 1),
             ("Japanese denial", "条番号は ACD-1.4 のものではない。", 1),
             ("different numbering", "条番号は 1.4 と違う。", 1),
             ("ordinary prose", "Ordinary introductory text.", 1),
             ("outside opening", "\n" * 40 + "Clause numbers are those of ACD-1.4.", 1))
    source = ROOT
    bad = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        draft = next(p for p in sorted((source / "LICENSES").glob("ACD-*-DRAFT.txt"))
                     if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0])
        for original in (source / "LICENSES" / "ACD-1.0.txt", draft):
            (root / "LICENSES" / original.name).write_bytes(original.read_bytes())
        for label, intro, wanted in cases:
            text = intro + "\n\nSee §15.3.\n"
            (root / "LICENSES" / "probe.md").write_text(text, encoding="utf-8")
            output = io.StringIO()
            with (patch.dict(globals(), ROOT=root, added_lines=lambda _since: [("LICENSES/probe.md", len(text.splitlines()))]),
                  contextlib.redirect_stdout(output)):
                code = main(["--since", "HEAD"])
            if code != 0 or f"曖昧な条番号 {wanted} 件" not in output.getvalue():
                bad.append(label)
    for name in ("QUESTIONS-FOR-COUNSEL.md", "ACD-1.0.objection-map.md", "ACD-1.0.review-responses-boilerplate.md"):
        if not declares_document_version((source / "LICENSES" / name).read_text(encoding="utf-8").splitlines()):
            bad.append(name)
    print(f"declaration self-test: {len(cases) + 3 - len(bad)} passed" + (f"; failures: {bad}" if bad else ""))
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    if argv == ["--reference-self-test"]:
        import doctest
        tested = doctest.testmod()
        print(f"reference-self-test: {tested.attempted - tested.failed} passed, {tested.failed} failed")
        return 1 if tested.failed else 0
    if argv == ["--self-test-declaration"]:
        return declaration_selftest()
    if argv == ["--self-test-version-owner"]:
        return version_owner_selftest()
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    since = argv[argv.index("--since") + 1] if "--since" in argv else "origin/main"
    dv = _current_draft_version(ROOT / "LICENSES")
    h10 = heads((ROOT / "LICENSES" / "ACD-1.0.txt").read_text(encoding="utf-8"))
    hd = heads((ROOT / "LICENSES" / f"ACD-{dv}-DRAFT.txt").read_text(encoding="utf-8"))
    amb = ambiguous(dv)
    hits = 0
    cache: dict[str, list[str]] = {}
    for f, ln in added_lines(since):
        lines = cache.setdefault(f, (ROOT / f).read_text(encoding="utf-8").split("\n"))
        # 冒頭で文書全体の版を宣言している文書は、その版の番号で書かれている (QUESTIONS-FOR-COUNSEL は ACD-1.3、
        #   objection-map は ACD-1.0・30 の提案 2026-11-15)。版を名に持つ文書と同じく読まない
        if declares_document_version(lines):
            continue
        line = lines[ln - 1]
        context, offset = block_context(lines, ln - 1)
        found = references(line, amb)
        if not found or declares_version(context):
            continue
        for k in found:
            # 5847 の列・範囲の読み (references) と 6064 の他版の所有者の除外 (foreign_reference) を合わせる:
            #   番号の字面ごとに、その参照の先頭 (§ / Section。間に番号と区切りしか無いもの) の位置で他版の所有を判定し、
            #   他版に属さない字面が 1 つでも在れば 1 行につき 1 件と数える。範囲の展開で字面に無い番号は最初の参照の先頭で判定する
            _marks = [x.start() for x in re.finditer(r"§+|\bsections?\b", line, re.I)]
            _positions = []
            for _m in re.finditer(r"(?<![\d.])" + re.escape(k) + r"(?![\d.])", line):
                _lead = [p for p in _marks if p < _m.start() and re.fullmatch(r"(?:§+|sections?)[\s\d.,、・/&~〜～()]*(?:(?:and|to)[\s\d.,、・/&()]*)*", line[p:_m.start()], re.I)]
                _positions.append(_lead[-1] if _lead else _m.start())
            if not _positions:
                _positions = [_marks[0] if _marks else 0]
            if all(foreign_reference(context, offset + _pos) for _pos in _positions):
                continue
            hits += 1
            print(f"{f}:{ln}  §{k} (同じ段落・表の行に版の名乗りが無い)")
            print(f"    1.0 §{k}: {h10.get(k, '(1.0 に無い)')}")
            print(f"    {dv} §{k}: {hd.get(k, f'({dv} に無い)')}")
    print(f"ADVISORY: {since} から足した行で、版を名乗らない曖昧な条番号 {hits} 件 (曖昧な番号 {len(amb)} 個: "
          f"{', '.join(sorted(amb, key=lambda x: tuple(map(int, x.split('.')))))})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
