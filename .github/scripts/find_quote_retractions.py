#!/usr/bin/env python3
"""ドシエが引く発言のうち、同じ差出人が後で取り消した可能性があるものを洗い出す (手で回す道具・CI には入れない)。

    DOSSIER_ARCHIVE_CACHE=<月次アーカイブの場所> python3 .github/scripts/find_quote_retractions.py
    ... find_quote_retractions.py --concessions    # 鏡像: against.md が引く発言のあとの支持や譲歩

2026-11-06 に、不利な事実として 2 か月数えていた Piana 氏の発言を本人が同じ日に撤回していたと分かった。
掃引は "OSI requires" の語で探していたので、撤回の文を拾えなかった。ここは逆から探す。逐語引用をアーカイブの
メッセージへ解決し、同じ差出人の同じスレッドの後続メッセージに撤回の語があるものを出す。

出すのは候補である。撤回かどうかは人が読んで決める。**出なかったことは撤回が無かった証拠ではない**: アーカイブに
解決できない引用と、語の一覧に無い言い方は見ていない。解決できなかった件数も必ず出す。
"""
from __future__ import annotations

import datetime
import email.utils
import glob
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import is_against  # noqa: E402
from census_decision_statements import own_text  # noqa: E402
from verify_dossier_quotations import collect_quotes, norm  # noqa: E402

if sys.version_info < (3, 10):
    sys.exit("Python 3.10 or later is required")

CACHE = os.environ.get("DOSSIER_ARCHIVE_CACHE", str(Path.home() / "osi-archive-cache"))
WINDOW_DAYS = 45
RETRACT = re.compile(
    r"stand corrected|i was wrong|i(?:'m| am) wrong|i withdraw|i retract|(?:bad|poor) choice of words|"
    r"my mistake|my error|my bad|i misspoke|i misread|i misunderstood|i take (?:that|it) back|"
    r"i was mistaken|that was wrong|should have said|scratch that|mea culpa|correct myself|"
    r"correction to my|i was incorrect|i got that wrong|ignore my", re.I)
# 鏡像 (2026-11-06・portfolio-00 の提案): 不利な事実が引く発言のあとに、同じ人が支持や譲歩を述べていないか。
#   不利な側だけ後続を読むと、有利な記録を落とす向きに偏る。語が一般的なので against.md に絞る。
CONCEDE = re.compile(
    r"\bi agree\b|you(?:'re| are) right|fair point|good point|no objection|^\s*\+1\s*$|\+1 (?:from me|to)\b|works for me|"
    r"i(?:'m| am) (?:fine|ok|okay|happy) with|i support\b|sounds good|addresses my|i(?:'m| am) satisfied", re.I | re.M)
SPLIT = re.compile(r"^From \S+ at \S+\s+\w{3} \w{3}\s+\d+ [\d:]+ \d{4}$", re.M)


def header(raw: str, name: str) -> str:
    m = re.search(rf"^{name}: (.*(?:\n[ \t].*)*)", raw, re.M)
    return " ".join(m.group(1).split()) if m else ""


def thread(subject: str) -> str:
    s = re.sub(r"\[[^\]]*\]", " ", subject)
    s = re.sub(r"(?i)\b(re|fwd?):", " ", s)
    return " ".join(s.lower().split())


def load() -> list[dict]:
    messages = []
    for path in sorted(glob.glob(os.path.join(CACHE, "*.txt"))):
        text = Path(path).read_text(encoding="utf-8", errors="replace")
        marks = [m.start() for m in SPLIT.finditer(text)] + [len(text)]
        for a, b in zip(marks, marks[1:]):
            raw = text[a:b]
            head, _, body = raw.partition("\n\n")
            try:
                when = email.utils.parsedate_to_datetime(header(head, "Date"))
                when = when.replace(tzinfo=None) if when else None
            except (TypeError, ValueError):
                when = None
            own = own_text(body)
            messages.append({"sender": header(head, "From").split("(")[0].strip().lower(),
                             "name": (re.search(r"\((.*)\)", header(head, "From")) or [None, "?"])[1],
                             "when": when, "thread": thread(header(head, "Subject")),
                             "subject": header(head, "Subject"), "file": os.path.basename(path),
                             "own": own, "n": norm(own)})
    return messages


