"""Top-level fenced code を表の検査から除き、元の行番号を保つ (GFM §4.5)。"""
import re


def visible_fence_lines(text: str) -> list[str]:
    r"""Fence とその中身を空行にした LF 単位の行を返す。

    >>> visible_fence_lines('before\n~~~md\n| example |\n~~~\nafter')
    ['before', '', '', '', 'after']
    >>> visible_fence_lines('````\n```\n| still code |\n````\n| visible |')[-1]
    '| visible |'
    """
    out, fence = [], None
    for line in text.split("\n"):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if (match and match[1][0] == fence[0] and len(match[1]) >= len(fence)
                    and not match[2].strip(" \t\r")):
                fence = None
            out.append("")
        elif match and (match[1][0] == "~" or "`" not in match[2]):
            fence = match[1]
            out.append("")
        else:
            out.append(line)
    return out


def fence_regressions() -> list[str]:
    """例示を表と誤認しないことと、閉じた後の実データを隠さないことの対照。"""
    row = "| data |"
    cases = [
        ("plain", row, [row]),
        ("backtick", "```md\n" + row + "\n```\n" + row, ["", "", "", row]),
        ("tilde", "~~~md\n" + row + "\n~~~\n" + row, ["", "", "", row]),
        ("short inner fence", "````\n```\n" + row + "\n````\n" + row, ["", "", "", "", row]),
        ("wrong closer", "~~~\n```\n" + row + "\n~~~\n" + row, ["", "", "", "", row]),
        ("longer closer", "```\n" + row + "\n`````\n" + row, ["", "", "", row]),
        ("closer with info", "```\n```text\n" + row + "\n```\n" + row, ["", "", "", "", row]),
        ("invalid backtick info", "```x`y\n" + row, ["```x`y", row]),
        ("tilde info", "~~~x`y~~~\n" + row + "\n~~~", ["", "", ""]),
        ("unclosed", "```\n" + row, ["", ""]),
        ("short opener", "``\n" + row, ["``", row]),
        ("short tilde opener", "~~\n" + row, ["~~", row]),
        ("mixed opener", "``~\n" + row, ["``~", row]),
        ("three-space fence", "   ```\n" + row + "\n   ```\n" + row, ["", "", "", row]),
        ("four-space closer", "```\n    ```\n" + row + "\n```\n" + row, ["", "", "", "", row]),
        ("closing whitespace", "```\n" + row + "\n``` \t\n" + row, ["", "", "", row]),
        ("CRLF", "~~~\r\n" + row + "\r\n~~~\r\n" + row, ["", "", "", row]),
        ("empty", "", [""]),
        ("final LF", row + "\n", [row, ""]),
    ]
    return [f"fence regression: {name}" for name, text, expected in cases
            if visible_fence_lines(text) != expected]
