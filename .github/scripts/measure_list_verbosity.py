#!/usr/bin/env python3
"""measure_list_verbosity.py — 我々のメールの長さと密度を、同じ窓の他の参加者と比べる道具

**なぜ在るか。** 2026-09-15、OSI の moderator が steward へ直接、我々のメールの長さと密度を
同じ 2 つのリストの他の参加者と比べるよう求めた（私信なので要約する・`rounds/README.md` の例外節）。

**この問いは測れる。** 測れる問いに散文で答えるのは、`REVIEWERS.md` が掲げる *check us* に反する。
**だから道具を置いて、誰でも同じ数を出せるようにした。**

**2 つの長さを分けて数えるのが要点である。**
  * **delivered** = **アーカイブに展開されて出る量**（本文 + 添付 + 引用）。
    **アーカイブを読む人が出会うのはこちらである。**
  * **inbox**     = **読み手の画面に出る本文だけ**（`next part` より前）。
    **⚠ 2026-09-17 訂正**: 初版はこの区別が無く、`delivered` を「inbox に届いた本文全体」と
    呼んでいた。**添付は本文ではない。**
  * **prose**     = その人が新しく書いた散文だけ（引用行・署名・フッタ・MIME の次パートを除く）。
    **「長い文章を書く人か」を見るのはこちらである。**
**片方だけで語ると、有利にも不利にも見せられる** —— 2026-08-26 の ACD 投稿は
**アーカイブ上 5,778 語 / 本文 867 語 / prose 867 語**である ——
**条文は本文に貼られたのではなく添付されていた**（本文自身が *"attached as ACD-1.0.txt"* と述べる）。
**どれも真だが答える問いが違う。**

密度の代理指標は **1 文あたりの語数**と **1 段落あたりの語数**。
文は句点・疑問符・感嘆符の後の空白で区切った非空の断片で、1〜2 語の短文も含める。
略語などを自然言語として解析するものではない。過去の数値は修正後の再測定値として使わない。**短い文・短い段落は
読みやすさの側**なので、「長い」と「密である」は別に測る。

**実アーカイブの計測は CI には入れない（意図的）。** 公開アーカイブの取得が要る。
`verify_dossier_quotations.py` / `measure_clause_clarity.py` と同じく、手で回す道具である。
本人の文を切り分ける合成対照だけは `--self-test-voices` で Check 489 が実行する。

使い方:
    python3 .github/scripts/measure_list_verbosity.py --fetch       # 既定の 3 か月を取得して測る
    python3 .github/scripts/measure_list_verbosity.py --months 2026-June,2026-July
環境変数 `LIST_CACHE`（既定 /tmp/arc2）にアーカイブを置く。
"""
import argparse
import collections
from email import policy
from email.errors import ObsoleteHeaderDefect
from email.parser import HeaderParser
import os
import re
import statistics
import sys
import urllib.request

from census_decision_statements import own_text

from _lib_archive_format import require_mbox

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
CACHE = os.environ.get("LIST_CACHE", "/tmp/arc2")
LISTS = ("license-review", "license-discuss")
DEFAULT_MONTHS = ("2026-July", "2026-August", "2026-September")
URL = "https://lists.opensource.org/pipermail/{}_lists.opensource.org/{}.txt"
# rounds/ の送信記録で確かめられる mailbox。表示名や符号化した名前は同一性の根拠にしない。
OUR_MAILBOXES = {"yuta.yokoi.r@gmail.com"}


def sender_mailbox(value):
    r"""pipermail の at 表記 / RFC の From を 1 つの mailbox にする。local-part は保存する。

    >>> sender_mailbox('yuta.yokoi.r at gmail.com (=?UTF-8?B?5qiq5LqV6ZuE5aSq?=)') in OUR_MAILBOXES
    True
    >>> sender_mailbox('Yuta Yokoi <yuta.yokoi.r@GMAIL.COM>')
    'yuta.yokoi.r@gmail.com'
    >>> sender_mailbox('Reviewer <not-yuta.yokoi.r@example.test>') in OUR_MAILBOXES
    False
    >>> sender_mailbox('yuta.yokoi <reviewer@example.test>') in OUR_MAILBOXES
    False
    >>> sender_mailbox('=?UTF-8?B?5qiq5LqV6ZuE5aSq?= <reviewer@example.test>') in OUR_MAILBOXES
    False
    >>> sender_mailbox('Reviewer\n <reviewer@EXAMPLE.TEST>') == sender_mailbox('Renamed <reviewer@example.test>')
    True
    >>> sender_mailbox('one@example.test, two@example.test')
    Traceback (most recent call last):
        ...
    ValueError: From does not identify exactly one mailbox
    """
    value = re.sub(r"\n[ \t]+", " ", value).strip()
    pipermail = re.fullmatch(r"([^\s()<>@]+) at ([^\s()<>@]+)(?:\s+\(.*\))?", value)
    if pipermail:
        value = f"{pipermail[1]}@{pipermail[2]}"
    header = HeaderParser(policy=policy.default).parsestr(f"From: {value}\n\n")["From"]
    if any(not isinstance(d, ObsoleteHeaderDefect) for d in header.defects) or len(header.addresses) != 1:
        raise ValueError("From does not identify exactly one mailbox")
    address = header.addresses[0]
    if not address.username or not address.domain:
        raise ValueError("From does not identify exactly one mailbox")
    return f"{address.username}@{address.domain.lower()}"


