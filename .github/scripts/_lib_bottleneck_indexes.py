"""Check 491: 日英の索引を表の見出しから読み、読めない行を一致した数から隠さない。"""
import re


_SEVERITIES = {"Highest", "High", "Medium", "Low"}
_JAPANESE = {"最高": "Highest", "高": "High", "中": "Medium", "低": "Low"}
_BLOCK = re.compile(r"^ {0,3}(?:#{1,6}(?:\s|$)|>|(?:[-+*]|\d{1,9}[.)])\s)")
_BREAK = re.compile(r"^ {0,3}(?:(?:\*\s*){3,}|(?:-\s*){3,}|(?:_\s*){3,})$")


def _plain(value: str) -> str:
    value = value.strip()
    while True:
        if value.startswith("`") and value.endswith("`") and len(value) > 2:
            return value[1:-1].strip()  # Inside a code span, asterisks are literal.
        for mark in ("**", "*"):
            if value.startswith(mark) and value.endswith(mark) and len(value) > 2 * len(mark):
                value = value[len(mark):-len(mark)].strip()
                break
        else:
            return value


def _cells(line: str) -> list[str]:
    """Escaped pipes stay in their cell; optional outside pipes do not create cells."""
    parts, start, backslashes = [], 0, 0
    for index, char in enumerate(line):
        if char == "|" and backslashes % 2 == 0:
            parts.append(line[start:index].strip())
            start = index + 1
        backslashes = backslashes + 1 if char == "\\" else 0
    parts.append(line[start:].strip())
    if len(parts) > 1 and not parts[0]:
        parts.pop(0)
    if len(parts) > 1 and not parts[-1]:
        parts.pop()
    return parts


def bottleneck_indexes(text: str) -> tuple[list[tuple[str, str]], list[tuple[str, str]], list[str]]:
    """Return both indexes and explicit structural errors, outside fenced examples.

    The table's header, not boldface on an ID, identifies its language. All rows
    of a matching table are read; ID and severity are mandatory. Other columns
    and the meaning of a severity remain outside Check 491's judgment.
    """
    rows = {"en": [], "ja": []}
    found, problems, active, fence = set(), [], None, None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence is not None:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            continue
        if marker and (marker[1][0] != "`" or "`" not in marker[2]):
            fence, active = (marker[1][0], len(marker[1])), None
            continue
        if not line.strip():
            active = None
            continue
        cells = _cells(line)
        labels = [_plain(cell) for cell in cells]
        language = "en" if labels[:3] == ["ID", "The problem", "Severity"] else (
            "ja" if labels[:3] == ["ID", "問題", "重大度"] else None)
        if language:
            active = language
            found.add(language)
            continue
        if active is None:
            continue
        if _BLOCK.match(line) or _BREAK.fullmatch(line):
            active = None
            continue
        if len(cells) >= 3 and all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if len(labels) < 3 or not re.fullmatch(r"B\d+", labels[0]):
            problems.append(f"{number}行目 ({active}): 索引の ID または重大度のセルを読めない")
            continue
        severity = _JAPANESE.get(labels[2], labels[2]) if active == "ja" else labels[2]
        rows[active].append((labels[0], severity))
        if severity not in _SEVERITIES:
            problems.append(f"{number}行目 ({active}): {labels[0]} の重大度が既存の語彙に無い")
    for language in ("en", "ja"):
        if language not in found:
            problems.append(f"{language}: ID・問題・重大度を持つ索引の見出しが無い")
    return rows["en"], rows["ja"], problems


def bottleneck_index_examples() -> tuple[list[str], int]:
    """Synthetic table controls; real reviewer material is never changed."""
    english = "| ID | The problem | Severity | Note |\n|---|---|---|---|\n"
    japanese = "| ID | 問題 | 重大度 | 注記 |\n|---|---|---|---|\n"
    en, ja = "| B1 | Problem | High | Note |\n", "| **B1** | 問題 | **高** | 注記 |\n"
    def pair(first=en, second=ja):
        return english + first + "\n" + japanese + second
    expected = ([("B1", "High")], [("B1", "High")], False)
    cases = [(pair(), expected),
             (pair(en.replace("B1", "**B1**")), expected),
             (pair(second=ja.replace("**", "")), expected),
             (pair("  " + en, "   " + ja), expected),
             (pair(en.replace("Problem", r"Problem \| detail"), ja.replace("問題", r"問題 \| 詳細")), expected),
             (pair(en.replace("High", "**High**")), expected),
             (pair(en.strip().strip("|") + "\n", ja.strip().strip("|") + "\n"), expected),
             (pair(en + "> A reviewer note\n"), expected),
             (pair(en + "- A reviewer note\n"), expected),
             (pair(en + "---\n"), expected),
             (pair(second=ja.replace("**高**", "***高***")), expected),
             (pair().replace("| ID |", "| ***ID*** |"), expected),
             (pair(second=ja.replace("**高**", "**`高`**")), expected),
             (pair(second=ja.replace("**高**", "`*高*`")), (expected[0], [("B1", "*高*")], True))]
    for opening, closing in (("```markdown", "```"), ("~~~", "~~~~"), ("   ````", "   `````")):
        cases.append((opening + "\n" + pair(en.replace("High", "TBD")) + closing + "\n\n" + pair(), expected))
    cases += [
        (pair(en + "| B2 | Problem | TBD | Note |\n"), ([("B1", "High"), ("B2", "TBD")], expected[1], True)),
        (pair(en + "| B2 | Problem |\n"), (expected[0], expected[1], True)),
        (pair(en + "| broken | Problem | High | Note |\n"), (expected[0], expected[1], True)),
        (pair(en + "| B1 | Duplicate | Low | Note |\n"), ([("B1", "High"), ("B1", "Low")], expected[1], False)),
        (pair() + "\n" + english + "| B2 | Second | Low | Note |\n", ([("B1", "High"), ("B2", "Low")], expected[1], False)),
        (english + en, (expected[0], [], True)),
        ("", ([], [], True)),
        (pair(second=ja.replace("**高**", "未定")), (expected[0], [("B1", "未定")], True)),
        ("````\n```\n" + pair() + "````\n\n" + pair(), expected),
    ]
    failures = []
    for number, (text, wanted) in enumerate(cases, 1):
        first, second, issues = bottleneck_indexes(text)
        if (first, second, bool(issues)) != wanted:
            failures.append(f"491 索引の対照 {number}: 行・重大度・読取エラーのどれかが違う")
    return failures, len(cases)
