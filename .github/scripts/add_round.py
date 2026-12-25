#!/usr/bin/env python3
"""add_round.py — 公開アーカイブの月の写しから通を切り出し、LICENSES/rounds/ に受領文を 1 ファイル置く一式。

**なぜ在るか (2026-11-15・2f の依頼)**: 2f は受領文を 1 日に 15 回ほど手で置き、2 回ずれた。件名の折り返し
(`Subject: … reinvention\\n dilemma`) で照合が外れ、Date の先頭の空白 (" 2 Sep") でも外れた。一式は 5 段で、どれも
機械にできる: (1) 通の切り出しとヘッダ、(2) 行数の止め (1,000 行で止め・800 行で警告)、(3) docs/files の mirror の雛形、
(4) rounds/ の在庫表 (年の帯ごとの分冊 INVENTORY-*.md) へ日付の位置で 1 行差し込む、(5) ドシエの語数・件数 (sync_stated_counts.py が実測から書き直す)。

**切り出し**: pipermail の月の写しを `From <addr>  <曜日> <月> …` の区切りで通に分け、件名は折り返しをつないでから
`[License-discuss]` / `Re:` を外して照らす。Date は空白を 1 つにつぶしてから部分一致で照らす。通の本文は 1 byte も
変えずにそのまま書く (`----- begin verbatim -----` より下は無改変・rounds/README の規約)。

**書くもの**: `LICENSES/rounds/<YYYY-MM>-<list>-<slug>-observed.txt` (既に在れば止まる)、mirror doc、在庫表 (分冊) の 1 行。
最後に git add して `sync_stated_counts.py --apply` を回す (ドシエに書かれた語数・件数の同期)。--dry-run は何も書かない。

使い方:
    python3 .github/scripts/add_round.py --list license-discuss --month 2024-March \\
        --subject "Blue OakModel License and the license reinvention" --sender "Bruce Perens" --count 1 \\
        --slug blue-oak-reinvention --position "Not addressed to us. Observed. The message is kept whole." \\
        --what "…から … 氏の 1 通を無改変で置いた。…" --why "`ACD-1.0.review-readings.md` §1.217 の一次資料として置く。" \\
        --row "**観測（…から 1 通・…）**" [--date "15 Mar 2024"] [--dry-run]
環境変数 DOSSIER_ARCHIVE_CACHE (既定 ~/osi-archive-cache) に月の写しを置く。
"""
from __future__ import annotations

import argparse
import datetime
import email.header
import email.utils
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from census_decision_statements import own_text
from _lib_mbox_envelope import ENVELOPE

ROOT = Path(__file__).resolve().parents[2]
ROUNDS = ROOT / "LICENSES" / "rounds"
SEP = ENVELOPE
MONTHS = "January February March April May June July August September October November December".split()


def messages(text: str) -> list[str]:
    starts = [m.start() for m in SEP.finditer(text)]
    return [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]


def read_messages(path: Path) -> list[str]:
    """改行と未復号の bytes を保って読む。保存する通へ universal-newline 変換をかけない。"""
    with path.open(encoding="utf-8", errors="surrogateescape", newline="") as source:
        return messages(source.read())


def header(msg: str, name: str) -> str:
    r"""照合するヘッダだけは改行を正規化する。通の原文には書き戻さない。

    >>> header('Subject: Fixture\r\n evidence\r\n\r\nBody', 'Subject')
    'Fixture evidence'
    """
    head = msg.replace("\r\n", "\n").split("\n\n", 1)[0]
    m = re.search(rf"^{name}: (.*(?:\n[ \t].*)*)", head, re.M)
    return " ".join(m.group(1).split()) if m else ""


def subject_core(s: str) -> str:
    # MIME 符号化の件名 (=?utf-8?q?…?=) を復号してから照らす (2f の落とし穴 (4))
    try:
        s = str(email.header.make_header(email.header.decode_header(s)))
    except Exception:  # noqa: BLE001 —— 復号できない件名はそのまま照らす
        pass
    # 外すのはリストの札 ([License-discuss] / [License-review]) だけ。角括弧の中身を全部消すと、
    #   "resolving ambiguities in OSD [was Re: For Approval: License Zero Reciprocal …]" の [was Re: …] まで消え、
    #   元の件名で探せなかった (2026-11-15・2f の観測・Phipps 2017-10-25)
    s = re.sub(r"\[License-[^\]]*\]", "", s, flags=re.I)
    while True:
        t = re.sub(r"^\s*(?:re|fwd?|aw)\s*:\s*", "", s, flags=re.I)
        if t == s:
            return " ".join(s.split())
        s = t


