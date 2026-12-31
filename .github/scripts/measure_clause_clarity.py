#!/usr/bin/env python3
"""measure_clause_clarity.py — 文の長さと従属の重なりを、**方法を書いたうえで**測る道具

**なぜ在るか。** OSI の新規ライセンス基準では、文法・構文の明晰さは **基準 4** である
（https://opensource.org/licenses/review-process）。この道具は文長・長文率・従属の重なりを
再測定する代理指標で、**その数字は register の冒頭に出て、B3（長さ）の読みを支える。**
**2026-11-30 訂正:** 旧説明の「7 条は我々の側で確かめられ、8 条目の明晰さだけが判断」は
基準の番号と判断の範囲を取り違えていた。gap の十分性（基準 7）も OSI の判断に残り、
基準 8 は完全なライセンス本文を求める。文長の測定は、明晰さや他の基準への適合を認定しない。

**問題は数字ではなく、方法が書かれていなかったことだった。** 2026-09-14 の敵対的検証
（主張の種類 6）で `review-corpus.md` §1.70a の表を当たると、**文の切り方は記録されているのに
最後の 2 列（「うち列挙型」「うち従属節 2 つ以上」）の定義がどこにも無かった** ——
**定義の無い数字は再実行できない。**

**そして方法を書いて測り直すと、結論が反転する列があった。** 記録は ACD-1.0 の
「従属節 2 つ以上」を **0.0%** とし、そこから *「解析の負荷という意味では比較した中で最も軽い」*
と結論していた。本 script の定義（下記）では **61.1%** で、比較群の中でも高い側に来る。
**どちらが正しいかは決められない ——記録された方法が無いからである。**
**決められるのは「この結論は、方法を書いた指標では支持されない」ということだけ。**

**比較対象の外部取得は CI で行わない。** Check 489 では既存の起動確認と、外部取得を要しない
長文差分の自己対照と、合成応答を使う取得元の識別子の対照を行う。比較の原文を取得して行う再測定とは区別する。

定義（**この 3 つが、記録が欠いていたもの**）:
  * 文の切れ目 = `[.;:]` の後に空白を挟んで大文字・引用符・開き括弧・`数字.数字`・`数字. ` が来る位置。
    （条番号が本文と同じ行に続く形式を罰しないため。§1.70a の訂正で確定した条件）
  * 「列挙型」   = 45 語超の文のうち、カンマを 3 つ以上含むもの。
  * 「従属節 2 つ以上」= 45 語超の文のうち、従属節を導く語（which / that / where / when / if /
    because / unless / although / while / whether / who / whom / whose / provided that /
    to the extent that）が **2 回以上**現れるもの。
    **⚠ これは「入れ子」ではなく「2 回以上の出現」である。** 並列する 2 つの関係節も数える。
    **記録の 0.0% が「入れ子だけを数えた」結果である可能性は排除できない** ——
    だから本 script は記録を「誤り」とは言わず、**別の定義での値**を出す。

使い方:
    python3 .github/scripts/measure_clause_clarity.py --target-only  # 提出候補の条項だけ（外部取得・草案不要）
    python3 .github/scripts/measure_clause_clarity.py                # 手元のキャッシュで測る
    python3 .github/scripts/measure_clause_clarity.py --fetch        # 比較対象を SPDX から取得
    python3 .github/scripts/measure_clause_clarity.py --diff         # 作業中の草案と直前の確定版の差だけ (外部 fetch なし)

**--diff (2026-11-23・5e の依頼)**: 次版の方針「各変更は語数と 45 語超の割合の差を申告する」(1.5 の (B)) のために、
作業中の草案と直前の確定版の本文 (条項部分) を同じ定義で測り、語数・文数・45 語超の割合の差と、45 語超の文のうち
片側にだけ在るもの (新しく長くなった文・長くなくなった文) を出す。ACD 同士だけなので外部 fetch は要らない。
環境変数 `CLARITY_CACHE`（既定 /tmp/lic）に比較対象の本文を置く。
"""
import argparse
from collections import Counter
import os
import pathlib
import re
import statistics
import sys
import urllib.request

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
CACHE = os.environ.get("CLARITY_CACHE", "/tmp/lic")
PEERS = ["Apache-2.0", "MPL-2.0", "EPL-2.0", "OSL-3.0", "CDDL-1.0"]
SPDX = "https://spdx.org/licenses/{}.json"

