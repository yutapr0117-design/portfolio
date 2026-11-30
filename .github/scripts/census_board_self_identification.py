#!/usr/bin/env python3
"""送り手自身が OSI の理事・役員であると述べた行を、公開アーカイブの写しから送り手×月で数える。

**在任の下限の根拠だけに使う。在任の否定の根拠にはしない。** 署名の帯の役は本人の自己申告で、役の正式な記録
（理事会の議事録の名簿・理事会ページ）ではない。名乗っていない月が在任でなかったことにはならない（2008-07 の
Prabhakar 氏の 6 通は "-- Ernie P." だけで、前後の月は "OSI Board Observer" と署名していた）。
**CI には入れない・Check も作らない** —— 支えが出るのはドシエの窓の外の役の文 71 件のうち少数で、否定の根拠に
できないものは RED の基準にならない（2026-11-27・d7 が数え、7e が判断した）。

なぜ在るか: ドシエの「当時の理事」「当時の会長」の根拠は、repo では議事録の名簿（2025-06〜2026-06・
`rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt`）だけで、それより前の文は根拠を持てなかった。
理事会ページの過去の写しは取得の経路で拒否された（web.archive.org・2026-11-27）。この道具は、手元の写しの
本人の通（月の file と行）を根拠として指せるようにする。

使い方:
    DOSSIER_ARCHIVE_CACHE=<dir> python3 .github/scripts/census_board_self_identification.py [<名の正規表現>]
    python3 .github/scripts/census_board_self_identification.py --self-test

<dir> は `census_decision_statements.py` と同じ写し（`<list>-<YYYY>-<Month>.txt`）。既定は ~/osi-archive-cache。
出力は人ごと、役を述べた行ごとに「最初の月..最後の月 (通数) 行 [最初の写しの file]」。sig = 本文の末尾 12 行（署名の帯）、
body = それ以外。**body の行の多くは理事会への言及で、自己申告ではない**（"the OSI Board shares that belief"）。根拠に使うのは
sig の役の名乗りと、body のうち本人が役を述べた文（"in my capacity as a Board member"）だけで、読んで選ぶ。
引用の行と、Original Message / Forwarded message / Begin forwarded message の明示的な転送区切りより後は数えない。
送り手は外側の From ヘッダだけから読み、本文中の From を送り手にしない。
"""
from __future__ import annotations

import collections
import email.header
import email.utils
import os
import re
import sys
from pathlib import Path

from census_decision_statements import own_text

MON = {m: i for i, m in enumerate("January February March April May June July August September October November December".split(), 1)}
ROLE = re.compile(
    r"(OSI|Open Source Initiative)[^\n]{0,40}\b(Board|Director|Treasurer|Secretary|President|Vice[ -]President|General Manager|Executive Director)\b"
    r"|\b(Board (of Directors|member|Member|Director)|Director|Treasurer|Secretary|President|Chair(man)?)\b[^\n]{0,25}(OSI|Open Source Initiative)"
    r"|\b(I am|I'm|I was|as an?|speaking as)[^\n.]{0,20}(OSI )?(board member|director|member of the (OSI )?[Bb]oard)"
    r"|\bon the (OSI )?[Bb]oard\b"
    # 委員会の長の名乗りは OSI の語を伴わない。Nelson 氏の報告の冒頭 "I'm the chair of the license approval committee"
    # (2004〜2010) を初版は 1 通も拾わず、ドシエの「会長」の誤りの訂正 (#4264) で 7e が止めるまで見えなかった (2026-11-27)
    r"|\b(chair|chairman|chairperson)\b[^\n]{0,20}\b(licen[cs]e|licensing)\b[^\n]{0,25}\b[Cc]ommittee\b"
    r"|\b(licen[cs]e|licensing)\b[^\n]{0,25}\b[Cc]ommittee\b[^\n]{0,6}\b[Cc]hair")
MSG = re.compile(r"\n(?=From \S+ at \S+ +\w{3} \w{3} +\d+ )")


def own_lines(msg: str) -> list[str]:
    """通の本文のうち送り手自身の行 (引用、明示的転送、引用ヘッダブロックを除く)。

    "wrote:" で切らない: 行間に答える形では、本人の署名は引用の後ろに来る。"wrote:" で切った初版は、Prabhakar 氏の
    2008-03 の "L-D Moderator, OSI Board Observer" を落とした (2026-11-27)。引用導入行だけは除き、後続の本人の行は残す。明示的な転送・引用ヘッダブロックで切る。
    """
    body = msg.split("\n\n", 1)[1] if "\n\n" in msg else ""
    return own_text(body.split("-------------- next part", 1)[0]).split("\n")


