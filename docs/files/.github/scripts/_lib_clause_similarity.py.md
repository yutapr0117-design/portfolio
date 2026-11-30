---
file: .github/scripts/_lib_clause_similarity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/measure_citation_drift.py / .github/scripts/measure_descriptor_carryover.py
---

# .github/scripts/_lib_clause_similarity.py

## What

引用と機械記述子の版間差分で共有する、条本文の文字単位の一致度。

## Why

`SequenceMatcher` の既定の autojunk は 200 文字以上の文字列で頻出文字を照合の起点から外す。ACD-1.4 §2.3 の先頭の `This` を `Each` にだけ替えた対照が、一致度約 0.06 となり「別の条」に分類されていた。頻出文字を除外しない場合は約 0.99 となる。

## How

`clause_similarity(before, after)` は `SequenceMatcher(..., autojunk=False).ratio()` を返す。比較する本文の範囲と各利用側の閾値は変えない。

```bash
python3 .github/scripts/_lib_clause_similarity.py --self-test
```

## Constraints

- 一致度は文字列の代理指標であり、文意や法的効果の同一性を保証しない。少数の語でも効果が変わり得る。
- 凍結本文を読むだけで、本文や hash を変更しない。
- Check 489 で同一本文・先頭の小変更・無一致・0.15 / 0.5 / 0.97 の境界付近を検証する。

## Change impact

過去の既定 autojunk による一致度と数値が変わる場合がある。過去の測定記録を現在の方法による値として読み替えない。

## Audience-specific notes

- **実装者**: 文字列の一致度を用いる 2 つの道具を同じ helper に保つ。閾値の変更は別に判断する。
- **審査者**: 数値で意味の同一性を確定せず、表示された条の全文を読む。
