"""反映の範囲・コード例・欄と参照先を照らす一時入力の対照と、届いていない節の数え。Check 501 が実行する。"""
import re
from pathlib import Path

from _lib_dossier import (
    _REFLECT_LINE, AGAINST_FILES, BACKFILL_PENDING, ERRATA_FILES, REFLECT_FROM,
    _mask_reflection_fences, _reflection_body, backfill_table_misses, reflect_field_misses,
    section_heading_duplicates,
)

# 節の番号が載っていても「届いた」と数えない冊: 読みの冊そのもの・読了の記録・反映の表・取得の記録
_NOT_A_DESTINATION = re.compile(r"review-readings|^READ-THREADS|^SMALL-THREAD|^REFLECTION-BACKFILL|^AS-OF")


def reflection_undelivered(licenses_dir: Path) -> tuple[int, list[str]]:
    """反映の欄が行き先を名指すのに、読みの冊の外のどの冊も「§1.N」を引いていない節 (Check 501 の ADVISORY)。

    Check 501 は §1.242 以降の欄を語彙と番号の実在だけで見る。「B1 へ（… が受ける）」と書いたまま誰も運ばなくても緑で、
    提出のゲート 6c の「読んだ節がすべて反映されている」を満たしたことになっていた。古い節の表 (501b) は行き先が節を引くことを見る。
    **緩い下限である**: 名指した行き先でなくても、どこか 1 冊が引けば届いたと数える。番号が在ることは、論点が運ばれたことを示さない。
    「なし（理由）」と「未定」の欄は数えない (未定は 501 の ADVISORY が数える)。返り値: (照らした節の数, 届いていない節)。
    """
    cited: set[int] = set()
    sections: list[tuple[int, str]] = []
    for p in sorted(licenses_dir.glob("*.md")):
        text = _mask_reflection_fences(p.read_text(encoding="utf-8"))
        if not _NOT_A_DESTINATION.search(p.name):
            cited.update(int(n) for n in re.findall(r"§1\.(\d+)(?!\d)", text))
        for h in re.finditer(r"^## 1\.(\d+)\b", text, re.M):
            field = _REFLECT_LINE.findall(_reflection_body(text, h)) if int(h.group(1)) >= REFLECT_FROM else []
            if field and not field[0].strip().startswith(("なし", "未定")):
                sections.append((int(h.group(1)), p.name))
    return len(sections), [f"§1.{n} ({name})" for n, name in sorted(sections) if n not in cited]


def reflection_undelivered_selftest() -> list[str]:
    """届いた節・届いていない節・読みの冊だけが引く節・コード例だけが引く節・「なし」の節を、一時 LICENSES で分ける。"""
    from tempfile import TemporaryDirectory

    with TemporaryDirectory(prefix="acd-reflection-undelivered-") as directory:
        lic = Path(directory)
        heads = {900: "B1（届いた）", 901: "B1 へ（受ける）", 902: "against #1", 903: "B2", 904: "なし（理由）"}
        (lic / "ACD-1.0.review-readings-9.md").write_text(
            "".join(f"## 1.{n} 節\n§1.902 を読みの冊が引く\n**反映**: {v}\n\n" for n, v in heads.items()), encoding="utf-8")
        (lic / "ACD-OSI-BOTTLENECKS.md").write_text("## B1\n§1.900 の材料。§1.9010 は別の番号。\n```\n§1.903 はコード例\n```\n", encoding="utf-8")
        actual = reflection_undelivered(lic)
    expected = (4, [f"§1.{n} (ACD-1.0.review-readings-9.md)" for n in (901, 902, 903)])
    return [] if actual == expected else [f"届いていない節の対照: {actual} != {expected}"]


