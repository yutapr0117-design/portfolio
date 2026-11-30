---
file: .github/scripts/_lib_draft_faces.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_draft.py (Check 468 の区間・ラベル・OK 行) / .github/scripts/_lib_draft_counts.py (468n・468s の本体)
---

# .github/scripts/_lib_draft_faces.py

## What

Check 468 の面のうち本体の長い 468y (試作で「変えない」「退けた」とした条の逐条の行が、その試作に触れていること) と 468z (次版の CHANGELIST の記述子の下書き / 候補が引く条と逐語が、草案に実在すること) を `faces_468yz(ROOT, dr, cl, t468)` に置く。返り値は (誤りの文, 468y の組の数, 468z の参照の数, 468z の異なる条)。

468z の引用は `verify_dossier_quotations.present` と同じ照合を使う。省略記号の前後にある `not` / `no` などの短い断片も、同じ本文に同じ順序・単語境界で存在する必要がある。引用内の強調記法は除き、比較時の空白・約物の正規化と角括弧の補完は共通の規則に従う。記述子の `note` / `$comment` 自身の文と、旧い文として明記した引用の除外は維持する。

照合先は、単独行の 80 個のハイフンと単独行の `END OF TERMS` の間だけ。冒頭の変更一覧や本文後の注記にしかない語を「草案に存在」としない。本文の境界を一意に読めなければ、その逐語は確認済みにしない。条文の文中で `"END OF TERMS"` を述べる場合は本文を切らない。

## Why

2026-11-23 に `checks_license_draft.py` が 933 行で Check 52 の advisory (900) を越え、BLOCKING の 1,000 行 (Check 365) に近づいた。Check 468 は 1 つの `# ── 468.` 区間なので、面の本体を helper へ移す (2026-11-15 の `_lib_draft_counts.py` と同じ手)。

## How (usage)

```python
from _lib_draft_faces import faces_468yz
bad, pairs, n468z, u468z = faces_468yz(ROOT, draft_path, clause_numbers, draft_text)
```

## Constraints

2026-11-23 の抽出時は本体を変えず、OK 行が同じことを確かめた。468x は `_cltxt468z` を読むので、呼び出し側で同じ値を作り直している。

468z の引用は `verify_dossier_quotations.present` と同じ照合を使う。省略記号の前後にある `not` / `no` などの短い断片も、同じ本文に同じ順序・単語境界で存在する必要がある。引用内の強調記法は除き、比較時の空白・約物の正規化と角括弧の補完は共通の規則に従う。記述子の `note` / `$comment` 自身の文と、旧い文として明記した引用の除外は維持する。

照合先は、単独行の 80 個のハイフンと単独行の `END OF TERMS` の間だけ。冒頭の変更一覧や本文後の注記にしかない語を「草案に存在」としない。本文の境界を一意に読めなければ、その逐語は確認済みにしない。条文の文中で `"END OF TERMS"` を述べる場合は本文を切らない。

## Change impact

468y・468z を直すときはこの file を直す。mutation の file は対象の文書 (試作・CHANGELIST) なので変わらない。

`python3 -m doctest .github/scripts/_lib_draft_faces.py` と `python3 -m doctest .github/scripts/verify_dossier_quotations.py` で、本文の範囲と短い否定・順序・単語境界を対照できる。

## Audience-specific notes

- **機械層**: Check 468 の面を新しく足すときは、`checks_license_draft.py` の行数を見て、長い本体はここへ置く。