def sender_name(head: str) -> str:
    """ヘッダだけから名前を復号する。本文で引用した From は本人の名前ではない。

    >>> sender_name('From: person at example.invalid (=?utf-8?b?SmFuZSBEb2U=?=)')
    'Jane Doe'
    >>> sender_name('From: "Jane Doe" <person@example.invalid>')
    'Jane Doe'
    >>> sender_name('From: person@example.invalid')
    'person@example.invalid'
    """
    head = head.split("\n\n", 1)[0]
    m = re.search(r"^From:[ \t]*(.*(?:\n[ \t].*)*)", head, re.M | re.I)
    if not m:
        return "?"
    raw = re.sub(r"\s+", " ", m.group(1)).strip()
    name, address = email.utils.parseaddr(raw)
    # MIME の表示名に含む comma 等を、アドレスの構文として再解釈しない。
    # Pipermail の at 表記がローカル部だけに切られる場合は、元の表示を保持する。
    display = name.strip() or (address if "@" in address else raw)
    try:
        return str(email.header.make_header(email.header.decode_header(display))).strip() or "?"
    except (LookupError, UnicodeError, ValueError):
        return display or "?"


def census(cache: Path) -> dict[str, list[tuple[str, str, str, str]]]:
    """{送り手: [(YYYY-MM, 写しの file 名, sig|body, 行)]}。"""
    rows: dict[str, list[tuple[str, str, str, str]]] = collections.defaultdict(list)
    for f in sorted(cache.glob("license-*-*.txt")):
        m = re.match(r"license-\w+-(\d{4})-(\w+)\.txt$", f.name)
        if not m or m.group(2) not in MON:
            continue
        month = f"{m.group(1)}-{MON[m.group(2)]:02d}"
        for msg in MSG.split(f.read_text(encoding="utf-8", errors="replace")):
            who = sender_name(msg.split("\n\n", 1)[0])
            lines = own_lines(msg)
            for i, ln in enumerate(lines):
                if ROLE.search(ln):
                    rows[who].append((month, f.name, "sig" if i >= len(lines) - 12 else "body", " ".join(ln.split())[:120]))
    return rows


