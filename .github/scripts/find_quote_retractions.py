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
from email import policy
from email.errors import ObsoleteHeaderDefect
from email.parser import HeaderParser
import email.utils
import glob
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import is_against  # noqa: E402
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
    values = re.findall(rf"^{re.escape(name)}:[ \t]*([^\n]*(?:\n[ \t]+[^\n]*)*)", raw, re.M | re.I)
    if len(values) > 1:
        raise ValueError(f"duplicate {name} header")
    return " ".join(values[0].split()) if values else ""


def sender_mailbox(value: str) -> str:
    """表示名から同一人物と推測せず、一意な mailbox を読む。domain だけ大小を畳む。"""
    pipermail = re.fullmatch(r"([^\s()<>@]+) at ([^\s()<>@]+)(?:\s+\(.*\))?", value)
    if pipermail:
        value = f"{pipermail[1]}@{pipermail[2]}"
    field = HeaderParser(policy=policy.default).parsestr(f"From: {value}\n\n")["From"]
    if (any(not isinstance(d, ObsoleteHeaderDefect) for d in field.defects)
            or len(field.addresses) != 1):
        raise ValueError("From does not identify exactly one mailbox")
    address = field.addresses[0]
    if not address.username or not address.domain:
        raise ValueError("From does not identify exactly one mailbox")
    return f"{address.username}@{address.domain.lower()}"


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
            own = "\n".join(l for l in body.splitlines() if not l.lstrip().startswith(">"))
            try:
                sender = sender_mailbox(header(head, "From"))
            except ValueError as exc:
                raise ValueError(f"{os.path.basename(path)} at offset {a}: {exc}") from exc
            messages.append({"sender": sender,
                             "name": (re.search(r"\((.*)\)", header(head, "From")) or [None, "?"])[1],
                             "when": when, "thread": thread(header(head, "Subject")),
                             "subject": header(head, "Subject"), "file": os.path.basename(path),
                             "own": own, "n": norm(own)})
    return messages


def main() -> int:
    try:
        messages = load()
    except (OSError, ValueError) as exc:
        print(f"STOP: cannot identify archive senders: {exc}", file=sys.stderr)
        return 2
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


def sender_selftest() -> int:
    """実 main の両モードで同じ mailbox と別人・壊れたヘッダを一時 mbox から照合する。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    quote = "The original claim contains enough words to locate reliably"
    cases = (("pipermail names", "From: author at example.org (Old)", "From: author at example.org (New)", 0, 1),
             ("display names", "From: Old Name <author@example.org>", "From: New Name <author@example.org>", 0, 1),
             ("formats", "From: author at example.org (Author)", "From: Author <author@example.org>", 0, 1),
             ("lowercase", "from: author@example.org", "from: other@example.org", 0, 0),
             ("no space", "From:author@example.org", "From:other@example.org", 0, 0),
             ("comment names", 'From: "Alex (Author)" <author@example.org>', 'From: "Alex (Other)" <other@example.org>', 0, 0),
             ("folded", "From:\n author@example.org", "From:\n other@example.org", 0, 0),
             ("different mailbox", "From: Author <author@example.org>", "From: Author <other@example.org>", 0, 0),
             ("domain case", "From: Author <author@EXAMPLE.ORG>", "From: Author <author@example.org>", 0, 1),
             ("local case", "From: Author <Author@example.org>", "From: Author <author@example.org>", 0, 0),
             ("missing", "", "", 2, None),
             ("duplicate", "From: author@example.org\nFrom: other@example.org", "From: author@example.org", 2, None),
             ("no mailbox", "From: Author", "From: Author", 2, None))
    bad = []

    def message(day, sender, body):
        return (f"From author at example.org Mon Nov 30 00:00:00 2026\n{sender}\n"
                f"Date: {day} Nov 2026 12:00:00 +0000\nSubject: Example review\n\n{body}\n\n")

    for label, first, later, wanted, candidates in cases:
        for concessions in (False, True):
            with tempfile.TemporaryDirectory() as directory:
                reply = "I agree." if concessions else "I withdraw my earlier statement."
                Path(directory, "license-review-2026-November.txt").write_text(
                    message("29", first, quote) + message("30", later, reply), encoding="utf-8")
                out, err = io.StringIO(), io.StringIO()
                with (patch.dict(globals(), CACHE=directory, collect_quotes=lambda _root: {quote: {"ACD-1.0.against.md:1"}}),
                      patch.object(sys, "argv", [__file__, *(["--concessions"] if concessions else [])]),
                      contextlib.redirect_stdout(out), contextlib.redirect_stderr(err)):
                    code = main()
                good = (f"/ candidates: {candidates}\n" in out.getvalue() if candidates is not None
                        else "/ candidates:" not in out.getvalue() and "cannot identify archive senders" in err.getvalue())
                if code != wanted or not good:
                    bad.append(f"{label} ({'concessions' if concessions else 'retractions'}): {code}")
    print(f"sender self-test: {2 * len(cases) - len(bad)} passed" + (f"; failures: {bad}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-sender"]:
        raise SystemExit(sender_selftest())
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'find_quote_retractions.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