def date_matches(msg: str, day, hhmm) -> bool:
    """--date の 1 つ (日付と、あれば時刻) が、この通の Date 見出しに合うか。時刻は見出しの現地時刻で比べる。"""
    if msg_date(msg) != day:
        return False
    if hhmm is None:
        return True
    try:
        return email.utils.parsedate_to_datetime(header(msg, "Date")).strftime("%H:%M:%S" if hhmm.count(":") == 2 else "%H:%M") == hhmm
    except (TypeError, ValueError):
        return False


def msg_date(msg: str):
    """通の Date を日付に (読めなければ None)。"""
    try:
        return email.utils.parsedate_to_datetime(header(msg, "Date")).date()
    except (TypeError, ValueError, IndexError):
        return None


def own(msg: str) -> str:
    r"""引用・添付を除いた本人の本文を空白で正規化したもの (本文の決め手 --needle を当てる先・2f の落とし穴 (3))。
    保存する通そのものは変えない。照合の前にだけ CRLF を LF へ畳む。

    >>> own('Subject: Test\r\n\r\nOwn words.\r\n  > Other person.\r\n\t> More quoted words.\r\n')
    'Own words.'
    """
    msg = msg.replace("\r\n", "\n")
    body = msg.split("\n\n", 1)[1] if "\n\n" in msg else ""
    return " ".join(own_text(body).split())


def sender_matches(msg: str, names: list[str]) -> bool:
    """表示名の符号化を復号して照らす。保存する msg は変更しない。

    >>> sender_matches('From: a@example.org (=?UTF-8?Q?Christoph_R=C3=B6th?=)', ['Christoph Röth'])
    True
    >>> sender_matches('From: a@example.org (=?utf-8?B?QW5kcmVhcyBOZXR0c3Ryw6R0ZXI=?=)', ['Andreas Nettsträter'])
    True
    >>> sender_matches('From: a@example.org (=?iso-8859-1?Q?Andreas_Nettstr=E4ter?=)', ['Andreas Nettsträter'])
    True
    >>> sender_matches('From: a@example.org (Plain Name)', ['plain name'])
    True
    >>> sender_matches('From: a@example.org (Plain Name)', ['b@example.org'])
    False
    >>> sender_matches('From: a@example.org (=?unknown?Q?Name?=)', ['a@example.org'])
    True
    >>> sender_matches('From: a@example.org (Plain Name)', [])
    True
    """
    from census_decision_statements import decode_sender
    sender = decode_sender(header(msg, "From")).casefold()
    return not names or any(name.casefold() in sender for name in names)


def source_copy_dates(sources: list[Path]) -> tuple[str, str]:
    """全入力の写しの更新日時を UTC で残す。mtime は HTTP 取得日時の証明ではない。"""
    stamps = [(p.name, datetime.datetime.fromtimestamp(p.stat().st_mtime, datetime.timezone.utc)
               .isoformat(timespec="seconds").replace("+00:00", "Z")) for p in sources]
    days = sorted({stamp[:10] for _name, stamp in stamps})
    span = days[0] if len(days) == 1 else f"{days[0]}..{days[-1]}"
    return span, "; ".join(f"{name}={stamp}" for name, stamp in sorted(stamps))


def source_dates_selftest() -> int:
    """複数月の古い写しを、先頭入力の新しい日付で上書きしないための対照。"""
    import tempfile
    cases = (("single", ("2026-09-01T12:00:00",), "2026-09-01"),
             ("same-day", ("2026-09-01T12:00:00", "2026-09-01T16:00:00"), "2026-09-01"),
             ("new-first", ("2026-11-30T12:00:00", "2026-09-01T12:00:00"), "2026-09-01..2026-11-30"),
             ("old-first", ("2026-09-01T12:00:00", "2026-11-30T12:00:00"), "2026-09-01..2026-11-30"),
             ("utc-boundary", ("2026-09-01T23:59:59", "2026-09-02T00:00:00"), "2026-09-01..2026-09-02"))
    bad = []
    with tempfile.TemporaryDirectory() as td:
        for label, stamps, expected in cases:
            paths = [Path(td) / f"source-{i}.txt" for i in range(len(stamps))]
            for path, stamp in zip(paths, stamps):
                path.write_text("synthetic cache input", encoding="utf-8")
                epoch = datetime.datetime.fromisoformat(stamp).replace(tzinfo=datetime.timezone.utc).timestamp()
                os.utime(path, (epoch, epoch))
            span, detail = source_copy_dates(paths)
            if span != expected or any(f"{path.name}={stamp}Z" not in detail for path, stamp in zip(paths, stamps)):
                bad.append(label)
    print(f"source-copy-dates self-test: {len(cases) - len(bad)} passed / {len(cases)}")
    return 1 if bad else 0


