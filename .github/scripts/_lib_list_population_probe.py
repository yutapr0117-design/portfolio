"""メール量の比較が、長さの除外を隠して全投稿と名乗らないための合成対照。"""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch


def list_population_selftest(tool) -> tuple[int, list[str]]:
    """一時 mbox と実 CLI を使う。実 cache・通信・過去の測定値は使用しない。"""
    def message(ours, body):
        sender = "yuta.yokoi at example.invalid" if ours else "peer at example.invalid"
        return ("From fixture@example.invalid Mon Nov 30 00:00:00 2026\n"
                f"From: {sender}\nDate: Mon, 30 Nov 2026 00:00:00 +0000\n"
                f"Subject: Synthetic observation\n\n{body}\n\n")

    own, peer = [(True, " ".join(["own"] * 10))], [(False, " ".join(["peer"] * 40))]
    short = "Looks good."
    base = own + peer
    cases = [
        ("ordinary", base, 2, 0),
        ("short-peer", base + [(False, short)], 2, 1),
        ("short-ours", base + [(True, short)], 2, 1),
        ("both-excluded", base + [(False, short), (True, short)], 2, 2),
        ("prose-four", base + [(False, "one two three four")], 2, 1),
        ("prose-five", base + [(False, "one two three four five")], 3, 0),
        ("delivered-nineteen", base + [(False, "one two three four\n> " + " ".join(["quoted"] * 14))], 2, 1),
        ("delivered-twenty", base + [(False, "one two three four\n> " + " ".join(["quoted"] * 15))], 3, 0),
        ("empty-body", base + [(False, "")], 2, 1),
        ("only-short", [(True, short), (False, short)], 0, 2),
    ]
    problems = []
    with tempfile.TemporaryDirectory(prefix="acd-list-population-") as directory:
        month = "2026-November"
        with patch.object(tool, "CACHE", directory), patch.object(tool.urllib.request, "urlopen", side_effect=AssertionError("unexpected fetch")):
            for label, messages, eligible, excluded in cases:
                for index, name in enumerate(tool.LISTS):
                    contents = "".join(message(*item) for item in messages[index::len(tool.LISTS)])
                    (Path(directory) / f"{name}-{month}.txt").write_text(contents, encoding="utf-8")
                counts = {"parsed": 999, "eligible": 999, "excluded_short": 999}
                rows = tool.measure((month,), counts=counts)
                expected = {"parsed": len(messages), "eligible": eligible, "excluded_short": excluded}
                if counts != expected or len(rows) != eligible or tool.measure((month,)) != rows:
                    problems.append(f"{label}: population or list compatibility")
                    continue
                output, errors = io.StringIO(), io.StringIO()
                with patch.object(sys, "argv", ["measure_list_verbosity.py", "--months", month]), contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                    rc = tool.main()
                text = output.getvalue()
                expected_header = (f"parsed messages: {len(messages)}   eligible messages: {eligible}   "
                                   f"excluded short messages: {excluded}")
                valid = expected_header in text and "exclude prose < 5 AND delivered < 20" in text
                valid &= "share of all" not in text and rc == (0 if eligible else 1)
                if eligible:
                    valid &= "within eligible messages — our rank:" in text
                    valid &= "percentile is against other eligible messages" in text
                    valid &= "share of eligible messages:" in text and "share of prose words in eligible messages:" in text
                    if eligible == 2:
                        valid &= "share of eligible messages: 50.0%" in text
                        valid &= "share of prose words in eligible messages: 20.0%" in text
                else:
                    valid &= "no eligible messages measured" in errors.getvalue() and "OURS   median" not in text
                if not valid:
                    problems.append(f"{label}: CLI population scope")
    return len(cases), problems
