---
file: docs/architecture/acd-1.7-review/O4-professional-scope.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O4-professional-scope.md

## What

ACD 1.7 の審査準備で「限定的な校閲を全文の法的審査と誤認しない」ための事例 O4。

## Why

英語校正、特許条文だけの相談、全文の法的審査の三つを別行にしたとき、どこに空欄が残るか。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O4-professional-scope.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

一条への感想を全体の法律家レビューに格上げしない。対象条・版・依頼内容・確認できる成果物を結ぶ。

## Change impact

根拠の場所は B1、8.1、2.5。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A review limited to grammar or one covenant leaves the other operative mechanisms unexamined. State the reviewer’s remit before drawing conclusions.
