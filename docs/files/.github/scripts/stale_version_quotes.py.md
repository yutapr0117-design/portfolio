---
file: .github/scripts/stale_version_quotes.py
audience: ai, human, auditors
last-updated: 2026-12-22
canonical-ref: .github/scripts/_lib_dossier.py (_parts・_quote_body・_draft_quote_present —— Check 468a と同じ照合) / LICENSES/FROZEN.md (作業場の版)
---

# .github/scripts/stale_version_quotes.py

## What

外向きの冊（`LICENSES/*.md` の上の段・名に版を持つ作業の冊 `ACD-N.M-…` を除く）が「<旧い版> の語」として引いた斜体の引用のうち、新しい本文で語が変わったものを並べる。行が版を名乗り、`*"…"*` / `*…*` の 3 語以上の片が全部、旧い版の本文に同じ順序・単語の境界で在り、新しい本文に無いものを数える。冊ごとの件数を出し、`--tsv` で 1 行 1 引用の一覧を書く。

## Why

議題 141 の組で 1.7 の語が変わると、「1.6 草案の語」として引いた引用のうち 70（54 行・18 冊）が 1.7 で語が変わる（本文 27cebe の数え・2026-12-22）。出す版を 1.7 へ替える日に、当て直すか歴史として残すかを決める一覧が要る。本文の repo の外の道具 `27-check-16-quotes-in-17.py` を repo へ移し、照合を 468a と同じ（順序・単語の境界・`\"` の均し）にした。

常設の ADVISORY にしない（統合の案への機械層の判断）: 1.7 を開いた後も「1.6 草案」と名乗る引用は凍結した 1.6 に当たる正しい文で（468a が当て続ける）、歴史として残す引用も多く、数は設計上 0 にならない。版を名乗らずに前の版の語を現在形で引く形は Check 470c が BLOCKING で止める。

## How

```
python3 .github/scripts/stale_version_quotes.py 1.6                         # 1.7 を開いた後 (新しい本文は作業中の草案)
python3 .github/scripts/stale_version_quotes.py 1.6 <1.7 の本文> --tsv out.tsv   # 開く前は予行の本文を渡す
python3 .github/scripts/stale_version_quotes.py --self-test
```

開く前に版だけを渡すと、作業中の草案がまだ旧い版なので止まる（終了 2）。

## Constraints

- 逐語の外れだけを見る。語が同じで効果の主張が変わる文、行の外で版を名乗る段落の引用、3 語に満たない片だけの引用は数えない。
- 数えた引用が全部、当て直しの的ではない（歴史として残すものを含む）。
- 導入の日（2026-12-22・origin/main）に新しい本文を空にして全数を比べた: この道具 242 引用・本文の道具 241 引用で、差の 1 件は `\"person\" includes an entity`（この道具はエスケープを外して照らす）。本文の 70 行は全部この道具の全数に含まれる。

## Change impact

読むだけの道具で、repo を書き換えない。照合の部品は `_lib_dossier.py` の 468a と共有するので、そこを変えるとこの道具の数も動く。Check 489 の表に自己検査の件数（6）を固定した。

## Audience-specific notes

- 出す版を替える日（オーナーが 1.7 / 1.8 を出す前）と、議題 141 の採否の後に回す。一覧は本文とドシエが当て直しに使う。