def self_test() -> int:
    """架空の送り手と一時cacheだけで本人・引用・転送の境界を試す。"""
    import contextlib
    import io
    import json
    import tempfile
    from unittest.mock import patch
    import census_decision_statements as decisions
    fixtures = (
        ("pipermail", "From: ann at example.invalid (Ann Example)", "OSI Board Member", "Ann Example"),
        ("rfc", "From: Ann Example <ann@example.invalid>", "OSI Board Member", "Ann Example"),
        ("folded-mime", "From: =?utf-8?b?QW5uIEV4YW1wbGU=?=\n <ann@example.invalid>", "OSI Board Member", "Ann Example"),
        ("encoded-comma", "From: =?utf-8?q?Doe=2C_Jane?= <jane@example.invalid>", "OSI Board Member", "Doe, Jane"),
        ("quoted-comma", 'From: "Doe, Jane" <jane@example.invalid>', "OSI Board Member", "Doe, Jane"),
        ("encoded-parentheses", "From: =?utf-8?q?Ann_=28Team=29?= <ann@example.invalid>", "OSI Board Member", "Ann (Team)"),
        ("quoted-parentheses", 'From: "Ann (Team)" <ann@example.invalid>', "OSI Board Member", "Ann (Team)"),
        ("from-in-body", "Subject: No outer sender", "From: bob at example.invalid (Bob Example)\nOSI Board Member", "?"),
        ("gmail-forward", "From: ann at example.invalid (Ann Example)", "FYI\n---------- Forwarded message ---------\nFrom: Bob Example\nOSI Board Member", None),
        ("apple-forward", "From: Ann Example <ann@example.invalid>", "FYI\nBegin forwarded message:\nFrom: Bob Example\nOSI Board Member", None),
        ("outlook-forward", "From: Ann Example <ann@example.invalid>", "FYI\n-----original message-----\nOSI Board Member", None),
        ("quoted", "From: Ann Example <ann@example.invalid>", "   > OSI Board Member", None),
        ("quoted-bar", "From: Ann Example <ann@example.invalid>", "| OSI Board Member", None),
        ("inline-reply", "From: Ann Example <ann@example.invalid>", "Bob wrote:\n> OSI President\nMy response.\nAnn Example\nOSI Board Member", "Ann Example"),
        ("attachment", "From: Ann Example <ann@example.invalid>", "FYI\n-------------- next part --------------\nOSI Board Member", None),
        ("header-block", "From: Ann Example <ann@example.invalid>", "FYI\nFrom: Bob Example\nSent: Yesterday\nTo: List\nSubject: Reply\n\nOSI Board Member", None),
        ("wrote-attribution", "From: Ann Example <ann@example.invalid>", "OSI Board Member wrote:\n> Quoted statement.\nMy reply.", None),
        ("from-prose", "From: Ann Example <ann@example.invalid>", "From: a book\nThis is my explanation.\nOSI Board Member", "Ann Example"),
        ("incomplete-header", "From: Ann Example <ann@example.invalid>", "From: Other\nTo: List\nSubject: Example without date\nOSI Board Member", "Ann Example"),
        ("pipermail-mime", "From: ann at example.invalid (=?utf-8?b?QW5uIEV4YW1wbGU=?=)", "OSI Board Member", "Ann Example"),
    )
    errors = []
    with tempfile.TemporaryDirectory() as td:
        cache = Path(td)
        path = cache / "license-review-2026-November.txt"
        for label, header, body, expected in fixtures:
            path.write_text("From ann at example.invalid  Mon Nov 30 00:00:00 2026\n"
                            + header + "\nDate: Mon, 30 Nov 2026 00:00:00 +0000\n\n" + body + "\n", encoding="utf-8")
            got = census(cache)
            if (expected is None and got) or (expected is not None and (set(got) != {expected} or len(got[expected]) != 1)):
                errors.append(f"{label}: {dict(got)}")
        # rules() の実出力まで照らす。実在の cache・読了・候補一覧には触れない。
        phrase = "We cannot approve a licence without a complete legal review."
        rule_cases = (
            ("own-rule", phrase, 1),
            ("inline-rule", "Bob wrote:\n> " + phrase + "\nMy reply.\n" + phrase, 1),
            ("gmail-rule", "FYI\n---------- Forwarded message ---------\nFrom: Other\nDate: Mon, 30 Nov 2026 00:00:00 +0000\nSubject: Reply\n\n" + phrase, 0),
            ("apple-rule", "FYI\nBegin forwarded message:\nFrom: Other\nDate: Mon, 30 Nov 2026 00:00:00 +0000\nSubject: Reply\n\n" + phrase, 0),
            ("header-rule", "FYI\nFrom: Other\nSent: Yesterday\nTo: List\nSubject: Reply\n\n" + phrase, 0),
            ("quoted-rule", "> " + phrase, 0),
            ("bar-rule", "| " + phrase, 0),
            ("from-prose-rule", "From: a book\n" + phrase, 1),
        )
        for label, body, expected in rule_cases:
            path.write_text("From bruce at perens.com  Mon Nov 30 00:00:00 2026\n"
                            "From: bruce at perens.com (Bruce Perens)\n"
                            "Date: Mon, 30 Nov 2026 00:00:00 +0000\nSubject: Approval requirements\n\n"
                            + body + "\n", encoding="utf-8")
            dest = cache / "rules.json"
            with patch.object(decisions, "CACHE", cache), contextlib.redirect_stdout(io.StringIO()):
                decisions.rules(dest)
            found = json.loads(dest.read_text(encoding="utf-8"))
            if len(found) != expected or any(phrase not in row["sentence"] for row in found):
                errors.append(f"{label}: {found}")
    total = len(fixtures) + len(rule_cases)
    for error in errors:
        print(error, file=sys.stderr)
    print(f"self-test: {total - len(errors)} passed / {total}")
    return 1 if errors else 0


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if "--self-test" in argv:
        return self_test()
    cache = Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", Path.home() / "osi-archive-cache"))
    if not cache.is_dir():
        print(f"写しが無い: {cache}", file=sys.stderr)
        return 2
    name = re.compile(argv[0]) if argv else None
    rows = census(cache)
    for who in sorted(rows, key=lambda w: (-len(rows[w]), w)):
        if name and not name.search(who):
            continue
        print(f"## {who}")
        by = collections.defaultdict(list)
        for month, fname, kind, ln in rows[who]:
            by[(kind, ln)].append((month, fname))
        for (kind, ln), ms in sorted(by.items(), key=lambda x: min(x[1])):
            print(f"   {kind:4} {min(ms)[0]}..{max(ms)[0]} ({len(ms)}) {ln}  [{min(ms)[1]}]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
