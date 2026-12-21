---
file: docs/architecture/acd-1.7-review/O23-one-sided-relief.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O23-one-sided-relief.md

## What

ACD 1.7 の審査準備で「提供者だけの免責が構造的な優位を生む範囲を示す」ための事例 O23。

## Why

不具合の損害を受けた利用者と、約束の履行を求められた提供者を対置する。損害賠償と履行命令に同じ制限が及ぶか検討する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O23-one-sided-relief.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

解除条項がないという回答で済ませず、受益者・例外・解釈規則が外れる部分を明記する。救済の対称性を検証せずに断言しない。

## Change impact

根拠の場所は 8.1、8.2、9.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Compare a damages claim with a demand for performance. Absence of termination alone cannot answer who benefits from the disclaimer.
