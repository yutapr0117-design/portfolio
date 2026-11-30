"""Check 474c が、登録された against 分冊の名指しをリンク化で見失わないための読み手。"""
import re

from _lib_dossier import AGAINST_FILES


_NAMES = set(AGAINST_FILES) | {re.sub(r"^ACD-\d+\.\d+\.", "", name) for name in AGAINST_FILES}
_NAME = "(?:" + "|".join(re.escape(name) for name in sorted(_NAMES, key=len, reverse=True)) + ")"
_LINK = rf"\[(?:`{_NAME}`|{_NAME})\]\([^\r\n)]*\)"
_BARE = rf"(?<![\w.-])`?{_NAME}`?"
_REFERENCE = re.compile(rf"(?:{_LINK}|{_BARE})\s*#(\d+)(?!\d)")


def named_register_references(cell: str) -> list[re.Match]:
    """所在地セル内の名指しされた #N。match の末尾は状態の印を検査する起点。

    AGAINST_FILES に在るフル名・短縮名の通常表記と単純な Markdown リンクを扱う。
    他文書の #N と、ファイル名を伴わない #N から register の参照先を推測しない。
    """
    return list(_REFERENCE.finditer(cell))


def material_reference_examples() -> tuple[list[str], int]:
    """参照元セルと印の位置を合成対照で保つ。実際の材料・register は読み書きしない。"""
    prefixes = [
        "against.md", "`against.md`", "`ACD-1.0.against.md`",
        "against-2.md", "`against-2.md`", "`ACD-1.0.against-2.md`",
        "`LICENSES/ACD-1.0.against-2.md`",
        "[against.md](ACD-1.0.against.md)",
        "[`against.md`](ACD-1.0.against.md)",
        "[`against-2.md`](ACD-1.0.against-2.md)",
        "[`ACD-1.0.against-2.md`](./ACD-1.0.against-2.md#record)",
        '[against-2.md](ACD-1.0.against-2.md "Records")',
    ]
    cases = [(prefix + " #12・**[OPEN]**", [("12", "・**[OPEN]**")]) for prefix in prefixes]
    cases += [
        ("`review-readings.md` #12・**[OPEN]**", []),
        ("`not-against.md` #12・**[OPEN]**", []),
        ("`against.md.bak` #12・**[OPEN]**", []),
        ("`otheragainst.md` #12・**[OPEN]**", []),
        ("`against-999.md` #12・**[OPEN]**", []),
        ("#12・**[OPEN]**", []),
        ("`against-2.md` #12", [("12", "")]),
        ("`against.md` #12・**[OPEN]** / [`against-2.md`](ACD-1.0.against-2.md) #34・**[CLOSED]**",
         [("12", "・**[OPEN]** / [`against-2.md`](ACD-1.0.against-2.md) #34・**[CLOSED]**"),
          ("34", "・**[CLOSED]**")]),
    ]
    problems = []
    for index, (text, expected) in enumerate(cases, 1):
        got = [(match.group(1), text[match.end():]) for match in named_register_references(text)]
        if got != expected:
            problems.append(f"474c 参照の対照 {index}: 名指した番号または印の起点が違う")
    return problems, len(cases)
