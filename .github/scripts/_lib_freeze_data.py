"""CI の凍結対象と入口の件数を、完了した一意の FREEZE-DATA 表から読む。"""
import re


def freeze_rows(frozen: str) -> list[tuple[str, str]]:
    """表外の pin を補充せず、不正な行や重複した path を捨てずに止める。"""
    starts = re.findall(r"<!--\s*FREEZE-DATA\b", frozen)
    tables = list(re.finditer(r"^<!-- FREEZE-DATA:[^\n]*-->\n```\n(.*?)^```$", frozen, re.MULTILINE | re.DOTALL))
    if len(starts) != 1 or len(tables) != 1:
        raise ValueError("FREEZE-DATA の完了した表が一意でない (未完了・重複の表を確認する)")
    rows, paths = [], set()
    for line in tables[0].group(1).splitlines():
        # 版の成果物 3 種と、確定時点の草案ヘッダの逐語の付録の冊 (議題 91・2026-12-05・ACD-<版>-CHANGELIST-APPENDIX.md)
        match = re.fullmatch(r"([0-9a-f]{64})  (LICENSES/ACD-\d+\.\d+(?:\.(?:txt|spdx\.xml|machine\.json)|-CHANGELIST-APPENDIX\.md))", line)
        if not match:
            raise ValueError("FREEZE-DATA の行が SHA-256 と版の成果物の path の形でない")
        sha, path = match.groups()
        if path in paths:
            raise ValueError(f"FREEZE-DATA の path が重複している: {path}")
        paths.add(path)
        rows.append((sha, path))
    if not rows:
        raise ValueError("FREEZE-DATA の表に凍結対象が無い")
    return rows


def freeze_record_selftest_errors() -> list[str]:
    """凍結表の境界・行を対照し、次版の3成果物の追記も許すことを確認する。"""
    row = "1" * 64 + "  LICENSES/ACD-9.8.txt\n"
    table = "<!-- FREEZE-DATA: fixture -->\n```\n" + row + "```\n"
    pins = ["2" * 64 + f"  LICENSES/ACD-9.9{suffix}\n" for suffix in (".txt", ".machine.json", ".spdx.xml")]
    # 正しい表の外に書かれた hash は証拠へ加算せず、表が空なら代用させない。
    cases = (("valid", table, 1),
             ("surrounding prose", "Introduction\n" + table + "Explanation\n", 1),
             ("next version appended", table.replace(row, row + "".join(pins)), 4),
             ("outside pin ignored", table + pins[0], 1),
             ("same duplicate table", table + table, None),
             ("contradicting table", table + table.replace("1" * 64, "0" * 64), None),
             ("unfinished table", table + "<!-- FREEZE-DATA: fixture -->\n```\n", None),
             ("unfinished marker", table + "<!-- FREEZE-DATA", None),
             ("duplicate row", table.replace(row, row + row), None),
             ("bad row", table.replace(row, row + "broken pin\n"), None),
             ("invalid artifact", table.replace("ACD-9.8.txt", "ACD-9.8.FAQ.md"), None),
             ("appendix volume", table.replace(row, row + "3" * 64 + "  LICENSES/ACD-9.9-CHANGELIST-APPENDIX.md\n"), 2),
             ("other changelist volume", table.replace(row, row + "3" * 64 + "  LICENSES/ACD-9.9-CHANGELIST-2.md\n"), None),
             ("empty table", table.replace(row, ""), None),
             ("pin outside empty table", table.replace(row, "") + row, None))
    errors = []
    for name, text, expected in cases:
        try:
            actual = len(freeze_rows(text))
        except ValueError:
            actual = None
        if actual != expected:
            errors.append(f"freeze record fixture {name}: {actual} != {expected}")
    return errors
