---
file: docs/architecture/acd-1.7-review/O52-collective-overlap.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O52-collective-overlap.md

## What

ACD 1.7 の審査準備で「集中管理下の使用料に三つの条文を同時に当てる」ための事例 O52。

## Why

既に徴収を委託した録音物を含むアプリで、提供者が直接請求する額と管理団体が請求する額を分け、再許諾権限を確認する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O52-collective-overlap.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

提供者の放棄から管理団体への支払まで消えると説明しない。委託の内容、時点、対象物が欠ければ費用ゼロの断言を避ける。

## Change impact

根拠の場所は 2.1、2.5、2.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Reconcile remuneration, capacity to license and the pre-existing collection mandate. Identify the creditor before describing a royalty as waived.
