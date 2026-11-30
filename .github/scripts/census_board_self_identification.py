#!/usr/bin/env python3
"""送り手自身が OSI の理事・役員であると述べた行を、公開アーカイブの写しから送り手×月で数える。

**在任の下限の根拠だけに使う。在任の否定の根拠にはしない。** 署名の帯の役は本人の自己申告で、役の正式な記録
（理事会の議事録の名簿・理事会ページ）ではない。名乗っていない月が在任でなかったことにはならない（2008-07 の
Prabhakar 氏の 6 通は "-- Ernie P." だけで、前後の月は "OSI Board Observer" と署名していた）。
**実アーカイブの集計は CI には入れない・役の在否を Check にしない** —— 支えが出るのはドシエの窓の外の役の文 71 件のうち少数で、否定の根拠に
できないものは RED の基準にならない（2026-11-27・d7 が数え、7e が判断した）。
通数の計算だけは、架空の通の対照を Check 489 で回す。

なぜ在るか: ドシエの「当時の理事」「当時の会長」の根拠は、repo では議事録の名簿（2025-06〜2026-06・
`rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt`）だけで、それより前の文は根拠を持てなかった。
理事会ページの過去の写しは取得の経路で拒否された（web.archive.org・2026-11-27）。この道具は、手元の写しの
本人の通（月の file と行）を根拠として指せるようにする。

使い方:
    DOSSIER_ARCHIVE_CACHE=<dir> python3 .github/scripts/census_board_self_identification.py [<名の正規表現>]
    python3 .github/scripts/census_board_self_identification.py --count-self-test
    python3 .github/scripts/census_board_self_identification.py --self-test-inputs

<dir> は `census_decision_statements.py` と同じ写し（`<list>-<YYYY>-<Month>.txt`）。既定は ~/osi-archive-cache。
出力は人ごと、役を述べた行ごとに「最初の月..最後の月 (通数) 行 [最初の写しの file]」。sig = 本文の末尾 12 行（署名の帯）、
通数は、同じ帯・同じ行を持つアーカイブ内の通の数。同じ通で同じ行が繰り返されても 1 通である。行は空白を揃えた全文で
区別し、120 字までの同じ書き出しで別の行を束ねない。複数の役名の行を持つ通は、各行に 1 通ずつ数えるので、行間の和は総通数ではない。
body = それ以外。**body の行の多くは理事会への言及で、自己申告ではない**（"the OSI Board shares that belief"）。根拠に使うのは
sig の役の名乗りと、body のうち本人が役を述べた文（"in my capacity as a Board member"）だけで、読んで選ぶ。
引用の行と、Original Message / Forwarded message / Begin forwarded message の明示的な転送区切りより後は数えない。
送り手は外側の From ヘッダだけから読み、本文中の From を送り手にしない。
対象月が無い・取得物が空やHTML・通の境界が読めない場合は終了2で止める。正常な通に役の行が無い場合とは分ける。
"""
from __future__ import annotations

import collections
import email.header
import email.utils
import os
import re
import sys
from pathlib import Path
from _lib_mbox_envelope import ENVELOPE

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
MSG = ENVELOPE  # 封筒の行全体 (通常アドレスと Mailman の at 形式・時差・水平空白・CRLF)。境界の読めない取得物は archive_messages が止める


