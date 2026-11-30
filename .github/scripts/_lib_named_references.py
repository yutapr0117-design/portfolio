"""Check 471(d): 名指した内部文書と、その節・相対リンクの対応。"""
from pathlib import Path
import re
import tempfile
from urllib.parse import unquote, urlsplit


_NAMED = re.compile(
    r"`([A-Za-z0-9._\-]+\.md)`(?:\]\(([^)]*)\))?\s*(の)?\s*§\s*"
    r"([0-9]+(?:\.[0-9]+)*[a-z]{0,2}|[A-Z](?:\.[0-9]+)*)")
_DESTINATION = re.compile(r'''\s*(?:<([^<>\n]*)>|([^\s<>()]+))(?:\s+(?:"[^"\n]*"|'[^'\n]*'))?\s*''')


def named_section_problems(line: str, source: Path, licenses: Path,
                           headings: dict[str, set[str]], clauses: set[str]) -> list[str]:
    """既知の内部名/短縮名と ACD-* 名を扱う。対象外文書の意味は推測しない。"""
    problems = []
    for match in _NAMED.finditer(line):
        target, href, possessive, section = match.groups()
        if target not in headings and "ACD-1.0." + target in headings:
            target = "ACD-1.0." + target
        if target not in headings:
            if target.startswith("ACD-"):
                problems.append(f"`{target}` が実在しないため §{section} の名指し先を解決できない")
            continue  # HANDOFF 等の repo 外文書・規範層・説明例は従来の射程外。
        path = licenses / target
        if not path.is_file():
            path = licenses / "rounds" / target
        if href is not None:
            # 単純な destination と任意の引用符 title だけを読む。未対応の Markdown は
            # 勝手なファイル名として解決せず、従来の名指し先/節の照合だけを行う。
            destination = _DESTINATION.fullmatch(href)
            if destination:
                value = destination.group(1) if destination.group(1) is not None else destination.group(2)
                try:
                    link = urlsplit(value)
                except ValueError:
                    problems.append(f"`{target}` のリンク先 `{href}` の形式を解析できない")
                    continue
                if not link.scheme and not link.netloc and not link.path.startswith("/"):
                    linked = (source.parent / (unquote(link.path) or source.name)).resolve()
                    if linked != path.resolve():
                        problems.append(f"`{target}` の名指し先と相対リンク先 `{href}` が違う (別の文書の節で代用しない)")
                        continue
        # 逐条リファレンスは条を**表の行**で持つので、凍結本文の条番号はそこで解決する。
        # ただし名指した表が無い場合まで、条番号の存在だけで解決させてはいけない。
        if target == "ACD-1.0.clause-reference.md" and section in clauses:
            continue
        # 「`review-responses-clauses.md` の §4 の問答」のように、**条を論じる文書の中の
        # ライセンス条番号**を指す書き方がある（文書の節番号ではない）。**「の」でつないだ形に
        # 限り**、条番号であって名指しした文書の本文にその条番号が現れるなら条への言及として解決する。
        # **「の」を条件にしない初版は、`submission-reference.md` §9 のような誤りを素通しした** ——
        # 同文書の節 1〜5 はライセンスの節番号と同じ数字で、本文に `§9` も現れるため（2026-09-28 実測）。
        if possessive and section in clauses and "§" + section in path.read_text(encoding="utf-8"):
            continue
        if section not in headings[target]:
            problems.append(f"`{target}` §{section} が実在しない")
    return problems


