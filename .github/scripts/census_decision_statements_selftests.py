#!/usr/bin/env python3
"""census_decision_statements_selftests.py — census_decision_statements.py の自己検査 (一覧の読める形・noreview の会話の切り方) の合成対照。

census_decision_statements.py から分けた (2026-12-02・adopt-rest-A の束・Check 365 の 1,000 行の手前)。関数の中身は変えていない。
census は同じ名の薄い包み紙でこの module へ委譲するので、Check 498 (h2) の `inventory_selftest_errors` と
`census_decision_statements.py --self-test-noreview` (Check 489) はそのまま動く。
"""
from __future__ import annotations

import datetime
import email.utils
import json
import pathlib
import sys

_main = sys.modules.get("__main__")
if getattr(_main, "__file__", None) and str(_main.__file__).endswith("census_decision_statements.py"):
    _host = _main
else:
    import census_decision_statements as _host
FP_LINE = _host.FP_LINE
definition_fingerprint = _host.definition_fingerprint
split_file_for = _host.split_file_for
split_files = _host.split_files
reading_inventory_problems = _host.reading_inventory_problems
noreview = _host.noreview


def inventory_selftest_errors():
    """一覧の消失・古い定義・壊れた行を未読0に見せないための対照。"""
    import tempfile
    failures = []
    for case in ("valid", "missing", "empty", "stale", "blank-stamp", "duplicate-stamp", "bad-date", "bad-row", "wrong-shard", "duplicate-row"):
        with tempfile.TemporaryDirectory() as td:
            base = pathlib.Path(td)
            for stem in ("THREAD-CANDIDATES", "READ-THREADS"):
                for date in ("2009-01-01", "2011-01-01"):
                    head = f"{FP_LINE}{definition_fingerprint()}\n" if stem == "THREAD-CANDIDATES" else "# read\n"
                    split_file_for(stem, date, base).write_text(head + f"{date}\tExample conversation\n", encoding="utf-8")
            path = split_file_for("THREAD-CANDIDATES", "2009", base)
            content = path.read_text(encoding="utf-8")
            if case == "missing":
                path.unlink()
            elif case == "empty":
                for p in split_files("THREAD-CANDIDATES", base):
                    p.write_text(f"{FP_LINE}{definition_fingerprint()}\n", encoding="utf-8")
            elif case != "valid":
                changes = {"stale": content.replace(definition_fingerprint(), "old"),
                           "blank-stamp": f"{FP_LINE}\n2009-01-01\tExample conversation\n",
                           "duplicate-stamp": content + f"{FP_LINE}{definition_fingerprint()}\n",
                           "bad-date": content.replace("2009-01-01", "2009-02-30"),
                           "bad-row": content + "not a row\n",
                           "wrong-shard": content.replace("2009-01-01", "2012-01-01"),
                           "duplicate-row": content + "2009-01-01\tExample conversation\n"}
                path.write_text(changes[case], encoding="utf-8")
            if bool(reading_inventory_problems(base)) != (case != "valid"):
                failures.append(f"inventory self-test: {case}")
            if case == "valid":
                # 読了時刻は会話を識別する鍵に含めない。診断の種類も照らす。
                read_path = split_file_for("READ-THREADS", "2011", base)
                row = "2011-01-01\tExample conversation"
                early, late = row + "\t2011-01-02T10:00Z", row + "\t2011-01-02T10:20:05Z"
                duplicate = "同じ会話が重複"
                for name, rows, reason in (
                    ("timed", [early], None),
                    ("different start", [early, late.replace("2011-01-01", "2011-01-02")], None),
                    ("tab in subject", [early, row + "\tupdate\t2011-01-02T10:00Z"], None),
                    ("early then late", [early, late], duplicate),
                    ("late then early", [late, early], duplicate),
                    ("legacy and timed", [row, early], duplicate),
                    ("empty subject", ["2011-01-01\t\t2011-01-02T10:00Z"], "日付と件名"),
                    ("invalid clock", [early.replace("10:00", "25:00")], "読了時刻"),
                    ("invalid date", [late.replace("01-02T", "02-29T")], "読了時刻"),
                ):
                    read_path.write_text("\n".join(rows) + "\n", encoding="utf-8")
                    issues = reading_inventory_problems(base)
                    ok = not issues if reason is None else len(issues) == 1 and reason in issues[0]
                    if not ok:
                        failures.append(f"inventory self-test: {name}: {issues}")
    return failures


