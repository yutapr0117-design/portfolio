#!/usr/bin/env python3
"""census_license_review_archive.py — `license-review` の**全期間**から、提出の分布を数える道具

**なぜ在るか。** ドシエが持っていた提出の統計は、**33 か月**（決議）と **44 か月**（スレッド）の
窓で測ったものだった。**`license-review` のアーカイブは 2007-12 から在る。**
**#87 の規律** —— *「名称検索は下限であって全数調査ではない」* —— **を、窓の側にも当てる。**

**この道具が答える 2 つの問い。**

1. **提出はどれくらい engagement を得るのか**（返信ゼロの基準率・通数の中央値）。
   **我々の沈黙を読むには、率ではなく基準率が要る**（`against.md` #109）。
2. **我々の類型（公有化の献呈 / PD 等価）は、19 年で何回出たのか。**
   **#84（なぜもう一つ）と B2（採用 1 件）が依拠している参照クラスそのものである。**

**⚠ これは `license-review` の数である。** 我々の 2026-08-26 の投稿は **`license-discuss`** に
在るので、**この基準率を我々の沈黙に直接当ててはならない。** 別のリストの別の母集団である。

**CI には入れない（意図的）。** 199 か月分の取得が要る。
`verify_dossier_quotations.py` / `measure_list_verbosity.py` と同じく手で回す道具。

使い方:
    python3 .github/scripts/census_license_review_archive.py --fetch    # 199 か月を取得して数える
環境変数 `ARCHIVE_CACHE`（既定 /tmp/arcfull）に月次 mbox を置く。**保存先は `rounds/` ではない**
（`rounds/` は「何と言われたか / 何と言ったか」の記録であって、読んだものの置き場ではない）。
"""
import argparse
import collections
import email.errors
import email.header
import email.parser
import os
import re
import statistics
import sys
import urllib.request

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
BASE = "https://lists.opensource.org/pipermail/license-review_lists.opensource.org/"
CACHE = os.environ.get("ARCHIVE_CACHE", "/tmp/arcfull")

# 件名が**承認依頼の形で始まる**ものだけを提出と数える。**メタ議論を落とすため** ——
# 緩い判定（件名のどこかに "submission" 等）は "recent submissions merit no action" のような
# 議論スレッドを拾い、返信ゼロ率を 16.5% へ押し上げる（実測）。厳しい判定では 10.1%。
STRICT = re.compile(
    r"^(for approval|request for approval|request for legacy approval|submission of"
    r"|submitting|official submission|approval request|license submission|for approval of)\b", re.I)
# 我々の類型。**名称で数えるのは下限**なので、件名に出ない提出は取りこぼす（#87）。
PD = re.compile(r"public.?domain|dedication|unlicense|CC0|0BSD|WTFPL|waiver|no.?rights", re.I)


def months():
    idx = urllib.request.urlopen(
        urllib.request.Request(BASE, headers={"User-Agent": UA}), timeout=60
    ).read().decode("utf-8", "replace")
    # index は `.txt.gz` へリンクしている。**`.txt` で探すと 0 件になる**（初版で実際にそうなった）。
    # 年と月で並べる。名前の辞書順では April が March より前に来て、各スレッドの「最初の月」と
    # 期間の端がずれた (件数は順序に依らないので、記録した数は変わらない・2026-11-08)。
    return sorted(set(re.findall(r'href="(\d{4}-[A-Z][a-z]+)\.txt\.gz"', idx)), key=_chrono)


_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"]


def _chrono(m):
    y, _, name = m.partition("-")
    if not re.fullmatch(r"\d{4}", y) or int(y) == 0 or name not in _MONTHS:
        raise ValueError(f"月次アーカイブ名を読めない: {m!r}")
    return (int(y), _MONTHS.index(name))


def message_subjects(blob):
    r"""mbox の各通のヘッダだけを読む。本文の Subject を別の通にしない。

    >>> sample = 'From a@example.org Thu Jan 1 00:00:00 2026\nSubject: For Approval:\n Example\n\nSubject: This is body text.\n'
    >>> message_subjects(sample)
    ['For Approval: Example']
    >>> message_subjects('Subject: A page is not an mbox\n\nBody')
    Traceback (most recent call last):
    ...
    ValueError: 月次アーカイブの mbox 境界を読めない
    >>> message_subjects('From a@example.org Thu Jan 1 00:00:00 2026\nFrom: a@example.org\n\nSubject: Quoted submission')
    Traceback (most recent call last):
    ...
    ValueError: 件名を一意に読めない通がある: 1
    """
    blob = blob.replace("\r\n", "\n").replace("\r", "\n")
    envelope = re.compile(r"^From .*\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b.*$", re.M)
    starts = list(envelope.finditer(blob))
    if not starts or blob[:starts[0].start()].strip():
        raise ValueError("月次アーカイブの mbox 境界を読めない")
    subjects = []
    for i, start in enumerate(starts):
        msg = blob[start.end() + 1:starts[i + 1].start() if i + 1 < len(starts) else len(blob)]
        head, boundary, _ = msg.partition("\n\n")
        if not boundary:
            raise ValueError(f"ヘッダと本文の境界が無い通がある: {i + 1}")
        parsed = email.parser.Parser().parsestr(head, headersonly=True)
        values = parsed.get_all("Subject", [])
        if len(values) != 1 or not values[0].strip():
            raise ValueError(f"件名を一意に読めない通がある: {i + 1}")
        subjects.append(" ".join(values[0].split()))
    return subjects


