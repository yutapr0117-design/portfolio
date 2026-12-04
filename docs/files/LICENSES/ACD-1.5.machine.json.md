---
file: LICENSES/ACD-1.5.machine.json
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.5.txt / LICENSES/FROZEN.md
---

# LICENSES/ACD-1.5.machine.json

## What

ACD-1.5 の本文の権利・条番号へ辿るための非operativeな機械可読記述子。2026-12-04 の確定物。

## Why

採用者や検査器が、どの版のどの条に依拠する値かを確認できるようにする。

## How

prepare_version_freeze.py が直前の版の記述子と ACD-1.5 の本文を使って作る。条番号・通知文・各値は `ACD-1.5.txt` と照合する。

## Constraints

正文は `ACD-1.5.txt`。この索引は権利を増減しない。記述子自身も FREEZE-DATA の固定対象である。

## Change impact

本文と記述子の対応に誤りを見つけたら記録し、凍結したbyteを上書きせず次版で直す。

## Audience-specific notes

- **監査人**: この説明が指すfileの版・状態・根拠を原本で確認する。
