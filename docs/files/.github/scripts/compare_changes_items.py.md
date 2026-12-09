---
file: .github/scripts/compare_changes_items.py
audience: ai, human, auditors
last-updated: 2026-12-06
canonical-ref: LICENSES/CHANGES-ACD-1.6.txt (照らす一覧) / LICENSES/ACD-1.6-CHANGELIST-2.md (議題 96 の決定)
---

# .github/scripts/compare_changes_items.py

## What

英語の変更の一覧（`CHANGES-ACD-*.txt`）を締める前と後で、項（1.5-N / 1.6-N）ごとに突き合わせる。照らすのは 3 つ: 項の番号の集合、項ごとの向きの語（Wider / Narrower / Heavier / Lighter for …・neither・The same in effect —— 並べの *the same*（*draws the same line*）は数えない）、項が名指す条（この版の条と ACD-1.4 の条を区別）。

## Why

議題 96（2026-12-06）で、CHANGES-ACD-1.6.txt が 961 行になり、項を締める（言い換えて縮める）形を採った。条件は「締めた項ごとに効果の記述が前と同じ」。機械が読める最小の照らしとして、向きと条が変わっていないことを見る。

## How

`python3 .github/scripts/compare_changes_items.py BEFORE AFTER` —— 違いを並べ、違いが在れば rc=1。`--self-test` は 6 件（言い換えだけ / 向きの入れ替え / 条の版の取り違え / 項の落とし / 項の切り出し）。

## Constraints

向きの中身（誰に・何について）は読めない。向きと条が同じでも、中身が変わった締めは人の比べ読みで拾う。

## Change impact

項の書き方（3 桁の字下げ + 番号 + 「. 」）を変えるなら ITEM を直す。

## Audience-specific notes

- **本文**: 締めた PR の本文に、この道具の出力（違い 0）を貼る。