def noreview_conversation_selftest_errors():
    """一時mboxの12対照。本文は全て合成で、実在の提出のレビュー状況を証明しない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    title, ordinary, absent = "License for approval", "Please review the submitted licence.", "No legal review."
    def row(date, sender, body=ordinary, subject=title, list_name="license-review"):
        return date, sender, body, subject, list_name
    first = row("2026-01-01T00:00:00+00:00", "first")
    # 最初の2組の件名と日付は READ-THREADS の記録から取り、本文と差出人は合成した。
    cases = (
        ("later year", [row("2001-07-24", "first"), row("2008-03-27", "later", absent)], 2, ["later"]),
        ("same title reused", [row("2011-05-24", "first", subject="FOR APPROVAL - Python License Changes"),
                              row("2011-08-28", "later", absent, "FOR APPROVAL - Python License Changes")], 2, ["later"]),
        ("reply only", [first, row("2026-01-02", "reply", absent, "Re: " + title)], 1, []),
        ("continuing conversation", [first, row("2026-03-22", "bridge"), row("2026-06-10", "reply", absent)], 1, []),
        ("exactly ninety days", [first, row("2026-04-01", "reply", absent)], 1, []),
        ("over ninety days", [first, row("2026-04-01T00:00:01+00:00", "later", absent)], 2, ["later"]),
        ("message order", [row("2026-01-02", "reply", absent), first], 1, []),
        ("discuss cannot bridge review", [first, row("2026-03-22", "discuss", list_name="license-discuss"),
                                           row("2026-06-10", "later", absent)], 2, ["later"]),
        ("timezone boundary", [first, row("2026-04-01T00:00:01+01:00", "reply", absent)], 1, []),
        ("separate subjects", [row("2026-01-01", "alpha", absent, "Alpha for approval"),
                               row("2026-01-02", "beta", absent, "Beta for approval")], 2, ["alpha", "beta"]),
        ("unknown chronology", [first, row("invalid", "unknown", absent)], None, []),
        ("quoted statement", [first, row("2026-06-10", "later", "> No legal review.")], 2, []),
    )
    errors = []
    for label, rows, count, expected in cases:
        with tempfile.TemporaryDirectory() as directory:
            cache = pathlib.Path(directory)
            for date, sender, body, subject, list_name in rows:
                when = datetime.datetime.fromisoformat(date) if date != "invalid" else datetime.datetime(2026, 1, 1)
                when = when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)
                date_header = email.utils.format_datetime(when) if date != "invalid" else date
                message = (f"From {sender} at example.org  {when:%a %b %d %H:%M:%S %Y}\n"
                           f"From: {sender}\nDate: {date_header}\nSubject: {subject}\n\n{body}\n\n")
                with (cache / f"{list_name}-{when:%Y-%B}.txt").open("a", encoding="utf-8") as stream:
                    stream.write(message)
            out = cache / "result.json"
            out.write_text("untouched", encoding="utf-8")
            stopped = None
            with patch.dict(noreview.__globals__, CACHE=cache), contextlib.redirect_stdout(io.StringIO()) as stdout:
                try:
                    noreview(out)
                except SystemExit as exc:
                    stopped = str(exc)
            if count is None:
                passed = bool(stopped and stopped.startswith("STOP:")) and out.read_text() == "untouched"
            else:
                passed = (stopped is None and f"submissions (first messages) {count};" in stdout.getvalue()
                          and [item["from"] for item in json.loads(out.read_text())] == expected)
            if not passed:
                errors.append(label)
    return errors
