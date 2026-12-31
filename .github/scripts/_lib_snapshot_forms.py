#!/usr/bin/env python3
"""_lib_snapshot_forms.py — rounds/ の写しの「取り方」を頭の Form の行から読み、入口の引用のうち、モデルを通した片にしか当たらないものを数える。

逐語の照らし (Check 472n・492 の系) は、引用の字が rounds/ のどこかに在れば「解決した」と数え、写しの取り方を区別しない
(2026-12-24・採掘の問い: Dean v. United States の写しは「道具が逐語として返した片だけ」)。頭に `NOT A BYTE COPY` を持つ写しは
1 種類ではない —— 取得の道具がモデルを通して返した片 (Form の行が *through a model* を持つ) と、PDF の text 層や圧縮の流れを手元で
開いた字 (モデルを通していない) が同じ印を持つ。最初の測りは全部を「byte でない」と数えて 31 件と出し、ドシエの指摘で 24 件に直した。

- `form_kind(text)`: 写しの頭から取り方を 3 つに分ける —— "model" (モデルを通した片)・"local" (手元抽出・モデルなし)・"" (印が無い)。
  **rounds/ は無改変で置く場所なので、写しの頭は書き直さない。読む側で分ける。**
- `model_only_quotes(root)`: 入口の面の斜体の引用 (Check 472n と同じ集め方) のうち、"model" の写しには在り、ほかのどの出所 (印の無い
  受領文・手元抽出の写し・凍結本文と草案) にも無いもの。確認済みの hash で解決する引用 (アーカイブの原文に当てた) は数えない。

**この数が言わないこと**: 字が違っている、とは言わない (片は道具が「逐語」として返したもの)。byte で照らした引用と同じ重さではない、
というだけ。減らす道は、元の頁を取り直して手元抽出か byte の写しを置くこと (制限をかける頁・閉じた頁では取れないことがある)。

使い方:
  python3 .github/scripts/_lib_snapshot_forms.py              # 件数と、冊:行・当たっている写しの一覧
  python3 .github/scripts/_lib_snapshot_forms.py --self-test  # doctest (Check 489 の表)
"""
from __future__ import annotations

import glob
import os
import re
import sys


# 入口の引用のうち、モデルを通した片にしか当たらないものの上限 (2026-12-24 の実測)。増えたら Check 472r (ADVISORY) が鳴る。
#   取り直して手元抽出か byte の写しを置き、数が減ったら、この数も下げる (上げて黙らせない)
MODEL_ONLY_CEILING = 24


def form_kind(text: str) -> str:
    r"""写しの頭の Form の行 (字下げで続く行を含む) から、取り方を分ける。

    >>> form_kind("Source: x\nForm: NOT A BYTE COPY. The fetch tool returns the text through a model. Only passages it returned as verbatim\n        quotes are kept.\nBody-SHA256: 0\n")
    'model'
    >>> form_kind("Form: NOT A BYTE COPY. The fetch tool converts the page to text and returns it through a\n        model, in segments.\n")
    'model'
    >>> form_kind("Form: NOT A BYTE COPY of the PDF. Passages are the extracted text layer as printed (line breaks joined).\n")
    'local'
    >>> form_kind("Form: NOT A BYTE COPY. WebFetch saved the PDF's bytes; the text was taken out of its compressed streams on this machine (zlib, no model in between)\n")
    'local'
    >>> form_kind("From: someone\nSubject: x\n\nbody mentions NOT A BYTE COPY far below the header\n" + "x" * 4000)
    ''
    """
    head = text[:3000]
    m = re.search(r"(?m)^Form:[^\n]*(?:\n[ \t]+[^\n]*)*", head)
    if not m or "NOT A BYTE COPY" not in m.group(0):
        return ""
    flat = " ".join(m.group(0).split())
    return "model" if re.search(r"through a model", flat) else "local"


def snapshot_sources(root: str) -> tuple[list[tuple[str, str]], str, str]:
    """引用の照合先だけを組み立てる。通常の検査では呼ぶたびに資料を読み直す。"""
    import verify_dossier_quotations as v
    model, other = [], []
    for path in sorted(glob.glob(f"{root}/LICENSES/rounds/*.txt")):
        text = open(path, encoding="utf-8", errors="replace").read()
        (model if form_kind(text) == "model" else other).append((os.path.basename(path), v.source_norm(text)))
    for path in sorted(glob.glob(f"{root}/LICENSES/ACD-*.txt") + glob.glob(f"{root}/LICENSES/CHANGES-*.txt") + [f"{root}/LICENSE"]):
        if os.path.exists(path):
            other.append((os.path.basename(path), v.source_norm(open(path, encoding="utf-8", errors="replace").read())))
    model_blob = " || ".join(t for _f, t in model)
    other_blob = " || ".join(t for _f, t in other)  # present は出所を " || " でつないだ 1 本で受ける
    return model, model_blob, other_blob


def model_only_quotes(root: str = ".") -> tuple[int, list[tuple[str, str, str]]]:
    """(入口の引用の数, [(冊:行, 引用の頭, 当たっている写しの名)]) —— モデルを通した片にしか当たらない引用。"""
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import verify_dossier_quotations as v
    entry = v.entry_quotes(root)
    keys, own = v.read_entry_manifest(root)
    model, model_blob, other_blob = snapshot_sources(root)
    out = []
    for quote, loc in entry.items():
        if v.entry_key(quote) in keys or v.norm(quote) in own:
            continue
        # 先に 2 本の束 (モデルの片の全部・ほかの全部) に当てる: present の索引は束ごとに 1 度だけ作られる。写しごとに当てると
        #   索引を 172 回作り直し、Check 489 の中の checks_license_entry の自己検査が 60 秒を越えた (2026-12-24 の最初の形)
        if v.present(quote, model_blob) and not v.present(quote, other_blob):
            out.append((loc, quote[:70], next((f for f, t in model if v.present(quote, t)), "?")))
    return len(entry), sorted(out)


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"snapshot-forms self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    total, rows = model_only_quotes(root)
    print(f"入口の面の引用 {total} 件のうち、モデルを通した片にしか当たらないもの {len(rows)} 件")
    for loc, quote, snap in rows:
        print(f"  {loc} | {quote} | {snap}")
