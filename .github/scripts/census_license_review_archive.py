#!/usr/bin/env python3
"""census_license_review_archive.py — `license-review` の**全期間**から、提出の分布を数える道具

**なぜ在るか。** ドシエが持っていた提出の統計は、**33 か月**（決議）と **44 か月**（スレッド）の
窓で測ったものだった。**`license-review` のアーカイブは 2007-12 から在る。**
**#87 の規律** —— *「名称検索は下限であって全数調査ではない」* —— **を、窓の側にも当てる。**

**この道具が答える 2 つの問い。**

1. **承認依頼の形の件名群は何通から成るか**（1通だけの群の割合・通数の中央値）。
   沈黙を検討するために集めた比較材料だが、外部応答の有無を直接測るものではない（`against.md` #109）。
2. **我々の類型（公有化の献呈 / PD 等価）は、19 年で何回出たのか。**
   **#84（なぜもう一つ）と B2（採用 1 件）が依拠している参照クラスそのものである。**

集計単位は正規化した件名群で、通数が 1 の群を数える。差出人・返信先・時間の隔たりは使わず、
自己再投稿や同件名の別会話を区別しない。外部の返信の有無は測定しない。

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
import os
import quopri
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
    return (int(y), _MONTHS.index(name) if name in _MONTHS else 99)


def load(ms, fetch):
    os.makedirs(CACHE, exist_ok=True)
    rows, problems = [], []
    for m in ms:
        path = os.path.join(CACHE, m + ".txt")
        fresh = False
        if not os.path.exists(path):
            if not fetch:
                problems.append(f"{m}: cached month is missing (use --fetch)")
                continue
            try:
                blob = urllib.request.urlopen(
                    urllib.request.Request(BASE + m + ".txt", headers={"User-Agent": UA}),
                    timeout=90).read().decode("utf-8", "replace")
                fresh = True
            except Exception as exc:  # noqa: BLE001
                problems.append(f"{m}: fetch failed ({exc})")
                continue
        else:
            with open(path, encoding="utf-8", errors="replace") as source:
                blob = source.read()
        if not blob.startswith("From "):
            problems.append(f"{m}: input is not a monthly mbox")
            continue
        found = []
        for msg in re.split(r"\nFrom ", blob):
            header = re.split(r"\r?\n\r?\n", msg, maxsplit=1)[0]
            s = re.search(r"^Subject:[ \t]*([^\n]+(?:\n[ \t][^\n]+)*)", header, re.M | re.I)
            if s:
                found.append((m, " ".join(s.group(1).split())))
        if not found:
            problems.append(f"{m}: no message subjects could be read")
            continue
        if fresh:
            with open(path, "w", encoding="utf-8") as target:
                target.write(blob)
        rows.extend(found)
    if problems:
        raise RuntimeError("archive corpus is incomplete: " + "; ".join(problems))
    return rows


def decode_words(s):
    """件名の encoded-word を復号する。

    **これを忘れると、同じスレッドが複数に割れる。** 2026-09-15 の初版はこれを欠いており、
    `license-discuss` では PUWL への返信が別スレッドへ落ちて「返信ゼロ」に見え、
    `license-review` では提出スレッドが 105 → 99 に、返信ゼロが 12 → 10 に見えた。
    **どちらも結論は変えなかったが、数は変えた。**
    """
    def _q(m):
        try:
            return quopri.decodestring(m.group(1).replace("_", " ")).decode("utf-8", "replace")
        except Exception:  # noqa: BLE001
            return m.group(1)

    def _b(m):
        try:
            return base64.b64decode(m.group(1) + "===").decode("utf-8", "replace")
        except Exception:  # noqa: BLE001
            return m.group(1)

    s = re.sub(r"=\?[^?]+\?[qQ]\?([^?]*)\?=", _q, s)
    return re.sub(r"=\?[^?]+\?[bB]\?([^?]*)\?=", _b, s)


def norm(s):
    s = decode_words(s)
    s = re.sub(r"^(Re:|Fwd:|\[License-review\]|\[EXTERNAL\]|\s)+", "", s, flags=re.I)
    return " ".join(s.replace("[License-review]", "").replace("[EXTERNAL]", "").split())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    args = ap.parse_args()
    try:
        ms = months()
        rows = load(ms, args.fetch)
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}. No full-period result was calculated.", file=sys.stderr)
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
    print("定義: 正規化した件名群の通数。1通だけの群の割合であり、外部の返信の有無は測定しない。自己再投稿・同件名の別会話を区別しない。")
    print(f"span {span[0]} → {span[-1]}   months {len(span)}   messages {len(rows)}   subject_groups {len(th)}")

    sub = [(k, th[k], first[k]) for k in th if STRICT.match(k)]
    zero = [s for s in sub if s[1] == 1]
    counts = [s[1] for s in sub]
    print(f"\n承認依頼形の件名群 {len(sub)}   1通だけ {len(zero)} ({100*len(zero)/len(sub):.1f}%)"
          f"   中央値 {statistics.median(counts):.0f} 通   最大 {max(counts)}")
    print("  ⚠ これは license-review の件名群の数である。我々の 2026-08-26 の投稿は license-discuss に在る。")

    pd = [s for s in th.items() if PD.search(s[0])]
    print(f"\n我々の類型に見える件名群（名称一致・**下限**）: {len(pd)}")
    for k, v in sorted(pd, key=lambda x: first[x[0]]):
        print(f"  {first[k]:16} {v:4} 通  {k[:88]}")
    return 0


def self_test_corpus():
    import contextlib
    import io
    import pathlib
    import tempfile
    from unittest.mock import patch
    sample = "From sender@example.org Mon Nov 30 12:00:00 2026\nSubject: For approval: Example\n\nBody.\n"
    cases = [("complete", sample, False, None, 0), ("missing", None, False, None, 2),
             ("invalid", "<html>Unavailable</html>", False, None, 2),
             ("failed fetch", None, True, OSError("offline"), 2),
             ("HTML fetch", None, True, None, 2)]
    for label, second, fetch, error, want in cases:
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory)
            (path / "2026-October.txt").write_text(sample, encoding="utf-8")
            if second is not None:
                (path / "2026-November.txt").write_text(second, encoding="utf-8")
            with patch.dict(main.__globals__, CACHE=directory, months=lambda: ["2026-October", "2026-November"]), \
                    patch.object(sys, "argv", ["census_license_review_archive.py"] + (["--fetch"] if fetch else [])), \
                    patch("urllib.request.urlopen", return_value=io.BytesIO(b"<html>Unavailable</html>"), side_effect=error), \
                    contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
                code = main()
            if code != want or (want and "span " in out.getvalue()):
                raise SystemExit(f"self-test failed: {label} produced a full-period census")
            if label == "HTML fetch" and (path / "2026-November.txt").exists():
                raise SystemExit("self-test failed: invalid response was cached as an archive")
    print(f"self-test: {len(cases)} passed")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-corpus"]:
        sys.exit(self_test_corpus())
    sys.exit(main())
