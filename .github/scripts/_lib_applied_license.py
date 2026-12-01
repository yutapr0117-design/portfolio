"""未登録の ACD を適用する root LICENSE の SPDX tag を一意・完全一致で読む。

LicenseRef は SPDX の識別表記で、適用する版・本文ファイル名は ACD-N.M のままである。
歴史的な凍結本文・送信控え・提出対象 marker を、この reader で読み替えない。
"""
import re

_FIELD = re.compile(r"^[ \t]*SPDX-License-Identifier[ \t]*:", re.M)
_TAG = re.compile(r"^SPDX-License-Identifier:[ \t]+LicenseRef-(ACD-([0-9]+)\.([0-9]+))[ \t]*\r?$", re.M)


def applied_acd_match(text: str) -> re.Match[str] | None:
    r"""唯一の tag を返す。group 1 は ACD ID、2/3 は major/minor。

    >>> applied_acd_match('SPDX-License-Identifier: LicenseRef-ACD-1.4\n').groups()
    ('ACD-1.4', '1', '4')
    >>> applied_acd_match('SPDX-License-Identifier: ACD-1.4\n') is None
    True
    >>> tag = 'SPDX-License-Identifier: LicenseRef-ACD-1.4\n'
    >>> applied_acd_match(tag + tag) is None
    True
    """
    fields, tags = list(_FIELD.finditer(text)), list(_TAG.finditer(text))
    if len(fields) != 1 or len(tags) != 1 or fields[0].start() != tags[0].start():
        return None
    return tags[0]


def applied_tag_regressions() -> list[str]:
    """実際の適用版 reader の正負対照 (資料は書き換えない)。"""
    tag = "SPDX-License-Identifier: LicenseRef-ACD-1.4\n"
    cases = [
        ("current", tag, "ACD-1.4"),
        ("future version", tag.replace("1.4", "2.10"), "ACD-2.10"),
        ("CRLF", tag.replace("\n", "\r\n"), "ACD-1.4"),
        ("trailing whitespace", tag.replace("\n", " \t\n"), "ACD-1.4"),
        ("no final newline", tag.rstrip("\n"), "ACD-1.4"),
        ("old bare ID", tag.replace("LicenseRef-", ""), None),
        ("missing", "", None),
        ("suffix", tag.replace("1.4", "1.4.invalid"), None),
        ("other namespace", tag.replace("LicenseRef-", "DocumentRef-x:LicenseRef-"), None),
        ("double prefix", tag.replace("LicenseRef-", "LicenseRef-LicenseRef-"), None),
        ("expression", tag.replace("\n", " OR MIT\n"), None),
        ("Unicode digits", tag.replace("1.4", "１.４"), None),
        ("duplicate", tag + tag, None),
        ("contradictory", tag + tag.replace("1.4", "1.0"), None),
        ("valid and malformed", tag + "SPDX-License-Identifier: unknown\n", None),
        ("malformed and valid", "SPDX-License-Identifier: unknown\n" + tag, None),
        ("indented duplicate field", tag + "  SPDX-License-Identifier: LicenseRef-ACD-1.4\n", None),
        ("later malformed field", tag + "SPDX-License-Identifier : LicenseRef-ACD-1.4\n", None),
        ("prose is not a tag", "Use `SPDX-License-Identifier: LicenseRef-ACD-1.0` in examples.\n" + tag, "ACD-1.4"),
    ]
    bad = []
    for label, text, expected in cases:
        match = applied_acd_match(text)
        got = match[1] if match else None
        if got != expected:
            bad.append(f"{label}: {got!r} != {expected!r}")
    return bad