def fetch(months):
    os.makedirs(CACHE, exist_ok=True)
    for lst in LISTS:
        for mon in months:
            path = os.path.join(CACHE, f"{lst}-{mon}.txt")
            if os.path.exists(path):
                continue
            req = urllib.request.Request(URL.format(lst, mon), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
                require_mbox(data, URL.format(lst, mon))
                blob = data.decode("utf-8", "replace")
            with open(path, "w", encoding="utf-8") as out:
                out.write(blob)
            print("fetched", lst, mon, file=sys.stderr)


def split_parts(msg):
    r"""**3 つに分ける** —— body（読み手の画面に出る本文）/ attached（添付として届いたもの）/
    prose（その人が新しく書いた散文）。

    **⚠ 2026-09-17 の訂正。** 初版は `delivered` を「受け手の inbox に届いた本文全体」と
    呼び、**pipermail が `next part` の後ろへ展開した添付まで本文として数えていた。**
    実測すると 2026-08-26 の ACD 投稿は **本文 867 語 + 添付（ACD-1.0.txt）**で、
    アーカイブの 5,778 語は**アーカイブの見え方**であって受信箱の見え方ではない
    （本文自身が *"The complete license text is attached as ACD-1.0.txt."* と述べている）。
    **「届いた」と「アーカイブに出ている」を同じ語で呼んだのが誤り**で、その語を根拠に
    「8 月の投稿は長すぎた」と読んでいた。**添付は注意を要求する形が本文とは違う。**

    `delivered` は body+attached の合計として残す（アーカイブを読む人が出会う量であり、
    それも真の問いに答える）が、**どちらの数かを呼び分ける。**

    >>> split_parts('From: Example\n\nActual message words.\n-- \nLong signature words.')
    (7, 'Actual message words.', 7, 0)
    >>> split_parts('From: Example\n\n-------------- next part --------------\nAttachment only words.')
    (7, '', 0, 7)
    >>> split_parts('From: Example\n\nOrdinary message words.')
    (3, 'Ordinary message words.', 3, 0)
    >>> split_parts('From: Example\n\nText with -- inside remains.')[1]
    'Text with -- inside remains.'
    >>> split_parts('From: author\n\nOwn five words are here.\n  > quoted words')[1]
    'Own five words are here.'
    >>> split_parts('From: author\n\nOwn five words are here.\n-- \nSignature words')[1]
    'Own five words are here.'
    >>> split_parts('From: author\n\n-------------- next part --------------\nAttachment')[1:]
    ('', 0, 5)
    """
    body = msg.split("\n\n", 1)[1] if "\n\n" in msg else ""
    delivered = len(body.split())
    cut = body.find("-------------- next part")
    head = body[:cut] if cut >= 0 else body
    kept = []
    for line in own_text(head).split("\n"):
        s = line.rstrip()
        if s.lstrip().startswith(">"):
            continue
        if s == "--" or s.startswith("_______"):
            break
        if s.strip().startswith("----- "):
            break
        if re.match(r"^On .{5,80}wrote:$", s.strip()):
            continue
        if "The opinions expressed in this email" in s:
            break
        kept.append(s)
    inbox = len(head.split())          # 読み手の画面に出る本文だけ
    attached = delivered - inbox       # pipermail が展開した添付・スクラブ告知
    return delivered, "\n".join(kept).strip(), inbox, attached


def measure(months):
    rows = []
    for lst in LISTS:
        for mon in months:
            path = os.path.join(CACHE, f"{lst}-{mon}.txt")
            with open(path, encoding="utf-8", errors="replace") as source:
                blob = source.read()
            if not blob.startswith("From "):
                raise ValueError(f"{path}: mbox メッセージを読めない（空・不正な取得物）")
            messages = 0
            for msg in re.split(r"(?m)^From ", blob)[1:]:
                frm = re.search(r"^From:[ \t]*([^\n]*(?:\n[ \t]+[^\n]*)*)", msg.split("\n\n", 1)[0], re.M | re.I)
                if not frm:
                    continue
                messages += 1
                mailbox = sender_mailbox(frm.group(1))
                delivered, prose, inbox, attached = split_parts(msg)
                if len(prose.split()) < 5 and delivered < 20:
                    continue
                # 分子に数えた短い文も分母へ含める。全て短文なら 0 語/文、混在なら過大値になるのを防ぐ。
                sents = [x for x in re.split(r"(?<=[.!?])\s+", prose) if x.split()]
                paras = [p for p in re.split(r"\n\s*\n", prose) if p.strip()]
                words = len(prose.split())
                rows.append(dict(
                    list=lst, frm=frm.group(1), mailbox=mailbox, delivered=delivered, inbox=inbox,
                    attached=attached, prose=words,
                    date=(re.search(r"^Date: ([^\n]+)", msg, re.M).group(1)
                          if re.search(r"^Date: ([^\n]+)", msg, re.M) else ""),
                    wps=(words / len(sents) if sents else 0),
                    wpp=(words / len(paras) if paras else 0),
                    ours=mailbox in OUR_MAILBOXES))
            if not messages:
                raise ValueError(f"{path}: 差出人を持つ mbox メッセージがない")
    return rows


def density_selftest():
    """一時 mbox を measure へ渡し、短い文を分母だけから落とさないことを確認する。"""
    import tempfile
    from pathlib import Path
    global CACHE
    cases = (
        ("one-word", "No. No. No. No. No.", 1.0),
        ("two-words", "Not yet. Not now. Not again.", 2.0),
        ("mixed", "No. We cannot approve this proposal.", 3.0),
        ("ordinary", "We cannot approve this proposal.", 5.0),
        ("questions", "Why? Not yet! Please explain this choice.", 7 / 3),
        ("paragraphs", "No. No.\n\nWe cannot approve this proposal.", 7 / 3),
    )
    errors, previous = [], CACHE
    try:
        with tempfile.TemporaryDirectory() as td:
            CACHE = td
            for label, prose, want in cases:
                msg = ("From sender at example.invalid  Mon Nov 30 00:00:00 2026\n"
                       "From: sender at example.invalid (Sender)\n"
                       "Date: Mon, 30 Nov 2026 00:00:00 +0000\nSubject: Density control\n\n"
                       + prose + "\n")
                for lst in LISTS:
                    (Path(td) / f"{lst}-2026-November.txt").write_text(msg, encoding="utf-8")
                rows = measure(("2026-November",))
                if len(rows) != len(LISTS) or any(abs(row["wps"] - want) > 1e-12 for row in rows):
                    errors.append(f"{label}: {[row['wps'] for row in rows]} != {want}")
    finally:
        CACHE = previous
    for error in errors:
        print(error, file=sys.stderr)
    print(f"density self-test: {len(cases) - len(errors)} passed / {len(cases)}")
    return 1 if errors else 0


def voice_selftest_errors():
    """実mboxを計測し、引用を prose に入れず delivered / inbox は保つ。"""
    from pathlib import Path
    import tempfile
    from unittest.mock import patch
    own = "Own five words are here."
    cases = [
        ("normal", own, own),
        ("pipe", own + "\n| Quoted words are not mine.", own),
        ("indented pipe", own + "\n  | Quoted words are not mine.", own),
        ("angle", own + "\n> Quoted words are not mine.", own),
        ("long attribution", own + "\nOn " + "a long date " * 15 + "wrote:", own),
        ("Outlook", own + "\n-----Original Message-----\nQuoted words are not mine.", own),
        ("interleaved", own + "\n| Quoted words.\nI also wrote these words.", own + "\nI also wrote these words."),
        ("inline pipe", own + "\nI compare alpha | beta.", own + "\nI compare alpha | beta."),
        ("attachment", own + "\n-------------- next part --------------\nAttached words are not prose.", own),
    ]
    bad = []
    for label, body, expected in cases:
        with tempfile.TemporaryDirectory() as directory:
            # 自分の通は OUR_MAILBOXES の完全一致で決まる (main の判定)。表示名や似た local part では数えない
            ours_sender = next(iter(OUR_MAILBOXES)).replace("@", " at ")
            for lst, sender, text in [(LISTS[0], ours_sender, body),
                                      (LISTS[1], "someone at example.test", own)]:
                msg = ("From author at example.test  Mon Jan  1 00:00:00 2024\n"
                       f"From: {sender} (Author)\nDate: 1 Jan 2024 00:00:00 +0000\n\n{text}\n")
                Path(directory, f"{lst}-2024-January.txt").write_text(msg, encoding="utf-8")
            with patch.dict(measure.__globals__, CACHE=directory):
                rows = measure(("2024-January",))
            row = next((r for r in rows if r["ours"]), {})
            inbox = len(body.split("-------------- next part", 1)[0].split())
            delivered = len(body.split())
            if (row.get("prose"), row.get("inbox"), row.get("delivered"), row.get("attached")) != (
                    len(expected.split()), inbox, delivered, delivered - inbox):
                bad.append(label)
    return bad


def main():
    if "--self-test-voices" in sys.argv:
        issues = voice_selftest_errors()
        for issue in issues:
            print("FAIL:", issue)
        print(f"self-test-voices: {9 - len(issues)}/9 passed")
        return bool(issues)
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--self-test-density", action="store_true")
    ap.add_argument("--months", default=",".join(DEFAULT_MONTHS))
    ap.add_argument("--self-test", action="store_true", help="差出人の合成対照だけを実行する（取得しない）")
    args = ap.parse_args()
    if args.self_test:
        import doctest
        result = doctest.testmod()
        print(f"self-test: {result.attempted - result.failed} passed")
        return 1 if result.failed else 0
    if args.self_test_density:
        return density_selftest()
    months = tuple(m.strip() for m in args.months.split(",") if m.strip())
    if not months or len(set(months)) != len(months):
        print("STOP: --months には重複しない月を1つ以上指定する", file=sys.stderr)
        return 1
    try:
        if args.fetch:
            fetch(months)
        rows = measure(months)
    except (OSError, ValueError) as exc:
        print(f"STOP: 指定した全リスト・月の入力を読めない: {exc}", file=sys.stderr)
        return 1
    if not rows:
        print("STOP: 指定窓に測定対象のメッセージがない", file=sys.stderr)
        return 1
    ours = [r for r in rows if r["ours"]]
    oth = [r for r in rows if not r["ours"]]
    if not ours or not oth:
        print(f"STOP: 比較する両母集団が必要 (ours {len(ours)} / others {len(oth)})", file=sys.stderr)
        return 1
    med = lambda pop, k: statistics.median([r[k] for r in pop])
    pct = lambda v, k: 100 * sum(1 for x in sorted(r[k] for r in oth) if x < v) / len(oth)
    print(f"window: {', '.join(months)}   messages: {len(rows)} "
          f"(ours {len(ours)} / others {len(oth)})\n")
    print(f"{'':24}{'delivered':>12}{'prose':>10}{'words/sentence':>16}{'words/para':>12}")
    for label, pop in (("OURS   median", ours), ("OTHERS median", oth)):
        print(f"{label:24}{med(pop,'delivered'):>12.0f}{med(pop,'prose'):>10.0f}"
              f"{med(pop,'wps'):>16.1f}{med(pop,'wpp'):>12.1f}")
    print()
    print("our messages (percentile is against the other participants):")
    for r in sorted(ours, key=lambda x: -x["delivered"]):
        print(f"  {r['date'][:17]:19}{r['list']:17}"
              f"delivered={r['delivered']:5} ({pct(r['delivered'],'delivered'):4.1f}th)  "
              f"prose={r['prose']:5} ({pct(r['prose'],'prose'):4.1f}th)")
    tot = collections.Counter()
    cnt = collections.Counter()
    for r in rows:
        key = "OURS" if r["ours"] else r["mailbox"]
        tot[key] += r["prose"]
        cnt[key] += 1
    rank = sorted(tot.items(), key=lambda x: -x[1])
    ourrank = [i for i, (k, _) in enumerate(rank, 1) if k == "OURS"]
    total_words = sum(tot.values())
    prose_share = f"{100 * tot['OURS'] / total_words:.1f}%" if total_words else "n/a (no prose words)"
    print(f"\ntotal prose words per participant — our rank: "
          f"{ourrank[0] if ourrank and total_words else 'n/a'} of {len(rank)}   "
          f"share of all prose words: {prose_share}   "
          f"share of all messages: {100*cnt['OURS']/sum(cnt.values()):.1f}%")
    for i, (k, v) in enumerate(rank[:8], 1):
        print(f"  {i:>2} {k[:34]:36}{cnt[k]:>4} msgs{v:>8} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
