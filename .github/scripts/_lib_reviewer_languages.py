"""REVIEWERS の入口表で、File 欄の全参照を読む（Check 472i）。"""
import re


def _cells(row):
    """エスケープした縦棒を列の境にせず、外側の縦棒だけを外す。"""
    cells, start, slashes = [], 0, 0
    for index, char in enumerate(row):
        if char == "|" and slashes % 2 == 0:
            cells.append(row[start:index].strip())
            start = index + 1
        slashes = slashes + 1 if char == "\\" else 0
    cells.append(row[start:].strip())
    if cells and cells[0] == "":
        cells.pop(0)
    if cells and cells[-1] == "":
        cells.pop()
    return cells


def file_entries(lines, file_column):
    """(元の行, File 欄の参照一覧, セル) と、読めなかったデータ行を返す。

    説明欄のリンクは別の文書の紹介であり、その行の言語表示の対象に足さない。
    File 欄は複数リンクと #節 を許す。見出し・区切り・コード例は数えない。
    """
    entries, problems, fence = [], [], None
    header = in_table = False
    for number, row in enumerate(lines, 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", row)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker and (marker[1][0] == "~" or "`" not in marker[2]):
            fence = marker[1]
            header = in_table = False
            continue
        if not row.strip() or re.match(r"^ {0,3}#{1,6}(?:\s|$)", row):
            header = in_table = False
            continue
        cells = _cells(row)
        if header:
            header = False
            if len(cells) == 3 and all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                in_table = True
                continue
        if not in_table and len(cells) == 3 and cells[file_column] == "File":
            header = True
            continue
        # GFM §4.10 は行ごとに外側の縦棒を省ける。表の外では従来の行頭条件を保つ。
        if not in_table and not row.lstrip().startswith("|"):
            continue
        if len(cells) != 3:
            problems.append(f"表の {number} 行目を 3 列として読めない")
            continue
        refs = re.findall(r"\]\(([^)#\s]+)(?:#[^)\s]*)?\)", cells[file_column])
        if not refs:
            problems.append(f"表の {number} 行目の File 欄に参照が無い")
            continue
        entries.append((row, refs, cells))
    return entries, problems


def file_entry_failures():
    """複数参照の末尾、説明欄との境界、節つき参照の回帰対照。"""
    header = "File | Language | Note\n:--|--:|:-:\n"
    cases = [
        ("mixed outer pipes", header + "| [A](a.md) | English | note |\n"
         r"[B\|C](b.md) / [D](d.md#part) | Japanese | [Note](note.md)", 0, [["a.md"], ["b.md", "d.md"]], False),
        ("first-open without leading pipe", "| | File | Note |\n|---|---|---|\n"
         "[Q](q.md) | [A](a.md) / [B](b.md) | note |", 1, [["a.md", "b.md"]], False),
        ("unframed missing file", header + "A | Japanese | [Note](note.md)", 0, [], True),
        ("pipes outside tables", "See [Q](q.md) | question | note\n\n" + header +
         "[A](a.md) | English | note\n\n[B](b.md) | example | text", 0, [["a.md"]], False),
        ("heading ends table", header + "[A](a.md) | English | note\n### More\n"
         "[B](b.md) | example | text", 0, [["a.md"]], False),
        ("fence ends table", header + "~~~md\n" + header + "[A](a.md) | English | note\n~~~\n"
         "[B](b.md) | example | text", 0, [], False),
        ("multiple files", "| [A](a.md) / [B](b.md#part) | Japanese | [Note](note.md) |", 0, [["a.md", "b.md"]], False),
        ("first-open file column", "| [Question](q.md) | [A](a.md); [B](b.md) | [Note](note.md) |", 1, [["a.md", "b.md"]], False),
        ("escaped label pipe", r"| [A\|B](a.md) | English | note |", 0, [["a.md"]], False),
        ("even backslashes close a cell", r"| [A](a.md) \\| English | note |", 0, [["a.md"]], False),
        ("empty language remains a data row", "| [A](a.md) | | note |", 0, [["a.md"]], False),
        ("missing file reference", "| A | English | [Note](note.md) |", 0, [], True),
        ("missing cell", "| [A](a.md) | English |", 0, [], True),
        ("header and separator", "| File | Language | Note |\n|:---|---:|:---:|", 0, [], False),
        ("fenced example", "```markdown\n| [A](a.md) | English | note |\n```", 0, [], False),
        ("invalid fence keeps the table", "```bad`info\n| [A](a.md) / [B](b.md) | Japanese | note |", 0, [["a.md", "b.md"]], False),
    ]
    failures = []
    for name, text, column, expected, invalid in cases:
        entries, problems = file_entries(text.splitlines(), column)
        if [refs for _row, refs, _cells in entries] != expected or bool(problems) != invalid:
            failures.append(f"File 欄の自己検査: {name}")
    return failures
