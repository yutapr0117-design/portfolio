---
file: docs/architecture/acd-1.7-review/O36-surrender-alternative.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O36-surrender-alternative.md

## What

ACD 1.7 の審査準備で「公有化が通用しない配布先で直接許諾を引けるか調べる」ための事例 O36。

## Why

公有化を認めない地域にミラー経由でソースが届き、再配布者が独自に許諾できないと仮定する。元の直接許諾をたどる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O36-surrender-alternative.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

中間者の再許諾が必須になる読みや、公有化の成功を証明する必要が生じる読みを見つけたら、既存の承認済み許諾との比較をやり直す。

## Change impact

根拠の場所は 2.1、2.2、2.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test direct redistribution when local surrender fails and the intermediary cannot sublicense. Identify the original grant that carries the exercise.