def new_output_problem(out: Path, mirror: Path) -> str | None:
    """受領文と裏面の両方を、新規作成できる場合だけ先へ進む。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as directory:
    ...     for case in ('clean', 'record', 'mirror', 'record-link', 'mirror-link', 'record-dir', 'mirror-dir', 'missing-parent'):
    ...         root = Path(directory) / case
    ...         out, mirror = root / 'records' / 'message.txt', root / 'docs' / 'message.txt.md'
    ...         out.parent.mkdir(parents=True)
    ...         mirror.parent.mkdir()
    ...         if case in ('record', 'mirror'):
    ...             _ = (out if case == 'record' else mirror).write_text('existing annotation')
    ...         elif case.endswith('-link'):
    ...             (out if case == 'record-link' else mirror).symlink_to(root / 'absent')
    ...         elif case.endswith('-dir'):
    ...             (out if case == 'record-dir' else mirror).mkdir()
    ...         elif case == 'missing-parent':
    ...             mirror.parent.rmdir()
    ...         print((new_output_problem(out, mirror) is None) == (case == 'clean'))
    True
    True
    True
    True
    True
    True
    True
    True
    """
    for path in (out, mirror):
        if path.exists() or path.is_symlink():
            return f"既に在る出力先を上書きしない: {path}"
        if not path.parent.is_dir():
            return f"出力先の親ディレクトリが無い: {path.parent}"
    return None


def selection_header(thread: list[str], picked: list[str], query: str, regex: bool) -> str:
    r"""選択の来歴を名乗る。件名の部分一致を、先頭の1件名の会話だとは言い切らない。

    >>> first = 'Subject: Proposal accepted\n\nFirst body.\n'
    >>> second = 'Subject: Proposal rejected\n\nSecond body.\n'
    >>> note = selection_header([first, second], [second], 'Proposal', False)
    >>> note.splitlines()
    ['Messages: 1 selected from 2 subject-filter matches.', 'Subject-filter: literal "Proposal"', 'Selected-subjects: ["Proposal rejected"]']
    >>> selection_header([first, second], [first, second], 'Proposal.*', True).splitlines()[1:]
    ['Subject-filter: regex "Proposal.*"', 'Selected-subjects: ["Proposal accepted", "Proposal rejected"]']
    >>> reply = 'Subject: Re: [License-review] Proposal accepted\n\nReply.\n'
    >>> selection_header([first, reply], [first, reply], 'Proposal', False).splitlines()[-1]
    'Selected-subjects: ["Proposal accepted"]'
    >>> json.loads(selection_header([first], [first], 'a "quote"\ncontinued', False).splitlines()[1].split(': literal ', 1)[1])
    'a "quote"\ncontinued'
    """
    titles = list(dict.fromkeys(subject_core(header(message, "Subject")) for message in picked))
    return (f"Messages: {len(picked)} selected from {len(thread)} subject-filter matches.\n"
            f"Subject-filter: {'regex' if regex else 'literal'} {json.dumps(query)}\n"
            f"Selected-subjects: {json.dumps(titles)}\n")


def duplicate_months(months: list[str]) -> list[str]:
    """同じ月の入力を二度読んで通数と保存本文を二重化しない。

    >>> duplicate_months([])
    []
    >>> duplicate_months(["2026-November"])
    []
    >>> duplicate_months(["2026-November", "2026-December"])
    []
    >>> duplicate_months(["2026-November", "2026-November"])
    ['2026-November']
    >>> duplicate_months(["2026-November", "2026-December", "2026-November"])
    ['2026-November']
    >>> duplicate_months(["2026-December", "2026-November", "2026-December", "2026-November"])
    ['2026-December', '2026-November']
    """
    from collections import Counter
    return [month for month, count in Counter(months).items() if count > 1]