def reflection_scope_selftest(older=None, newer=None, duplicates=None) -> tuple[list[str], int]:
    """反映の欄を同じ節から読み、旧節の欄も空・未定を見逃さない対照。一時 LICENSES のみ。"""
    from tempfile import TemporaryDirectory

    older = older or backfill_table_misses
    newer = newer or reflect_field_misses
    duplicates = duplicates or section_heading_duplicates
    field = "**反映**: なし（fixture reason）\n"
    table = "| 節 | 反映 | 確かめ方 |\n| --- | --- | --- |\n| 1.70 | なし（fixture reason） | manual |\n"
    # name, section number, text after heading, optional backfill, (error, missing, pending)
    cases = [
        ("older own field", 70, field, "", (False, False, False)),
        ("older missing", 70, "unreflected\n", "", (False, True, False)),
        ("older sibling field", 70, "## Appendix\n" + field, "", (False, True, False)),
        ("older parent field", 70, "# Appendix\n" + field, "", (False, True, False)),
        ("older indented sibling", 70, "   ## Appendix\n" + field, "", (False, True, False)),
        ("older child field", 70, "### Detail\n" + field, "", (False, False, False)),
        ("older next numbered section", 70, "## 1.71 Next\n" + field, "", (False, True, False)),
        ("table with unrelated appendix", 70, "## Appendix\n" + field, table, (False, False, False)),
        ("newer own field", 242, field, "", (False, False, False)),
        ("newer sibling field", 242, "## Appendix\n" + field, "", (True, False, False)),
        ("newer parent field", 242, "# Appendix\n" + field, "", (True, False, False)),
        ("newer child field", 242, "### Detail\n" + field, "", (False, False, False)),
        ("older empty field", 70, "**反映**: \n", "", (True, False, False)),
        ("older invalid field", 70, "**反映**: nonsense\n", "", (True, False, False)),
        ("older duplicate fields", 70, field + field, "", (True, False, False)),
        ("older pending field", 70, "**反映**: 未定\n", "", (False, False, True)),
        ("older absent against", 70, "**反映**: against #99\n", "", (True, False, False)),
        ("older absent errata", 70, "**反映**: errata E99\n", "", (True, False, False)),
        ("older valid targets", 70, "**反映**: against #1 / errata E1\n", "", (False, False, False)),
        ("newer valid targets", 242, "**反映**: against #1 / errata E1\n", "", (False, False, False)),
        ("split register after unclosed fence", 242, "**反映**: against #2 / errata E2\n", "", (False, False, False)),
        ("newer pending field", 242, "**反映**: 未定\n", "", (False, False, True)),
        ("older fenced parent before own field", 70, "```markdown\n# Example\n```\n" + field, "", (False, False, False)),
        ("newer fenced sibling before own field", 242, "~~~markdown\n## Example\n~~~\n" + field, "", (False, False, False)),
        ("older fenced pending is not a field", 70, "```markdown\n**反映**: 未定\n```\n", "", (False, True, False)),
        ("newer fenced example is not a field", 242, "```markdown\n" + field + "```\n", "", (True, False, False)),
        ("fenced numbered heading is not a section", 242, "```markdown\n## 1.250 Example\n```\n" + field, "", (False, False, False)),
        ("backticks close only at enough matching marks", 70,
         "````markdown\n```\n" + field + "~~~~\n# Still code\n````` \t\n" + field, "", (False, False, False)),
        ("tilde fences allow zero to three spaces", 242,
         "   ~~~~markdown\n# Example\n ~~~\n" + field + "  ~~~~~\t\n" + field, "", (False, False, False)),
        ("unclosed fence reaches document end", 70, "```markdown\n~~~\n" + field, "", (False, True, False)),
        ("four-space close is still code", 242, "```markdown\n    ```\n" + field, "", (True, False, False)),
        ("four-space opener is not a fence", 242, "    ```markdown\n" + field, "", (False, False, False)),
        ("backtick info cannot contain a backtick", 242, "```markdown`invalid\n" + field, "", (False, False, False)),
        ("tilde info can contain a backtick", 242, "~~~markdown`info\n# Example\n~~~\n" + field, "", (False, False, False)),
    ]
    fenced_reference_cases = [
        ("older fenced against target", 70, "against #99"),
        ("newer fenced against target", 242, "against #99"),
        ("older fenced errata target", 70, "errata E99"),
        ("newer fenced errata target", 242, "errata E99"),
    ]
    fenced_reference_names = {name for name, _, _ in fenced_reference_cases}
    cases += [(name, number, f"**反映**: {target}\n", "", (True, False, False))
              for name, number, target in fenced_reference_cases]
    target_cases = [
        ("B target own section", "## B10 Target\n§1.70 here\n", "B10", False),
        ("B target other section", "## B10 Target\nNo reference\n## B15 Other\n§1.70 elsewhere\n", "B10", True),
        ("named B file cannot reopen other section", "## B10 Target\n## B15 Other\n§1.70 elsewhere\n",
         "B10（`ACD-OSI-BOTTLENECKS.md`）", True),
        ("B target ends at appendix", "## B10 Target\n## Appendix\n§1.70 elsewhere\n", "B10", True),
        ("B target excludes different child", "## B10 Target\n### B15 Child\n§1.70 elsewhere\n", "B10", True),
        ("B target returns after child", "## B10 Target\n### B15 Child\n### Next\n§1.70 here\n", "B10", False),
        ("B target shared heading", "## B1 + B2 Shared\n§1.70 here\n", "B2", False),
        ("B target explicit row", "# Index\n| B10 | §1.70 here |\n", "B10", False),
        ("B target explicit different row", "## B10 Target\n| B15 | §1.70 elsewhere |\n", "B10", True),
        ("B target prose mention keeps parent", "## B10 Target\n§1.70 here; another point mentions B15\n", "B10", False),
        ("B target does not add other prose reference", "## B10 Target\n§1.70 here; another point mentions B15\n", "B15", True),
        ("B target keeps fourth explicit ID", "# Index\nB1 B2 B3 B4 all refer to §1.70\n", "B4", False),
        ("B target absent from three explicit IDs", "# Index\nB1 B2 B3 all refer to §1.70\n", "B4", True),
        ("B target excludes fenced reference", "## B10 Target\n```markdown\n§1.70 example\n```\n", "B10", True),
        ("B target exact number", "## B100 Other\n§1.70 elsewhere\n", "B10", True),
        ("B target ends at empty heading", "## B10 Target\n##\n§1.70 elsewhere\n", "B10", True),
    ]
    named_cases = [
        ("named file excludes fenced reference", "```markdown\n§1.70 example\n```\n", True),
        ("named file keeps actual reference", "```markdown\n§1.71 example\n```\n§1.70 actual\n", False),
    ]
    target_texts = {name: ("ACD-OSI-BOTTLENECKS.md", text) for name, text, _, _ in target_cases}
    target_texts.update({name: ("ACD-1.4-CLARITY-TRIAL.md", text) for name, text, _ in named_cases})
    target_cases += [(name, text, "1c（`ACD-1.4-CLARITY-TRIAL.md`）", error) for name, text, error in named_cases]
    cases += [(name, 70, "No inline field\n", table.replace("なし（fixture reason）", cell).replace("manual", "grep"),
               (error, False, False)) for name, _, cell, error in target_cases]
    table_cases = [
        ("fenced backfill example", "```markdown\n" + table + "```\n", 0, (False, True, False)),
        ("actual row after fenced example", "```markdown\n" + table.replace("1.70", "1.71") + "```\n" + table,
         1, (False, False, False)),
    ]
    expected_rows = {name: count for name, _, count, _ in table_cases}
    cases += [(name, 70, "Unreflected reading\n", rows, expected) for name, rows, _, expected in table_cases]
    errors, saved = [], list(BACKFILL_PENDING)
    try:
        for name, number, text, rows, expected in cases:
            with TemporaryDirectory(prefix="acd-reflection-scope-") as directory:
                lic = Path(directory)
                (lic / "fixture.md").write_text(f"## 1.{number} Reading\n" + text, encoding="utf-8")
                ag_fixture, er_fixture = "| 1 | fixture |\n", "| E1 | fixture |\n"
                if name in fenced_reference_names:
                    ag_fixture += "```md\n| 99 | code example only |\n```\n"
                    er_fixture += "```md\n| E99 | code example only |\n```\n"
                if name == "split register after unclosed fence":
                    ag_fixture += "```md\n| 99 | unclosed code example |\n"
                    er_fixture += "~~~md\n| E99 | unclosed code example |\n"
                    (lic / AGAINST_FILES[1]).write_text("| 2 | actual second part |\n", encoding="utf-8")
                    (lic / ERRATA_FILES[1]).write_text("| E2 | actual second part |\n", encoding="utf-8")
                (lic / AGAINST_FILES[0]).write_text(ag_fixture, encoding="utf-8")
                (lic / ERRATA_FILES[0]).write_text(er_fixture, encoding="utf-8")
                (lic / "REFLECTION-BACKFILL.md").write_text(rows, encoding="utf-8")
                if name in target_texts:
                    filename, target_text = target_texts[name]
                    (lic / filename).write_text(target_text, encoding="utf-8")
                if number >= REFLECT_FROM:
                    count, bad, pending = newer(lic)
                    missing = []
                else:
                    count, bad, missing = older(lic)
                    pending = older.__globals__["BACKFILL_PENDING"]
                actual = (bool(bad), bool(missing), bool(pending))
                if (actual != expected or (number >= REFLECT_FROM and count != 1) or
                        (name in expected_rows and count != expected_rows[name])):
                    errors.append(f"反映対照 {name}: {actual} != {expected}; {bad or missing or pending}; "
                                  f"heading/row count={count}")
    finally:
        BACKFILL_PENDING[:] = saved
    duplicate_cases = [
        ("real duplicate", "## 1.242 First\n", "## 1.242 Second\n", 2, True),
        ("distinct real headings", "## 1.242 First\n", "## 1.243 Second\n", 2, False),
        ("fenced duplicate example", "## 1.242 Real\n```md\n## 1.242 Example\n```\n" + field, "", 1, False),
    ]
    for name, first, second, count, is_bad in duplicate_cases:
        with TemporaryDirectory(prefix="acd-reflection-duplicates-") as directory:
            lic = Path(directory)
            (lic / "first.md").write_text(first, encoding="utf-8")
            (lic / "second.md").write_text(second, encoding="utf-8")
            actual_count, bad = duplicates(lic)
            if (actual_count, bool(bad)) != (count, is_bad):
                errors.append(f"反映対照 heading {name}: {(actual_count, bool(bad))} != {(count, is_bad)}; {bad}")
    # 行・文字位置を消さないので、同じ写しの heading.end() と欄の範囲が対応する。
    sample = "before\r\n```md\r\n# Example\r\n**反映**: 未定\r\n```\r\nafter\r\n"
    masked = _mask_reflection_fences(sample)
    if (len(masked) != len(sample) or [m.start() for m in re.finditer(r"[\r\n]", masked)] !=
            [m.start() for m in re.finditer(r"[\r\n]", sample)] or not masked.startswith("before\r\n") or
            not masked.endswith("after\r\n") or masked[len("before\r\n"):-len("after\r\n")].strip()):
        errors.append("反映対照 fence mask: 文字位置・CRLF・外側の本文が保存されていない")
    return errors, len(cases) + len(duplicate_cases) + 1