SPLIT = re.compile(r'(?<=[.;:])\s+(?=[A-Z"(]|\d+\.\d|\d+\. )')
SUB = re.compile(r"\b(which|that|where|when|if|because|unless|although|while|whether"
                 r"|who|whom|whose|provided that|to the extent that)\b", re.I)


def sentences(text):
    """段落を保ったまま折り返しを解き、文へ割る。"""
    text = text.replace("\r", "")
    text = re.sub(r"\n{2,}", "\x00", text)
    text = text.replace("\n", " ").replace("\x00", "\n\n")
    out = []
    for para in text.split("\n\n"):
        para = re.sub(r"\s+", " ", para).strip()
        if para:
            out += [s.strip() for s in SPLIT.split(para) if len(s.strip().split()) > 2]
    return out


def row(name, text):
    ss = sentences(text)
    if not ss:
        raise ValueError(f"{name}: 測定できる文が無い")
    wl = [len(s.split()) for s in ss]
    lg = [s for s in ss if len(s.split()) > 45]
    enum = [s for s in lg if s.count(",") >= 3]
    two = [s for s in lg if len(SUB.findall(s)) >= 2]
    pct = lambda n: round(100 * n / len(lg), 1) if lg else 0.0
    return (name, len(ss), round(statistics.mean(wl), 1), statistics.median(wl), max(wl),
            round(100 * len(lg) / len(ss), 1), pct(len(enum)), pct(len(two)))


def body(text, start="1. DEFINITIONS", end="END OF TERMS"):
    """ACD の本文（条項部分）だけを取る。前文と末尾の注記は条文ではない。"""
    starts = list(re.finditer(r"^" + re.escape(start) + r"[^\S\n]*$", text, re.M))
    ends = list(re.finditer(r"^" + re.escape(end) + r"[^\S\n]*$", text, re.M))
    if len(starts) != 1 or len(ends) != 1 or starts[0].start() >= ends[0].start():
        raise ValueError("ACD の条項の開始・終了行を一意に確定できない")
    return text[starts[0].start():ends[0].start()]


def versions(here):
    """比較する草案を一意に選び、直前版は実在する確定本文から導く。"""
    lic = pathlib.Path(here, "LICENSES")
    drafts = [m[1] for p in lic.glob("ACD-*-DRAFT.txt")
              if (m := re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT.txt", p.name))
              and "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    fixed = sorted((m[1] for p in lic.glob("ACD-*.txt")
                    if (m := re.fullmatch(r"ACD-(\d+\.\d+).txt", p.name))), key=lambda v: tuple(map(int, v.split('.'))))
    if len(drafts) != 1 or not fixed:
        raise ValueError(f"作業中の草案または確定本文が定まらない: drafts={drafts}, fixed={fixed}")
    previous = [v for v in fixed if tuple(map(int, v.split('.'))) < tuple(map(int, drafts[0].split('.')))]
    if not previous:
        raise ValueError("草案より前の確定本文が無い")
    return drafts[0], previous[-1], fixed


