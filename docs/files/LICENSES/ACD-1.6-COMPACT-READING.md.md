---
file: LICENSES/ACD-1.6-COMPACT-READING.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-16
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.6-CHANGELIST.md / LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md
---

# LICENSES/ACD-1.6-COMPACT-READING.md

## What

議題 116 の比較用に、議題 121 の特許条項を含む基点から全 55 条を短くした英文と、追加の言い換え 21 条の比較、台帳と英文の対応表を置く。採否は未定。

## Why

文を分けた結果、例外が及ぶ人や行為、通知が効く時点が変わっていないか、全文を通して確認できるようにする。

## How

条ごとの表で事例を選び、試作と基点に同じ事実を当てる。末尾の LH 番号と英文は、閉鎖済みの根拠を再確認する手掛かり。測定には `prepare_version_freeze.size` と `measure_clause_clarity` を用いる。

## Constraints

- 試作の識別子は字数の比較のために残した。適用版、凍結版、作業中の草案はこの文書では変更しない。
- 引用を置き換える前に、各行の反例と適用範囲を再検討する。

## Change impact

基点は ffc0ca63。後の草案に部分採用する際は、採る条と最新の文を照合し、語数、参照、閉鎖台帳の根拠を測り直す。

## Audience-specific notes

- **ai**: 二つの案の削減語数は重複する。比較する英文は単一の text コードブロックに収めた。
- **human (新卒)**: 共同で寄与した一人が適用を留保する例から読むと、条件のかかり方を追いやすい。
- **監査人**: 末尾の対応表は基点から新たに逐語一致しなくなる箇所を示す。既存の不一致は別に記録した。
