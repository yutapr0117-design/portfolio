"""Check 463 の要件表から fenced example と HTML comment の行を除く。"""
import re


_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def requirement_source(text: str) -> str:
    """行境界を保ち、コード例とコメントを要件の根拠へ数えない。

    表の形式や内容は既存の Check 463 が判定する。Markdown 全体の描画器ではない。
    表のセルにある一行の code span はコメントとして扱わない。
    """
    result, fence, comment = [], None, False
    for line in text.splitlines(keepends=True):
        marker = _FENCE.match(line.rstrip("\r\n"))
        ending = line[len(line.rstrip("\r\n")):]
        if fence is not None:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            result.append(ending)
            continue
        if not comment and marker and (marker[1][0] != "`" or "`" not in marker[2]):
            fence = marker[1][0], len(marker[1])
            result.append(ending)
            continue
        visible, pos = [], 0
        while pos < len(line):
            if comment:
                end = line.find("-->", pos)
                if end < 0:
                    visible.append(ending)
                    break
                pos, comment = end + 3, False
            elif line[pos] == "`" and (len(line[:pos]) - len(line[:pos].rstrip("\\"))) % 2 == 0:
                ticks = re.match(r"`+", line[pos:])[0]
                end = re.search(r"(?<!`)" + re.escape(ticks) + r"(?!`)", line[pos + len(ticks):])
                stop = pos + len(ticks) + end.end() if end else pos + len(ticks)
                visible.append(line[pos:stop])
                pos = stop
            elif line.startswith("<!--", pos) and (len(line[:pos]) - len(line[:pos].rstrip("\\"))) % 2 == 0:
                pos, comment = pos + 4, True
            else:
                visible.append(line[pos])
                pos += 1
        result.append("".join(visible))
    return "".join(result)


def requirement_source_failures() -> list[str]:
    """コード例・コメントからの補完と、例のあとにある正式行の消失を防ぐ対照。"""
    row = "| Requirement | Current fact |"
    example = "| Requirement | Example only |"
    cases = [
        ("ordinary row", row + "\n", [row]),
        ("backtick fence", "```markdown\n" + example + "\n```\n" + row + "\n", [row]),
        ("tilde fence", "~~~markdown\n" + example + "\n~~~\n" + row + "\n", [row]),
        ("indented fence", "   ```markdown\n" + example + "\n   ```\n" + row + "\n", [row]),
        ("longer close", "```\n" + example + "\n````\n" + row + "\n", [row]),
        ("short close", "````\n```\n" + example + "\n````\n" + row + "\n", [row]),
        ("different close", "```\n~~~\n" + example + "\n```\n" + row + "\n", [row]),
        ("close with text", "```\n``` text\n" + example + "\n```\n" + row + "\n", [row]),
        ("comment", "<!--\n" + example + "\n-->\n" + row + "\n", [row]),
        ("inline comment", "| Requirement | <!-- example -->Current fact |\n", [row]),
        ("comment inside code", "```\n<!--\n" + example + "\n```\n" + row + "\n", [row]),
        ("fence inside comment", "<!--\n```\n" + example + "\n-->\n" + row + "\n", [row]),
        ("unclosed fence", "```\n" + example + "\n", []),
        ("unclosed comment", "<!--\n" + example + "\n", []),
        ("inline code", "| Requirement | `<!-- literal -->` |\n", ["| Requirement | `<!-- literal -->` |"]),
        ("escaped code delimiter", "| Requirement | \\`<!-- example -->` |\n", ["| Requirement | \\`` |"]),
        ("escaped comment", "| Requirement | \\<!-- literal --> |\n", ["| Requirement | \\<!-- literal --> |"]),
    ]
    failures = []
    for name, source, expected in cases:
        actual = requirement_source(source)
        if [line for line in actual.splitlines() if line.strip()] != expected or actual.count("\n") != source.count("\n"):
            failures.append(name)
    return failures