def named_reference_examples() -> tuple[int, list[str]]:
    """既存資料に触れず、内部名・短縮名・対象外名・リンクの実体を照らす。"""
    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-named-reference-") as td:
        root = Path(td)
        licenses = root / "LICENSES"
        licenses.mkdir()
        source = licenses / "REVIEWERS.md"
        source.write_text("# Fixture reviewer entry\n", encoding="utf-8")
        target = licenses / "ACD-1.0.target.md"
        target.write_text("## 1.70 Target\n\nA discussion of §8.4.\n", encoding="utf-8")
        other = licenses / "ACD-1.0.other.md"
        other.write_text("## 1.80 Other target\n", encoding="utf-8")
        clause = licenses / "ACD-1.0.clause-reference.md"
        clause.write_text("| Clause | Meaning |\n| :-- | :-- |\n| 8.4 | Fixture |\n", encoding="utf-8")
        headings = {target.name: {"1.70"}, other.name: {"1.80"}, clause.name: set()}
        cases = (
            ("full-name", "`ACD-1.0.target.md` §1.70", source, False),
            ("short-name", "`target.md` §1.70", source, False),
            ("absent-section", "`target.md` §1.9999", source, True),
            ("absent-internal-name", "`ACD-1.0.absent.md` §1.70", source, True),
            ("absent-internal-name-and-section", "`ACD-1.0.absent.md` §1.9999", source, True),
            ("outside-repository", "`HANDOFF.md` §0.3", source, False),
            ("outside-dossier", "`file-size-budget.md` §2", source, False),
            ("notation-example", "`file.md` §N", source, False),
            ("relative-link", "[`ACD-1.0.target.md`](ACD-1.0.target.md) §1.70", source, False),
            ("short-name-link", "[`target.md`](ACD-1.0.target.md) §1.70", source, False),
            ("wrong-linked-file", "[`target.md`](ACD-1.0.other.md) §1.70", source, True),
            ("same-number-in-wrong-file", "[`target.md`](ACD-1.0.other.md) §1.70", source, True),
            ("dot-relative-link", "[`target.md`](./ACD-1.0.target.md) §1.70", source, False),
            ("wrong-directory", "[`target.md`](../ACD-1.0.target.md) §1.70", source, True),
            ("mirror-relative-link", "[`target.md`](../../../LICENSES/ACD-1.0.target.md) §1.70",
             root / "docs/files/LICENSES/REVIEWERS.md.md", False),
            ("fragment-keeps-file", "[`target.md`](ACD-1.0.target.md#170-target) §1.70", source, False),
            ("external-url-keeps-prior-scope", "[`target.md`](https://example.invalid/target.md) §1.70", source, False),
            ("host-root-url-keeps-prior-scope", "[`target.md`](/owner/repo/blob/main/LICENSES/ACD-1.0.target.md) §1.70", source, False),
            ("double-quoted-title", '[`target.md`](ACD-1.0.target.md "Title") §1.70', source, False),
            ("single-quoted-title", "[`target.md`](ACD-1.0.target.md 'Title') §1.70", source, False),
            ("angle-destination", "[`target.md`](<ACD-1.0.target.md>) §1.70", source, False),
            ("angle-and-title", '[`target.md`](<ACD-1.0.target.md> "Title") §1.70', source, False),
            ("wrong-file-with-title", '[`target.md`](ACD-1.0.other.md "Title") §1.70', source, True),
            ("wrong-angle-destination", "[`target.md`](<ACD-1.0.other.md>) §1.70", source, True),
            ("invalid-network-destination", "[`target.md`](//[broken) §1.70", source, True),
            ("clause-table", "`ACD-1.0.clause-reference.md` §8.4", source, False),
            ("possessive-clause", "`target.md` の §8.4", source, False),
            ("named-section-not-clause", "`target.md` §8.4", source, True),
        )
        for label, text, origin, expected in cases:
            selected = {**headings, other.name: {"1.70"}} if label == "same-number-in-wrong-file" else headings
            if bool(named_section_problems(text, origin, licenses, selected, {"8.4"})) != expected:
                errors.append(label)
        clause.unlink()
        selected = {name: value for name, value in headings.items() if name != clause.name}
        if not named_section_problems("`ACD-1.0.clause-reference.md` §8.4", source, licenses, selected, {"8.4"}):
            errors.append("missing-clause-table")
    return len(cases) + 1, errors