def fetch_peers():
    os.makedirs(CACHE, exist_ok=True)
    import json
    for lid in PEERS:
        path = os.path.join(CACHE, lid + ".txt")
        if os.path.exists(path):
            continue
        req = urllib.request.Request(SPDX.format(lid), headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        # 要求した URL だけでは応答の帰属を確かめたことにならない。
        # 別 ID の本文を正しい名前のキャッシュへ保存すると、後の比較も誤った名前で続く。
        if not isinstance(data, dict) or data.get("licenseId") != lid:
            found = data.get("licenseId") if isinstance(data, dict) else None
            raise ValueError(f"{lid}: SPDX response identifies {found!r}, not the requested licence")
        if not isinstance(data, dict) or not isinstance(data.get("licenseText"), str) or not data["licenseText"].strip():
            raise ValueError(f"{lid}: SPDX 応答に本文が無い")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(data["licenseText"])
        print("fetched", lid, file=sys.stderr)


def long_sentence_changes(before, after):
    r"""長文の出現回数を保った差分。文の対応付けや、閾値を跨いだことの判定ではない。

    >>> long = " ".join(["word"] * 46) + "."
    >>> long_sentence_changes(long + "\n\n" + long, long) == ([(long, 1)], [])
    True
    >>> long_sentence_changes(long, long + "\n\n" + long) == ([], [(long, 1)])
    True
    >>> long_sentence_changes(long, long)
    ([], [])
    >>> long_sentence_changes("A short sentence.", "Another short sentence.")
    ([], [])
    >>> revised = long.replace("word", "term", 1)
    >>> gone, added = long_sentence_changes(long, revised)
    >>> gone == [(long, 1)] and added == [(revised, 1)]
    True
    >>> a, b = " ".join(["alpha"] * 46), " ".join(["beta"] * 46)
    >>> long_sentence_changes(b + "\n\n" + a, "")[0] == [(a, 1), (b, 1)]
    True
    """
    a = Counter(s for s in sentences(before) if len(s.split()) > 45)
    b = Counter(s for s in sentences(after) if len(s.split()) > 45)
    key = lambda item: (-len(item[0].split()), item[0])
    return sorted((a - b).items(), key=key), sorted((b - a).items(), key=key)


def submission_row(here):
    """提出資料の宣言・凍結値・Canonical text を照合した同じ本文の条項を測る。"""
    from verify_submission_message import expected_attachment
    target = expected_attachment(pathlib.Path(here))
    return row(target.version, body(target.body.decode("utf-8")))


def source_selftest():
    """実 --fetch の入出力で、別名の本文が比較表とキャッシュへ入らないことを確かめる。"""
    import contextlib
    import io
    import json
    import tempfile
    from unittest.mock import patch
    # 提出候補が最新の凍結版と違っても、取得時・キャッシュ利用時とも同じ行が一度だけ出る。
    target = submission_row(pathlib.Path(__file__).resolve().parents[2])
    expected_row = list(map(str, target))
    cases = (("correct", "correct"), ("different licence", "MIT"), ("missing ID", "missing"),
             ("null ID", None), ("numeric ID", 2), ("empty ID", ""), ("list ID", ["Apache-2.0"]),
             ("second wrong", "second"), ("cached", "cached"))
    failures = []
    for label, value in cases:
        with tempfile.TemporaryDirectory() as directory:
            cache = pathlib.Path(directory)
            expected = {lid: f"The comparison text for {lid} contains this distinct sentence." for lid in PEERS}
            if value == "cached":
                for lid, text in expected.items():
                    (cache / (lid + ".txt")).write_text(text, encoding="utf-8")
            calls = []

            def fetch(request, **_kwargs):
                lid = next(lid for lid in PEERS if request.full_url == SPDX.format(lid))
                calls.append(lid)
                data = {"licenseId": lid, "licenseText": expected[lid]}
                bad_lid = PEERS[1] if value == "second" else PEERS[0]
                if lid == bad_lid and value not in ("correct", "cached"):
                    if value == "missing":
                        del data["licenseId"]
                    else:
                        data["licenseId"] = "MIT" if value == "second" else value
                return io.BytesIO(json.dumps(data).encode("utf-8"))

            out, err, code = io.StringIO(), io.StringIO(), 0
            with (patch.dict(globals(), CACHE=directory), patch.object(urllib.request, "urlopen", fetch),
                  patch.object(sys, "argv", [__file__, "--fetch"]),
                  contextlib.redirect_stdout(out), contextlib.redirect_stderr(err)):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            table = "licence" in out.getvalue() and "sents" in out.getvalue()
            if value in ("correct", "cached"):
                good = code == 0 and table and all((cache / (lid + ".txt")).read_text(encoding="utf-8") == text
                                                   for lid, text in expected.items())
                matches = [ln.split() for ln in out.getvalue().splitlines() if ln.split()[:1] == [target[0]]]
                good = good and matches == [expected_row]
                if value == "cached":
                    good = good and not calls
            else:
                bad_lid = PEERS[1] if value == "second" else PEERS[0]
                good = code == 2 and not table and not (cache / (bad_lid + ".txt")).exists()
            if not good:
                failures.append(label)
    print(f"SPDX identity controls: {len(cases) - len(failures)}/{len(cases)} passed")
    if failures:
        print(failures, file=sys.stderr)
    return 1 if failures else 0


def diff(here):
    """作業中の草案と直前の確定版の差 (--diff)。返り値は表示した行の数 (テスト用)。"""
    _v, prev, _fixed = versions(here)
    texts = {}
    for name, path in ((f"ACD-{prev}", f"LICENSES/ACD-{prev}.txt"), (f"ACD-{_v} draft", f"LICENSES/ACD-{_v}-DRAFT.txt")):
        with open(os.path.join(here, path), encoding="utf-8") as fh:
            texts[name] = body(fh.read())
    (a_name, a), (b_name, b) = texts.items()
    ra, rb = row(a_name, a), row(b_name, b)
    wa, wb = len(a.split()), len(b.split())
    print("words = 条項部分 (1. DEFINITIONS 〜 END OF TERMS) の語数。草案冒頭の申告 (題名から) とは範囲が違う")
    print(f"{'':16}{'words':>7}{'sents':>7}{'mean':>7}{'45+%':>7}{'sub2%':>7}")
    for r, w in ((ra, wa), (rb, wb)):
        print(f"{r[0]:16}{w:>7}{r[1]:>7}{r[2]:>7}{r[5]:>7}{r[7]:>7}")
    print(f"{'diff':16}{wb - wa:>+7}{rb[1] - ra[1]:>+7}{round(rb[2] - ra[2], 1):>+7}{round(rb[5] - ra[5], 1):>+7}{round(rb[7] - ra[7], 1):>+7}")
    removed, added = long_sentence_changes(a, b)
    shown = 3
    print("長文の出現回数の差。変更前後の文を対応付けた結果ではなく、閾値を跨いだかは判定しない")
    for label, only in (("追加された 45 語超の文", added), ("削除された 45 語超の文", removed)):
        print(f"\n{label}: {sum(count for _, count in only)}")
        for s, count in only:
            print(f"  [{len(s.split())} words × {count}] {' '.join(s.split()[:14])} …")
            shown += 1
    return shown


def run():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target-only", action="store_true",
                    help="提出候補の条項だけを測る（比較表・外部取得なし）")
    ap.add_argument("--fetch", action="store_true",
                    help="比較対象の本文を SPDX から取得してキャッシュする")
    ap.add_argument("--diff", action="store_true",
                    help="作業中の草案と直前の確定版の差だけを出す (外部 fetch なし)")
    ap.add_argument("--self-test", action="store_true", help="長文差分の対照だけを外部取得なしで実行する")
    ap.add_argument("--self-test-source", action="store_true", help="取得応答の識別子の対照だけを外部取得なしで実行する")
    args = ap.parse_args()
    if args.target_only and (args.fetch or args.diff or args.self_test or args.self_test_source):
        ap.error("--target-only must be used alone")
    if args.self_test_source:
        if args.fetch or args.diff:
            ap.error("--self-test-source cannot be combined with --fetch or --diff")
        raise SystemExit(source_selftest())
    if args.self_test:
        import doctest
        result = doctest.testmod()
        print(f"clarity delta self-test: {result.attempted - result.failed} / {result.attempted}")
        if result.failed or not result.attempted:
            raise SystemExit(1)
        return
    if args.diff:
        diff(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        return 0
    root = pathlib.Path(__file__).resolve().parents[2]
    target = submission_row(root)
    if args.target_only:
        print_table([target])
        return 0
    draft, _, fixed = versions(root)
    rows = []
    # 最新の凍結版が提出候補とは限らない。重なるときは検証した行を一度だけ使う。
    for name in dict.fromkeys((f"ACD-{fixed[0]}", target[0], f"ACD-{fixed[-1]}")):
        if name == target[0]:
            rows.append(target)
        else:
            rows.append(row(name, body((root / "LICENSES" / f"{name}.txt").read_text(encoding="utf-8"))))
    draft_path = root / "LICENSES" / f"ACD-{draft}-DRAFT.txt"
    rows.append(row(f"ACD-{draft} draft", body(draft_path.read_text(encoding="utf-8"))))
    if args.fetch:
        fetch_peers()
    missing = []
    for lid in PEERS:
        path = os.path.join(CACHE, lid + ".txt")
        if not os.path.exists(path):
            missing.append(lid)
            continue
        with open(path, encoding="utf-8") as fh:
            rows.append(row(lid, fh.read()))
    if missing:
        raise ValueError(f"比較対象の本文が無い: {missing}。--fetch で取得してから比較する")
    print_table(rows)
    return 0


def print_table(rows):
    hdr = ("licence", "sents", "mean", "median", "max", "45+%", "enum%", "sub2%")
    print(f"{hdr[0]:16}{hdr[1]:>6}{hdr[2]:>7}{hdr[3]:>8}{hdr[4]:>6}{hdr[5]:>7}{hdr[6]:>7}{hdr[7]:>7}")
    for r in rows:
        print(f"{r[0]:16}{r[1]:>6}{r[2]:>7}{r[3]:>8}{r[4]:>6}{r[5]:>7}{r[6]:>7}{r[7]:>7}")


def main():
    try:
        return run()
    except (OSError, ValueError) as exc:
        print(f"ERROR: 明晰さの比較を完了できない: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