def selector_value(value: str) -> str:
    r"""Reject an empty condition without changing the meaning of a nonempty one.

    >>> [selector_value(value) for value in ('BSD + Patent', '.*', 'two  spaces')]
    ['BSD + Patent', '.*', 'two  spaces']
    >>> for value in ('', ' ', '\t\n'):
    ...     try:
    ...         selector_value(value)
    ...     except argparse.ArgumentTypeError:
    ...         print('rejected')
    rejected
    rejected
    rejected
    """
    if not value.strip():
        raise argparse.ArgumentTypeError("selection value must not be blank")
    return value


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        return self_test()
    if argv == ["--sender-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"sender self-test: {result.attempted - result.failed} passed / {result.failed} failed")
        return int(bool(result.failed))
    if argv == ["--output-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"output self-test: {result.attempted - result.failed} passed / {result.failed} failed")
        return int(bool(result.failed))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_git_guard import require_unambiguous_origin
    require_unambiguous_origin()  # origin/main が古い作業 branch に解決されないこと (2026-11-23)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for a in ("list", "slug", "position", "what", "why", "row"):
        ap.add_argument(f"--{a}", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--subject", type=selector_value, help="件名の一部 (文字どおり・空白の違いは無視)。'BSD + Patent' や 'C++' もそのまま書く")
    g.add_argument("--subject-regex", type=selector_value, help="件名の正規表現 (要るときだけ)")
    ap.add_argument("--count", type=int, help="選ばれる通の数。違えば止まる (同じ人・同じ日に複数の通がある会話で取り違えない)")
    ap.add_argument("--month", action="append", required=True, help="2024-March の形。会話が月をまたぐなら複数 (2f の落とし穴 (6))")
    ap.add_argument("--sender", action="append", type=selector_value, default=[])
    ap.add_argument("--date", action="append", default=[])
    ap.add_argument("--needle", action="append", type=selector_value, default=[], help="本文の決め手 (引用行を除いた本文の部分一致)")
    ap.add_argument("--dry-run", action="store_true")
    o = ap.parse_args(argv)
    if repeated := duplicate_months(o.month):
        print(f"STOP: --month が重複している: {repeated}。同じ月の写しを二度数えないよう、各月を一度だけ指定する")
        return 2
    cache = Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", Path.home() / "osi-archive-cache"))
    srcs = [cache / f"{o.list}-{m}.txt" for m in o.month]
    missing = [str(s) for s in srcs if not s.exists()]
    if missing:
        print(f"STOP: 月の写しが無い: {missing}")
        return 1
    year, mon = o.month[0].split("-")
    mm = f"{year}-{MONTHS.index(mon) + 1:02d}"
    out = ROUNDS / f"{mm}-{o.list}-{o.slug}-observed.txt"
    mirror = ROOT / "docs" / "files" / f"{out.relative_to(ROOT)}.md"
    problem = new_output_problem(out, mirror)
    if problem:
        print(f"STOP: {problem}")
        return 1
    # 件名は既定で文字どおりに照らす (2026-11-15・2f の検証: "BSD + Patent" を正規表現として読み 0 通で止まった)
    rx = re.compile(o.subject_regex if o.subject_regex else r"\s+".join(re.escape(w) for w in o.subject.split()), re.I)
    want_dates = set()  # (日付, 時刻 or None)。時刻つきは Date 見出しの現地時刻と秒まで (分までなら分まで) 比べる
    for d in o.date:  # Date は日付として比べる ("2 Sep 2015" の部分一致は "12 Sep 2015" にも当たった・2f の検証)
        # 時刻つき ("16 Mar 2008 13:57:10") も読む (2026-11-23・d7: 同じ日に同じ人の通が複数ある会話で止まった)
        for fmt in ("%d %b %Y", "%Y-%m-%d", "%d %B %Y", "%d %b %Y %H:%M:%S", "%d %b %Y %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
            try:
                _dt = datetime.datetime.strptime(" ".join(d.split()), fmt)
                want_dates.add((_dt.date(), _dt.strftime("%H:%M:%S" if fmt.endswith("%S") else "%H:%M") if "%H" in fmt else None))
                break
            except ValueError:
                continue
        else:
            print(f"STOP: --date を日付として読めない: {d!r} (例: '2 Sep 2015' / 2015-09-02 / '16 Mar 2008 13:57:10')")
            return 1
    thread = [m for s in srcs for m in read_messages(s)
              if rx.search(subject_core(header(m, "Subject")))]
    picked = [m for m in thread
              if sender_matches(m, o.sender)
              and (not want_dates or any(date_matches(m, d, tm) for d, tm in want_dates))
              and (not o.needle or any(n in own(m) for n in o.needle))]
    if not picked:
        print(f"STOP: 一致する通が無い (件名に一致 {len(thread)} 通・差出人・日付・本文の決め手で 0 通)")
        return 1
    if o.count is not None and len(picked) != o.count:
        print(f"STOP: 選ばれた通が {len(picked)} 通で --count {o.count} と違う。--needle / --date / --sender で絞る "
              "(同じ日に同じ人の通が複数あるなら、--needle に本文の決め手を渡すか、--date に下の時刻まで渡す):")
        for m in picked:
            print(f"  {header(m, 'Date')} | {header(m, 'From')} | {own(m)[:80]}")
        return 1
    senders = []
    for m in picked:
        name = re.sub(r"^.*\((.*)\)\s*$", r"\1", header(m, "From"))
        if name not in senders:
            senders.append(name)
    retrieved, source_dates = source_copy_dates(srcs)
    # 読んだ日と mirror の last-updated は UTC の日 (2026-12-19)。同じ行の Retrieved: が UTC の日付を名乗るので、
    #   手元 (JST) の日だと 0〜9 時に 1 行の中で時刻帯が混ざり、UTC でまだ来ていない日を書いていた
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    # 原本は無改変で連ねる。途中の通に LF が無いと、次の From 区切りが本文に連結される。
    for number, message in enumerate(picked[:-1], 1):
        if not message.endswith("\n"):
            print(f"STOP: 選択した通 {number} ({header(message, 'Date')}) に終端の LF が無い。"
                  "次の通の区切りを保てないため保存しない。原本へ改行を足さず、通を別ファイルへ分ける")
            return 1
    body = "".join(picked)
    text = (f"Source: OSI {o.list} public archive, {', '.join(m + '.txt' for m in o.month)}\n"
            f"Retrieved: {retrieved} (local-copy mtime dates in UTC, not an HTTP retrieval receipt; read {today})\n"
            f"Source-copy-mtimes-UTC: {source_dates}\n"
            + selection_header(thread, picked, o.subject_regex if o.subject_regex is not None else o.subject,
                               o.subject_regex is not None)
            +
            f"Senders: {', '.join(senders)}\n"
            f"Position: {o.position}\n\n----- begin verbatim -----\n" + body)
    lines = text.count("\n") + int(not text.endswith("\n"))
    if lines > 1000:
        print(f"STOP: {lines} 行で 1,000 行 (Check 365) を越える。--sender / --date で通を絞るか、2 分割して置く")
        return 1
    if lines > 800:
        print(f"警告: {lines} 行で 800 行 (早期警告) を越える")
    rel = out.relative_to(ROOT)
    doc = (f"---\nfile: {rel}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {today}\n"
           f"canonical-ref: LICENSES/rounds/README.md (置き方の規約)\n---\n\n# {rel}\n\n## What\n\n{o.what}\n\n## Why\n\n{o.why}\n\n"
           f"## How\n\n公開アーカイブのローカルの写しから {today} に切り出した（`add_round.py`）。先頭に最小限のヘッダを足し、"
           "`----- begin verbatim -----` より下は無改変である。\n\n## Constraints\n\n無改変保存の場所なので本文を直さない"
           "（`rounds/README.md`）。\n\n## Change impact\n\nこのファイルの通を引く節を直すときは、引用が本文に在るかを確かめる。\n\n"
           "## Audience-specific notes\n\n- **監査人**: 引用は元のアーカイブの月に当てて確かめられる。\n")
    # 在庫表は年の帯ごとの分冊 (2026-11-23・README が 800 行を越えた)。差し込みの規則は _lib_rounds_inventory が 1 つだけ持つ
    from _lib_rounds_inventory import insert_row
    row = f"| {mm} | `{o.list}` | {o.row} | `{out.name}` |"
    try:
        inv, at_line = insert_row(ROUNDS, mm, row, date_re=r"\d{4}-\d{2}", write=False)
    except ValueError as exc:
        print(f"STOP: 在庫の行を追加できない: {exc}")
        return 1
    print(f"{rel}: {len(picked)} 通 / 件名に一致 {len(thread)} 通・{lines} 行・差出人 {', '.join(senders)}")
    print(f"在庫表 ({inv.name}): {row[:100]}… を {at_line} 行目の後へ")
    if o.dry_run:
        print("dry-run: 何も書かない")
        return 0
    out.write_text(text, encoding="utf-8", errors="surrogateescape", newline="")
    mirror.write_text(doc, encoding="utf-8")
    insert_row(ROUNDS, mm, row, date_re=r"\d{4}-\d{2}")
    subprocess.run(["git", "add", str(out), str(mirror), str(inv)], cwd=ROOT, check=True)
    try:
        subprocess.run([sys.executable, str(ROOT / ".github/scripts/sync_stated_counts.py"), "--apply"], cwd=ROOT, check=True)
    except (subprocess.CalledProcessError, OSError) as exc:
        print(f"STOP: 受領文を置いた後の派生値の同期が完了しなかった: {exc}")
        print("途中の成果物は保存したまま (stage 済みのものを含む): " + ", ".join(str(p.relative_to(ROOT)) for p in (out, mirror, inv)))
        print("git diff / git diff --cached を確認し、同期を直してから verify する。受領文は重ねて作らない。")
        return 1
    print("書いた。引く節に §・逐語を書き、verify を回す")
    return 0


def self_test() -> int:
    """実gitのindexで、受領文と在庫の行が同じcommit候補になることを確かめる。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    from _lib_rounds_inventory import HEADER
    for dry in (False, True):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rounds = root / "LICENSES/rounds"
            rounds.mkdir(parents=True)
            (root / "docs/files/LICENSES/rounds").mkdir(parents=True)
            inventory = rounds / "INVENTORY-2020-onward.md"
            inventory.write_text(HEADER, encoding="utf-8")
            scripts = root / ".github/scripts"
            scripts.mkdir(parents=True)
            sync = scripts / "sync_stated_counts.py"
            sync.write_text("raise SystemExit(0)\n", encoding="utf-8")
            unrelated = root / "unrelated.txt"
            unrelated.write_text("before\n", encoding="utf-8")
            cache = root / "cache"
            cache.mkdir()
            (cache / "license-review-2026-November.txt").write_text(
                "From sender at example.org Mon Nov 30 12:00:00 2026\nFrom: sender at example.org (Reader)\n"
                "Date: Mon, 30 Nov 2026 12:00:00 +0000\nSubject: Fixture evidence\n\nSynthetic source passage.\n", encoding="utf-8")
            def git(*args):
                return subprocess.check_output(["git", "-c", "user.name=Round fixture", "-c", "user.email=round@example.invalid",
                                                "-c", "commit.gpgsign=false", *args], cwd=root, text=True).strip()
            git("init", "-q")
            git("add", str(inventory), str(sync), str(unrelated))
            git("commit", "-qm", "fixture baseline")
            unrelated.write_text("unrelated edit\n", encoding="utf-8")
            args = ["--list", "license-review", "--month", "2026-November", "--subject", "Fixture evidence", "--count", "1",
                    "--slug", "stage-fixture", "--position", "Observed", "--what", "Synthetic fixture", "--why", "Synthetic fixture",
                    "--row", "Synthetic fixture"] + (["--dry-run"] if dry else [])
            with patch.dict(os.environ, DOSSIER_ARCHIVE_CACHE=str(cache)), patch.dict(main.__globals__, ROOT=root, ROUNDS=rounds), \
                    patch("_lib_git_guard.require_unambiguous_origin"), contextlib.redirect_stdout(io.StringIO()):
                code = main(args)
            name = "2026-11-license-review-stage-fixture-observed.txt"
            staged = set(filter(None, git("diff", "-z", "--cached", "--name-only").split("\0")))
            expected = {f"LICENSES/rounds/{name}", f"docs/files/LICENSES/rounds/{name}.md", "LICENSES/rounds/INVENTORY-2020-onward.md"}
            if code or staged != (set() if dry else expected):
                raise SystemExit(f"self-test failed: staged evidence is incomplete or unrelated changes were staged: {staged}")
            if dry:
                if ((rounds / name).exists() or (root / f"docs/files/LICENSES/rounds/{name}.md").exists()
                        or inventory.read_text(encoding="utf-8") != HEADER):
                    raise SystemExit("self-test failed: dry-run wrote evidence")
            elif name not in git("show", ":LICENSES/rounds/INVENTORY-2020-onward.md"):
                raise SystemExit("self-test failed: inventory row is absent from the git index")
            if git("diff", "-z", "--name-only") != "unrelated.txt\0":
                raise SystemExit("self-test failed: unrelated unstaged edit was changed or staged")
    print("self-test: 2 passed")
    return 0


def round_write_selftest_errors() -> list[str]:
    """実gitと同期の子プロセスで、途中の受領文を一式完了と報告しないことを確かめる。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    from _lib_rounds_inventory import HEADER
    bad = []
    for sync_code, dry in ((0, False), (7, False), (7, True)):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rounds = root / "LICENSES/rounds"
            rounds.mkdir(parents=True)
            (root / "docs/files/LICENSES/rounds").mkdir(parents=True)
            inventory = rounds / "INVENTORY-2020-onward.md"
            inventory.write_text(HEADER, encoding="utf-8")
            scripts = root / ".github/scripts"
            scripts.mkdir(parents=True)
            sync = scripts / "sync_stated_counts.py"
            sync.write_text("from pathlib import Path\nPath('sync-ran').write_text('started')\n"
                            f"raise SystemExit({sync_code})\n", encoding="utf-8")
            def git(*args):
                return subprocess.run(["git", "-c", "user.name=Round fixture", "-c", "user.email=round@example.invalid",
                                       "-c", "commit.gpgsign=false", *args], cwd=root, text=True, capture_output=True, check=True)
            git("init", "--quiet")
            git("add", str(inventory), str(sync))
            git("commit", "--quiet", "-m", "fixture baseline")
            cache = root / "cache"
            cache.mkdir()
            (cache / "license-review-2026-November.txt").write_text(
                "From sender at example.org Mon Nov 30 12:00:00 2026\nFrom: sender at example.org (Reader)\n"
                "Date: Mon, 30 Nov 2026 12:00:00 +0000\nSubject: Fixture evidence\n\nSynthetic source passage.\n", encoding="utf-8")
            args = ["--list", "license-review", "--month", "2026-November", "--subject", "Fixture evidence", "--count", "1",
                    "--slug", "sync-fixture", "--position", "Observed", "--what", "Synthetic fixture", "--why", "Synthetic fixture",
                    "--row", "Synthetic fixture"] + (["--dry-run"] if dry else [])
            output = io.StringIO()
            with patch.dict(os.environ, DOSSIER_ARCHIVE_CACHE=str(cache)), patch.multiple(sys.modules[__name__], ROOT=root, ROUNDS=rounds), \
                    patch("_lib_git_guard.require_unambiguous_origin"), contextlib.redirect_stdout(output):
                code = main(args)
            expected = 1 if sync_code and not dry else 0
            name = "2026-11-license-review-sync-fixture-observed.txt"
            saved = [(rounds / name).exists(), (root / f"docs/files/LICENSES/rounds/{name}.md").exists()]
            if code != expected or (any(saved) if dry else not all(saved)) or (root / "sync-ran").exists() == dry:
                bad.append(f"round write self-test: sync={sync_code}, dry={dry}, rc={code}, saved={saved}")
            if not dry and name not in inventory.read_text(encoding="utf-8"):
                bad.append("round write did not retain the inventory row")
            if expected and ("STOP:" not in output.getvalue() or "途中の成果物" not in output.getvalue() or "書いた。" in output.getvalue()):
                bad.append("round synchronization failure was not reported as incomplete")
            if dry and (inventory.read_text(encoding="utf-8") != HEADER or git("diff", "-z", "--cached", "--name-only").stdout):
                bad.append("round dry-run changed inventory or staged evidence")
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-source-dates"]:
        sys.exit(source_dates_selftest())
    if sys.argv[1:] == ["--selection-self-test"]:
        import doctest
        tested = doctest.testmod()
        print(f"selection-self-test: {tested.attempted - tested.failed} passed, {tested.failed} failed")
        sys.exit(1 if tested.failed else 0)
    if sys.argv[1:] == ["--month-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"month self-test: {result.attempted - result.failed} passed")
        sys.exit(1 if result.failed else 0)
    if sys.argv[1:] == ["--selector-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"round selector self-test: {result.attempted - result.failed} passed")
        sys.exit(1 if result.failed else 0)
    sys.exit(main(sys.argv[1:]))
