---
file: docs/architecture/acd-1.7-review/J1-cost-benefit.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/J1-cost-benefit.md

## What

ACD 1.7 の審査準備で「法的裏付けが薄い長文を読み切る価値があるか比較する」ための事例 J1。

## Why

同一の無表示配布について、短い既存案と候補を読み比べる。所要時間、未解決の法的質問、実際に採用判断を変える差が同時にどう動くかを記録する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/J1-cost-benefit.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

読解時間だけが増え、判断を動かす差や検証できる需要がなければ、追加文の便益を未立証とする。過去版の語数は候補の実測値に置き換える。

## Change impact

根拠の場所は B1、B3、B2、2.6。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Jointly measure reading effort, unanswered legal questions and a change in an adopter's decision. Do not transfer an older version's length or uptake to this candidate.
