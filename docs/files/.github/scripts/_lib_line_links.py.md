---
file: .github/scripts/_lib_line_links.py
audience: ai, human, auditors
last-updated: 2026-12-31
canonical-ref: .github/scripts/checks_license_references.py (Check 471l)
---

# .github/scripts/_lib_line_links.py

## What

Check 471l（行への link の範囲と、直前の引用がその行に在ること）の純粋な部品: `_line_span471l`（行の範囲）・`_norm471l` / `_quote_key471l`（引用の鍵）・`_last_quote471l`（link の直前の引用・12 字未満なら照らさない）と、その正負対照（`_line_span_regressions471l`・`_quote_key_regressions471l`）。


2026-12-21: `_join_span471l` を足した —— 写しの行を繋ぐ前に、各行の頭の返信の引用の印（`> `・`>> `）を外す。rounds/ の返信が引いた足元の文は行ごとに `> ` を持ち、行の正しい link（against.md:452・review-readings-10.md:422・review-rules.md:458）が *"by the > open source"* と繋がって外れと出ていた（採掘の報告）。正負の対照: 印を外せば当たる・印を外しても別の行では当たらない・本文の中の `a > b` は外さない。

471o の `_direct_quotes471o` は単一の直接引用をラベルにした `rounds/*.txt` の行リンクから、行番号と引用全文を取り出す。
`_direct_match471o` は 471l と同じ正規化で指定行を照合する。前後 1 行を加えた一致は「指定行外」、それでも一致しない場合は「要確認」とする。
範囲の不備は 471l に任せる。正負対照はこのモジュールの doctest に置く。

## Why

2026-12-09 に `checks_license_references.py` が 654 行になり Check 52 の advisory（650 行）を越えた（#8305 の 471l の直しで増えた）。予算を上げて黙らせず、部品を byte のまま移して 589 行へ下げた（CLAUDE.md §7 の教訓 (8)）。

## How

`checks_license_references.py` が import して Check 471l の中で使う。単体で回す入口は無い（正負対照は 471l が毎回回す）。

## Constraints

関数の中身を変えたら、471l の OK の行の数（link と組の本数）が変わらないことを照らす。

## Change impact

471l の判定はここの関数で決まる。

## Audience-specific notes

- **機械層**: 471l の直しはこの file に入れる。