def archive_messages(path: Path) -> list[str]:
    """読めない取得物を、役の行が0件だった月として扱わない。"""
    text = path.read_text(encoding="utf-8", errors="replace")
    starts = [m.start() for m in MSG.finditer(text)]
    if not starts or text[:starts[0]].strip():
        raise ValueError(f"{path.name}: mboxの開始を読めない (空・HTMLなどの取得物)")
    # 旧MSG.splitは次のFromの直前の改行を区切りとして除いた。末尾12行の署名帯も同じに保つ。
    messages = [text[a:(b - 1 if b < len(text) else b)] for a, b in zip(starts, starts[1:] + [len(text)])]
    for number, message in enumerate(messages, 1):
        if "\n\n" not in message:
            raise ValueError(f"{path.name}: {number}通目のヘッダと本文の境界を読めない")
    return messages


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
    """{送り手: [(YYYY-MM, 写しの file 名, sig|body, 行の全文)]}。同じ通内の同じ帯・行は 1 度だけ。"""
    rows: dict[str, list[tuple[str, str, str, str]]] = collections.defaultdict(list)
    months = []
    for f in sorted(cache.glob("license-*-*.txt")):
        m = re.match(r"license-\w+-(\d{4})-(\w+)\.txt$", f.name)
        if not m or m.group(2) not in MON:
            continue
        months.append((f, f"{m.group(1)}-{MON[m.group(2)]:02d}"))
    if not months:
        raise ValueError(f"{cache}: 対象の月次アーカイブが1件も無い (license-<list>-YYYY-Month.txt)")
    for f, month in months:
        for msg in archive_messages(f):
            who = sender_name(msg.split("\n\n", 1)[0])
            lines = own_lines(msg)
            seen = set()
            for i, ln in enumerate(lines):
                if ROLE.search(ln):
                    kind = "sig" if i >= len(lines) - 12 else "body"
                    line = " ".join(ln.split())
                    if (kind, line) not in seen:
                        rows[who].append((month, f.name, kind, line))
                        seen.add((kind, line))
    return rows


