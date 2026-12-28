#!/usr/bin/env python3
"""apply_swap_table.py — 出す版を 1.4 から 1.7 へ替える日に、外向きの冊の文を対応表で書き替える（それまでは予行だけ）。

**なぜ在るか (2026-12-27・統合の頼み)**: 1.7 は条の番号も中身も 1.4 と違う。番号の付け替え (renumber_refs.py) だけでは、番号が
正しく文が偽になる。統合の workflow が外向きの 25 冊の 3,201 か所を 1 つずつ条の字に当て、替えた後の文まで書いた表を作った
(`docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz`)。冊は毎日動くので、当たらなくなった行を早く知る必要もある。

**何をするか**: 冊ごとに、表の old_text が **1 か所だけ** 在る行を new_text に替える。
  当たる     —— 1 か所だけ在る。--apply が書くのはこれだけ
               (`[date]` のような当日に埋める印が入る行は、当てた上で必ず並べる)
  当日に測る —— 件数や採用の事実を言う行。表の new_text は作った日の値なので、当てずに並べる
  替えない   —— 表が「替えない」と決めた行。触らない
  外れ       —— 在り処が無い・2 か所以上・ほかの行と重なる・替えた後の文が空。人が読む
**番号の付け替えは、表を当てる前の字の上で決める**: 表を当てた後に renumber_refs.py を回すと、もう 1.7 の番号になった字を
もう 1 度付け替える。--map (compose_clause_map.py の出力) を渡すと、表の行が覆わない参照だけを同じ分類で付け替える。
渡さなければ、残る参照の数だけを出す。
**当てた後に照らす物**: 1.4 の本文に在って 1.7 の本文に無い引用・1.4 を名乗る行・`clause-numbers: ACD-1.4` の宣言。

    python3 .github/scripts/apply_swap_table.py                      # 予行: 何割が当たるか (何も書かない)
    python3 .github/scripts/apply_swap_table.py --list               # 予行 + 人が読む行を並べる
    python3 .github/scripts/apply_swap_table.py --map <path>         # 残る番号の付け替えも合わせて測る
    python3 .github/scripts/apply_swap_table.py --map <path> --apply # 書く (LICENSES/ACD-1.7.txt が在る日だけ)
    python3 .github/scripts/apply_swap_table.py --refresh            # 動いた冊に表を合わせ直す (main の上で・表だけを書く)
    python3 .github/scripts/apply_swap_table.py --self-test          # 架空の冊での対照

終了コード: 0 = 人が読む行が無い、1 = 在る、2 = 読めない・まだ書いてはいけない。
**判断しないもの**: 替えた後の文が正しいか (別の読み手が条に当てた後の字だが、冊の前後の文が変わっていれば読み直す)。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import lzma
import re
import sys
from collections import Counter
from pathlib import Path

from _lib_clause_map import read_clause_map
from _lib_swap_refresh import refresh_table
from renumber_refs import REF, classify, spans_to_skip

ROOT = Path(__file__).resolve().parents[2]
TABLE = ROOT / "docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz"
MEASURE, KEEP = "数を測り直す", "替えない"
BLANK = re.compile(r"\[(?![a-z]\])[^\]\n]{1,30}\](?![(\[:])")  # [date]・[N]。"[t]he" のような引用の直しは印でない
QUOTE = re.compile(r'["“]([^"”]{12,600})["”]')


def body(text: str) -> str:
    """区切り線より下 = 条文の本文。線が無ければ全部。"""
    return re.split(r"(?m)^-{80}\r?$", text, maxsplit=1)[-1]


def flat(text: str) -> str:
    """折り返しと引用の印 (行頭の >) を均す。"""
    return " ".join(re.sub(r"(?m)^\s*>\s?", " ", text).split())


def plan(text: str, rows: list[dict], cmap: dict[str, list[str]] | None = None) -> tuple[str, Counter, list[tuple[str, int, str]]]:
    """冊 1 つ分を替えた字・数・人が読む物 (種類, 元の字での行, 字)。元の字の上の位置だけで決め、最後に後ろから書く。"""
    n, read, spans, edits = Counter(), [], [], []

    def line(pos: int) -> int:
        return text.count("\n", 0, pos) + 1

    for row in rows:
        old, hits = row["old_text"], text.count(row["old_text"]) if row["old_text"] else 0
        if hits != 1:
            n["外れ"] += 1
            read.append(("無い" if hits == 0 else f"{hits} か所に在る", row["line"], old))
            continue
        a = text.index(old)
        spans.append((a, a + len(old), row))
    spans.sort(key=lambda s: (s[0], -s[1]))
    end, kept = 0, []
    for a, b, row in spans:
        if a < end:
            n["外れ"] += 1
            read.append(("前の行と重なる", line(a), row["old_text"]))
            continue
        end = b
        kept.append((a, b))
        if row["status"] == KEEP:
            n["替えない"] += 1
        elif row["status"] == MEASURE:
            n["当日に測る"] += 1
            read.append(("当日に測る", line(a), row["old_text"] + " → " + row["new_text"]))
        elif not row["new_text"].strip():
            n["外れ"] += 1
            read.append(("替えた後の文が空", line(a), row["old_text"]))
        else:
            n["当たる"] += 1
            edits.append((a, b, row["new_text"]))
            blanks = [x for x in BLANK.findall(row["new_text"]) if x not in row["old_text"]]
            if blanks:
                read.append(("当日に埋める印", line(a), " ".join(blanks) + " in " + row["new_text"]))
    skip = spans_to_skip(text)
    for row in rows:
        term = row["old_text"]
        if not term or text.count(term) < 2:
            continue
        pos = text.find(term)
        while pos != -1:
            kept.append((pos, pos + len(term)))
            pos = text.find(term, pos + 1)
    for m in REF.finditer(text):
        if any(a < m.end() and m.start() < b for a, b in kept):
            continue
        if cmap is None:
            n["表の外の番号"] += 1
            continue
        kind, to = classify(text, m, cmap, skip)
        n[f"番号 {kind}"] += 1
        if kind == "one":
            edits.append((m.start("num"), m.end("sub") if m.group("sub") else m.end("num"), to[0]))
        elif kind in ("many", "gone"):
            read.append((f"番号 {kind}", line(m.start()), m.group(0)))
    for a, b, new in sorted(edits, reverse=True):
        text = text[:a] + new + text[b:]
    return text, n, read


def leftovers(text: str, old_body: str, new_body: str) -> list[tuple[str, int, str]]:
    """替えた後の字に残る物: 1.4 の本文にだけ在る引用・1.4 の番号の宣言・1.4 を出す版と呼ぶ行。"""
    out = []
    for m in QUOTE.finditer(text):
        q = flat(m.group(1)).strip(" .,;:")
        if q in old_body and q not in new_body:
            out.append(("1.7 に無い引用", text.count("\n", 0, m.start()) + 1, q))
    for i, row in enumerate(text.split("\n"), 1):
        if re.search(r"clause-numbers:\s*ACD-1\.4\b", row):
            out.append(("1.4 の番号の宣言", i, row.strip()))
        elif "ACD-1.4" in row and re.search(r"submi|提出|出す版", row, re.I):
            out.append(("1.4 を出す版と呼ぶ字か", i, row.strip()))
    return out


def self_test() -> list[str]:
    """架空の冊で、当てる・当てない・二重に付け替えない、を別々に確かめる。"""
    def row(old: str, new: str, status: str = "番号だけ") -> dict:
        return {"file": "x.md", "line": 1, "old_text": old, "new_text": new, "status": status}
    bad, cmap = [], {"8.4": ["2.3"], "2.3": ["4.2"], "5.1": ["5.1", "5.2"]}
    got, n, read = plan("A §8.4 grants. B §8.4 stays. C §5.1.", [row("A §8.4 grants", "A §2.3 grants")], cmap)
    if got != "A §2.3 grants. B §2.3 stays. C §5.1.":
        bad.append(f"表の行と番号の付け替えを 1 回ずつ当てない (2.3 をもう 1 度付け替えると 4.2): {got}")
    if [r[0] for r in read] != ["番号 many"]:
        bad.append(f"行き先が 2 つの番号を人へ渡さない: {read}")
    got, n, read = plan("two two", [row("two", "2")])
    if got != "two two" or n["外れ"] != 1:
        bad.append(f"2 か所に在る行を当てた: {got}")
    got, n, read = plan("one apply", [row("three", "3")])
    if got != "one apply" or [r[0] for r in read] != ["無い"]:
        bad.append(f"在り処の無い行を黙って落とした: {read}")
    got, n, read = plan("has 12 users", [row("12 users", "9 users", MEASURE)])
    if got != "has 12 users" or n["当日に測る"] != 1:
        bad.append(f"件数の行を、表を作った日の値で書いた: {got}")
    got, n, read = plan("abcdef", [row("abcd", "X"), row("cdef", "Y")])
    if got != "Xef" or n["外れ"] != 1:
        bad.append(f"重なる 2 行を両方当てた: {got}")
    # 2026-12-28 (REPLAY28 84027・作成 OpenAI Codex): 2 か所に在る原文の中の番号は、表の外の付け替えでも動かさない
    got, n, read = plan("A §8.4. A §8.4. B §8.4.", [row("A §8.4", "A §2.3")], cmap)
    if got != "A §8.4. A §8.4. B §2.3." or n["外れ"] != 1:
        bad.append(f"2 か所に在る原文の中の番号を付け替えた: {got}")
    got, n, read = plan("keep §8.4 here", [row("keep §8.4", "keep §8.4", KEEP)], cmap)
    if got != "keep §8.4 here":
        bad.append(f"「替えない」行の番号を付け替えた: {got}")
    got, n, read = plan("as of 1.4", [row("as of 1.4", "as of [date], [t]he")])
    if [r[0] for r in read] != ["当日に埋める印"] or "[t]" in read[0][2].split(" in ")[0]:
        bad.append(f"埋めていない日付を黙って書いた: {read}")
    old, new = "the licence reaches every claim", "the licence reaches some claims"
    left = leftovers('It says "the licence\n> reaches every claim".\n<!-- clause-numbers: ACD-1.4 -->\n', old, new)
    if [r[0] for r in left] != ["1.7 に無い引用", "1.4 の番号の宣言"]:
        bad.append(f"残った引用か宣言を見落とした: {left}")
    return bad


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--map", type=Path, help="1.4 → 1.7 の対応表 (compose_clause_map.py の出力)")
    parser.add_argument("--list", action="store_true", help="人が読む行を並べる")
    parser.add_argument("--apply", action="store_true", help="冊に書く")
    parser.add_argument("--refresh", action="store_true", help="動いた冊に表を合わせ直す (冊は書かない)")
    parser.add_argument("--self-test", action="store_true", help="架空の冊での対照だけを回す")
    args = parser.parse_args(argv)
    if args.refresh and args.apply:
        print("STOP: --refresh と --apply は別々に実行してください", file=sys.stderr)
        return 2
    if args.self_test:
        bad = self_test()
        for b in bad:
            print("ERROR:", b)
        print("OK: 表を 1 か所だけに当て、番号を二重に付け替えない" if not bad else f"{len(bad)} 件")
        return 1 if bad else 0
    if args.refresh:
        try:
            table = json.loads(lzma.decompress(TABLE.read_bytes()))
            n, left = refresh_table(table, ROOT)
        except (OSError, ValueError, KeyError, lzma.LZMAError) as exc:
            print(f"STOP: {exc}", file=sys.stderr)
            return 2
        TABLE.write_bytes(lzma.compress(json.dumps(table, ensure_ascii=False, separators=(",", ":")).encode(),
                                        preset=9 | lzma.PRESET_EXTREME))
        print("\n".join(["  " + x for x in left] + [" / ".join(f"{k} {v}" for k, v in n.most_common())]))
        return 1 if left else 0
    lic = ROOT / "LICENSES"
    try:
        table = json.loads(lzma.decompress(TABLE.read_bytes()))
        final, draft = lic / f"ACD-{table['to']}.txt", lic / f"ACD-{table['to']}-DRAFT.txt"
        if not table["entries"]:
            raise ValueError("対応表に項目がありません")
        new_text = body((final if final.exists() else draft).read_text(encoding="utf-8"))
        old_body = flat(body((lic / f"ACD-{table['from']}.txt").read_text(encoding="utf-8")))
        cmap = read_clause_map(args.map) if args.map else None
        names = sorted({r["file"] for r in table["entries"]})
        texts = {name: (lic / name).read_text(encoding="utf-8") for name in names if (lic / name).exists()}
    except (OSError, ValueError, KeyError, lzma.LZMAError) as exc:
        print(f"STOP: 表・本文・冊を読めない: {exc}", file=sys.stderr)
        return 2
    if args.apply and not final.exists():
        print(f"STOP: {final.name} がまだ無い。版を確定する前に、外向きの冊を書き替えない", file=sys.stderr)
        return 2
    if args.apply and cmap is None:
        print("STOP: --apply には --map が要る (後から付け替えると、表が直した番号をもう 1 度替える)", file=sys.stderr)
        return 2
    if hashlib.sha256(new_text.encode()).hexdigest() != table["body_sha256"]:
        print(f"注意: ACD-{table['to']} の本文が、表を作った時と違う。替えた後の文を条に当て直してから使う")
        if args.apply:
            print("STOP: 本文の変更を確認し、対応表を更新してください", file=sys.stderr)
            return 2
    total, reading, out = Counter(), 0, {}
    if args.apply and (missing := sorted(set(names) - texts.keys())):
        print("STOP: 対象の冊が不足 / " + ", ".join(missing), file=sys.stderr)
        return 2
    for name in names:
        rows = [r for r in table["entries"] if r["file"] == name]
        if name not in texts:
            total["外れ"] += len(rows)
            reading += len(rows)
            print(f"  {name}: 冊が無い ({len(rows)} 行)")
            continue
        out[name], n, read = plan(texts[name], rows, cmap)
        read += [(k, i, t) for k, i, t in leftovers(out[name], old_body, flat(new_text))]
        total += n + Counter(f"残り: {k}" for k, _, _ in read if k.startswith(("1.", "当日に埋める")))
        reading += len(read)
        if args.list:
            for kind, i, t in read:
                print(f"  {name}:{i} [{kind}] {flat(t)[:220]}")
    if args.apply:
        for name, text in out.items():
            (lic / name).write_text(text, encoding="utf-8")
    entries = len(table["entries"])
    placed = total["当たる"] + total["当日に測る"] + total["替えない"]
    print(f"{'書いた' if args.apply else '予行'}: 表の {entries} 行のうち、いまの冊に当たる {placed} 行 ({placed * 100 / entries:.1f}%)")
    print(" / ".join(f"{k} {v}" for k, v in sorted(total.items())))
    return 1 if reading else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