def load(ms, fetch):
    if not ms or len(set(ms)) != len(ms):
        raise ValueError("索引の月が空か重複している")
    for m in ms:
        _chrono(m)
    os.makedirs(CACHE, exist_ok=True)
    rows = []
    for m in ms:
        path = os.path.join(CACHE, m + ".txt")
        fetched = not os.path.exists(path)
        if fetched:
            if not fetch:
                raise ValueError(f"索引に在る月のキャッシュが無い: {m} (--fetch で取得)")
            with urllib.request.urlopen(
                urllib.request.Request(BASE + m + ".txt", headers={"User-Agent": UA}), timeout=90
            ) as response:
                blob = response.read().decode("utf-8", "replace")
        else:
            with open(path, encoding="utf-8", errors="replace") as fh:
                blob = fh.read()
        try:
            subjects = message_subjects(blob)
        except ValueError as exc:
            raise ValueError(f"{m}: {exc}") from exc
        if fetched:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(blob)  # 取得に成功し、通を読めた月だけを保存する。
        rows.extend((m, subject) for subject in subjects)
    return rows


def decode_words(s):
    """件名の encoded-word を復号する。

    **これを忘れると、同じスレッドが複数に割れる。** 2026-09-15 の初版はこれを欠いており、
    `license-discuss` では PUWL への返信が別スレッドへ落ちて「返信ゼロ」に見え、
    `license-review` では提出スレッドが 105 → 99 に、返信ゼロが 12 → 10 に見えた。
    **どちらも結論は変えなかったが、数は変えた。**

    >>> decode_words('=?utf-8?B?Rm9yIEFwcHJvdmFsOiBFeGFtcGxlIExpY2Vuc2U=?=')
    'For Approval: Example License'
    >>> decode_words('=?utf-8?q?For_App?= =?utf-8?q?roval=3A_Example?=')
    'For Approval: Example'
    >>> decode_words('=?iso-8859-1?q?For_Approval=3A_caf=E9?=')
    'For Approval: café'
    >>> decode_words('For Approval: Plain License')
    'For Approval: Plain License'
    """
    try:
        return str(email.header.make_header(email.header.decode_header(s)))
    except (ValueError, LookupError, email.errors.HeaderParseError):
        return s


def norm(s):
    s = decode_words(s)
    s = re.sub(r"^(Re:|Fwd:|\[License-review\]|\[EXTERNAL\]|\s)+", "", s, flags=re.I)
    return " ".join(s.replace("[License-review]", "").replace("[EXTERNAL]", "").split())


def main():
    if sys.argv[1:] == ["--self-test"]:
        cases = [("For approval: Test License", "For approval: Test License"),
                 ("=?UTF-8?B?Rm9yIGFwcHJvdmFsOiBUZXN0IExpY2Vuc2U=?=", "For approval: Test License"),
                 ("Re: =?UTF-8?B?Rm9yIGFwcHJvdmFsOiBUZXN0IExpY2Vuc2U=?=", "For approval: Test License"),
                 ("=?ISO-8859-1?Q?For_approval:_Caf=E9_License?=", "For approval: Café License"),
                 ("=?UTF-8?Q?For_approval:_Test_?=\n =?UTF-8?Q?License?=", "For approval: Test License")]
        for encoded, expected in cases:
            if norm(encoded) != expected:
                raise SystemExit(f"self-test failed: encoded subject split into another thread: {encoded!r}")
        print(f"self-test: {len(cases)} passed")
        return 0
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    args = ap.parse_args()
    try:
        ms = months()
        rows = load(ms, args.fetch)
    except (OSError, ValueError, email.errors.MessageError) as exc:
        print(f"STOP: 全期間の提出統計を測定できない: {exc}", file=sys.stderr)
        return 2
    if not rows:
        print("no messages — run with --fetch", file=sys.stderr)
        return 1
    th = collections.Counter()
    first = {}
    for mon, subj in rows:
        k = norm(subj)
        th[k] += 1
        first.setdefault(k, mon)
    span = sorted({m for m, _ in rows}, key=_chrono)
    print(f"span {span[0]} → {span[-1]}   months {len(span)}   messages {len(rows)}   threads {len(th)}")

    sub = [(k, th[k], first[k]) for k in th if STRICT.match(k)]
    zero = [s for s in sub if s[1] == 1]
    if sub:
        counts = [s[1] for s in sub]
        print(f"\n提出スレッド {len(sub)}   返信ゼロ {len(zero)} ({100*len(zero)/len(sub):.1f}%)"
              f"   中央値 {statistics.median(counts):.0f} 通   最大 {max(counts)}")
    else:
        print("\n提出スレッド 0   返信ゼロ率・中央値・最大値は算出不可 (提出の条件に合うスレッドが無い)")
    print("  ⚠ これは license-review の数である。我々の 2026-08-26 の投稿は license-discuss に在る。")

    pd = [s for s in th.items() if PD.search(s[0])]
    print(f"\n我々の類型に見えるスレッド（名称一致・**下限**）: {len(pd)}")
    for k, v in sorted(pd, key=lambda x: first[x[0]]):
        print(f"  {first[k]:16} {v:4} 通  {k[:88]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