def message_count_selftest() -> int:
    """実 corpus を読まず、通と行の単位・全文の同一性・月の範囲を実 main 出力で照らす。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch

    def message(body, identity="one", who="Ann Example"):
        return (f"From ann at example.invalid  Mon Nov 30 00:00:00 2026\n"
                f"From: ann at example.invalid ({who})\n"
                f"Message-ID: <{identity}@example.invalid>\n\n{body}\n")

    role = "OSI Board Member"
    long_a = role + " " + "x" * 130 + " first role statement"
    long_b = role + " " + "x" * 130 + " second role statement"
    november = "license-review-2026-November.txt"

    def row(line, count=1, first="2026-11", last="2026-11", fname=november, kind="sig"):
        return f"   {kind:4} {first}..{last} ({count}) {line}  [{fname}]"

    cases = (
        ("one line", {november: message(role)}, ["## Ann Example", row(role)]),
        ("repeated line in one message", {november: message(role + "\n" + role)}, ["## Ann Example", row(role)]),
        ("same line with different spacing", {november: message(role + "\nOSI  Board Member")}, ["## Ann Example", row(role)]),
        ("two messages", {november: message(role) + message(role, "two")}, ["## Ann Example", row(role, 2)]),
        ("two messages with repetitions", {november: message(role + "\n" + role) + message(role + "\n" + role, "two")},
         ["## Ann Example", row(role, 2)]),
        ("two role lines in one message", {november: message(role + "\nOSI Treasurer")},
         ["## Ann Example", row(role), row("OSI Treasurer")]),
        ("same first 120 characters", {november: message(long_a + "\n" + long_b)},
         ["## Ann Example", row(long_a), row(long_b)]),
        ("first and last month", {november: message(role + "\n" + role),
                                  "license-review-2026-July.txt": message(role + "\n" + role, "earlier")},
         ["## Ann Example", row(role, 2, first="2026-07", fname="license-review-2026-July.txt")]),
        ("separate senders", {november: message(role) + message(role, "two", "Bea Example")},
         ["## Ann Example", row(role), "## Bea Example", row(role)]),
        ("body and signature groups", {november: message(role + "\n" + "ordinary line\n" * 13 + role)},
         ["## Ann Example", row(role, kind="body"), row(role)]),
        ("no role line", {november: message("An unrelated discussion.")}, []),
    )
    failures = []
    for label, files, expected in cases:
        with tempfile.TemporaryDirectory(prefix="acd-board-count-") as directory:
            for fname, text in files.items():
                (Path(directory) / fname).write_text(text, encoding="utf-8")
            output = io.StringIO()
            with patch.dict(os.environ, {"DOSSIER_ARCHIVE_CACHE": directory}), contextlib.redirect_stdout(output):
                code = main([])
            if code != 0 or output.getvalue().splitlines() != expected:
                failures.append(label)
    for label in failures:
        print(f"message count self-test failed: {label}", file=sys.stderr)
    print(f"message count self-test: {len(cases) - len(failures)} passed / {len(cases)}")
    return 1 if failures else 0


def input_self_test() -> int:
    """実CLIで入力失敗と正常な0件を対照する。実在のcacheは読まない。"""
    import subprocess
    import tempfile
    sample = ("From sender at example.invalid  Mon Nov 30 00:00:00 2026\n"
              "From: sender at example.invalid (Example Sender)\n"
              "Date: Mon, 30 Nov 2026 00:00:00 +0000\nSubject: Synthetic control\n\n")
    cases = ("role", "no-role", "filter", "no-cache", "no-month", "empty-month", "html", "truncated",
             "truncated-second", "unknown-month", "directory", "one-bad-month")
    failures = []
    for case in cases:
        with tempfile.TemporaryDirectory() as td:
            cache = Path(td) / "cache"
            cache.mkdir()
            path = cache / "license-review-2026-November.txt"
            path.write_text(sample + ("No role is stated here.\n" if case == "no-role" else "OSI Board Member\n"), encoding="utf-8")
            if case in ("no-cache", "no-month"):
                path.unlink()
                if case == "no-cache":
                    cache.rmdir()
            elif case == "empty-month":
                path.write_text("", encoding="utf-8")
            elif case == "html":
                path.write_text("<html>Archive retrieval failed.</html>\n", encoding="utf-8")
            elif case in ("truncated", "truncated-second"):
                prefix = path.read_text(encoding="utf-8") if case == "truncated-second" else ""
                path.write_text(prefix + sample.split("\n\n", 1)[0] + "\n", encoding="utf-8")
            elif case == "unknown-month":
                path.rename(cache / "license-review-2026-Unknown.txt")
            elif case == "directory":
                path.unlink()
                path.mkdir()
            elif case == "one-bad-month":
                (cache / "license-review-2026-October.txt").write_text("<html>Unavailable</html>\n", encoding="utf-8")
            args = [sys.executable, str(Path(__file__).resolve())] + (["No matching sender"] if case == "filter" else [])
            result = subprocess.run(args, capture_output=True, text=True, env={**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache)})
            if case in ("role", "no-role", "filter"):
                passed = result.returncode == 0 and not result.stderr and (("## Example Sender" in result.stdout) == (case == "role"))
            else:
                passed = result.returncode == 2 and not result.stdout and bool(result.stderr.strip())
            if not passed:
                failures.append(f"{case}: exit={result.returncode}, stdout={result.stdout[:100]!r}, stderr={result.stderr[:160]!r}")
    for failure in failures:
        print(failure, file=sys.stderr)
    print(f"archive-input self-test: {len(cases) - len(failures)} passed / {len(cases)}")
    return 1 if failures else 0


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
    if argv == ["--count-self-test"]:
        return message_count_selftest()
    if argv == ["--self-test-inputs"]:
        return input_self_test()
    if "--self-test" in argv:
        return self_test()
    cache = Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", Path.home() / "osi-archive-cache"))
    if not cache.is_dir():
        print(f"写しが無い: {cache}", file=sys.stderr)
        return 2
    name = re.compile(argv[0]) if argv else None
    try:
        rows = census(cache)
    except (OSError, ValueError) as exc:
        print(f"STOP: 役の自己申告を集計できない: {exc}", file=sys.stderr)
        return 2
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