def voice_selftest_errors() -> list[str]:
    """引用だけにある原発言・撤回・譲歩を外側の送り手へ帰属させない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    quote = "The original claim contains enough words to locate reliably."
    cases = [
        ("own withdrawal", quote, "I retract this position.", False, 1, 1),
        ("angle quotation", quote, "> I retract this position.", False, 1, 0),
        ("pipe quotation", quote, "| I retract this position.", False, 1, 0),
        ("indented pipe", quote, "  | I retract this position.", False, 1, 0),
        ("Outlook quotation", quote, "-----Original Message-----\nI retract this position.", False, 1, 0),
        ("attachment", quote, "-------------- next part --------------\nI retract this position.", False, 1, 0),
        ("own reply after quote", quote, "| Other person's words.\nI retract this position.", False, 1, 1),
        ("quoted original", "| " + quote, "I retract this position.", False, 0, 0),
        ("own concession", quote, "I agree with this position.", True, 1, 1),
        ("quoted concession", quote, "| I agree with this position.", True, 1, 0),
    ]
    bad = []
    for label, first, second, concessions, resolved, wanted in cases:
        with tempfile.TemporaryDirectory() as td:
            rows = []
            for day, body in ((1, first), (2, second)):
                rows.append(f"From author at example.test  Mon Jan  {day} 00:00:00 2024\n"
                            f"From: author at example.test (Author)\nDate: {day} Jan 2024 00:00:00 +0000\n"
                            f"Subject: Example approval\n\n{body}\n\n")
            Path(td, "license-review-2024-January.txt").write_text("".join(rows), encoding="utf-8")
            argv = ["find_quote_retractions.py"] + (["--concessions"] if concessions else [])
            with patch.dict(main.__globals__, CACHE=td, collect_quotes=lambda _root: {quote: {"ACD-1.0.against.md:1"}}), \
                    patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()) as out:
                rc = main()
            want = f"# quotes resolved to a message: {resolved} / not resolved: {1 - resolved} / candidates: {wanted}\n"
            if rc != 0 or want not in out.getvalue():
                bad.append(label)
    return bad


def main() -> int:
    if "--self-test-voices" in sys.argv:
        issues = voice_selftest_errors()
        for issue in issues:
            print("FAIL:", issue)
        print(f"self-test-voices: {10 - len(issues)}/10 passed")
        return bool(issues)
    messages = load()
    if not messages:
        print(f"No archive messages in {CACHE}. Set DOSSIER_ARCHIVE_CACHE.")
        return 2
    print(f"# messages {len(messages)} from {CACHE}")
    by_thread: dict[str, list[dict]] = {}
    for m in messages:
        by_thread.setdefault(m["thread"], []).append(m)
    concessions = "--concessions" in sys.argv
    pattern = CONCEDE if concessions else RETRACT
    quotes = collect_quotes(".")
    if concessions:
        # register の全 file (分けた日に 2 つ目を外さない・2026-11-15 の分割の予行)
        quotes = {q: p for q, p in quotes.items() if any(is_against(x.split(":", 1)[0]) for x in p)}
    resolved, unresolved, hits, seen = 0, 0, 0, set()
    for q, places in quotes.items():
        where = ", ".join(sorted(places)[:3])
        # 省略記号を挟む引用は最も長い断片で探す。全文では見つからない。
        nq = max((norm(x) for x in re.split(r"\.{3}|…|\[[^\]]*\]", q)), key=len)
        if len(nq.split()) < 5:
            continue
        src = [m for m in messages if nq in m["n"]]
        if not src:
            unresolved += 1
            continue
        resolved += 1
        m0 = min(src, key=lambda m: m["when"] or datetime.datetime.max)
        for later in by_thread.get(m0["thread"], []):
            if later is m0 or later["sender"] != m0["sender"] or not later["when"] or not m0["when"]:
                continue
            days = (later["when"] - m0["when"]).total_seconds() / 86400
            if not 0 <= days <= WINDOW_DAYS:
                continue
            for r in pattern.finditer(later["own"]):
                key = (m0["file"], m0["sender"], later["when"], r.group(0).lower())
                if key in seen:
                    continue
                seen.add(key)
                hits += 1
                ctx = " ".join(later["own"][max(0, r.start() - 160):r.end() + 160].split())
                print(f"\n## {m0['name']} / {later['when']:%Y-%m-%d %H:%M} / {m0['subject'][:70]}")
                print(f"- quoted in: {where}")
                print(f"- quoted text: {q[:150]}")
                print(f"- later ({days:.1f} days): ...{ctx}...")
    print(f"\n# quotes resolved to a message: {resolved} / not resolved: {unresolved} / candidates: {hits}")
    print("# A candidate is for a person to read. No candidate is not proof of no retraction.")
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'find_quote_retractions.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
