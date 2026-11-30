"""GFM の表の見出しと区切り行を Check 494 / 496 で同じように照らす。

根拠: https://github.github.com/gfm/#tables-extension- (Example 199 / 200 / 203)。
本文の意味や Markdown 全体を解析するものではない。
自己検査: python3 .github/scripts/_lib_license_tables.py --self-test
"""
import re


def table_cells(row: str) -> list[str]:
    """任意の外側の縦棒を外し、エスケープしていない縦棒でセルへ割る。"""
    text = row.strip()
    text = text[1:] if text.startswith("|") else text
    text = text[:-1] if text.endswith("|") and not text.endswith("\\|") else text
    return re.split(r"(?<!\\)\|", text)


def delimiter_matches(header: str, delimiter: str) -> bool:
    """GFM §4.10: 列数が等しく、各区切りセルが - と端の : だけであること。"""
    cells = table_cells(delimiter)
    return len(table_cells(header)) == len(cells) and all(re.fullmatch(r"\s*:?-+:?\s*", cell) for cell in cells)


def table_shape_selftest() -> tuple[int, list[str]]:
    """実際の Check 494/496 を合成資料へ実行し、GFM が表にしない形を成功にしないことを測る。"""
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from types import SimpleNamespace
    import checks_license_references

    cases = [
        ("normal", "| Claim | Source |", "| --- | --- |", "| fact | source |", True, True),
        ("one fewer delimiter cell", "| Claim | Source |", "| --- |", "| fact | source |", False, False),
        ("one extra delimiter cell", "| Claim | Source |", "| --- | --- | --- |", "| fact | source |", False, False),
        ("blank delimiter cell", "| Claim | Source |", "| --- | |", "| fact | source |", False, False),
        ("non delimiter content", "| Claim | Source |", "| --- | note |", "| fact | source |", False, False),
        ("extra colon", "| Claim | Source |", "| --- | --:: |", "| fact | source |", False, False),
        ("missing leading pipe", "| Claim | Source |", "--- | --- |", "| fact | source |", True, True),
        ("missing trailing pipe", "| Claim | Source |", "| --- | ---", "| fact | source |", True, True),
        ("no outer delimiter pipes", "| Claim | Source |", "--- | ---", "| fact | source |", True, True),
        ("alignment", "| Claim | Source |", "| :--- | ---: |", "| fact | source |", True, True),
        ("one hyphen", "| Claim | Source |", "| :-: | - |", "| fact | source |", True, True),
        ("escaped header pipe", "| Claim \\| qualifier | Source |", "| --- | --- |", "| fact | source |", True, True),
        ("single column", "| Claim |", "| --- |", "| fact |", True, True),
        ("body overflow still rejected", "| Claim | Source |", "| --- | --- |", "| fact | source | hidden |", True, False),
    ]
    class StopAfterTables(Exception):
        pass
    failed = []
    with TemporaryDirectory(prefix="acd-table-shape-") as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        (root / "docs" / "architecture").mkdir(parents=True)
        for name in ("README.md", "CLAUDE.md", "AI2AI.md"):
            (root / name).write_text("", encoding="utf-8")
        # Check 496 の既存の 1000 行の床を満たす。壊した表を無視して床だけで通らないことも測る。
        baseline = "| Claim | Source |\n| --- | --- |\n" + "| existing fact | existing source |\n" * 1001 + "\n"
        for label, header, delimiter, row, expected494, expected496 in cases:
            (root / "LICENSES" / "fixture.md").write_text(baseline + "\n".join((header, delimiter, row)) + "\n", encoding="utf-8")
            measured = {}
            def check(ok, success, failure, **kwargs):
                for number in (494, 496):
                    if success.startswith(f"Check {number}:"):
                        measured[number] = ok
                if success.startswith("Check 496:"):
                    raise StopAfterTables
            try:
                checks_license_references.run(SimpleNamespace(ROOT=root, check=check))
            except StopAfterTables:
                pass
            if measured != {494: expected494, 496: expected496}:
                failed.append(f"{label}: {measured}")
    return len(cases), failed


if __name__ == "__main__":
    import sys
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        raise SystemExit(0)
    if sys.argv[1:] == ["--self-test"]:
        count, failed = table_shape_selftest()
        print(f"self-test: {count - len(failed)}/{count} table shape checks passed" + (f" {failed}" if failed else ""))
        raise SystemExit(1 if failed else 0)
    print(__doc__)
