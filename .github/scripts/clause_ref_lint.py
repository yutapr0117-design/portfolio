#!/usr/bin/env python3
"""clause_ref_lint.py — 新しく書いた行の「版を名乗らない曖昧な条番号」を出す (ADVISORY・手で回す)。

**なぜ在るか (2026-11-15・30 の依頼)**: 1.0 と 1.1 以降は §1 と §15 / §16 の条番号の中身が違う (1.0 の §15.7 は準拠法なし、
1.4 の §15.7 は無い / 1.0 の §15.3 と 1.4 の §15.3 は別の条)。2f の §1.210 は §15.7 と §15.3 を取り違えかけた
(against #221 の型)。ドシエ全体を照らすと 856 か所が出て、大半は文書全体が 1 つの版を前提にしているので Check に
できない (30 と合意して見送った)。そこで、その PR で足した行だけを見る。

**曖昧な番号**: `ACD-1.1-CHANGELIST.md` §0.5 の対応表 (make_redline.py と同じ読み方) と、いまの草案への CLAUSE-MAP で、
番号が別の番号へ動いたか消えたもの、と、その番号に別の条が入ったもの。**版の名乗り**: 同じ段落か同じ表の行に「1.0」「ACD-1.4」
「1.4 草案」「1.4 draft」などの版の語があれば名乗ったとみなす (register の行は 1 行が長く、名乗りが前の方にある)。

出すもの: file:行・番号・その番号の 1.0 の条の頭と、いまの草案の条の頭 (取り違えかを、その場で決められるように)。
exit は常に 0 (ADVISORY)。版を名に持つ文書 (`ACD-1.4-CHANGELIST.md`・`ACD-1.4-…-TRIAL.md` など、`ACD-N.M-` で始まる file) は
文書全体がその版の番号なので読まない。冒頭 40 行で "Clause numbers are those of …" / 「条番号は ACD-N.M」と文書全体の版を
宣言している文書 (QUESTIONS-FOR-COUNSEL・objection-map など) も読まない。読むのは 1.0 のドシエ (`ACD-1.0.*.md`) と入口の文書 (REVIEWERS など)。

使い方:
    python3 .github/scripts/clause_ref_lint.py                     # origin/main からの差分で足した行
    python3 .github/scripts/clause_ref_lint.py --since HEAD~3      # 比べる元を変える
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_redline import map_from_10, parts  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
VER = re.compile(r"(?<![\w.§-])(?:(?:ACD-|version\s+)\d+\.\d+|1\.\d+)(?![\dA-Za-z]|\.\d)", re.I)
NUMBER = r"\d+\.\d+(?:\([a-z]\))?(?![\dA-Za-z]|\.\d)"
REFERENCES = re.compile(rf"(?:§{{1,2}}|\bSections?)\s*{NUMBER}"
                        rf"(?:\s*(?:[,、/・&–—~〜-]|\b(?:and|or|to)\b)\s*(?:§{{1,2}}\s*)?"
                        rf"{NUMBER}(?!\s*(?:草案|draft\b)))*", re.I)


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


def declares_version(text: str) -> bool:
    """条番号を版名と取り違えない。番号の列・範囲はまとめて照合から外す。

    >>> declares_version('See §1.3 and §15.3.')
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
    return bool(VER.search(REFERENCES.sub(" ", text)))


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


def block(lines: list[str], i: int) -> str:
    """表の行ならその行、そうでなければ空行で区切った段落。"""
    if lines[i].startswith("|"):
        return lines[i]
    a = i
    while a > 0 and lines[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(lines) and lines[b + 1].strip():
        b += 1
    return "\n".join(lines[a:b + 1])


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
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    since = argv[argv.index("--since") + 1] if "--since" in argv else "origin/main"
    h10 = heads((ROOT / "LICENSES" / "ACD-1.0.txt").read_text(encoding="utf-8"))
    drafts = [p for p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
              if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    hd = heads(drafts[0].read_text(encoding="utf-8")) if drafts else {}
    dv = drafts[0].name.split("-")[1] if drafts else "?"
    amb = ambiguous(dv if drafts else None)
    hits = 0
    cache: dict[str, list[str]] = {}
    for f, ln in added_lines(since):
        lines = cache.setdefault(f, (ROOT / f).read_text(encoding="utf-8").split("\n"))
        # 冒頭で文書全体の版を宣言している文書は、その版の番号で書かれている (QUESTIONS-FOR-COUNSEL は ACD-1.3、
        #   objection-map は ACD-1.0・30 の提案 2026-11-15)。版を名に持つ文書と同じく読まない
        if declares_document_version(lines):
            continue
        line = lines[ln - 1]
        found = references(line, amb)
        if not found or declares_version(block(lines, ln - 1)):
            continue
        for k in found:
            hits += 1
            print(f"{f}:{ln}  §{k} (同じ段落・表の行に版の名乗りが無い)")
            print(f"    1.0 §{k}: {h10.get(k, '(1.0 に無い)')}")
            print(f"    {dv} §{k}: {hd.get(k, f'({dv} に無い)')}")
    print(f"ADVISORY: {since} から足した行で、版を名乗らない曖昧な条番号 {hits} 件 (曖昧な番号 {len(amb)} 個: "
          f"{', '.join(sorted(amb, key=lambda x: tuple(map(int, x.split('.')))))})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
